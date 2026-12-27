# DS Download Play Sender Generator 1.1.0

Version **1.1.0** adds separate standalone Download Play builders for **ESP32-S2, ESP32-C3, ESP32-C5, and ESP32-C6** alongside the existing **ESP32-S3** and **original ESP32/ESP32S** builders. The owner reports successful DS hardware tests for the original S2/C3 candidates and the revised C5/C6 candidates. The C5/C6 radio changes come from the hardware-tested [GBARunner 3 Celio 1.3.0 senders](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.3.0). The S3 and original ESP32 builder code and launchers remain byte-identical to the v1.0.1 ZIP; their guides now describe the current six-chip release.

## One ZIP, six independent builders

Download **`DS-Download-Play-Sender-Generator-v1.1.0.zip`** and extract it anywhere on a Windows PC. ZIP SHA-256: **`fc05d1695830c94b81362dfe79a51d4cc53616cdc8c3aa9b9a318d7c19761ff2`**. Open the folder matching your board chip and run **Build with my files.cmd**. The release contains source and instructions only; supply your own USA DS Download Station Volume 1 dump, 16 KiB GBA BIOS, and DS `.nds`.

| Board | ZIP folder | File-picker `.nds` limit | Initial flash layout | Hardware status |
| --- | --- | --- | --- | --- |
| ESP32-S3 | `ESP32-S3/` | 4 MiB | 8 MB | Tested in the earlier release; builder logic preserved |
| Original ESP32/ESP32S | `Original-ESP32/` | 2 MiB | Automatic 4 MB | Tested in v1.0.1; builder logic preserved |
| ESP32-S2 | `ESP32-S2/` | 3 MiB | 8 MB | Original candidate tested |
| ESP32-C3 | `ESP32-C3/` | 4 MiB | 8 MB | Original candidate tested |
| ESP32-C5 | `ESP32-C5/` | 4 MiB | 4 MB | Revised radio candidate tested |
| ESP32-C6 | `ESP32-C6/` | 4 MiB | 4 MB | Revised radio candidate tested |

S2/C3/C5/C6 retain their own chip-locked source, launchers, configuration, and guides. For S3/S2/C3/C5/C6, select the board's **actual** flash capacity. The original ESP32 file picker uses a safe 4 MB layout automatically; its advanced command line accepts up to 3 MiB on a confirmed 8 MB or 16 MB board, but that advanced path has only been linked locally. The input size limit is not a promise that the program fits every flash layout or runs after transfer.

## Install and use

Install [Python 3 for Windows](https://www.python.org/downloads/windows/) and [ESP-IDF v5.5.6](https://dl.espressif.com/dl/esp-idf/) for your exact ESP32 chip. Choose Espressif's **Universal Online Installer** and select **v5.5.6** in it. In the matching ZIP folder, run **Build with my files.cmd**, pick your own Station dump, BIOS, and program, and save a new `.bin`. [Flash it to the matching chip at `0x0`](https://esptool.spacehuhn.com/) through its serial/COM port. Open DS Download Play and select HaxxStation.

If HaxxStation does not connect, the link drops, or download progress stalls for more than 15 seconds, reset the ESP32 and DS. A program can still fail after a completed transfer if it requires files or loader services unavailable through Download Play. The [main guide](README.md), [bundle guide](BUNDLE_README_v1.1.0.md), and each chip's `README.md` explain setup and limits.

## Verification

- All 18 non-documentation files in `ESP32-S3/` and all 19 non-documentation files in `Original-ESP32/` match the public v1.0.1 ZIP byte for byte. Their `README.md` files received wording updates only.
- The S2 and C3 builders retain every tested candidate file except documentation and the GUI's hardware-status sentence. The same applies to the revised C5 and C6 candidates. No transfer, radio, memory layout, or flash setting was changed while integrating them.
- The release ZIP has **208 entries**: one top-level guide plus six independent source folders. Its contents were checked against the reviewed source. It contains no Nintendo dump, BIOS, selected `.nds`, or generated `.bin`. The documentation refresh changed only Markdown files.
- Hardware success applies to the tested sender paths. Maximum-size inputs, other programs, and the original ESP32 advanced layouts are not all hardware-tested.

## Credits

**Shinygati** developed the original sender base used by [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2). **shutterbug2000, Gericom, and Apache Thunder** are credited for [HaxxStation](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/); Gericom also wrote [dspatch](https://github.com/Gericom/dspatch). **FIX94** wrote the Wii DS ROM Sender framing reference. Source notices accompany the builders. AI assistance was used during development and documentation; hardware results come from hands-on testing.
