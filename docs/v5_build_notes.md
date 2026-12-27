# MANET V5 slim case: build notes

<img src="manet_v5_vs_v4.png" alt="Renders of the V4 and V5 handhelds side by side. V4 is 69 mm deep and V5 is 45 mm deep" width="480">

*Computer renders. The screen shows a mockup with made-up data.*

**Status: first test parts, December 27, 2026.** Only the three parts in `stl/v5/` are ready to print, and none has been printed yet. The main body, back cover and cap are drawn but still wait for measurements. Fit, heat, strength and weather resistance are **untested**.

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

<img src="manet_v5_front_detail.png" alt="Close-up renders of the cap and the lower front, both with upright round-ended slots" width="360">

The slots and screw heads on the cap and lower front are decoration. They do not cool anything.

## Test prints

Files are in `stl/v5/`, already turned to print orientation.

| File | Walls | Infill | Supports |
|---|---|---|---|
| `1_battery_door` | 4 | 30% | None |
| `2_battery_section` | 4 | 30% | On, build plate only |
| `3_feet_test_ring` | 3 | 25% | None |

0.4 mm nozzle, 0.20 mm layers, 100% scale, 5 mm brim. PLA+ is for fit prototypes only.

Clear all support from the door opening. Before fitting a battery, check inside for sharp edges or leftover plastic that could press on the pack. V4 feet do not fit V5.

## Fan wiring

<img src="v5_fan_wiring.png" alt="Wiring diagram: header pin 4 to Fan SHIM hole 4 for 5 V, pin 6 to hole 6 for ground, pin 32 to hole 12 for fan control" width="480">

**Do not plug the Fan SHIM onto the header with this radio HAT.** The SHIM's fan control uses GPIO 18, which is the HAT's LoRa chip select. Its LED uses GPIO 14 and 15, which carry the GPS serial data. Mount it off the header and run three wires:

| Wire | Pi header | SHIM hole |
|---|---|---|
| 5 V | Pin 4 | 4 |
| Ground | Pin 6 | 6 |
| Control | Pin 32 (GPIO 12) | 12 |

Work with the power off. Confirm the SHIM's holes by holding it over the header, and check for shorts with a meter before powering up. 5 V sits right next to ground.

Do not install the Pimoroni fan software, because it drives GPIO 18. Use the Pi's own overlay in `/boot/firmware/config.txt`:

```
dtoverlay=gpio-fan,gpiopin=12,temp=65000,hyst=8000
```

This turns the fan on at 65 °C and off at 57 °C. It is on or off only.

### Bench result, December 27, 2026

Tested in open air with the first setting, on at 60 °C and off at 50 °C:

- The fan followed GPIO 12 and came on by itself under load
- Peak 71 °C with all four cores loaded, in a run of under a minute
- 51 °C about 45 seconds after the load stopped
- No low-voltage warnings
- The Pi restarted once during the first fan test, before the wiring was soldered. Cause not found

Not tested yet: 15 minutes of load, the 65 °C setting, or any run in a closed case.

## Before printing the rest

- Measure the fan's center from the SHIM's corner hole. The USB plugs clear the fan by about 1 mm in the model
- Measure how far each USB device sticks out of the hub. There is 0.4 mm to spare at the screen's board
- Right-angle USB plugs are needed below the Pi, about 13 mm of room
- Fit the screen and fan screws before the hub, which covers two of them
- Attach the LoRa antenna before starting any mesh software
