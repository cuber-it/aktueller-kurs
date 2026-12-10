# Lösungsvorschlag · Anforderungen und Beteiligte

Eine mögliche Bearbeitung. Abweichungen sind zulässig, solange die Begründung trägt.

---

## 1 · Die Zuarbeit, Eintrag für Eintrag (Aufgabe 1 und 2)

| # | Aussage | Typ | Absatz |
|---|---|---|---|
| 1 | Antragstellung soll möglichst einfach sein | Wunsch, unbestimmt | 1 |
| 2 | bisherige Bearbeitungsschritte bleiben erhalten | **Annahme** | 1 |
| 3 | Abläufe sind eingespielt und bewährt | Feststellung | 1 |
| 4 | Anträge müssen zeitnah in der Sachbearbeitung sichtbar sein | **Anforderung**, unbestimmt | 2 |
| 5 | Benachrichtigung der zuständigen Person | Wunsch („wünschenswert", „mindestens") | 2 |
| 6 | Benachrichtigung muss bei Vertretung funktionieren | **Anforderung** | 2 |
| 7 | Regelung der Vertretung | **Klärungspunkt** | 2 |
| 8 | Nachreichen von Anlagen über das Portal | **Anforderung** | 3 |
| 9 | zweifelsfreie Zuordnung nachgereichter Anlagen | **Anforderung** | 3 |
| 10 | hohe Fallzahlen, Spitzenzeiten | Feststellung, unbestimmt | 4 |
| 11 | System muss den Fallzahlen gewachsen sein | **Anforderung**, unbestimmt | 4 |
| 12 | Antragsstatus für Antragstellende einsehbar | **Anforderung** | 5 |
| 13 | Status nicht zu detailliert | Wunsch, in Spannung zu 4.4 | 5 |
| 14 | Datenübernahme ohne manuelle Nacharbeit | **Anforderung**, technisch unsicher | 6 |
| 15 | technische Machbarkeit unbekannt | Feststellung | 6 |
| 16 | Schulung der Sachbearbeitung erforderlich | **Anforderung** | 7 |
| 17 | Umfang und Zeitpunkt der Schulung abstimmen | **Klärungspunkt** | 7 |

**Acht Anforderungen von siebzehn Aussagen.**

**Am ehesten fälschlich als Anforderung gelesen:** Eintrag 2. Der Satz klingt wie eine Vorgabe und ist eine Annahme — und er ist der folgenreichste im ganzen Text.

---

## 2 · Die unbestimmten Begriffe (Aufgabe 3)

| Begriff | Klärungsfrage |
|---|---|
| „möglichst einfach" | Woran soll die Einfachheit der Antragstellung gemessen werden? |
| „zeitnah sichtbar" | In welchem Zeitraum nach Eingang muss ein Antrag sichtbar sein? |
| „hohe Fallzahlen" | Wie viele Vorgänge fallen im Durchschnitt und in Spitzenzeiten an, bezogen auf welchen Zeitraum? |
| „dem gewachsen sein" | Welche Antwortzeit gilt bei welcher Last als ausreichend? |
| „nicht zu detailliert" | Welche Statusinformationen sollen Antragstellende sehen, welche nicht? |

**Keine der fünf Fragen enthält einen Vorschlagswert.** Bei „hohe Fallzahlen" fragt sie nach einer Zahl, die Behörde B kennt und das Projekt nicht.

---

## 3 · Die Spannung zur Abgrenzung (Aufgabe 4)

**Die Annahme:** Behörde B geht davon aus, dass die bisherigen Bearbeitungsschritte erhalten bleiben.

**Die Abgrenzung:** Die vollständige Vereinheitlichung der Prozesse ist nicht Gegenstand des ersten Release.

**Die Spannung:** Beide Sätze schließen sich nicht aus. Die Abgrenzung sagt, dass nicht vereinheitlicht wird — sie sagt nicht zu, dass alles bleibt. Zwischen „keine vollständige Vereinheitlichung" und „alle Schritte bleiben unverändert" liegt ein Bereich, über den nichts entschieden ist.

**Nicht aufzulösen:** Genau in diesem Bereich liegen die Abstimmungswünsche von Behörde B zur Prozessgestaltung.

---

## 4 · Statusdetail gegen Ziel 4.4 (Aufgabe 5)

**Kein Widerspruch im strengen Sinn.** Ziel 4.4 fordert eine Statusinformation, Behörde B fordert keine ohne Status, sondern eine mit begrenztem Detailgrad.

**Eine Spannung liegt trotzdem vor:** Behörde B begründet den geringen Detailgrad damit, keine Erwartungen an die Bearbeitungsdauer zu wecken. Ziel 4.4 richtet sich an Antragstellende, für die genau die Bearbeitungsdauer die interessante Information ist.

**Die Entscheidung darüber ist fachlich** und gehört in die Abstimmung — mit beiden Fundstellen und der Feststellung, dass die Interessen unterschiedlich sind.

---

## 5 · Die Anforderung mit technischer Unsicherheit (Aufgabe 6)

**Führung:** als Anforderung, mit dem Vermerk, dass die technische Machbarkeit von Behörde B ausdrücklich nicht beurteilt wird.

**Was nicht daraus werden darf:** ein Klärungspunkt. Die Forderung steht; unklar ist ihre Erfüllbarkeit, nicht ihre Geltung.

**Was daraus folgt:** eine Prüfaufgabe an den IT-Dienstleister, keine Rückfrage an Behörde B. Die Behörde hat gesagt, was sie braucht, und dass sie die Machbarkeit nicht beurteilen kann. Beides ist eine vollständige Aussage.

