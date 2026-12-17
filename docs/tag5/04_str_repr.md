# Objekte als Text darstellen

## Worum geht's

Die Standarddarstellung einer selbst definierten Klasse ist häufig wenig aussagekräftig. Mit den besonderen Methoden `__str__` und `__repr__` lässt sich festlegen, wie Python ein Objekt als Text darstellt.

## Die Standarddarstellung

```python
class Hund:
    def __init__(self, name):
        self.name = name


rex = Hund("Rex")
print(rex.name)    # Rex
print(rex)         # etwa: <__main__.Hund object at 0x...>
```

Die genaue Standardausgabe ist nicht fest vorgegeben. Sie enthält in üblichen Python-Implementierungen unter anderem den Klassennamen. Den eigentlichen Namen des Hundes zeigt sie nicht.

## Lesbare Darstellung mit __str__

```python
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

    def __str__(self):
        return f"{self.name} ({self.alter} Jahre)"


rex = Hund("Rex", 3)
print(rex)           # Rex (3 Jahre)
print(str(rex))      # Rex (3 Jahre)
print(f"{rex}")      # Rex (3 Jahre)
```

`print` verwendet die Stringdarstellung des Objekts. `str(rex)` liefert den entsprechenden Text zur weiteren Verwendung. Die Methode muss einen String zurückgeben; sie soll den Text nicht selbst ausgeben.

## Darstellung für Entwickler: __repr__

```python
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

    def __str__(self):
        return f"{self.name} ({self.alter} Jahre)"

    def __repr__(self):
        return f"Hund({self.name!r}, {self.alter!r})"


rex = Hund("Rex", 3)
print(rex)          # Rex (3 Jahre)
print(repr(rex))    # Hund('Rex', 3)
print([rex])        # [Hund('Rex', 3)]
```

`__repr__` soll eine möglichst eindeutige Darstellung liefern, idealerweise einen Ausdruck, mit dem sich ein gleichwertiges Objekt erzeugen lässt. Das ist nicht bei jeder Klasse möglich oder erforderlich.

Die Konvertierung `!r` in einem F-String verwendet `repr` für den jeweiligen Wert. Bei Strings erscheinen dadurch auch die Anführungszeichen. Listen verwenden für ihre Elemente deren `repr`-Darstellung.

## Besondere Methoden

Die doppelten Unterstriche am Anfang und Ende kennzeichnen hier besondere Methoden des Python-Datenmodells. Python ruft sie in bestimmten Situationen automatisch auf. Weitere Beispiele sind `__len__` für `len(objekt)` und `__getitem__` für Indexzugriffe.

## Stolpersteine

- `__str__` und `__repr__` müssen einen String zurückgeben, sonst entsteht bei der entsprechenden Konvertierung `TypeError`.
- Eine Ausgabe mit `print` innerhalb von `__str__` ersetzt den Rückgabewert nicht.
- Ohne eigenes `__str__` verwendet Python die `repr`-Darstellung als Rückfall.
- Eine Textdarstellung speichert oder serialisiert ein Objekt nicht automatisch.

## Schnellreferenz

| Ausdruck | Bedeutung |
| --- | --- |
| `str(rex)` | Lesbare Stringdarstellung |
| `print(rex)` | Stringdarstellung ausgeben |
| `repr(rex)` | Entwicklerdarstellung |
| `f"{rex!r}"` | Entwicklerdarstellung im F-String |
| `print([rex])` | Liste mit Entwicklerdarstellung ihrer Elemente |

**Beispiel:** [Stringdarstellung](../../tag5/04_str_repr.py)  
**Übungen:** [Hund](../../tag5/aufgaben/basic/hund.md), [Rechteck](../../tag5/aufgaben/basic/rechteck.md)
