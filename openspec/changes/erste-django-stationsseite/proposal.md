# Proposal

## Why

Eine kleine Stationsseite macht den Weg von der Browseranfrage über die Django-View bis zur HTML-Antwort nachvollziehbar. Text und Video bilden zusammen einen ersten vollständigen Aufruf im Besuchsmodus.

## What Changes

- Unter `/beispiellabor/stationen/willkommen/` erscheint eine Begrüßungsseite mit kurzem Text und einem abspielbaren Video.
- Der Lernschritt beginnt mit einer Textantwort und ergänzt anschließend ein HTML-Template mit einem lokalen Beispielvideo.

## Capabilities

### New Capabilities

- `stationsbesuch` beschreibt den direkten Aufruf einer von Django ausgelieferten Stationsseite mit Text und Video.

### Modified Capabilities

## Impact

Betroffen sind die Projekt-URL-Konfiguration und die App `stations` mit View, Template und einer statischen MP4-Datei. Der Laborpfad gehört zum lokalen Lernprototyp. Die Architektur dokumentiert den kanonischen QR-Aufruf unter `/stationen/<station-id>/`. Die Caesar-Szenarien in `stationsprototyp` beschreiben den klickbaren Wireframe.
