## Context

Das DBML definiert pro Station einen Inhaltsstand. Die App besitzt bisher keine eigene Datenbankmigration.

## Goals / Non-Goals

- Das DBML mit Django-Modellen und einer initialen PostgreSQL-Migration abbilden.
- Die bestehende Demoansicht beibehalten. Die Redaktion, Medienauslieferung und S3-Uploads werden in eigenen Changes umgesetzt.

## Decisions

- `Lab.owner` verweist auf `AUTH_USER_MODEL`. Die vorhandenen Konto- und Passwortfunktionen stammen aus Django.
- Django `TextChoices` und Datenbank-Constraints bilden die zulässigen Modultypen ab. PostgreSQL prüft außerdem Modulposition, JSON-Objekttyp und den erforderlichen Medienbezug. Die JSON-Felder eines Modultyps werden über die Modellvalidierung geprüft.
- Beim Löschen einer Station werden ihre Module mitgelöscht. Referenzierte Medien, Labore mit Stationen und Konten mit Laboren werden über Django vor dem Löschen geschützt.

## Risks / Trade-offs

Die JSON-Objektprüfung nutzt PostgreSQL. Die Überprüfung der Migration verwendet deshalb dieselbe Datenbank-Engine wie das Projekt.
