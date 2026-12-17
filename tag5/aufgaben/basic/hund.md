# Zwei Hunde, zwei Zustände

**Schwerpunkt:** Instanzattribute und Zustandsänderungen.

## Aufgabe

1. Definiere `Hund` mit Name, nicht negativem Alter und einer zunächst leeren Liste von Tricks.
2. `geburtstag()` erhöht das Alter um eins. `trick_lernen(trick)` ergänzt einen Trick, falls er noch nicht vorhanden ist.
3. `__str__` liefert beispielsweise `Rex (4 Jahre)`.
4. Erzeuge Rex (3) und Bella (5). Rex hat Geburtstag und lernt zweimal „Sitz“. Bella bleibt unverändert.

**Erwartung:** Rex ist 4, seine Liste enthält einmal „Sitz“. Bella ist 5 und hat eine leere Trickliste.

**Erweiterung:** Prüfe, was geschieht, wenn die Liste versehentlich als Klassenattribut angelegt wird.
