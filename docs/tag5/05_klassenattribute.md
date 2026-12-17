# Klassen- und Instanzattribute

## Worum geht's

Instanzattribute gehören einem konkreten Objekt. Klassenattribute sind an die Klasse gebunden und können von ihren Instanzen gemeinsam verwendet werden. Die Unterscheidung ist besonders bei veränderlichen Werten wie Listen wichtig.

## Gemeinsame und individuelle Werte

```python
class Hund:
    beine = 4

    def __init__(self, name):
        self.name = name


rex = Hund("Rex")
bella = Hund("Bella")

print(rex.name, bella.name)      # Rex Bella
print(rex.beine, bella.beine)    # 4 4
print(Hund.beine)                # 4
```

`beine` wird im Klassenrumpf angelegt. `name` entsteht dagegen bei der Initialisierung jeder Instanz. In diesem einfachen Beispiel sucht Python bei einem Attributzugriff zunächst an der Instanz und bei fehlendem Attribut an der Klasse.

## Ein Klassenattribut verdecken

```python
class Hund:
    beine = 4


rex = Hund()
bella = Hund()
rex.beine = 3

print(rex.beine, bella.beine, Hund.beine)    # 3 4 4
```

Die Zuweisung erzeugt hier ein eigenes Instanzattribut für Rex. Das Klassenattribut bleibt unverändert. Bella besitzt kein eigenes Attribut mit diesem Namen und verwendet weiterhin den Wert der Klasse.

## Gemeinsame veränderliche Werte

Dieses Gegenbeispiel verwendet versehentlich eine Liste für alle Instanzen:

```python
class Hund:
    tricks = []


rex = Hund()
bella = Hund()
rex.tricks.append("Sitz")

print(bella.tricks)    # ['Sitz']
```

`append` verändert die vorhandene Liste. Weil beide Instanzen auf dieselbe Klassenliste zugreifen, ist der neue Eintrag auch bei Bella sichtbar.

## Eine Liste pro Instanz

```python
class Hund:
    def __init__(self):
        self.tricks = []


rex = Hund()
bella = Hund()
rex.tricks.append("Sitz")

print(rex.tricks)      # ['Sitz']
print(bella.tricks)    # []
```

Die Liste wird nun für jedes Objekt neu angelegt. Die Zustände sind unabhängig. Dieser Unterschied entspricht dem bereits bekannten Unterschied zwischen einer gemeinsam verwendeten Liste und mehreren getrennten Listen.

## Stolpersteine

- Klassenattribute werden nicht automatisch in jede Instanz kopiert.
- Eine Zuweisung an `rex.beine` und eine Änderung an `Hund.beine` haben unterschiedliche Wirkungen.
- `rex.tricks.append(...)` verändert die vorhandene Liste, ohne ein neues Attribut zuzuweisen.
- Ein Klassenattribut ist keine technisch geschützte Konstante.

## Schnellreferenz

| Bestandteil | Bedeutung |
| --- | --- |
| `beine = 4` im Klassenrumpf | Klassenattribut |
| `self.name = name` in `__init__` | Instanzattribut |
| `Hund.beine` | Zugriff über die Klasse |
| `rex.beine = 3` | Eigenes Attribut der Instanz im gezeigten Beispiel |
| `self.tricks = []` in `__init__` | Neue Liste je Instanz |

**Beispiel:** [Klassenattribute](../../tag5/05_klassenattribute.py)  
**Übung:** [Hund – Erweiterung](../../tag5/aufgaben/basic/hund.md)
