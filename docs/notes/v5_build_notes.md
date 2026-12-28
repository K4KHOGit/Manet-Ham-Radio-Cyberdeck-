# MANET V5 slim case: build notes

**Superseded by [V6](v6_notes.md).** V5 is the prototype that was built and runs. These notes stay as its record.

<img src="../photos/v5_build.jpg" alt="Assembled black MANET V5 handheld with K4KHO on its cap and its tall screen lit, lying on a rug beside a TX-500MP radio and a power bank" width="560">

*The first V5 prototype running on December 27, 2026, next to a TX-500MP. Screen text blurred.*

<img src="../drawings/v5_vs_v4.png" alt="Renders of the V4 and V5 handhelds side by side. V4 is 69 mm deep and V5 is 45 mm deep" width="480">

*Computer renders with the first, larger feet. The screen shows a mockup with made-up data.*

**Status: first prototype assembled in PLA+, December 27, 2026.** It powers up and runs with its screen, boards and antennas in the closed case, on an outside power bank. Cooling in the closed case is **not solved yet**, and strength and weather resistance are **untested**. Do not leave it running closed and unattended, especially with a battery inside.

## Build photos

<img src="../photos/v5_concept.jpg" alt="Concept image of a black handheld with a tall touchscreen, three antennas and a ribbed back, shown from the front and the back" width="420">

*An early concept image for the design. Not a real unit; the data on its screen is made up.*

<img src="../photos/v5_first_bench.jpg" alt="The bare 7.9-inch screen, camera and antennas running on a bench beside a TX-500MP radio" width="300"> <img src="../photos/v5_screen_first_light.jpg" alt="The bare 7.9-inch screen showing the desktop, with the camera and two antennas above it" width="138">

*The new 7.9-inch screen running on the bench before the case was made.*

<img src="../photos/v5_cap_inside.jpg" alt="Inside of the printed antenna cap: three gold SMA connectors with leads attached, the camera board behind them and the antennas fitted on top" width="420">

*Inside the antenna cap, seen from the open back, with the camera board and the antenna leads fitted.*

## What the first build showed

