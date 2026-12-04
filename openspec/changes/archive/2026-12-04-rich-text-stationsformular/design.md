# Design

## Context

Die App enthält bereits eine stationsbezogene Bearbeitungsroute und einen Formularentwurf. Die Station gehört über das Labor zu einem Konto. Das Rich-Text-HTML liegt im JSON-Feld des Moduls.

## Decisions

- Die bestehende Bearbeitungsroute nutzt dieselbe Stations-ID wie die Detailseite. Ihre Abfrage beschränkt GET und POST auf das zuständige Konto und berücksichtigt Entwürfe. Der öffentliche Link zur Bearbeitung erscheint für dieses Konto bei vorhandenem Rich-Text-Modul.
- Djangos LoginView meldet vorhandene Konten über die Sitzung an und führt sie zur angeforderten Bearbeitungsseite zurück.
- RichTextForm prüft ein HTML-Textfeld. Das erste vorhandene Rich-Text-Modul in Positionsreihenfolge erhält den Text. Der POST-Redirect verhindert eine erneute Übermittlung beim Aktualisieren. Das Template zeigt eine Speicherbestätigung und behält Feldfehler am Formular.
- Die Textarea zeigt den HTML-Quelltext an. Die öffentliche Ausgabe verwendet weiterhin die vorhandene Bereinigung.

## Migration Plan

Das Datenmodell und vorhandene Stationsdaten erfordern keine Migration.
