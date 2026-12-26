# MANET V4 build notes

December 26, 2026. First prototype. The main body is printed and holds the screen, boards and hub; the rest is not assembled yet. Left and right are as seen from the front.

## Before you start

- **Not heat-tested or drop-tested, and only partly fit-tested.** Apart from the main body, the model was only checked digitally for overlaps.
- **Lithium battery next to a Raspberry Pi:** heat has not been measured and no safety review has been done. Bench-test it open and attended, and have someone qualified check the design before you carry it.
- **Never drill or screw into the battery section.** The battery sits right behind its walls.
- PLA+ is for fit prototypes only. It softens at about 55 to 60 C. Use PETG or ASA for field use.

## Sizes the case is built around

| Item | Size | Source |
|---|---|---|
| Case, without antennas | 78 wide (about 82 at the side panels and cap fins) x about 312 tall x 69 mm deep (about 72 at the cap) | Model |
| Screen glass | 69.2 x 207.8 mm | Width measured, height listed |
| Glass to the tips of the top header pins | 61.9 mm | Measured |
| Lower edge of the HAT boards to the bottom of the glass | 72.5 mm | Measured |
| USB hub face to HDMI adapter face | 73.5 mm | Measured |
| Battery | 103 x 69 x 25.5 mm | Measured |

The hub, flash drive, dongle and hub port positions were read off photos.

## Measure these on your own parts

- SMA bulkhead middle thread: the cap holes are 8.2 mm, for a thread of 8.0 mm or less
- USB connector nut: about 30 mm or less at its widest. The hole is 24.5 mm
- Ethernet connector: the hole is 23.4 mm round and 22.4 mm across the flat
- GPS antenna: about 22 mm wide or less
- Antenna bases: 18 mm wide or less, to turn inside the cap's raised collars. This was estimated from photos

## Antennas

- Left: LoRa. Right: SDR. Behind the middle: GPS. Middle: spare, capped
- The outer two lean 26 degrees
- Never transmit on LoRa without its antenna connected

## Internal leads

- USB-A male to male (USB 3.0) and USB-C to USB-C, from the hub to the side connector, with low right-angle plugs at the hub. Use the male-to-male lead only for this link
- Slim or flat Ethernet, about 30 cm. There is less than 7 mm beside the boards
- Low right-angle USB-C for the Pi's power, and another at the battery (14.8 mm of room)
- The side USB-C connector is for data only. Do not plug a charger into it

## Assembly order

1. With the cap off the body, fit the camera, SMA connectors, nuts and jumpers. Then bolt the cap on.
2. Tape the USB hub, with its drive and dongle, into the left pod from inside.
3. Put the screen and boards in from the front, without the HDMI adapter or the Pi's power plug.
4. Fit those two through the right hatch.
5. Fit the side connectors and leads, then the cable bracket, battery section, back cover and door.

## Battery swap

Shut the Pi down first. Take the feet off, slide the door out toward the back, draw the battery down and move the plug to the fresh one. Charge batteries outside the case.

## Estimates, not test results

- Battery door under a 50 g jolt: about 2.3 times the load in PETG. Leaves out repeated knocks, heat and the click latches
- Tipping forward: about 21 degrees with the feet, about 11 without
