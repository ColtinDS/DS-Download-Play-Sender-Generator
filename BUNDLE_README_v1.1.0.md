# DS Download Play Sender Generator 1.1.0

This ZIP contains **six separate builders**. Open the folder matching the chip on your ESP32 board and read its `README.md` before double-clicking **Build with my files.cmd**.

| Board | Folder | File-picker `.nds` input limit | Initial flash layout |
| --- | --- | --- | --- |
| ESP32-S3 | `ESP32-S3/` | 4 MiB | 8 MB |
| Original ESP32/ESP32S | `Original-ESP32/` | 2 MiB | Automatic 4 MB |
| ESP32-S2 | `ESP32-S2/` | 3 MiB | 8 MB |
| ESP32-C3 | `ESP32-C3/` | 4 MiB | 8 MB |
| ESP32-C5 | `ESP32-C5/` | 4 MiB | 4 MB |
| ESP32-C6 | `ESP32-C6/` | 4 MiB | 4 MB |

All six board families have passed DS hardware tests with their tested sender paths. These results do not promise that every selected `.nds` will boot or that the maximum input fits every flash layout. For S3/S2/C3/C5/C6, select your board's **actual flash capacity**; the file picker does not scan the board. The original ESP32 file picker uses a safe 4 MB layout automatically. Its command line can select an 8 MB or 16 MB layout for a known larger board and then accepts up to 3 MiB; that advanced path has only been linked locally.

Install [Python 3 for Windows](https://www.python.org/downloads/windows/) and [ESP-IDF v5.5.6](https://dl.espressif.com/dl/esp-idf/) with support for your exact chip. On Espressif's download page choose the **Universal Online Installer**, then select **v5.5.6** inside it. Extract the whole ZIP anywhere, keep each builder's files together, and supply your own **DS Download Station Volume 1 (USA)** dump, **16 KiB GBA BIOS**, and DS `.nds`. None are included. Save the generated firmware to a **new** `.bin` path, then [flash it to the matching board at address `0x0`](https://esptool.spacehuhn.com/) using its serial/COM port.

On the original ESP32, S2, C3, C5, and C6, the DS menu may show the legacy description **GBARunner3 cartridge boot** even for another selected program. If HaxxStation does not connect, its connection drops, or a download stalls for more than 15 seconds, reset the ESP32 and DS and retry. A repeatable failure after transfer may mean the selected program needs files that Download Play does not provide. The [main project guide](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator) explains setup, recovery, program limits, credits, and source.

The generated `.bin` contains your selected program and Station-derived data; keep it private if those inputs are private. This ZIP contains source and instructions only. **Shinygati**, **shutterbug2000**, **Gericom**, **Apache Thunder**, and **FIX94** are credited in the main guide; source notices accompany each builder. AI assistance was used during development and documentation; hardware results come from hands-on tests.

The S3 and original ESP32 builder implementations come from earlier releases. Their guides, along with this bundle guide, describe the current six-chip v1.1.0 package.
