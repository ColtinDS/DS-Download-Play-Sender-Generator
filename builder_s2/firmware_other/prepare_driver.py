"""Copy ESP-IDF's esp_wifi component and override its raw frame validator.
Run by CMakeLists.txt at configure time: prepare_driver.py IDF_PATH OUTPUT."""
from pathlib import Path
import runpy
import shutil
import sys

idf = Path(sys.argv[1])
output = Path(sys.argv[2])
chip = sys.argv[3]
if chip not in ("esp32s2", "esp32c3", "esp32c5", "esp32c6"):
    raise ValueError(f"Unsupported sender radio target: {chip}")
source = idf / "components/esp_wifi"
output.mkdir(parents=True, exist_ok=True)
for item in source.iterdir():
    if item.name == "lib":
        continue
    target = output / item.name
    if item.is_dir():
        shutil.copytree(item, target, dirs_exist_ok=True)
    else:
        shutil.copyfile(item, target)
library = output / f"lib/{chip}/libnet80211.a"
shutil.copytree(source / "lib" / chip, library.parent, dirs_exist_ok=True)
cmake = output / "CMakeLists.txt"
cmake.write_text(cmake.read_text().replace(
    "../wpa_supplicant/", f"{idf.as_posix()}/components/wpa_supplicant/"))
sys.argv = [str(Path(__file__).with_name("weaken_validator.py")),
            str(source / "lib" / chip / "libnet80211.a"), str(library)]
runpy.run_path(sys.argv[0], run_name="__main__")
