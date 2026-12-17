# Klassen und Objekte

## Worum geht's

An Tag 3 haben wir Daten in Dictionaries zusammengefasst, an Tag 4 Abläufe in Funktionen. Eine Klasse verbindet den Zustand eines Objekts mit den dazugehörenden Operationen. Die Klasse definiert einen Typ, ein konkretes Objekt dieses Typs heißt Instanz.

## Daten und Funktionen getrennt

```python
def geburtstag(hund):
    hund["alter"] += 1


rex = {"name": "Rex", "alter": 3}
geburtstag(rex)
print(rex)    # {'name': 'Rex', 'alter': 4}
```

Das Dictionary hält die Daten. Die Funktion erwartet ein Dictionary mit dem passenden Schlüssel. Weitere Funktionen können dieselbe Struktur verwenden. Das ist eine sinnvolle Lösung, solange die Zusammenhänge überschaubar bleiben.

## Daten und Verhalten in einer Klasse

```python
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

    def geburtstag(self):
        self.alter += 1


rex = Hund("Rex", 3)
bella = Hund("Bella", 5)
rex.geburtstag()

print(rex.name, rex.alter)        # Rex 4
print(bella.name, bella.alter)    # Bella 5
```

- `class Hund:` definiert die Klasse und bindet sie an den Namen `Hund`.
- `Hund("Rex", 3)` erzeugt und initialisiert eine Instanz.
- `name` und `alter` sind hier Attribute der jeweiligen Instanz.
- `geburtstag` ist eine Methode, die den Zustand einer Instanz verändert.

Die beiden Objekte besitzen jeweils eigene Altersattribute. Die Methode wird in der Klasse definiert und von beiden Instanzen verwendet.

## Den Typ eines Objekts prüfen

```python
class Hund:
    pass


rex = Hund()
bella = Hund()

print(type(rex).__name__)       # Hund
print(isinstance(rex, Hund))    # True
print(rex is bella)             # False
```

`pass` ist eine Anweisung ohne weitere Wirkung. Sie ermöglicht hier eine zunächst leere Klasse. Auch eingebaute Typen wie `str`, `list` und `dict` sind Klassen. Ihre Instanzen und Methoden haben wir bereits verwendet.

## Wann ist eine Klasse sinnvoll?

Eine Klasse bietet sich an, wenn mehrere gleichartige Objekte einen eigenen Zustand besitzen und wiederholt mit diesem Zustand arbeiten. Sie kann eine gemeinsame Schnittstelle und Regeln für Zustandsänderungen bereitstellen.

Eine reine Berechnung ohne eigenen Zustand benötigt dagegen oft nur eine Funktion. Dictionaries bleiben sinnvoll für flexible Datensätze, etwa beim Lesen von JSON.

## Stolpersteine

- Die Klasse `Hund` und eine Instanz `Hund(...)` sind unterschiedliche Objekte.
- `rex = bella` erzeugt keine neue Instanz.
- Der Attributzugriff verwendet hier einen Punkt: `rex.name`, nicht `rex["name"]`.
- Eine Klasse ist nicht automatisch übersichtlicher als eine gut zerlegte Funktionssammlung.

## Schnellreferenz

| Bestandteil | Bedeutung |
| --- | --- |
| `class Hund:` | Klasse definieren |
| `Hund("Rex", 3)` | Instanz der oben gezeigten Klasse erzeugen |
| `rex.name` | Attribut lesen |
| `rex.geburtstag()` | Methode aufrufen |
| `isinstance(rex, Hund)` | Auf Instanz des Typs oder eines Untertyps prüfen |

**Beispiel:** [Klassen und Objekte](../../tag5/01_klassen_objekte.py)  
**Übung:** [Zwei Hunde, zwei Zustände](../../tag5/aufgaben/basic/hund.md)
