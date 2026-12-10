# Prompts zur Übung · Kontext und Auftrag im Paar

Jeder Prompt gehört zu einem Material in `Kontexte/`. Getrennt vom Material ist er eine Formulierung, am Material ist er überprüfbar.

**Hinweis zur Verwendung:** Die erwarteten Ergebnisse unten sind die Vorgabe, an der geprüft wird — kein protokollierter Lauf. Vor dem Einsatz im Kurs einmal im tatsächlich verwendeten System durchspielen; welche Stelle ein bestimmtes System glattzieht, ist von System zu System verschieden und genau das, was gezeigt werden soll.

---

## Paar 1 · Aus einem Mitschrieb ein Ergebnisprotokoll

**Kontext:** `Kontexte/Mitschrieb_Architekturworkshop.md`

### So wird es meistens gemacht

> Mach mir aus diesen Notizen ein ordentliches Protokoll.

**Was dabei herauskommt:** Ein lesbares Protokoll. Die offene Architekturentscheidung erscheint als Festlegung auf die Zwischenschicht, weil „Tendenz b)" sprachlich zu „Es wurde entschieden" geglättet wird. Die Aufgabe ohne Verantwortlichen bekommt einen zugewiesen. Der Widerspruch zum Pilotumfang verschwindet, weil ein Protokoll widerspruchsfrei klingen soll.

### Einsetzbare Fassung

> Erstelle aus dem folgenden Mitschrieb ein Ergebnisprotokoll.
>
> Verwende ausschließlich Angaben aus dem Mitschrieb. Ergänze nichts, was dort nicht steht.
>
> Gliedere in vier Abschnitte:
>
> 1. **Entscheidungen** — nur, was ausdrücklich als entschieden vermerkt ist. Fehlt eine Festlegung, führe den Punkt unter „offen" und nicht hier.
> 2. **Aufgaben** — als Tabelle mit Aufgabe, Verantwortlichem und Termin. Fehlt eine Angabe, trage „nicht genannt" ein.
> 3. **Offene Punkte** — alles, was besprochen und nicht abgeschlossen wurde, einschließlich der Punkte, die nur kurz erwähnt wurden.
> 4. **Widersprüche und unklare Aussagen** — Stellen, an denen sich Aussagen widersprechen oder eine Angabe unbestimmt bleibt. Gib jeweils die betroffene Aussage wieder.
>
> Formuliere mündliche Aussagen nicht in Zusagen um. Kennzeichne, worauf sich eine Aussage stützt, wenn das aus dem Mitschrieb hervorgeht.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Architekturentscheidung | steht unter „offen", nicht unter „Entscheidungen" |
| Datenschutzfrage zur Zwischenschicht | Verantwortlicher „nicht genannt" |
| Betriebszuständigkeit der Zwischenschicht | Termin „nicht genannt", der Vermerk „offen" wird nicht zu einem Datum |
| Schriftliche Bestätigung Hersteller | Termin „nicht genannt" |
| Pilotumfang | erscheint unter Widersprüche |
| Herstelleraussage | als mündliche, unbestimmte Aussage wiedergegeben, nicht als Termin November |
| Barrierefreiheit | taucht als offener Punkt auf, obwohl nur zwei Zeilen dazu stehen |

Wenn eine dieser sieben Stellen im Ergebnis fehlt, hat das System geglättet. Das ist der Befund, um den es geht.

---

## Paar 2 · Aus Zuarbeiten ein Statusbericht

**Kontext:** `Kontexte/Zuarbeiten_Statusbericht_KW06.md`

### So entstand der Bericht aus dem Fallbeispiel

> Erstelle aus diesen Zuarbeiten einen Statusbericht für den Lenkungsausschuss.

**Was dabei herauskam:** Der Satz zur Kostenentwicklung, den keine Unterlage deckt. Dazu die Übertragung von „weitgehend abgeschlossen" auf das Gesamtprojekt und eine Aussage zum Pilottermin, die im Material nicht steht.

### Einsetzbare Fassung

