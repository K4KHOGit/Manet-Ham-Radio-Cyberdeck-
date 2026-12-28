# MANET Ham Radio Cyberdeck

<img src="docs/manet_v5_build.jpg" alt="Assembled black MANET V5 handheld with K4KHO on its cap and its tall screen lit, lying on a rug beside a TX-500MP radio and a power bank" width="560">

*The newest prototype, the V5 slim case, running on December 27, 2026. Its print files are in `stl/v5/` and its notes in `docs/v5_build_notes.md`, both added by pull request #3. Cooling in the closed case is still being worked out.*

A 3D-printed handheld case for a Raspberry Pi 4 radio node with LoRa mesh, SDR and GPS.

- **[V4](#v4-current-prototype):** current design. Slim handheld with a tall 7.9-inch touchscreen and swappable batteries. First prototype being printed.
- **[V3](#v3-superseded):** the earlier 7-inch design. It was built and ran. Superseded, kept for reference.

## V4: current prototype

<img src="docs/manet_v4_render.png" alt="Render of the black MANET V4 handheld with a tall front screen, three splayed antennas, a GPS antenna, two capped side connectors and four corner feet" width="420">

*Computer render with the earlier plain cap. The current cap is below.*

<img src="docs/manet_v4_cap.png" alt="Render of the faceted black antenna cap with K4KHO sunk into the front, a camera opening, four collared antenna connectors and side fins" width="420">

**Status: first prototype, December 2026.** The parts are watertight and show no overlaps in the model. The main body has been printed, and the screen, boards and USB hub fit in it. The new cap has not been printed yet. Fit of the other parts, heat, strength and weather resistance are **untested**. A lithium battery sits next to the Pi, so read the [V4 build notes](docs/v4_build_notes.md) before you build or power one.

- About 82 x 312 x 72 mm at the widest points, without antennas
- Waveshare 7.9-inch 400 x 1280 HDMI touchscreen, with the Pi 4 docked on its back
- Removable USB-C battery pack, no tools needed
- Four SMA positions: LoRa, SDR, GPS and a spare
- Camera in the top cap, facing the user
- Faceted cap with raised collars around the antenna connectors and a sunken call sign
- Sealed USB-A/USB-C and Ethernet connectors on the right side
- Removable feet

### What to print

Files are in `stl/v4/`, already turned to print orientation. Print one of each.

| File | Walls | Infill | Supports |
|---|---|---|---|
| `1_battery_gauge` (fit test, print first) | 2 | 15% | None |
| `2_screen_frame` (fit test, print second) | 2 | 15% | None |
| `3_antenna_cap` | 4 | 25% | None, 5 mm brim |
| `4_back_cover` | 4 | 25% | None |
| `5_battery_door` | 4 | 30% | None |
| `6_side_hatch` | 4 | 40% | None |
| `7_battery_section` | 4 | 30% | Tree |
| `8_main_body` (print last) | 4 | 25% | Tree |
| `9a_feet_fit_ring` (fit test, optional) | 3 | 25% | None |
| `9_removable_feet` (optional) | 4 | 25% | None |
| `10_cable_bracket` (optional) | 3 | 25% | None |

0.4 mm nozzle, 0.20 mm layers, 5 top/bottom layers, gyroid infill, 100% scale. PLA+ is for fit prototypes only; use PETG or ASA in the field.

### Known issues and next steps

- Several connector sizes come from sellers' drawings. Measure yours before printing the main body
- Heat next to the battery has not been measured
- A clip-on cradle for the ALFA Wi-Fi adapter is still to be designed
- An RTL-SDR Blog V4 does not fit inside the case

## V3: superseded

<img src="docs/manet_v3_build.jpg" alt="Assembled black MANET V3 handheld with antennas fitted, its touchscreen running, and a Discovery+ display docked below the screen" width="420">

*The assembled build running, with a Discovery+ display docked below the screen.*

A 3D-printed handheld case for a Raspberry Pi 4 mesh-radio node: tall body, 7-inch touchscreen bezel, three-antenna top cap, two rear service covers and side connectors (USB-A, RJ45, USB-C and a button).

**Status: Draft 7 prototype.** The meshes are watertight and were checked digitally. A unit has been built and runs (pictured), but detailed fit, strength, heat and weather results are not recorded yet.

The Discovery+ display shown here is not used in V4.

### What to print

Files are in `stl/print/`, already turned to print orientation. Print one of each, except the splice strip.

| File | Qty | Supports |
|---|---|---|
| `MANET_V3_io_coupon_PRINT` (connector test piece, print first) | 1 | None |
| `MANET_V3_D6_splice_PRINT_QTY2` | **2** | None, 100% infill |
| `MANET_V3_D6_shell_lower_PRINT` | 1 | None |
| `MANET_V3_D6_shell_upper_PRINT` | 1 | None |
| `MANET_V3_D7_cap_PRINT` | 1 | Tree |
| `MANET_V3_bezel_PRINT` | 1 | Tree, build plate only |
| `MANET_V3_bezel_bottom_PRINT` | 1 | None |
| `MANET_V3_battery_cover_PRINT` | 1 | None |
| `MANET_V3_electronics_cover_PRINT` | 1 | None |

#### Optional 17 mm base (`stl/bases/`)

Print the fit test first, then one base:

- `MANET_V3_base_17mm`: open front, for use with a Discovery+ display. It supports the display but does not hold it on.
- `MANET_V3_feet_standalone_17mm`: full collar, for use without one.

Each base uses two M3 x 10 mm screws through the back into the lower battery cover holes. **Do not use 12 mm or longer.** Check stability with the antennas fitted; it tips forward more easily than backward.

### Print settings

0.4 mm nozzle, 0.20 mm layers, 4 walls, 5 top/bottom layers, 25% gyroid, 100% scale, XY compensation 0. Always check the sliced preview.

PLA+ is for prototypes only. Use PETG or ASA outdoors or in a hot car.

### Assembly

The shell halves are permanently bonded with two internal splice strips. Dry-fit everything first, with the battery out. Read [the joint and assembly notes](docs/draft6_joint_and_assembly.md) before gluing.

Electronics, antennas, cables and optional gear are in the [full parts list](PARTS.md).

Hardware: 18 M3 x 5 heat-set inserts (4.0 mm bore), M3 socket screws, M2.5 self-tappers, three SMA bulkheads, a GPS puck, IP67 USB-A, RJ45 and USB-C bulkheads, and a 12 mm button.

### Folders

- `stl/print/`: print these
- `stl/assembly/`: the same parts in assembled position, for CAD (not for printing)
- `stl/bases/`: optional 17 mm bases
- `scripts/`: Python that generates the bases
- `stl/v4/`: V4 print files
- `docs/`: settings and notes. `draft5_build_notes.md` is history: its one-piece shell and old cap are superseded.

To rebuild the bases:

```
pip install -r scripts/requirements.txt
mkdir -p out && cd out
python ../scripts/base3.py
```

### Known issues

- The antenna cap's 6.4 mm holes are too small for the waterproof SMA bulkheads in the [parts list](PARTS.md). They had to be drilled out on the first build. Measure your connectors before drilling
- Space is tight for multi-port USB-A and Ethernet
- The base needs magnets or another mount to hold the Discovery+

## Where it started: V1

<img src="docs/manet_v1_satellites.jpg" alt="First MANET build with a 7-inch screen showing a satellite map, standing beside a TX-500MP radio" width="300"> <img src="docs/manet_v1_side.jpg" alt="Side view of the first build: the open screen, boards and cables strapped to a dummy radio body with a power bank behind it" width="244">

*The first build in October 2026: a 7-inch screen, Raspberry Pi and power bank strapped to a dummy radio body. Left, tracking satellites next to a TX-500MP.*

<img src="docs/manet_v1_beside_radio.jpg" alt="The first build standing beside the dummy radio that inspired its shape, with a folding keyboard in front" width="390">

*Next to the dummy radio that inspired the shape.*

<img src="docs/manet_v1_measuring.jpg" alt="Calipers reading 100.9 mm across the 7-inch screen while Claude Code lists the first printed case sections on it" width="390">

*Measuring the screen for the first printed case, with the plan on the screen itself.*

## Version history

- **V5:** 45 mm deep case with a separate fan, first prototype running (pull request #3)
- **V4:** new slim case around a 7.9-inch screen, with swappable batteries (prototype)
- **V3 Draft 7:** antenna cap bosses reinforced to close side openings
- **V3 Draft 6:** shell split at 100 mm and joined with splice strips
- **V3 Draft 5:** original one-piece shell
- **V1:** 7-inch screen and boards strapped to a dummy radio body

## License

© 2026 K4KHO. Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You may share and adapt this work, including commercially, if you credit K4KHO, link to the license and note any changes. Full text: [LICENSE](LICENSE).
