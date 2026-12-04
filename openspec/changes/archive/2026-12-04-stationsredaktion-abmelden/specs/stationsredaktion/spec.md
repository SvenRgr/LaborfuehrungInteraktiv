# Spec Delta

## ADDED Requirements

### Requirement: Redaktion abmelden

Das System MUSS angemeldeten Personen einen Abmeldebutton anbieten, die Sitzung beim Absenden beenden und zur Stationsübersicht zurückkehren (SHALL).

#### Scenario: Sitzung über den Button beenden

- **WHEN** eine angemeldete Person auf „Abmelden“ klickt
- **THEN** gelangt sie als Gast zur Stationsübersicht.
- **AND** ein erneuter Aufruf der Bearbeitungsseite führt zur Anmeldung.

#### Scenario: Abmeldeadresse mit GET öffnen

- **WHEN** eine angemeldete Person die Abmeldeadresse per GET aufruft
- **THEN** bleibt ihre Sitzung erhalten.
