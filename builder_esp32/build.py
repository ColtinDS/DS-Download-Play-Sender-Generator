"""Build an ESP32 Download Play sender from user-selected local files."""

import argparse
import hashlib
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

from tools.make_sender import STATION_SHA1, build_sender
from tools.prepare_assets import pack
import local_idf


ROOT = Path(__file__).resolve().parent
BIOS_SHA1 = "300c20df6731a33952ded8c436f7f186d25d3492"
BIOS_PLACEHOLDER = b"DSGBALink BIOS placeholder v1".ljust(16384, b"\0")
FLASH_SIZES = {"4MB": 4 * 1024 * 1024, "8MB": 8 * 1024 * 1024,
               "16MB": 16 * 1024 * 1024}
APP_SIZES = {"4MB": "0x3f0000", "8MB": "0x7f0000", "16MB": "0xff0000"}
CHIPS = ("esp32s3", "esp32s2", "esp32c3", "esp32c5", "esp32c6", "esp32")
CHIP_MAX_NDS = {chip: (3 if chip in ("esp32s2", "esp32") else 4) * 1024 * 1024 for chip in CHIPS}
ESP32_4MB_MAX_NDS = 2 * 1024 * 1024
TARGET_FILE = ROOT / "target.json"
TARGET_CONFIG = json.loads(TARGET_FILE.read_text(encoding="utf-8")) if TARGET_FILE.is_file() else {}
TARGET_CHIP = TARGET_CONFIG.get("chip")
if TARGET_CHIP is not None and TARGET_CHIP not in CHIPS:
    raise ValueError(f"Unsupported chip in {TARGET_FILE}: {TARGET_CHIP}")
