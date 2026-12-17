# Initialisierung, self und Attribute

## Worum geht's

Eine neue Instanz soll mit einem brauchbaren Zustand beginnen. Python ruft bei der gewöhnlichen Instanzerzeugung nach der Erzeugung des Objekts die Methode `__init__` auf. Sie initialisiert das Objekt mit den übergebenen Argumenten.

## Attribute initialisieren

```python
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter
        self.tricks = []


rex = Hund("Rex", 3)
bella = Hund("Bella", 5)

print(rex.name, rex.alter)        # Rex 3
print(bella.name, bella.alter)    # Bella 5
```

Bei `self.name = name` bezeichnet rechts `name` den Parameter des aktuellen Aufrufs. Links bezeichnet `self.name` das Attribut der Instanz. Es bleibt auch nach dem Ende des Aufrufs verfügbar.

`self` ist der übliche Name des ersten Parameters einer Instanzmethode, kein reserviertes Wort. Python übergibt die jeweilige Instanz automatisch. Beim Aufruf `Hund("Rex", 3)` werden nur die beiden weiteren Argumente angegeben.

## Eigene Listen pro Instanz

```python
class Hund:
    def __init__(self, name):
        self.name = name
        self.tricks = []


rex = Hund("Rex")
bella = Hund("Bella")
rex.tricks.append("Sitz")

print(rex.tricks)      # ['Sitz']
print(bella.tricks)    # []
```

Jeder Aufruf von `__init__` legt hier eine neue Liste an. Rex und Bella können unabhängig voneinander Tricks lernen.

## Mehrere Namen für dasselbe Objekt

```python
class Hund:
    def __init__(self, alter):
        self.alter = alter


rex = Hund(3)
anderer_name = rex
anderer_name.alter = 4

print(rex.alter)              # 4
print(rex is anderer_name)    # True
```

Wie bei Listen und Dictionaries entsteht durch eine Zuweisung keine Kopie. Beide Namen bezeichnen dasselbe Objekt. Ein erneuter Aufruf von `Hund(3)` erzeugt dagegen hier eine weitere Instanz.

## Optionale Argumente

```python
class Hund:
    def __init__(self, name, alter=0):
        self.name = name
        self.alter = alter


welpe = Hund("Sam")
print(welpe.alter)    # 0
```

Für die Parameter von `__init__` gelten die bereits bekannten Regeln für Funktionen: Positions- und Schlüsselwortargumente, Pflichtargumente und Standardwerte.

## Stolpersteine

- `__init__` initialisiert die Instanz; technisch erfolgt ihre Erzeugung vorher durch `__new__`.
- `__init__` darf keinen Wert außer `None` zurückgeben.
- `name = name` allein legt kein Instanzattribut an.
- Ein fehlendes Attribut erzeugt beim Zugriff normalerweise `AttributeError`.
- Eine Liste als Standardwert eines Parameters kann zwischen Aufrufen geteilt werden. Eine neue Liste im Methodenrumpf vermeidet das.

## Schnellreferenz

| Bestandteil | Bedeutung |
| --- | --- |
| `def __init__(self, name):` | Initialisierung definieren |
| `self.name = name` | Instanzattribut setzen |
| `rex.name` | Instanzattribut lesen |
| `rex.name = "Sam"` | Öffentliches Attribut ändern |
| `rex is anderer_name` | Objektidentität prüfen |

**Beispiel:** [Initialisierung und Attribute](../../tag5/02_init_attribute.py)  
**Übung:** [Zwei Hunde, zwei Zustände](../../tag5/aufgaben/basic/hund.md)
