class KontoGetSet: # JAVA-Style setter und getter für Attributzugriff
    def __init__(self, stand):
        self._stand = stand

    def get_stand(self):
        return self._stand

    def set_stand(self, wert):
        if wert < 0:
            raise ValueError("Stand darf nicht negativ sein")
        self._stand = wert


class KontoProperty: # PYTHON-Style Ersatz für Getter und Setter
    def __init__(self, stand):
        self._stand = stand  # Mit self.stand = stand läuft auch das schon schon durch den Setter

    @property # read/get
    def stand(self):
        return self._stand

    @stand.setter # write/set
    def stand(self, wert):
        if wert < 0:
            raise ValueError("Stand darf nicht negativ sein")
        self._stand = wert


if __name__ == "__main__":
    a = KontoGetSet(100)
    a.set_stand(a.get_stand() + 50)
    print(a.get_stand())  # 150

    b = KontoProperty(100)
    b.stand += 50
    print(b.stand)  # 150
