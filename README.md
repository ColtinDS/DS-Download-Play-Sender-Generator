# DS Download Play Sender Generator ESP-32S3

Build an **ESP32-S3 DS Download Play sender** for a Nintendo DS program you choose. Version **1.0.0** accepts your own USA DS Download Station Volume 1 dump, your own 16 KiB GBA BIOS, and a `.nds` file up to **4 MiB (4,194,304 bytes)**. It produces a merged ESP32-S3 firmware image to [flash at address `0x0`](https://esptool.spacehuhn.com/).

The ESP32-S3 sender began with **Shinygati's original Download Play firmware base** for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator uses the later transfer handling from the [1.2.5 ESP32-S3 sender](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.5), rebuilds the Download Play payload for the selected program, and links it locally. **This is a separate project and release**; it does not replace GBARunner 3 Celio.

The project owner tested the generator on a real DS and ESP32-S3 **using a USA DS Download Station Volume 1 dump** and reported that it works. There are intermittent connection and transfer stalls; the quick recovery steps are below. Local compilation also passed with both a 262,144-byte program and a structurally valid 4,194,304-byte test program. The maximum-size compile produced a 5,320,864-byte image for an 8 MB flash layout. A successful compile does not establish that every `.nds` will boot on DS hardware.

## Download

Get the **v1.0.0 ZIP** from [Releases](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator-ESP-32S3/releases/tag/v1.0.0). It contains the builder source, Windows launchers, firmware source, and a detailed [builder guide](builder/README.md). No Nintendo dump, BIOS, selected program, or prebuilt sender is distributed.

You can also inspect the [builder source](builder/) in this repository. The release ZIP is intended as the starting point for Windows users.

## Requirements

| Item | Requirement |
| --- | --- |
| Computer | Windows 11, [Python 3 for Windows](https://www.python.org/downloads/windows/) for the file picker, and **ESP-IDF 5.5.6** with ESP32-S3 support |
| Board | ESP32-S3; **8 MB or more flash** for the full 4 MiB program input range |
| Station | Your own **DS Download Station Volume 1 (USA)** dump, SHA-1 `f18b55f3e1259c03e10d0ecb549693b42905ceb5` |
| BIOS | Your own **16 KiB GBA BIOS**, SHA-1 `300c20df6731a33952ded8c436f7f186d25d3492` |
| Program | A DS `.nds` up to **4,194,304 bytes**, with valid ARM9 and ARM7 sections |

### Install the Windows build tools

ESP-IDF is Espressif's free software that turns the selected DS program into firmware for the ESP32-S3. You only need to install it; the builder runs the compiler for you. You do not need to write code or install an editor.

1. Open [Espressif's official ESP-IDF v5 Windows installer page](https://dl.espressif.com/dl/esp-idf/) and download the **Universal Online Installer**. Choose that small installer rather than an offline package for a different version.
2. Run the installer and select **ESP-IDF v5.5.6** and **ESP32-S3** support. Keep its framework and tools under `C:\Espressif` so the builder can find them automatically. Let the installer finish downloading its compiler, CMake, Ninja, and Python build environment. Do not select a newer ESP-IDF version just because it is offered first; this builder was tested with v5.5.6.
3. Install [Python 3 for Windows](https://www.python.org/downloads/windows/) for the builder's file picker. Its ESP-IDF Python environment is separate from the Python used to start the builder.

If ESP-IDF is already installed elsewhere, the builder can use `IDF_PATH` and `IDF_TOOLS_PATH`, or a toolchain bundle selected with `DSGBALINK_TOOLCHAINS`; see the [detailed builder guide](builder/README.md). Everything compiles on your PC. The first run may fetch a pinned HaxxStation patch source file from [Gericom's dspatch](https://github.com/Gericom/dspatch); the builder checks its hash.

## Quick start

1. Download and extract the release ZIP. Keep its files and subfolders together.
2. Double-click **Build with my files.cmd** in the extracted folder.
3. Choose the USA Station dump, BIOS, and program `.nds` when prompted.
4. Choose a new output `.bin` file and wait for the build result. The first full compile can take several minutes.
5. [Flash that `.bin` to your **ESP32-S3** at address **`0x0`**](https://esptool.spacehuhn.com/) with the ESP Web Tool or your usual local flashing tool. If your board has two USB-C ports, connect to the one labeled **COM** for flashing, then select its serial/COM port. After flashing and resetting the board, either USB-C port can power it.
6. On the DS, open **DS Download Play**, select HaxxStation, and choose the program.

The detailed [ZIP guide](builder/README.md) covers command-line use, flash size choices, BIOS slot behavior, logs, and privacy.

## If the connection stalls

The owner observed these intermittent quirks during hardware use:

| Symptom | Normal recovery |
| --- | --- |
| HaxxStation opens but does not connect to the sender Wi-Fi | Restart the ESP32-S3 and reset the DS, then retry. |
| The connection rarely drops while inside HaxxStation | Restart the ESP32-S3 and reset the DS, then reopen DS Download Play. |
| DS Download Play progress stops for **more than 15 seconds** | Reset the DS and ESP32-S3, then start Download Play again. |

These resets are the usual recovery for minor connection or download stalls. A program that repeatedly fails after resets may have a different compatibility or build issue; the 4 MiB input limit does not promise that every `.nds` runs through Download Play.

## Known program compatibility limit

Some `.nds` programs finish downloading and show the final Nintendo logo, then stop on a black screen. The tested [Flappy Bird DS](https://polymars.itch.io/flappy-bird-ds) did this; **FallingBird DS worked** in the owner's hardware test. Flappy Bird's NitroFS graphics and sound files were intact in the generated image; a likely cause is that it expects a loader that supplies the ROM path through `argv` and access to storage, which DS Download Play does not provide. See the [NitroFS loader guide](https://blocksds.skylyrac.net/tutorial/intermediate/nitrofs/). The builder does not adapt a program's file loading, and resetting the DS or ESP32-S3 will not resolve a repeatable startup failure of this kind.

**Aperture Science DS** also failed in the owner's Download Play test: it began booting, then showed a white screen. The [game's installation instructions](https://www.gamebrew.org/wiki/Aperture_Science_DS#Installation) say it requires NitroFS and an `asds` folder beside the `.nds` when run from a flashcart. Download Play does not provide that flashcart file environment, so a startup file-access failure is a plausible cause. The white screen alone does not identify the exact failing call. A successful transfer or initial boot does not establish that a program will run through Download Play.

## What the builder changes

The selected `.nds` is prepared for HaxxStation, packed with a menu and Station-derived assets, and compiled into an ESP32-S3 firmware image. The builder checks the input hashes, program sections, linker partition size, and final image size. It refuses to overwrite an existing output. Temporary patched and compiled files are removed after the build. The generated `.bin` contains your selected program and Station-derived assets, so keep it private if the inputs are private.

The requested BIOS is always validated. Generic `.nds` programs have no standard BIOS location. If the program has the **exact reserved GBARunner BIOS slot**, the builder fills it; otherwise the program is left unchanged and the result says **BIOS embedded: no**. There are no guessed binary patches.

## Platform plan

| Version | Sender boards | Status |
| --- | --- | --- |
| **1.0.0** | **ESP32-S3** | Released in this repository |
| Future update | ESP-32S, ESP32-S2, ESP32-C3, ESP32-C5, ESP32-C6 | Planned; separate images and hardware verification needed |

No date or compatibility claim is made for the planned ports. A firmware image must match the chip it was built for.

## Credits and source

- **Shinygati** developed the original ESP32-S3 Download Play sender firmware base for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). This generator builds on that base and the later 1.2.5 transfer work.
- **shutterbug2000, Gericom, and Apache Thunder** are credited for the [HaxxStation exploit](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/). Gericom also wrote the [dspatch Download Station patcher](https://github.com/Gericom/dspatch), which this builder ports to Python for the pinned patching path.
- **FIX94** wrote the Wii DS ROM Sender reference used for parts of the Download Play framing.
