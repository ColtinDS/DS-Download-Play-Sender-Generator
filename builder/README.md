# DS Download Play Sender Generator ESP-32S3

This Windows **ESP32-S3** builder first released in v1.0.0 and is included in the v1.0.1 ZIP beside a separate original ESP-32 builder. Select your own **DS Download Station Volume 1 (USA)** dump, **16 KiB GBA BIOS**, and a `.nds` file no larger than **4 MiB (4,194,304 bytes)**. The builder creates a merged ESP32-S3 `.bin` for [flashing at address `0x0`](https://esptool.spacehuhn.com/).

The sender starts from **Shinygati's ESP32-S3 Download Play firmware base** in [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2) and uses transfer handling from its **1.2.5 ESP32-S3 builder**. This generator changes the advertised program description, rebuilds the embedded Download Play assets for the selected `.nds`, and uses an 8 MB flash layout by default. The original Celio project and release are separate.

## What you need

- Windows 11 and [Python 3 for Windows](https://www.python.org/downloads/windows/) for the file picker.
- **ESP-IDF 5.5.6** with ESP32-S3 support. This is Espressif's free compiler and build-tool package. The builder runs it for you; no coding or editor is required.
- An ESP32-S3 board with **at least 8 MB of flash** to allow the full 4 MiB `.nds` input range. The command line can target 4 MB flash for smaller programs or 16 MB flash for larger boards. Check your actual board capacity before flashing.
- Your own DS Download Station Volume 1 (USA) dump. The accepted SHA-1 is `f18b55f3e1259c03e10d0ecb549693b42905ceb5`.
- Your own 16 KiB GBA BIOS. The accepted SHA-1 is `300c20df6731a33952ded8c436f7f186d25d3492`.
- A DS `.nds` program up to 4 MiB. Its ARM9 and ARM7 sections must be valid.

No Station dump, BIOS, selected program, completed sender firmware, or game ROM is included in this ZIP. The first build may download Gericom's **pinned HaxxStation patch source** and verifies its hash before using it. Building and compiling happen on your PC.

### Getting ESP-IDF on Windows

1. Visit [Espressif's official ESP-IDF v5 Windows installer page](https://dl.espressif.com/dl/esp-idf/) and download the small **Universal Online Installer** near the top. The version-specific **Offline Installers** listed on the same page (currently including v5.5.7) are different downloads. [Espressif says the online installer lets you select from available releases](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/get-started/windows-setup.html).
2. Run the online installer. On its ESP-IDF version screen choose **v5.5.6**, then choose **ESP32-S3** support and install the framework and tools under `C:\Espressif`. Allow the downloads to finish. The builder looks for `esp-idf-v5.5.6`; do not accept a newer default version.
3. Install [Python 3 for Windows](https://www.python.org/downloads/windows/) if needed for **Build with my files.cmd**. The ESP-IDF installer also provides a separate Python environment for compilation.

The builder automatically looks for `C:\Espressif\frameworks\esp-idf-v5.5.6` and the tools installed under `C:\Espressif`. If you already installed them elsewhere, set `IDF_PATH` to the `esp-idf-v5.5.6` folder and `IDF_TOOLS_PATH` to the matching tools root, or set `DSGBALINK_TOOLCHAINS` to a folder containing both `esp-idf-v5.5.6` and `idf-tools`.

## Build with the file picker

1. Extract the whole ZIP to a folder on your PC. Keep its subfolders together.
2. Double-click **Build with my files.cmd**.
3. Pick the USA Download Station `.nds`, your GBA BIOS, and the `.nds` you want to send.
4. Choose a **new** output `.bin` path. The builder refuses to overwrite an existing file.
5. Wait for **Build complete**. A full first compile can take several minutes. The window stays open and the log is written to `build\last-build.log`.

The result dialog shows the image size, SHA-256, and whether a BIOS slot was filled. Invalid program metadata now produces an error instead of leaving the build window waiting. A completed build is a linked and merged firmware image; it has not been tested on your DS simply because compilation succeeded.

## Flash and use

[Flash the generated `.bin` to the **matching ESP32-S3** at address **`0x0`**](https://esptool.spacehuhn.com/) using the ESP Web Tool or your usual local ESP flashing tool. If your board has two USB-C ports, use the one labeled **COM** for flashing and select its serial/COM port. After flashing and resetting the board, either USB-C port can power it. Do not flash an ESP32-S3 image to an ESP-32, S2, C3, C5, or C6.

Power the S3, open **DS Download Play** on the DS, select the advertised HaxxStation sender, then choose the program from its menu. A program's own startup, memory, storage, or hardware requirements still apply after transfer. The 4 MiB limit is an **input size limit**, not a guarantee that every `.nds` will boot through Download Play.

## Common recovery steps

The project owner hardware-tested this generator **using a USA DS Download Station Volume 1 dump** and reported successful transfers. The current source adds input-error handling and clearer labels after that test, with transfer and timing logic unchanged; it has been compiled locally but not hardware retested. These intermittent quirks remain:

| What you see | Quick recovery |
| --- | --- |
| HaxxStation opens but does not connect to the sender Wi-Fi | Normally restart the ESP32-S3, reset the DS, and try again. |
| The connection rarely drops while inside HaxxStation | Restart the ESP32-S3 and reset the DS, then reopen DS Download Play. |
| The DS Download Play download stops advancing for **more than 15 seconds** | Normally reset both the DS and ESP32-S3, then restart Download Play. |

These are retry steps for intermittent connection or transfer stalls. They do not prove a particular `.nds` is compatible. If a program repeatedly black-screens after the final Nintendo logo, see the compatibility limit below; the build log only covers compilation, not the program's runtime.

## Known program compatibility limit

Some `.nds` programs finish downloading and show the final Nintendo logo, then stop on a black screen. The tested [Flappy Bird DS](https://polymars.itch.io/flappy-bird-ds) did this; **FallingBird DS worked** in the owner's hardware test. Flappy Bird's NitroFS graphics and sound files were intact in the generated image; a likely cause is that it expects a loader that supplies the ROM path through `argv` and access to storage, which DS Download Play does not provide. See the [NitroFS loader guide](https://blocksds.skylyrac.net/tutorial/intermediate/nitrofs/). The builder does not adapt a program's file loading, and resetting the DS or ESP32-S3 will not resolve a repeatable startup failure of this kind.

**Aperture Science DS** also failed in the owner's Download Play test: it began booting, then showed a white screen. The [game's installation instructions](https://www.gamebrew.org/wiki/Aperture_Science_DS#Installation) say it requires NitroFS and an `asds` folder beside the `.nds` when run from a flashcart. Download Play does not provide that flashcart file environment, so a startup file-access failure is a plausible cause. The white screen alone does not identify the exact failing call. A successful transfer or initial boot does not establish that a program will run through Download Play.

## How the BIOS input is used

The BIOS is always validated because it is one of the requested inputs. A generic `.nds` has **no standard location for a GBA BIOS**. If the selected program has the exact reserved 16 KiB BIOS slot used by the GBARunner source template, the builder fills that slot. Otherwise, it leaves the `.nds` bytes unchanged and reports **BIOS embedded: no**. The builder does not guess a location or patch an unrelated program.

## Command line

Run **Build CLI.cmd** from this folder if you want to specify paths directly:

```powershell
& '.\Build CLI.cmd' --station 'C:\path\to\station.nds' --bios 'C:\path\to\bios.bin' --nds 'C:\path\to\program.nds' --output 'C:\path\to\sender.bin' --flash-size 8MB
```

The `--flash-size` choices are `4MB`, `8MB`, and `16MB`. The ESP-IDF linker checks that the generated app fits its partition. When using a toolchain bundle, the builder temporarily maps its discovered location to an available drive letter for the Windows Xtensa compiler, regardless of where you extract the ZIP. It removes that mapping when the build ends. An installed `C:\Espressif` toolchain does not need the mapping.

## Source, privacy, and roadmap

The original ESP32-S3 sender firmware base was developed by **Shinygati** for [GBARunner 3 Celio 1.2.2 Download Play](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2); this generator uses its later [1.2.5 transfer logic](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.5). The original [HaxxStation announcement](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/) credits **shutterbug2000, Gericom, and Apache Thunder** for the exploit. **Gericom** also made the [dspatch patcher](https://github.com/Gericom/dspatch), ported here to Python for the pinned patching path. **FIX94** wrote the Wii DS ROM Sender reference used for parts of the Download Play framing.

Build inputs and generated firmware stay on the local PC. The temporary patched program and compiled files are removed when the build completes. The generated `.bin` contains the selected program and Station-derived assets, so keep it private if those inputs are private. The clean release ZIP contains source and instructions only.

Version 1.0.0 released this **ESP32-S3** builder. The v1.0.1 ZIP includes this S3 builder and a separate, friend-tested **original ESP-32/ESP-32S** builder in its `Original-ESP32/` folder. ESP32-S2, ESP32-C3, ESP32-C5, and ESP32-C6 remain unreleased local candidates that need hardware tests. No date is promised for those ports.
