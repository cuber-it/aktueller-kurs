class Rechteck:
    def __init__(self, breite, hoehe):
        if breite <= 0 or hoehe <= 0:
            raise ValueError("Seiten müssen positiv sein.")
        self.breite = breite
        self.hoehe = hoehe

    def flaeche(self):
        return self.breite * self.hoehe

    def umfang(self):
        return 2 * (self.breite + self.hoehe)

    def ist_quadrat(self):
        return self.breite == self.hoehe

    def __str__(self):
        return f"Rechteck {self.breite} × {self.hoehe}"


if __name__ == "__main__":
    r = Rechteck(4, 3)
    print(r, r.flaeche(), r.umfang(), r.ist_quadrat())