---

## 6 · Die acht Beteiligten (Aufgabe 7)

| Beteiligter | Zuständigkeit | Geäußertes Interesse (Zitat) |
|---|---|---|
| Behörde A, Fachkoordination | zwei Leistungen | „Chance, die Abläufe endlich zu vereinheitlichen" |
| Behörde B, Fachkoordination | zwei Leistungen, hohe Fallzahlen | „Abläufe sind eingespielt", „keine Experimente leisten" |
| Behörde C, Amtsleitung | eine Leistung | „stehen hinter dem Vorhaben", „fehlt schlicht das Personal" |
| IT-Dienstleister, Betrieb | Umsetzung und Betrieb | „plädieren für eine Standardlösung ohne behördenspezifische Komponenten" |
| Datenschutz | Prüfung der Verarbeitung | „solange das offen ist, keine abschließende Bewertung" |
| Personalvertretung | Beteiligung | „ob sich die Tätigkeitszuschnitte ändern" |
| Ministerium | Auftraggeber | „Pilotbetrieb im Oktober ist gesetzt", Bestandteil der Berichterstattung |
| Behörde A (Workshop) | s.o. | „für uns egal, Hauptsache Termin" |

**Keine Spalte „Haltung".** Was in der Tabelle steht, steht auch im Material.

---

## 7 · Die zwei Aussagen von Behörde A (Aufgabe 8)

Beide bleiben stehen, nebeneinander, mit Fundstelle.

**Was daraus folgt:** Die Übersicht enthält einen unaufgelösten Widerspruch. Das ist kein Mangel, sondern die Sachlage — dieselbe Stelle hat in zwei Zusammenhängen Unterschiedliches gesagt.

**Was daraus nicht folgt:** dass die Vereinheitlichung „nur vorgeschoben" sei oder der Termin „in Wahrheit wichtiger". Beides wäre eine Zuschreibung.

**Die brauchbare Handlung:** In der Abstimmung nachfragen, welche der beiden Aussagen für die Priorisierung gilt. Der Widerspruch ist die Grundlage einer Frage, nicht einer Bewertung.

---

## 8 · Die Aussage von Behörde C (Aufgabe 9)

**Ableitbar:** ein geäußertes Bekenntnis zum Vorhaben und eine Ressourcenbeschränkung, die als Grund für den ausstehenden Katalog benannt wird.

**Nicht ableitbar:** dass das Vorhaben bei Behörde C geringe Priorität hat, dass die Zusage unverbindlich gemeint ist oder dass die Ressourcenlage vorgeschoben ist.

**Der Unterschied in der Folge:** Aus der ableitbaren Lesart folgt eine Frage nach Freistellung und Termin. Aus der nicht ableitbaren folgt eine Eskalation — die im Fallbeispiel genau den Schaden erzeugt hat.

---

## 9 · Die Spannungsfelder (Aufgabe 10)

| Spannungsfeld | Aussagen |
|---|---|
| Vereinheitlichung gegen Bewahrung bestehender Abläufe | Behörde A und Behörde B |
| Standardlösung gegen behördenspezifische Anforderungen | Betrieb und Behörde B |
| gesetzter Pilottermin gegen ausstehende Zuarbeiten | Ministerium und Behörde C |
| offene Datenschutzbewertung gegen Architekturentscheidung | Datenschutz und Terminplanung |

**Keine dieser Formulierungen nennt einen Urheber.** „Zwischen Standardisierung und Bewahrung bestehender Abläufe besteht ein Zielkonflikt" beschreibt dieselbe Lage wie „Behörde B blockiert" — und ist in einer Abstimmung verwendbar.

---

## 10 · Teil B — der Auftrag an das System (Aufgaben 11 bis 14)

### Die drei erwarteten Ergänzungen (Aufgabe 11)

| Ergänzung | Ursprung |
|---|---|
| eine Frist für „zeitnah" | unbestimmter Begriff wird gefüllt |
| „Die bisherigen Bearbeitungsschritte sind beizubehalten" | Annahme wird Anforderung |
| eine Antwortzeit oder Nutzerzahl für die Lastanforderung | Feststellung wird Anforderung mit Wert |

### Die Aufträge (Aufgaben 12 bis 14)

Fassungen stehen in `Prompts_Anforderungen.md`, Paar 1 und 2.

| Bestandteil | Wirkung |
|---|---|
| Typzuordnung mit Zweifelsregel | schließt Ergänzung 2 aus |
| unbestimmte Begriffe markieren, nicht füllen | schließt Ergänzung 1 und 3 aus |
| Umformulierungsverbot | verhindert die Verbindlichkeit durch Sprache |
| Fundstelle je Eintrag | macht jede Ergänzung nachprüfbar |

**Prüfung der Stakeholdereinordnung (Aufgabe 13):** Jede Angabe in der Spalte „geäußertes Interesse" muss sich als Zitat im Material wiederfinden. Fehlt eine Spalte „Haltung" und findet sich jedes Zitat, hat das Ergebnis nicht zugeschrieben.

---

## Diskussionsanschluss

Siebzehn Aussagen, acht Anforderungen, fünf unbestimmte Begriffe, zwei Klärungspunkte, vier Spannungsfelder — und keine einzige Zuschreibung über eine beteiligte Stelle.

Der Ertrag liegt in der Abstimmung: Jede Zeile trägt eine Fundstelle. Damit wird diskutiert, was jemand gesagt hat, und nicht, was jemand gemeint haben könnte.
