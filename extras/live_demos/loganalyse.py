"""Regex, Dictionaries, Counter und Fehlerbehandlung."""
import re
from collections import Counter
from datetime import datetime

LOG = """2026-12-15 09:00:01 INFO api gestartet
2026-12-15 09:01:07 ERROR db timeout
2026-12-15 09:02:11 WARNING api langsam
2026-12-15 09:03:15 ERROR db timeout
2026-12-15 09:04:17 ERROR api ungueltige Antwort
defekte Zeile"""
MUSTER = re.compile(
    r"(?P<zeit>[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}) "
    r"(?P<stufe>INFO|WARNING|ERROR) (?P<dienst>\w+) (?P<text>.+)"
)


def analysiere(text):
    fehler = Counter()
    verworfen = []
    for zeile in text.splitlines():
        treffer = MUSTER.fullmatch(zeile)
        if treffer is None:
            verworfen.append(zeile)
            continue
        daten = treffer.groupdict()
        try:
            datetime.fromisoformat(daten["zeit"])
        except ValueError:
            verworfen.append(zeile)
            continue
        if daten["stufe"] == "ERROR":
            fehler[daten["dienst"]] += 1
    return fehler, verworfen


if __name__ == "__main__":
    fehler, verworfen = analysiere(LOG)
    for dienst, anzahl in fehler.most_common():
        print(f"{dienst:12} {anzahl} Fehler")
    print("Nicht lesbare Zeilen:", verworfen)
