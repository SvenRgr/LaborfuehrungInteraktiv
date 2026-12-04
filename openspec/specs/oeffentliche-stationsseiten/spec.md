# oeffentliche-stationsseiten Specification

## Purpose

Besuchende finden freigeschaltete Stationen in einer öffentlichen Übersicht und öffnen ihre Inhalte über stabile Direktlinks.

## Requirements

### Requirement: Freigeschaltete Stationen anzeigen

Das System MUSS in der öffentlichen Übersicht unter `/stationen/` ausschließlich freigeschaltete Stationen mit Links zu ihren Detailseiten anzeigen (SHALL).

#### Scenario: Übersicht ohne Anmeldung

- **WHEN** eine Person die Übersicht ohne Anmeldung öffnet
- **THEN** sieht sie die freigeschalteten Stationen mit ihren Direktlinks.
- **AND** deaktivierte Stationen fehlen in der Übersicht.

### Requirement: Station über stabile ID öffnen

Das System MUSS eine freigeschaltete Station unter `/stationen/<station-id>/` ohne Anmeldung mit ihrem aktuellen Titel, Labor und ihren Rich-Text-Modulen in aufsteigender Position anzeigen (SHALL).

#### Scenario: Module in gespeicherter Reihenfolge anzeigen

- **WHEN** eine Person eine freigeschaltete Station mit zwei in umgekehrter Positionsreihenfolge angelegten Rich-Text-Modulen direkt öffnet
- **THEN** sieht sie Titel und Labor.
- **AND** das Modul mit der niedrigeren Position erscheint zuerst.
- **AND** Module anderer Typen werden nicht angezeigt.

#### Scenario: Titel an derselben URL aktualisieren

- **WHEN** der Titel einer freigeschalteten Station geändert und ihre bisherige URL erneut geöffnet wird
- **THEN** zeigt die Seite den gespeicherten neuen Titel.

### Requirement: Nicht verfügbare Stationen behandeln

Das System MUSS für ungültige, unbekannte und deaktivierte Stations-IDs mit HTTP 404 und einem Link zur Stationsübersicht antworten (SHALL).

#### Scenario: Ungültige, unbekannte oder deaktivierte Station aufrufen

- **WHEN** eine Person einen Direktlink mit einer ungültigen oder unbekannten ID oder zu einer inzwischen deaktivierten Station öffnet
- **THEN** erhält sie eine 404-Seite mit Link zur Übersicht.
- **AND** in der Übersicht erscheint die deaktivierte Station nicht mehr.

### Requirement: Rich-Text sicher ausgeben

Das System MUSS Überschriften, Absätze, Listen und HTTP(S)-Links in Rich-Text-Modulen erhalten und Skripte und unsichere Links bei der Ausgabe entfernen (SHALL).

#### Scenario: Gespeichertes HTML anzeigen

- **WHEN** ein Rich-Text-Modul erlaubte Formatierung sowie Skripte, ausführbare Attribute oder unsichere Linkziele enthält
- **THEN** bleibt die erlaubte Formatierung einschließlich der HTTP(S)-Links erhalten.
- **AND** die Antwort enthält keine Skripte, ausführbaren Attribute oder unsicheren Linkziele aus dem Modul.
