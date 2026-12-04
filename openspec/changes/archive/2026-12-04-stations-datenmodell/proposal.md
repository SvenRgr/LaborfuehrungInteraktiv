## Why

Das Datenmodell in `doku/architektur/db.dbml` soll in Django und PostgreSQL nutzbar werden.

## What Changes

- Labore, Stationen, geordnete Stationsmodule und Medienmetadaten als Django-Modelle mit Migration abbilden.
- Django-Konten für die Eigentümer von Laboren verwenden.
- Freigabestatus, Modultypen, Medienreferenzen und Inhaltsfelder gemäß Architekturentwurf absichern.

## Capabilities

### New Capabilities

- `stations-datenmodell`: Persistenz für Labore, Stationen, Stationsmodule und Medien.

### Modified Capabilities

## Impact

Betroffen sind die Django-App `stations` und das PostgreSQL-Schema. Die Browseransichten sowie Datei-Uploads bleiben außerhalb dieses Changes.
