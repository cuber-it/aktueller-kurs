# Tag 5 – Initialisierung und Instanzattribute


class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter
        self.tricks = []


rex = Hund('Rex', 3)
bella = Hund('Bella', 5)
rex.tricks.append('Sitz')
print(rex.tricks, bella.tricks)  # ['Sitz'] []

# Eine Zuweisung kopiert kein Objekt.
anderer_name = rex
anderer_name.alter = 4
print(rex.alter)  # 4
