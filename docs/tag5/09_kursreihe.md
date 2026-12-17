# Vorhandene Funktionen in einer Klasse verwenden (Vertiefung)

## Worum geht's

Die Kursdatenbibliothek aus Tag 4 arbeitet mit einer Liste von Dictionaries. Eine Klasse kann die Daten und die Aufrufe dieser Funktionen zusammenfassen. Die Berechnungen müssen dafür nicht erneut implementiert werden.

## Der bisherige Aufruf

Die folgenden Beispiele werden vom Hauptordner des Repositories gestartet:

```python
from pathlib import Path
from tag4 import data_source

pfad = Path("materialien/HistoricalQuotes.csv")
daten = data_source.load_csv(pfad)

print(f"{data_source.mittel(daten):.2f}")    # 121.19
print(len(daten))                           # 2517
```

Die Ladefunktion liefert zeitlich aufsteigend sortierte Datensätze. Bei jeder weiteren Auswertung werden die Daten ausdrücklich als Argument übergeben.

## Eine Klasse als gemeinsame Schnittstelle

```python
from tag4 import data_source


class Kursreihe:
    def __init__(self, daten):
        self._daten = sorted(
            (dict(tag) for tag in daten),
            key=lambda tag: tag["date"],
        )

    def mittel(self):
        return data_source.mittel(self._daten)


reihe = Kursreihe([
    {"date": "2026-01-01", "close": 10.0, "volume": 100},
    {"date": "2026-01-02", "close": 14.0, "volume": 200},
])
print(reihe.mittel())    # 12.0
```

Die Klasse hält die Daten im Objekt. Die eigentliche Berechnung bleibt in `data_source`. Die Methode stellt lediglich einen passenden Aufruf bereit.

Für die hier verwendeten flachen Datensätze reichen neue Dictionaries aus, um die gespeicherten Werte von späteren Änderungen der ursprünglichen Dictionaries zu trennen. Bei verschachtelten veränderlichen Werten wäre eine weitergehende Kopie nötig.

## Die vollständige Kursreihe verwenden

```python
from pathlib import Path
from tag4 import data_source
from tag5.kursreihe import Kursreihe

daten = data_source.load_csv(
    Path("materialien/HistoricalQuotes.csv")
)
reihe = Kursreihe(daten)

print(reihe)                            # Kursreihe mit 2517 Handelstagen
print(len(reihe))                       # 2517
print(reihe[0]["date"])                  # 2010-06-03
print(f"{reihe.gesamtrendite():.2f} %")   # 760.21 %
```

`__str__`, `__len__` und `__getitem__` machen die Kursreihe mit bereits bekannten Python-Operationen verwendbar. Die konkrete Implementierung liefert beim Indexzugriff eine Kopie des Datensatzes; ein Slice liefert eine Liste kopierter Datensätze.

## Funktionen oder Klassen?

| Ansatz | Geeignet, wenn ... |
| --- | --- |
| Funktionen | Eingabedaten ausdrücklich übergeben und unabhängig verarbeitet werden |
| Klasse | Daten wiederholt über eine gemeinsame Schnittstelle ausgewertet werden |
| Kombination | Eine Klasse vorhandene Berechnungsfunktionen für ihren Zustand nutzt |

Beide Varianten behalten dieselben Berechnungsregeln. Insbesondere werden Kennzahlen erst bei der Ausgabe gerundet.

## Stolpersteine

- Eine neue äußere Liste allein kopiert keine enthaltenen Dictionaries.
- Die Klasse darf Fehlerfälle der bisherigen Berechnung nicht stillschweigend anders behandeln.
- Doppelte Implementierungen derselben Berechnung erschweren Änderungen und Tests.
- Eine Klasse muss nicht alle Funktionen des ursprünglichen Moduls als Methoden anbieten.

## Schnellreferenz

```bash
python3 -m tag5.kursreihe
```

**Beispiele:** [Kursreihe](../../tag5/kursreihe.py), [Datenbibliothek aus Tag 4](../../tag4/data_source.py)  
**Material:** [HistoricalQuotes.csv](../../materialien/HistoricalQuotes.csv)
