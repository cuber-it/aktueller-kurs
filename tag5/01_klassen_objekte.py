# Tag 5 – Klassen und Objekte
# Dieselben Daten zuerst als Dictionary, dann als Objekt.


def geburtstag(hund):
    hund['alter'] += 1


rex = {'name': 'Rex', 'alter': 3}
geburtstag(rex)
print(rex)


class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

    def geburtstag(self):
        self.alter += 1


rex = Hund('Rex', 3)
bella = Hund('Bella', 5)
rex.geburtstag()
print(rex.name, rex.alter)
print(bella.name, bella.alter)
print(isinstance(rex, Hund))
