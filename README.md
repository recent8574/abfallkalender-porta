# Abfallkalender Porta Westfalica

Abfuhrtermine 2027 als Web-App: Kalender, ICS-Export & Druck.

## Nutzung

https://toas-koas.github.io/abfallkalender-porta/

1. Straße wählen
2. Abfallarten ankreuzen
3. ICS herunterladen oder Kalender drucken

## Selbst hosten

    git clone https://github.com/toas-koas/abfallkalender-porta.git
    cd abfallkalender-porta
    python3 -m http.server 8080
    # → http://localhost:8080

## Datenquelle

Offene JSON-API der Stadt Porta Westfalica (formcycle.owl-it.de).
Keine Registrierung, kein API-Key.

## Lizenz

MIT
