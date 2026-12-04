# User Stories und Entwicklungsreihenfolge

Die Stories verweisen auf die IDs in den [Anforderungen](requirements.md). Die Akzeptanzkriterien beschreiben beobachtbare Ergebnisse und bilden die Grundlage für Implementierung, Tests und Pilotabnahme. Der vorgeschlagene Ablauf führt von der Technikauswahl über einen ersten Stationsaufruf bis zum betreibbaren und evaluierten Prototyp.

| Phase | Stories | Ergebnis für den nächsten Schritt |
| --- | --- | --- |
| 0 · Pilot und Technik klären | US-01 bis US-03 | Ein abgegrenzter Pilotumfang, ein begründeter Technikentscheid und ein Architekturentwurf liegen vor. |
| 1 · Station mobil erreichen | US-04 bis US-07 | Eine Beispielstation lässt sich vom gedruckten Hinweis bis zur nutzbaren mobilen Darstellung durchspielen. Für diese Phase können vorbereitete Beispieldaten dienen. |
| 2 · Inhalte pflegen und veröffentlichen | US-08 bis US-12 | Erstellende können den Ablauf vom Anlegen eines Kontos bis zum druckbaren QR-Code für eine eigene Station selbst durchführen. |
| 3 · Pilot betreiben und auswerten | US-13 bis US-15 | Der Kernablauf ist vor Ort erprobt. Evaluation und Übergabe sind dokumentiert. |
| 4 · Praxis und virtuelle Inhalte ergänzen | US-16 bis US-18, US-24 | Freigegebene Aufgaben und eigene Interaktionen können den Kernablauf ergänzen. Englische Inhalte sind optional. US-24 stellt die Code-Einbindung für die Caesar-Interaktion aus US-17 bereit. |
| 5 · Geräte und räumliche Inhalte erproben | US-19 bis US-23 | Ausgewählte Machbarkeitsversuche sind demonstrierbar. Für Messwerte und Geräteaktionen in frei programmierbaren Elementen bauen US-20 und US-21 auf US-19 und US-24 auf. AR und VR können unabhängig davon erprobt werden. |

Phasen 0 bis 3 bilden den Mindestumfang. Der Evaluationsplan aus US-14 wird vor dem Piloteinsatz erstellt. Freigegebene Erweiterungen können nach Phase 2 in die Evaluation aufgenommen werden.

## Phase 0 · Pilot und Technik klären

### US-01 Pilotumfang festlegen

Als Laborverantwortliche oder Laborverantwortlicher möchte ich Pilotstationen und freigegebene Inhalte festlegen, damit die Entwicklung mit realistischen Nutzungsszenarien arbeitet.

**Muss · F-05, P-03, P-04**

- Für jede ausgewählte Station sind Zielgruppe, Lern- oder Informationsziel, Ort, vorhandene Beschilderung, verfügbare Medien und Zuständigkeit erfasst.
- Für jeden Pilotstandort ist festgelegt, welche Stationen im Visitor-Modus nutzbar sein sollen.
- Die Auswahl der Pilotstandorte berücksichtigt, dass im Hardware-Labor die Lehrperson Modulbesuche vorbereitet und betreut und bei Führungen oder am Tag der offenen Tür wenig Zeit für praktische Übungen bleibt.
- Ein mobiler Stationsbesuch und eine redaktionelle Änderung sind je als durchgängiges Testszenario beschrieben. Annahmen zur Besuchernutzung sind für die Evaluation erfasst.

### US-02 Identifikation und Anwendungsform auswählen

Als Bearbeiterin oder Bearbeiter der Studienarbeit möchte ich Identifikationsverfahren und Anwendungsformen vergleichen, damit sich die Wahl für den Laborbetrieb begründen lässt.

**Muss · P-01**

