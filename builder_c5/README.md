# ESP32-C5 Download Play sender builder

This is the **ESP32-C5** builder in [DS Download Play Sender Generator v1.1.0](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator/releases/tag/v1.1.0). The builder in this folder was tested with a Nintendo DS and the matching ESP32 board. The test confirms Download Play worked with the tested program; compatibility of other `.nds` programs varies.

The chip is fixed to `esp32c5` by `target.json`. The file picker starts with a **4 MB** flash layout and lets you select your board's actual capacity; it does not detect flash size. The input `.nds` limit is **4 MiB (4,194,304 bytes)**. A file under that limit can still exceed the selected layout's app partition, in which case the build reports an error. A full 4 MiB input requires at least 8 MB of flash. Smaller programs can fit a 4 MB layout. The C5 radio startup and 2 Mbps short-preamble transmit settings come from the hardware-tested GBARunner 3 Celio 1.3.0 sender.

## What you need

- A Windows PC with [Python 3 for Windows](https://www.python.org/downloads/windows/) and Tkinter. You do not need to write code.
- Download the **ESP-IDF v5.5.6 offline installer** [`esp-idf-tools-setup-offline-5.5.6.exe`](https://github.com/espressif/idf-installer/releases/download/offline-5.5.6/esp-idf-tools-setup-offline-5.5.6.exe) (about 1.6 GB) from [Espressif's v5.5.6 release](https://github.com/espressif/idf-installer/releases/tag/offline-5.5.6). Run the installer, keep the default `C:\Espressif` location and include support for **ESP32-C5**.
- Your own **DS Download Station Volume 1 (USA)** dump, SHA-1 `f18b55f3e1259c03e10d0ecb549693b42905ceb5`.
- Your own **16 KiB GBA BIOS**, SHA-1 `300c20df6731a33952ded8c436f7f186d25d3492`.
- A DS `.nds` program within the limit above.

The builder looks for `C:\Espressif\frameworks\esp-idf-v5.5.6`. If you installed elsewhere, set `IDF_PATH` and `IDF_TOOLS_PATH`, or point `DSGBALINK_TOOLCHAINS` to a folder containing `esp-idf-v5.5.6` and `idf-tools`.

## Build, flash, and use

1. Extract the entire generator ZIP to a short, writable folder with no spaces in the full path, such as `C:\DSDownloadPlay`. Open `ESP32-C5/` and keep its subfolders together.
2. Double-click **Build with my files.cmd**. Select your board's real flash capacity and the three input files, then choose a **new** output `.bin` path. The first compile can take several minutes. The build log is `build\last-build.log`.
3. [Flash the generated `.bin` at address `0x0`](https://esptool.spacehuhn.com/) to an **ESP32-C5** board through its serial/COM port. Match the chip and selected flash capacity to the board.
4. On the DS, open **DS Download Play**, select **HaxxStation**, and choose the program. If connection fails, drops, or download progress stalls for over 15 seconds, reset the DS and ESP32 and retry.

The DS menu may show the legacy description **GBARunner3 cartridge boot** even when you selected a different `.nds`. This is the menu label; the sender still transfers the program chosen during the build.

`Build CLI.cmd` forwards command-line arguments to `build.py`. From a terminal in this folder, run `python build.py --help` to see `--station`, `--bios`, `--nds`, `--output`, `--chip`, and `--flash-size`. The builder refuses to overwrite an existing output, validates its inputs, and checks image and partition sizes. Generic `.nds` files do not have a standard GBA BIOS slot; **BIOS embedded: no** is normal unless the exact reserved GBARunner slot exists.

The release contains source and instructions, not your Nintendo dump, BIOS, selected program, or generated `.bin`. A generated image includes Station-derived data and your selected program, so keep it private if the inputs are private. The first run may fetch the pinned [dspatch](https://github.com/Gericom/dspatch) source file, which the builder checks by hash.

## Credits

**Shinygati** developed the original sender firmware base used by [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). **shutterbug2000, Gericom, and Apache Thunder** developed the [HaxxStation exploit](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/). **Jaames and Robz8** created the graphics. **Gericom** also wrote dspatch. **FIX94** wrote the Wii DS ROM Sender framing reference. For the C5 and C6 radio work, see [GBARunner 3 Celio 1.3.0](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.3.0). The source notices are in `firmware_other/LICENSE` and `firmware_other/LICENSE-FIX94.txt`.

AI assistance was used in development and documentation. Hardware results are from hands-on tests.
