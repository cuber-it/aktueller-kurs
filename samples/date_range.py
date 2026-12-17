from collections.abc import Iterator
from datetime import date, datetime, timedelta


def date_range(start: str, end: str, step: int = 1, fmt: str = "%Y/%m/%d") -> Iterator[date]:
    """Alle Tage von start bis end, end inklusive."""
    if step < 1:
        raise ValueError("step muss >= 1 sein")
    current = datetime.strptime(start, fmt).date()
    stop = datetime.strptime(end, fmt).date()
    delta = timedelta(days=step)
    while current <= stop:
        yield current
        current += delta


if __name__ == "__main__":
    days = list(date_range("2026/01/01", "2026/12/17"))
    print(len(days), days[0], days[-1])
