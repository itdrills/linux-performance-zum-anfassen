# rechner.py – kleiner HTTP-Dienst für Tag 15: jede Anfrage rechnet etwa 5 ms
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        wert = b"tag15"
        for _ in range(4000):
            wert = hashlib.sha256(wert).digest()
        antwort = wert.hex().encode() + b"\n"
        self.send_response(200)
        self.send_header("Content-Length", str(len(antwort)))
        self.end_headers()
        self.wfile.write(antwort)

    def log_message(self, *args):
        pass


ThreadingHTTPServer(("", 8082), Handler).serve_forever()
