# Live-Demos – Wiederholung und Ausblick

Alle Aufrufe vom Hauptordner des Kurses. Keine zusätzlichen Pakete erforderlich.

| Demo | Aufruf | Gesprächsanlass |
| --- | --- | --- |
| Loganalyse | `python3 extras/live_demos/loganalyse.py` | Benannte Regex-Gruppen, fullmatch, Counter, fehlerhafte Zeilen |
| Generatoren | `python3 extras/live_demos/generatoren.py` | Gleiche Summe, unterschiedliche Speicherbelegung; tracemalloc misst Python-Allokationen |
| Debugging | `python3 extras/live_demos/debugging.py` | Flache Kopie, gemeinsam genutzte Liste, Regressionstest |
| Lokale JSON-API | `python3 extras/live_demos/webapp.py` | HTTP, JSON, Vererbung; im Browser http://127.0.0.1:8765/api/status öffnen; Strg+C beendet |
| Kursdaten als Objekt | `python3 -m tag5.kursreihe` | Wiederverwendung vorhandener Funktionen, len, Indexzugriff |

Die HTTP-Demo bindet ausschließlich an localhost und ist kein Produktionsserver.
