# Tag 5 – Lesbare Objektausgabe


class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

    def __str__(self):
        return f'{self.name} ({self.alter} Jahre)'

    def __repr__(self):
        return f'Hund({self.name!r}, {self.alter!r})'


rex = Hund('Rex', 3)
print(rex)        # Rex (3 Jahre)
print(repr(rex))  # Hund('Rex', 3)
print([rex])      # [Hund('Rex', 3)]
