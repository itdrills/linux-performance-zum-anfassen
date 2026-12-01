# laden.py – Bestelldienst für den Abschlussfall (Tag 16)
import os
import random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PROTOKOLL = "/daten/laden.log"


def preise_berechnen():
    preise = [random.random() for _ in range(40000)]
    return sorted(preise)[len(preise) // 2]


def protokollieren(zeile):
    with open(PROTOKOLL, "a") as f:
        f.write(zeile)
        f.flush()
        os.fsync(f.fileno())


PREIS = preise_berechnen()


class Laden(BaseHTTPRequestHandler):
    def do_GET(self):
        preis = PREIS
        protokollieren(f"{self.path} {preis:.4f}\n")
        antwort = f"{preis:.4f}\n".encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(antwort)))
        self.end_headers()
        self.wfile.write(antwort)

    def log_message(self, *args):
        pass


ThreadingHTTPServer(("", 8090), Laden).serve_forever()
