# Proposal

## Why

Die Bearbeitungsseite zeigt bisher nur das erste Textmodul. Laborverantwortliche sollen alle vorhandenen Textmodule einer Station pflegen können.

## What Changes

- Alle Rich-Text-Module erscheinen in ihrer gespeicherten Reihenfolge mit je einem eigenen Formular und Speicherbutton.
- Eine Speicherung betrifft jeweils das ausgewählte Modul. Eingabefehler erscheinen am zugehörigen Formular.

## Capabilities

### New Capabilities

### Modified Capabilities

- `stationsredaktion` erweitert die Bearbeitung bestehender Rich-Text-Module auf alle Module der Station.

## Impact

Betroffen sind Bearbeitungsview, Template und Django-Tests. Der Vorgang nutzt das bestehende Datenmodell.
