# DS Download Play Sender Generator

Build a DS Download Play sender for **ESP32-S3, original ESP32/ESP32S, ESP32-S2, ESP32-C3, ESP32-C5, or ESP32-C6**. Version **1.1.0** has one ZIP with a separate builder folder for each board family. Use your own **DS Download Station Volume 1 (USA)** dump, **16 KiB GBA BIOS**, and DS `.nds`; the builder creates a chip-specific `.bin` to [flash at address `0x0`](https://esptool.spacehuhn.com/).

The S3 sender began with **Shinygati's** original firmware base from [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator uses the later 1.2.5 Download Play transfer work. The C5 and C6 builders incorporate the radio settings from the [hardware-tested 1.3.0 senders](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.3.0). This is a separate, standalone generator project.

## Download and board choice

Get the **single `DS-Download-Play-Sender-Generator-v1.1.0.zip`** from the [v1.1.0 release](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator/releases/tag/v1.1.0). Extract the entire generator ZIP to a short, writable folder with no spaces in the full path, such as `C:\DSDownloadPlay`. ESP-IDF can fail to build projects in paths that contain spaces. Open **only the folder matching your board's chip**.

| Board | ZIP folder | File-picker `.nds` limit | File picker flash layout | Hardware status |
| --- | --- | --- | --- | --- |
| ESP32-S3 | `ESP32-S3/` | 4 MiB (4,194,304 bytes) | Fixed 8 MB | Tested on DS hardware |
| Original ESP32/ESP32S | `Original-ESP32/` | 2 MiB (2,097,152 bytes) | Automatic 4 MB | Tested on DS hardware |
| ESP32-S2 | `ESP32-S2/` | 3 MiB (3,145,728 bytes) | Selectable, starts at 8 MB | Tested on DS hardware |
| ESP32-C3 | `ESP32-C3/` | 4 MiB (4,194,304 bytes) | Selectable, starts at 8 MB | Tested on DS hardware |
| ESP32-C5 | `ESP32-C5/` | 4 MiB (4,194,304 bytes) | Selectable, starts at 4 MB | Tested on DS hardware |
| ESP32-C6 | `ESP32-C6/` | 4 MiB (4,194,304 bytes) | Selectable, starts at 4 MB | Tested on DS hardware |

The builders do not scan your board. Check the flash capacity in your board's specifications before building.

- **ESP32-S3** always uses an **8 MB** layout in the file picker. Use a board with at least 8 MB of flash for the full 4 MiB input range. For a 4 MB board, use the command line with `--flash-size 4MB` and a smaller program. The optional 16 MB layout also requires the command line (`--flash-size 16MB`).
- **Original ESP32/ESP32S** uses a **4 MB** layout automatically and accepts up to **2 MiB** in the file picker. On a confirmed 8 MB or 16 MB board, the command line supports up to 3 MiB with the matching layout. Those larger layouts linked successfully on a PC and have not been tested on hardware.
- **ESP32-S2, C3, C5, and C6** let you choose **4, 8, or 16 MB** in the file picker. Select your board's actual flash capacity. A full 4 MiB program on C3, C5, or C6 requires at least 8 MB of flash.

All six board families passed DS hardware tests. The limits above apply to the input file. The compiled app must also fit the space reserved for it in the selected flash layout. The builder reports an error if it exceeds that space. Individual programs may still fail to run after transfer.

No Station dump, BIOS, selected program, generated firmware, or cartridge data is included in the release. The [S3 source](builder_s3/), [original ESP32 source](builder_esp32/), [S2 source](builder_s2/), [C3 source](builder_c3/), [C5 source](builder_c5/), and [C6 source](builder_c6/) are separate. Their `README.md` files provide chip-specific details. The S3 and original ESP32 implementations retain their tested behavior. **This page and the [v1.1.0 release guide](docs/releases/v1.1.0.md) describe the current six-chip package**.

## Install the Windows build tools

You need Windows, [Python 3 for Windows](https://www.python.org/downloads/windows/) with Tkinter for the file picker, and **ESP-IDF 5.5.6** with support for your board's chip. ESP-IDF is Espressif's free compiler and build tools. You do not need to write code or use a command prompt for the normal file-picker path.

1. Download the **ESP-IDF v5.5.6 offline installer** [`esp-idf-tools-setup-offline-5.5.6.exe`](https://github.com/espressif/idf-installer/releases/download/offline-5.5.6/esp-idf-tools-setup-offline-5.5.6.exe) (about 1.6 GB) from [Espressif's v5.5.6 release](https://github.com/espressif/idf-installer/releases/tag/offline-5.5.6). The builders look for this exact version. If you already have it installed with support for your chip, skip to step 3.
2. Run the installer, keep the default `C:\Espressif` location and include support for your board's chip. The installer sets up the compiler, CMake, Ninja and the ESP-IDF Python environment. The builders look for the framework at `C:\Espressif\frameworks\esp-idf-v5.5.6`.
3. Install Python 3 for Windows if needed. The file picker uses a separate Python installation from ESP-IDF.

All firmware builds run on your PC. The first build needs internet access to download a [dspatch](https://github.com/Gericom/dspatch) source file unless the builder has already cached it. The builder checks its hash.

If ESP-IDF is elsewhere, set `IDF_PATH` to your `esp-idf-v5.5.6` folder and `IDF_TOOLS_PATH` to the tools root. For a local bundle, point `DSGBALINK_TOOLCHAINS` to a folder containing `esp-idf-v5.5.6` and `idf-tools`.

## Build and use

1. Open the folder for your chip in the extracted ZIP and keep its subfolders together. If you get a path error, try extracting the ZIP directly to `C:\DSDownloadPlay`.
2. Double-click **Build with my files.cmd** inside that folder. On S2, C3, C5, and C6, select your board's flash capacity.
3. Select your own **USA DS Download Station Volume 1** dump, **16 KiB GBA BIOS**, and DS `.nds`. Save to a **new** output `.bin` filename; do not choose an input file as the output. The first build may take several minutes.
4. [Flash the `.bin` at `0x0`](https://esptool.spacehuhn.com/) to the matching ESP32 chip using its serial/COM port. If your S3 board has two USB-C ports, use the one labeled **COM** to flash; after flashing and resetting, either port can power that board.
5. On the DS, open **DS Download Play**, select **HaxxStation**, and choose the program. On the original ESP32, S2, C3, C5, or C6, the menu may show the legacy description **GBARunner3 cartridge boot**; it still transfers the `.nds` selected during the build.

The builders check Station and BIOS hashes, program sections, flash partition and image sizes, and refuse to overwrite an existing output. Their logs are under each builder's `build/` folder. The requested BIOS is validated, but generic `.nds` files have no standard GBA BIOS location. **BIOS embedded: no** is normal unless the program contains the exact reserved GBARunner BIOS slot. The generated `.bin` includes your selected program and Station-derived data; keep it private if those inputs are private.

## Recovery and program compatibility

If HaxxStation does not connect to the sender Wi-Fi, a connection rarely drops while inside HaxxStation, or Download Play progress stops for **more than 15 seconds**, reset both the ESP32 and DS and retry. A failure that repeats at the same point after a reset may instead be a program compatibility issue.

A completed transfer does not guarantee that every DS program can run without a flashcart filesystem or loader. In the owner's S3 tests, [Flappy Bird DS](https://polymars.itch.io/flappy-bird-ds) finished transferring but black-screened after the final Nintendo logo; **FallingBird DS worked**. Flappy Bird's NitroFS files were present in the image, but it may expect a ROM path and storage from a loader; see the [NitroFS loader guide](https://blocksds.skylyrac.net/tutorial/intermediate/nitrofs/).

**Aperture Science DS** started to boot on the S3, then showed a white screen. The [installation guide](https://www.gamebrew.org/wiki/Aperture_Science_DS#Installation) requires NitroFS and recommends placing the `asds` folder beside the `.nds` file. The game creates that folder automatically if it is missing. Download Play may lack the file access the game expects, but the white screen alone does not establish the cause. Resetting will not solve a repeatable file-access requirement.

## Version history, credits, and notices

See the [changelog](CHANGELOG.md) and the versioned release guides: [v1.0.0](docs/releases/v1.0.0.md), [v1.0.1](docs/releases/v1.0.1.md), and [v1.1.0](docs/releases/v1.1.0.md). Published ZIPs remain on the [Releases page](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator/releases).

- **Shinygati** developed the original ESP32-S3 Download Play sender firmware base for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator also uses the later 1.2.5 transfer work.
- **shutterbug2000, Gericom, and Apache Thunder** developed the [HaxxStation exploit](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/). **Jaames and Robz8** created the graphics. **Gericom** also wrote [dspatch](https://github.com/Gericom/dspatch).
- **FIX94** wrote the Wii DS ROM Sender framing reference. The source notice files remain with each builder.

AI assistance was used during development and documentation. Hardware results come from hands-on testing.
