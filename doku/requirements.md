# Anforderungen an den interaktiven Labor-Guide

Der Labor-Guide verknüpft Laborstationen der DHBW Stuttgart, etwa Arbeitsplätze und Exponate, mit digitalen Informationen, Anleitungen und ausgewählten Interaktionen. Besuchende nutzen freigeschaltete Stationen ohne Konto. Erstellende können selbst ein Konto anlegen und die alltägliche Pflege ihrer Räume, Stationen und Inhalte über eine intuitive Bedienoberfläche ohne Programmierkenntnisse erledigen. Für individuelle Interaktionen sollen sie optional eigenen Code einfügen können, etwa für ein interaktives Caesar-Chiffre-Rad oder eine Aufgabe mit eigener Auswertungslogik.

## Quellen und Prioritäten

| Kürzel | Quelle und Beitrag |
| --- | --- |
| A | [Aufgabenbeschreibung](generelles/Aufgabe.md) für Zielgruppen, Technologiebewertung, Architektur, Prototyp, Evaluation und OER |
| K | [Kickoff](../Gespraeche/Kickoff.md) für Browserzugang, QR-Codes, Multimedia, Praxisaufgaben, Inhaltspflege und Geräteideen |
| R | [Gespräch mit Prof. Reichardt](../Gespraeche/Labor_Reichardt.md) für Elektronik, Robotik, IoT, VR und AR sowie die Pflege im Labor |
| I | [Gespräch mit Prof. Kötter](../Gespraeche/IT-Sicherheits_Labor_Koetter.md) für bestehende QR-Plakate, virtuelle Inhalte und die Caesar-Chiffre |
| S | [Gespräch mit Herrn Schneider](../Gespraeche/Hardware_Labor_Schneider.md) für betreute Modulbesuche, den Zeitrahmen bei Führungen und optionale Anleitungen im Hardware-Labor |
| B | [Besuchergespräch](../Gespraeche/Labor_Besucher.md) ist derzeit leer. Annahmen zur Besuchernutzung werden im Pilot überprüft. |
| E | Projektentscheidungen zu selbst angelegten Konten, zum Visitor-Modus ohne Konto, zur Freischaltung ganzer Stationen, zur Bedienoberfläche für die Inhaltspflege, zur optionalen Einbindung eigenen Codes und zur dynamischen Geräteanbindung |

**Muss** gehört zum vorgeschlagenen Mindestumfang des Prototyps oder der Studienarbeit. **Soll** ist als nächste Ausbaustufe eingeplant. **Kann** setzt einen eigenen Machbarkeitsentscheid voraus. Die Priorisierung ist ein Vorschlag auf Basis der Quellen. **Ableitung** kennzeichnet konkretisierte Anforderungen, die sich aus einem Nutzungsszenario oder einer Qualitätsanforderung ergeben.

Die Basis umfasst den mobilen Stationsaufruf, die redaktionelle Pflege und die durchgängige Erprobung im ausgewählten Pilotumfang. Die Standardsprache des Guides ist Deutsch. Als Arbeitshypothese dient eine Webanwendung mit QR-Codes gemäß den Gesprächen. Die begründete Technikentscheidung erfolgt im Vergleich nach P-01. Falls sich daraus ein anderer Einstieg oder eine andere Anwendungsform ergibt, werden die betroffenen Anforderungen und Stories vor der Umsetzung angepasst. Die [User Stories](userstorys.md) enthalten die Prüfkriterien und die Umsetzungsreihenfolge.

## Zielgruppen

