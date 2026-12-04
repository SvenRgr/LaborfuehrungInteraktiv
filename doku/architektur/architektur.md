# Architektur
## Zugriff auf Räume und Stationen

Der Visitor-Modus ist ohne Konto und Anmeldung nutzbar. Eine Raumseite zeigt die freigeschalteten Stationen dieses Raums. Der Server prüft den Stationsstatus auch bei Direktaufrufen der Station und ihrer Inhalte.

Erstellende legen ihr Konto selbst an und melden sich für den Admin-Modus an. Die von ihnen angelegten Räume und Stationen sind ihrem Konto zugeordnet. Der Server prüft bei jedem Verwaltungszugriff, ob die angefragten Räume, Stationen und Inhalte dem angemeldeten Konto gehören. Erstellende schalten ihre Stationen einzeln für den Visitor-Modus frei.

## Gemeinsame Stationsseite

Eine Stationsvorlage zeigt den Titel, den Link zum Raum und darunter eine einspaltige Liste von Modulen. Alle drei Ansichten verwenden dieselbe Vorlage und dieselben gespeicherten Stationsinhalte. Bei freigeschalteten Stationen werden Änderungen direkt nach dem Speichern im Visitor-Modus sichtbar.

| Ansicht | Zugriff und Bedienung |
| --- | --- |
| Visitor | Freigeschaltete Stationen lesen, Medien abspielen, Links öffnen und interaktive Module bedienen. |
| Admin · Bearbeiten | Eigene Stationen und deren Module bearbeiten, speichern, freischalten und deaktivieren. |
| Admin · Vorschau | Gespeicherte Inhalte eigener Stationen im Layout des Visitor-Modus ansehen. Eine Leiste führt zurück zum Editor. |

```text
Admin · Bearbeiten                 Visitor / Admin · Vorschau
+-------------------------------+  +-------------------------------+
| Speichern | Vorschau          |  | Zurück zum Raum               |
| Freischalten / Deaktivieren    |  | Stationstitel                 |
| Zurück zum Raum               |  | Einführung                    |
| Stationstitel [Bearbeiten]    |  | Text der Einführung           |
|                               |  |                               |
| Einführung   [Bearbeiten] [⋯] |  | Audio                         |
| Text der Einführung           |  | [Abspielen]                   |
| Code-Modul   [Bearbeiten] [⋯] |  | Caesar-Chiffre                |
| Caesar-Chiffre                 |  | [Rad einstellen]              |
| + Modul hinzufügen            |  |                               |
|                               |  | Video                         |
| Audio        [Bearbeiten] [⋯] |  | [Abspielen]                   |
| [Abspielen]                   |  |                               |
| Video        [Bearbeiten] [⋯] |  |                               |
| [Abspielen]                   |  |                               |
| + Modul hinzufügen            |  |                               |
+-------------------------------+  +-------------------------------+
```

### Module bearbeiten

**Modul hinzufügen** öffnet die Typauswahl. Erstellende fügen Module zwischen vorhandenen Modulen oder am Ende ein. Jeder Typ kann mehrfach vorkommen. **Bearbeiten** öffnet die passenden Eingabefelder im gewählten Modul. Im Modulmenü stehen **Nach oben**, **Nach unten** und **Entfernen** zur Verfügung.

Das Feld `type` in `StationContent` nimmt einen Wert aus `StationContentType` an. Django prüft beim Speichern, ob das JSON-Objekt `content` die passenden Felder enthält. Die JSON-Felder in der Tabelle sind Zeichenketten.

| Modul | `type` | Pflichtfelder in `content` | Optionale Felder in `content` | Datei über `media_id` | Stationsansicht |
| --- | --- | --- | --- | --- | --- |
| Rich-Text | `rich_text` | `html` für formatierten Text | – | – | Formatierter Text mit Überschriften, Listen und Links |
| Bild | `image` | `alt_text` | `caption` | Bilddatei | Bild mit optionaler Bildunterschrift |
| Audio | `audio` | `title` | – | Audiodatei | Audioplayer mit Start und Pause |
| Video | `video` | `title` | – | Videodatei | Videoplayer mit Start und Pause |
| Dokument | `document` | `label` | – | Dokumentdatei | Link zum Öffnen der Datei |
| Link | `link` | `label`, `url` | – | – | Link zur angegebenen Zieladresse |
| Code-Modul | `code` | `title` und mindestens ein nicht leeres Feld aus `html`, `css`, `javascript` | Übrige Codefelder | – | Bedienbare Interaktion im isolierten Frame |

Bei einer Geräteanbindung kann die Redaktion für Code-Module zusätzlich freigegebene Operationen auswählen.

Ein abgelehnter Upload wird am betroffenen Modul angezeigt. Beim Speichern werden Modultyp, Inhalt beziehungsweise Medienverweis und Reihenfolge direkt an der Station gespeichert. Die öffentliche Stationsadresse bleibt bei Änderungen gleich.

