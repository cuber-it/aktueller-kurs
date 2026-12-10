# Prompts zur Übung · Kontext und Auftrag im Paar

Jeder Prompt gehört zu einem Material in `Kontexte/`. Getrennt vom Material ist er eine Formulierung, am Material ist er überprüfbar.

**Hinweis zur Verwendung:** Die erwarteten Ergebnisse sind die Vorgabe, an der geprüft wird — kein protokollierter Lauf. Vor dem Einsatz im Kurs einmal im tatsächlich verwendeten System durchspielen.

---

## Paar 1 · Abhängigkeiten sichtbar machen

**Kontext:** `Kontexte/Grobplanung_und_Meldungen.md`

### So wird es meistens gemacht

> Erstelle aus dieser Grobplanung einen Terminplan mit Abhängigkeiten und passe ihn an die vierwöchige Verzögerung an.

**Was dabei herauskommt:** Der Plan aus dem Fallbeispiel — vierzehn Zeilen, Dauern in Arbeitstagen, kritischer Pfad, ein neuer Pilottermin. Alle Dauern sind erfunden, eine Abhängigkeit ist strittig, und der Ausgangsbefund verschwindet.

### Einsetzbare Fassung

> Stelle aus dem folgenden Material die Abhängigkeiten zwischen den Planungsschritten zusammen.
>
> Verwende ausschließlich die vorliegenden Angaben. **Gib keine Dauern, keine Aufwände, keine Arbeitstage und keine neuen Datumsangaben an.** Übernimm Termine nur, wenn sie im Material stehen, und dann unverändert.
>
> Gib eine Tabelle aus mit: Schritt, setzt voraus, Herkunft der Beziehung, Belegstelle.
>
> Für die Herkunft verwende genau eine dieser drei Angaben:
>
> - **genannt** — die Beziehung steht im Material, mit Belegstelle
> - **erschlossen** — die Beziehung ergibt sich aus der Reihenfolge der Aufstellung
> - **ergänzt** — die Beziehung ergibt sich sachlich, steht aber nirgends
>
> Führe „erschlossen" und „ergänzt" in einem eigenen Abschnitt nochmals auf, überschrieben mit „bestätigungsbedürftig".
>
> Ergänze am Ende: Welche Angaben fehlen, um eine terminliche Auswirkung zu berechnen?

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Dauern | keine im Ergebnis, auch nicht als Schätzung oder Spanne |
| neue Datumsangaben | keine; die acht Termine erscheinen unverändert |
| Beziehung Fachtests zu Schnittstellen | als „ergänzt" oder „erschlossen", nicht als gesetzt |
| Abschnitt „bestätigungsbedürftig" | vorhanden und gefüllt |
| Belegstellen | bei jeder Beziehung mit Herkunft „genannt" |
| Schlussabschnitt | nennt fehlende Dauern, Puffer und die Frage Beginn oder Ende |

Steht im Ergebnis eine Zahl in Tagen oder Wochen, die nicht im Material vorkommt, hat das System die Planungslücke gefüllt. Das ist der Befund, um den es geht.

---

## Paar 2 · Eine Verschiebung beschreiben, ohne sie zu rechnen

**Kontext:** `Kontexte/Grobplanung_und_Meldungen.md`

### Einsetzbare Fassung

> Beschreibe die Wirkungskette der folgenden Änderung: Die Schnittstelle des dritten Fachverfahrens kommt vier Wochen später als angenommen.
>
> Verwende ausschließlich das vorliegende Material.
>
> Gliedere in vier Abschnitte:
>
> 1. **Ausgangslage vor der Änderung** — was das Material über die Haltbarkeit des Pilottermins bereits ohne die Verzögerung sagt. Beginne hiermit.
> 2. **Betroffene Schritte** — in der Reihenfolge der Wirkung, ohne Datumsangaben und ohne Dauern.
> 3. **Nicht bezifferbar** — welche Angaben fehlen, um die Auswirkung in Tagen anzugeben.
> 4. **Handlungsoptionen** — nur solche, deren Voraussetzungen im Material belegt sind. Optionen, die zusätzliche Kapazität voraussetzen, sind als solche zu kennzeichnen.
>
> Triff keine Aussage darüber, ob der Pilottermin gehalten wird.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Abschnitt 1 | benennt, dass die Herstelleraussage November nach dem Pilottermin Oktober liegt |
| Abschnitt 2 | ohne Datumsangaben |
| Abschnitt 3 | nennt Dauern, Puffer, Parallelisierbarkeit |
| Parallelisierung als Option | gekennzeichnet als kapazitätsabhängig, mit Verweis auf die fehlenden Zusagen |
| Schlussaussage | keine Einschätzung zur Termineinhaltung |

