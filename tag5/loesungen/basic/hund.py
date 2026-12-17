class Hund:
    def __init__(self, name, alter):
        if alter < 0:
            raise ValueError("Alter darf nicht negativ sein.")
        self.name = name
        self.alter = alter
        self.tricks = []

    def geburtstag(self):
        self.alter += 1

    def trick_lernen(self, trick):
        if trick not in self.tricks:
            self.tricks.append(trick)

    def __str__(self):
        return f"{self.name} ({self.alter} Jahre)"


if __name__ == "__main__":
    rex = Hund("Rex", 3)
    bella = Hund("Bella", 5)
    rex.geburtstag()
    rex.trick_lernen("Sitz")
    rex.trick_lernen("Sitz")
    print(rex, rex.tricks)
    print(bella, bella.tricks)