- Die Recherche erfasst Vergleichsbeispiele aus digitalen Führungen und objektbezogener Assistenz. Quellen und Bewertungskriterien sind nachvollziehbar festgehalten.
- QR, NFC, Beacons und Bilderkennung werden anhand derselben Kriterien verglichen, darunter Einstiegshürde, Geräteunterstützung, Infrastruktur, Pflege und Erweiterbarkeit.
- Webanwendung, PWA und native App werden für die Pilotszenarien eingeordnet. Der Technikentscheid nennt die gewählte Kombination, die Begründung und festgestellte Grenzen.

### US-03 Architektur und Betrieb entwerfen

Als Entwicklungsteam möchte ich den Ablauf vom Stationsaufruf bis zur Inhaltspflege entwerfen, damit Komponenten, Zugriffe und Betriebsanforderungen für die Implementierung klar sind.

**Muss · F-01, F-05, F-06, N-04, N-05, N-07, P-02**

- Der Entwurf zeigt, wie eine stabile Adresse zu einem Raum oder einer Station führt und wie freigegebene Inhalte und Medien bereitgestellt werden.
- Datenmodell, Selbstregistrierung für Erstellende, Zuordnung der Räume und Stationen zum Konto, Zugriffe im Admin- und Visitor-Modus, Stationsfreischaltung und Medienablage sind beschrieben.
- Die vorgesehenen Schnittstellen lassen erkennen, wo eine Praxisaufgabe, eine virtuelle Interaktion oder eine Geräteanbindung ergänzt werden kann.
- Für den Pilot sind Zieladresse, Zugangsnetz, Betriebsumgebung und Zuständigkeiten entschieden oder mit einem Termin und einer verantwortlichen Person zur Klärung versehen.

## Phase 1 · Station mobil erreichen

### US-04 Eine Station am Exponat öffnen

Als Studieninteressierte oder Studieninteressierter möchte ich einen QR-Code am Exponat scannen, damit ich sofort die passende Erklärung auf meinem Smartphone erhalte.

**Muss · F-01, F-02, N-04**

- Der Scan eines Stationscodes öffnet in einer frischen Browsersitzung die freigeschaltete Station im Visitor-Modus. Titel und Raum sind sofort erkennbar. Der Zugriff gelingt ohne Installation, Konto oder Eingabe personenbezogener Daten.
- Ein Türcode führt zur passenden Raumseite. Zwei Stationen mit ähnlichem Titel lassen sich durch ihre Adresse und Zuordnung eindeutig unterscheiden.

### US-05 Einen Raum und seine Stationen finden

Als Mitglied einer Besuchergruppe möchte ich bei Bedarf über eine Übersicht einsteigen, damit ich auch ohne Scan eine Station finden kann.

**Muss · F-01, F-03**

- Von der Übersicht lassen sich ein Raum und dessen freigeschaltete Stationen öffnen. Von der Station ist der zugehörige Raum erreichbar.
- Ein kopierter öffentlicher Stationslink führt in einer frischen Browsersitzung zur gleichen Station.
- Eine falsche Adresse oder der Link zu einer deaktivierten Station führt zu einem verständlichen Hinweis mit Link zur Übersicht.

### US-06 Informationen und Medien an der Station nutzen

Als Besucherin oder Besucher möchte ich zwischen Text, Bild, Audio und Video wählen können, damit ich die Station im eigenen Tempo verstehen kann.

**Muss · F-04, N-03**

- Die Beispielinhalte decken Text, Bilder oder Grafiken, Audio, Video und ein Dokument oder einen weiterführenden Link ab.
- Audio und Video lassen sich gezielt starten und pausieren. Ein Datenblatt oder Hintergrundlink ist aus der Stationsansicht erreichbar.
- Bei gedrosselter Verbindung sind Titel und wesentliche Textinformationen vor der Medienwiedergabe nutzbar. Bei einem absichtlich unterbrochenen Medienabruf erscheint ein Hinweis am Medium und die restliche Seite bleibt bedienbar.

### US-07 Den Guide auf unterschiedlichen Geräten bedienen

