import time, uuid

cache = {}

def anfrage(n):
    sitzung = str(uuid.uuid4())
    cache[sitzung] = bytearray(64 * 1024)   # Sitzungsdaten, werden nie entfernt
    return sitzung

n = 0
while True:
    for _ in range(40):
        anfrage(n)
        n += 1
    time.sleep(0.2)
