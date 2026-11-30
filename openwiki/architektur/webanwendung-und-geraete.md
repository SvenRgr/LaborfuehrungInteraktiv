---
type: architecture
title: Webanwendung und Geräteanbindung
description: Der Referenzentwurf für das React-Frontend und das FastAPI-Backend sowie die vorgesehenen Wege für Stationsinhalte, Telemetrie und Gerätezugriff.
tags: [web-architecture, fastapi, react, telemetry, hardware-integration]
verified:
  - by: openwiki/0.7.2
    at: 2026-11-30T09:32:36.710Z
sources:
  - id: openwiki-source-d63eba475a456004d182718a
    resource: repo://Architekturoptionen.md
  - id: openwiki-source-21ecbbcc90a3b1e18421e6b0
    resource: repo://doku/architektur.md
  - id: openwiki-source-d423283c2d651148fd74850d
    resource: repo://Gespraeche/IT-Sicherheits_Labor_Koetter.md
  - id: openwiki-source-18898825f4cdf39cbf2877a8
    resource: repo://KonzepteMuseen.md
generated: { by: "codex", at: "2026-11-30T09:32:36.710Z" }
---

# Webanwendung und Geräteanbindung

## Aufgabenteilung im Referenzentwurf

Die Architekturevaluation bevorzugt eine mobile und am Desktop nutzbare React-PWA mit TypeScript und ein separates FastAPI-Backend in Python. Die Weboberfläche übernimmt die Navigation, Aufgabenführung und Darstellung von Messwerten. Das Backend kapselt Datenhaltung, Geräteschnittstellen und die vorgesehene Prüfung von Gerätefreigaben. [Architekturoptionen](../../Architekturoptionen.md)

## Datenflüsse

| Ablauf | Im Entwurf vorgesehen |
| --- | --- |
| Stationsaufruf und Inhaltspflege | Nach dem QR-Einstieg lädt die Weboberfläche Stationsbeschreibungen und Medienverweise. Für Stationsdaten, Antwortabgaben und redaktionelle Änderungen sieht der Entwurf kurzlebige Anfragen an das Backend vor. |
| Live-Messung | Das Backend nimmt Gerätedaten entgegen. Über WebSockets sollen Messwerte wie Leistung und Trittfrequenz an Smartphones und einen zentralen Labormonitor gelangen. |
| Geräteanbindung | Die Referenzarchitektur verortet Gerätekommunikation im Backend. MQTT und eine Hardware-Abstraktionsschicht sind mögliche Integrationswege. Der Entwurf sieht asynchrones I/O für längere Wartezeiten auf Geräteantworten vor. |

[Architekturoptionen](../../Architekturoptionen.md) · [Erweiterungsideen aus der Museumsrecherche](../../KonzepteMuseen.md)

## Freigabe und Aufsicht

Für ausgewählte Geräte diskutiert das Konzept eine standardmäßige Sperre und eine Freigabe durch das Backend nach einem bestandenen Quiz. Für sensible Exponate im IT-Sicherheitslabor hält die Gesprächsnotiz die persönliche Aufsicht als Voraussetzung fest. Gerätefreigaben müssen deshalb pro Station anhand der dort geltenden Bedingungen bewertet werden. [Safety-Gate-Idee](../../KonzepteMuseen.md) · [Gespräch zum IT-Sicherheitslabor](../../Gespraeche/IT-Sicherheits_Labor_Koetter.md)

## Abwägung und offene Details

Die Evaluation stellt der bevorzugten Aufteilung Fullstack-TypeScript, serverseitig gerendertes HTML mit HTMX, ein Headless-CMS mit Low-Code-Geräteintegration und native Mobilanwendungen gegenüber. Ihre Entscheidung gewichtet den Einstieg per QR-Code, die Kapselung der Geräteanbindung und die Darstellung interaktiver Aufgaben und Live-Daten. Die Referenzarchitektur bleibt ein Entwurf. Konkrete API-Verträge, ein Datenbankschema und die Betriebsumgebung sind in den Architekturunterlagen noch offen. [Architekturoptionen](../../Architekturoptionen.md) · [Architekturübersicht](../../doku/architektur.md)

Weiterführend sind [Stationsbesuch und Inhaltspflege](../ablaeufe/stationen-und-inhaltspflege.md) sowie [Anforderungen und Evaluation](../projekt/anforderungen-und-evaluation.md).
