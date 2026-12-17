# Tag 5 – Methoden: Abfrage und Zustandsänderung


class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

    def beschreibung(self):
        return f'{self.name} ist {self.alter} Jahre alt.'

    def geburtstag(self):
        self.alter += 1

    def rufen(self, wort):
        return f'{self.name}: {wort}'


rex = Hund('Rex', 3)
print(rex.beschreibung())
print(rex.geburtstag())  # None
print(rex.beschreibung())
print(rex.rufen('Wuff'))
