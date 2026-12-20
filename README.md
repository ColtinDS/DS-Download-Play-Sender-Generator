# DS Download Play Sender Generator for ESP32-S3 and original ESP-32

Build a DS Download Play sender for an **ESP32-S3** or the **original ESP-32/ESP-32S**. Version **1.0.1** has one ZIP containing a separate builder folder for each chip. Each accepts your own USA DS Download Station Volume 1 dump, 16 KiB GBA BIOS, and DS `.nds`, then creates a firmware image for [flashing at address `0x0`](https://esptool.spacehuhn.com/). Use the folder that matches the chip on your board.

The ESP32-S3 sender began with **Shinygati's original Download Play firmware base** for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator uses the later transfer handling from the [1.2.5 ESP32-S3 sender](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.5), rebuilds the Download Play payload for the selected program, and links it locally. **This is a separate project and release**; it does not replace GBARunner 3 Celio.

The project owner tested the S3 builder on a real DS and ESP32-S3 **using a USA DS Download Station Volume 1 dump**. The owner's friend confirmed that the [original ESP-32 test builder](builder_esp32/README.md) works on original ESP-32 hardware using its **automatic 4 MB file-picker path**. The current 1.0.1 source adds input-error handling and clearer sender labels after those tests; the transfer and timing logic is unchanged, and the refreshed source has only been compiled locally. The exact `.nds` used in the friend's test was not recorded; the 8 MB and 16 MB command-line paths have only been linked locally. The S2, C3, C5, and C6 versions still need hardware tests and are not included in this release. A successful compile does not establish that every `.nds` will boot on DS hardware.

## Download

Get the **v1.0.1 release** from [Releases](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator-ESP-32S3/releases/tag/v1.0.1). Download its **one ZIP**, `DS-Download-Play-Sender-Generator-ESP32-S3-and-Original-ESP32-v1.0.1.zip`. After extraction, choose one of its two builder folders:

| Board chip | Folder and guide | File picker `.nds` limit | Advanced command-line `.nds` limit |
| --- | --- | --- | --- |
| ESP32-S3 | `ESP32-S3/`; [S3 guide](builder/README.md) | Up to 4 MiB with an 8 MB or larger board | Up to 4 MiB |
| Original ESP-32/ESP-32S | `Original-ESP32/`; [original ESP-32 guide](builder_esp32/README.md) | Up to 2 MiB with its automatic 4 MB layout | Up to 3 MiB with an explicitly selected 8 MB or 16 MB layout on a board known to have that flash capacity |

The S3 transfer and timing logic is unchanged from v1.0.0; its current source reports malformed inputs and labels the selected program more clearly. The original ESP-32 builder cannot accept a 4 MiB `.nds`, even with more flash. No Nintendo dump, BIOS, selected program, or prebuilt sender is distributed. You can inspect the [S3 source](builder/) and [original ESP-32 source](builder_esp32/) in this repository.

## Requirements

| Item | Requirement |
| --- | --- |
| Computer | Windows 11, [Python 3 for Windows](https://www.python.org/downloads/windows/) for the file picker, and **ESP-IDF 5.5.6** with support for your board's chip |
| Board | ESP32-S3 or original ESP-32/ESP-32S; the original file picker uses a 4 MB layout, while the S3 needs **8 MB or more flash** for the full 4 MiB input range |
| Station | Your own **DS Download Station Volume 1 (USA)** dump, SHA-1 `f18b55f3e1259c03e10d0ecb549693b42905ceb5` |
| BIOS | Your own **16 KiB GBA BIOS**, SHA-1 `300c20df6731a33952ded8c436f7f186d25d3492` |
| Program | A DS `.nds` with valid ARM9 and ARM7 sections; the S3 file picker accepts up to **4,194,304 bytes**, and the original ESP-32 file picker accepts up to **2,097,152 bytes** |

### Install the Windows build tools

ESP-IDF is Espressif's free software that turns the selected DS program into firmware for your ESP32. You only need to install it; the builder runs the compiler for you. You do not need to write code or install an editor.

1. Open [Espressif's official ESP-IDF v5 Windows installer page](https://dl.espressif.com/dl/esp-idf/). Near the top, download the small **Universal Online Installer**. The page also lists version-specific **Offline Installers** (currently including v5.5.7); those are different downloads. [Espressif says the online installer lets you select from available releases](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/get-started/windows-setup.html).
2. Run the online installer. On its ESP-IDF version screen choose **v5.5.6**, then choose support for your board's chip: **ESP32-S3** or the original **ESP32**. Keep its framework and tools under `C:\Espressif` so the builders can find them automatically. Let the installer finish downloading its compiler, CMake, Ninja, and Python build environment. These builders require the `esp-idf-v5.5.6` framework folder and were tested with v5.5.6; a newer default version is not a substitute.
3. Install [Python 3 for Windows](https://www.python.org/downloads/windows/) for the builder's file picker. Its ESP-IDF Python environment is separate from the Python used to start the builder.

If ESP-IDF is already installed elsewhere, the builder can use `IDF_PATH` and `IDF_TOOLS_PATH`, or a toolchain bundle selected with `DSGBALINK_TOOLCHAINS`; see the guide for your chip. Everything compiles on your PC. The first run may fetch a pinned HaxxStation patch source file from [Gericom's dspatch](https://github.com/Gericom/dspatch); the builder checks its hash.

## Quick start

1. Download the single v1.0.1 ZIP and extract the whole ZIP. Open `ESP32-S3` or `Original-ESP32` according to your board chip; keep each folder's files and subfolders together.
2. Double-click **Build with my files.cmd** inside that chip's folder.
3. Choose the USA Station dump, BIOS, and program `.nds` when prompted.
4. Choose a new output `.bin` file and wait for the build result. The first full compile can take several minutes.
5. [Flash that `.bin` to the matching chip at address **`0x0`**](https://esptool.spacehuhn.com/) with the ESP Web Tool or your usual local flashing tool. If your S3 board has two USB-C ports, connect to the one labeled **COM** for flashing, then select its serial/COM port. After flashing and resetting that board, either USB-C port can power it.
6. On the DS, open **DS Download Play**, select HaxxStation, and choose the program.

The [S3 guide](builder/README.md) and [original ESP-32 guide](builder_esp32/README.md) cover command-line use, size limits, BIOS slot behavior, logs, and privacy. The original ESP-32 file picker does not ask for flash size or scan the board. Its command line has an advanced 8 MB or 16 MB option for confirmed larger boards, with a 3 MiB `.nds` limit from the firmware's linker region. That larger-layout path has only been linked locally.

## If the connection stalls

The owner observed these intermittent quirks on the S3 during hardware use:

| Symptom | Normal recovery |
| --- | --- |
| HaxxStation opens but does not connect to the sender Wi-Fi | Restart the ESP32-S3 and reset the DS, then retry. |
| The connection rarely drops while inside HaxxStation | Restart the ESP32-S3 and reset the DS, then reopen DS Download Play. |
| DS Download Play progress stops for **more than 15 seconds** | Reset the DS and ESP32-S3, then start Download Play again. |

These resets are the usual recovery for minor connection or download stalls. A program that repeatedly fails after resets may have a different compatibility or build issue. The size limit for either builder does not promise that every `.nds` runs through Download Play.

## Known program compatibility limit

Some `.nds` programs finish downloading and show the final Nintendo logo, then stop on a black screen. The tested [Flappy Bird DS](https://polymars.itch.io/flappy-bird-ds) did this; **FallingBird DS worked** in the owner's S3 hardware test. Flappy Bird's NitroFS graphics and sound files were intact in the generated image; a likely cause is that it expects a loader that supplies the ROM path through `argv` and access to storage, which DS Download Play does not provide. See the [NitroFS loader guide](https://blocksds.skylyrac.net/tutorial/intermediate/nitrofs/). The builder does not adapt a program's file loading, and resetting the DS or ESP32 will not resolve a repeatable startup failure of this kind. Those program results have not been confirmed on the original ESP-32 builder.

**Aperture Science DS** also failed in the owner's S3 Download Play test: it began booting, then showed a white screen. The [game's installation instructions](https://www.gamebrew.org/wiki/Aperture_Science_DS#Installation) say it requires NitroFS and an `asds` folder beside the `.nds` when run from a flashcart. Download Play does not provide that flashcart file environment, so a startup file-access failure is a plausible cause. The white screen alone does not identify the exact failing call. A successful transfer or initial boot does not establish that a program will run through Download Play.

## What the builder changes

The selected `.nds` is prepared for HaxxStation, packed with a menu and Station-derived assets, and compiled into firmware for the selected chip. Each builder checks the input hashes, program sections, linker partition size, and final image size. It refuses to overwrite an existing output. Temporary patched and compiled files are removed after the build. The generated `.bin` contains your selected program and Station-derived assets, so keep it private if the inputs are private.

The requested BIOS is always validated. Generic `.nds` programs have no standard BIOS location. If the program has the **exact reserved GBARunner BIOS slot**, the builder fills it; otherwise the program is left unchanged and the result says **BIOS embedded: no**. There are no guessed binary patches.

## Platform plan

| Version | Sender boards | Status |
| --- | --- | --- |
| **1.0.0** | **ESP32-S3** | Released in this repository |
| **1.0.1** | **Original ESP-32/ESP-32S** | Separate builder added; friend-confirmed hardware use |
| Future update | ESP32-S2, ESP32-C3, ESP32-C5, ESP32-C6 | Local candidates; hardware verification needed before release |

No date or compatibility claim is made for the planned ports. A firmware image must match the chip it was built for.

## Credits and source

- **Shinygati** developed the original ESP32-S3 Download Play sender firmware base for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator builds on that base and the later 1.2.5 transfer work.
- **shutterbug2000, Gericom, and Apache Thunder** are credited for the [HaxxStation exploit](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/). Gericom also wrote the [dspatch Download Station patcher](https://github.com/Gericom/dspatch), which this builder ports to Python for the pinned patching path.
- **FIX94** wrote the Wii DS ROM Sender reference used for parts of the Download Play framing.
