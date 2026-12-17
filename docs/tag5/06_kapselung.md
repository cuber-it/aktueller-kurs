# Kapselung und Zustandsregeln

## Worum geht's

Kapselung bündelt Daten und die dafür vorgesehenen Operationen. Ein Objekt kann über seine Methoden Regeln für zulässige Zustandsänderungen ausdrücken. Aufrufender Code braucht dann nicht jedes Detail der internen Umsetzung zu kennen.

## Öffentliche Attribute und ihre Grenzen

```python
class Hund:
    def __init__(self, alter):
        self.alter = alter


rex = Hund(3)
rex.alter = -1
print(rex.alter)    # -1
```

Die Zuweisung ist für Python zulässig, obwohl ein negatives Alter im Modell nicht sinnvoll ist. Der Typ des Werts allein genügt nicht zur fachlichen Prüfung.

## Regeln in der Klasse ausdrücken

```python
class Hund:
    def __init__(self, name, alter):
        if alter < 0:
            raise ValueError("Alter darf nicht negativ sein.")
        self.name = name
        self._alter = alter

    def geburtstag(self):
        self._alter += 1

    def alter(self):
        return self._alter


rex = Hund("Rex", 3)
rex.geburtstag()
print(rex.alter())    # 4
```

Die Initialisierung prüft die Altersangabe. `geburtstag()` beschreibt die erlaubte Änderung des Alters. `alter()` dient hier als öffentliche Abfrage.

Ein führender Unterstrich wie bei `_alter` signalisiert, dass ein Attribut für den internen Gebrauch vorgesehen ist. Er verhindert den Zugriff technisch nicht.

## Fehlerfälle gehören zur Schnittstelle

```python
class Hund:
    def __init__(self, alter):
        if alter < 0:
            raise ValueError("Alter darf nicht negativ sein.")
        self._alter = alter


try:
    rex = Hund(-1)
except ValueError as fehler:
    print(fehler)    # Alter darf nicht negativ sein.
```

Der aufrufende Code kann den Fehler wie an Tag 2 behandeln. Die Prüfung liegt an der Stelle, an der der Zustand initialisiert wird, und muss nicht von jedem Aufrufer erneut geschrieben werden.

## Nicht jedes Attribut braucht eine Methode

In Python sind öffentliche Attribute üblich, wenn keine besondere Zugriffsregel erforderlich ist. Mit `@property` kann bei Bedarf eine Methode hinter einem Attributzugriff stehen, ohne die Aufrufsyntax für den Benutzer der Klasse zu verändern. Für die ersten eigenen Klassen reicht häufig eine Kombination aus öffentlichen Attributen und wenigen klar benannten Methoden.

## Stolpersteine

- Ein führender Unterstrich ist eine Konvention, kein Zugriffsschutz.
- Eine Prüfung in `__init__` schützt nicht vor späteren direkten Änderungen öffentlicher Attribute.
- Eine Methode sollte einen Zustand nicht teilweise ändern, bevor alle dafür nötigen Prüfungen erfolgreich waren.
- Kapselung bedeutet nicht, jedes Attribut mit einem Getter und Setter zu versehen.

## Schnellreferenz

| Bestandteil | Bedeutung |
| --- | --- |
| `self.name` | Öffentliches Attribut |
| `self._alter` | Für internen Gebrauch vorgesehen |
| `raise ValueError(...)` | Ungültigen Wert zurückweisen |
| `rex.geburtstag()` | Vorgesehene Zustandsänderung |
| `rex.alter()` | Öffentliche Abfrage im Beispiel |

**Beispiel:** [Kapselung](../../tag5/06_kapselung.py)  
**Übung:** [Rechteck mit Eingabeprüfung](../../tag5/aufgaben/basic/rechteck.md)
