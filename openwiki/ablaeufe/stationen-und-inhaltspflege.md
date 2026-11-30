---
type: workflow
title: Stationsbesuch und Inhaltspflege
description: Der Konzeptablauf vom Scannen eines QR-Codes über Medien und Praxisaufgaben bis zur Pflege durch Dozierende.
tags: [visitor-flow, qr-codes, content-management, lab-stations]
verified:
  - by: openwiki/0.7.2
    at: 2026-11-30T09:38:09.055Z
sources:
  - id: openwiki-source-0ef24e12f0e48b80d1c3303c
    resource: repo://Features.md
  - id: openwiki-source-d423283c2d651148fd74850d
    resource: repo://Gespraeche/IT-Sicherheits_Labor_Koetter.md
  - id: openwiki-source-bb6d49555425512daa1fe52a
    resource: repo://Gespraeche/Labor_Reichardt.md
  - id: openwiki-source-3f892e7ec4e551e16bce8f28
    resource: repo://Kickoff.md
  - id: openwiki-source-18898825f4cdf39cbf2877a8
    resource: repo://KonzepteMuseen.md
generated: { by: "codex", at: "2026-11-30T09:38:09.055Z" }
---

# Stationsbesuch und Inhaltspflege

## Vom QR-Code zur passenden Station

Im Basis-Modus führt ein QR-Code an einer Labortür, einem Arbeitsplatz oder einem Exponat direkt zur passenden Stationsseite im Browser. Der Entwurf sieht dort standortbezogene Audioerklärungen, Bilder und Videos sowie Texte, Datenblätter und Sicherheitshinweise vor. [Funktionsentwurf](../../Features.md)

Das IT-Sicherheitslabor nutzt laut Gesprächsnotiz bereits Plakate mit QR-Links zu externen Webseiten. Als nächste Ausbaustufe nennt das Gespräch eine browserbasierte Caesar-Chiffre-Demonstration, an der Besucher Verschlüsselung selbst ausprobieren können. [Gespräch zum IT-Sicherheitslabor](../../Gespraeche/IT-Sicherheits_Labor_Koetter.md#ideen-und-ansätze-für-die-integration)

## Von der Erklärung zur eigenen Aufgabe

Für Hands-on-Stationen sieht der Entwurf eine Materialliste mit Verweisen auf reale Lagerorte und eine Schrittfolge für Vorbereitung, Messung und Aufbau vor. Beim beschriebenen Lötprojekt verbindet die Anleitung dadurch den digitalen Ablauf mit den beschrifteten Fächern im Labor. [Gespräch zum Labor für Robotik und IoT](../../Gespraeche/Labor_Reichardt.md#ideen-und-ansätze-für-die-integration)

Die Museumskonzepte skizzieren zwei Erweiterungen. Ein digitales Laborbuch könnte Messwerte, Fotos und abgeschlossene Schritte einer Besuchssitzung zuordnen. Beim Muster „Predict – Observe – Explain“ geben Besucher vor einer Messung eine Schätzung ab und vergleichen sie anschließend mit dem Ergebnis. [Übertragung der Museumskonzepte](../../KonzepteMuseen.md#2-evaluation-übertragbarkeit-auf-das-hochschullabor)

## Pflege durch Dozierende

Das geplante Portal soll Dozierenden ermöglichen, Räume und Stationen anzulegen, Medien und Anleitungen zuzuordnen und druckbare QR-Codes für Stationen oder Aufgaben zu erzeugen. So können räumliche Zuordnung und digitaler Inhalt gemeinsam gepflegt werden. [Funktionsentwurf für das Portal](../../Features.md)

Die [Anforderungen und Evaluation](../projekt/anforderungen-und-evaluation.md) erläutern die unterschiedlichen Einsatzbedingungen. Die Seite zur [Webanwendung und Geräteanbindung](../architektur/webanwendung-und-geraete.md) beschreibt die Zuständigkeiten bei Inhalten, Telemetrie und Gerätezugriff.
