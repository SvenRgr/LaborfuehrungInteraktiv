# stations-datenmodell Specification

## Purpose

Das Datenmodell speichert Labore, Stationen und ihre sortierten Module. Es verbindet Labore mit den zuständigen Django-Konten und Medienmodule mit den Metadaten ihrer Dateien.

## Requirements

### Requirement: Labore und Stationen persistieren

Das Datenmodell MUSS ein Labor einem Django-Konto und jede Station einem Labor zuordnen. Eine Station MUSS einen Titel und eine stabile ID besitzen. Neu angelegte Stationen MÜSSEN standardmäßig deaktiviert sein (SHALL).

#### Scenario: Station speichern und freischalten

- **WHEN** eine Station einem Labor zugeordnet, gespeichert und anschließend freigeschaltet wird
- **THEN** bleibt ihre ID gleich und der aktualisierte Freigabestatus ist gespeichert.

### Requirement: Typisierte Stationsmodule und Medien persistieren

Das Datenmodell MUSS Stationsmodule über eine eindeutige, nichtnegative Position je Station ordnen. Inhalt und Medienreferenz MÜSSEN dem Modultyp entsprechen (SHALL).

#### Scenario: Modulstapel mit Datei speichern

- **WHEN** Rich-Text, Video und ein weiterer Rich-Text für dieselbe Station mit unterschiedlichen Positionen gespeichert werden
- **THEN** lassen sie sich in dieser Reihenfolge laden und das Video verweist auf die Metadaten seiner Datei.

#### Scenario: Ungültige Moduldaten ablehnen

- **WHEN** ein Modul ungültige Inhaltsfelder, eine doppelte Position innerhalb der Station oder eine für seinen Typ ungültige Medienreferenz enthält
- **THEN** schlägt die Modellvalidierung fehl.
