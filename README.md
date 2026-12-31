# Abfallkalender Porta Westfalica

## [🗓️ Kalender direkt öffnen](https://recent8574.github.io/abfallkalender-porta/)

Straße eingeben, nächste Abfuhr sehen und Termine als ICS-Kalender übernehmen – ohne Installation.

Eine private, nicht-kommerzielle Web-App mit Abfuhrterminen für Porta Westfalica im Jahr 2027. Straßenbezogene Termine lassen sich filtern, als Kalender ansehen, drucken oder als ICS-Datei exportieren.

> **Hinweis:** Dies ist kein offizielles Angebot der Stadt. Maßgeblich sind der offizielle Abfallkalender und kurzfristige Hinweise der Stadt Porta Westfalica. Für Richtigkeit und Vollständigkeit der hier angezeigten Termine wird keine Gewähr übernommen.

## Funktionen

- Straßen suchen und auswählen
- Abfallarten einzeln ein- und ausblenden
- Nächste Abfuhr und Termine der kommenden sieben Tage anzeigen
- Termine als Liste oder Monatskalender ansehen
- Kalender als ICS-Datei herunterladen und Erinnerungszeit festlegen
- Individuellen Link zur gewählten Straße und Abfallarten teilen
- Jahresübersichten und Terminlisten in verschiedenen Drucklayouts erstellen
- Mobilfreundliche Darstellung und Tastaturbedienung
- Offizielle Informationen, Ansprechpartner und Links direkt auf der Seite

## Offizielle Informationen und Apps

- [Abfallkalender der Stadt Porta Westfalica](https://www.portawestfalica.de/aktuelles/news/2026/abfallkalender/)
- [Informationen zur Porta Westfalica App](https://www.portawestfalica.de/service/app/)
- [Android-App bei Google Play](https://play.google.com/store/apps/details?id=de.diefredapp.portawestfalica)
- [Porta Westfalica im deutschen App Store suchen](https://apps.apple.com/de/search?term=Porta%20Westfalica)
- [Abfallformular der Stadt](https://formcycle.owl-it.de/frontend-server/form/provide/2898/)

Die Stadt informiert, dass das bisherige Abfallnavi zum 1. Januar 2027 eingestellt wird. Bestehende Abonnements und Einstellungen werden nicht automatisch in die Porta Westfalica App übernommen. Die App unterstützt mehrere Adressen und individuell auswählbare Abfallarten. In den bereitgestellten Android-Screenshots lassen sich Adressen benennen, unterschiedliche Tonnenarten (auch 1100-l-Varianten) auswählen und Erinnerungen für den Vortag mit einer konkreten Uhrzeit einstellen. Die Stadt nennt außerdem Push-Hinweise bei kurzfristigen Änderungen. Details und Aktualisierungen bitte auf den offiziellen Seiten prüfen.

## Daten

Die Straßenliste und Termine liegen lokal im Repository:

```text
data/streets.json
data/abfall_2027.json
```

Zur Laufzeit werden keine externen Datenquellen für die Terminanzeige benötigt. Die App enthält den hier gespeicherten Datenstand; kurzfristige Änderungen können deshalb von der offiziellen App oder den Mitteilungen der Stadt abweichen.

## Lokal starten

Die HTML-Datei sollte über einen lokalen Webserver geöffnet werden, da Browser JSON-Dateien beim direkten Öffnen mit `file://` blockieren können:

```bash
python3 -m http.server
```

Anschließend `http://localhost:8000` im Browser öffnen.

## Kontakt und Hinweise

Bei Fragen zur Abholung nennt die Seite den Baubetriebshof der Stadt unter **0571 791-549**. Fehler oder Verbesserungsvorschläge können über [GitHub Issues](https://github.com/recent8574/abfallkalender-porta/issues) oder per E-Mail an [abfall-porta@unbox.at](mailto:abfall-porta@unbox.at) gemeldet werden.
