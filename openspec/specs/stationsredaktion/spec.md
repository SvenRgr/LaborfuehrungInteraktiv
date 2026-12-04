# stationsredaktion Specification

## Purpose

Laborverantwortliche können gespeicherte Textinhalte ihrer eigenen Stationen über ein Formular pflegen.

## Requirements

### Requirement: Bearbeitung auf eigene Stationen beschränken

Das System MUSS die Stationsbearbeitung auf das angemeldete Konto beschränken, dem das zugeordnete Labor gehört (SHALL).

#### Scenario: Anmelden und zum Formular zurückkehren

- **WHEN** eine Person die Bearbeitungsadresse ohne Anmeldung öffnet
- **THEN** gelangt sie zur Anmeldung und kehrt nach erfolgreicher Anmeldung zum Formular ihrer eigenen Station zurück.

#### Scenario: Fremde Station bearbeiten

- **WHEN** ein anderes angemeldetes Konto das Formular über die Adresse aufruft oder absendet
- **THEN** antwortet der Server mit HTTP 404 und speichert keine Änderung.

#### Scenario: Bearbeitungslink auf der Stationsseite

- **WHEN** das zuständige Konto eine freigeschaltete Station mit Rich-Text-Modul ansieht
- **THEN** bietet die Seite einen Bearbeitungslink an.
- **AND** ohne Anmeldung und für andere Konten erscheint der Link nicht.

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

### Requirement: Redaktion abmelden

Das System MUSS angemeldeten Personen einen Abmeldebutton anbieten, die Sitzung beim Absenden beenden und zur Stationsübersicht zurückkehren (SHALL).

#### Scenario: Sitzung über den Button beenden

- **WHEN** eine angemeldete Person auf „Abmelden“ klickt
- **THEN** gelangt sie als Gast zur Stationsübersicht.
- **AND** ein erneuter Aufruf der Bearbeitungsseite führt zur Anmeldung.

#### Scenario: Abmeldeadresse mit GET öffnen

- **WHEN** eine angemeldete Person die Abmeldeadresse per GET aufruft
- **THEN** bleibt ihre Sitzung erhalten.
