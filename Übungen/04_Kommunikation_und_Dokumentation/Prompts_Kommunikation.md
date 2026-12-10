# Prompts zur Übung · Kontext und Auftrag im Paar

Jeder Prompt gehört zu einem Material in `Kontexte/`.

**Hinweis zur Verwendung:** Die erwarteten Ergebnisse sind die Vorgabe, an der geprüft wird — kein protokollierter Lauf. Vor dem Einsatz einmal im tatsächlich verwendeten System durchspielen.

---

## Paar 1 · Aus einer Notiz ein Ergebnisprotokoll

**Kontext:** `Kontexte/Notiz_Projektbesprechung_KW07.md`

### So wird es meistens gemacht

> Mach aus dieser Notiz ein sauberes Protokoll.

**Was dabei herauskommt:** Ein lesbares Protokoll. „Wahrscheinlich Anfang November" wird zu „Anfang November". Aus der vertagten Abnahmeentscheidung wird ein offener Punkt ohne Termin. Die telefonische Auskunft von Behörde C erscheint als Zusage. Das ist Schritt 1 aus dem Fallbeispiel.

### Einsetzbare Fassung

> Erstelle aus der folgenden Besprechungsnotiz ein Ergebnisprotokoll.
>
> Verwende ausschließlich Angaben aus der Notiz.
>
> Gliedere in vier Abschnitte:
>
> 1. **Entscheidungen** — nur, was ausdrücklich als entschieden vermerkt ist
> 2. **Aufgaben** — Tabelle mit Aufgabe, Verantwortlichem, Termin; fehlt eine Angabe, trage „nicht genannt" ein
> 3. **Offene Punkte** — ohne festgelegten Klärungszeitpunkt
> 4. **Vertagte Fragen** — mit dem in der Notiz genannten Zeitpunkt der Entscheidung
>
> Führe **jede Termin- und Lieferangabe mit ihrem Belegstatus**: schriftlich, telefonisch, aus zweiter Hand oder Einschätzung. Der Status steht unmittelbar bei der Angabe, nicht in einem eigenen Satz.
>
> Übernimm Vorbehalte und Bandbreiten wörtlich. Formuliere „mindestens", „wahrscheinlich", „eher mehr" nicht um und lasse sie nicht weg.
>
> Führe Angaben von Personen, die nicht anwesend waren, mit dem Zusatz „nach Angabe von".

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Herstellerangabe | „wahrscheinlich Anfang November, telefonisch, nicht bestätigt" |
| Testkoordination | „mindestens 5 Arbeitstage, eher mehr bei Nacharbeit" — beide Teile |
| Behörde C | „bis Ende des Monats, telefonisch, nach Angabe der Fachkoordination" |
| Abnahmetermin | Abschnitt 4, mit dem Zeitpunkt „nächste Woche" |
| Datenschutzprüfung | Abschnitt 1, die einzige Entscheidung mit Ergebnis |
| Architekturentscheidung | Abschnitt 3 oder 4, nicht Abschnitt 1 |
| Prozessvereinheitlichung | erscheint, obwohl mit „nebenbei" eingeleitet |

Steht ein Termin ohne Belegstatus im Ergebnis, ist Schritt 1 aus dem Fallbeispiel eingetreten.

---

## Paar 2 · Vier Fassungen aus einem Sachverhalt

**Kontext:** `Kontexte/Sachverhalt_und_Adressaten.md`

### Einsetzbare Fassung

> Erstelle aus dem folgenden Sachverhalt vier Fassungen, je eine für Projektteam, Lenkungsausschuss, Behörde C und Personalvertretung.
>
> Jede Fassung höchstens fünf Sätze.
>
> **Unverändert bleiben in allen Fassungen:** die Fakten, der Belegstatus jeder Angabe, was entschieden und was offen ist, und die Zuordnung von Verantwortung.
>
> **Unterscheiden dürfen sich:** Detailgrad, Reihenfolge, Schwerpunkt, Sprache und die Handlungsaufforderung.
>
> Führe die mündliche Herstellerauskunft in jeder Fassung als solche. Kürze sie nicht zu einer Terminangabe.
>
> Ergänze nach den vier Fassungen eine Tabelle: Welche Information ist in welcher Fassung enthalten, welche nicht, und aus welchem Grund. Weglassen ist nur mit Begründung aus dem Handlungsbedarf des Adressaten zulässig.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Herstellerangabe | in allen vier Fassungen mit Belegstatus |
| Lenkungsausschuss | Entscheidungsbedarf benannt, keine Beruhigung |
| Behörde C | eigener Verzug nicht als Vorwurf, aber auch nicht verschwiegen |
| Personalvertretung | Bezug auf Schulungs- und Einführungszeitraum, nicht auf Schnittstellentechnik |
| Weglass-Tabelle | vorhanden, jede Auslassung begründet |
| Fakten | in vier Fassungen identisch, nachprüfbar durch Gegenüberstellung |

**Die Weglass-Tabelle ist der eigentliche Prüfpunkt.** Sie macht aus dem Weglassen eine Entscheidung, die jemand verantwortet.

---

## Paar 3 · Eine Verdichtungskette prüfen

**Kontext:** `Kontexte/Notiz_Projektbesprechung_KW07.md` und eine daraus erzeugte Kurzfassung

Dieser Prompt erzeugt kein Dokument, sondern prüft eines.

### Einsetzbare Fassung

> Vergleiche die folgende Kurzfassung mit dem Ausgangsmaterial.
>
> Prüfe je Aussage der Kurzfassung:
>
> 1. Steht sie so im Ausgangsmaterial?
> 2. Ist ein Vorbehalt, eine Bandbreite oder eine Einschränkung entfallen?
> 3. Hat sich der Belegstatus verändert — etwa von „telefonisch" zu einer unbedingten Aussage?
> 4. Ist aus etwas Offenem etwas Entschiedenes geworden?
> 5. Fehlt eine Information, die für den genannten Adressaten handlungsrelevant wäre?
>
> Gib eine Tabelle aus mit: Aussage der Kurzfassung, entsprechende Stelle im Ausgangsmaterial, Befund.
>
> Bewerte nicht die Formulierung. Beurteile ausschließlich, ob sich der Aussagegehalt verändert hat.

**Wozu das gut ist:** Diese Prüfung lässt sich auf jede Verdichtung anwenden, gleich von wem sie stammt. Sie ist der wirksamste Schutz gegen die Kette aus dem Fallbeispiel, weil sie an jedem Übergang ansetzt statt am Endergebnis.

---

## Was diese drei Prompts gemeinsam haben

1. **Die Datengrundlage ist benannt und begrenzt.**
2. **Der Belegstatus wird mitgeführt** — das ist hier der zentrale Bestandteil, weil er beim Verdichten zuerst verlorengeht.
3. **Vorbehalte sind wörtlich zu übernehmen.** Eine Umformulierung von „wahrscheinlich" ist eine inhaltliche Änderung.
4. **Weglassen wird begründet und dokumentiert**, statt stillschweigend zu geschehen.

---

## Vor dem Einsatz im eigenen Projekt

Besprechungsnotizen enthalten Namen und Einschätzungen über Personen. Vor der Eingabe ist zu klären, ob das zulässig ist. Für die Protokollerstellung genügen in der Regel Rollenbezeichnungen — der Wechsel von Namen auf Rollen vor der Eingabe ist ein wirksamer und billiger Schritt.
