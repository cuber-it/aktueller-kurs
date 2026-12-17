"""Ein Sparautomat, der seinen Bestand als einzelne Geldscheine verwaltet."""

import random


class Geldautomat:
    STUECKELUNG = (50, 20, 10, 5)

    def __init__(self):
        self.scheine = {wert: 0 for wert in self.STUECKELUNG}
        rest = 5000
        while rest:
            schein = random.choice([wert for wert in self.STUECKELUNG if wert <= rest])
            self.scheine[schein] += 1
            rest -= schein

    @property
    def bestand(self):
        return sum(wert * anzahl for wert, anzahl in self.scheine.items())

    def einzahlen(self, scheine):
        """Akzeptiert eine Liste wie [50, 20] oder den Text '50,20'."""
        if isinstance(scheine, str):
            try:
                scheine = [int(teil.strip()) for teil in scheine.split(",")]
            except ValueError:
                raise ValueError("Scheine bitte als Liste eingeben, z. B. 50,20,50,10.") from None
        else:
            scheine = list(scheine)

        if not scheine or any(type(wert) is not int or wert not in self.STUECKELUNG for wert in scheine):
            raise ValueError("Erlaubt sind ausschließlich 50-, 20-, 10- und 5-Euro-Scheine.")

        # Erst nach der vollständigen Prüfung den Bestand verändern.
        for wert in scheine:
            self.scheine[wert] += 1
        return sum(scheine)

    def auszahlen(self, betrag):
        """Gibt die ausgezahlten Scheine als Wörterbuch zurück."""
        if type(betrag) is not int or betrag <= 0 or betrag % 5:
            raise ValueError("Der Betrag muss positiv, ganzzahlig und durch 5 teilbar sein.")
        if betrag > self.bestand:
            raise ValueError("Der Bestand reicht für diese Auszahlung nicht aus.")

        def aufteilen(rest, index):
            if rest == 0:
                return {}
            if index == len(self.STUECKELUNG):
                return None
            wert = self.STUECKELUNG[index]
            maximum = min(rest // wert, self.scheine[wert])
            # Große Scheine bevorzugen; bei Bedarf kleinere Kombinationen prüfen.
            for anzahl in range(maximum, -1, -1):
                weitere = aufteilen(rest - anzahl * wert, index + 1)
                if weitere is not None:
                    if anzahl:
                        return {wert: anzahl, **weitere}
                    return weitere
            return None

        auszahlung = aufteilen(betrag, 0)
        if auszahlung is None:
            raise ValueError("Der Betrag kann mit den vorhandenen Scheinen nicht ausgezahlt werden.")

        for wert, anzahl in auszahlung.items():
            self.scheine[wert] -= anzahl
        return auszahlung

    def ausgabe_bestand(self):
        print("\nSchein      Anzahl       Summe")
        for wert in self.STUECKELUNG:
            anzahl = self.scheine[wert]
            print(f"{wert:>3} €      {anzahl:>5}      {wert * anzahl:>6} €")
        print(f"Gesamtbestand: {self.bestand} €")


def main():
    automat = Geldautomat()
    print("Sparautomat – Anfangsbestand: 5000 €")
    while True:
        try:
            aktion = input(
                "\n1: Einzahlen | 2: Auszahlen | 3: Ausgabe Bestand | 0: Beenden\nAuswahl: "
            ).strip().lower()
            if aktion in ("0", "beenden"):
                break
            if aktion in ("1", "einzahlen"):
                betrag = automat.einzahlen(input("Scheine (z. B. 50,20,50,10): "))
                print(f"Eingezahlt: {betrag} €")
            elif aktion in ("2", "auszahlen"):
                try:
                    betrag = int(input("Auszahlungsbetrag in Euro: "))
                except ValueError:
                    raise ValueError("Bitte einen ganzzahligen Eurobetrag eingeben.") from None
                scheine = automat.auszahlen(betrag)
                print(f"Ausgezahlt: {betrag} €")
                for wert, anzahl in scheine.items():
                    print(f"  {anzahl} × {wert} €")
            elif aktion in ("3", "ausgabe bestand"):
                automat.ausgabe_bestand()
            else:
                print("Bitte Einzahlen, Auszahlen, Ausgabe Bestand oder Beenden wählen.")
        except ValueError as fehler:
            print(f"Fehler: {fehler}")
        except (EOFError, KeyboardInterrupt):
            print("\nSparautomat beendet.")
            break


if __name__ == "__main__":
    main()
