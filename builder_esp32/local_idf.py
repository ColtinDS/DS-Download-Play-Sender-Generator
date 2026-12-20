"""Locate a local ESP-IDF 5.5.6 installation for the sender build."""

import os
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def find_installation():
    roots = []
    if os.environ.get("DSGBALINK_TOOLCHAINS"):
        roots.append(Path(os.environ["DSGBALINK_TOOLCHAINS"]))
    roots.extend((ROOT / "toolchains",
                  ROOT.parent / "download-play-esp32s-port" / "toolchains",
                  Path.home() / "Documents" / "DS CELIO" /
                  "download-play-esp32s-port" / "toolchains"))
    for root in roots:
        idf, tools_root = root / "esp-idf-v5.5.6", root / "idf-tools"
        if (idf / "tools" / "idf.py").is_file() and tools_root.is_dir():
            return root, idf, tools_root
    if os.environ.get("IDF_PATH") and os.environ.get("IDF_TOOLS_PATH"):
        idf = Path(os.environ["IDF_PATH"])
        tools_root = Path(os.environ["IDF_TOOLS_PATH"])
        if idf.name == "esp-idf-v5.5.6" and (idf / "tools" / "idf.py").is_file():
            return None, idf, tools_root
    installed = Path("C:/Espressif")
    idf = installed / "frameworks" / "esp-idf-v5.5.6"
    if (idf / "tools" / "idf.py").is_file():
        return None, idf, installed
    raise FileNotFoundError(
        "ESP-IDF 5.5.6 was not found. Install it with the Windows ESP-IDF "
        "installer or set DSGBALINK_TOOLCHAINS to a bundle containing "
        "esp-idf-v5.5.6 and idf-tools.")


BUNDLED, IDF, TOOLS_ROOT = find_installation()


def newest(pattern, description):
    found = sorted((TOOLS_ROOT / "tools").glob(pattern))
    if not found:
        raise FileNotFoundError(f"ESP-IDF {description} is missing under {TOOLS_ROOT}.")
    return found[-1]


def esp_idf(toolchain="gcc", chip="esp32s3"):
    if toolchain != "gcc" or chip not in ("esp32", "esp32s3", "esp32s2", "esp32c3", "esp32c5", "esp32c6"):
        raise ValueError("Unsupported sender chip or toolchain.")
    venvs = sorted((TOOLS_ROOT / "python_env").glob("idf5.5_py*_env/Scripts/python.exe"))
    if not venvs:
        raise FileNotFoundError(f"ESP-IDF 5.5 Python environment is missing under {TOOLS_ROOT}.")
    python = venvs[0]
    venv = python.parent.parent
    architecture = "xtensa-esp-elf" if chip == "esp32" or chip.startswith("esp32s") else "riscv32-esp-elf"
    paths = [python.parent,
             newest("cmake/*/bin", "CMake"),
             newest("ninja/*", "Ninja"),
             newest(f"{architecture}/*/{architecture}/bin", f"{architecture} GCC")]
    env = dict(os.environ, IDF_TOOLCHAIN="gcc", IDF_PATH=str(IDF),
               IDF_TOOLS_PATH=str(TOOLS_ROOT), IDF_PYTHON_ENV_PATH=str(venv))
    env["PATH"] = os.pathsep.join(map(str, paths)) + os.pathsep + env.get("PATH", "")
    rom_elfs = sorted((TOOLS_ROOT / "tools" / "esp-rom-elfs").glob("*/"))
    if rom_elfs:
        env["ESP_ROM_ELF_DIR"] = str(rom_elfs[-1]) + os.sep
    return env, python, [python, IDF / "tools" / "idf.py"]
