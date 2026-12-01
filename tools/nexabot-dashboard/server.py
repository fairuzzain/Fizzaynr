"""Local bridge for the Creator Studio dashboard: serves index.html and forwards /nx/* to Nexabot.

The API key stays here (read from NEXABOT_API_KEY in .env or the Motion_as_kit key file) and is
never sent to the browser. Only the Nexabot paths the dashboard needs are forwarded.

  python tools/nexabot-dashboard/server.py            # http://127.0.0.1:8787
  PORT=9000 python tools/nexabot-dashboard/server.py
"""
import json, os, re, subprocess, sys, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
try:
    ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip())
except Exception:
    ROOT = HERE.parents[1]

def load_env(p):
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)", line)
            if m and not line.lstrip().startswith("#"):
                os.environ.setdefault(m.group(1), m.group(2).strip().strip('"').strip("'"))

load_env(ROOT / ".env")
BASE = os.getenv("NEXABOT_BASE", "https://nexabot.id").rstrip("/")
KEY_FILE = Path(os.getenv("NEXABOT_KEY_FILE") or Path(os.getenv("MOTION_KIT") or ROOT / "vendor" / "Motion_as_kit") / ".env.nexabot")
if not KEY_FILE.is_absolute():
    KEY_FILE = ROOT / KEY_FILE

def api_key():
    k = os.getenv("NEXABOT_API_KEY", "").strip()
    if k and not k.startswith("your_"):
        return k
    if KEY_FILE.exists():
        for line in KEY_FILE.read_text(encoding="utf-8").splitlines():
            if line.startswith("NEXABOT_API_KEY="):
                return line.split("=", 1)[1].strip()
    return ""

GET_OK = re.compile(r"^/api/v1/(api/credit|modes|jobs|jobs/[A-Za-z0-9_-]+(/download)?|seedance/[A-Za-z0-9_-]+(/download)?)$")
POST_OK = re.compile(r"^/api/v1/(api|seedance|generate)$")
MAX_BODY = 60 * 1024 * 1024  # media arrives as data URIs

class H(BaseHTTPRequestHandler):
    def log_message(self, fmt, *a):
        sys.stderr.write("%s %s\n" % (self.command, self.path.split("?")[0]))

    def send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            return self.send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        if path == "/templates.json":
            return self.send(200, (HERE / "templates.json").read_bytes())
        if path == "/nx/status":
            return self.send(200, {"ok": True, "key": bool(api_key()), "base": BASE})
        if path.startswith("/nx/") and GET_OK.match(path[3:]):
            return self.forward("GET", path[3:])
        self.send(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        path = self.path.split("?")[0]
        if not (path.startswith("/nx/") and POST_OK.match(path[3:])):
            return self.send(404, {"ok": False, "error": "not found"})
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            return self.send(413, {"ok": False, "error": "upload too large"})
        self.forward("POST", path[3:], self.rfile.read(n))

    def forward(self, method, path, body=None):
        key = api_key()
        if not key:
            return self.send(503, {"ok": False, "error": "NEXABOT_API_KEY is not set in .env"})
        req = urllib.request.Request(BASE + path, data=body, method=method,
                                     headers={"x-api-key": key, "Content-Type": "application/json", "User-Agent": "creator-studio-dashboard"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                self.send_response(r.status)
                for h in ("Content-Type", "Content-Length", "Content-Disposition"):
                    if r.headers.get(h):
                        self.send_header(h, r.headers[h])
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                while chunk := r.read(1 << 16):
                    self.wfile.write(chunk)
        except urllib.error.HTTPError as e:
            self.send(e.code, e.read() or b"{}", e.headers.get("Content-Type", "application/json"))
        except Exception as e:
            self.send(502, {"ok": False, "error": f"cannot reach Nexabot: {type(e).__name__}"})

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8787"))
    print(f"Creator Studio dashboard -> http://127.0.0.1:{port}  (key {'found' if api_key() else 'MISSING'})")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
