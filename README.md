# MANET V6: a companion computer for the TX-500MP

**The radio's twin: a handheld, MPU5-style field computer for digital ham radio, built around a Raspberry Pi and 3D printed. It joins the radio without cables through a LiNK500MP Mk2.**

![My TX-500MP radio with its LiNK500MP Mk2 on top, beside the finished-looking MANET V6. A Bluetooth arrow between them is marked sound and control](docs/photos/tx500mp_and_manet_v6.jpg)

*Left: a photo of my own radio, with its antenna and amplifier edited out. Right: my real cyberdeck, with the V6 base, feet and side panel added from the 3D model. The V6 parts are being printed.*

## Why I built it

> This is why I did this project: my love of wireless digital ham radio modes, inspired by the form factor of the Lab599 TX-500MP. That vertical style HF radio triggered my inspiration for that style of computer.

I have taken a lot of computers into the field: Getac and Panasonic Toughbooks of all shapes and sizes, Raspberry Pis, DigiPis and Surface Gos. For ruggedness, nothing beats the Toughbooks. But a radio shaped like a small tower made me want to build its twin: a computer with the same form, to stand beside it and do the digital work with no cables between them.

## Meet the three parts

This is a system of three: a radio, a computer, and the bridge that joins them.

| | TX-500MP | LiNK500MP Mk2 | MANET V6 |
|---|---|---|---|
| **What it is** | An HF radio made by Lab599 | A digital interface made for this radio by DIY599 | A computer I designed and 3D print |
| **Its job** | Sends and receives the signals | Carries sound and control between the two, with no cables | Turns signals into words, and words into signals |
| **Think of it as** | The voice and ears | The nerves | The brain and the screen |
| **Where it sits** | Stands on its own | On top of the radio | Stands beside the radio |
| **Works alone?** | Yes, for voice and Morse code | No, it needs the radio | Yes, for LoRa messages, satellites, listening and mapping |
| **Size** | 226 x 90 x 62 mm with its battery pack | About as wide as the radio | 303 x 78 x 45 mm, about 67 mm deep at the battery |

