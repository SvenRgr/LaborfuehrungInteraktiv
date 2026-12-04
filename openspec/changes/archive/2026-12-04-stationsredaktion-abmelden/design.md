# Design

## Decisions

- Django LogoutView verarbeitet das POST-Formular mit CSRF-Schutz. Danach folgt eine Weiterleitung auf die Stationsübersicht.
- Das Basis-Template zeigt den Abmeldebutton für angemeldete Personen und den Anmeldelink für Gäste im sichtbaren Seitenbereich. Die Anmeldeseite zeigt dort keinen Link auf sich selbst.

## Migration Plan

Die bestehenden Sitzungen und das Datenmodell werden weiterverwendet.
