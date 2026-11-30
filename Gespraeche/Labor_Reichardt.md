**Gesprächspartner:** Prof. Dr. Dirk Reichardt (Kickoff-Gespräch)

**Thema:** Integration des Laborführungssystems (Studienarbeit) in das Labor (Robotik, IoT, Elektronik & VR/AR)

### Herausforderungen und Rahmenbedingungen

* **Eingeschränkte persönliche Betreuung:** Dozierende können bei Führungen, Tagen der offenen Tür oder während des eigenständigen studentischen Arbeitens nicht durchgehend vor Ort anwesend sein.
* **Niedrigschwelliger Einstieg für diverse Zielgruppen:** Besucher, Interessierte und Studierende sollen das Labor eigenständig und ohne Installationshürde direkt über den Browser erkunden können.
* **Heterogene Hardware-Landschaft:** Das Labor umfasst sehr unterschiedliche Stationen – von klassischen Elektronik- und Lötplätzen über programmierbare IoT-Geräte und Sensoren bis hin zu VR-Headsets –, die verschiedene Interaktionsformen und teils eigene Schnittstellen/APIs erfordern.
* **Wartbarkeit ohne Programmieraufwand:** Neue Räume, Tische, Stationen, Inhalte sowie zugehörige QR-Codes müssen durch Dozierende eigenständig gepflegt und verwaltet werden können.

### Aktueller Stand im Labor

* **Roboter & IoT-Geräte:** Programmierbare Geräte wie Staubsaugerroboter mit offener API sowie Mini-Fahrzeuge.
* **Elektronik- & Lötbereich:** Arbeitsstationen mit Platinen, Strom-/Spannungsmessgeräten sowie beschrifteten Schachteln und Schubladen zur Lagerung von Bauteilen (z. B. für Bastel- und Montageprojekte wie das Löten eines LED-Tannenbaums).
* **Messstation Vitaldaten:** Smart- bzw. Messarmbänder zur Erfassung physiologischer Parameter wie Puls und Blutdruck.
* **Fahrrad-Station:** Trainings- und Ergometer-Fahrräder zur Erfassung von Tretleistung (Watt), Kadenz und Geschwindigkeit.
* **VR-/AR-Ecke:** VR-Brillen/Headsets im Raum für immersive Rundgänge und Simulationen.

### Ideen und Ansätze für die Integration

* **Basis-Modus (QR-Codes & Multimedia-Guide):** An Labortüren, Arbeitsstationen und Exponaten angebrachte QR-Codes öffnen direkt die passende Stationsseite in der Web-App – mit standortbezogenem Audioguide, Videos, Bildern, Hintergrundtexten, Datenblättern und Sicherheitshinweisen.
* **Aufgaben- & Projektmodus (Hands-on-Stationen):** Besucher und Studierende wählen konkrete Praxis- und Montageaufgaben aus (z. B. *„Löten eines LED-Tannenbaums“*). Die App verweist auf die realen Lagerorte der Bauteile im Raum (beschriftete Schachteln/Schubladen) und führt Schritt für Schritt durch Vorbereitung, Messung und Aufbau.
* **Direkte Gerätesteuerung & Live-Sensordaten:** Programmierbare Geräte wie Saugroboter oder Mini-Fahrzeuge lassen sich über APIs direkt aus der Web-App ansteuern (z. B. Fahrmuster starten oder Sensor-Reaktionen testen). Gleichzeitig können Messdaten von Vitaldaten-Armbändern, Ergometer-Fahrrädern und Strom-/Spannungsmessgeräten live in der Weboberfläche visualisiert und ausgewertet werden.
* **AR-/VR-Integration:** Einbindung der vorhandenen VR-Headsets im Raum sowie browserbasierte Augmented Reality (z. B. via WebXR), um virtuelle Messwerte, 3D-Modelle, nicht sichtbare Prozesse oder Schrittmarkierungen über der Smartphone-Kamera einzublenden.
* **Dozenten-Portal (CMS & QR-Code-Generierung):** Ein Administrationsbereich ermöglicht das dynamische Anlegen von Räumen, Stationen und multimedialen Inhalten, die automatische Generierung druckbarer QR-Codes auf Knopfdruck sowie die optionale Erweiterung durch eigene Steuerungs-Skripte und API-Endpunkte für Sondergeräte.
