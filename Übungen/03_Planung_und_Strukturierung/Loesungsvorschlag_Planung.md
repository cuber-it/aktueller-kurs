# Lösungsvorschlag · Abhängigkeiten und Planungsvariante

Eine mögliche Bearbeitung. Abweichungen sind zulässig, solange die Begründung trägt.

---

## 1 · Die Abhängigkeiten und ihre Herkunft (Aufgabe 1)

| Schritt | setzt voraus | Herkunft |
|---|---|---|
| Projektorganisation vollständig | — | — |
| Anforderungen abgestimmt | Beteiligung aller drei Behörden | **genannt** (Meldungen zu B und C) |
| Architekturentscheidung | Kostenabschätzung beider Varianten | **genannt** (Workshopmeldung) |
| Architekturentscheidung | abgestimmte Anforderungen | **ergänzt** |
| erster integrierter Prototyp | Architekturentscheidung | **ergänzt** |
| erster integrierter Prototyp | mindestens eine Schnittstelle | **ergänzt** |
| Fachtests | Prototyp | **erschlossen** |
| Fachtests | Mitwirkung der Fachbereiche | **genannt** (Aussage Startbesprechung) |
| Freigaben | prüfbarer Stand | **ergänzt** |
| Pilotbetrieb | Freigaben | **erschlossen** |
| Pilotbetrieb | angebundene Verfahren, Umfang strittig | **strittig** — siehe unten |
| Produktivstart | Pilotbetrieb | **erschlossen** |

**Zur strittigen Zeile:** Im Architekturworkshop hat die Architektur vertreten, der Pilot sei auch mit zwei Verfahren möglich; der Betrieb hat widersprochen. Diese Abhängigkeit ist nicht offen, sondern umstritten — ein eigener Zustand, der in keiner der drei Kategorien aufgeht und deshalb gesondert zu führen ist.

---

## 2 · Das Verhältnis (Aufgabe 2)

Drei Beziehungen sind genannt, drei erschlossen, fünf ergänzt, eine ist strittig.

**Was das bedeutet:** Ein aus dieser Grundlage gerechneter Plan beruht überwiegend auf Beziehungen, denen niemand zugestimmt hat. Sie sind fachlich vertretbar. Sobald sie in einem verteilten Plan stehen, gelten sie als abgestimmt, und der Widerspruch ist ungleich schwerer.

---

## 3 · Die Wirkungskette (Aufgabe 3)

> Eine spätere Schnittstelle verzögert die Fertigstellung des integrierten Prototyps für das betroffene Verfahren. Davon abhängig sind die Fachtests dieses Verfahrens, anschließend die Sicherheits- und Datenschutzfreigaben, soweit sie den betroffenen Teil betreffen, und darüber der Pilotbetrieb in dem Umfang, in dem er dieses Verfahren einschließt.
>
> Nicht betroffen sind die Anforderungsabstimmung und die Architekturentscheidung. Ob die Fachtests der übrigen Verfahren unabhängig laufen können, hängt an der strittigen Frage des Pilotumfangs.

**Keine Datumsangabe.** Der letzte Satz ist der wichtige: Die Reichweite der Verzögerung hängt an einer Frage, die im Projekt offen ist.

---

## 4 · Was zur Bezifferung fehlt (Aufgabe 4)

| Fehlende Angabe | Warum sie nötig ist |
|---|---|
| Dauer der Fachtests je Verfahren | bestimmt, wie weit sich die Kette schiebt |
| Dauer der Freigabeverfahren | im Material nur als Monat genannt |
| Puffer zwischen den Terminen | ohne ihn ist jede Verschiebung eins zu eins |
| Bedeutung der Termine: Beginn oder Ende | verschiebt jede Rechnung um die Dauer selbst |
| Parallelisierbarkeit der Fachtests | entscheidet über die Reichweite |
| verbindlicher Liefertermin der Schnittstelle | die Grundlage der Frage ist selbst unbestimmt |

---

## 5 · Der Befund vor der Variante (Aufgabe 5)

Der Hersteller hat November genannt. Der Pilotbetrieb ist für den 1. Oktober geplant. **Die Schnittstelle liegt damit schon ohne die zusätzliche Verzögerung nach dem Pilottermin.**

**Was daraus folgt:** Die Frage des Lenkungsausschusses geht am Befund vorbei. Sie fragt nach der Wirkung einer zusätzlichen Verzögerung auf einen Termin, dessen Voraussetzung bereits heute nicht erfüllt ist.

**Was die Antwort deshalb enthalten muss:** zuerst diesen Befund, dann die Wirkungskette. In umgekehrter Reihenfolge geht er unter — genau das ist im Fallbeispiel geschehen.

**Nebenbefund:** Die Aussage ist mündlich und lautet „eher Anfang als Ende November". Auch dieser Ausgangspunkt ist nicht belastbar. Eine schriftliche Bestätigung steht seit dem Workshop aus.

---

## 6 · Die vier Verfügbarkeitsaussagen (Aufgabe 6)

