"""Local HTTP server: 127.0.0.1 only, standard library only."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import DATASET, analyze, demo
from .web import PAGE

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _json(self, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/":
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        elif self.path == "/api/health":
            self._json({"ok": True, "agente": "ara1866", "porta": 18660})
        elif self.path == "/api/demo":
            self._json(demo())
        else:
            self.send_error(404)
    def do_POST(self):
        if self.path not in ("/api/plan", "/api/explore"):
            self.send_error(404); return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        except Exception:
            self.send_error(400); return
        self._json(analyze(DATASET, float(data.get("threshold", 0)), str(data.get("kind", "all"))))

def serve():
    print("ARA 1866 Airports Atlas at http://127.0.0.1:18660")
    ThreadingHTTPServer(("127.0.0.1", 18660), Handler).serve_forever()