| Zielgruppe | Nutzungsszenario |
| --- | --- |
| Studieninteressierte und Besuchergruppen | Eine Station vor Ort aufrufen, einen verständlichen Einstieg finden und eine freigegebene Anleitung oder Interaktion nutzen. |
| Studierende im Laborbetrieb | Sicherheitshinweise, Datenblätter, Material und Arbeitsschritte direkt an der Station nachschlagen. |
| Studierende im Hardware-Labor | Bei einem betreuten Modulbesuch bei Bedarf eine kurze, von der Lehrperson freigegebene Anleitung zu einer einzelnen Aufgabe nutzen. |
| Unternehmensvertretungen und Forschende | Demonstratoren, Forschungsprojekte und technische Hintergründe gezielt ansehen. |
| Internationale Gäste | Navigation und Stationsinformationen soweit verfügbar auf Englisch nutzen. |
| Erstellende, etwa Laborverantwortliche und Lehrende | Ein eigenes Konto anlegen und die eigenen Räume, Stationen und Medien im Admin-Modus pflegen. |
| Entwicklung und Betrieb | Das System bereitstellen, um neue Stationen oder Integrationen erweitern und an nachfolgende Studierende übergeben. |

## Funktionale Anforderungen

| ID | Priorität | Anforderung | Grundlage |
| --- | --- | --- | --- |
| F-01 | Muss | Der Guide muss Labore bzw. Räume mit zugeordneten Stationen abbilden. Eine Station muss eindeutig identifizierbar sein und Titel, Raumzuordnung und auf Wunsch eine Lageangabe wie Tisch oder Exponat enthalten. | A, K, R |
| F-02 | Muss | Ein QR-Code an einer Tür, einem Arbeitsplatz, einem Plakat oder Exponat muss im mobilen Browser direkt zum zugehörigen Raum oder zur freigeschalteten Station führen. Der Visitor-Modus muss ohne App-Installation, Konto oder Anmeldung nutzbar sein. | K, R, I, A, E |
| F-03 | Muss | Im Visitor-Modus müssen Raumseiten und freigeschaltete Stationen über die Übersicht und per Direktlink erreichbar sein. Raumseiten und Übersichten zeigen nur freigeschaltete Stationen. Bei einer ungültigen Adresse oder einer deaktivierten Station muss der Guide einen verständlichen Hinweis und einen Weg zur Übersicht anbieten. | K, R, I, A · Ableitung, E |
| F-04 | Muss | Eine Station muss Texte, Bilder oder Grafiken, Audio, Video sowie Dokumente oder weiterführende Links anzeigen können. Audio und Video werden von den Besuchenden gestartet und können pausiert werden. | K, R, I |
| F-05 | Muss | Erstellende müssen ihre eigenen Stationen im Admin-Modus jeweils als Ganzes freischalten und deaktivieren können. Mit der Freischaltung werden die Stationsinhalte im Visitor-Modus zugänglich. Bei einer deaktivierten Station muss der Server auch direkte Aufrufe der Station und ihrer Inhalte wie Anleitungen und gespeicherter Medien sperren. | E |
| F-06 | Muss | Erstellende müssen selbst ein Konto anlegen und sich damit im Admin-Modus anmelden können. Jedes Konto darf nur die eigenen Räume, Stationen und Inhalte verwalten. Der Server muss diese Zuordnung auch bei direkten Aufrufen von Verwaltungsseiten, Vorschauen und Schreibfunktionen prüfen. Der Visitor-Modus ist ohne Konto nutzbar. | K, R, E |
| F-07 | Muss | Erstellende müssen im Admin-Modus ohne Code eigene Räume und Stationen anlegen, bearbeiten und eigene Stationen eigenen Räumen zuordnen können. Freigeschaltete Stationen müssen bei Umbenennung oder Inhaltsänderung unter ihrer bisherigen Adresse erreichbar bleiben. | K, R · Ableitung zur Adressstabilität, E |
| F-08 | Muss | Erstellende müssen im Admin-Modus über die Bedienoberfläche ohne Code Texte und Links ihrer Stationen bearbeiten sowie Bilder, Audio, Videos und Dokumente zuordnen, austauschen oder entfernen können. Der Admin-Modus muss Rückmeldung geben, wenn ein Dateityp oder ein Upload abgelehnt wird. | K, R · Ableitung zur Fehlerbehandlung, E |
| F-09 | Muss | Erstellende müssen ihre Stationen vor der Freischaltung speichern und im Admin-Modus in der Vorschau ansehen können. Bei freigeschalteten Stationen sind gespeicherte Änderungen direkt im Visitor-Modus sichtbar. | K, R · Ableitung, E |
| F-10 | Muss | Erstellende müssen für ihre Räume und freigeschalteten Stationen einen druckbaren QR-Code erzeugen und herunterladen können. Der QR-Code muss die stabile Adresse der Ansicht im Visitor-Modus enthalten. | K, R, I, E |
| F-11 | Soll | Besuchende sollen Praxisaufgaben einer freigeschalteten Station auswählen oder per Aufgaben-QR-Code öffnen können. Aufgaben sollen Material und reale Lagerorte, Vorbereitung, Arbeitsschritte und erforderliche Kontrollen oder Messungen in sinnvoller Reihenfolge zeigen. Lehrende sollen solche Schritt-für-Schritt-Aufgaben über die Bedienoberfläche ohne Code pflegen und ihre QR-Codes herunterladen können. Eine kurze interaktive Anleitung für eine einzelne Aufgabe im Hardware-Labor ist ein optionaler Anwendungsfall (Kann). Die Lehrperson bereitet den Modulbesuch vor und betreut die Durchführung. | K, R, S, E |
| F-12 | Soll | Das IT-Sicherheitslabor soll an einem bestehenden Plakat anknüpfen und eine virtuelle Station mit einer interaktiven Caesar-Chiffre zum Ausprobieren anbinden können. | I |
| F-13 | Kann | Die Redaktion kann für jede Station freiwillig eine englische Fassung ergänzen. Besuchende können zur englischen Fassung wechseln, sobald sie freigegeben ist. Stationen können allein auf Deutsch veröffentlicht werden. | A · Ableitung aus der Zielgruppe internationale Gäste |
| F-14 | Kann | Eine freigegebene Station kann Live-Messwerte eines ausgewählten Geräts mit Einheit und erkennbarem Verbindungsstatus darstellen, etwa die Tretleistung eines Ergometers. Bei einer Unterbrechung muss der Zustand erkennbar sein. Personenbezogene Messwerte erhalten einen eigenen Freigabeentscheid vor einer Anbindung. | K, R · Ableitung zu Status und Freigabe |
| F-15 | Kann | An einer freigegebenen Teststation können Besuchende vorgegebene Geräteaktionen auslösen und Rückmeldung zu deren Ausführung erhalten. Das System muss die Freigabe durch die Laborverantwortlichen, zulässige Aktionen und die Nutzung eines Geräts durch jeweils eine Steuerungssitzung durchsetzen. Für die Station muss ein sicherer Stopp festgelegt sein. | K, R, I · Ableitung zum Betrieb |
| F-16 | Kann | Ein Gerät kann über eine dokumentierte API angebunden werden, die einem vom Guide unterstützten Schnittstellenprofil entspricht. Die Laborverantwortlichen sollen Geräte zur Laufzeit über die Bedienoberfläche registrieren, einer Station zuordnen und einzelne Messwerte oder Aktionen freigeben können. Dazu erfasst der Guide die API-Adresse und eine Beschreibung der verfügbaren Operationen einschließlich ihrer Ein- und Ausgaben. Für ein weiteres kompatibles Gerät sind weder Änderungen am Anwendungscode noch eine erneute Bereitstellung des Guides erforderlich. Der Server verwaltet die Zugangsdaten, ruft nur freigegebene Geräte-APIs auf und prüft stationsbezogene Freigaben und Aktionsparameter. | K, R, A · Ableitung zur Erweiterbarkeit, E |
| F-17 | Kann | Eine ausgewählte Station kann ergänzende AR-Inhalte wie ein Modell oder Schrittmarkierungen anbieten. Die Kerninformationen müssen auch bei fehlender Geräteunterstützung oder verweigerter Kamerafreigabe erreichbar bleiben. | A, K, R · Ableitung zum Rückfall |
| F-18 | Kann | Eine freigeschaltete Station kann zu einem VR-Angebot am vorhandenen Headset führen. Besuchende sollen am Smartphone Voraussetzungen und Ablauf sehen können. | K, R · Ableitung zum Einstieg, E |
| F-19 | Soll | Erstellende sollen im Admin-Modus eigenen Code als optionalen interaktiven Inhalt einer eigenen Station einfügen, in der Vorschau ausprobieren, bearbeiten und entfernen können. Beispiele sind ein interaktives Caesar-Chiffre-Rad und eine Aufgabe mit eigener Auswertungslogik. Gespeicherter Code wird im Visitor-Modus mit der Station freigeschaltet. Änderungen an einer freigeschalteten Station sind direkt nach dem Speichern sichtbar. Der eingefügte Code läuft im Browser isoliert vom Guide, ohne Zugriff auf seine Sitzung oder Verwaltungsfunktionen. Bei einem Fehler bleiben die übrigen Stationsinhalte nutzbar. Wenn die Geräteanbindung nach F-16 umgesetzt ist, können dieselben Elemente über eine einheitliche Schnittstelle des Guides freigegebene Messwerte darstellen und freigegebene Aktionen auslösen. Die Gerätezugangsdaten verbleiben auf dem Server. | E, I · Anwendungsbeispiel Caesar-Chiffre |

