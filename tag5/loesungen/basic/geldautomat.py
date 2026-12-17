class Geldautomat:

    def __init__(self, bestand: int):
        if bestand < 0:
            raise ValueError("Ungültiger Anfangsbestand")

        self._bestand = bestand

    def get_bestand(self) -> int:
        return self._bestand

    def einzahlen(self, betrag: int) -> None:
        if betrag <= 0:
            raise ValueError("Ungültiger Einzahlungsbetrag")

        self._bestand += betrag

    def auszahlen(self, betrag: int) -> dict:
        if betrag <= 0 or betrag % 5 != 0:
            raise ValueError("Ungültiger Auszahlungsbetrag")

        if betrag > self._bestand:
            raise ValueError("Nicht genügend Bargeld vorhanden")

        self._bestand -= betrag

        stueckelung = {}

        for schein in [50, 20, 10, 5]:
            anzahl, betrag = divmod(betrag, schein)

            if anzahl > 0:
                stueckelung[schein] = anzahl

        return stueckelung


if __name__ == "__main__":
    automat = Geldautomat(5000)

    print(f"Bestand: {automat.get_bestand()} Euro")

    try:
        automat.einzahlen(200)

        stueckelung = automat.auszahlen(185)

        for schein, anzahl in stueckelung.items():
            print(f"{anzahl} x {schein} Euro")

    except ValueError as fehler:
        print(fehler)

    print(f"Bestand: {automat.get_bestand()} Euro")
