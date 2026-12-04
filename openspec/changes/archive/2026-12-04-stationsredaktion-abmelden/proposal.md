# Proposal

## Why

Angemeldete Personen sollen ihre Sitzung über die Stationsoberfläche beenden können.

## What Changes

- Ein Abmeldebutton im gemeinsamen Seitenrahmen beendet die Sitzung und führt zur Stationsübersicht.

## Capabilities

### New Capabilities

### Modified Capabilities

- `stationsredaktion` erhält eine Anforderung zum Beenden der Sitzung.

## Impact

Betroffen sind die Stationsrouten und die gemeinsamen Templates. Die Abmeldung nutzt Djangos vorhandene Sitzungsfunktionen.
