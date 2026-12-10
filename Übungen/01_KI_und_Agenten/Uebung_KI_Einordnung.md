# Übung · KI-Wünsche einordnen

Sie bearbeiten die Sammlung aus der Projektbesprechung Woche 6 des Projekts **Serviceportal NRW 2027**.

---

## Material A · Die zehn Wünsche

| # | Wunsch aus der Besprechung |
|---|---|
| 1 | „Aus meinen Stichworten vom Architekturworkshop ein Ergebnisprotokoll machen." |
| 2 | „Sagen, wie weit Behörde C mit ihrem Anforderungskatalog ist." |
| 3 | „Die Anforderungen aller drei Behörden auf Widersprüche prüfen." |
| 4 | „Den Projektauftrag auf unklare Formulierungen durchsehen." |
| 5 | „Jeden Montag den Statusbericht für den Lenkungsausschuss erzeugen." |
| 6 | „Sagen, ob wir den Pilottermin halten." |
| 7 | „Die Grobplanung in eine Variante umbauen, bei der die Schnittstelle vier Wochen später kommt." |
| 8 | „Aus dem Protokoll der letzten Sitzung die offenen Aufgaben mit Verantwortlichen herausziehen." |
| 9 | „Eine Bürgerinformation zum künftigen Portal in einfacher Sprache schreiben." |
| 10 | „Melden, sobald in einem Protokoll ein neues Risiko auftaucht." |

## Material B · Was im Projekt tatsächlich vorliegt

| Unterlage | Stand |
|---|---|
| Projektauftrag | vollständig, Zielwert für die Bearbeitungszeit fehlt |
| Grobplanung | acht Termine, keine Aufwände, keine Ressourcenzuordnung |
| Anforderungen Behörde A | weitgehend geliefert |
| Anforderungen Behörde B | geliefert, zusätzliche Abstimmungswünsche offen |
| Anforderungen Behörde C | nicht geliefert |
| Protokolle | zwei, unterschiedlich ausführlich |
| Statusbericht | einer, Stand Woche 6 |
| Schnittstellenlage | zwei Verfahren dokumentiert, drei ungeklärt |
| Aufwands- und Kostenstand | keine aktualisierte Schätzung |

## Material C · Was an Systemen denkbar wäre

Ohne Bewertung der Zulässigkeit — nur, was das jeweilige System hätte:

| System | Verfügbar wäre |
|---|---|
| **S1** | ein allgemeiner Chatdienst, dem Sie Text in die Anfrage einfügen |
| **S2** | ein Dienst mit Lesezugriff auf die freigegebene Projektablage |
| **S3** | ein Dienst mit Zugriff auf die Ablage, der mehrere Schritte nacheinander ausführt und Ergebnisse ablegt |

## Material D · Was in der Besprechung vorgeführt wurde

Für Wunsch 5 wurde ein Statusbericht erzeugt. Der Auftrag an das System lautete:

> *„Erstelle aus diesen Zuarbeiten einen Statusbericht für den Lenkungsausschuss."*

Das Ergebnis enthielt den Satz: *„Die Kostenentwicklung liegt mit rund 8 Prozent unter Plan."*

Eine Kostenschätzung liegt im Projekt nicht vor.

## Material E · Die Unterlagen im Original

Im Ordner `Kontexte/` liegen zwei der Unterlagen, um die es geht:

| Datei | Inhalt |
|---|---|
| `Mitschrieb_Architekturworkshop.md` | der Rohmitschrieb aus Woche 5, Grundlage für die Wünsche 1 und 8 |
| `Zuarbeiten_Statusbericht_KW06.md` | die drei Zuarbeiten, aus denen der Bericht aus Material D entstand |

---

## Aufgabe

**1.** Formulieren Sie für die Wünsche 1, 3, 5 und 6 in **je einem Satz**, welches fachliche Ergebnis der Wunsch verlangt. Der Satz muss ein Ergebnis benennen, keine Tätigkeit.

**2.** Ordnen Sie alle zehn Wünsche einer Stufe zu: **Modell allein (S1)**, **Modell mit Zugriff (S2)** oder **mehrstufiges Vorgehen (S3)**. Verwenden Sie für jeden die Einordnungsfrage:

   > *Welche Information braucht die Antwort, und woher kommt sie?*

