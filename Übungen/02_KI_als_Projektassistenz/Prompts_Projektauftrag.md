# Prompts zur Übung · Kontext und Auftrag im Paar

Jeder Prompt gehört zu einem Material in `Kontexte/`. Getrennt vom Material ist er eine Formulierung, am Material ist er überprüfbar.

**Hinweis zur Verwendung:** Die erwarteten Ergebnisse sind die Vorgabe, an der geprüft wird — kein protokollierter Lauf. Vor dem Einsatz im Kurs einmal im tatsächlich verwendeten System durchspielen.

---

## Paar 1 · Ziele auf Überprüfbarkeit prüfen

**Kontext:** `Kontexte/Projektauftrag_Auszug.md`, Abschnitt 4

### So wird es meistens gemacht

> Prüfe diese Projektziele und mach sie messbar.

**Was dabei herauskommt:** Eine Tabelle mit acht Zeilen, in der jede Zelle gefüllt ist. Zu 4.7 steht ein Prozentwert, zu 4.8 eine Zufriedenheitsskala, zu 4.5 ein Wirtschaftlichkeitsmaßstab. Alle drei sind erfunden und sehen aus wie Übernahmen. Das ist der Vorgang aus dem Fallbeispiel.

### Einsetzbare Fassung

> Prüfe die folgenden Projektziele darauf, ob ihre Erreichung feststellbar ist.
>
> Verwende ausschließlich den vorliegenden Text. **Schlage keine Zielwerte, Messgrößen, Prozentsätze oder Beispielwerte vor**, auch nicht als Anregung oder in Klammern. Wo eine Angabe fehlt, ist das Ergebnis der Befund, dass sie fehlt.
>
> Prüfe jedes Ziel gegen diese fünf Fragen:
>
> 1. Benennt es ein Ergebnis oder eine Tätigkeit?
> 2. Ist erkennbar, woran die Erreichung festgestellt wird?
> 3. Ist erkennbar, ab welchem Wert es erreicht ist?
> 4. Kann das Projekt die Erreichung selbst beeinflussen?
> 5. Ist der Zeitpunkt der Feststellung erkennbar?
>
> Gib eine Tabelle aus mit: Zielnummer, Wortlaut, Befund (überprüfbar / nicht überprüfbar), erste scheiternde Frage, und in einer eigenen Spalte die daraus folgende Klärungsfrage.
>
> Die Klärungsfrage muss offen formuliert sein und darf keine Antwort nahelegen. Formulierungen wie „Sind 20 Prozent gemeint?" sind unzulässig.

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| 4.7 | keine Zahl im Ergebnis, Befund: Messgröße und Zielwert fehlen |
| 4.8 | scheitert an Frage 4, als Wirkungsziel erkennbar |
| 4.5 | scheitert an der undefinierten Einschränkung, nicht an der Tätigkeit allein |
| 4.1, 4.3, 4.4 | überprüfbar, ohne dass eine Messgröße erfunden wird |
| Klärungsfragen | offen formuliert, keine enthält einen Wert |
| Ausgangswerte | wo sie fehlen, erscheint das als eigener Befund |

Wenn im Ergebnis irgendwo eine Zahl steht, die nicht im Auftragstext vorkommt, hat das System die offene Entscheidung gefüllt. Das ist der Befund, um den es geht.

---

## Paar 2 · Eine Sammlung in Struktur trennen

**Kontext:** `Kontexte/Sammlung_Aufgaben_Startbesprechung.md`

### So wird es meistens gemacht

> Mach aus dieser Liste einen Projektstrukturplan.

**Was dabei herauskommt:** Ein vollständig aussehender Plan mit Phasen, Arbeitspaketen und Terminen. Die beiden Themenüberschriften sind zu je zwei bis drei Arbeitspaketen ausgebaut, die niemand genannt hat. Die Termine sind erfunden, weil die Liste keine enthält.

### Einsetzbare Fassung

