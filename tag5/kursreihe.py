"""OOP-Fassade für die vorhandenen Kursdatenfunktionen aus Tag 4."""
from pathlib import Path
from tag4 import data_source


class Kursreihe:
    def __init__(self, daten):
        self._daten = sorted((dict(tag) for tag in daten), key=lambda tag: tag['date'])

    def __len__(self):
        return len(self._daten)

    def __getitem__(self, index):
        if isinstance(index, slice):
            return [dict(tag) for tag in self._daten[index]]
        return dict(self._daten[index])

    def __str__(self):
        return f'Kursreihe mit {len(self)} Handelstagen'

    def mittel(self):
        return data_source.mittel(self._daten)

    def gesamtrendite(self):
        return data_source.gesamtrendite(self._daten)

    def sma(self, fenster):
        return data_source.sma(self._daten, fenster)


if __name__ == '__main__':
    pfad = Path(__file__).resolve().parents[1] / 'materialien' / 'HistoricalQuotes.csv'
    daten = data_source.load_csv(pfad)
    reihe = Kursreihe(daten)
    print(reihe)
    print(reihe[0])
    print(f'Mittelwert: {reihe.mittel():.2f}')
    print(f'Gesamtrendite: {reihe.gesamtrendite():.2f} %')
    print(reihe.sma(5)[-3:])
