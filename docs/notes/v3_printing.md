# MANET V3: what to print (superseded)

<img src="../photos/v3_build.jpg" alt="Assembled black MANET V3 handheld with antennas fitted, its touchscreen running, and a Discovery+ display docked below the screen" width="420">

*The assembled build running, with a Discovery+ display docked below the screen.*

A 3D-printed handheld case for a Raspberry Pi 4 mesh-radio node: tall body, 7-inch touchscreen bezel, three-antenna top cap, two rear service covers and side connectors (USB-A, RJ45, USB-C and a button).

**Status: Draft 7 prototype.** The meshes are watertight and were checked digitally. A unit has been built and runs (pictured), but detailed fit, strength, heat and weather results are not recorded yet.

The Discovery+ display shown here is not used in V4.

## What to print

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

### Optional 17 mm base (`stl/bases/`)

Print the fit test first, then one base:

- `MANET_V3_base_17mm`: open front, for use with a Discovery+ display. It supports the display but does not hold it on.
- `MANET_V3_feet_standalone_17mm`: full collar, for use without one.

Each base uses two M3 x 10 mm screws through the back into the lower battery cover holes. **Do not use 12 mm or longer.** Check stability with the antennas fitted; it tips forward more easily than backward.

## Print settings

0.4 mm nozzle, 0.20 mm layers, 4 walls, 5 top/bottom layers, 25% gyroid, 100% scale, XY compensation 0. Always check the sliced preview.

PLA+ is for prototypes only. Use PETG or ASA outdoors or in a hot car.

## Assembly

The shell halves are permanently bonded with two internal splice strips. Dry-fit everything first, with the battery out. Read [the joint and assembly notes](v3_joint_and_assembly.md) before gluing.

Electronics, antennas, cables and optional gear are in the [full parts list](../../PARTS.md).

Hardware: 18 M3 x 5 heat-set inserts (4.0 mm bore), M3 socket screws, M2.5 self-tappers, three SMA bulkheads, a GPS puck, IP67 USB-A, RJ45 and USB-C bulkheads, and a 12 mm button.

## Folders

- `stl/print/`: print these
- `stl/assembly/`: the same parts in assembled position, for CAD (not for printing)
- `stl/bases/`: optional 17 mm bases
- `scripts/`: Python that generates the bases
- `docs/`: settings and notes. `v3_draft5_history.md` is history: its one-piece shell and old cap are superseded.

To rebuild the bases:

```
pip install -r scripts/requirements.txt
mkdir -p out && cd out
python ../scripts/base3.py
```

## Known issues

- The antenna cap's 6.4 mm holes are too small for the waterproof SMA bulkheads in the [parts list](../../PARTS.md). They had to be drilled out on the first build. Measure your connectors before drilling
- Space is tight for multi-port USB-A and Ethernet
- The base needs magnets or another mount to hold the Discovery+
