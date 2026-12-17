"""Lokale JSON-API mit Standardbibliothek; nur für die Kursdemo."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import urlsplit


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlsplit(self.path).path != "/api/status":
            self.send_error(404)
            return
        payload = json.dumps({"status": "ok", "kurs": "Python"}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8765), Handler) as server:
        print("http://127.0.0.1:8765/api/status", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
