# Lösungsvorschlag · Vom Einzelversuch zum Arbeitsablauf

Eine mögliche Bearbeitung. Abweichungen sind zulässig, solange die Begründung trägt.

---

## 1 · Die fünf Vorfälle (Aufgabe 1)

| Vorfall | Einheit | Fehlerart |
|---|---|---|
| Kostenaussage ohne Grundlage | 1 | erfundene Angabe |
| Zielwert aus KI-Tabelle wird Vorgabe | 2 | Vorschlag ersetzt Entscheidung |
| vierzehn geschätzte Dauern | 3 | Rechnen ohne Grundlage |
| zugeschriebene Haltungen in der Stakeholderübersicht | 5 | Zuschreibung über Personen |
| Ampelbewertung ohne Regel | 7 | Bewertung ohne Maßstab |

**Das Gemeinsame:** In allen fünf Fällen ging ein Ergebnis in die Verwendung, ohne dass jemand gegen etwas geprüft hätte. Es gab jeweils eine Durchsicht — und eine Durchsicht findet nur, was auffällt. Keine der fünf Angaben fiel auf, weil alle plausibel waren.

**Zusatzbefund:** Keiner der fünf Fälle beruht auf einem schlechten Prompt allein. In vier Fällen hätte ein Prüfschritt mit Kriterium den Fehler gefunden.

---

## 2 · Die Nichtnutzung (Aufgabe 2)

**Was daraus folgt:** Eine Freigabe existiert, ist aber nicht bekannt. Die Teilprojektleitung Technik arbeitet ohne ein Werkzeug, das ihr zusteht.

**Einzelfall oder Befund:** Befund. Wo die Regelung nicht kommuniziert ist, entstehen zwei Gruppen — die eine nutzt ohne Regeln, die andere nutzt nicht. Beides ist ungesteuert.

**Was zu tun wäre:** Die vorhandene Freigabe bekanntmachen und um die fehlende Regelung zu den Unterlagen ergänzen. Das ist eine Aufgabe der Projektleitung, kein Schulungsthema.

---

## 3 · Die sechs Schritte (Aufgabe 3)

| Schritt | KI-gestützt? | Begründung |
|---|---|---|
| 1 Zuarbeiten eingehen | nein | organisatorisch |
| 2 Zusammenführen | **ja** | Aufbereitung vorhandener Angaben |
| 3 Vergleich mit Vorbericht | **ja** | Aufbereitung, und der Schritt, der entfällt |
| 4 Verdichten und formulieren | **teilweise** | Aufbereitung mit Bewertungsanteil — welche Information wesentlich ist, ist eine Entscheidung |
| 5 Durchsicht | **nein** | Prüfschritt, gehört zum Menschen |
| 6 Versand | nein | Freigabe und Verantwortung |

**Zu Schritt 4:** Der Entwurf kann erzeugt werden. Die Auswahl dessen, was in den Bericht gehört, bleibt beim Menschen — das ist die Stelle, an der im Fallbeispiel der fremde Absatz durchging.

---

## 4 · Der entfallende Schritt (Aufgabe 4)

**Was folgt:** Schritt 3 gehört nicht als eigener Schritt geführt, sondern in Schritt 2 hineingezogen. Wenn das Zusammenführen den Vorbericht ohnehin einbezieht, entfällt die Möglichkeit, den Vergleich unter Zeitdruck wegzulassen.

**Das ist die allgemeine Regel:** Ein Schritt, der regelmäßig entfällt, wird nicht durch Ermahnung gerettet, sondern durch Einbau in einen Schritt, der nicht entfallen kann.

**Gegenprobe:** Das Ergebnis von Schritt 2 enthält dann eine Spalte „Veränderung gegenüber Vorwoche". Fehlt sie, ist der Schritt nicht gelaufen — das ist prüfbar.

---

## 5 · Die Arbeitsaufträge (Aufgabe 5)

**Schritt 2 und 3 zusammen:** die Fassung aus `07_Controlling_und_Qualitaet/Prompts_Controlling.md`, Paar 1, angepasst auf die Zuarbeiten statt auf Berichtsstände. Sie enthält bereits die Frage nach unveränderten Formulierungen.

**Schritt 4:** die Fassung aus `04_Kommunikation_und_Dokumentation/Prompts_Kommunikation.md`, Paar 2, ergänzt um die Quellenpflicht aus `01_KI_und_Agenten/Prompts_KI_Einordnung.md`, Paar 2.

**Schritt 5:** die Fassung aus `07_Controlling_und_Qualitaet/Prompts_Controlling.md`, Paar 2, mit den sieben Kriterien des Projekthandbuchs.

**Der Ertrag der acht Einheiten liegt hier:** Für jeden Schritt existiert bereits ein erprobter Auftrag. Neu ist nur ihre Verkettung.

---

## 6 · Die Prüfschritte (Aufgabe 6)

| Schritt | Wogegen | Durch wen | Woran ein Fehler auffiele |
|---|---|---|---|
| 2/3 Zusammenführen und Vergleich | gegen die vier Zuarbeiten | Controlling, getrennter Arbeitsgang | weniger als vier Zuarbeiten vertreten; fehlende Spalte „Veränderung" |
| 4 Entwurf | gegen das Ergebnis aus 2/3 | Controlling | eine Aussage ohne Quellenangabe |
| 5 Prüfung | gegen die sieben Kriterien | Projektleitung | mehr oder weniger als sieben Befundzeilen |

