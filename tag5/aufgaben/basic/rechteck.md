# Rechtecke modellieren

**Schwerpunkt:** Klassen, Attribute, Methoden und Unit-Tests.

## Aufgabe

1. Definiere eine Klasse `Rechteck` mit den Attributen `breite` und `hoehe`. Beide Seiten müssen positiv sein, andernfalls wird `ValueError` ausgelöst.
2. Implementiere `flaeche()`, `umfang()` und `ist_quadrat()`. Die Methoden geben ihre Ergebnisse zurück.
3. Implementiere `__str__` für eine lesbare Ausgabe.
4. Erzeuge zwei verschiedene Rechtecke und prüfe die Ergebnisse.

| Seiten | Fläche | Umfang | Quadrat? |
| --- | --- | --- | --- |
| 4, 3 | 12 | 14 | False |
| 5, 5 | 25 | 20 | True |

**Erweiterung:** Schreibe Unit-Tests, auch für ungültige Seitenlängen.
