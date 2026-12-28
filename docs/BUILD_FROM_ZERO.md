# Build the MANET V6, starting from zero

You don't need to know anything about computers, radios or 3D printing. Go one picture at a time.

![The MANET V6 from the front and the back, with every part named](build_guide/v6_meet_the_manet.png)

> **Read this first.** This is the newest design, and it is still being tested. The version before it, V5, was built and runs. V6 has **not been printed yet**, and four of its files come after a small joint test. Cooling with the case closed is **not solved**, so don't leave it running closed and alone. Have someone who knows electronics check your work before you use a battery in it.

## What is it?

A small computer in a tough case, with radios built in. It can:

- **Send and get text messages by radio**, with no phone company (LoRa)
- **Listen** to many kinds of radio signals (SDR)
- **Know where it is** (GPS)
- **Do normal computer things** on a touch screen

![The electronics pulled apart and named, compared to parts of a body](build_guide/v6_whats_inside.png)

## Words you will see

| Word | What it means |
|---|---|
| Raspberry Pi | A whole computer on one small board |
| HAT | A board that presses on top of the Raspberry Pi |
| LoRa | A radio that sends short messages a long way |
| SDR | A radio receiver that the computer controls |
| Lead | A short, thin cable |
| M3 x 8 | A screw 3 mm thick and 8 mm long |
| Plain nut | The ordinary six-sided metal nut a screw goes into |
| Solder | Joining wires with hot, melted metal |
| STL | A file that tells a 3D printer what shape to make |
| Supports | Extra plastic the printer adds under parts that hang in the air. You snap it off after |

## What to buy

| Qty | Part | What it does |
|---|---|---|
| 1 | Raspberry Pi 4, 8 GB | The computer |
| 1 | Memory card (microSD), 64 GB | Holds the software |
| 1 | HackerGadgets RTL-SDR/LoRa/GPS/RTC HAT, SMA version | The radios |
| 1 | Waveshare 7.9inch HDMI LCD, 400 x 1280 | The touch screen |
| 1 | Raspberry Pi Camera Module 2 and ribbon | The camera |
| 1 | Pimoroni Fan SHIM and 3 thin wires | The fan |
| 1 | IOGEAR GUH304C USB hub | More USB sockets |
| 1 | Sealed M24 USB-A and USB-C connector | The USB plug on the side |
| 3 | Waterproof SMA female-to-female connectors | Join the antennas to the case |
| 3 | Short SMA leads | Join those connectors to the radio board |
| 3 | Antennas: LoRa for your country, SDR, GPS | The ears |
| 1 | Slim USB-C power bank, 5 volts at 3 amps | The battery |
| 1 set | Short, slim, right-angle USB cables | Join it all together |

The battery box is drawn around a Nitecore NB10000 Gen4 (about 116 x 47 x 14.5 mm). It has **not been tested** with this build. Measure your power bank before you print the box.

**Screws**

| Qty | Size | Where |
|---|---|---|
| 6 | Plain M3 nuts, 5.5 mm wide | Cap 2, body 2, screw blocks 2 |
| 2 | M3 x 12, round head | Back cover, top corners |
| 2 | M3 x 12, flat head | Back cover, halfway down |
| 2 | M3 x 20, round head | Battery box, cover and base |
| 4 | M2.5 (to be confirmed) | Screen |

"Round head" here means a socket head screw, the kind a hex key fits. Lengths are worked out from the 3D model. Test each one by hand first, and stop if it goes tight early.

**Tools:** a 3D printer with a bed of about 250 mm, a soldering iron (for 3 fan wires), 2 and 2.5 mm hex keys, small screwdrivers, an 11 mm socket, tape and a marker.

## Build it

### Before you start: print the joint test

![The small test print: a nut slot, three grooves and a window for the side panel](build_guide/v6_test.png)

Every printer is a little different. This small test shows if the parts will fit on yours. Print these three from [`stl/v6`](../stl/v6):

- `V6_1_joint_test`
- `V6_1b_joint_test_rail`
- `V6_10_side_panel`, with a brim. You keep this one if it fits

Try the slider in the grooves marked 15, 20 and 30. The best one slides by hand and doesn't wobble. The real parts use 20.

### Step 1: Print the pieces

