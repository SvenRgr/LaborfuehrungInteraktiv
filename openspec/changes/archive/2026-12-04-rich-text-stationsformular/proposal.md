# Proposal

## Why

Laborverantwortliche sollen gespeicherten Stationsinhalt über die Weboberfläche ändern können.

## What Changes

- Ein angemeldetes Konto bearbeitet das erste vorhandene Rich-Text-Modul einer eigenen Station, einschließlich eigener Entwürfe.
- Die Bearbeitungsseite zeigt das gespeicherte HTML an, validiert die Eingabe und bestätigt das Speichern.
- Die Detailansicht bietet berechtigten Konten einen Bearbeitungslink. Für vorhandene Konten steht eine Anmeldung zur Verfügung.

## Capabilities

### New Capabilities

- `stationsredaktion` beschreibt die berechtigte Pflege vorhandener Rich-Text-Module.

### Modified Capabilities

## Impact

Betroffen sind Formulare, Views, Routen und Templates der App `stations`. Das bestehende Datenmodell und Djangos Sitzungsanmeldung werden genutzt. Die erste Ausbaustufe verwendet eine Textarea.
