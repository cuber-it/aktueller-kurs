# Tag 5 – Vererbung und Polymorphie (Ausblick)


class Tier:
    def __init__(self, name):
        self.name = name

    def laut(self):
        return '?'


class Hund(Tier):
    def laut(self):
        return 'Wuff'


class Katze(Tier):
    def laut(self):
        return 'Miau'


for tier in [Hund('Rex'), Katze('Minka')]:
    print(tier.name, tier.laut())
