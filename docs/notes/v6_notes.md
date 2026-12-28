# MANET V6: technical notes

Designed December 28, 2026. **Nothing here has been printed, heat-tested or load-tested.** Sizes and screw lengths come from the 3D model.

![Close-ups of the four V6 joints](../build_guide/v6_joints.png)

## Joints

| Part | How it holds |
|---|---|
| Cap | Slides in from the back on two undercut rails. The back cover locks it |
| Base | Slides in from the back on two rails. The two long battery box screws lock it |
| Back cover | Six screws into plain M3 hex nuts, 5.5 mm wide and 2.4 mm thick, in side slots |
| Side panel | Tab at the bottom, spring snap at the top. Its screw heads are decoration |
| Screw blocks | Slide up on rails after the lower screen screws are tight. The base holds them up |
| Feet | Push on, no screws |

Take off the six back screws and the cover, cap and base all come free.

## Size

303 mm tall without antennas or feet, 78 mm wide, 45 mm deep, about 67 mm at the battery box.

## Files

| File | Infill | Supports | Status |
|---|---|---|---|
| `V6_1_joint_test` | 25% | Off | In `stl/v6`, print first |
| `V6_1b_joint_test_rail` | 30% | Off | In `stl/v6`, print first |
| `V6_10_side_panel` | 40% | Off, use a brim | In `stl/v6`, print first |
| `V6_5_back_cover` | 25% | Off | In `stl/v6`, same as V5 |
| `V6_7_removable_feet` | 25% | Off | In `stl/v6` |
| `V6_8_battery_box` | 30% | Off | In `stl/v6`, measure your power bank first |
| `V6_9_battery_lid` | 40% | Off | In `stl/v6` |
| `V6_2_base` | 30% | Off | After the joint test |
| `V6_4_antenna_cap` | 25% | Off | After the joint test |
| `V6_6_main_body` | 25% | On | After the joint test |
| `V6_11_screw_block`, print two | 60% | Off | After the joint test |

All: 0.4 mm nozzle, 0.20 mm layers, 4 walls, 100% scale. Use PETG if you can. PLA+ is fine for checking fit, but its snaps may crack and it softens in a hot car.

V6 cap, body, base, side panel and screw blocks do not fit a V5 case. The V5 back cover fits V6.

## Checked in the model

- No overlaps with everything assembled
- The cap, base, blocks, cover, battery box and screen each slide in along their real path without hitting anything
- Every file is watertight and one piece

## Known problems

- Thin spots to fix: about 0.7 mm in the body above the left block's groove, and about 0.6 mm in the side panel
- A hard drop on an antenna could break the cap joint
- Heat in the closed case, and in the battery box, is not solved or measured
- Not checked: real cables, the boards with their side plugs going in from the front, and plastic aging
