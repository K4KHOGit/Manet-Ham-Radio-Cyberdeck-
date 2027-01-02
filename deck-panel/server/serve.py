#!/usr/bin/env python3
"""Receive-only FT8 screen: JTDX decodes + waterfall of the radio audio. Never keys or tunes."""
import base64, struct, collections, glob, json, os, re, socket, subprocess, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import numpy as np
from cw_decode import CwDecoder

SRC = os.environ.get("MANET_RX_SOURCE", "bluez_input.XX:XX:XX:XX:XX:XX")   # your radio's Bluetooth audio source (pactl list short sources)
HERE = os.path.dirname(os.path.abspath(__file__))
LINE = re.compile(r"^\d{8}_(\d{6})\s+(-?\d+)\s+(-?[\d.]+)\s+(\d+)\s+\S\s+(.+)$")
rows = collections.deque(maxlen=160)
state = {"freq": None, "ptt": None, "seq": 0, "poll": 0.0, "audio": 0.0, "home": 0.0}

def audio():
    n, hop = 2048, 2000                       # 8 kHz: 4 rows a second
    while True:
        if time.time() - state["poll"] > 10: time.sleep(1); continue
        p = subprocess.Popen(["parec", "--device=" + SRC, "--rate=8000", "--channels=1",
                              "--format=s16le", "--latency-msec=250"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        buf = np.zeros(n)
        while time.time() - state["poll"] <= 10:
            b = p.stdout.read(hop * 2)
            if len(b) < hop * 2: break
            buf = np.concatenate((buf[hop:], np.frombuffer(b, "<i2")))
            db = 20 * np.log10(np.abs(np.fft.rfft(buf * np.hanning(n)))[:768] + 1)   # 0..3000 Hz
            db = db.reshape(384, 2).max(axis=1)
            v = np.clip((db - np.median(db) + 6) * 7, 0, 255).astype(np.uint8)
            state["seq"] += 1; state["audio"] = time.time()
            rows.append((state["seq"], base64.b64encode(v.tobytes()).decode()))
        p.kill(); p.wait(); time.sleep(2)

def rig():
    while True:
        if time.time() - max(state["poll"], state["home"]) <= 10:
            try:
                with socket.create_connection(("127.0.0.1", 4532), timeout=15) as s:
                    s.settimeout(15); f = s.makefile("rw")
                    for key, cmd in (("freq", "f"), ("ptt", "t")):
                        f.write(cmd + "\n"); f.flush(); r = f.readline().strip()
                        state[key] = int(r) if r.isdigit() else None
            except OSError:
                state["freq"] = state["ptt"] = None
        time.sleep(3)

def decodes():
    files = glob.glob(os.path.expanduser("~/.local/share/JTDX/*ALL*.TXT"))
    if not files: return []
    with open(max(files, key=os.path.getmtime), "rb") as f:
        f.seek(0, 2); f.seek(max(0, f.tell() - 20000)); text = f.read().decode("utf-8", "replace")
    cut = time.strftime("%Y%m%d_%H%M%S", time.gmtime(time.time() - 900))    # last 15 minutes only
    out = []
    for l in text.splitlines():
        m = LINE.match(l.strip())
        if m and l[:15] >= cut:
            out.append({"t": m[1], "db": int(m[2]), "hz": int(m[4]), "msg": re.sub(r"\s{2,}.*$", "", m[5])})
    return out[-40:]

def run(*a):
    try: return subprocess.run(a, capture_output=True, text=True, timeout=8).stdout.strip()
    except (OSError, subprocess.TimeoutExpired): return ""

def gps():
    try:
        with socket.create_connection(("127.0.0.1", 2947), timeout=3) as s:
            s.settimeout(3); s.sendall(b'?WATCH={"enable":true,"json":true}\n'); end = time.time() + 4
            for line in s.makefile("r"):
                m = json.loads(line)
                if m.get("class") == "TPV": return ("ok", "FIX") if m.get("mode", 0) >= 2 else ("warn", "NO FIX")
                if time.time() > end: break
        return ("warn", "NO DATA")
    except (OSError, ValueError): return ("bad", "GPSD DOWN")

health = {}
def checks():
    while True:
        if time.time() - state["home"] <= 15:
            link = "Connected: yes" in run("bluetoothctl", "info", SRC.split(".")[1])
            src = SRC in run("pactl", "list", "short", "sources")
            thr = run("vcgencmd", "get_throttled").partition("=")[2]
            temp = run("vcgencmd", "measure_temp").partition("=")[2].replace("'C", "")
            cat = state["freq"] is not None
            on = lambda n: subprocess.run(["pgrep", "-x", n], capture_output=True).returncode == 0
            health.update(temp=temp, lights=[
              ["CAT LINK", *(("ok", "CONNECTED") if cat else ("bad", "NO RADIO")), "Frequency comes from rigctld. If red: radio and LiNK500 on? Phone or CF-33 holding the LiNK500? See the field card."],
              ["RX AUDIO", *(("ok", "READY") if src else ("bad", "MISSING")), "The radio's Bluetooth audio source. It shows the device is there, not that signals are being heard." + ("" if link else " Bluetooth is disconnected.")],
              ["GPS", *gps(), "No fix indoors is normal. Check the antenna is on the HAT GPS socket, then try outside."],
              ["MESH", *(("ok", "SERVICE UP") if run("systemctl", "is-active", "meshtasticd") == "active" else ("bad", "DOWN")), "meshtasticd service only; it does not prove any node is heard. Never run LoRa without its antenna."],
              ["POWER", *(("ok", "OK") if thr == "0x0" else ("warn", "CHECK " + thr) if thr else ("warn", "UNKNOWN")), "Pi undervoltage and throttle flags since boot. Not battery percent."],
              ["SDR", "bad", "FAULT", "Known since Dec 25: HAT antenna connector broke and receive stayed dead. This light is a fixed note, not a test."]],
              jtdx=on("jtdx"), modem=on("xara"), js8=on("js8call"))
        time.sleep(5)


HOME = os.path.expanduser("~")
RADIO_APPS = {"jtdx": "JTDX", "js8call": "JS8Call", "xara": "XARA", "wsjtx": "WSJT-X", "fldigi": "fldigi"}
APPS = {   # name: (command, radio app it starts or None)
    "ft8": ([HOME + "/bin/jtdx-start"], "jtdx"),
    "js8": ([HOME + "/bin/js8-screen"], "js8call"),
    "winlink": (["lxterminal", "--title=Winlink XARA", "-e", HOME + "/bin/winlink-xara"], "xara"),
    "winlink-stop": (["lxterminal", "--title=XARA Stop", "-e", HOME + "/bin/winlink-xara-stop"], None),
    "pat": ([HOME + "/bin/pat-ui"], None),
    "close": ([HOME + "/bin/manet-home-close"], None),
    "close-jtdx": ([HOME + "/bin/manet-home-close", "jtdx"], None),
    "split": ([HOME + "/bin/winlink-split"], None),
    "split-close": ([HOME + "/bin/winlink-split", "close"], None),
    "xara-screen": ([HOME + "/bin/xara-screen"], None),
    "gps": ([HOME + "/bin/gps-gui"], None),
    "mesh": ([HOME + "/bin/meshtastic-dashboard"], None),
}
def running(n): return subprocess.run(["pgrep", "-x", n], capture_output=True).returncode == 0
def launch(name):
    if name not in APPS: return False, "Unknown app."
    cmd, radio = APPS[name]
    if radio:
        if running(radio): return True, RADIO_APPS[radio] + " is already running."
        busy = [RADIO_APPS[r] for r in RADIO_APPS if r != radio and running(r)]
        if busy: return False, "Radio is in use by " + ", ".join(busy) + ". Close it first: only one radio app at a time."
    env = dict(os.environ, DISPLAY=":0", WAYLAND_DISPLAY="wayland-0")
    subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, start_new_session=True)
    return True, "Starting. Give it a few seconds."

cw = {"poll": 0.0, "text": "", "wpm": None, "tone": None, "audio": False}
def cwloop():
    while True:
        if time.time() - cw["poll"] > 10: time.sleep(1); continue
        dec = CwDecoder()
        p = subprocess.Popen(["parec", "--device=" + SRC, "--rate=48000", "--channels=1", "--format=s16le",
                              "--latency-msec=100"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        while time.time() - cw["poll"] <= 10:
            b = p.stdout.read(4800 * 2)                     # 0.1 s
            if len(b) < 9600: cw["audio"] = False; break
            dec.feed(np.frombuffer(b, "<i2").astype(np.float32) / 32768)
            t = dec.current_text(); cw["audio"] = True
            cw.update(text=t or "", wpm=dec.wpm_estimate() if t else None, tone=round(dec.tone_hz) if t and dec.tone_hz else None)
        p.kill(); p.wait(); cw["audio"] = False; time.sleep(2)

THEME = os.path.join(HOME, ".config/manet-theme")
def get_theme():
    try: n = open(THEME).read().strip()
    except OSError: n = "green"
    return n if n in ("green", "amber", "red", "day") else "green"
def set_theme(n):
    open(THEME, "w").write(n + "\n")
    try:
        if n != "day": open(os.path.join(HOME, "manet/gps-map/theme"), "w").write(n)   # GPS has no day theme   # GPS dashboard reads this at start
    except OSError: pass
    fg, dim, hi = {"green": ("#39ff14", "#1f8a0f", "#0f3d0a"), "amber": ("#ffb000", "#a06e00", "#3d2a00"),
                   "red": ("#ff3b30", "#99231c", "#3a0c0a"), "day": ("#000000", "#444444", "#ffe08a")}[n]
    rc = os.path.join(HOME, ".config/labwc/themerc-override")
    if not os.path.exists(rc) or "manet-theme" in open(rc).read():     # never overwrite a file we did not write
        open(rc, "w").write("# written by manet-theme (MANET panel COLOR button)\n"
            f"window.active.title.bg.color: {hi}\nwindow.inactive.title.bg.color: #000000\n"
            f"window.active.label.text.color: {fg}\nwindow.inactive.label.text.color: {dim}\n"
            f"window.active.button.unpressed.image.color: {fg}\nwindow.inactive.button.unpressed.image.color: {dim}\n"
            f"window.active.border.color: {fg}\nwindow.inactive.border.color: {dim}\n")
        subprocess.Popen(["labwc", "--reconfigure"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if n != "day": subprocess.Popen([HOME + "/bin/radio-theme", n], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)   # taskbar

# ---- JTDX control over its UDP link (WSJT-X protocol, 127.0.0.1:2237) ----
MAGIC = 0xadbccbda
jt = {"id": b"JTDX", "addr": None, "seen": 0.0, "status": {}, "dec": collections.deque(maxlen=200), "n": 0}
class Rd:
    def __init__(s, buf): s.buf, s.i = buf, 0
    def take(s, n):
        if s.i + n > len(s.buf): raise IndexError("short packet")
        v = s.buf[s.i:s.i + n]; s.i += n; return v
    def u8(s): return s.take(1)[0]
    def b(s): return bool(s.u8())
    def u32(s): return struct.unpack(">I", s.take(4))[0]
    def i32(s): return struct.unpack(">i", s.take(4))[0]
    def u64(s): return struct.unpack(">Q", s.take(8))[0]
    def f64(s): return struct.unpack(">d", s.take(8))[0]
    def raw(s):
        n = s.u32(); return b"" if n == 0xffffffff else s.take(n)
    def str(s): return s.raw().decode("utf-8", "replace")
def wstr(x): x = x if isinstance(x, bytes) else x.encode(); return struct.pack(">I", len(x)) + x
def jt_send(kind, body):
    if not jt["addr"] or time.time() - jt["seen"] > 40: return False
    msg = struct.pack(">III", MAGIC, 2, kind) + wstr(jt["id"]) + body
    jt["sock"].sendto(msg, jt["addr"]); return True
def jtloop():
    so = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    so.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); so.bind(("127.0.0.1", 2237)); jt["sock"] = so
    while True:
        d, a = so.recvfrom(16384)
        try:
            r = Rd(d); m, sch, kind = r.u32(), r.u32(), r.u32()
            if m != MAGIC: continue
            jt.update(id=r.raw(), addr=a, seen=time.time())
            if kind == 1:
                st = {"dial": r.u64(), "mode": r.str(), "dx": r.str(), "report": r.str(), "txmode": r.str(),
                      "txen": r.b(), "tx": r.b(), "decoding": r.b(), "rxdf": r.u32(), "txdf": r.u32(),
                      "de": r.str(), "grid": r.str()}
                if jt["status"].get("dial") and st["dial"] != jt["status"]["dial"]: jt["dec"].clear()   # new band: old decodes go
                jt["status"] = st
            elif kind == 2:
                new = r.b(); ms = r.u32(); snr = r.i32(); dt = r.f64(); df = r.u32(); mode = r.str(); msg = r.str()
                low = r.b()
                if not new: continue
                jt["n"] += 1
                t = time.strftime("%H%M%S", time.gmtime(ms / 1000))
                jt["dec"].append({"k": jt["n"], "t": t, "ms": ms, "db": snr, "dt": dt, "hz": df, "mode": mode,
                                  "msg": msg.strip(), "raw": msg, "low": low, "at": time.time()})
            elif kind == 3:
                jt["dec"].clear()
            elif kind == 6:
                jt["addr"] = None
        except Exception:     # a bad packet must never stop the listener
            pass
def jt_monitor():
    """True if JTDX's audio input is flowing, False if paused (Monitor off), None if JTDX has no input."""
    out = run("pactl", "list", "source-outputs"); pid = run("pgrep", "-x", "jtdx")
    for blk in out.split("Source Output #"):
        if pid and "QtPulseAudio:" + pid in blk: return "Corked: no" in blk
    return None
def jt_decodes():
    cut = time.time() - 900
    return [{k: v for k, v in x.items() if k not in ("ms", "dt", "mode", "low", "at", "raw")} for x in jt["dec"] if x["at"] > cut][-60:]
FT8_BANDS = (3573000, 7074000, 10136000, 14074000, 18100000, 21074000, 24915000, 28074000)
def jt_keys(action):
    try:
        r = subprocess.run([HOME + "/bin/jtdx-keys", action], capture_output=True, text=True, timeout=15,
                           env=dict(os.environ, WAYLAND_DISPLAY="wayland-0"))
        return r.returncode == 0, (r.stdout.strip().splitlines() or ["no answer"])[-1]
    except (OSError, subprocess.TimeoutExpired): return False, "key sender failed"
def jt_action(path, d):
    st = jt["status"]
    if path == "/jtdx/clear":
        jt["dec"].clear(); return True, "Decodes cleared on the panel (JTDX's own list is not touched)."
    if path == "/jtdx/halt":      # Halt Tx in JTDX, then make sure the radio is unkeyed
        kok, _ = jt_keys("halt")
        ok = jt_send(8, b"\x00") or kok
        try:
            with socket.create_connection(("127.0.0.1", 4532), timeout=10) as s:
                s.sendall(b"T 0\n"); s.recv(64)
        except OSError: pass
        return ok, "HALT sent. Check the radio is not transmitting." if ok else "JTDX not connected; radio unkey sent."
    if path == "/jtdx/reply":
        x = next((x for x in jt["dec"] if x["k"] == d.get("k")), None)
        if not x: return False, "That decode is gone. Pick a newer one."
        if st.get("tx"): return False, "Transmitting now. Wait, or HALT first."
        body = (struct.pack(">IidI", x["ms"], x["db"], x["dt"], x["hz"]) + wstr(x["mode"]) + wstr(x["raw"]) +
                bytes([1 if x["low"] else 0, 0]))
        jt["last_reply"] = repr(x["raw"]) + " mode=" + repr(x["mode"])
        return jt_send(4, body), "Reply sent to JTDX: it calls on the next cycle if Enable Tx turns on."
    if path == "/jtdx/cq":
        if st.get("tx"): return False, "Transmitting now. HALT first."
        ok, m = jt_keys("cqmsg" if st.get("txen") else "cq")      # Alt+N is a toggle: never press it if already on
        return ok, "CQ set and Enable Tx pressed in JTDX. It calls on the next cycle." if ok else "CQ failed: " + m
    if path == "/jtdx/monitor" and jt_monitor(): return True, "Monitor is already on."     # Alt+M is a toggle
    if path == "/jtdx/enable" and st.get("txen"): return True, "Enable Tx is already on."
    if path in ("/jtdx/enable", "/jtdx/monitor"):
        ok, m = jt_keys(path.rpartition("/")[2])
        return ok, ("Enable Tx pressed in JTDX." if path.endswith("enable") else "Monitor pressed in JTDX.") if ok else "Failed: " + m
    if path == "/jtdx/band":
        hz = int(d.get("hz", 0))
        if hz not in FT8_BANDS: return False, "Not an FT8 frequency."
        if st.get("tx") or st.get("txen") or state["ptt"]: return False, "Turn TX off (HALT) before changing band."
        try:
            with socket.create_connection(("127.0.0.1", 4532), timeout=10) as s:
                s.sendall(b"F %d\n" % hz); r = s.recv(64).decode().strip()
            return r.endswith("0"), "Radio set to %.3f MHz. JTDX follows the radio." % (hz / 1e6)
        except OSError: return False, "Radio control not answering."
    return False, "Unknown."

def wl(*a):
    env = dict(os.environ, WAYLAND_DISPLAY="wayland-0")
    try: return subprocess.run(["wlrctl", "toplevel", *a], capture_output=True, text=True, timeout=5, env=env)
    except (OSError, subprocess.TimeoutExpired): return None
NICE = {"lxterminal": "Terminal", "jtdx": "JTDX", "pcmanfm": "Files", "js8call": "JS8Call", "zenity": "Message"}
def windows():
    r = wl("list"); out = []
    for line in (r.stdout.splitlines() if r else []):
        app, _, title = line.partition(": ")
        if not title: continue
        name = NICE.get(app, "")
        if app.startswith("chrome-"): name = "Panel / web"
        out.append({"app": app, "title": title, "name": name or app})
    return out
def win_action(kind, title):
    if kind == "close" and title == "Claude-Instructor": return False     # never close the Bashiri terminal from the panel
    if kind not in ("focus", "close") or not any(w["title"] == title for w in windows()): return False
    r = wl(kind, "title:" + title); return bool(r and r.returncode == 0)

# ---- field log (SOTA/POTA): ~/manet/logs/log-YYYYMMDD.json (UTC), exports ADIF + SOTA CSV ----
LOGDIR = os.path.join(HOME, "manet/logs")
BANDS = [(1.8, 2.0, "160m"), (3.5, 4.0, "80m"), (5.3, 5.41, "60m"), (7.0, 7.3, "40m"), (10.1, 10.15, "30m"), (14.0, 14.35, "20m"),
         (18.068, 18.168, "17m"), (21.0, 21.45, "15m"), (24.89, 24.99, "12m"), (28.0, 29.7, "10m"), (50, 54, "6m"),
         (144, 148, "2m"), (420, 450, "70cm")]
SOTA_BAND = {"160m": "1.8MHz", "80m": "3.5MHz", "60m": "5MHz", "40m": "7MHz", "30m": "10MHz", "20m": "14MHz", "17m": "18MHz",
             "15m": "21MHz", "12m": "24MHz", "10m": "28MHz", "6m": "50MHz", "2m": "144MHz", "70cm": "433MHz"}
def band_of(hz):
    mhz = (hz or 0) / 1e6
    return next((b for lo, hi, b in BANDS if lo <= mhz <= hi), "")
def log_path(day=None): return os.path.join(LOGDIR, "log-%s.json" % (day or time.strftime("%Y%m%d", time.gmtime())))
def log_load(day=None):
    try: return json.load(open(log_path(day)))
    except (OSError, ValueError): return []
def log_save(rows, day=None):
    os.makedirs(LOGDIR, exist_ok=True); tmp = log_path(day) + ".tmp"
    json.dump(rows, open(tmp, "w"), indent=1); os.replace(tmp, log_path(day)); log_export(rows, day)
def clean(x, n, pat=r"[^A-Z0-9/\-.+ ]"): return re.sub(pat, "", str(x or "").upper())[:n].strip()
def log_export(rows, day=None):
    day = day or time.strftime("%Y%m%d", time.gmtime()); base = os.path.join(LOGDIR, "log-" + day)
    with open(base + ".adi", "w") as f:
        f.write("MANET field log K4KHO\n<ADIF_VER:5>3.1.4 <PROGRAMID:10>MANET-LOG <EOH>\n")
        for r in rows:
            fld = {"CALL": r["call"], "QSO_DATE": r["date"], "TIME_ON": r["time"], "BAND": r["band"], "FREQ": "%.4f" % (r["freq"] / 1e6) if r["freq"] else "",
                   "MODE": r["mode"], "MY_RIG": r.get("rig", ""), "RST_SENT": r["sent"], "RST_RCVD": r["rcvd"], "STATION_CALLSIGN": r["me"],
                   "MY_SOTA_REF": r["myref"] if r["kind"] == "SOTA" else "", "SOTA_REF": r["ref"] if r["kind"] == "SOTA" else "",
                   "MY_SIG": "POTA" if r["kind"] == "POTA" else "", "MY_SIG_INFO": r["myref"] if r["kind"] == "POTA" else "",
                   "SIG": "POTA" if r["kind"] == "POTA" and r["ref"] else "", "SIG_INFO": r["ref"] if r["kind"] == "POTA" else "", "COMMENT": r["note"]}
            f.write(" ".join("<%s:%d>%s" % (k, len(v), v) for k, v in fld.items() if v) + " <EOR>\n")
    with open(base + "-sota.csv", "w") as f:        # SOTA database CSV v2
        for r in rows:
            if r["kind"] != "SOTA": continue
            f.write("V2,%s,%s,%s/%s/%s,%s,%s,%s,%s,%s,%s\n" % (r["me"], r["myref"], r["date"][6:], r["date"][4:6], r["date"][2:4],
                    r["time"][:4], "%.3fMHz" % (r["freq"] / 1e6) if r["freq"] else SOTA_BAND.get(r["band"], r["band"]), r["mode"], r["call"], r["ref"], r["note"]))
def log_action(path, d):
    rows = log_load()
    if path == "/log/add":
        call = clean(d.get("call"), 14)
        if not re.fullmatch(r"[A-Z0-9/]{3,14}", call): return False, "Enter a callsign first."
        now = time.gmtime()
        band = clean(d.get("band"), 5).lower()
        if band not in [x[2] for x in BANDS]: return False, "Tap the band first."
        hz = state["freq"] if state["freq"] and band_of(state["freq"]) == band else 0   # exact freq only if the TX-500 is on that band
        r = {"id": int(time.time() * 1000), "date": time.strftime("%Y%m%d", now), "time": time.strftime("%H%M%S", now),
             "call": call, "freq": hz, "band": band, "rig": "TX500" if hz else "", "mode": clean(d.get("mode"), 6) or "CW",
             "sent": clean(d.get("sent"), 3) or "599", "rcvd": clean(d.get("rcvd"), 3) or "599", "kind": clean(d.get("kind"), 5) or "SOTA",
             "myref": clean(d.get("myref"), 16), "ref": clean(d.get("ref"), 16), "me": clean(d.get("me"), 12) or "K4KHO",
             "note": clean(d.get("note"), 40, r"[^A-Z0-9/\-.+ ?]")}
        rows.append(r); log_save(rows)
        return True, "Logged %s %s %s %s UTC" % (r["call"], r["band"] or "?", r["mode"], r["time"][:2] + ":" + r["time"][2:4])
    if path == "/log/undo":
        if not rows: return False, "Nothing to undo."
        r = rows.pop(); log_save(rows); return True, "Removed " + r["call"]
    if path == "/log/del":
        n = len(rows); rows = [r for r in rows if r["id"] != d.get("id")]
        if len(rows) == n: return False, "Not found."
        log_save(rows); return True, "Deleted."
    return False, "Unknown."

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send(self, body, kind):
        self.send_response(200); self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        if self.path.startswith("/log/"):
            n = int(self.headers.get("Content-Length") or 0)
            try: d = json.loads(self.rfile.read(n) or b"{}")
            except ValueError: d = {}
            ok, msg = log_action(self.path, d)
            self.send(json.dumps({"ok": ok, "msg": msg}).encode(), "application/json"); return
        if self.path.startswith("/win/"):
            n = int(self.headers.get("Content-Length") or 0)
            try: d = json.loads(self.rfile.read(n) or b"{}")
            except ValueError: d = {}
            ok = win_action(self.path[5:], str(d.get("title", "")))
            self.send(json.dumps({"ok": ok}).encode(), "application/json"); return
        if self.path.startswith("/jtdx/"):
            n = int(self.headers.get("Content-Length") or 0)
            try: d = json.loads(self.rfile.read(n) or b"{}")
            except ValueError: d = {}
            ok, msg = jt_action(self.path, d)
            self.send(json.dumps({"ok": ok, "msg": msg}).encode(), "application/json"); return
        if self.path.startswith("/theme/"):
            n = self.path.rpartition("/")[2]; ok = n in ("green", "amber", "red", "day")
            if ok: set_theme(n)
            self.send(json.dumps({"ok": ok}).encode(), "application/json"); return
        ok, msg = launch(self.path.partition("/open/")[2])
        self.send(json.dumps({"ok": ok, "msg": msg}).encode(), "application/json")
    def do_GET(self):
        go = {"/patgo": "http://127.0.0.1:8080/ui", "/xarago": "http://127.0.0.1:8092/", "/xarafull": "http://127.0.0.1:8092/"}
        if self.path in go:   # launch URLs: give each window its own labwc identifier, then hand off
            self.send_response(302); self.send_header("Location", go[self.path]); self.end_headers(); return
        if self.path == "/theme":      # also read by the Pat/XARA theme extension, hence CORS
            body = json.dumps({"name": get_theme()}).encode()
            self.send_response(200); self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*"); self.send_header("Cache-Control", "no-store")
            self.end_headers(); self.wfile.write(body); return
        if self.path in ("/manet-theme.css", "/manet-theme.js"):
            self.send(open(os.path.join(HERE, self.path[1:]), "rb").read(),
                      "text/css" if self.path.endswith("css") else "text/javascript"); return
        if self.path.startswith("/cwstate"):
            cw["poll"] = time.time(); state["home"] = time.time()
            self.send(json.dumps({**{k: cw[k] for k in ("text", "wpm", "tone", "audio")}, "freq": state["freq"],
                "ptt": state["ptt"]}).encode(), "application/json"); return
        if self.path.startswith("/wlstate"):
            state["home"] = time.time()
            self.send(json.dumps({"pat": run("systemctl", "is-active", "pat@dragon") == "active" or running("pat"),
                "xara": running("xara"), "freq": state["freq"], "ptt": state["ptt"],
                "busy": [RADIO_APPS[r] for r in RADIO_APPS if r != "xara" and running(r)]}).encode(), "application/json"); return
        if self.path == "/logstate":
            state["home"] = time.time()
            self.send(json.dumps({"rows": log_load(), "freq": state["freq"], "band": band_of(state["freq"]),
                "utc": time.strftime("%H:%M", time.gmtime()), "dir": LOGDIR}).encode(), "application/json"); return
        if self.path == "/winlist":
            self.send(json.dumps(windows()).encode(), "application/json"); return
        if self.path == "/jtdebug":
            self.send(json.dumps({"last_reply": jt.get("last_reply"), "id": jt["id"].decode("latin1"), "addr": jt["addr"],
                "recent": [[x["raw"], x["mode"], x["ms"], x["dt"]] for x in list(jt["dec"])[-3:]]}).encode(), "application/json"); return
        if self.path.startswith("/jtstate"):
            state["poll"] = time.time()
            after = int(self.path.partition("after=")[2] or 0)
            live = jt["addr"] is not None and time.time() - jt["seen"] < 40
            self.send(json.dumps({"freq": state["freq"], "ptt": state["ptt"], "audio": time.time() - state["audio"] < 3,
                "jtdx": running("jtdx"), "link": live, "mon": jt_monitor(), "st": jt["status"] if live else {},
                "rows": [r for r in list(rows) if r[0] > after], "decodes": jt_decodes()}).encode(), "application/json"); return
        if self.path.startswith("/state"):
            state["poll"] = time.time()
            after = int(self.path.partition("after=")[2] or 0)
            body = json.dumps({"freq": state["freq"], "ptt": state["ptt"], "audio": time.time() - state["audio"] < 3,
                "jtdx": subprocess.run(["pgrep", "-x", "jtdx"], capture_output=True).returncode == 0,
                "rows": [r for r in list(rows) if r[0] > after], "decodes": decodes()}).encode()
            kind = "application/json"
        elif self.path == "/health":
            state["home"] = time.time()
            body = json.dumps({"freq": state["freq"], "ptt": state["ptt"], **health}).encode(); kind = "application/json"
        else:
            page = {"/ft8": "index.html", "/cw": "cw.html", "/winlink": "winlink.html", "/jtdx": "jtdx.html", "/windows": "windows.html", "/cwscript": "cwscript.html", "/log": "log.html"}.get(self.path.split("?")[0], "home.html")
            body = open(os.path.join(HERE, page), "rb").read(); kind = "text/html; charset=utf-8"
        self.send_response(200); self.send_header("Content-Type", kind)
        self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(body)

for t in (audio, rig, checks, cwloop, jtloop): threading.Thread(target=t, daemon=True).start()
ThreadingHTTPServer(("127.0.0.1", 8095), H).serve_forever()
