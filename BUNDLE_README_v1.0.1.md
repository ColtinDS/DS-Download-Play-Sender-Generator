# DS Download Play Sender Generator 1.0.1

This ZIP contains **both released builders**. Open the folder that matches the chip printed on your ESP32 board:

| Board chip | Open this folder | File-picker `.nds` limit |
| --- | --- | --- |
| ESP32-S3 | `ESP32-S3/` | Up to 4 MiB on a board with at least 8 MB flash |
| Original ESP-32/ESP-32S | `Original-ESP32/` | Up to 2 MiB with the automatic 4 MB layout |

Inside that folder, read its `README.md`, then double-click **Build with my files.cmd**. The builders need your own USA DS Download Station Volume 1 dump, 16 KiB GBA BIOS, and DS `.nds`; none are included. Install Python 3 for Windows and ESP-IDF **v5.5.6** with support for your board's chip. On [Espressif's Windows installer page](https://dl.espressif.com/dl/esp-idf/), choose the small **Universal Online Installer** near the top, then select **v5.5.6** inside it. The version-specific offline downloads on that page are different installers. Each builder keeps its files and build output in its own folder.

The original ESP-32 builder has an advanced command-line option for a board known to have 8 MB or 16 MB flash. Its `.nds` limit is then **3 MiB**, not 4 MiB. This larger-layout option has only been linked locally. The **current original ESP-32 4 MB file-picker path** and the S3 builder have both been hardware-tested; a FallingBird image built from this v1.0.1 release was confirmed working on an original ESP32/ESP32S. A selected program may still fail after transfer if it needs files or a loader that DS Download Play does not provide.

Every file in the S3 folder matches the v1.0.0 S3 ZIP byte for byte. Its preserved README therefore describes original ESP-32 support as a future update; that support is included in this v1.0.1 ZIP under `Original-ESP32/`. The two builders produce different firmware; flash only the image built for your board chip at [address `0x0`](https://esptool.spacehuhn.com/). The [main project guide](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator) explains setup, known program limits, credits, and recovery steps.

## AI assistance

This generator used AI assistance during development and documentation. The hardware results reported here come from hands-on testing.