### Eigene Interaktionen und Geräte-APIs

Über **Modul hinzufügen → Code-Modul** legen Erstellende eine eigene Interaktion an. In der Vorschau können sie das gespeicherte Modul ausprobieren. Bei einer freigeschalteten Station steht die gespeicherte Interaktion auch im Visitor-Modus bereit, etwa als bedienbares Caesar-Chiffre-Rad. Der Modulcode läuft in beiden Ansichten vom Guide isoliert. Die Sitzung und die Verwaltungsfunktionen bleiben für ihn unzugänglich. Bei einem Modulfehler bleiben die übrigen Inhalte bedienbar.

Ein Caesar-Chiffre-Rad kann vollständig im Browser laufen. Ist eine Geräteanbindung eingerichtet, kann ein Modul über die Schnittstelle des Guides freigegebene Messwerte abrufen oder Aktionen anfragen. Der Server prüft die Stationsfreigabe, die freigegebene Operation und ihre Parameter. Für Steuerbefehle prüft er zusätzlich die aktive Steuerungssitzung. Anschließend spricht der Server die Geräte-API an. Die Zugangsdaten bleiben auf dem Server.

## Technischer Entwurf mit Django

Eine Django-Webanwendung bedient Visitor- und Admin-Modus. Ihre Views prüfen den Zugriff, laden die gespeicherten Stationsinhalte und rendern die Seite als HTML. Der Editor ist Teil dieser Anwendung und verwendet Django-Konten und Sitzungen. JavaScript ergänzt gezielt den Rich-Text-Editor und die Bedienung des Modulstapels. [Django-URL-Konfiguration](https://docs.djangoproject.com/en/5.2/topics/http/urls/) · [Django-Templates](https://docs.djangoproject.com/en/5.2/topics/templates/) · [Django-Authentifizierung](https://docs.djangoproject.com/en/5.2/topics/auth/default/)

### Views und Templates

| Beispielpfad | Aufgabe der Django-View |
| --- | --- |
| `/raeume/<raum-id>/` | Den Raum mit seinen freigeschalteten Stationen anzeigen. |
| `/stationen/<station-id>/` | Die Freigabe prüfen und die gespeicherten Inhalte anzeigen. Der Stations-QR-Code enthält diese Adresse. |
| `/redaktion/stationen/<station-id>/` | Anmeldung und Kontozuordnung prüfen. Die Station mit Bearbeitungsfunktionen anzeigen. |
| `/redaktion/stationen/<station-id>/vorschau/` | Dieselben Rechte prüfen und die gespeicherten Inhalte im Layout des Visitor-Modus anzeigen. |
| `/stationen/<station-id>/medien/<medium-id>/` | Prüfen, ob die Station freigeschaltet ist und eines ihrer Module das Medium referenziert. Die Datei aus dem privaten S3-Speicher ausliefern. Für die redaktionelle Vorschau gilt ein eigener geschützter Medienpfad. |

Alle drei Stationsansichten rendern `station_detail.html`. Je nach Modultyp bindet das Template ein passendes Teiltemplate ein, etwa für Text, Audio oder Video. Die Redaktions-View ergänzt die Bearbeitungsleiste und die Modulaktionen. Schreibzugriffe laufen über serverseitig validierte Formulare mit CSRF-Schutz und eigener Rechteprüfung. [Django-Templates](https://docs.djangoproject.com/en/5.2/topics/templates/)

### Datenmodell und Freischaltung

| Modell | Inhalt und Beziehungen |
| --- | --- |
| Konto und Raum | Ein Raum ist einem Konto zugeordnet und hat eine stabile öffentliche ID. |
| Station | Gehört zu einem Raum und enthält Titel, optionale Lageangabe, eine stabile öffentliche ID und den Freigabestatus `is_published`. |
| Modul | Gehört direkt zu einer Station und enthält Typ, Position und typabhängige Inhalte. Die Position ist innerhalb der Station eindeutig. Medienmodule referenzieren einen Mediendatensatz. |
| Medium | Speichert S3-Objektschlüssel und Dateimetadaten in PostgreSQL. Die Datei liegt im privaten S3-Speicher. Ein Dateiaustausch erhält einen neuen Objektschlüssel. |

Beim Freischalten setzt Django `is_published` auf wahr. Beim Deaktivieren setzt Django den Wert auf falsch. Öffentliche Views prüfen ihn bei Seiten- und Medienabrufen. Erstellende können ihre Station unabhängig vom Freigabestatus bearbeiten und in der Vorschau öffnen.

### Code-Module und Gerätezugriff

Für Code-Module rendert das Teiltemplate einen isolierten Frame. Django liefert den Modulinhalt getrennt von der Stationsseite aus und prüft je nach Ansicht die Freigabe oder die Kontozuordnung der Station. Eine optionale Geräteanbindung erhält einen eigenen Django-Endpunkt. Dieser akzeptiert stationsbezogen freigegebene Operationen und ruft die Geräte-API serverseitig auf.
