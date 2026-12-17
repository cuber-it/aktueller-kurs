# Tag 5 – Zustandsregeln mit Methoden ausdrücken


class Hund:
    def __init__(self, name, alter):
        if alter < 0:
            raise ValueError('Alter darf nicht negativ sein.')
        self.name = name
        self._alter = alter

    def geburtstag(self):
        self._alter += 1

    def alter(self):
        return self._alter


rex = Hund('Rex', 3)
rex.geburtstag()
print(rex.alter())
# _alter ist intern vorgesehen, aber technisch weiterhin zugänglich.