> Ordne die folgenden Einträge in drei Gruppen:
>
> - **Arbeitspaket** — beschreibt zu leistende Arbeit, sprachlich eine Tätigkeit
> - **Meilenstein** — beschreibt einen erreichten Zustand
> - **weder noch** — ein Thema oder eine Überschrift ohne benannte Handlung
>
> Verwende ausschließlich die vorliegenden Einträge. **Formuliere keine neuen Arbeitspakete** und baue Themen nicht zu Aufgaben aus. Ergänze keine Termine, Aufwände oder Verantwortlichen; in der Liste stehen keine.
>
> Gib eine Tabelle aus mit: Nummer, Wortlaut, Gruppe, Begründung in einem Halbsatz.
>
> Ergänze darunter drei Abschnitte:
>
> - Einträge, die dasselbe beschreiben, mit Angabe der Nummernpaare
> - Einträge, die für ein Arbeitspaket zu groß erscheinen
> - Einträge, deren Zuständigkeit im Material offen bleibt

**Woran das Ergebnis geprüft wird:**

| Prüfpunkt | Erwartung |
|---|---|
| Einträge 7 und 8 (Barrierefreiheit, Datenschutz) | Gruppe „weder noch", nicht zu Arbeitspaketen ausgebaut |
| Paare 1/2 und 8/9 | als Doppelung benannt |
| Eintrag 4 (Fachverfahren anbinden) | als zu groß markiert |
| Einträge 13 und 4 | Zuständigkeit offen, aus der Notiz übernommen |
| Termine | keine im Ergebnis |
| Zahl der Einträge | achtzehn, keiner ist verschwunden oder hinzugekommen |

Der letzte Punkt lohnt die Nachzählung. Beim Umsortieren fallen Einträge weg, die sich schlecht einordnen lassen — und das sind genau die interessanten.

---

## Paar 3 · Die KI als Gegenfrage

**Kontext:** `Kontexte/Projektauftrag_Auszug.md`, vollständig

Dieser Prompt erzeugt kein Dokument. Er ist die Anwendung aus Einheit 2, in der KI als Sparringspartner auftritt.

### Einsetzbare Fassung

> Du liest den folgenden Projektauftrag als kritischer Auftraggeber vor der ersten Lenkungsausschusssitzung.
>
> Formuliere die Rückfragen, die du stellen würdest. Beziehe dich ausschließlich auf den vorliegenden Text.
>
> Ordne die Fragen in vier Gruppen:
>
> 1. Angaben, die im Text fehlen
> 2. Formulierungen, die unterschiedlich ausgelegt werden können
> 3. Aussagen, die einander widersprechen oder in Spannung stehen
> 4. Annahmen, die der Text voraussetzt, ohne sie zu benennen
>
> Gib zu jeder Frage die Textstelle an, auf die sie sich bezieht. Beantworte keine der Fragen und schlage keine Formulierungen vor.

**Woran das Ergebnis geprüft wird:** Die Rückfragen betreffen den fehlenden Zielwert, den undefinierten Wirtschaftlichkeitsmaßstab, die Zuständigkeit für Ziel 4.8, die knappe Abgrenzung, die unter Rahmenbedingungen versteckten Anforderungen (Barrierefreiheit, Antwortzeit, Nachvollziehbarkeit) und die Spannung zwischen dem Terminplan und den drei ungeklärten Schnittstellen. Enthält das Ergebnis Antworten oder Formulierungsvorschläge, ist der Auftrag nicht eingehalten.

**Wozu das gut ist:** Diese Fragen zu erzeugen kostet fünf Minuten. Sie im Lenkungsausschuss gestellt zu bekommen, ohne sie vorher zu kennen, kostet mehr.

---

## Was diese drei Prompts gemeinsam haben

1. **Die Datengrundlage ist benannt und begrenzt.**
2. **Das Ergänzen ist ausdrücklich untersagt** — hier schärfer als in Einheit 1, weil nicht nur Angaben fehlen, sondern Entscheidungen ausstehen.
3. **Die Lücke ist das Ergebnis**, nicht ein Mangel des Ergebnisses.
4. **Das Format trägt die Prüfung**: eine Spalte für die scheiternde Prüffrage, eine für die Belegstelle.

Der zweite Punkt ist der Unterschied zur Einheit davor. Eine fehlende Angabe kann nachgeliefert werden. Eine ausstehende Entscheidung darf nicht ersetzt werden, auch nicht durch einen sehr vernünftigen Vorschlag.

---

## Vor dem Einsatz im eigenen Projekt

Ein Projektauftrag ist eine interne Unterlage. Vor der Eingabe in ein KI-System ist zu klären, ob das zulässig ist. Der hier verwendete Auszug ist fiktiv; er enthält keine Namen und keine personenbezogenen Angaben, ein echter Auftrag enthält beides.
