class KontoGetSet:
    def __init__(self, stand):
        self._stand = stand

    def get_stand(self):
        return self._stand

    def set_stand(self, wert):
        if wert < 0:
            raise ValueError("Stand darf nicht negativ sein")
        self._stand = wert


class KontoProperty:
    def __init__(self, stand):
        self.stand = stand  # läuft schon durch den Setter

    @property
    def stand(self):
        return self._stand

    @stand.setter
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
