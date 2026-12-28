# DRAFT 7 UPDATE: Read MANET_D7_Centauri_Print_Settings.txt first. Draft 6 shell and all other components retained. Only antenna cap replaced.

# MANET V3 Draft 6 — two-piece prototype, Centauri Carbon
Derived from original Draft 5 STL archive; no original files overwritten.

## Design decision
Transverse cut at original assembly Z = 100.0 mm from base, NOT 122 mm. At 122 mm both side connector openings interrupt the cross-section. At 100 mm the U-shaped shell is uninterrupted. The bezel bottom and battery cover span the cut; do not use them as the primary structural joint. Original six non-shell STLs unchanged byte-for-byte. No scale change. Print-oriented halves retain original front-down orientation and are centered on XY with bottom at Z=0. This is a bonded prototype, not a detachable module or certified outdoor enclosure.

## Contents / quantities
- print_oriented/MANET_V3_D6_shell_lower_PRINT.stl x1, upper_PRINT.stl x1
- print_oriented/MANET_V3_D6_splice_PRINT_QTY2.stl x2 (28 x 12 x 2 mm, print flat, 100% infill)
- The six original PRINT files x1 each: bezel, bezel_bottom, cap, battery_cover, electronics_cover, io_coupon. 10 pieces total including two strips.
- assembly/ retains common original coordinates for inspection; do not send this folder directly to printer. Splice left and right in intended position. reference/ original renders and instructions.

## Validation (digital only)
Original shell volume 102305.260 mm3. Combined volume delta 0.001033 mm3. Both halves single connected, closed and consistently wound. STL sizes (X,Y,Z mm):
- lower: 73.150 x 100.000 x 41.910; watertight=True; winding=True; volume=42821.146 mm3
- upper: 83.150 x 180.000 x 41.617; watertight=True; winding=True; volume=59484.113 mm3
- Strip bonding surface verified against section samples every 1 mm from Z86 to Z114 and five Y values -13 to -1; max observed deviation 0.000000 mm. Nominal side walls 2.5 mm thick here. Strips overlap each half by 14 mm and project 2 mm inside cavity. No physical fit, load, thermal, adhesive or slicer testing performed. Electronics, battery and fastener models are not in this ZIP; check clearance physically before bonding.

## Print plan
Use Centauri Carbon 0.4 mm nozzle, 100% scale, 0.20 mm layer, 4 walls, 5 top/bottom, 25% gyroid, XY compensation off. Start PLA+ with spool manufacturer's settings (e.g. 220 C nozzle / 60 C bed if within range); top glass removed for PLA+. Shell halves front face down as supplied; no supports expected, confirm preview. 5–8 mm brim if necessary. Bezel tree support build plate only; cap tree; other original parts none, per original notes. Print I/O coupon and two strips first, then lower and upper separately. Check seam faces flat and dry-fit all original covers and bezel, connectors and battery/board mockups. Inspect bridge layers and dimensions. No G-code supplied; slice on the actual printer profile.

## Assembly (unpowered, battery removed)
Dry-fit halves using flat straight reference and check 280 mm overall height before adhesive. Lightly deburr; do not aggressively sand away mating surfaces. Dry-fit the strips inside both side walls at X +/- 33.075, Y center -7, Z center 100. Check 2 mm clearance for internal wiring and hardware. If any interference, STOP and revise the strip location/design. Bond seam and both strips using a structural adhesive whose manufacturer explicitly supports the printed polymer, following preparation, PPE, mixing, clamping and full cure instructions. Keep adhesive out of connector openings and insert bores. Hold alignment while curing. Never glue a battery or electronics in place. Check seam by hand for flex and cracks before installing hardware; do not lift/carry by antennas or screen. Verify completed enclosure temperatures under expected load; PLA+ only a prototype, PETG/ASA per original final-use spec. No weatherproofing or strength rating claimed. A permanent bonded joint is the design here; do not treat it as a proven modular or load-bearing connection.
