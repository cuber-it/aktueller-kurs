"""Variable Positions- und Schlüsselwortargumente."""

import decimal


def summe_ng(*werte):
    erg = 0
    for wert in werte:
        erg += wert
    return erg


print(summe_ng(1, 2))
print(summe_ng(1, 2, 3, 4))

# --------------------------------


def mach_was(**kwargs):
    for k, v in kwargs.items():
        print(k, v)
    print("Fertig")


mach_was()
mach_was(wert=1)
mach_was(wert=1, text="HUHU", betrag=12.34, konto=decimal.Decimal("12.3456"))
