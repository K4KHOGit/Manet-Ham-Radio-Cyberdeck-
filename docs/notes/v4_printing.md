# MANET V4: what to print (superseded)

<img src="../drawings/v4_render.png" alt="Render of the black MANET V4 handheld with a tall front screen, three splayed antennas, a GPS antenna, two capped side connectors and four corner feet" width="420">

*Computer render with the earlier plain cap. The current cap is below.*

<img src="../drawings/v4_cap.png" alt="Render of the faceted black antenna cap with K4KHO sunk into the front, a camera opening, four collared antenna connectors and side fins" width="420">

**Status: first prototype, December 2026. Superseded by V5 and V6.** The parts are watertight and show no overlaps in the model. The main body has been printed, and the screen, boards and USB hub fit in it. The new cap has not been printed yet. Fit of the other parts, heat, strength and weather resistance are **untested**. A lithium battery sits next to the Pi, so read the [V4 build notes](v4_build_notes.md) before you build or power one.

- About 82 x 312 x 72 mm at the widest points, without antennas
- Waveshare 7.9-inch 400 x 1280 HDMI touchscreen, with the Pi 4 docked on its back
- Removable USB-C battery pack, no tools needed
- Four SMA positions: LoRa, SDR, GPS and a spare
- Camera in the top cap, facing the user
- Faceted cap with raised collars around the antenna connectors and a sunken call sign
- Sealed USB-A/USB-C and Ethernet connectors on the right side
- Removable feet

## What to print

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

## Known issues and next steps

- Several connector sizes come from sellers' drawings. Measure yours before printing the main body
- Heat next to the battery has not been measured
- A clip-on cradle for the ALFA Wi-Fi adapter is still to be designed
- An RTL-SDR Blog V4 does not fit inside the case
