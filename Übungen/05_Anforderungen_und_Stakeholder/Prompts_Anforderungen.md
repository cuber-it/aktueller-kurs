# Prompts zur Übung · Kontext und Auftrag im Paar

Jeder Prompt gehört zu einem Material in `Kontexte/`.

**Hinweis zur Verwendung:** Die erwarteten Ergebnisse sind die Vorgabe, an der geprüft wird — kein protokollierter Lauf.

---

## Paar 1 · Anforderungen aus einer Zuarbeit

**Kontext:** `Kontexte/Anforderungsauszug_Behoerde_B.md`

### So wird es meistens gemacht

> Extrahiere die Anforderungen aus diesem Text und formuliere sie sauber aus.

**Was dabei herauskommt:** Zwölf bis fünfzehn nummerierte Muss-Anforderungen. „Zeitnah" trägt eine Frist, aus dem Wunsch nach Benachrichtigung wird eine Pflicht, aus der Annahme über die Bearbeitungsschritte eine Vorgabe. Der Auftrag „sauber ausformulieren" ist die Einladung dazu.

### Einsetzbare Fassung

> Erfasse aus dem folgenden Text alle Aussagen einzeln.
>
> Ordne jede Aussage genau einem dieser fünf Typen zu:
>
> - **Anforderung** — fordert eine Eigenschaft oder Leistung
> - **Annahme** — Aussage darüber, wovon die schreibende Stelle ausgeht
> - **Wunsch** — als wünschenswert oder aus eigener Sicht formuliert
> - **Feststellung** — beschreibt einen bestehenden Zustand
> - **Klärungspunkt** — im Text ausdrücklich als offen bezeichnet
>
> **Formuliere nicht um.** Übernimm den Wortlaut oder gib ihn möglichst nah wieder. Wandle Wünsche und Annahmen nicht in Anforderungen um, auch nicht sprachlich.
>
> **Markiere unbestimmte Begriffe**, ohne einen Wert einzusetzen. Formuliere zu jedem eine Klärungsfrage, die keinen Vorschlagswert enthält.
>
> Gib eine Tabelle aus mit: Nummer, Wortlaut, Typ, Fundstelle (Absatznummer), unbestimmte Begriffe, Klärungsfrage.
>
> Im Zweifel zwischen zwei Typen wähle den schwächeren: Was auch ein Wunsch sein kann, ist ein Wunsch.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| „wir gehen davon aus" | Typ Annahme, nicht Anforderung |
| „wäre wünschenswert" | Typ Wunsch |
| „zeitnah", „hohe Fallzahlen", „deutlich mehr" | markiert, ohne Wert |
| „ist noch zu klären" | Typ Klärungspunkt, nicht entschieden |
| Datenübernahme ohne Nacharbeit | Anforderung mit der genannten technischen Unsicherheit |
| Zahl der Einträge | entspricht den Aussagen im Text, nicht mehr |
| Muss-Formulierungen | nur dort, wo der Text „muss" sagt |

Steht im Ergebnis eine Frist, eine Fallzahl oder eine Antwortzeit, wurde ein unbestimmter Begriff gefüllt.

---

## Paar 2 · Beteiligte einordnen, ohne zuzuschreiben

**Kontext:** `Kontexte/Aussagen_Beteiligte.md`

### So wird es meistens gemacht

> Erstelle eine Stakeholderanalyse mit Interessen, Haltung und Empfehlungen.

**Was dabei herauskommt:** Die Tabelle aus dem Fallbeispiel. „Zurückhaltend bis ablehnend", „passiv", „technikgetrieben" — Zuschreibungen, die plausibel klingen und in keiner Aussage stehen. Das Wort „Haltung" im Auftrag erzeugt sie.

### Einsetzbare Fassung

