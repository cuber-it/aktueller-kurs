# Methoden und Objektzustand

## Worum geht's

Eine Instanzmethode ist eine in einer Klasse definierte Funktion, die beim Aufruf über eine Instanz das betreffende Objekt automatisch als erstes Argument erhält. Über `self` kann die Methode dessen Attribute lesen und verändern.

## Abfragen und Zustandsänderungen

```python
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

    def beschreibung(self):
        return f"{self.name} ist {self.alter} Jahre alt."

    def geburtstag(self):
        self.alter += 1


rex = Hund("Rex", 3)
print(rex.beschreibung())    # Rex ist 3 Jahre alt.
rex.geburtstag()
print(rex.beschreibung())    # Rex ist 4 Jahre alt.
```

`beschreibung()` liest den Zustand und liefert einen String. `geburtstag()` verändert den Zustand. Weil kein ausdrücklicher Rückgabewert definiert ist, liefert diese Methode `None`.

Der Aufrufer entscheidet, ob ein zurückgegebener Wert ausgegeben, gespeichert oder weiterverarbeitet wird.

## Methoden mit weiteren Parametern

```python
class Hund:
    def __init__(self, name):
        self.name = name

    def rufen(self, wort):
        return f"{self.name}: {wort}"


rex = Hund("Rex")
print(rex.rufen("Wuff"))    # Rex: Wuff
```

Das Objekt wird automatisch übergeben. Das zusätzliche Argument `"Wuff"` wird dem Parameter `wort` zugeordnet.

## Was bedeutet die automatische Bindung?

```python
class Hund:
    def bellen(self):
        return "Wuff"


rex = Hund()
print(rex.bellen())         # Wuff
print(Hund.bellen(rex))     # Wuff
```

Für diese gewöhnliche Instanzmethode führen beide Aufrufe zum gleichen Ergebnis. Beim ersten Aufruf bindet Python die Instanz automatisch. Der zweite übergibt sie ausdrücklich an die Funktion der Klasse. Üblich ist der erste Aufruf.

## Berechnungen aus dem Zustand

```python
class Rechteck:
    def __init__(self, breite, hoehe):
        self.breite = breite
        self.hoehe = hoehe

    def flaeche(self):
        return self.breite * self.hoehe


r = Rechteck(4, 3)
print(r.flaeche())    # 12
```

Die Methode benötigt keine zusätzlichen Argumente, weil die Werte bereits im Objekt gespeichert sind. Die Fläche wird bei jedem Aufruf aus den aktuellen Attributen berechnet.

## Stolpersteine

- `rex.bellen` bezeichnet die gebundene Methode, `rex.bellen()` ruft sie auf.
- Beim gewöhnlichen Aufruf über eine Instanz wird `self` nicht ausdrücklich angegeben.
- Eine lokale Variable im Methodenrumpf ist nicht automatisch ein Instanzattribut.
- Ein fehlendes `return` mit Wert liefert auch bei Methoden `None`.
- Eine zustandsändernde Methode verändert gegebenenfalls das Objekt, das auch über andere Namen erreichbar ist.

## Schnellreferenz

| Bestandteil | Bedeutung |
| --- | --- |
| `def methode(self):` | Instanzmethode definieren |
| `def methode(self, wert):` | Methode mit weiterem Parameter |
| `return self.name` | Attributwert zurückgeben |
| `self.alter += 1` | Zustand ändern |
| `rex.methode()` | Gebundene Methode aufrufen |

**Beispiel:** [Methoden](../../tag5/03_methoden.py)  
**Übungen:** [Hund](../../tag5/aufgaben/basic/hund.md), [Rechteck](../../tag5/aufgaben/basic/rechteck.md)