## Qualitätsanforderungen

| ID | Priorität | Anforderung | Grundlage |
| --- | --- | --- | --- |
| N-01 | Muss | Der öffentliche Kernablauf muss in den für den Piloten festgelegten mobilen Browsern funktionieren. Die Referenz umfasst mindestens ein Android- und ein iOS-Gerät. Stationsseiten müssen im Hochformat ohne horizontales Scrollen des Seiteninhalts nutzbar sein. | A, K, R · Ableitung zur Testabdeckung |
| N-02 | Muss | Der Guide muss zentrale Navigation und Bedienelemente mit verständlichen Beschriftungen und sichtbarem Tastaturfokus anbieten. | A, K · Ableitung aus Benutzerfreundlichkeit und heterogenen Zielgruppen |
| N-03 | Muss | Stationsname, Orientierung und wesentliche Textinformationen müssen bei langsamer Verbindung vor großen Medien nutzbar sein. Wenn Medien ausfallen, muss die Station mit Textinhalt bedienbar bleiben und den Fehler am Medium anzeigen. | A, K · Ableitung für den mobilen Laborbetrieb |
| N-04 | Muss | Für die öffentliche Informationsnutzung sind weder ein Nutzerkonto noch die Eingabe personenbezogener Daten erforderlich. Betriebsgeheimnisse wie Zugangsdaten dürfen nicht an den Browser ausgeliefert werden. Der Pilot muss über HTTPS erreichbar sein. | A, K, I · Ableitung für den Betrieb |
| N-05 | Muss | Die Architektur muss Inhalte von der technischen Umsetzung trennen. Weitere Räume, Stationen und Inhalte müssen mit den vorhandenen Strukturen umsetzbar sein. Verantwortlichkeiten und Schnittstellen für künftige Interaktionen müssen dokumentiert sein. | A, K, R |
| N-06 | Muss | Redaktionelle Änderungen müssen einen Neustart überdauern. Für den Pilotbetrieb müssen die Wiederherstellung einer Sicherung und die Wiederverwendung vorhandener QR-Codes nachvollziehbar erprobt werden. | A, K, R · Ableitung zur Wartbarkeit |
| N-07 | Muss | Der Pilotbetrieb muss im vorgesehenen Zugangsnetz den öffentlichen Stationsaufruf sowie die Registrierung und Anmeldung für Erstellende ermöglichen. Die Betriebsdokumentation muss Einrichtung, Konfiguration, Medienablage, Aktualisierung und Zuständigkeiten beschreiben. | A, K, R · Ableitung zur Hochschulintegration, E |
| N-08 | Muss | Die Bedienoberfläche im Admin-Modus muss die regelmäßigen Arbeitsschritte für Erstellende verständlich auffindbar machen. Dazu gehören das Anlegen und Bearbeiten von Räumen und Stationen, die Pflege von Texten und Medien, die Vorschau, die Freischaltung und der QR-Code-Download. Verständliche Beschriftungen und Rückmeldungen unterstützen die Bedienung. | E · Ableitung zur Benutzerfreundlichkeit |