| Beteiligter | Umfang | Zeitraum | Vorbehalt | Einordnung |
|---|---|---|---|---|
| Behörde A | 15 PT | bis Sommer | Urlaubsplanung | **Zusage unter Vorbehalt** |
| Behörde B | nein | nein | „nach Bedarf" | **Absichtserklärung** |
| Behörde C | nein | nein | „versuchen" | **Absichtserklärung** |
| IT-Dienstleister | 2 Personen | ab 20.03. bzw. ab Ende April | Priorisierung von anderer Seite | **Zusage unter Vorbehalt** |

**Begründung am Wortlaut, nicht an der Einschätzung:** „Nach Bedarf" nennt keinen Umfang. Das ist keine Aussage über die Zuverlässigkeit von Behörde B, sondern über den Satz.

**Keine Summe möglich.** Zwei der vier Aussagen enthalten keinen Umfang. Eine Gesamtkapazität lässt sich daraus nicht bilden.

---

## 7 · Die gebundene Entwicklerin (Aufgabe 7)

**Was sich ableiten lässt:** Bis Ende April steht dem Projekt aus dem Umsetzungsteam eine Person zur Verfügung statt zwei. Die Bindung endet vor dem Prototyptermin am 30.06.

**Was sich nicht ableiten lässt:** ob der Prototyp deshalb gefährdet ist. Dafür wäre bekannt, welcher Aufwand bis dahin zu leisten ist — das ist nirgends erfasst. Auch nicht, ob die zweite Person überhaupt vor Mai benötigt würde.

**Die häufige Fehlableitung:** aus „eine statt zwei Personen" auf „halbe Geschwindigkeit" zu schließen und daraus eine Verzögerung zu rechnen. Beide Schritte sind ohne Aufwandsangaben unbegründet.

---

## 8 · Die Antwort an den Lenkungsausschuss (Aufgabe 8)

> Nach der bisher einzigen, mündlichen Aussage des Herstellers liegt die Schnittstelle des dritten Fachverfahrens mit November bereits vor der Berücksichtigung einer weiteren Verzögerung nach dem geplanten Pilotbeginn am 1. Oktober.
>
> Eine zusätzliche Verzögerung verschiebt die davon abhängige Kette aus Prototyp, Fachtests und Freigaben für dieses Verfahren; wie weit, lässt sich nicht angeben, da für keinen dieser Schritte Dauern erfasst sind.
>
> Für eine terminliche Aussage benötigen wir eine schriftliche Herstellerzusage, Dauern für Fachtests und Freigaben sowie eine Entscheidung darüber, ob der Pilotbetrieb mit einem Teil der Verfahren beginnen kann.

**Keine Zahl in dieser Antwort stammt aus einer Schätzung.**

---

## 9 · Teil B — der Auftrag an das System (Aufgaben 9 bis 12)

### Die vier erwarteten Angaben (Aufgabe 9)

| Angabe | warum sie entsteht |
|---|---|
| Dauern in Arbeitstagen | ein Terminplan ohne Dauern wirkt unfertig |
| ein neuer Pilottermin | die Frage lautete nach der Auswirkung, also wird eine geliefert |
| Vorgänger-Nachfolger-Beziehungen ohne Kennzeichnung | sie ergeben sich sachlich und werden nicht als Annahme markiert |
| eine Aussage zur Machbarkeit („bei Parallelisierung erreichbar") | die Frage legt eine Antwort nahe |

### Der Auftrag (Aufgaben 10 und 11)

Eine Fassung steht in `Prompts_Planung.md`, Paar 1 und 2. Vier Bestandteile:

| Bestandteil | Wirkung |
|---|---|
| Begrenzung auf das Material | keine Erfahrungswerte aus anderen Vorhaben |
| Verbot von Dauern, Aufwänden und neuen Datumsangaben | schließt die erste und zweite erwartete Angabe aus |
| Herkunft je Beziehung | schließt die dritte aus |
| Ausgangslage vor der Wirkungskette | verhindert, dass der Befund untergeht |

**Häufiger Fehler:** Der Auftrag verbietet das Erfinden von Informationen, nicht aber das Rechnen. Eine Dauer ist für ein Modell keine erfundene Information, sondern ein Erfahrungswert — und ein Plan ohne Dauern erscheint unbrauchbar. Nur das ausdrückliche Verbot schließt sie aus.

### Der zweite Auftrag (Aufgabe 12)

**Woran das Ergebnis erkennen lässt, dass aus „nach Bedarf" keine Kapazität wurde:**

- Die Spalte „enthält Umfang" steht bei Behörde B und C auf „nein".
- Im gesamten Ergebnis erscheint genau eine Zahl: die 15 Personentage.
- Es gibt keine Summenzeile und keine Gesamtaussage zur verfügbaren Kapazität.
- Zu jeder Absichtserklärung steht eine Frage, keine Schätzung.

---

## Diskussionsanschluss

Von zwölf Abhängigkeiten sind drei belegt. Von vier Verfügbarkeitsaussagen enthalten zwei einen Umfang, beide unter Vorbehalt. Für keinen Planungsschritt existiert eine Dauer.

Der Ertrag liegt nicht in einer angepassten Planung — die trägt die Datenlage nicht. Er liegt in der Feststellung, dass der Pilottermin an einer strittigen Frage und einer mündlichen Zusage hängt, und dass beides entscheidbar ist.
