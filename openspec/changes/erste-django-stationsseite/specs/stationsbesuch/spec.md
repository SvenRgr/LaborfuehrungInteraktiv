# Spec Delta

## Purpose

Besuchende können eine Stationsseite direkt aufrufen, einen Einführungstext lesen und ein zugehöriges Video abspielen.

## ADDED Requirements

### Requirement: Begrüßungsstation aufrufen

Der lokale Prototyp MUSS die Begrüßungsstation unter `/beispiellabor/stationen/willkommen/` anzeigen (SHALL).

#### Scenario: Direkter Aufruf im Browser

- **WHEN** eine Person `/beispiellabor/stationen/willkommen/` im Browser aufruft
- **THEN** sieht sie die Überschrift „Willkommen im Labor“ und einen kurzen Begrüßungstext.

### Requirement: Beispielvideo abspielen

Die Begrüßungsstation MUSS ein Video mit Wiedergabesteuerung anzeigen (SHALL).

#### Scenario: Video starten und pausieren

- **WHEN** eine Person auf der Begrüßungsstation die Wiedergabe startet
- **THEN** wird das Beispielvideo abgespielt.
- **AND** die Person kann die Wiedergabe über die Steuerung pausieren.