The radio receives from 0.5 to 56 MHz and sends up to 10 watts. Radio figures are from [Lab599](http://lab599.com/products/tproduct/506522908-156161928462-tx-500mp).

## How they work together

<img src="docs/photos/tx500mp_ft8_together.jpg" alt="The MANET computer, still without its case, beside a TX-500MP radio. Both screens show 7.074 MHz, and the computer shows incoming FT8 signals" width="560">

*The real thing, before its case was on. Both screens read 7.074 MHz: the radio is receiving FT8 and the computer is decoding it. Other stations' call signs are blurred.*

### The LiNK500MP Mk2: a major part of the design

The LiNK500MP Mk2 is what makes this a wireless system. It is not an accessory here. The whole idea of two devices standing side by side with no cables depends on it.

It carries two things over Bluetooth:

- **Sound.** Digital messages travel over the air as tones. The radio hears them, the LiNK500MP passes them on, and the computer decodes them. To send, it works the other way around.
- **Control.** The computer reads and sets the radio's frequency, and tells it when to transmit. Hams call this CAT control.

Without it, the same job takes a sound interface and cables between the radio and the computer.

**Building your own?** Make sure your version sends *sound* over Bluetooth, not only control. The seller's page lists wireless sound for the Mk2.

```mermaid
flowchart LR
    A["Someone far away"] <-->|"HF radio waves"| B["TX-500MP<br/>the radio"]
    B <--> L["LiNK500MP Mk2<br/>the bridge"]
    L <-->|"Bluetooth:<br/>sound + control"| C["MANET<br/>the computer"]
    C <-->|"touch and type"| D["You"]
```

## What digital modes can do

Voice needs a strong signal. Digital modes can get through when a voice can't be understood, and they leave the message in writing.

I have made contacts on every mode below with this cyberdeck.

| Mode | What it is for | Radio it uses |
|---|---|---|
| **FT8** | Very short contacts with weak signals, near and far | TX-500MP |
| **JS8Call** | Typed messages, slow but good with weak signals | TX-500MP |
| **VarAC** | Keyboard chat with another station | TX-500MP |
| **Winlink on HF** | Email by radio over long distances, with no internet at your end | TX-500MP |
| **Winlink on 2 m packet** | Email by radio through a nearby station, using the Pat Winlink program | BTECH UV-PRO handheld |
| **LoRa mesh** | Text messages through nearby devices that pass them along | The computer's own LoRa radio |

So the computer is not tied to one radio. The TX-500MP covers the long distances, the UV-PRO handles local 2 m packet, and LoRa works with no other radio at all.

You need an amateur radio license to transmit on the ham bands.

## Listening to space, with no other radio

This part does not need the TX-500MP. The receiver on the HackerGadgets board inside the cyberdeck does it alone, with the right antenna. I have received all of these with it:

| Signal | What comes down |
|---|---|
| **International Space Station (SSTV)** | Pictures sent by radio during special events |
| **Meteor** | Weather pictures from Russian satellites as they pass over |
| **GOES** | Weather pictures from NOAA's satellites that stay over one spot |
| **FLTSATCOM ("Fleet Sat")** | Signals from older US Navy communications satellites |

This is listening only. Nothing is sent to a satellite.

<img src="docs/photos/v1_satellites.jpg" alt="An early version of the build showing a satellite map on its screen, beside a TX-500MP radio" width="360">

*Tracking satellites on an early version of the build.*

**About the name:** MANET stands for *mobile ad hoc network*, a group of radios that pass messages along with no towers or central network. The LoRa mesh is that part of this deck. The look is inspired by MPU5-style radios, but it does not connect to them.

## Start here

| I want to... | Go to |
|---|---|
| Build one, knowing nothing | [Build it from zero, picture by picture](docs/BUILD_FROM_ZERO.md) |
| See how it got here | [The story so far, with photos](docs/PROGRESSION.md) |
| Get the print files | [`stl/v6`](stl/v6) |
| Read the technical notes | [V6 notes](docs/notes/v6_notes.md) |
| See the parts for older versions | [Parts list](PARTS.md) |

## December 30: on the air from my own screen

<img src="docs/photos/v6_night_operator.jpg" alt="The MANET deck lit up in a dark room, its tall screen showing red artwork of a hooded radio operator with the call sign K4KHO" width="320">

I built a touch screen for JS8Call that fits the deck's tall display. It shows the frequency, spectrum and waterfall, messages, nearby stations and buttons for common replies. JS8Call still does the radio work behind it.

<img src="docs/photos/v6_js8_screen.jpg" alt="The deck's JS8 touch screen on 40 meters, with a waterfall, a list of stations that heard K4KHO, and messages. Grid square and distances blurred" width="360">

*40 meters, 7.078 MHz. Grid square and distances blurred.*

On its first evening, with about 8 watts, PSK Reporter showed stations hearing me as far as the Canary Islands, and other stations answered with signal reports.

**Still to fix:** JS8Call sometimes shows a "Rig Control Error", and Bluetooth audio can stall after transmitting. I don't know the cause of either yet. This screen's code is not in this repository yet.

## Where things stand (December 30, 2026)

- **V6 is being built.** The back cover is the part still to be printed and fitted.
- **On the air:** JS8Call runs from the deck's own screen, and a LoRa test message went out and was received.
- **Not working right now:** the satellite receiver (SDR). A replacement board is on the way.
- **Not solved yet:** cooling with the case closed. Don't leave one running closed and alone.
- Strength, drops, rain and heat are untested. Have someone who knows electronics check your work before you put a battery in it.

<p>
<img src="docs/photos/v6_render_angle.jpg" alt="3D drawing of MANET V6 from a front corner" width="230">
<img src="docs/photos/v6_render_front.jpg" alt="3D drawing of MANET V6 from the front" width="220">
<img src="docs/photos/v6_render_back.jpg" alt="3D drawing of MANET V6 from the back" width="245">
</p>

*V6 design renders (computer drawings, not photos).*

<img src="docs/photos/v5_build.jpg" alt="Assembled black MANET V5 handheld with K4KHO on its cap and its tall screen lit, lying on a rug beside a TX-500MP radio and a power bank" width="560">

*The V5 prototype running on December 27, 2026. Screen text blurred.*

## Versions

| Version | When | What changed | Status |
|---|---|---|---|
| **V6** | Dec 28, 2026 | Shorter, slim battery on the back, no melted nuts | Being built |
| **V5** | Dec 27, 2026 | 45 mm deep instead of 69 | Built and running |
| **V4** | Dec 25, 2026 | New tall 7.9-inch screen, battery inside | Partly printed |
| **V3** | Nov to Dec 2026 | First fully designed case, 7-inch screen | Built and ran |
| **V1** | Oct 2026 | Parts strapped to a dummy radio, then a first printed case | Retired |

## Look closer at V6

![The MANET V6 from the front and the back, with every part named](docs/build_guide/v6_meet_the_manet.png)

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

## Independent project

This is a personal project. It is not made, sponsored or approved by Lab599, DIY599, Persistent Systems or any other company named here. Product names belong to their owners.

## License

© 2026 K4KHO. Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt this work, including commercially, if you credit K4KHO, link to the license and note any changes. Full text: [LICENSE](LICENSE).
