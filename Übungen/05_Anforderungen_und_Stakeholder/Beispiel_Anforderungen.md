# Beispiel · Ein Absatz, sechs Einträge

Ein kleinerer Vorgang, vollständig durchgearbeitet.

---

## Die Ausgangslage

Eine Gemeinde führt ein Online-Formular für Hundeanmeldungen ein. Aus dem Ordnungsamt kommt ein Absatz:

> „Die Anmeldung soll unkompliziert sein. Wir gehen davon aus, dass die Steuerberechnung wie bisher bei uns bleibt. Der Nachweis über die Haftpflichtversicherung muss hochgeladen werden können, das ist uns wichtig. Eine automatische Erinnerung an die jährliche Abgabe wäre schön. Wie wir mit Halterwechseln umgehen, müssen wir noch besprechen. Bei uns kommen im Frühjahr besonders viele Anmeldungen."

---

## Schritt 1 · Die sechs Aussagen einzeln

| # | Aussage | Typ |
|---|---|---|
| 1 | Anmeldung soll unkompliziert sein | **Wunsch**, unbestimmt |
| 2 | Steuerberechnung bleibt wie bisher beim Amt | **Annahme** |
| 3 | Versicherungsnachweis muss hochgeladen werden können | **Anforderung** |
| 4 | automatische Erinnerung an die Jahresabgabe | **Wunsch** |
| 5 | Umgang mit Halterwechseln | **Klärungspunkt** |
| 6 | im Frühjahr viele Anmeldungen | **Feststellung** |

**Eine Anforderung von sechs Aussagen.** Der Absatz wirkt beim Lesen wie eine Anforderungsliste.

## Schritt 2 · Was ein unvorsichtiges Vorgehen daraus macht

| # | daraus wird | Fehler |
|---|---|---|
| 1 | „Das Formular muss in maximal drei Schritten ausfüllbar sein" | Wert erfunden |
| 2 | „Die Steuerberechnung verbleibt im Fachverfahren" | Annahme zur Anforderung |
| 4 | „Das System muss automatische Erinnerungen versenden" | Wunsch zur Muss-Anforderung |
| 5 | „Halterwechsel sind über das Portal abzubilden" | Klärungspunkt entschieden |
| 6 | „Das System muss Lastspitzen im Frühjahr bewältigen" | Feststellung zur Anforderung, ohne Zahl |

**Aus einer Anforderung werden sechs.** Alle sechs klingen vernünftig. Fünf davon hat niemand gefordert.

## Schritt 3 · Der Unterschied bei Eintrag 6

Die Feststellung „im Frühjahr viele Anmeldungen" ist wertvoll — sie ist Kontext für die spätere Lastbetrachtung. Sie ist nur keine Anforderung, solange niemand gesagt hat, was das System dann leisten soll.

**Richtige Behandlung:** als Feststellung führen, mit der Klärungsfrage: Wie viele Anmeldungen fallen im Frühjahr an, und in welchem Zeitraum?

**Die Frage enthält keinen Wert.** Sie fragt nach einer Zahl, die das Amt kennt und das Projekt nicht.

## Schritt 4 · Die Annahme

„Wir gehen davon aus, dass die Steuerberechnung bei uns bleibt" ist eine Aussage über das Projekt, nicht über das System.

**Warum sie trotzdem wichtig ist:** Wenn die Annahme falsch ist, ändert sich die Zuarbeit des Amtes grundlegend. Sie gehört erfasst und bestätigt — als Annahme, nicht als Anforderung.

**Der Unterschied in der Behandlung:** Eine Anforderung wird umgesetzt. Eine Annahme wird bestätigt oder widerlegt, und im zweiten Fall entsteht Klärungsbedarf.

## Schritt 5 · Die Ergebnisliste

| # | Eintrag | Typ | Fundstelle | Klärungsfrage |
|---|---|---|---|---|
| 1 | unkomplizierte Anmeldung | Wunsch | Satz 1 | Woran wird „unkompliziert" gemessen? |
| 2 | Steuerberechnung beim Amt | Annahme | Satz 2 | Trifft die Annahme zu? |
| 3 | Upload Versicherungsnachweis | **Anforderung** | Satz 3 | Welche Dateiformate, welche Größe? |
| 4 | Erinnerung Jahresabgabe | Wunsch | Satz 4 | Soll das in den ersten Release? |
| 5 | Halterwechsel | Klärungspunkt | Satz 5 | Wann wird das besprochen? |
| 6 | Frühjahrsspitze | Feststellung | Satz 6 | Wie viele Anmeldungen, in welchem Zeitraum? |

---

## Was dieses Beispiel zeigt

**Eine von sechs Aussagen war eine Anforderung.** Das Verhältnis ist typisch für Zuarbeiten in Fließtext.

**Die fünf anderen sind nicht wertlos.** Sie sind Kontext, Klärungsbedarf und Priorisierungsmaterial — solange sie als das geführt werden, was sie sind.

**Jeder Eintrag hat eine Klärungsfrage und keinen Wert.** Auch bei der echten Anforderung: Dateiformate stehen nicht im Text.

**Die Liste ist so lang wie der Absatz Sätze hat.** Wird sie länger, wurde ergänzt.

---

## Zum Vergleich: eine Erfassung, die nicht trägt

> „A-01: Das Formular muss in maximal drei Schritten ausfüllbar sein.
> A-02: Die Steuerberechnung verbleibt im Fachverfahren des Ordnungsamts.
> A-03: Ein Upload für Versicherungsnachweise ist bereitzustellen.
> A-04: Das System versendet jährliche Erinnerungen.
> A-05: Halterwechsel sind über das Portal abzubilden.
> A-06: Das System muss saisonale Lastspitzen bewältigen."

**Warum das nicht funktioniert:** Sechs nummerierte Muss-Anforderungen, die in eine Abstimmung gehen und dort als Forderung des Ordnungsamts gelten. Fünf davon hat das Amt nicht gefordert. Der Widerspruch fällt erst auf, wenn jemand die Liste gegen den ursprünglichen Absatz hält — und das tut nach der Nummerierung niemand mehr.
