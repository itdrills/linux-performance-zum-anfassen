import random

def lade_kunden(anzahl):
    return [f"K{n:06d}" for n in range(anzahl)]

def lade_bestellungen(kunden, anzahl):
    return [(random.choice(kunden), random.randint(1, 500)) for _ in range(anzahl)]

def gesperrte_kunden(kunden):
    return {k for i, k in enumerate(kunden) if i % 7 == 0}

def summiere(bestellungen, gesperrt):
    summe = 0
    for kunde, betrag in bestellungen:
        if kunde not in gesperrt:
            summe += betrag
    return summe

def formatiere(summe):
    return f"Umsatz ohne gesperrte Kunden: {summe} EUR"

def main():
    random.seed(1)
    kunden = lade_kunden(50_000)
    bestellungen = lade_bestellungen(kunden, 20_000)
    gesperrt = gesperrte_kunden(kunden)
    print(formatiere(summiere(bestellungen, gesperrt)))

main()
