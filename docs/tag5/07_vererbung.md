# Vererbung und Polymorphie (Ausblick)

## Worum geht's

Eine Klasse kann auf einer anderen Klasse aufbauen und deren Verhalten übernehmen, ergänzen oder überschreiben. Verschiedene Objekte können außerdem dieselbe Schnittstelle anbieten und sich bei einem gemeinsamen Methodenaufruf unterschiedlich verhalten.

## Eine Basisklasse und zwei Unterklassen

```python
class Tier:
    def __init__(self, name):
        self.name = name

    def laut(self):
        return "?"


class Hund(Tier):
    def laut(self):
        return "Wuff"


class Katze(Tier):
    def laut(self):
        return "Miau"


rex = Hund("Rex")
minka = Katze("Minka")
print(rex.name, rex.laut())        # Rex Wuff
print(minka.name, minka.laut())    # Minka Miau
print(isinstance(rex, Tier))       # True
```

`Tier` ist die Basisklasse, `Hund` und `Katze` sind Unterklassen. Beide verwenden hier die geerbte Initialisierung. Jede definiert eine eigene Methode `laut`. Das wird Überschreiben einer Methode genannt.

## Unterschiedliche Objekte gleich verwenden

```python
class Hund:
    def laut(self):
        return "Wuff"


class Katze:
    def laut(self):
        return "Miau"


for tier in [Hund(), Katze()]:
    print(tier.laut())
# Wuff
# Miau
```

Die Schleife ruft für jedes Objekt dieselbe Methode auf. Welche Implementierung ausgeführt wird, hängt vom jeweiligen Objekt ab. Das ist ein Beispiel für Polymorphie.

Eine gemeinsame selbst definierte Basisklasse ist dafür in Python nicht notwendig. Entscheidend ist hier, dass beide Objekte den erwarteten Methodenaufruf unterstützen. Diese Art der Verwendung nennt man Duck Typing.

## Wann ist Vererbung sinnvoll?

Vererbung passt, wenn die Unterklasse eine fachliche Spezialisierung der Basisklasse darstellt und deren vereinbarte Schnittstelle sinnvoll erfüllt. Gemeinsame Funktionen allein sind noch kein ausreichender Grund für eine Vererbungsbeziehung.

Oft genügt es, vorhandene Funktionen oder andere Objekte innerhalb einer Klasse zu verwenden. Das Kursdatenbeispiel verwendet beispielsweise Funktionen aus einem bestehenden Modul weiter.

## Stolpersteine

- Eine überschriebene Methode sollte den Vertrag der ursprünglichen Schnittstelle weiterhin erfüllen.
- Definiert eine Unterklasse ein eigenes `__init__`, wird die Initialisierung der Basisklasse nicht automatisch zusätzlich ausgeführt. Dafür kann `super().__init__(...)` verwendet werden.
- Ein fehlendes Attribut oder eine fehlende Methode kann zur Laufzeit `AttributeError` verursachen.
- Polymorphie setzt nicht zwingend eine gemeinsame selbst definierte Basisklasse voraus.

## Schnellreferenz

| Bestandteil | Bedeutung |
| --- | --- |
| `class Hund(Tier):` | Unterklasse definieren |
| `def laut(self):` in der Unterklasse | Methode definieren oder überschreiben |
| `super().__init__(name)` | Initialisierung der nächsten Klasse in der Methodenauflösungsreihenfolge aufrufen |
| `isinstance(rex, Tier)` | Zugehörigkeit zu Typ oder Untertyp prüfen |
| `tier.laut()` | Gemeinsame Schnittstelle nutzen |

**Beispiel:** [Vererbung und Polymorphie](../../tag5/07_vererbung.py)  
**Vertiefung:** [Kursreihe](../../tag5/kursreihe.py)