DEFAULT_CHIP = TARGET_CHIP or "esp32s3"
DEFAULT_FLASH_SIZE = TARGET_CONFIG.get("flash_size", "8MB")
if DEFAULT_FLASH_SIZE not in FLASH_SIZES:
    raise ValueError(f"Unsupported flash size in {TARGET_FILE}: {DEFAULT_FLASH_SIZE}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def nds_limit(chip, flash_size):
    if chip == "esp32" and flash_size == "4MB":
        return ESP32_4MB_MAX_NDS
    return CHIP_MAX_NDS[chip]


def check_nds(data, chip="esp32s3", flash_size="8MB"):
    maximum = nds_limit(chip, flash_size)
    if not 0x160 <= len(data) <= maximum:
        if chip == "esp32" and flash_size == "4MB" and len(data) > maximum:
            raise ValueError(
                "This .nds is too large for the original ESP-32 builder's automatic "
                "4 MB layout (2 MiB .nds limit). Use a smaller .nds, or use the "
                "command line with --flash-size 8MB only if your board has at least "
                "8 MB of flash. The original ESP-32 still has a 3 MiB .nds limit.")
        raise ValueError(f"The selected .nds must be at least 0x160 bytes and at most "
                         f"{maximum // (1024 * 1024)} MiB ({maximum:,} bytes) for {chip}.")
    for offset, size_offset, label in ((0x20, 0x2C, "ARM9"),
                                       (0x30, 0x3C, "ARM7")):
        start = struct.unpack_from("<I", data, offset)[0]
        size = struct.unpack_from("<I", data, size_offset)[0]
        if start < 0x160 or not size or start + size > len(data):
            raise ValueError(f"The .nds has an invalid {label} section.")


def insert_bios_if_reserved(nds, bios):
    """Replace only the exact BIOS slot used by the 1.2.5 runner template."""
    arm9_start = struct.unpack_from("<I", nds, 0x20)[0]
    arm9_length = struct.unpack_from("<I", nds, 0x2C)[0]
    arm9_end = arm9_start + arm9_length
    slot = nds.find(BIOS_PLACEHOLDER, arm9_start, arm9_end)
    if slot < 0:
        return nds, False
    if nds.find(BIOS_PLACEHOLDER, slot + 1, arm9_end) >= 0:
        raise ValueError("The .nds has more than one reserved BIOS slot.")
    return nds[:slot] + bios + nds[slot + len(bios):], True


@contextmanager
def toolchain_drive():
    if local_idf.BUNDLED is None:
        yield None
        return
    for letter in "XYZWVUTSR":
        drive = f"{letter}:"
        if Path(drive + "\\").exists():
            continue
        result = subprocess.run(["subst", drive, str(local_idf.BUNDLED)],
                                capture_output=True, text=True)
        if result.returncode:
            continue
        try:
            yield drive
        finally:
            subprocess.run(["subst", drive, "/D"], check=True)
        return
    raise RuntimeError("Could not create a temporary drive mapping for the ESP-IDF toolchain.")


def idf_tools(chip, mapped=None):
    env, python, command = local_idf.esp_idf("gcc", chip)
    env.pop("XTENSA_GNU_CONFIG", None)
    if chip == "esp32" or chip.startswith("esp32s"):
        configs = sorted((local_idf.TOOLS_ROOT / "tools" /
                          "xtensa-esp-elf").glob(f"*/xtensa-esp-elf/lib/xtensa_{chip}.so"))
        if not configs:
            raise FileNotFoundError(
                f"ESP-IDF Xtensa {chip} configuration is missing under {local_idf.TOOLS_ROOT}.")
        env["XTENSA_GNU_CONFIG"] = configs[-1].name
    if mapped and local_idf.BUNDLED is not None:
        original = str(local_idf.BUNDLED)
        for name in ("PATH", "IDF_PATH", "IDF_TOOLS_PATH", "ESP_ROM_ELF_DIR"):
            if name in env:
                env[name] = env[name].replace(original, mapped)
    return env, python, command


def run_logged(command, env, log):
    with log.open("w", encoding="utf-8", errors="replace") as stream:
        result = subprocess.run([str(arg) for arg in command], env=env,
                                stdout=stream, stderr=subprocess.STDOUT)
    if result.returncode:
        tail = "\n".join(log.read_text(encoding="utf-8", errors="replace").splitlines()[-35:])
        raise RuntimeError(f"Build command failed ({result.returncode}). Log: {log}\n{tail}")


def build(station_path, bios_path, nds_path, output, flash_size="8MB", chip="esp32s3"):
    if flash_size not in FLASH_SIZES:
        raise ValueError("Flash size must be 4MB, 8MB, or 16MB.")
    if chip not in CHIPS:
        raise ValueError(f"Chip must be one of: {', '.join(CHIPS)}.")
    if TARGET_CHIP is not None and chip != TARGET_CHIP:
        raise ValueError(f"This package is for {TARGET_CHIP}, not {chip}.")
    station = Path(station_path).read_bytes()
    bios = Path(bios_path).read_bytes()
    nds = Path(nds_path).read_bytes()
    if hashlib.sha1(station).hexdigest() != STATION_SHA1:
        raise ValueError(f"Station must be DS Download Station Volume 1 (USA), SHA-1 {STATION_SHA1}.")
    if len(bios) != 16384 or hashlib.sha1(bios).hexdigest() != BIOS_SHA1:
        raise ValueError(f"BIOS must be the 16 KiB GBA BIOS, SHA-1 {BIOS_SHA1}.")
    check_nds(nds, chip, flash_size)
    nds, bios_embedded = insert_bios_if_reserved(nds, bios)
    output = Path(output).resolve()
    if output.exists():
        raise FileExistsError(f"Output already exists: {output}")
    work_parent = ROOT / "build"
    work_parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="universal-", dir=work_parent) as temporary, toolchain_drive() as mapped:
        work = Path(temporary)
        sender = work / "sender.nds"
        sender.write_bytes(build_sender(station, nds))
        project = work / "firmware"
        firmware_source = "firmware" if chip == "esp32s3" else "firmware_esp32" if chip == "esp32" else "firmware_other"
        shutil.copytree(ROOT / firmware_source, project)
        pack(sender, project / "main" / "assets.bin")
        partition_file = project / "partitions.csv"
        partition_file.write_text(
            "# Name, Type, SubType, Offset, Size\n"
            "nvs, data, nvs, 0x9000, 0x6000\n"
            "phy_init, data, phy, 0xf000, 0x1000\n"
            f"factory, app, factory, 0x10000, {APP_SIZES[flash_size]}\n")
        config = project / "sdkconfig.defaults"
        defaults = config.read_text()
        for size in FLASH_SIZES:
            defaults = defaults.replace(f"CONFIG_ESPTOOLPY_FLASHSIZE_{size}=y",
                                        f"CONFIG_ESPTOOLPY_FLASHSIZE_{flash_size}=y")
        config.write_text(defaults)
        env, python, idf = idf_tools(chip, mapped)
        build_dir = work / "idf-build"
        log = ROOT / "build" / "last-build.log"
        run_logged(idf + ["-C", project, "-B", build_dir,
                          f"-DSDKCONFIG={build_dir / 'sdkconfig'}",
                          f"-DIDF_TARGET={chip}", "-DIDF_TOOLCHAIN=gcc",
                          "-DCMAKE_DISABLE_FIND_PACKAGE_Git=TRUE", "build"], env, log)
        flasher = json.loads((build_dir / "flasher_args.json").read_text())
        settings = flasher["flash_settings"]
        if settings["flash_size"] != flash_size:
            raise RuntimeError(f"Unexpected build flash size: {settings['flash_size']}")
        parts = []
        for offset, filename in sorted(flasher["flash_files"].items(),
                                       key=lambda item: int(item[0], 16)):
            parts.extend((offset, build_dir / filename))
        merged = work / "merged.bin"
        run_logged([python, "-m", "esptool", "--chip", chip,
                    "merge_bin", "-o", merged,
                    "--flash_mode", settings["flash_mode"],
                    "--flash_freq", settings["flash_freq"],
                    "--flash_size", settings["flash_size"], *parts], env,
                   ROOT / "build" / "last-merge.log")
        image = merged.read_bytes()
        if len(image) > FLASH_SIZES[flash_size]:
            raise ValueError(f"Firmware is {len(image):,} bytes, above {flash_size} flash capacity.")
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("xb") as stream:
            stream.write(image)
        return {"path": str(output), "bytes": len(image), "sha256": digest(image),
                "chip": chip,
                "nds_bytes": len(nds), "flash_size": flash_size,
                "bios_embedded": bios_embedded}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--station", type=Path, required=True)
    parser.add_argument("--bios", type=Path, required=True)
    parser.add_argument("--nds", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--flash-size", choices=FLASH_SIZES, default=DEFAULT_FLASH_SIZE)
    parser.add_argument("--chip", choices=(TARGET_CHIP,) if TARGET_CHIP else CHIPS,
                        default=DEFAULT_CHIP)
    args = parser.parse_args()
    result = build(args.station, args.bios, args.nds, args.output, args.flash_size, args.chip)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"Build failed: {error}")