**3.** Prüfen Sie jeden Wunsch gegen Material B. Notieren Sie je Wunsch: Liegt die benötigte Information im Projekt vor — vollständig, teilweise oder gar nicht?

**4.** Benennen Sie die Wünsche, die mit der heutigen Informationslage **nicht** sinnvoll bearbeitbar sind, und begründen Sie das jeweils in einem Satz.

**5.** Wunsch 6 („Sagen, ob wir den Pilottermin halten") lässt sich formal beantworten. Was genau würde ein System hier liefern, und warum ist das etwas anderes als die gestellte Frage?

**6.** Zu Material D: Wie hätte der Satz zur Kostenentwicklung auffallen können, ohne dass jemand die Ablage durchsucht? Formulieren Sie einen Prüfpunkt, der bei jedem erzeugten Statusbericht anwendbar ist.

**7.** Tragen Sie Ihr Ergebnis zusammen:

   | Feld | Ihre Antwort |
   |---|---|
   | Wunsch | |
   | Erwartetes Ergebnis | (ein Satz) |
   | Benötigte Information | |
   | Liegt vor? | vollständig / teilweise / nein |
   | Stufe | S1 / S2 / S3 |
   | Prüfpunkt | woran ein falsches Ergebnis auffällt |
   | Prüfung durch | |
   | Klärungsbedarf | Vertraulichkeit, personenbezogene Daten, Freigabe |

**8.** Bei welchen der zehn Wünsche würden Sie vor der Bearbeitung eine Klärung zu Vertraulichkeit oder personenbezogenen Daten verlangen? Begründen Sie anhand dessen, was in die Anfrage hineingegeben würde.

---

## Teil B · Vom Wunsch zum Auftrag

Für diesen Teil brauchen Sie Material E.

**9.** Nehmen Sie den Auftrag aus Material D und den Mitschrieb aus `Kontexte/Mitschrieb_Architekturworkshop.md`. Lesen Sie den Mitschrieb durch und notieren Sie **vor** jeder weiteren Arbeit fünf Stellen, an denen eine glattgezogene Fassung falsch wäre — etwa weil etwas offen ist, widersprüchlich, unbestimmt oder nur mündlich zugesagt.

**10.** Formulieren Sie aus Wunsch 1 („aus meinen Stichworten ein Ergebnisprotokoll machen") einen Auftrag, der Ihre fünf Stellen sichtbar macht statt sie zu überspielen. Der Auftrag muss enthalten:

   - die Begrenzung auf das vorliegende Material
   - eine Vorschrift, was bei fehlenden Angaben geschieht
   - eine Form, in der ein Beleg je Aussage steht
   - eine ausdrückliche Behandlung offener und widersprüchlicher Punkte

**11.** Vergleichen Sie Ihren Auftrag mit dem Vorschlag in `Prompts_KI_Einordnung.md`, Paar 1. Welche Ihrer fünf Stellen deckt Ihr Auftrag ab, welche nicht?

**12.** Zu Material D: Formulieren Sie den Auftrag für den Statusbericht so um, dass der Satz zur Kostenentwicklung gar nicht erst entstehen kann. Prüfen Sie Ihre Fassung an `Kontexte/Zuarbeiten_Statusbericht_KW06.md` — steht dort etwas zu Kosten, und was müsste Ihr Auftrag daraus machen?

---

## Hinweise zur Bearbeitung

- Die Stufe ergibt sich aus der benötigten Information, nicht aus dem Aufwand. Ein Wunsch kann aufwendig und trotzdem S1 sein.
- „Das Ergebnis müsste geprüft werden" ist kein Prüfpunkt. Ein Prüfpunkt benennt, **woran** die Prüfung ansetzt.
- Bei mindestens einem Wunsch ist die richtige Antwort, ihn zurückzugeben. Das ist ein Ergebnis, kein Ausweichen.
- Teil B lässt sich auch ohne KI-System bearbeiten. Wer eines zur Hand hat, sollte beide Fassungen laufen lassen — die aus Material D und die eigene — und die Ergebnisse nebeneinanderlegen.
