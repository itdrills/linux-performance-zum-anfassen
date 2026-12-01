import os, sys, time

ziel = sys.argv[1]
alle = int(sys.argv[2])          # nach wie vielen Zeilen fsync aufrufen
n = 0
t0 = time.time()
with open(ziel, "a") as f:
    while True:
        f.write(f"{time.time():.6f} Ereignis {n} verarbeitet\n")
        n += 1
        if n % alle == 0:
            f.flush()
            os.fsync(f.fileno())
        if n % 20000 == 0:
            jetzt = time.time()
            print(f"{n} Zeilen, {20000 / (jetzt - t0):.0f} Zeilen/s", flush=True)
            t0 = jetzt
