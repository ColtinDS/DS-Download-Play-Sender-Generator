# Changelog

## 1.0.1

- Added a separate builder and source tree for the original ESP-32/ESP-32S. The owner's friend confirmed the original chip's automatic 4 MB file-picker path works on DS hardware.
- Packaged both builders in one v1.0.1 ZIP, in separate chip folders. The S3 transfer and timing logic remains the same as v1.0.0; its guide now describes original ESP-32 support.
- Made malformed `.nds` metadata fail with a clear error instead of leaving either file picker waiting, corrected original ESP32 direct-call defaults, and ignored its local build files.
- Replaced old chip and program names in sender diagnostics and the original ESP32's DS advertisement. The updated firmware source has been compiled locally; these label and input-error changes have not received a new DS hardware test.
- Clarified how to select the Universal Online Installer and ESP-IDF v5.5.6 on Espressif's Windows download page.
- The original ESP-32 file picker uses a 4 MB layout without asking for flash size or scanning the board; it accepts `.nds` inputs up to 2 MiB. Its command line retains explicit 8 MB and 16 MB layouts for boards known to have that capacity, with a 3 MiB input limit. The larger layouts have been linked locally but have not been hardware tested.
- Updated the README, chip-specific guide, and release notes to distinguish hardware-tested paths from local compile and linker probes. ESP32-S2, C3, C5, and C6 remain unreleased pending hardware tests.

## 1.0.0

- First ESP32-S3 Download Play sender generator release.
- Accepts an owner-supplied USA DS Download Station Volume 1 dump, 16 KiB GBA BIOS, and `.nds` up to 4 MiB.
- Rebuilds HaxxStation assets and links an ESP32-S3 image locally, with an 8 MB flash layout by default.
- Documents the owner's successful hardware test and the normal reset steps for intermittent Wi-Fi association and Download Play stalls.
- Clarifies that the hardware test used the USA Download Station dump and credits Shinygati's 1.2.2 sender base, the HaxxStation exploit authors, and FIX94's framing reference.
- Planned future chip additions; original ESP-32 support arrived in 1.0.1.
