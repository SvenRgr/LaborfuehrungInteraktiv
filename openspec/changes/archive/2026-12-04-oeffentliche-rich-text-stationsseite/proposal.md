# Proposal

## Why

Besuchende sollen eine freigeschaltete Station ohne Anmeldung über einen stabilen Direktlink öffnen können. Gespeicherte Inhalte und Titeländerungen erscheinen beim nächsten Aufruf.

## What Changes

- `/stationen/` listet freigeschaltete Stationen. `/stationen/<station-id>/` zeigt Titel, Labor und Rich-Text-Module in ihrer gespeicherten Reihenfolge.
- Ungültige, unbekannte und deaktivierte Stations-IDs führen zu einer 404-Seite mit Link zur Übersicht.
- Rich-Text-HTML wird bei der Ausgabe mit `nh3` bereinigt. Die Willkommensdemo bleibt separat erreichbar.

## Capabilities

### New Capabilities

- `oeffentliche-stationsseiten` regelt den öffentlichen Lesezugriff auf freigeschaltete Stationen und ihre Rich-Text-Module.

### Modified Capabilities

## Impact

Betroffen sind die Django-URL-Konfiguration und die App `stations` mit Views, Templates und Tests. Die Abhängigkeit `nh3` kommt hinzu. Das Datenmodell bleibt bestehen. Redaktion, Medienauslieferung, weitere Modultypen und QR-Erzeugung folgen separat.