## Anforderungen an die Studienarbeit

| ID | Priorität | Anforderung | Grundlage |
| --- | --- | --- | --- |
| P-01 | Muss | Den Stand der Technik zu digitalen Führungen und objektbezogener Assistenz untersuchen. Identifikationstechnologien wie QR, NFC, Beacons oder Bilderkennung sowie geeignete Anwendungsformen vergleichen. Die Auswahl anhand von Benutzerfreundlichkeit, Laborbedingungen, technischer Umsetzbarkeit, Wartbarkeit und Erweiterbarkeit begründen. | A, K, R, I |
| P-02 | Muss | Eine Gesamtarchitektur mit Stationsidentifikation, Inhaltsbereitstellung, Redaktion, Betrieb und Erweiterungspunkten dokumentieren. Die Entscheidungen zu Verfügbarkeit im Hochschulnetz, Datenhaltung, Medien und Zugriffsrechten festhalten. | A, K, R, I |
| P-03 | Muss | Einen durchgängigen Prototypen mit realen, freigegebenen Beispielstationen aus dem vereinbarten Pilotumfang bereitstellen. Eine Veröffentlichung aus der Redaktion und der mobile Aufruf vor Ort müssen zusammen demonstrierbar sein. | A, K, R, I |
| P-04 | Muss | Den Prototyp anhand dokumentierter Aufgaben und Kriterien auf Benutzerfreundlichkeit, technische Umsetzbarkeit, Wartbarkeit und Akzeptanz evaluieren. Abgedeckte Zielgruppen, Ergebnisse, Grenzen und daraus abgeleitete Verbesserungen dokumentieren. | A |
| P-05 | Muss | Den Stand so übergeben, dass nachfolgende Studierende ihn betreiben und erweitern können. Eigene freigegebene Dokumentationen, Grafiken und sonstige Inhalte für CC BY 4.0 vorbereiten und den Quellcode nach Möglichkeit unter MIT bereitstellen. Fremdinhalte mit ihrer jeweiligen Lizenz und Quellenangabe ausweisen. | A |