![The nine printed shapes with their file names and support settings](build_guide/step_01_print.png)

They are already turned the right way up. Print the screw block twice.

**Not here yet:** the base, cap, main body and screw block. They come after the joint test.

| Part | How solid (infill) |
|---|---|
| Base, battery box | 30% |
| Battery lid, side panel | 40% |
| Screw blocks | 60% |
| Everything else | 25% |

PLA+ is fine for a test. For real use, choose PETG or ASA, because PLA+ goes soft in a hot car. Clean any support plastic out of the slots and grooves.

### Step 2: Slide in the nuts

![Where the 6 plain nuts go](build_guide/step_02_nuts.png)

Here is one cut open, so you can see how it holds:

![A plain nut sliding into its slot, with the screw going through it](build_guide/step_02_nut_closeup.png)

### Step 3: Fill the cap

![The camera and three antenna connectors going into the cap](build_guide/step_03_cap.png)

### Step 4: Slide the cap on

![The cap sliding onto the body from the back](build_guide/step_04_cap_on.png)

### Step 5: Add the side USB plug

![The sealed USB plug going into the round hole on the side](build_guide/step_05_usb.png)

### Step 6: Build the brain on a table

![The computer, radio board and fan joining the back of the screen](build_guide/step_06_brain.png)

**The fan has 3 wires.** Don't press the fan board onto the pins. Solder it like this, with everything unplugged:

![Fan wiring: pin 4 to hole 4, pin 6 to hole 6, pin 32 to hole 12](drawings/fan_wiring.png)

If you have never soldered, ask someone who has. A wrong wire here can kill the computer. The [build notes](notes/v5_build_notes.md#fan-wiring) explain the fan setting.

**Put the software on:**

1. On any computer, get [Raspberry Pi Imager](https://www.raspberrypi.com/software/).
2. Use it to put Raspberry Pi OS on the memory card.
3. Add the screen's settings from the [Waveshare page](https://www.waveshare.com/wiki/7.9inch_HDMI_LCD).
4. Put the card in the Pi. Screw on the antennas. Then plug in the power.

You should see a desktop. If you don't, stop and fix it now, while everything is easy to reach. Then shut it down and unplug it.

### Step 7: Slide the brain into the front

![The screen and computer sliding into the front of the body](build_guide/step_07_screen_in.png)

### Step 8: Plug everything together

![A map of every cable and where it goes](build_guide/step_08_plug_in.png)

The camera ribbon is different: lift the small plastic bar on its socket, slide the ribbon in straight, then press the bar down.

### Step 9: Add the screw blocks and the base

![Two screw blocks sliding up and the base sliding in from the back](build_guide/step_09_base.png)

### Step 10: Close the back

![The back cover and battery box going on, with their six screws](build_guide/step_10_back.png)

### Step 11: Snap on the side panel

![The side panel covering the window in the side](build_guide/step_11_side.png)

### Step 12: Drop in the battery

![The power bank dropping into the box and the lid sliding on](build_guide/step_12_battery.png)

### Step 13: Antennas, feet, power on

![Three antennas going on top and the feet pushing on below](build_guide/step_13_finish.png)

## Did it work?

- [ ] The screen lights up and shows a desktop
- [ ] Touching the screen moves the pointer
- [ ] The fan starts when the computer gets warm
- [ ] The case feels warm, not hot
- [ ] Nothing rattles, and the back cover lies flat

## If something is wrong

| What you see | Try this |
|---|---|
| Black screen | Check the HDMI bridge and the power plug behind the side panel |
| Picture but no touch | Check the USB cable between the screen and the computer |
| It keeps turning off | The power bank may be too weak or in a low-power mode. It must give 5 volts at 3 amps |
| The fan never spins | Check the 3 wires, then the fan setting in the [build notes](notes/v5_build_notes.md#fan-wiring) |
| The back won't close | A cable is pinched, or the USB hub is not in its pocket |
| It gets very hot | Shut it down and open the back. Let it cool |

## Four rules

1. **Antenna first, then LoRa.** Never turn the LoRa radio on without its antenna.
2. **No charger in the side USB plug.** Ever.
3. **Take the battery out before you open the case.**
4. **Never use a swollen, dented or hot battery.**

---

*Pictures are drawn from the 3D model. The real parts have more detail.*
