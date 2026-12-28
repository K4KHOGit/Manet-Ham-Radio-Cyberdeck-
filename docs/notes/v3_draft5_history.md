# MANET v3 Enclosure -- Build & Print Notes (draft 5, 2026-11-23)


## What it is
A rugged handheld enclosure for a Raspberry Pi 4 mesh-radio node ("MANET"), styled like a military
handheld radio: a tall body with a flared top, a front screen bezel for a 7-inch touchscreen, a
3-antenna top cap, two flush rear service covers and side IP67 connectors. All parts are designed to print
**without support** except the bezel and the cap. Every part has been sliced and checked.

## Files
- `stl/` -- the 7 parts in assembly position (all share one coordinate system; import together and they line up).
- `stl_print_oriented/` -- the same parts **already rotated to their print orientation**, ready to drop on the bed.
- `renders/` -- what the finished unit looks like.

## Parts, orientation, supports
| Part | Size (mm) | Print orientation | Supports | PETG est.* |
|---|---|---|---|---|
| shell | 83 x 42 x 280 | **front face down** (open back up) | none | 127 g |
| bezel | 118 x 26 x 173 | screen window face down | tree, build plate only | 92 g |
| bezel_bottom | 117 x 26 x 8 | flat, bottom down | none | 15 g |
| cap | 87 x 55 x 40 | upright, open bottom down | tree | 56 g |
| battery_cover | 68 x 3 x 119 | outer face up (flat inner face on the bed) | none | 25 g |
| electronics_cover | 73 x 3 x 158 | outer face up | none | 28 g |
| io_coupon | 118 x 34 x 3 | flat, lettering up | none | 9 g |

*PrusaSlicer 2.9, 0.4 mm nozzle, 0.2 mm layers, 4 walls, 5 top/bottom, 25 % gyroid. **Total about 352 g.**
**Bed needed:** the shell is 280 mm long and prints lying flat (needs a 280 mm+ bed axis, or a diagonal on 256 mm beds -- check fit).

## Material and finish
- **PETG or ASA. Not PLA** (it softens in sun and hot cars; the unit is used outdoors).
- Colour: **desert tan** (the owner paint-fills the engraved logo).
- Dimensions are in mm; print at 100 %, hole/XY compensation **OFF**.

## Recommended settings
Layer 0.2 | Walls 4 | Top/bottom 5 | Infill 25 % gyroid | Seam rear/aligned | Brim optional on the shell |
"Don't support bridges" ON (the front fin grooves on the shell are short bridges).

## Expected appearance (not defects)
- The shell is open at the top and the back by design (the cap and covers close it).
- The four side holes are teardrop-shaped on purpose (the connector nuts cover the points).
- The bezel bottom edge is open (the screen slides in from below; the bezel_bottom bar closes it).

## Quality checks before shipping
- The covers drop into the back of the shell and sit flush (if tight, lightly sand the cover EDGES).
- The cap skirt pushes into the shell top and sits flat on the rim.
- The bezel bottom bar lines up with its 4 holes.
- Nothing warped; no stringing inside the screw bosses.

## Post-processing
None needed from the print shop: no inserts, screws, drilling or glue. The owner installs the M3 heat-set
inserts, the connectors and the electronics.

## Hardware the owner fits (for reference)
M3 x 5 heat-set inserts (4.0 mm bore): 18 | M3 socket screws | M2.5 self-tappers | 3 SMA bulkheads + GPS puck |
IP67 USB-A, RJ45, USB-C PD bulkheads and a 12 mm button.
