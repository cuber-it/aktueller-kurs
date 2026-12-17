# Objekte mit unittest prüfen

## Worum geht's

Die Testtechniken aus Tag 4 lassen sich auf Klassen übertragen. Neben Rückgabewerten sind der Anfangszustand, Zustandsänderungen und die Unabhängigkeit verschiedener Instanzen prüfbar.

## Eine Klasse mit festgelegtem Verhalten

```python
class Rechteck:
    def __init__(self, breite, hoehe):
        if breite <= 0 or hoehe <= 0:
            raise ValueError("Seiten müssen positiv sein.")
        self.breite = breite
        self.hoehe = hoehe

    def flaeche(self):
        return self.breite * self.hoehe
```

Das Rechteck erwartet positive Seitenlängen. Die Methode `flaeche()` liefert das Produkt der Seiten. Ungültige Seitenlängen werden bei der Initialisierung abgewiesen.

## Normalfälle und Fehlerfälle testen

```python
import unittest


class Rechteck:
    def __init__(self, breite, hoehe):
        if breite <= 0 or hoehe <= 0:
            raise ValueError("Seiten müssen positiv sein.")
        self.breite = breite
        self.hoehe = hoehe

    def flaeche(self):
        return self.breite * self.hoehe


class TestRechteck(unittest.TestCase):
    def test_flaeche(self):
        r = Rechteck(4, 3)
        self.assertEqual(r.flaeche(), 12)

    def test_ungueltige_seite(self):
        with self.assertRaises(ValueError):
            Rechteck(0, 3)


if __name__ == "__main__":
    unittest.main()
```

Die Tests legen jeweils die benötigte Instanz an. Die Erwartungen folgen aus der Aufgabenstellung. In den eigentlichen Kursdateien liegen Klasse und Tests in getrennten Modulen.

## Unabhängige Instanzen prüfen

```python
import unittest


class Hund:
    def __init__(self):
        self.tricks = []


class TestHund(unittest.TestCase):
    def test_unabhaengige_tricklisten(self):
        rex = Hund()
        bella = Hund()

        rex.tricks.append("Sitz")

        self.assertEqual(rex.tricks, ["Sitz"])
        self.assertEqual(bella.tricks, [])


if __name__ == "__main__":
    unittest.main()
```

Dieser Test würde bei einer gemeinsam genutzten Klassenliste fehlschlagen. Er prüft beobachtbares Verhalten, nicht die genaue Implementierung der Klasse.

## Was sollte geprüft werden?

| Fall | Beispiel |
| --- | --- |
| Initialisierung | Attribute erhalten die übergebenen Werte |
| Berechnung | Rechteck 4 × 3 liefert Fläche 12 |
| Zustandsänderung | Geburtstag erhöht das Alter um eins |
| Unabhängigkeit | Änderung an Rex beeinflusst Bella nicht |
| Fehlerfall | Seitenlänge 0 wird zurückgewiesen |

## Stolpersteine

- Tests sollen keinen gemeinsamen veränderlichen Zustand voraussetzen.
- Benötigen mehrere Tests denselben Aufbau, kann `setUp()` vor jeder Testmethode frische Instanzen anlegen.
- Erwartete Werte nicht mit derselben Berechnung wie im Produktivcode erzeugen.
- Nur die vereinbarte Schnittstelle testen, sofern kein bestimmtes internes Detail ausdrücklich gefordert ist.

## Schnellreferenz

Vom Hauptordner des Repositories:

```bash
python3 -m unittest -v tag5.loesungen.basic.test_rechteck
```

**Beispiel:** [Rechteck](../../tag5/loesungen/basic/rechteck.py), [Tests](../../tag5/loesungen/basic/test_rechteck.py)  
**Übungen:** [Rechteck](../../tag5/aufgaben/basic/rechteck.md), [Hund](../../tag5/aufgaben/basic/hund.md)
