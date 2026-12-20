# DS Download Play Sender Generator 1.0.1

Version **1.0.1** adds a separate Download Play sender builder for the **original ESP-32/ESP-32S**. The owner's friend confirmed that the original chip's **automatic 4 MB file-picker path works on DS hardware** using the local test ZIP (SHA-256 `4279e9c5066de4e25e65eaee5e47b071c22e7267f8ee7d659a9ea197dee6759a`) that this release is based on. The exact `.nds` used was not recorded. The current source adds input-error handling and clearer labels after the hardware tests; the transfer and timing logic is unchanged. The refreshed source has been compiled locally, not hardware retested.

## One ZIP with both builders

Download the single release asset, `DS-Download-Play-Sender-Generator-ESP32-S3-and-Original-ESP32-v1.0.1.zip`, and extract it. Its folders are:

ZIP SHA-256: `40e7fe07b7fc3e1269853ae7694b0c7952a1cfa687feee6829d40f5b83f71f14`.

| Board | Folder | `.nds` limit | Status |
| --- | --- | --- | --- |
| ESP32-S3 | `ESP32-S3/` | Up to 4 MiB | Based on the owner-tested S3 builder; updated input errors, labels, and guide |
| Original ESP-32/ESP-32S | `Original-ESP32/` | 2 MiB in the file picker; 3 MiB with an advanced 8 MB or 16 MB command-line layout | Separate builder; friend-tested with its automatic 4 MB file picker |

Each folder contains its own source, guide, and Windows launchers. Open the folder matching the chip on your board and run **Build with my files.cmd** there. The ZIP contains no DS Download Station dump, GBA BIOS, selected `.nds`, generated firmware, or cartridge data. The [main README](README.md) links the [S3 guide](builder/README.md) and [original ESP-32 guide](builder_esp32/README.md).

## Original ESP-32 use

Install [Python 3 for Windows](https://www.python.org/downloads/windows/) and [ESP-IDF v5.5.6](https://dl.espressif.com/dl/esp-idf/) with original **ESP32** chip support. On Espressif's download page choose the small **Universal Online Installer**, then select **v5.5.6** inside it; the version-specific offline downloads are different installers. Extract the release ZIP anywhere on your Windows PC, open `Original-ESP32/`, then double-click **Build with my files.cmd**. Select your own USA DS Download Station Volume 1 `.nds`, 16 KiB GBA BIOS, and program `.nds`. The file picker asks for no chip or flash-size selection and does not scan the board. It uses a **4 MB layout** and accepts programs up to **2 MiB (2,097,152 bytes)**. [Flash the generated `.bin` at address `0x0`](https://esptool.spacehuhn.com/) to an original ESP-32 board.

If a board is known to have at least 8 MB or 16 MB of flash, the command line can explicitly select that layout and accept an original ESP-32 `.nds` up to **3 MiB (3,145,728 bytes)**. That larger-layout path linked locally but has not been confirmed in the friend's hardware test. A 4 MiB synthetic input overflowed the original ESP-32 firmware's fixed read-only flash linker region, so more board flash does not raise the 3 MiB program limit.

## Verification and limits

- The `Original-ESP32/` folder is derived from the exact local test candidate identified by the owner. Its chip target, 4 MB layout, transfer logic, and timing are preserved. The refreshed package reports malformed inputs clearly, corrects diagnostic labels and direct-call defaults, and excludes unrelated chip sources.
- The S3 transfer and timing logic in `ESP32-S3/` remains unchanged from v1.0.0. The refreshed package reports malformed inputs clearly and updates its diagnostic labels and guide. The original v1.0.0 ZIP SHA-256 is `0a37f502ff98b18209d84295893273b20f1850da30090144d1f466c426ffb502`.
- A local 4 MB layout linker probe with a synthetic 3 MiB embedded asset produced a 3,896,272-byte app inside a 4,128,768-byte app partition. This compile/link probe was not a DS hardware test of that asset.
- A successful transfer does not guarantee that every DS program starts through Download Play. The owner observed Flappy Bird DS black-screening, FallingBird DS working, and Aperture Science DS white-screening in S3 tests; those program results have not been confirmed on the original ESP-32.
- S2, C3, C5, and C6 remain local test candidates and are **not** included in this release.

## Credits

The original ESP-32 sender uses the 1.2.5 Download Play work built on **Shinygati's** base from [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). **shutterbug2000, Gericom, and Apache Thunder** are credited for [HaxxStation](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/); Gericom also made [dspatch](https://github.com/Gericom/dspatch). **FIX94** wrote the Wii DS ROM Sender framing reference.