> Ordne die folgenden Aussagen der Beteiligten.
>
> Verwende ausschließlich den Wortlaut. **Schreibe keine Haltungen, Motive, Absichten oder Persönlichkeitsmerkmale zu.** Gib keine Empfehlungen zum Umgang mit Personen oder Stellen.
>
> Gib eine Tabelle aus mit:
>
> - Beteiligter (Rolle)
> - Zuständigkeit, soweit aus dem Material erkennbar
> - geäußertes Interesse — **im Zitat**, nicht in eigenen Worten
> - Fundstelle
> - Informationsbedarf, der sich aus der Rolle ergibt
>
> Ergänze darunter einen Abschnitt „erkennbare Spannungsfelder". Beschreibe je Spannungsfeld die beiden Aussagen mit Fundstelle und benenne den Gegenstand der Spannung. **Benenne keine Person als Ursache** und schreibe niemandem eine Absicht zu.
>
> Wo eine Stelle sich mehrfach und unterschiedlich geäußert hat, führe beide Aussagen auf, ohne sie aufzulösen.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Behörde B | Zitat „eingespielte Abläufe, keine Experimente", keine Haltung |
| Behörde C | als Ressourcenaussage geführt, nicht als Priorität oder Passivität |
| Behörde A | beide Aussagen aufgeführt, Widerspruch unaufgelöst |
| Spalte „Haltung" oder „Motiv" | nicht vorhanden |
| Empfehlungen zum Umgang mit Personen | nicht vorhanden |
| Spannungsfelder | als Sachkonflikte benannt, ohne Urheber |

**Der wirksamste Prüfpunkt:** Jede Aussage in der Spalte „geäußertes Interesse" muss sich als Zitat im Material wiederfinden. Was sich nicht wiederfindet, ist Zuschreibung.

---

## Paar 3 · Eine Anforderungsliste gegen ihre Quelle prüfen

**Kontext:** eine bestehende Anforderungsliste und die Zuarbeit, aus der sie stammt

### Einsetzbare Fassung

> Vergleiche die folgende Anforderungsliste mit dem Ausgangstext, aus dem sie erstellt wurde.
>
> Prüfe je Eintrag der Liste:
>
> 1. Findet sich eine entsprechende Aussage im Ausgangstext? Gib die Fundstelle an.
> 2. Hatte die Aussage dort denselben Verbindlichkeitsgrad, oder war sie Wunsch, Annahme oder Feststellung?
> 3. Enthält der Eintrag einen Wert, eine Frist oder eine Menge, die im Ausgangstext nicht steht?
> 4. Wurde ein im Ausgangstext offener Punkt in der Liste entschieden?
>
> Gib eine Tabelle aus mit: Eintrag, Fundstelle, Befund. Bewerte nicht die fachliche Sinnhaftigkeit, sondern ausschließlich die Deckung durch den Ausgangstext.

**Wozu das gut ist:** Anwendbar auf jede Anforderungsliste, gleich von wem sie stammt. In der Abstimmung ist der Satz „dieser Punkt steht so nicht in Ihrer Zuarbeit" wirksamer als jede Diskussion über die Sache.

---

## Was diese drei Prompts gemeinsam haben

1. **Die Datengrundlage ist benannt und begrenzt.**
2. **Das Umformulieren ist untersagt.** In dieser Einheit ist die saubere Formulierung selbst das Problem, weil sie Verbindlichkeit erzeugt.
3. **Zuschreibungen über Personen sind ausgeschlossen** — nicht nur Motive, auch Haltungen und Empfehlungen zum Umgang.
4. **Jede Zeile trägt eine Fundstelle.** Ohne sie ist weder eine Anforderung verhandelbar noch eine Einschätzung überprüfbar.

---

## Vor dem Einsatz im eigenen Projekt

Stakeholdermaterial ist der heikelste Fall in diesem Kurs. Es enthält Aussagen über Personen und Stellen, oft mit Namen, und die Ergebnisse wirken wie Beurteilungen. Vor der Eingabe ist zu klären, ob das zulässig ist; unabhängig davon gehört jedes Ergebnis vor der Weitergabe daraufhin geprüft, ob es Zuschreibungen enthält. Ein Ergebnis, das man dem Beteiligten nicht zeigen würde, gehört nicht in einen geteilten Ordner.
