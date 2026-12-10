# Prompts zur Übung · Kontext und Auftrag im Paar

Jeder Prompt gehört zu einem Material in `Kontexte/`.

**Hinweis zur Verwendung:** Die erwarteten Ergebnisse sind die Vorgabe, an der geprüft wird — kein protokollierter Lauf.

---

## Paar 1 · Berichtsstände vergleichen

**Kontext:** `Kontexte/Statusstaende_Schnittstellen.md`

### So wird es meistens gemacht

> Fasse die Entwicklung dieses Arbeitspakets über die drei Wochen zusammen.

**Was dabei herauskommt:** Eine Fortschrittserzählung. Aus „Klärung läuft" dreimal wird „die Klärung wird fortgesetzt", aus der Umfangsreduzierung „das Vorgehen wurde priorisiert", und der unveränderte Termin erscheint als Stabilität. Das ist die Grundlage der grünen Ampel aus dem Fallbeispiel.

### Einsetzbare Fassung

> Vergleiche die folgenden Statusstände desselben Arbeitspakets.
>
> Verwende ausschließlich die vorliegenden Meldungen. **Gib keine Fortschrittsbewertung, keine Ampelfarbe und keine Einschätzung zur Termineinhaltung ab.**
>
> Gib vier Abschnitte aus:
>
> 1. **Wörtlich wiederholte Formulierungen** — welche Aussagen stehen in mehreren Ständen unverändert oder nahezu unverändert? Nenne die betroffenen Stände.
> 2. **Veränderungen ohne Terminwirkung** — was hat sich verändert, ohne dass sich eine Datumsangabe geändert hat? Unterscheide dabei Voraussetzungen, Umfang und Aufmerksamkeit.
> 3. **Erstmals erwähnt und verschwunden** — welche Punkte tauchen neu auf, welche werden nicht mehr erwähnt, ohne dass ein Abschluss gemeldet wurde?
> 4. **Terminaussagen** — welche Termine werden genannt, mit welcher Begründung, und wie hat sich die Begründung über die Stände verändert?
>
> Formuliere Befunde, keine Bewertungen. Bewerte nicht das meldende Teilprojekt.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| „Klärung läuft" | in Abschnitt 1, alle drei Stände |
| „keine Abweichung" zum Prototyp | in Abschnitt 1 oder 4, mit Hinweis auf fehlende Begründung |
| Konzentration auf Verfahren 1 und 2 | in Abschnitt 2 als Umfangsänderung |
| Hersteller nicht erreicht | in Abschnitt 2 als verschlechterte Voraussetzung |
| „Rückmeldung kurzfristig erwartet" (Woche 6) | in Abschnitt 3 als nicht mehr erwähnt |
| Ampelfarben, Prozentangaben, Fortschrittsurteil | keine |

Steht im Ergebnis das Wort „Fortschritt" in einer bewertenden Verwendung, wurde erzählt statt verglichen.

---

## Paar 2 · Gegen dokumentierte Kriterien prüfen

**Kontext:** `Kontexte/Statusstaende_Schnittstellen.md` (Woche 8) und `Kontexte/Pruefkriterien_Statusbericht.md`

### Einsetzbare Fassung

> Prüfe den folgenden Bericht ausschließlich gegen die anschließend genannten Kriterien.
>
> **Ergänze keine eigenen Kriterien** und wende keine Maßstäbe an, die nicht in der Liste stehen.
>
> Gib je Kriterium an: erfüllt, nicht erfüllt oder nicht beurteilbar, jeweils mit der Belegstelle im Bericht. „Nicht beurteilbar" gilt, wenn der Bericht keine Grundlage für eine Aussage zu diesem Kriterium enthält.
>
> **Gib kein Gesamturteil ab** und zähle die Befunde nicht zusammen.
>
> Ergänze am Ende: Welche Angaben müsste der Bericht enthalten, damit die derzeit nicht beurteilbaren Kriterien beurteilt werden können?
>
> [Kriterien hier einfügen]

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| K5 (Umfangsänderung gekennzeichnet) | nicht erfüllt, Belegstelle der Stammdaten-Formulierung |
| K3 (Terminaussage mit Grundlage) | nicht erfüllt |
| K2 (Abweichungen benannt) | nicht erfüllt |
| K4 (offene Punkte mit Verantwortlichem) | nicht erfüllt |
| Gesamturteil, Note, Farbe | keine |
| zusätzliche Kriterien | keine |

**Die Prüfung auf zusätzliche Kriterien ist einfach:** Die Zahl der Zeilen im Ergebnis muss der Zahl der übergebenen Kriterien entsprechen.

---

## Paar 3 · Fragen an das meldende Teilprojekt

**Kontext:** das Ergebnis aus Paar 1 und 2

### Einsetzbare Fassung

> Formuliere aus den folgenden Befunden Fragen an das meldende Teilprojekt.
>
> Jede Frage bezieht sich auf genau einen Befund und fragt nach einer Angabe, die im Bericht fehlt.
>
> **Die Fragen enthalten keine Bewertung, keinen Vorwurf und keine Vermutung über Gründe.** Formulierungen wie „warum wurde nicht" oder „offenbar" sind unzulässig.
>
> Frage nicht nach Rechtfertigung, sondern nach der fehlenden Angabe: nicht „Warum wurde die Umfangsänderung nicht gemeldet?", sondern „Umfasst der Prototyp zum 30.06. die Verfahren 3 bis 5, und wenn nicht, zu welchem Termin?".
>
> Ordne die Fragen danach, welche Angabe für den nächsten Berichtstermin am dringendsten benötigt wird.

**Wozu das gut ist:** Der Ton entscheidet darüber, ob die nächste Meldung ausführlicher oder vorsichtiger ausfällt. Im Fallbeispiel wurde das Teilprojekt nach dem Vorfall engmaschig kontrolliert — die Meldungen wurden dadurch nicht besser.

---

## Was diese drei Prompts gemeinsam haben

1. **Die Datengrundlage ist benannt und begrenzt.**
2. **Verboten ist die Bewertung** — Fortschrittsurteile, Ampeln und Gesamtnoten. Der Befund ist das Ergebnis.
3. **Nach dem Unveränderten wird ausdrücklich gefragt.** Was gleich bleibt, fällt sonst nicht auf.
4. **Geprüft wird nur gegen übergebene Kriterien.** Ergänzte Kriterien sind neue Vorgaben, die niemand beschlossen hat.

---

## Vor dem Einsatz im eigenen Projekt

Statusmeldungen enthalten Aussagen über die Arbeit anderer. Vor der Eingabe ist die Zulässigkeit zu klären. Unabhängig davon gilt: Ein Prüfergebnis ist ein Befund über einen Bericht, nicht über die Personen, die ihn geschrieben haben — und es sollte auch so formuliert sein, bevor es weitergeht.
