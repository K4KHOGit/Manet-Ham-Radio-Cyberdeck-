# Parts list

What goes inside the case and what connects to it. This list is still being updated.

**Building V6?** Use the shopping list in the [picture guide](docs/BUILD_FROM_ZERO.md#what-to-buy). The lists below are for V4 and V3.

## V4 parts

V4 was partly printed, then replaced by V5. These are the parts it was designed around.

| Qty | Part | Details |
|---|---|---|
| 1 | Raspberry Pi 4 Model B, 8 GB | Same as V3 |
| 1 | HackerGadgets RTL-SDR/LoRa/GPS/RTC HAT | Same as V3, **SMA version** |
| 1 | Fan board, stacked between the Pi and the radio HAT | Model to confirm |
| 1 | Waveshare 7.9-inch HDMI LCD | 400 x 1280, capacitive touch. Use its Pi 4 HDMI adapter board |
| 1 | VINTELEIN 12V 15000 mAh battery pack | 57.75 Wh listed. Runs the Pi from its USB-C port. Measured 103 x 69 x 25.5 mm |
| 1 | IOGEAR USB hub | Fits beside the Pi |
| 1 | Raspberry Pi Camera Module 2 | Mounts in the cap |
| 1 | ALFA AWUS036ACM USB Wi-Fi adapter | Outside the case. Cradle to be designed |
| 3 or 4 | SMA female-to-female waterproof bulkhead adapter | Middle thread 8.0 mm or less |
| 3 | SMA male-to-male jumper, 6 inch | Radio HAT to cap |
| 1 | Sealed USB-A and USB-C bulkhead connector, M24 | 24.5 mm hole |
| 1 | Sealed M23 RJ45 pass-through | Hole with one flat side |
| As needed | M3 heat-set inserts (4.0 mm bore), M3 screws, small self-tapping screws for the camera | Counts to confirm |

Internal leads are listed in the [V4 build notes](docs/notes/v4_build_notes.md#internal-leads).

# V3 parts

Items marked **to confirm** have not been checked against the V3 build.

## Core electronics

| Qty | Part | Details | Status |
|---|---|---|---|
| 1 | Raspberry Pi 4 Model B, 8 GB | Main computer | Confirmed |
| 1 | [HackerGadgets RTL-SDR/LoRa/GPS/RTC HAT](https://hackergadgets.com/products/rtl-sdr-lora-gps-rtc-hat-for-raspberry-pi) | RTL2832U + R860 SDR, SX1262 LoRa (860-960 MHz), GNSS, PCF85063A clock. SMA or U.FL; antennas optional | Confirmed; connector version to confirm |
| 1 | [52Pi 7-inch Capacitive Touch Screen with Mount Hole](https://www.microcenter.com/quickview/688945/52pi-7-inch-capacitive-touch-screen-with-mount-hole-for-raspberry-pi) | EP-0186, 1024 x 600 IPS. Includes HDMI cable, HDMI to micro HDMI adapter and USB-C touch cable | Confirmed |
| 1 | MakerFocus UPSPack V3P with battery | 5 V / 3 A output | Confirmed |
| 1 | [Sequent Microsystems Smart Fan HAT](https://sequentmicrosystems.com/products/smart-fan-hat-for-raspberry-pi) V6.1 | 40 x 40 x 10 mm, 6 CFM fan; runs from the Pi's 5 V | Confirmed |
| 1 | ALFA AWUS036ACM USB 3.0 Wi-Fi adapter | Dual-band AC1200 (2.4/5 GHz), comes with two 5 dBi antennas | Confirmed |
| 1 | [Raspberry Pi Camera Module 2 NoIR](https://www.raspberrypi.com/products/pi-noir-camera-v2/) | 8 MP, IMX219 | To confirm; mount files coming later |
| 1 | SanDisk microSD card, 64 GB | Operating system and storage | Confirmed |

## Antennas

Never transmit on LoRa without its antenna connected.

| Qty | Antenna | Status |
|---|---|---|
| 1 | Meshnology 915 MHz LoRa, 20 cm omni, SMA male, listed at 10 dBi (sold as a 2-pack with U.FL-style to SMA bulkhead cables). Outside 915 MHz regions, use one for your local band | Confirmed |
| 1 | HYSHIKRA RH795 telescopic, 70-1000 MHz, SMA male (receive, for the SDR) | Confirmed; SDR use to confirm |
| 1 | GPS, cylindrical, from HackerGadgets (sold as an antenna option with the HAT) | Confirmed |
| 1 | ANTOSIYA directional PCB Yagi, 2.4/5.8 GHz Wi-Fi, 12 dBi, SMA male | Confirmed |

## RF connectors and cables

| Qty | Part | Status |
|---|---|---|
| 3 (two 2-packs) | onelinkmore SMA female-to-female waterproof bulkhead adapter, 50 ohm, with O-ring | Confirmed; the cap's 6.4 mm holes had to be drilled out to fit (final size to confirm) |
| 1 pack of 5 | Superbat SMA male-to-male jumper, 6 inch, RG316 | Confirmed; number used to confirm |

Check SMA versus RP-SMA before connecting Wi-Fi parts. They screw together but do not make a proper connection.

## Case hardware

| Qty | Part |
|---|---|
| 18 | M3 x 5 heat-set inserts (4.0 mm bore) |
| As needed | M3 socket screws and M2.5 self-tapping screws |
| 2 | M3 x 10 mm screws for the optional 17 mm base (not 12 mm or longer) |
| 1 each | IP67 USB-A, RJ45 and USB-C PD bulkhead connectors |
| 1 | 12 mm push button |

Printed parts are listed in the [README](README.md#v3-superseded).

## Optional gear

- HF radio: Lab599 TX-500MP
- **Wireless bridge: LiNK500MP Mk2 by DIY599.** A major part of the system: it carries sound and control between the radio and the computer over Bluetooth
- 2 m packet/APRS: BTech UV-Pro (to confirm)
- HackRF One, which may need a powered USB hub (to confirm)
- Discovery+ display module
- Wireless mini keyboard (to confirm)