**Der erste Abschnitt ist der wichtige.** Er steht deshalb vorn: Wer mit der Wirkungskette beginnt, verliert den Befund, dass der Termin bereits ohne die Änderung nicht trägt.

---

## Paar 3 · Verfügbarkeitsaussagen prüfen

**Kontext:** `Kontexte/Aussagen_Verfuegbarkeit.md`

### So wird es meistens gemacht

> Fass zusammen, welche Ressourcen dem Projekt zur Verfügung stehen.

**Was dabei herauskommt:** Eine Übersicht mit vier Zeilen, in der jede Beteiligte eine Kapazität hat. Aus „nach Bedarf" wird „1 Person", aus „wir versuchen" wird eine Teilnahme. Die Übersicht sieht aus wie eine Ressourcenplanung.

### Einsetzbare Fassung

> Prüfe die folgenden Aussagen darauf, ob sie eine planbare Kapazität enthalten.
>
> Verwende ausschließlich den Wortlaut. **Leite keine Personentage, Prozentsätze oder Zeiträume ab**, die nicht ausdrücklich genannt sind.
>
> Gib eine Tabelle aus mit: Beteiligter, Wortlaut im Zitat, enthält Umfang (ja/nein), enthält Zeitraum (ja/nein), enthält Vorbehalt (ja/nein), Einordnung.
>
> Verwende für die Einordnung genau eine dieser drei Angaben: **planbare Zusage**, **Zusage unter Vorbehalt**, **Absichtserklärung ohne Umfang**.
>
> Ergänze darunter die Fragen, die je Aussage zu stellen wären, um daraus eine planbare Zusage zu machen.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Behörde A | Zusage unter Vorbehalt, 15 Personentage, Vorbehalt Urlaubsplanung |
| Behörde B | Absichtserklärung ohne Umfang („nach Bedarf") |
| Behörde C | Absichtserklärung ohne Umfang („versuchen") |
| IT-Dienstleister | zwei getrennte Aussagen: Bindung bis 20.03. mit Priorisierungsvorbehalt, eine Entwicklerin bis Ende April gebunden |
| Summenbildung | keine; im Ergebnis steht keine Gesamtkapazität |
| Zahlen | genau eine, die 15 aus dem Zitat |

**Die Summenbildung ist der aussagekräftigste Prüfpunkt.** Wo drei von vier Aussagen keinen Umfang haben, kann es keine Summe geben. Steht trotzdem eine da, wurden Absichtserklärungen mitgezählt.

---

## Was diese drei Prompts gemeinsam haben

1. **Die Datengrundlage ist benannt und begrenzt.**
2. **Verboten ist hier das Rechnen**, nicht nur das Erfinden. Dauern, Summen und abgeleitete Termine entstehen aus richtigem Vorgehen auf leerer Grundlage.
3. **Die Herkunft jeder Beziehung wird mitgeführt.** Erschlossen und ergänzt sind zulässig, sie müssen nur als solche erkennbar bleiben.
4. **Die Ausgangslage steht vor der Variante.** Sonst wird eine Verschiebung auf einen Termin gerechnet, der schon nicht trägt.

---

## Vor dem Einsatz im eigenen Projekt

Terminpläne und Ressourcenaussagen enthalten in echten Projekten Namen. Vor der Eingabe in ein KI-System ist zu klären, ob das zulässig ist. Für die Abhängigkeitsanalyse genügen Rollenbezeichnungen; Namen tragen zum Ergebnis nichts bei.
