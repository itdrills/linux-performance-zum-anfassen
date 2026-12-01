import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

ARCHIV = "/daten/kasse-archiv.bin"
anfragen = 0

def archivieren():
    with open(ARCHIV, "wb") as f:
        f.write(bytes(256 * 1024 * 1024))
        f.flush()
        os.fsync(f.fileno())

class Kasse(BaseHTTPRequestHandler):
    def do_GET(self):
        global anfragen
        anfragen += 1
        if anfragen % 200 == 0:
            threading.Thread(target=archivieren).start()
        antwort = b"ok\n"
        self.send_response(200)
        self.send_header("Content-Length", str(len(antwort)))
        self.end_headers()
        self.wfile.write(antwort)

    def log_message(self, *args):
        pass

HTTPServer(("", 8081), Kasse).serve_forever()
