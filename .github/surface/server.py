"""The videos, and a make-believe Stremio account with one add-on that offers four of them."""
import http.server, json, os, sys
os.chdir(sys.argv[1])
NAMES = [("The.Film.2020.1080p.WEB.x265-A", "hevc10.mkv?1"), ("The.Film.2020.1080p.WEB.x265-B", "hevc10.mkv?2"),
         ("The.Film.2020.1080p.WEB.x264-C", "avc.mkv?3"), ("The.Film.2020.1080p.WEB.x264-D", "avc.mkv?4")]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def js(self, o):
        b = json.dumps(o).encode(); self.send_response(200); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length") or 0))
        self.js({"result": {"addons": [{"transportUrl": "http://10.0.2.2:8096/addon/manifest.json", "manifest": {"name": "Pretend", "types": ["movie"], "resources": ["stream"]}}]}} if "addonCollectionGet" in self.path else {"result": {}})
    def do_GET(self):
        if self.path.startswith("/addon/stream"):
            return self.js({"streams": [{"name": "Pretend 1080p", "title": n, "url": "http://10.0.2.2:8096/" + u} for n, u in NAMES]})
        path = self.path.split("?")[0].lstrip("/")
        if not os.path.isfile(path): return self.send_error(404)
        size = os.path.getsize(path); r = self.headers.get("Range"); a = 0
        if r: a = int(r.split("=")[1].split("-")[0])
        self.send_response(206 if r else 200); self.send_header("Content-Type", "video/x-matroska"); self.send_header("Accept-Ranges", "bytes")
        if r: self.send_header("Content-Range", f"bytes {a}-{size-1}/{size}")
        self.send_header("Content-Length", str(size - a)); self.end_headers()
        try:
            with open(path, "rb") as f:
                f.seek(a)
                while c := f.read(262144): self.wfile.write(c)
        except OSError: pass
http.server.ThreadingHTTPServer(("0.0.0.0", 8096), H).serve_forever()
