# DS Download Play Sender Generator

Build a DS Download Play sender for **ESP32-S3, original ESP32/ESP32S, ESP32-S2, ESP32-C3, ESP32-C5, or ESP32-C6**. Version **1.1.0** has one ZIP with a separate builder folder for each board family. Use your own **DS Download Station Volume 1 (USA)** dump, **16 KiB GBA BIOS**, and DS `.nds`; the builder creates a chip-specific `.bin` to [flash at address `0x0`](https://esptool.spacehuhn.com/).

The S3 sender began with **Shinygati's** original firmware base from [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator uses the later 1.2.5 Download Play transfer work. The C5 and C6 builders incorporate the radio settings from the [hardware-tested 1.3.0 senders](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.3.0). This is a separate, standalone generator project.

## Download and board choice

Get the **single `DS-Download-Play-Sender-Generator-v1.1.0.zip`** from the [v1.1.0 release](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator/releases/tag/v1.1.0). Extract the whole ZIP, then open **only the folder matching your board's chip**.

| Board | ZIP folder | File-picker `.nds` limit | Default flash layout | Hardware result |
| --- | --- | --- | --- | --- |
| ESP32-S3 | `ESP32-S3/` | 4 MiB (4,194,304 bytes) | 8 MB | Tested; builder preserved from v1.0.0 |
| Original ESP32/ESP32S | `Original-ESP32/` | 2 MiB (2,097,152 bytes) | Automatic 4 MB | Tested; builder preserved from v1.0.1 |
| ESP32-S2 | `ESP32-S2/` | 3 MiB (3,145,728 bytes) | 8 MB | Original S2 candidate tested |
| ESP32-C3 | `ESP32-C3/` | 4 MiB (4,194,304 bytes) | 8 MB | Original C3 candidate tested |
| ESP32-C5 | `ESP32-C5/` | 4 MiB (4,194,304 bytes) | 4 MB | Revised 1.3.0-radio candidate tested |
| ESP32-C6 | `ESP32-C6/` | 4 MiB (4,194,304 bytes) | 4 MB | Revised 1.3.0-radio candidate tested |

The owner confirmed DS hardware success with all six board families. These tests establish the tested sender and program paths, **not compatibility with every `.nds` or every flash capacity**. A small program can fit a smaller board; a program below the input limit can still exceed the selected flash layout's app partition. The builder reports that error rather than creating an oversized image. Choose the **actual** flash capacity of your board for S3/S2/C3/C5/C6; the builder does not scan it. The original ESP32 file picker deliberately uses a safe 4 MB layout without a size question. Its advanced command line supports a 3 MiB input on a known 8 MB or 16 MB board; that larger-layout path has only been linked locally.

No Station dump, BIOS, selected program, generated firmware, or cartridge data is included in the release. The [S3 source](builder_s3/), [original ESP32 source](builder_esp32/), [S2 source](builder_s2/), [C3 source](builder_c3/), [C5 source](builder_c5/), and [C6 source](builder_c6/) are separate. Their `README.md` files provide chip-specific details. The S3 and original ESP32 implementations retain their tested behavior. **This page and the [v1.1.0 release guide](docs/releases/v1.1.0.md) describe the current six-chip package**.

## Install the Windows build tools

You need Windows, [Python 3 for Windows](https://www.python.org/downloads/windows/) with Tkinter for the file picker, and **ESP-IDF 5.5.6** with support for your board's chip. ESP-IDF is Espressif's free compiler and build tools. You do not need to write code or use a command prompt for the normal file-picker path.

1. Open [Espressif's Windows installer page](https://dl.espressif.com/dl/esp-idf/) and download the small **Universal Online Installer**. The version-specific offline downloads on that page are different installers.
2. Run it, select **ESP-IDF v5.5.6**, and select support for your exact chip. Keep the default `C:\Espressif` location if convenient. The installer adds the compiler, CMake, Ninja, and ESP-IDF Python environment.
3. Install Python 3 for Windows if it is not already installed. The ESP-IDF Python environment is separate from the Python used to open the builder's file picker.

If ESP-IDF is elsewhere, the builders can use `IDF_PATH` and `IDF_TOOLS_PATH`, or `DSGBALINK_TOOLCHAINS` pointing to a folder containing `esp-idf-v5.5.6` and `idf-tools`. All firmware builds run on your PC. The first run may download a pinned [dspatch](https://github.com/Gericom/dspatch) source file; the builder checks its hash.

## Build and use

1. Extract the entire release ZIP anywhere on your PC. Open the folder matching your board chip. Keep its subfolders together.
2. Double-click **Build with my files.cmd** inside that folder. If it asks for flash capacity, choose your board's actual value.
3. Select your own **USA DS Download Station Volume 1** dump, **16 KiB GBA BIOS**, and DS `.nds`. Save to a **new** output `.bin` filename; do not choose an input file as the output. The first build may take several minutes.
4. [Flash the `.bin` at `0x0`](https://esptool.spacehuhn.com/) to the matching ESP32 chip using its serial/COM port. If your S3 board has two USB-C ports, use the one labeled **COM** to flash; after flashing and resetting, either port can power that board.
5. On the DS, open **DS Download Play**, select **HaxxStation**, and choose the program. On the original ESP32, S2, C3, C5, or C6, the menu may show the legacy description **GBARunner3 cartridge boot**; it still transfers the `.nds` selected during the build.

The builders check Station and BIOS hashes, program sections, flash partition and image sizes, and refuse to overwrite an existing output. Their logs are under each builder's `build/` folder. The requested BIOS is validated, but generic `.nds` files have no standard GBA BIOS location. **BIOS embedded: no** is normal unless the program contains the exact reserved GBARunner BIOS slot. The generated `.bin` includes your selected program and Station-derived data; keep it private if those inputs are private.

## Recovery and program compatibility

If HaxxStation does not connect to the sender Wi-Fi, a connection rarely drops while inside HaxxStation, or Download Play progress stops for **more than 15 seconds**, reset both the ESP32 and DS and retry. A failure that repeats at the same point after a reset may instead be a program compatibility issue.

A completed transfer does not guarantee that every DS program can run without a flashcart filesystem or loader. In the owner's S3 tests, [Flappy Bird DS](https://polymars.itch.io/flappy-bird-ds) finished transferring but black-screened after the final Nintendo logo; **FallingBird DS worked**. Flappy Bird's NitroFS files were present in the image, but it may expect a ROM path and storage from a loader; see the [NitroFS loader guide](https://blocksds.skylyrac.net/tutorial/intermediate/nitrofs/). **Aperture Science DS** began booting then white-screened. Its [installation instructions](https://www.gamebrew.org/wiki/Aperture_Science_DS#Installation) call for NitroFS and a neighboring `asds` folder, which Download Play does not supply. The screen alone does not prove the precise failing call. Resetting will not solve a repeatable file-access requirement.

## Version history, credits, and notices

See the [changelog](CHANGELOG.md) and the versioned release guides: [v1.0.0](docs/releases/v1.0.0.md), [v1.0.1](docs/releases/v1.0.1.md), and [v1.1.0](docs/releases/v1.1.0.md). Published ZIPs remain on the [Releases page](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator/releases).

- **Shinygati** developed the original ESP32-S3 Download Play sender firmware base for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator also uses the later 1.2.5 transfer work.
- **shutterbug2000, Gericom, and Apache Thunder** are credited for [HaxxStation](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/). **Gericom** also wrote [dspatch](https://github.com/Gericom/dspatch).
- **FIX94** wrote the Wii DS ROM Sender framing reference. The source notice files remain with each builder.

AI assistance was used during development and documentation. Hardware results come from hands-on testing.
