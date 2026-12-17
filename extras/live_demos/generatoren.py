"""Listen und Generatoren: gleiche Berechnung, anderer Speicherbedarf."""
import tracemalloc


def messen(berechnung, n):
    tracemalloc.start()
    try:
        ergebnis = berechnung(n)
        _, maximum = tracemalloc.get_traced_memory()
        return ergebnis, maximum
    finally:
        tracemalloc.stop()


if __name__ == "__main__":
    n = 1_000_000
    liste = messen(lambda n: sum([x * x for x in range(n)]), n)
    generator = messen(lambda n: sum(x * x for x in range(n)), n)
    assert liste[0] == generator[0]
    print("Ergebnis:", liste[0])
    print(f"Liste:     {liste[1] / 1024**2:.2f} MiB")
    print(f"Generator: {generator[1] / 1024**2:.2f} MiB")
