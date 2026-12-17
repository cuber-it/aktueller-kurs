import math


class Kreis:
    def __init__(self, radius):
        self.radius = radius

    def flaeche(self):
        return math.pi * self.radius ** 2

    def draw(self):
        print("Kreis")


class Rechteck:
    def __init__(self, breite, hoehe):
        self.breite = breite
        self.hoehe = hoehe

    def flaeche(self):
        return self.breite * self.hoehe

    def draw(self):
        print("Rechteck")


class Dreieck:
    def __init__(self, grundseite, hoehe):
        self.grundseite = grundseite
        self.hoehe = hoehe

    def flaeche(self):
        return self.grundseite * self.hoehe / 2

    def draw(self):
        print("Dreieck")

def gesamtflaeche(formen):
    return sum(form.flaeche() for form in formen)


if __name__ == "__main__":
    formen = [Kreis(1), Rechteck(2, 3), Dreieck(4, 5)]
    for form in formen:
        form.draw()
        print(round(form.flaeche(), 2))
    print("Gesamt:", round(gesamtflaeche(formen), 2))
