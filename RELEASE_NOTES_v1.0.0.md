# DS Download Play Sender Generator ESP-32S3 1.0.0

This is the first release of the standalone ESP32-S3 Download Play sender generator. It builds a sender for an owner-selected DS `.nds` of up to **4 MiB (4,194,304 bytes)** from the user's own **USA DS Download Station Volume 1** dump and **16 KiB GBA BIOS**. The ESP32-S3 sender began with **Shinygati's firmware base for GBARunner 3 Celio 1.2.2 Download Play** and uses later 1.2.5 transfer handling. The generator, its source, and these instructions are separate from the GBARunner 3 Celio release.

**Hardware status:** The project owner tested this generator on a DS and ESP32-S3 **using a USA DS Download Station Volume 1 dump** and reported successful use. Individual `.nds` compatibility still depends on the program. A locally linked firmware image alone is not a hardware test.

## Included

- One source-only ZIP: `DS-Download-Play-Sender-Generator-ESP-32S3-v1.0.0.zip`
- Windows file-picker and command-line builders, ESP32-S3 firmware source, and a detailed README inside the ZIP
- Local ESP-IDF build path for 4 MB, 8 MB, or 16 MB flash layouts; the file picker defaults to 8 MB so the full 4 MiB input range can fit

The ZIP contains **no** Download Station dump, BIOS, selected `.nds`, generated firmware, or cached HaxxStation source. The first build can fetch the pinned HaxxStation source and verifies its hash. All compilation happens on the user's PC.

**ZIP SHA-256:** `98db64c4d1d9a51153314bba0e1b5121ef27184f8e8818fead063567f1d8611d`

## Use and recovery

Extract the ZIP, install Python 3 and ESP-IDF 5.5.6 locally, run **Build with my files.cmd**, then [flash the generated ESP32-S3 `.bin` at address **`0x0`**](https://esptool.spacehuhn.com/) using the board's correct serial/COM port. Follow the detailed README inside the ZIP for requirements and input checks.

The builder can be extracted anywhere on your PC. It temporarily maps the discovered local toolchain to an available drive letter while compiling, then removes that mapping.

The owner observed two intermittent quirks. If HaxxStation opens without connecting to the sender Wi-Fi, normally restart the ESP32-S3 and reset the DS, then retry. If the DS Download Play progress does not advance for **more than 15 seconds**, normally reset both the DS and ESP32-S3 before trying again.

**Known compatibility limit:** Some programs finish transferring and show the final Nintendo logo but then black-screen. The tested [Flappy Bird DS](https://polymars.itch.io/flappy-bird-ds) is one example: its NitroFS assets were packed intact, and a likely cause is the filesystem support it expects from a loader. See the [NitroFS loader guide](https://blocksds.skylyrac.net/tutorial/intermediate/nitrofs/). The 4 MiB input limit does not guarantee that every program can start after transfer.

## Planned update

A future release is planned to add sender builds for **ESP-32S, ESP32-S2, ESP32-C3, ESP32-C5, and ESP32-C6**. Those chips are not included in 1.0.0. Each needs its own image and hardware verification; no release date is promised.

## Credits

- **Shinygati**: original ESP32-S3 Download Play sender firmware base for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2).
- **shutterbug2000, Gericom, and Apache Thunder**: [HaxxStation exploit](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/). **Gericom** also developed [dspatch](https://github.com/Gericom/dspatch).
- **FIX94**: Wii DS ROM Sender framing reference used by the sender implementation.
