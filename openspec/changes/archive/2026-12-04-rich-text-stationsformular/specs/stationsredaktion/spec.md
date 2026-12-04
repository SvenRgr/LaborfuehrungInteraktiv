# Spec Delta

## Purpose

Laborverantwortliche können gespeicherte Textinhalte ihrer eigenen Stationen über ein Formular pflegen.

## ADDED Requirements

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

Das System MUSS das Rich-Text-Modul mit der niedrigsten Position einer eigenen Station zur Bearbeitung anbieten, auch wenn die Station ein Entwurf ist (SHALL).

#### Scenario: Vorhandenen Inhalt ändern

- **WHEN** das zuständige Konto die Bearbeitungsseite öffnet, einen gültigen Text eingibt und speichert
- **THEN** zeigt das Formular zuerst das gespeicherte HTML an.
- **AND** nach dem Speichern zeigt es den neuen Inhalt mit einer Bestätigung an.
- **AND** eine freigeschaltete Station zeigt den neuen Inhalt unter ihrer öffentlichen Adresse.

#### Scenario: Ungültige Eingabe

- **WHEN** das zuständige Konto ein leeres Formular absendet
- **THEN** zeigt die Seite einen Feldfehler und behält den gespeicherten Inhalt bei.

#### Scenario: Station ohne Rich-Text-Modul

- **WHEN** das zuständige Konto die Bearbeitungsadresse einer Station ohne Rich-Text-Modul öffnet
- **THEN** erhält es eine 404-Seite mit Link zur Stationsübersicht.
