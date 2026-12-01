# Bericht: Laden langsam

## Symptom
- gemeldet: „jede Bestellung fast eine Sekunde, nur ein paar pro Sekunde“
- gemessen (wrk, 8 Verbindungen, 30 s): 8,4 Anfragen/s, Median 922 ms, p99 1,59 s

## Befunde und Maßnahmen
| Nr. | Befund (mit Zahl) | Maßnahme | Wirkung (Kontrollmessung) |
|---|---|---|---|
| 1 | CPU gesättigt (r 5–7 bei 4 CPUs); nachtlauf.service CPUWeight=900 nimmt 377 %, Laden 22 %, CPU-Druck Laden 25 % | nachtlauf.service CPUWeight=10 | 32,3 Anfragen/s, Median 227 ms |
| 2 | RTT perf1–last1 15,7 ms statt 0,6 ms; netem delay 15ms auf eth0 | tc qdisc del dev eth0 root | Einzelanfrage 31–48 ms statt 56–81 ms; Durchsatz unverändert 32,2/s |
| 3 | 93 % der CPU-Zeit in preise_berechnen() (perf), pro Anfrage neu berechnet | Preis einmal beim Start berechnen | 682 Anfragen/s, Median 9 ms, p99 21 ms |

## Ergebnis
- vorher: 8,4 Anfragen/s, Median 922 ms
- nachher: 682 Anfragen/s, Median 9 ms

## Geprüft, unauffällig
- Platte/fsync: 2,6 ms pro Anfrage bei 300 ms Antwortzeit; Speicher: kein Swapping (si/so 0)

## Offene Punkte
- jetzt begrenzt: ein Python-Prozess bei ~94 % CPU und fsync pro Anfrage (1,9 ms); fachlich klären, ob jede Bestellung sofort auf die Platte muss
