# Abfallkalender Porta Westfalica

Eine statische Web-App für Abfuhrtermine in **Porta Westfalica** für das Jahr 2027.

**Live-App:** https://recent8574.github.io/abfallkalender-porta/

**Original-Abfallkalender der Stadt:** https://www.portawestfalica.de/aktuelles/news/2026/abfallkalender/

**App der Stadt Porta Westfalica:** https://www.portawestfalica.de/service/app/

**Abfallformular der Stadt:** https://formcycle.owl-it.de/frontend-server/form/provide/2898/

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

Die App lädt sowohl die Straßenliste als auch die Abfuhrtermine direkt aus dem Repository. Zur Laufzeit sind keine externen Datenquellen erforderlich:

```text
data/streets.json
data/abfall_2027.json
```

Zum lokalen Testen die Dateien über einen Webserver öffnen (zum Beispiel `python3 -m http.server`), da Browser lokale JSON-Dateien beim direkten Öffnen der HTML-Datei blockieren können.