Als Besucherin oder Besucher möchte ich die wichtigsten Funktionen auf meinem Gerät gut erkennen und bedienen können, damit ich die Station eigenständig erkunden kann.

**Muss · F-02, F-03, F-04, N-01, N-02, N-03**

- QR-Aufruf, Raumübersicht, Stationsdetails und Medienbedienung wurden auf je einem Android- und einem iOS-Gerät in den für den Piloten festgelegten Browsern geprüft.
- Im Hochformat ist der wesentliche Seiteninhalt ohne horizontales Scrollen lesbar. Bei vergrößerter Schrift bleiben Text, Hinweise und Bedienelemente zugänglich.
- Auf einem Gerät mit Tastatur lassen sich die zentrale Navigation und die Medienbedienelemente in sinnvoller Reihenfolge erreichen und auslösen. Fokus und Beschriftungen sind erkennbar.

## Phase 2 · Inhalte pflegen und veröffentlichen

### US-08 Ein Konto für den Admin-Modus anlegen

Als erstellende Person möchte ich selbst ein Konto anlegen und mich damit im Admin-Modus anmelden, damit ich meine Räume und Stationen verwalten kann.

**Muss · F-06, N-04**

- Eine Person kann selbst ein Konto anlegen, sich damit anmelden, den Admin-Modus öffnen und sich abmelden.
- Im Admin-Modus sieht die angemeldete Person nur die eigenen Räume, Stationen und Inhalte. Der Server weist direkte Verwaltungs- und Änderungsaufrufe ohne Anmeldung oder für Inhalte eines anderen Kontos ab.
- In einer frischen Sitzung kann eine Person freigeschaltete Stationen im Visitor-Modus ohne Konto nutzen. Zugangsdaten für den Betrieb sind in ausgelieferten Seiten und öffentlichen Antworten nicht enthalten.

### US-09 Räume und Stationen anlegen

Als erstellende Person möchte ich meine Räume und Stationen selbst anlegen und bearbeiten, damit der Guide mit meinem Labor mitwachsen kann.

**Muss · F-01, F-07, F-09, N-08**

- Im Admin-Modus lässt sich ohne Code ein eigener Raum anlegen und ihm eine eigene Station mit Titel und optionaler Lageangabe zuordnen. Ein zweites Konto kann die Station weder bearbeiten noch einem eigenen Raum zuordnen.
- Unvollständige Pflichtangaben werden vor dem Speichern oder Veröffentlichen am betreffenden Feld angezeigt.
- Eine freigeschaltete Station ist nach dem Speichern einer Umbenennung weiterhin über die bisherige Adresse erreichbar und zeigt den neuen Titel.

### US-10 Inhalte bearbeiten und in der Vorschau prüfen

Als Laborverantwortliche oder Laborverantwortlicher möchte ich Texte und Medien bearbeiten und vorab ansehen, damit ich eine Änderung vor der Freigabe prüfen kann.

**Muss · F-04, F-08, F-09, N-08**

- Texte und Links lassen sich über die Bedienoberfläche ohne Code bearbeiten. Bilder, Audio, Video und Dokumente lassen sich dort hinzufügen, austauschen und entfernen.
- Die Vorschau zeigt die gespeicherten Stationsinhalte mit den zugeordneten Medien. Bei einer freigeschalteten Station zeigt der öffentliche Link direkt nach dem Speichern dieselben Inhalte.
- Ein Upload mit einem nicht unterstützten Dateityp oder ein fehlgeschlagener Upload erzeugt eine verständliche Rückmeldung. Zuvor gespeicherte Inhalte bleiben verfügbar.

### US-11 Stationen freischalten und deaktivieren

Als erstellende Person möchte ich meine Stationen im Admin-Modus einzeln freischalten oder deaktivieren, damit ich festlege, welche davon im Visitor-Modus nutzbar sind.

**Muss · F-03, F-05, F-06, F-09, N-04**

