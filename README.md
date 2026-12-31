# Abfallkalender Porta Westfalica

Eine statische Web-App für Abfuhrtermine in **Porta Westfalica** für das Jahr 2027.

**Live-App:** https://recent8574.github.io/abfallkalender-porta/

> Dies ist ein privates, nicht-kommerzielles Projekt. Es besteht keine Gewähr für Richtigkeit oder Vollständigkeit der Abfuhrtermine.

## Funktionen

- Suche und Auswahl von Straßen
- Auswahl einzelner Abfallarten
- Anzeige des nächsten Abfuhrtermins
- Terminliste und Monatskalender
- ICS-Download für Kalender-Apps
- Erinnerungszeit für Kalender-Events
- Teilbare Links zur ausgewählten Straße und Abfallarten
- Druckansichten als Terminliste, Jahresübersicht oder Matrix
- Mobile Darstellung
- Tastaturbedienung und reduzierte Bewegungen

## Daten

Die Straßenliste und alle Abfuhrtermine für 2027 werden aus den versionierten Dateien im Repository geladen:

```text
data/streets.json
data/abfall_2027.json
```

Die App fragt diese Dateien über dieselbe Website ab. Zum Anzeigen der Termine ist daher keine Verbindung zu einer externen Datenquelle erforderlich. Änderungen an den Dateien werden mit dem jeweiligen Repository-Stand veröffentlicht.

## Lokal starten

Im Stammverzeichnis des Repositorys einen einfachen Webserver starten:

```sh
python3 -m http.server 8000
```

Anschließend http://localhost:8000/ im Browser öffnen. Die HTML-Datei sollte nicht direkt über `file://` geöffnet werden, da Browser in diesem Modus das Laden der JSON-Dateien blockieren können.