- **Back cover screws:** worked very well
- **Cap screws:** the lower ones, underneath the cap, could not be reached. The cap was epoxied on. The next version needs screws that can be reached from outside or through the open back
- **Fan:** never started. The closed case idles at about 61 to 64 °C, just under the 65 °C trigger. See [fan wiring](#fan-wiring) for the new setting
- **Battery section:** revised after the first print to make more room for folded USB cables. The revised one is in `stl/v5/` and its fit has not been confirmed
- **Feet:** too large. Smaller ones in the style of the V3 17 mm base are being drawn, so the old full-size feet are not included. The test ring here matches the old feet, so wait for its update too

### Planned for the final version

- Back panel access for repairs: fan, hub, camera ribbon and antenna leads
- Better airflow if the closed-case test calls for it, and possibly a different fan
- PETG or ASA instead of PLA+

## What changed from V4

| | V4 | V5 |
|---|---|---|
| Case depth, front face to back ribs | 69 mm | 45 mm |
| Height to top of cap, no antennas or feet | 311 mm | 358 mm |
| Fan | Fan board between the Pi and radio HAT | Pimoroni Fan SHIM on the screen's upper corner post, beside the boards |
| Radio HAT | On tall headers above the fan board | Directly above the Pi |
| Antennas | LoRa, SDR, GPS and a spare | LoRa, GPS and SDR |
| Ethernet | Sealed RJ45 connector | USB adapter when needed |
| Sealed USB-A and USB-C | Yes | Yes, both fed from the internal USB hub |

Taking out the fan board brought the electronics from 61.9 mm down to 37.5 mm, measured from the front of the glass to the top of the radio HAT. The battery no longer fits behind the Pi's USB plugs, so it sits lower and the case is taller.

The screen mounts, battery compartment and door rails are carried over from V4. The V5 door is shorter front to back, so its click needs a test print.

<img src="../drawings/v5_front_detail.png" alt="Close-up renders of the cap and the lower front, both with upright round-ended slots" width="360">

The slots and screw heads on the cap and lower front are decoration. They do not cool anything.

## Print files

Files are in `stl/v5/`, already turned to print orientation.

| File | Walls | Infill | Supports |
|---|---|---|---|
| `1_battery_door` | 4 | 30% | None |
| `2_battery_section` (revised December 27) | 4 | 30% | On, check the preview |
| `3_feet_test_ring` (old feet, to be replaced) | 3 | 25% | None |
| `4_antenna_cap` | 4 | 25% | None |
| `5_back_cover` | 4 | 25% | None |
| `6_main_body` | 4 | 25% | On |

The side hatch is the V4 one. The main body and back cover are about 230 mm long, so they need a bed of around 250 mm. Print the door and battery section first, and check that the door slides and clicks.

Before printing the battery section, plug in the USB cables and fold them without forcing. They should reach no more than 38 mm from the face of the USB ports

0.4 mm nozzle, 0.20 mm layers, 100% scale, 5 mm brim. PLA+ is for fit prototypes only.

Clear all support from the door opening. Before fitting a battery, check inside for sharp edges or leftover plastic that could press on the pack. V4 feet do not fit V5.

## Fan wiring

<img src="../drawings/fan_wiring.png" alt="Wiring diagram: header pin 4 to Fan SHIM hole 4 for 5 V, pin 6 to hole 6 for ground, pin 32 to hole 12 for fan control" width="480">

**Do not plug the Fan SHIM onto the header with this radio HAT.** The SHIM's fan control uses GPIO 18, which is the HAT's LoRa chip select. Its LED uses GPIO 14 and 15, which carry the GPS serial data. Mount it off the header and run three wires:

| Wire | Pi header | SHIM hole |
|---|---|---|
| 5 V | Pin 4 | 4 |
| Ground | Pin 6 | 6 |
| Control | Pin 32 (GPIO 12) | 12 |

Work with the power off. Confirm the SHIM's holes by holding it over the header, and check for shorts with a meter before powering up. 5 V sits right next to ground.

Do not install the Pimoroni fan software, because it drives GPIO 18. Use the Pi's own overlay in `/boot/firmware/config.txt`:

```
dtoverlay=gpio-fan,gpiopin=12,temp=55000,hyst=8000
```

This turns the fan on at 55 °C and off at 47 °C. It is on or off only. The earlier 65 °C setting was too high for the closed case. The 55 °C setting has not been tested yet.

### Bench result, December 27, 2026

Tested in open air with the first setting, on at 60 °C and off at 50 °C:

- The fan followed GPIO 12 and came on by itself under load
- Peak 71 °C with all four cores loaded, in a run of under a minute
- 51 °C about 45 seconds after the load stopped
- No low-voltage warnings
- The Pi restarted once during the first fan test, before the wiring was soldered. Cause not found

### Closed case, December 27 to 28, 2026

Three short tests: one minute idle, then full load on all four cores, then cooling down. The fan setting was still on at 65 °C and off at 57 °C.

| Test | Idle | Under full load | Cooling down |
|---|---|---|---|
| 1, near a fireplace | 61 to 63 °C | 80 °C in 50 seconds, still climbing | 80 to 58 °C in 70 seconds |
| 2, near a fireplace, fan already on | 58 to 61 °C | Leveled off at 75 to 76 °C after 90 seconds | 77 to 58 °C in 70 seconds |
| 3, normal room | 59 °C | 78 °C in 30 seconds, stopped there | 77 to 58 °C in 70 seconds |

- No throttling from heat
- The fan clears heat quickly, but the 65 °C setting starts it late
- The fan has been heard running when its control says off. Cause not found
- Everyday use sits near 60 °C. Heavy radio scanning is marginal with the case closed
- One low-voltage warning, 22 seconds long, on December 28. Cause not found
- Case and battery temperature were not measured

Not tested yet: 15 minutes of load, the 55 °C setting, or cooling in a closed case with the fan running.

## Check on your own parts

- Measure the fan's center from the SHIM's corner hole. The USB plugs clear the fan by about 1 mm in the model
- Measure how far each USB device sticks out of the hub. There is 0.4 mm to spare at the screen's board
- Right-angle USB plugs are needed below the Pi, about 13 mm of room
- Fit the screen and fan screws before the hub, which covers two of them
- Attach the LoRa antenna before starting any mesh software
