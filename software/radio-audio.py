#!/usr/bin/env python3
"""Receive-only: stream the LiNK500 radio audio to a browser. HTTPS + the tablet desktop password."""
import base64, hmac, http.server, ssl, subprocess, pathlib
D = pathlib.Path.home() / ".config/tablet-desktop"
AUTH = "Basic " + base64.b64encode(("dragon:" + (D / "password").read_text().strip()).encode()).decode()
PAGE = b"""<!doctype html><meta name=viewport content="width=device-width">
<title>Radio audio</title><body style="background:#111;color:#0f0;font:24px sans-serif;text-align:center">
<h2>TX-500 receive audio</h2><button style="font:32px sans-serif;padding:20px 40px"
onclick="a.src='/stream?'+Date.now();a.play()">LISTEN (live)</button><p><audio id=a controls></audio>
<p>A delay of a few seconds is normal. Tap LISTEN again to catch up.</body>"""

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if not hmac.compare_digest(self.headers.get("Authorization", ""), AUTH):
            self.send_response(401); self.send_header("WWW-Authenticate", 'Basic realm="radio"'); self.end_headers(); return
        if not self.path.startswith("/stream"):
            self.send_response(200); self.send_header("Content-Type", "text/html"); self.end_headers(); self.wfile.write(PAGE); return
        srcs = subprocess.run(["pactl", "list", "short", "sources"], capture_output=True, text=True).stdout.split()
        src = next((s for s in srcs if s.startswith("bluez_input.")), None)
        if not src:
            self.send_error(503, "LiNK500 audio not connected"); return
        p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-f", "pulse", "-fragment_size", "3200", "-i", src,
                              "-ac", "1", "-ar", "16000", "-b:a", "48k", "-flush_packets", "1", "-f", "mp3", "-"],
                             stdout=subprocess.PIPE)
        try:
            self.send_response(200); self.send_header("Content-Type", "audio/mpeg")
            self.send_header("Cache-Control", "no-store"); self.end_headers()
            while chunk := p.stdout.read1(2048):
                self.wfile.write(chunk)
        except (BrokenPipeError, ConnectionResetError, ssl.SSLError):
            pass
        finally:
            p.kill(); p.wait()

s = http.server.ThreadingHTTPServer(("0.0.0.0", 6081), H)
c = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); c.load_cert_chain(D / "cert.pem", D / "key.pem")
s.socket = c.wrap_socket(s.socket, server_side=True, do_handshake_on_connect=False)
s.serve_forever()
