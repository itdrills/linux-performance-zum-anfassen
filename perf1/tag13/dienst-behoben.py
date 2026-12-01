import json, time

def einstellungen():
    with open("/home/ubuntu/tag13/dienst.json") as f:
        return json.load(f)

EINSTELLUNGEN = einstellungen()

def bearbeite(auftrag):
    e = EINSTELLUNGEN
    return round(auftrag * (1 - e["rabatt"]), 2)

fertig, start = 0, time.time()
while True:
    bearbeite(fertig % 1000)
    fertig += 1
    if time.time() - start >= 5:
        print(time.strftime("%H:%M:%S"), round(fertig / 5), "Auftraege/s", flush=True)
        fertig, start = 0, time.time()