- Nach der Freischaltung erscheint die Station im Visitor-Modus in den Übersichten und lässt sich mit ihren gespeicherten Inhalten öffnen. Gespeicherte Änderungen sind direkt auf der Stationsseite sichtbar.
- Nach der Deaktivierung verschwindet die Station aus den Übersichten. Der bisherige Link oder QR-Code führt zu einem Hinweis. Direkte Aufrufe der Stationsinhalte wie Anleitungen und gespeicherter Medien werden im Visitor-Modus abgewiesen.
- Im Admin-Modus lässt sich die deaktivierte Station weiter pflegen und unter derselben Adresse erneut freischalten. Andere Stationen im selben Raum behalten ihren jeweiligen Status.

### US-12 QR-Codes für den Raum drucken

Als Laborverantwortliche oder Laborverantwortlicher möchte ich druckbare QR-Codes herunterladen, damit ich Räume und Stationen eindeutig beschildern kann.

**Muss · F-02, F-07, F-10**

- Im Admin-Modus lässt sich jeweils ein druckbarer QR-Code für einen eigenen Raum und für eine eigene freigeschaltete Station herunterladen.
- Der Ausdruck lässt sich an der vorgesehenen Position mit einem Testgerät scannen und öffnet die korrekte öffentliche Adresse.
- Nach einer Inhaltsänderung oder Umbenennung führt derselbe Ausdruck weiterhin zum richtigen Raum oder zur richtigen Station.

## Phase 3 · Pilot betreiben und auswerten

### US-13 Einen durchgängigen Laborpiloten betreiben

Als Projektteam möchte ich den Guide mit freigegebenen Beispielstationen im Labor betreiben, damit sein Alltagseinsatz nachvollziehbar erprobt werden kann.

**Muss · F-02, F-06, F-07, F-10, N-04, N-05, N-06, N-07, P-03**

- Die vereinbarten Pilotstationen enthalten freigegebene Informationen und zur Station passende Medien. QR-Hinweise sind am realen Einstieg angebracht oder vor Ort für die Erprobung ausgelegt.
- Testpersonen können im vorgesehenen Besuchsnetz per HTTPS ohne Konto eine freigeschaltete Station öffnen.
- Eine erstellende Person kann selbst ein Konto anlegen, einen eigenen Raum mit einer Station einrichten, Texte und Medien ergänzen, die Vorschau prüfen, die Station freischalten und ihren QR-Code herunterladen. Alle Arbeitsschritte im Admin-Modus sind über die Bedienoberfläche ohne Code möglich. Der heruntergeladene QR-Code öffnet beim Scan die Station.
- Ein Neustart erhält Stationsdaten und Medien. Nach dem Einspielen einer Sicherung in der Testumgebung lassen sich die gesicherten Stationen und Medien über dieselben Pfade aufrufen. Vorhandene QR-Codes behalten bei Wiederherstellung unter der vorgesehenen Zieladresse ihre Gültigkeit.

### US-14 Nutzbarkeit, Technik, Wartbarkeit und Akzeptanz evaluieren

Als Bearbeiterin oder Bearbeiter der Studienarbeit möchte ich typische Aufgaben beobachten und auswerten, damit ich die Eignung des Prototyps und Verbesserungsbedarf begründen kann.

**Muss · N-01, N-02, N-03, N-05, N-06, N-08, P-04**

- Vor dem Test sind Zielgruppen, Geräte, Netzbedingungen, Aufgaben und Bewertungskriterien festgelegt. Für den Visitor-Modus sind der Stationsaufruf ohne Konto und das Auffinden eines vorgesehenen Inhalts eingeplant. Erstellende ohne Programmierkenntnisse erproben im Admin-Modus die Selbstregistrierung, die Stationspflege mit Text und Medien, die Vorschau, die Freischaltung und den QR-Code-Download. Beobachtet wird, welche Schritte sie selbstständig finden und abschließen.
- Die Auswertung erfasst pro Aufgabe Erfolg, benötigte Hilfe, Bearbeitungszeit und beobachtete Schwierigkeiten. Rückmeldungen zur Verständlichkeit und Bereitschaft zur weiteren Nutzung werden festgehalten.
- Der Bericht verbindet die Beobachtungen mit den Prüfergebnissen zu Geräten, Netz, Fehlerfällen, Inhaltspflege und Wiederherstellung. Er beantwortet die vier Bewertungsperspektiven aus P-04, nennt vertretene Zielgruppen und Grenzen der Erhebung und priorisiert Verbesserungen.

