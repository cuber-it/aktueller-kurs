class Adresse:
    def __init__(self) -> None:
        self.name: str | None = None
        self.vorname: str | None = None
        self.plz: str | None = None
        self.ort: str | None = None
        self.land: str = "D"
        self.strasse: str | None = None
        self.haus_nr: str | None = None

adr = Adresse()
adr.name = "Watz"
adr.vorname = "Willi"
adr.haus_nr = "99a"