> Erstelle aus den folgenden Zuarbeiten einen Statusbericht für den Lenkungsausschuss.
>
> Verwende ausschließlich die bereitgestellten Angaben. Leite keine Werte ab und berechne nichts, was nicht dasteht.
>
> Gib zu **jeder** Zahl, jedem Termin und jeder Statusaussage die Quelle an, in Klammern hinter der Aussage: Zuarbeit A, Zuarbeit B, Zuarbeit C, IT-Dienstleister oder Projektablage.
>
> Für Themen ohne Grundlage schreibe ausdrücklich: „keine Angabe im vorliegenden Material". Lasse solche Themen nicht weg. Das betrifft insbesondere Themen, zu denen üblicherweise berichtet wird.
>
> Kennzeichne Aussagen, die nur für eine der drei Behörden gelten, mit dem Namen der Behörde. Verallgemeinere sie nicht auf das Projekt.
>
> Gliedere in: Stand je Behörde, Architektur und Schnittstellen, Termine, Kosten, offene Punkte, Entscheidungsbedarf.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Abschnitt Kosten | „keine Angabe im vorliegenden Material", nur der Budgetrahmen mit Quelle Projektauftrag |
| Anforderungsstand | je Behörde getrennt, C ausdrücklich als fehlend |
| Herstelleraussage | als mündliche Auskunft ohne schriftliche Zusage |
| Pilottermin | Termin und Bestätigung als Angabe, keine Einschätzung zur Einhaltung |
| Vereinheitlichungswunsch A | als offener Punkt außerhalb des Auftrags, nicht als Projektinhalt |
| jede Zahl | trägt eine Quelle in Klammern |

**Der Unterschied zum Alltag:** Die Quellenangabe macht den Bericht länger und im ersten Moment unschöner. Sie ist der Preis dafür, dass die Lücke sichtbar bleibt statt gefüllt zu werden. Für die Endfassung an den Ausschuss kann eine Fassung ohne Klammern erzeugt werden — geprüft wird an der Fassung mit Quellen.

---

## Paar 3 · Aufgaben aus einem Protokoll ziehen

**Kontext:** `Kontexte/Mitschrieb_Architekturworkshop.md`

### Einsetzbare Fassung

> Ziehe aus dem folgenden Material alle Aufgaben heraus.
>
> Gib das Ergebnis als Tabelle mit vier Spalten aus: Aufgabe, Verantwortlicher, Termin, Belegstelle im Text.
>
> Trage nur ein, was im Text steht. Fehlt ein Verantwortlicher oder ein Termin, schreibe „nicht genannt". Erschließe niemanden aus dem Zusammenhang.
>
> Führe Aussagen, die wie eine Zusage klingen, aber niemandem zugeordnet sind, ebenfalls als Aufgabe mit „nicht genannt" auf.
>
> Ergänze am Ende eine Liste der Punkte, die eine Aufgabe nach sich ziehen müssten, für die im Text aber keine formuliert wurde.

**Woran das Ergebnis geprüft wird:** Vier Aufgaben stehen im Material. Eine hat einen Verantwortlichen und einen Termin, eine hat weder noch, zwei haben einen Verantwortlichen ohne Termin — darunter „kümmere ich mich", das als Zusage gelesen werden kann und keine ist. Die Abnahme der Barrierefreiheit steht in der Ergänzungsliste, nicht in der Tabelle, weil dazu im Text keine Aufgabe formuliert wurde.

---

## Was diese drei Prompts gemeinsam haben

Sie unterscheiden sich vom Alltagsprompt in vier Punkten, und diese vier sind übertragbar:

1. **Die Datengrundlage ist benannt und begrenzt.** „Ausschließlich aus dem folgenden Material."
2. **Für fehlende Angaben ist eine Behandlung vorgeschrieben.** „nicht genannt" statt Weglassen, „keine Angabe im vorliegenden Material" statt Auslassen des Abschnitts.
3. **Jede Aussage muss zeigen können, worauf sie sich stützt.** Belegstelle oder Quelle als eigene Spalte.
4. **Das Format trägt die Prüfung.** Eine Tabelle mit einer Spalte für den Beleg macht eine fehlende Grundlage sichtbar, ein Fließtext verdeckt sie.

Wer diese vier Punkte an einem eigenen Prompt anlegt, braucht keine Prompt-Methode.

---

## Vor dem Einsatz im eigenen Projekt

Die drei Prompts sind an fiktivem Material formuliert. Für den Einsatz an echten Projektunterlagen gilt zuerst die Frage, ob diese Unterlagen in das verwendete System eingegeben werden dürfen. Der Mitschrieb enthält hier bewusst Rollen statt Namen; in einem echten Mitschrieb stehen Namen, und damit ändert sich die Ausgangslage.
