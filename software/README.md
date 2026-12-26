# Deck software (Raspberry Pi 4, Debian 13)

Scripts from the K4KHO build. They are copies for reference, not an installer.

| File | What it does |
|---|---|
| `tablet-desktop-run.sh` | Second desktop for a tablet browser (labwc headless + wayvnc + noVNC), HTTPS and password |
| `radio-audio.py` | Receive-only radio audio to the tablet browser |
| `winlink-xara`, `winlink-xara-stop` | One-tap HF Winlink with the XARA modem and Pat; stop forces PTT off |
| `xara-modem` | Starts XARA for Pat or VarAC |
| `xara-screen` | XARA's view-only web page, dark mode |
| `varac-start`, `varac-tune` | Starts native VarAC with XARA; tunes the radio from VarAC's log |

Needs `rigctld` on localhost:4532 and the radio's Bluetooth audio. Set `LINK500_MAC` to your adapter's address.
You are responsible for your own transmissions. Test with a dummy load or low power.
