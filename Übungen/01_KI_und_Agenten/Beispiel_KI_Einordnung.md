# Beispiel · Vier Wünsche eingeordnet

Ein kleineres Projekt, vollständig durchgearbeitet.

---

## Die Ausgangslage

Eine Kreisverwaltung führt ein digitales Anmeldeverfahren für Fortbildungen ein. Das Projekt läuft seit drei Monaten. In der Teamrunde wurden vier Wünsche geäußert:

| # | Wunsch |
|---|---|
| 1 | „Aus den Notizen der Abstimmung ein Protokoll machen." |
| 2 | „Sagen, welche Fachbereiche ihre Rückmeldung noch schulden." |
| 3 | „Die Anmeldemaske gegen unsere Barrierefreiheitsvorgaben prüfen." |
| 4 | „Monatlich eine Übersicht der offenen Punkte an die Amtsleitung schicken." |

Vorhanden sind: Projektauftrag, ein Anforderungsdokument, vier Protokolle, eine Aufgabenliste im Tabellenformat. Rückmeldungen der Fachbereiche kommen per E-Mail und werden nicht zentral erfasst.

---

## Schritt 1 · Das Ergebnis in einem Satz

Erster Versuch für Wunsch 1:

> „Ein Protokoll erstellen"

Das nennt ein Dokument, kein Ergebnis.

Zweiter Versuch:

> **„Aus den Notizen die getroffenen Entscheidungen, die vereinbarten Aufgaben mit Verantwortlichen und die offen gebliebenen Punkte herausziehen."**

Damit ist prüfbar, ob das Ergebnis trägt: Man kann gegen die Notizen halten, ob eine Entscheidung erfunden wurde.

## Schritt 2 · Woher kommt die Information?

| # | Benötigte Information | Woher | Stufe |
|---|---|---|---|
| 1 | die Notizen der Abstimmung | werden eingefügt | **Modell allein** |
| 2 | wer wann geantwortet hat | aus E-Mail-Postfächern, nicht erfasst | **existiert nicht in verwertbarer Form** |
| 3 | Maske und Vorgabenkatalog | Vorgaben liegen vor, die Maske ist ein Bildschirmentwurf | **Modell allein, mit Einschränkung** |
| 4 | Stand der Aufgabenliste, monatlich | aus der Ablage, wiederkehrend | **mehrstufiges Vorgehen** |

## Schritt 3 · Der Befund zu Wunsch 2

Die Frage „Wer schuldet noch eine Rückmeldung?" wirkt einfach. Sie setzt aber voraus, dass irgendwo steht, wer angefragt wurde und wer geantwortet hat.

**Prüfungen:**

| Frage | Antwort |
|---|---|
| Gibt es eine Liste der Angefragten? | in einem Protokoll, unvollständig |
| Ist erfasst, wer geantwortet hat? | nein, die Antworten liegen in Postfächern |
| Könnte ein Zugriff auf die Ablage das lösen? | nein, dort steht es nicht |

**Ergebnis:** Der Wunsch geht zurück. Nicht, weil KI ihn nicht könnte, sondern weil die Information im Projekt nicht existiert. Der Befund lautet: Es fehlt eine Rückmeldeliste. Das ist eine Projektaufgabe, keine KI-Aufgabe.

## Schritt 4 · Die Einschränkung bei Wunsch 3

Der Vorgabenkatalog liegt als Text vor, die Maske als Bildschirmentwurf. Ein Sprachmodell kann den Katalog auf den beschriebenen Aufbau anwenden — was am fertigen Bildschirm tatsächlich passiert, prüft es nicht.

**Formulierter Auftrag:** Den beschriebenen Aufbau der Maske gegen die Punkte des Katalogs stellen und je Punkt angeben: erfüllt, nicht erfüllt, aus der Beschreibung nicht beurteilbar.

**Prüfpunkt:** Jeder Punkt mit „erfüllt" muss eine Stelle in der Beschreibung nennen. Punkte ohne Belegstelle gelten als nicht beurteilbar.

## Schritt 5 · Die Übersicht

| Wunsch | Ergebnis | Information vorhanden | Stufe | Prüfpunkt |
|---|---|---|---|---|
| 1 Protokoll | Entscheidungen, Aufgaben, offene Punkte | ja | Modell allein | jede Entscheidung muss in den Notizen stehen |
| 2 Rückmeldungen | wer noch aussteht | **nein** | — | entfällt, Wunsch geht zurück |
| 3 Barrierefreiheit | Katalogpunkte mit Bewertung | teilweise | Modell allein | jede Bewertung nennt eine Belegstelle |
| 4 Monatsübersicht | Veränderungen gegenüber dem Vormonat | ja | mehrstufig | Vergleich gegen die Aufgabenliste des Vormonats |

## Schritt 6 · Der Test

Die Amtsleitung fragt: *„Können wir das nicht alles automatisch laufen lassen?"*

**Antwort anhand der Übersicht:** Wunsch 4 ist der einzige mit festem Takt und vollständiger Datenlage. Wunsch 1 fällt unregelmäßig an und braucht die Notizen, die jemand mitschreibt. Wunsch 2 hat keine Datengrundlage. Wunsch 3 fällt einmalig an.

**Ein Wunsch von vieren.** Das ist die Antwort, und sie ist begründet.

---

## Was dieses Beispiel zeigt

**Der erste Ergebnissatz war falsch.** „Ein Protokoll erstellen" klingt nach einem Auftrag, benennt aber nur ein Dokument.

**Einer von vier Wünschen scheiterte an der Datenlage.** Das ist ein typisches Verhältnis, und es ist der nützlichste Befund der ganzen Übung: Aus dem KI-Wunsch wurde die Erkenntnis, dass eine Rückmeldeliste fehlt.

**Die Stufe hängt nicht am Aufwand.** Wunsch 3 ist die inhaltlich anspruchsvollste Aufgabe und kommt trotzdem mit eingefügtem Text aus.

**Der Prüfpunkt ist jedes Mal derselbe Gedanke.** Jede Aussage muss auf etwas zeigen können, das im Material steht.

---

## Zum Vergleich: ein Prüfpunkt, der nicht trägt

> „Das Ergebnis wird vor dem Versand noch einmal durchgesehen."

**Warum das nicht funktioniert:** Durchsehen findet, was auffällt. Eine erfundene Prozentzahl fällt nicht auf, weil sie plausibel aussieht. Ein Prüfpunkt muss sagen, **wogegen** geprüft wird — gegen die Notizen, gegen die Aufgabenliste des Vormonats, gegen eine Belegstelle im Katalog.
