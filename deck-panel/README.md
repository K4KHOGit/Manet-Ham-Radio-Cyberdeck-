# MANET touch panel

One portrait screen (400 x 1280) that runs the deck in the field, with big buttons for cold hands.
It is a small Python web server on `127.0.0.1:8095` and a set of pages shown in a Chromium app window.
Nothing listens on the network: every address is localhost.

## Pages

| Page | What it does | Transmits? |
|---|---|---|
| Home `/` | Status lights (CAT, RX audio, GPS, mesh, power), frequency, local and UTC clocks, app buttons | No |
| FT8 / JTDX `/jtdx` | Waterfall, decodes with colours, band buttons, open-spot finder, CALL, CQ, HALT TX, MONITOR, CLEAR | Yes, through JTDX, two taps |
| JS8 | Separate panel on port 8096 (not in this folder yet) | Yes, through JS8Call |
| CW `/cw` | Morse decoder on the radio audio (decoder from the Discovery+ project) | No |
| CW scripts `/cwscript` | SOTA, chase, POTA, ragchew, phrases, prosigns and alphabet, each letter with its dits and dahs | No |
| Log `/log` | SOTA / POTA / general log. Frequency from the TX-500, or MANUAL (type MHz or tap a band, 160 m to 70 cm) for any other radio. Writes ADIF and SOTA CSV v2 per UTC day | No |
| Winlink / XARA `/winlink` | Pat and XARA status, start, stop, split view (Pat top half, XARA bottom half) | Only when Pat connects |
| Windows `/windows` | Every open window: tap to bring it to the front, close with two taps | No |

COLOR cycles green, amber, red and DAY (black on white for sunlight). Pat and XARA follow it through the small
browser extension in `browser-theme/`.

## How JTDX is controlled

- Decodes and status come over JTDX's UDP link (WSJT-X protocol, `127.0.0.1:2237`). Replies (CALL) use that link too.
- JTDX 2.2.159 ignores the UDP "free text" request, so CQ, Enable Tx, Halt and Monitor press JTDX's own shortcuts
  (Alt+6, Alt+N, Alt+H, Alt+M) with `wtype`. `bin/jtdx-keys` sends keys only after it confirms JTDX's window has focus.
- Alt+N and Alt+M are toggles, so the server presses them only when Enable Tx or Monitor is off.
- HALT TX sends the keys, the UDP halt request and a `T 0` to rigctld.

## Status (January 1, 2027)

Verified on the deck: pages load, decodes and JTDX status reach the panel, CW decoder on a test signal,
log save / export / undo, window list, colours.
Not yet tested on the air: CALL and CQ from the panel, HALT TX through keys, XARA split view by touch.

## Install (outline)

1. Needs Python 3 with NumPy, Chromium, `wlrctl`, `wtype`, Hamlib `rigctld` on `127.0.0.1:4532`, JTDX with UDP on 2237.
2. Copy `server/` to `~/manet/ft8-screen/` and `bin/` to `~/bin/`.
3. Set your radio's Bluetooth audio source: `export MANET_RX_SOURCE=bluez_input.<your address>` (see `pactl list short sources`).
4. Load `browser-theme/` in the Pat and XARA Chromium windows (`--load-extension`).
5. Add `config/labwc-windowrules.xml` to your labwc rules.
6. Start with `bin/manet-home`.
