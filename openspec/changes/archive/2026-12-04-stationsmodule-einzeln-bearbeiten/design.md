# Design

## Decisions

- Die bestehende Bearbeitungsroute rendert für jedes Rich-Text-Modul ein Formular. Die Modellreihenfolge bestimmt die Darstellung. Jedes Feld erhält eine eindeutige ID, damit das Label auf das zugehörige Feld verweist.
- Ein Formular übermittelt die Modul-ID. Die View akzeptiert sie nur, wenn sie zu den Rich-Text-Modulen der bereits auf Eigentümerschaft geprüften Station gehört.
- Bei ungültiger Eingabe zeigt die Seite das abgesendete Formular mit Fehlern und die übrigen Formulare mit ihren gespeicherten Werten. Nach erfolgreicher Speicherung führt ein Redirect zurück zur Bearbeitungsseite.

## Migration Plan

Die bestehenden Stations- und Moduldaten werden weiterverwendet.
