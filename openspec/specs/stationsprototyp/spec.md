# stationsprototyp Specification

## Purpose

Der klickbare Stationsprototyp macht am Beispiel der Caesar-Chiffre nachvollziehbar, wann Besuchende einen neuen interaktiven Inhalt sehen.

## Requirements

### Requirement: Besuch und Entwurf durchspielen
Der Prototyp MUSS einen mobilen Stationsbesuch und einen Desktop-Editor als getrennte Einstiege anbieten (SHALL).

#### Scenario: QR-Aufruf
- **WHEN** eine Person den Stationsbesuch startet
- **THEN** sieht sie Einführung und Video und kann über die Raumübersicht zur Station zurückkehren.

#### Scenario: Modul an der Einfügestelle ergänzen
- **WHEN** eine Person zwischen Einführung und Video ein Code-Modul wählt und die vorbereiteten Felder für Titel, HTML, CSS und JavaScript übernimmt
- **THEN** erscheint das Rad zwischen den beiden bestehenden Modulen.

#### Scenario: Verschieben und veröffentlichen
- **WHEN** die Person das Rad nach unten verschiebt, den Entwurf speichert und die Vorschau öffnet
- **THEN** folgt das Rad auf das Video und zeigt für ABC bei Verschiebung 0 das Ergebnis ABC und bei +3 das Ergebnis DEF.
- **AND** die Vorschauleiste führt zum gespeicherten Entwurf zurück. Nach bestätigter Veröffentlichung enthält die öffentliche Station das bedienbare Rad in derselben Reihenfolge.
