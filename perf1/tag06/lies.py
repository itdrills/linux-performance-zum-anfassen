import mmap
with open("/daten/gross.bin", "rb") as f:
    m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    s = sum(m[i] for i in range(0, len(m), 4096))