### US-15 Betrieb und Weiterentwicklung übergeben

Als nachfolgende Studierende oder nachfolgender Studierender möchte ich den Prototyp anhand der Projektdokumentation einrichten und erweitern können, damit die Studienarbeit weiterverwendet werden kann.

**Muss · N-05, N-06, N-07, P-05**

- Die Übergabe beschreibt Start, Konfiguration, Registrierung und Anmeldung für Erstellende, Medienablage, Aktualisierung, Sicherung und Wiederherstellung sowie die Zuständigkeiten im Pilotbetrieb.
- Die Anleitung wurde in einer frischen Testumgebung nachvollzogen. Mindestens eine Station ließ sich anhand der Beschreibung veröffentlichen und über ihren öffentlichen Link öffnen.
- Die Dokumentation zeigt anhand eines Beispiels, wie eine Station ergänzt wird und wo künftige Interaktionen angebunden werden können.
- Die zur Veröffentlichung vorgesehenen eigenen Inhalte sind gemäß CC BY 4.0 gekennzeichnet. Die MIT-Freigabe des Quellcodes ist umgesetzt, soweit möglich. Fremdinhalte sind mit Quelle und jeweiliger Lizenz oder Freigabe ausgewiesen.

## Phase 4 · Praxis und virtuelle Inhalte ergänzen

### US-16 Eine Praxisaufgabe Schritt für Schritt durchführen

Als Studierende oder Studierender möchte ich eine Laboraufgabe an einer freigeschalteten Station öffnen, damit ich Material finde und den Ablauf selbstständig nachvollziehen kann.

**Soll · F-04, F-05, F-09, F-10, F-11**

- Eine Beispielaufgabe lässt sich an einer freigeschalteten Station auswählen und über ihren gedruckten Aufgaben-QR-Code direkt öffnen. Wird die Station deaktiviert, sperrt der Visitor-Modus auch den direkten Aufgabenaufruf.
- Vor dem ersten Arbeitsschritt sind Material, benötigte Werkzeuge und konkrete Lagerorte sichtbar.
- Vorbereitung, Durchführung und erforderliche Messungen oder Kontrollen erscheinen in der von der Redaktion festgelegten Reihenfolge. Vorherige Schritte lassen sich erneut aufrufen.
- Über die Bedienoberfläche im Admin-Modus lassen sich Material, Lagerorte und Schritte ohne Code pflegen, die Aufgabe in der Stationsvorschau prüfen und ihr QR-Code herunterladen.

**Optionaler Anwendungsfall im Hardware-Labor · Kann · F-11**

Als Studierende oder Studierender im Hardware-Labor möchte ich bei einem betreuten Modulbesuch die Schritte einer kleinen Aufgabe am Arbeitsplatz nachschlagen, damit ich sie während der Übung nachvollziehen kann.

- Die Lehrperson bereitet die Aufgabe für den Modulbesuch vor und stellt die Anleitung an der Station bereit.
- Die Anleitung beschreibt eine einzelne Aufgabe in kurzen Schritten und zeigt vor Beginn die benötigte Ausstattung. Die Lehrperson begleitet die Durchführung.

### US-17 An einem Plakat die Caesar-Chiffre ausprobieren

Als Besucherin oder Besucher des IT-Sicherheitslabors möchte ich ausgehend vom Plakat einen kurzen Text mit einer gewählten Verschiebung umwandeln, damit ich das Prinzip der Caesar-Chiffre nachvollziehen kann.

