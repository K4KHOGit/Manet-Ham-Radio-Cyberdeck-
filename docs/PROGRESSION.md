# The story so far: V1 to V6

Every version taught something the next one used. Private text and labels in the photos are blurred.

## V1: make it work (October 2026)

A Raspberry Pi, a radio board, a 7-inch touchscreen and a power bank, held in one hand.

<img src="photos/v1_first_power_up.jpg" alt="Hand holding the first bare build, its 7-inch screen full of text with two antennas behind it" width="250"> <img src="photos/v1_first_side.jpg" alt="Side view of the first build in one hand: screen, circuit boards, antenna and strapped-on power bank" width="208"> <img src="photos/v1_beside_tx500.jpg" alt="The first build standing on a green block beside a TX-500MP radio" width="322">

*Left and middle: the first build in the hand. Right: standing next to a TX-500MP radio.*

Next it was strapped to a dummy radio body, which gave the project its shape.

<img src="photos/v1_software_build.jpg" alt="The 7-inch screen on the dummy radio body, showing the Meshtastic software being built" width="243"> <img src="photos/v1_satellites.jpg" alt="The build showing a satellite map beside a TX-500MP radio" width="316"> <img src="photos/v1_side.jpg" alt="Side view of the screen and boards strapped to the dummy radio body" width="257">

*Left: building the Meshtastic messaging software. Middle: tracking satellites. Right: the side view, cables and all.*

<img src="photos/v1_beside_dummy_radio.jpg" alt="The build beside the dummy radio that inspired its shape, with a folding keyboard" width="380"> <img src="photos/v1_measuring.jpg" alt="Calipers reading 100.9 mm across the 7-inch screen" width="375">

*Left: beside the radio that inspired it. Right: measuring for the first printed case.*

Then came the first printed case.

<img src="photos/v1_printed_ft8.jpg" alt="First black printed case with its screen lit, beside a TX-500MP radio" width="380"> <img src="photos/v1_printed_case.jpg" alt="First printed case with three antennas in front of a neon city poster" width="237">

*The first printed case. Left: receiving radio signals at the end of October. Right: scanning for wireless signals in November.*

**What it taught:** the idea works. The loose cables and boards needed a real case.

## V3: a proper case (November to December 2026)

The first case designed from the ground up, with angled antennas, a camera and feet. A small second display sat below the screen.

<img src="photos/v3_build.jpg" alt="MANET V3 with three antennas, a colorful desktop on its screen and a second small display below" width="280"> <img src="photos/v3_beside_tx500.jpg" alt="MANET V3 standing beside a TX-500MP radio, its lower display showing 14.037 MHz" width="287">

*Left: V3 running. Right: V3 beside a TX-500MP, with the lower display showing the radio's frequency.*

**What it taught:** the small gray feet were a favorite. The case had too little room for plugs, and the antenna holes had to be drilled bigger.

[V3 printing details](notes/v3_printing.md)

## V4: a new screen (December 24 to 26, 2026)

A tall 7.9-inch screen changed everything, so the case started over around it.

<img src="photos/v5_first_bench.jpg" alt="The bare 7.9-inch screen, camera and antennas running on a bench beside a TX-500MP radio" width="270"> <img src="drawings/v4_render.png" alt="Computer drawing of the V4 handheld" width="300">

*Left: the new screen on the bench. Right: a computer drawing of V4.*

**What it taught:** the screen mounts and the sliding battery door worked very well. The case was too deep.

[V4 printing details](notes/v4_printing.md) · [V4 build notes](notes/v4_build_notes.md)

## V5: slim, and alive (December 27, 2026)

The fan moved to the side of the boards. That took the case from 69 mm deep to 45 mm.

<img src="photos/v5_build.jpg" alt="Finished black V5 with K4KHO on its cap, beside a TX-500MP radio and a power bank" width="430"> <img src="photos/v5_cap_inside.jpg" alt="Inside of the V5 antenna cap with three gold connectors and the camera board" width="380">

*Left: V5 running. Right: inside its antenna cap.*

**What it taught:**

- The back cover screws worked very well
- One melted-in nut sank too deep in the cap, so the cap had to be glued on
- A screw post blocked the two lower screen screws
- The case was too tall and the feet were too big
- It runs warm with the case closed: about 60 °C idle and 76 to 80 °C under full load

[V5 build notes](notes/v5_build_notes.md)

## V6: the last version of this case (designed December 28, 2026)

![V6 pulled apart, with the changed parts in orange](build_guide/v6_parts.png)

*A computer drawing. V6 has not been printed yet.*

| Problem in V5 | What V6 does |
|---|---|
| Melted nuts sink or strip | Plain nuts slide into slots by hand |
| Cap screws could not be reached | The cap slides in on rails, and the back cover locks it |
| Screw post blocked the screen screws | The post is now a small block you add afterward |
| Too tall | 303 mm instead of 378 |
| Big battery inside | Slim power bank in a box on the back |
| Plugs pressed on the side panel | The panel is raised a little |

**Still to do:** print the joint test, fix two thin spots, solve the cooling, and try a power bank in it.

[Build it from zero](BUILD_FROM_ZERO.md) · [V6 notes](notes/v6_notes.md)
