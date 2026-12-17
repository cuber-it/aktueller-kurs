# Tag 5 – Gemeinsame und individuelle Attribute (Vertiefung)


class Hund:
    beine = 4

    def __init__(self, name):
        self.name = name
        self.tricks = []


rex = Hund('Rex')
bella = Hund('Bella')
rex.tricks.append('Sitz')
print(rex.beine, bella.beine)
print(rex.tricks, bella.tricks)
rex.beine = 3  # verdeckt das Klassenattribut für diese Instanz
print(rex.beine, bella.beine, Hund.beine)


class FehlerhafterHund:
    tricks = []  # gemeinsame Liste statt eigener Liste je Instanz


hund1 = FehlerhafterHund()
hund2 = FehlerhafterHund()
hund1.tricks.append('Platz')
print(hund2.tricks)  # ['Platz']
