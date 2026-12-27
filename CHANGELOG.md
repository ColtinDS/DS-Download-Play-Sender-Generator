# Changelog

## 1.1.0

- Added separate ESP32-S2, ESP32-C3, ESP32-C5, and ESP32-C6 standalone builders in the single six-chip release ZIP. The original S2 and C3 builds and the revised C5 and C6 builds passed DS hardware tests.
- Brought the revised C5/C6 radio startup and transmit settings from the hardware-tested GBARunner 3 Celio 1.3.0 senders into their standalone generators.
- Preserved the ESP32-S3 and original ESP32 builder implementations from the earlier releases. Every board family keeps its own launcher, source, target setting, and guide.
- Updated the bundle guide, chip guides, build completion messages, release notes, and source documentation to reflect the confirmed tests and chip-specific flash and `.nds` limits.
- Clarified the current six-chip status in the S3 and original ESP32 guides, corrected the four new guides' CLI-help wording, and documented their legacy DS menu label. Builder code and firmware are unchanged.
- Consolidated each version's source-side bundle and release instructions under `docs/releases/`. The v1.1.0 ZIP uses the same guide as the source. Only the seven README files changed in the ZIP.
- Updated Windows setup to link the [ESP-IDF v5.5.6 offline installer](https://github.com/espressif/idf-installer/releases/tag/offline-5.5.6) and recommend a short extraction path without spaces, such as `C:\DSDownloadPlay`.
- No user Station dump, BIOS, selected program, or generated firmware is distributed.

## 1.0.1

- Added a separate builder and source tree for the original ESP-32/ESP-32S. Its automatic 4 MB file-picker path was tested on DS hardware.
- Packaged both builders in one v1.0.1 ZIP, in separate chip folders. Every file in the S3 folder matches the v1.0.0 ZIP byte for byte.
- Ignored local build files for both builders.
- Clarified the Windows setup instructions for ESP-IDF v5.5.6.
- The original ESP-32 file picker uses a 4 MB layout without asking for flash size or scanning the board; it accepts `.nds` inputs up to 2 MiB. Its command line retains explicit 8 MB and 16 MB layouts for boards known to have that capacity, with a 3 MiB input limit. The larger layouts have been linked locally but have not been hardware tested.
- Updated the main README, original ESP-32 guide, and release notes to distinguish hardware-tested paths from local compile and linker probes. ESP32-S2, ESP32-C3, ESP32-C5, and ESP32-C6 followed in v1.1.0 after hardware testing.

## 1.0.0

- First ESP32-S3 Download Play sender generator release.
- Accepts an owner-supplied USA DS Download Station Volume 1 dump, 16 KiB GBA BIOS, and `.nds` up to 4 MiB.
- Rebuilds HaxxStation assets and links an ESP32-S3 image locally, with a fixed 8 MB flash layout in the file picker.
- Documents the owner's successful hardware test and the normal reset steps for intermittent Wi-Fi association and Download Play stalls.
- Clarifies that the hardware test used the USA Download Station dump and credits Shinygati's 1.2.2 sender base, the HaxxStation exploit authors, and FIX94's framing reference.
- The first release supported ESP32-S3 only. Original ESP32 support arrived in v1.0.1.