## Offene Entscheidungen

| Entscheidung | Arbeitsannahme und Abschluss |
| --- | --- |
| Pilotlabore, Stationen und Inhalte | Als Kandidaten dienen eine freigegebene Station bei Reichardt und ein Plakat- oder virtuelles Szenario bei Kötter. Vor der Bestückung des Piloten legen die Laborverantwortlichen die nutzbaren Stationen, Medien und Beschilderung fest. Exponate, die Prof. Kötter persönlich betreut, werden nur in seiner Anwesenheit ausgelegt. Das Hardware-Labor hat für den Pilot eine niedrige Priorität. Modulbesuche sind bereits betreut, und bei Führungen oder am Tag der offenen Tür bleibt wenig Zeit für praktische Übungen. |
| Technik und Hochschulbetrieb | QR und Web sind der Ausgangspunkt für P-01. Zieladresse, Netzverfügbarkeit, Hosting und Umgang mit bestehenden Plakat-QR-Codes werden vor dem Druck bzw. der Bereitstellung je Pilotstandort geklärt. |
| Schnittstellenprofil für Geräte | Vor der Geräteerprobung festlegen, welche API-Protokolle, Beschreibungsformate und Authentifizierungsarten der Guide unterstützt. Als Grundlage kommen [OpenAPI](https://spec.openapis.org/oas/v3.1) für HTTP-APIs und [W3C Web of Things Thing Description](https://www.w3.org/TR/wot-thing-description/) für die Beschreibung von Geräteeigenschaften und Aktionen infrage. |
| Priorität der Erweiterungen | Für den Ausbau zuerst eine Praxisanleitung und den virtuellen Caesar-Demonstrator prüfen. Englische Stationsfassungen können bei Bedarf ergänzt werden. Geräte, VR und AR werden anhand der Freigabe, Verfügbarkeit und des erwarteten Mehrwerts ausgewählt. |
| Besuchernutzung und Erfolgskriterien | Besucherverhalten und Inhaltsbedarf werden mit Testpersonen überprüft. Vor der Evaluation die vertretenen Zielgruppen, Aufgaben und Bewertungskriterien festlegen. |
