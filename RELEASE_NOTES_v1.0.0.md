# DS Download Play Sender Generator ESP-32S3 1.0.0

This is the first release of the standalone ESP32-S3 Download Play sender generator. It builds a sender for an owner-selected DS `.nds` of up to **4 MiB (4,194,304 bytes)** from the user's own **USA DS Download Station Volume 1** dump and **16 KiB GBA BIOS**. The ESP32-S3 sender began with **Shinygati's firmware base for GBARunner 3 Celio 1.2.2 Download Play** and uses later 1.2.5 transfer handling. The generator, its source, and these instructions are separate from the GBARunner 3 Celio release.

**Hardware status:** The project owner tested this generator on a DS and ESP32-S3 **using a USA DS Download Station Volume 1 dump** and reported successful use. Individual `.nds` compatibility still depends on the program. A locally linked firmware image alone is not a hardware test.

## Included

- One source-only ZIP: `DS-Download-Play-Sender-Generator-ESP-32S3-v1.0.0.zip`
- Windows file-picker and command-line builders, ESP32-S3 firmware source, and a detailed README inside the ZIP
- Local ESP-IDF build path for 4 MB, 8 MB, or 16 MB flash layouts; the file picker defaults to 8 MB so the full 4 MiB input range can fit

The ZIP contains **no** Download Station dump, BIOS, selected `.nds`, generated firmware, or cached HaxxStation source. The first build can fetch the pinned HaxxStation source and verifies its hash. All compilation happens on the user's PC.

**ZIP SHA-256:** `0a37f502ff98b18209d84295893273b20f1850da30090144d1f466c426ffb502`

## Use and recovery

Extract the ZIP. Install [Python 3 for Windows](https://www.python.org/downloads/windows/) and use [Espressif's Windows installer](https://dl.espressif.com/dl/esp-idf/) to install **ESP-IDF v5.5.6** with **ESP32-S3** support under `C:\Espressif`. ESP-IDF supplies the compiler; the builder runs it for you. Then run **Build with my files.cmd** and [flash the generated ESP32-S3 `.bin` at address **`0x0`**](https://esptool.spacehuhn.com/) using the board's correct serial/COM port. The README inside the ZIP has step-by-step setup and input checks.

The builder can be extracted anywhere on your PC. It temporarily maps the discovered local toolchain to an available drive letter while compiling, then removes that mapping.

The owner observed intermittent connection and transfer quirks. If HaxxStation opens without connecting to the sender Wi-Fi, normally restart the ESP32-S3 and reset the DS, then retry. If the connection rarely drops while inside HaxxStation, restart the ESP32-S3 and reset the DS, then reopen DS Download Play. If the DS Download Play progress does not advance for **more than 15 seconds**, normally reset both the DS and ESP32-S3 before trying again.

**Known compatibility limit:** [Flappy Bird DS](https://polymars.itch.io/flappy-bird-ds) transferred but black-screened after the final Nintendo logo; **FallingBird DS worked** in the owner's S3 hardware test. **Aperture Science DS** began booting but then white-screened. [Its installation instructions](https://www.gamebrew.org/wiki/Aperture_Science_DS#Installation) require NitroFS and an `asds` folder beside the `.nds` on a flashcart. Missing file access through Download Play is a plausible cause, but the screen alone does not identify the exact failing call. The 4 MiB input limit does not guarantee program compatibility.

## Later releases

The v1.0.0 release included only ESP32-S3. Version 1.0.1 later added the original ESP-32/ESP-32S builder, and [v1.1.0](https://github.com/ColtinDS/DS-Download-Play-Sender-Generator/releases/tag/v1.1.0) added separate S2, C3, C5, and C6 builders after hardware tests.

## Credits

- **Shinygati**: original ESP32-S3 Download Play sender firmware base for [GBARunner 3 Celio 1.2.2](https://github.com/ColtinDS/GBARunner-3-Celio/releases/tag/v1.2.2).
- **shutterbug2000, Gericom, and Apache Thunder**: [HaxxStation exploit](https://gbatemp.net/threads/haxxstation-ds-download-station-exploit.473648/). **Gericom** also developed [dspatch](https://github.com/Gericom/dspatch).
- **FIX94**: Wii DS ROM Sender framing reference used by the sender implementation.