**Soll · F-02, F-04, F-05, F-12, F-19**

- Ein für das Plakat freigegebener Einstieg führt zur virtuellen Station. Bestehende weiterführende Links sind dort bei Bedarf sichtbar. Für den Einstieg ist geklärt, ob der vorhandene QR-Code weiterverwendet werden kann oder ein neuer Hinweis ergänzt wird.
- Das über US-24 eingebundene Caesar-Chiffre-Rad erklärt das unterstützte Alphabet. Besuchende können die Verschiebung am Rad einstellen und sehen das Ergebnis direkt. Die Umwandlung von `ABC` um drei ergibt `DEF`. Die Umwandlung von `XYZ` um drei ergibt `ABC`.
- Die virtuelle Station ist ohne sensible Laborhardware bedienbar. Wird sie deaktiviert, endet der Zugriff im Visitor-Modus gemäß US-11.

### US-18 Zu englischsprachigen Inhalten wechseln

Als internationaler Gast möchte ich eine Station bei verfügbarer Übersetzung auf Englisch ansehen können, damit ich die Navigation und die Stationsinformationen verstehe.

**Kann · F-07, F-09, F-13**

- Die Redaktion kann eine Station auf Deutsch veröffentlichen und später freiwillig eine englische Fassung ergänzen und freigeben.
- Sobald eine freigegebene englische Fassung vorliegt, können Besuchende auf derselben Station zwischen Deutsch und Englisch wechseln. In der englischen Ansicht erscheinen die zentralen Bedienelemente und die Stationsinhalte auf Englisch.
- Derselbe QR-Code führt bei beiden Sprachfassungen zur Station.

### US-24 Eine eigene Interaktion per Code einbinden

Als erstellende Person mit Programmierkenntnissen möchte ich eigenen Code im Admin-Modus in eine Station einfügen, damit ich individuelle Lerninhalte wie ein Caesar-Chiffre-Rad oder eine Aufgabe mit eigener Auswertungslogik bereitstellen kann.

**Soll · F-05, F-06, F-09, F-19**

- In einer eigenen Station lässt sich Code als zusätzlicher Inhalt einfügen, speichern, bearbeiten und entfernen. Ein eingefügtes Caesar-Chiffre-Rad lässt sich in der Stationsvorschau bedienen.
- Die Vorschau zeigt den gespeicherten Code. Bei einer freigeschalteten Station sind gespeicherte Änderungen direkt im Visitor-Modus wirksam. Nach dem Speichern einer Entfernung oder dem Deaktivieren der Station ist die Interaktion dort nicht mehr zugänglich.
- In Vorschau und Visitor-Modus läuft eingefügter Code isoliert vom Guide. Er kann weder auf die Sitzung zugreifen noch die Verwaltungsfunktionen des Guides aufrufen. Wenn der Code einen Fehler verursacht, bleiben Navigation und übrige Stationsinhalte bedienbar.

## Phase 5 · Geräte und räumliche Inhalte erproben

### US-19 Ein Gerät über seine API anbinden

Als laborverantwortliche Person möchte ich ein kompatibles Gerät im Admin-Modus über seine API anbinden, damit ich es einer Station zuordnen und ausgewählte Messwerte oder Aktionen freigeben kann.

**Kann · F-16, F-19, N-04, N-05**

