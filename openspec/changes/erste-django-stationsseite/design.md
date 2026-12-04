# Design

## Context

Siehe [Proposal](proposal.md) und [Spec](specs/stationsbesuch/spec.md). Die App `stations` ist in Django registriert. In `config/urls.py` steht ein erster Eintrag für den Laborpfad, dessen Ziel-View noch fehlt. Die Einstellungen aktivieren die Template-Suche in den Apps und die Auslieferung statischer Dateien im lokalen Entwicklungsserver.

## Goals / Non-Goals

**Goals**

- Den Weg von der Route zur Funktions-View zuerst mit einer Textantwort und danach mit einem HTML-Template nachvollziehen.
- Die Videowiedergabe im Browser über die eingebaute Wiedergabesteuerung prüfen.

**Non-Goals**

- Datenbankmodelle für Labore, Stationen und Requisiten.
- Redaktion, QR-Erzeugung und produktive Medienauslieferung.

## Decisions

- **Eine feste Route in `config/urls.py`.** Das URL-Muster verbindet den vereinbarten Laborpfad direkt mit einer Funktions-View in `stations/views.py`. Die feste Zuordnung macht den ersten Aufruf nachvollziehbar. Dynamische Pfadparameter werden relevant, sobald mehrere Stationen dieselbe View verwenden.
- **Funktions-View und App-Template.** Die erste Antwort verwendet `HttpResponse`. Im fertigen Beispiel übergibt die View Titel und Begrüßungstext als Kontext an `stations/willkommen.html`. Damit kann derselbe Aufruf vor und nach Einführung des Templates geprüft werden.
- **Statische MP4-Datei und natives HTML-Video.** Eine lokale Beispieldatei unter `stations/static/stations/willkommen.mp4` wird im Template mit dem Django-Tag `static` referenziert. Das HTML-Element `video` mit `controls` stellt Start und Pause bereit. Eine Upload-Funktion wird erst für redaktionell verwaltete Medien relevant.

## Risks / Trade-offs

- **Ein Browser kann die MP4-Datei wegen ihres Codecs ablehnen.** Ein kurzes MP4 mit H.264 verwenden und Start und Pause im lokalen Browser prüfen.
- **Eine falsch platzierte oder falsch referenzierte Datei führt zu einem separaten Ladefehler.** Bei Bedarf den Videoabruf im Netzwerk-Tab prüfen.
