# Spec Delta

## MODIFIED Requirements

### Requirement: Vorhandenes Rich-Text-Modul bearbeiten

Das System MUSS alle Rich-Text-Module einer eigenen Station, einschließlich eigener Entwürfe, in aufsteigender Position mit je einem eigenen Formular zur Bearbeitung anbieten (SHALL).

#### Scenario: Vorhandenen Inhalt ändern

- **WHEN** das zuständige Konto die Bearbeitungsseite öffnet, einen gültigen Text in einem Formular eingibt und dieses speichert
- **THEN** zeigt jedes Formular zuerst das gespeicherte HTML seines Moduls an.
- **AND** nach dem Speichern zeigt die Seite den neuen Inhalt mit einer Bestätigung an.
- **AND** die übrigen Module behalten ihren gespeicherten Inhalt.
- **AND** eine freigeschaltete Station zeigt den neuen Inhalt unter ihrer öffentlichen Adresse.

#### Scenario: Ungültige Eingabe

- **WHEN** das zuständige Konto ein leeres Formular absendet
- **THEN** zeigt die Seite den Feldfehler beim betroffenen Modul und behält die gespeicherten Inhalte bei.

#### Scenario: Station ohne Rich-Text-Modul

- **WHEN** das zuständige Konto die Bearbeitungsadresse einer Station ohne Rich-Text-Modul öffnet
- **THEN** erhält es eine 404-Seite mit Link zur Stationsübersicht.

#### Scenario: Modul einer anderen Station absenden

- **WHEN** eine Speicheranfrage auf ein Modul verweist, das nicht zu den Rich-Text-Modulen der Station gehört
- **THEN** antwortet der Server mit HTTP 404 und ändert kein Modul.