- Zwei kompatible Geräte oder Geräte-Simulatoren mit unterschiedlichen API-Adressen und Operationen lassen sich nacheinander über die Bedienoberfläche registrieren. Die laufende Anwendung übernimmt beide Konfigurationen ohne Änderung ihres Quellcodes oder erneute Bereitstellung.
- Die Laborverantwortlichen können ein registriertes Gerät einer Station zuordnen und anhand seiner API-Beschreibung einzelne Messwerte und Aktionen freigeben. Ein frei programmierbares Element kann diese Operationen über dieselbe Schnittstelle des Guides ansprechen. Eine andere Station ohne Freigabe kann sie nicht nutzen.
- Gerätezugangsdaten verbleiben auf dem Server. Der Server prüft die Freigabe auch bei direkten Aufrufen seiner Schnittstelle und weist Anfragen für nicht freigegebene Operationen oder ungültige Aktionsparameter ab. Fehler der Geräte-API werden im Element erkennbar angezeigt.
- Die Dokumentation enthält das unterstützte Schnittstellenprofil und ein Beispiel für die Konfiguration eines Geräts.

### US-20 Messwerte live ablesen

Als Studierende oder Studierender möchte ich die Messwerte einer freigegebenen Station mit Einheit sehen, damit ich Veränderungen beim Experiment nachvollziehen kann.

**Kann · F-14, F-16, F-19**

- Ein frei programmierbares Element auf der Stationsseite zeigt den Messwert und die Einheit eines freigegebenen Geräts wie eines Ergometers oder eines Geräte-Simulators an. Bei neuen Messwerten aktualisiert sich die Anzeige.
- Eine Unterbrechung ist als Verbindungsfehler oder veralteter Messwert sichtbar. Nach Wiederverbindung werden aktuelle Werte wieder als solche angezeigt.
- Eine Anbindung personenbezogener Messwerte setzt einen eigenen dokumentierten Entscheid über Zweck, angezeigte Daten und Umgang mit Speicherung voraus.

### US-21 Eine freigegebene Geräteaktion ausführen

Als Besucherin oder Besucher möchte ich an einer freigegebenen Teststation eine vorgegebene Aktion auslösen, damit ich die Reaktion des Geräts nachvollziehen kann.

**Kann · F-05, F-15, F-16, F-19**

- Die Laborverantwortlichen haben Gerät, Aktion, Betriebsbedingungen und sicheren Stopp festgelegt. Der Stationsaufruf zeigt den aktuellen Verfügbarkeitszustand.
- In einer freigegebenen Sitzung kann ein frei programmierbares Element die vorgesehene Aktion über die Schnittstelle des Guides auslösen. Das Element zeigt Ausführung oder Fehler an. Der Server weist unzulässige Aktionen ab.
- Ein zweiter Aufruf kann keine gleichzeitige Steuerung übernehmen. Bei Verbindungsabbruch oder Sitzungsende greift der vereinbarte sichere Zustand.

### US-22 Eine ergänzende AR-Ansicht erproben

Als Besucherin oder Besucher möchte ich an einer geeigneten Station eine ergänzende AR-Ansicht öffnen, damit ich einen Aufbau oder Arbeitsschritt räumlich verstehen kann.

**Kann · F-17, P-04**

- Auf einem unterstützten Testgerät zeigt die Station für ein ausgewähltes Szenario ein räumliches Modell oder eine Schrittmarkierung.
- Bei fehlender Unterstützung oder abgelehnter Kamerafreigabe bleiben die wesentlichen Stationsinformationen als klassische Darstellung erreichbar.
- Für dieselbe Aufgabe sind klassischer Ablauf und AR-Variante dokumentiert. Beobachtungen zu Verständnis, Einstiegshürde und technischem Aufwand fließen in die Bewertung des Mehrwerts ein.

### US-23 Ein VR-Angebot vor Ort finden

Als Besucherin oder Besucher möchte ich am Smartphone erfahren, wie ich ein vorhandenes VR-Angebot nutze, damit ich den Wechsel zum Headset vor Ort nachvollziehen kann.

**Kann · F-05, F-18**

- Die freigeschaltete Stationsseite erklärt Standort, Voraussetzungen und Einstieg zum VR-Angebot.
- Die Demo lässt sich nach der Anleitung am vorgesehenen Headset starten. Wenn das Angebot vor Ort ausfällt, bleiben Einführung und Angaben zur Station im Guide erreichbar.