**Kontrolltiefe nach Raster 2:** Der Bericht geht an ein Gremium — Stufe drei. Prüfung gegen Kriterien und Freigabe durch Verantwortliche sind erforderlich, eine Durchsicht genügt nicht.

**Der wichtigste Punkt:** Die Prüfung ist ein getrennter Arbeitsgang. Wer während des Formulierens prüft, liest die eigene Formulierung wohlwollend.

---

## 7 · Vorbereitung der Eingabe (Aufgabe 7)

| Angabe | Behandlung | Begründung |
|---|---|---|
| Namen von Verantwortlichen | durch Rolle ersetzen | für die Aufbereitung nicht nötig |
| Angaben zu Personalengpässen | entfernen, durch „Personalsituation" ersetzen | Angaben über die Arbeitssituation Dritter |
| Behördennamen | belassen | für den Bericht erforderlich |
| Termine und Sachstände | belassen | Gegenstand des Berichts |

**Was verlorengeht:** Die Zuordnung offener Punkte zu Personen muss beim Zusammenfügen von Hand ergänzt werden. Das kostet etwa fünf Minuten je Bericht.

**Warum es sich lohnt:** Die Ersetzung erledigt die heikelste Kategorie, bevor die Zulässigkeitsfrage überhaupt gestellt werden muss.

---

## 8 · Die Zulässigkeitsklärung (Aufgabe 8)

**Was fehlt:** eine Regelung, welche Kategorien von Projektunterlagen in das freigegebene System eingegeben werden dürfen.

**Wer sie herbeiführt:** die Projektleitung, mit den Zuständigen für Datenschutz und Informationssicherheit — beide sind im Projekt ohnehin beteiligt.

**Die Frage:**

> Für die wöchentliche Statusberichtserstellung würden folgende Kategorien in das freigegebene System eingegeben: Sachstände zu Arbeitspaketen, Termine, Behördenbezeichnungen, Angaben zu offenen Punkten. Namen und Angaben zur Personalsituation werden vorher ersetzt. Ist die Verarbeitung dieser Kategorien in diesem System zulässig, und gibt es Kategorien, die ausgeschlossen sind?

**Die Frage nennt, was eingegeben wird, und was bereits entfernt wurde.** Damit ist sie beantwortbar.

---

## 9 · Die Ablage (Aufgabe 9)

| Aufbewahrt wird | Warum |
|---|---|
| die vier Zuarbeiten in der eingegangenen Fassung | Grundlage jeder Rückfrage |
| der verwendete Arbeitsauftrag | Nachvollziehbarkeit der Entstehung |
| das erzeugte Ergebnis vor der Überarbeitung | zeigt, was das System geliefert hat |
| der Prüfbefund gegen die sieben Kriterien | Nachweis der Prüfung |
| Vermerk: wer geprüft, wer freigegeben | Verantwortung |

**Der Fall, für den es gemacht ist:** In drei Monaten fragt jemand, woher eine Zahl stammt. Ohne diese fünf Bestandteile ist die Frage nicht beantwortbar — genau das war beim Kostensatz aus Einheit 1 der Fall.

---

## 10 · Die Vorlage (Aufgabe 10 und 11)

Eine ausgearbeitete Vorlage steht als Muster in `Beispiel_Arbeitsablauf.md`. Für den Statusbericht ergibt sich sinngemäß dieselbe Struktur mit den oben bestimmten Inhalten.

**Zur Gegenprüfung (Aufgabe 11):** Die typischen Stellen, an denen eine lesende Person nachfragen muss:

- Wer führt den Prüfschritt durch, wenn das Controlling in Urlaub ist?
- Was geschieht, wenn eine Zuarbeit fehlt — wird gewartet oder als fehlend ausgewiesen?
- Wo wird abgelegt, und wie lange?
- Was ist zu tun, wenn die Prüfung einen Befund ergibt — zurück an das Teilprojekt oder im Bericht kennzeichnen?

**Alle vier Fragen betreffen den Ausnahmefall.** Vorlagen scheitern nicht am Regelfall.

---

## 11 · Teil B — die eigene Aufgabe (Aufgaben 12 bis 16)

Diese Aufgaben haben keine Musterlösung. Als Maßstab für die Bearbeitung:

| Prüfung | Woran erkennbar |
|---|---|
| Die Aufgabe ist wiederkehrend | sie hat einen Anlass, der sich wiederholt |
| Der Schritt ist Aufbereitung, keine Entscheidung | das Ergebnis ist eine Vorlage, keine Aussage |
| Der Auftrag hat die vier Bestandteile | Datengrundlage, fehlende Angaben, Beleg, Format |
| Der Prüfschritt nennt ein Wogegen | nicht „wird geprüft" |
| Die Fehlerwirkung bestimmt die Kontrolltiefe | nicht die Wichtigkeit des Themas |
| Die Zulässigkeit ist geklärt oder in Klärung | mit zuständiger Stelle und Termin |

**Die Frage aus Aufgabe 15 ist die schwierigste:** Woran würde ein Fehler auffallen, der niemandem beim Lesen auffällt? Wer sie nicht beantworten kann, hat noch keinen Prüfschritt, sondern eine Durchsicht.

---

## Diskussionsanschluss

Fünf Vorfälle, eine gemeinsame Ursache. Sechs Schritte, drei davon KI-gestützt, drei Prüfschritte mit einem Wogegen. Eine offene Zulässigkeitsfrage, für die die Frage jetzt formuliert ist.

Der Ertrag des Tages liegt nicht in den Prompts. Er liegt darin, dass für jeden von ihnen feststeht, woran das Ergebnis geprüft wird, und wer dafür einsteht.
