# Design

## Context

Die App `stations` hat Stationen mit numerischen Primärschlüsseln, Freigabestatus, Labor und geordneten Modulen. Der vorhandene Demo-Pfad verweist direkt auf eine View in der App.

## Decisions

- `config/urls.py` bindet eine eigene URL-Konfiguration der Stations-App ein. Die Detailroute nutzt den vorhandenen Primärschlüssel. Titeländerungen wirken sich damit allein auf den Seiteninhalt aus.
- Übersicht und Detail filtern nach dem Freigabestatus. Die Detailansicht fragt die Rich-Text-Module nach Position ab. Unbekannte oder deaktivierte IDs und ungültige Pfade im Stationsbereich führen zur gemeinsamen 404-Vorlage.
- Ein wiederverwendbarer `nh3.Cleaner` erlaubt ausgewählte Text-Tags und HTTP(S)-Linkziele. Die View kennzeichnet den bereinigten HTML-Text für die Template-Ausgabe. Titel und Laborname werden weiterhin vom Template escaped.
- Die Templates teilen sich einen mobilen Seitenrahmen mit Viewport-Angabe und umbrechendem Text.

## Risks / Trade-offs

- Ältere Module können ohne Modellvalidierung gespeichert worden sein. Die Ausgabe überspringt fehlende oder nicht textuelle HTML-Werte.

## Migration Plan

Die Abhängigkeiten über die Lockdatei installieren. Es ist keine neue Datenbankmigration nötig. Für die manuelle Abnahme eine Beispielstation in der lokalen Datenbank über die Django-Shell anlegen.
