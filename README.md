# MANET Ham Radio Cyberdeck

![The MANET V6 from the front and the back, with every part named](docs/build_guide/v6_meet_the_manet.png)

A handheld radio computer you can 3D print. Inside is a Raspberry Pi 4 with LoRa text messaging, a software radio (SDR), GPS, a camera and a tall touchscreen.

## Start here

| I want to... | Go to |
|---|---|
| Build one, knowing nothing | [Build it from zero, picture by picture](docs/BUILD_FROM_ZERO.md) |
| See how it got here | [The story so far, with photos](docs/PROGRESSION.md) |
| Get the print files | [`stl/v6`](stl/v6) |
| Read the technical notes | [V6 notes](docs/notes/v6_notes.md) |
| See the parts for older versions | [Parts list](PARTS.md) |

## Where things stand (December 28, 2026)

- **V5 is built and runs.** It is the black prototype in the photo below.
- **V6 is designed and not yet printed.** It is shorter, with a slim battery box on the back. It uses plain nuts and sliding joints instead of melted-in nuts.
- **Next:** print the small joint test, pick the best fit, then release the last four V6 files.
- **Not solved yet:** cooling with the case closed. Don't leave one running closed and alone.
- Strength, drops, rain and heat are untested. Have someone who knows electronics check your work before you put a battery in it.

<img src="docs/photos/v5_build.jpg" alt="Assembled black MANET V5 handheld with K4KHO on its cap and its tall screen lit, lying on a rug beside a TX-500MP radio and a power bank" width="560">

*The V5 prototype running on December 27, 2026. Screen text blurred.*

## Versions

| Version | When | What changed | Status |
|---|---|---|---|
| **V6** | Dec 28, 2026 | Shorter, slim battery on the back, no melted nuts | Designed, test print next |
| **V5** | Dec 27, 2026 | 45 mm deep instead of 69 | Built and running |
| **V4** | Dec 25, 2026 | New tall 7.9-inch screen, battery inside | Partly printed |
| **V3** | Nov to Dec 2026 | First fully designed case, 7-inch screen | Built and ran |
| **V1** | Oct 2026 | Parts strapped to a dummy radio, then a first printed case | Retired |

## What is in each folder

| Folder | What it holds |
|---|---|
| `docs/BUILD_FROM_ZERO.md` | The beginner guide. Its pictures are in `docs/build_guide/` |
| `docs/PROGRESSION.md` | The story from V1 to V6 |
| `docs/photos/` | Real photos, named by version |
| `docs/drawings/` | Computer drawings and the fan wiring |
| `docs/notes/` | Technical notes for V3, V4, V5 and V6 |
| `stl/v6/` | V6 print files, the newest |
| `stl/v5/`, `stl/v4/` | Older print files |
| `stl/print/`, `stl/assembly/`, `stl/bases/` | V3 print files |
| `scripts/` | Python that made the V3 bases |

The deck's software is in [pull request #2](https://github.com/K4KHOGit/Manet-Ham-Radio-Cyberdeck-/pull/2).

## License

© 2026 K4KHO. Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt this work, including commercially, if you credit K4KHO, link to the license and note any changes. Full text: [LICENSE](LICENSE).
