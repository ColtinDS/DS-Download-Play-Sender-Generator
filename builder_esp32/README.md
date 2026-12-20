# DS Download Play Sender Generator for original ESP-32 / ESP-32S

Version **1.0.1** adds a separate builder for the original ESP-32 family chip (`esp32`). It uses your own **DS Download Station Volume 1 (USA)** dump, **16 KiB GBA BIOS**, and a DS `.nds` to create a merged sender firmware image. [Flash the generated `.bin` at address `0x0`](https://esptool.spacehuhn.com/) to an original ESP-32/ESP-32S board. The release ZIP also has an `ESP32-S3/` folder with its own [S3 builder](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator-ESP-32S3/blob/main/builder/README.md). This `Original-ESP32/` folder builds only for the original chip; S2, C3, C5, and C6 are not included.

The project owner's friend reported that the original ESP-32 **local test ZIP used for this release worked on real hardware using the automatic 4 MB file-picker path**. The exact program used in that test was not recorded, so the report does not establish that every `.nds` or the advanced larger-layout options work on hardware. The current source adds input-error handling and clearer labels after that test; transfer and timing logic is unchanged, and the refreshed source has been compiled locally but not hardware retested.

## What you need

- Windows 11 and [Python 3 for Windows](https://www.python.org/downloads/windows/) for the file picker.
- A local **ESP-IDF 5.5.6** installation with support for the original **ESP32** chip. ESP-IDF supplies the compiler and build tools; the builder runs them for you. No editor or coding is needed.
- An original ESP-32/ESP-32S board with at least **4 MB of flash** for the file picker's automatic 4 MB layout. The builder does not scan or detect your board's flash size.
- Your own **DS Download Station Volume 1 (USA)** dump, accepted SHA-1 `f18b55f3e1259c03e10d0ecb549693b42905ceb5`.
- Your own **16 KiB GBA BIOS**, accepted SHA-1 `300c20df6731a33952ded8c436f7f186d25d3492`.
- A DS `.nds` with valid ARM9 and ARM7 sections. The file picker accepts up to **2 MiB (2,097,152 bytes)**. The command line accepts up to **3 MiB (3,145,728 bytes)** only with an explicitly selected 8 MB or 16 MB layout on a board known to have that much flash.

No Station dump, BIOS, selected program, generated firmware, or game ROM is included. Building happens on your PC. On first use, the builder may fetch a pinned HaxxStation patch source file from [Gericom's dspatch](https://github.com/Gericom/dspatch) and verifies its hash.

## Install ESP-IDF on Windows

1. Open [Espressif's ESP-IDF v5 Windows installer page](https://dl.espressif.com/dl/esp-idf/) and download the small **Universal Online Installer** near the top. The version-specific **Offline Installers** listed there (currently including v5.5.7) are different downloads. [Espressif says the online installer lets you select from available releases](https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/get-started/windows-setup.html).
2. Run the online installer. On its ESP-IDF version screen choose **v5.5.6**, then choose original **ESP32** chip support and install the framework and tools under `C:\Espressif`. Allow its compiler, CMake, Ninja, and Python build environment to finish installing. This builder looks for `esp-idf-v5.5.6` and was locally compiled with that version; a newer default version is not a substitute.
3. Install [Python 3 for Windows](https://www.python.org/downloads/windows/) if needed to open the file picker. This is separate from ESP-IDF's own Python build environment.

The builder automatically checks `C:\Espressif\frameworks\esp-idf-v5.5.6` and tools under `C:\Espressif`. If you already installed ESP-IDF elsewhere, set `IDF_PATH` to its `esp-idf-v5.5.6` folder and `IDF_TOOLS_PATH` to the matching tools root. A local bundle containing `esp-idf-v5.5.6` and `idf-tools` can be selected with `DSGBALINK_TOOLCHAINS`.

## Build with the file picker

1. Extract the entire v1.0.1 ZIP anywhere on your Windows PC, then open `Original-ESP32/`. Keep its subfolders together.
2. Double-click **Build with my files.cmd**. It goes directly to your files: there is **no chip or flash-size question** and no board scan. It always builds a 4 MB flash layout for the original ESP-32.
3. Choose your USA Download Station `.nds`, your GBA BIOS, and the `.nds` program to send. If the program exceeds 2 MiB, the builder explains the limit before asking for an output path.
4. Choose a **new** output `.bin` path. The builder refuses to overwrite an existing file.
5. Wait for **Build complete**. The first compile can take several minutes. If it fails, the log is in `build\last-build.log`.

The result shows the image size, SHA-256, and whether a reserved BIOS slot was filled. Invalid program metadata produces an error instead of leaving the build window waiting. A completed build is a linked and merged firmware image; each selected program still needs a DS hardware test.

## Flash and use

[Flash the generated `.bin` to the original ESP-32 chip at address **`0x0`**](https://esptool.spacehuhn.com/) with the ESP Web Tool or your usual local ESP flashing tool. Power the board, open **DS Download Play** on the DS, select HaxxStation, then choose the program from its menu. A program's own startup, storage, and hardware requirements still apply after transfer.

The S3 owner has observed occasional connection and transfer stalls: HaxxStation may not connect to the sender Wi-Fi, the connection may rarely drop inside HaxxStation, or Download Play progress may stop for more than 15 seconds. If something similar happens with the original ESP-32, restart the ESP-32 and reset the DS before retrying. This is a recovery step, not a claim that those quirks were observed in the friend's original ESP-32 test.

## Program size and advanced command line

The file picker uses the conservative 4 MB layout and a 2 MiB `.nds` limit. A local **linker probe** with a 3 MiB synthetic embedded asset produced a 3,896,272-byte app inside that layout's 4,128,768-byte app partition. The probe did not run on DS hardware and does not guarantee that every 2 MiB program will start.

If you know your original ESP-32 board has **at least 8 MB of flash**, the command line can select a larger layout. Run **Build CLI.cmd** from the extracted folder, supplying your own local paths:

```powershell
& '.\Build CLI.cmd' --station 'C:\path\to\station.nds' --bios 'C:\path\to\bios.bin' --nds 'C:\path\to\program.nds' --output 'C:\path\to\sender.bin' --chip esp32 --flash-size 8MB
```

`--flash-size` also accepts `16MB` for a board known to have at least 16 MB. The original ESP-32 `.nds` limit remains **3 MiB** even with more board flash: a 4 MiB synthetic input overflowed the firmware's fixed read-only flash linker region. The 3 MiB input linked locally in an 8 MB layout; that larger-layout path has not been separately confirmed on DS hardware. Do not choose 8 MB or 16 MB merely to bypass an error on a board with less flash.

## BIOS use and compatibility

The BIOS is validated because it is one of the requested inputs. A generic `.nds` has no standard GBA BIOS location. If the selected program contains the exact reserved 16 KiB BIOS slot used by the GBARunner source template, the builder fills it and reports **BIOS embedded: yes**. Otherwise it leaves the `.nds` unchanged and reports **BIOS embedded: no**. It does not guess a location or patch unrelated program bytes.

The owner observed that Flappy Bird DS transferred on S3 but black-screened after the final Nintendo logo; FallingBird DS worked on S3. Aperture Science DS began booting on S3 but then white-screened. See the [main README's compatibility discussion](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator-ESP-32S3#known-program-compatibility-limit). Those program-specific results have not been confirmed on the original ESP-32. An input-size check does not guarantee program compatibility.

## Credits

The original ESP-32 sender source comes from the 1.2.5 Download Play work built on **Shinygati's** sender base for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). **shutterbug2000, Gericom, and Apache Thunder** are credited for [HaxxStation](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/); Gericom also made [dspatch](https://github.com/Gericom/dspatch). **FIX94** wrote the Wii DS ROM Sender framing reference used in the sender implementation.
