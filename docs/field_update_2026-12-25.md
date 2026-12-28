# MANET field update, December 25, 2026

## Goal
A computer and a radio working as a pair, with as few separate devices as possible. The new slim V4 case is built around a 7.9 inch 400x1280 touch screen.

## Working on the bench
- 7.9 inch screen, rotated, with touch.
- Tablet desktop: a separate wide desktop viewed in a browser (noVNC). Desktop icons grouped by task.
- TX-500MP CAT and audio over Bluetooth (LiNK500).
- XARA modem, and native VarAC (beta) connected to it. No Wine.
- JTDX and Fldigi receiving.
- LoRa mesh node starts cleanly; real-time clock works.

## Not yet proven
- No on-air test tonight: no Winlink message, VarAC contact or digital-mode transmission in this session.
- VarAC cannot tune the radio; a helper script follows its log. KISS features are off.
- Tablet over the Pi's own hotspot (needed away from a shared network).
- SSTV and WSJT-X not opened; tablet audio not yet confirmed by ear.
- V4 case fit, heat and strength.

## Known faults
- The radio HAT's SDR antenna connector broke. A solder repair did not restore reception. A replacement, or a separate USB SDR, is planned.
- No GPS fix seen tonight.
- The Discovery+ display is retired from the radio chain.

## Open question
What should the built-in 400x1280 screen do? Wish: a full-screen, MPU5-style diagnostic and control panel.
