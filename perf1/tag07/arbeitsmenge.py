import random, sys, time

mib = int(sys.argv[1])
seite = 4096
daten = bytearray(mib * 1024 * 1024)       # die Arbeitsmenge
seiten = len(daten) // seite
runde = 0
t0 = time.time()
while True:
    for _ in range(20000):                 # 20 000 zufällige Seiten anfassen
        i = random.randrange(seiten) * seite
        daten[i] = (daten[i] + 1) % 256
    runde += 1
    if runde % 10 == 0:                    # alle 10 Runden: Tempo der letzten 10
        jetzt = time.time()
        print(f"Runde {runde}: {200000 / (jetzt - t0):.0f} Zugriffe/s", flush=True)
        t0 = jetzt
