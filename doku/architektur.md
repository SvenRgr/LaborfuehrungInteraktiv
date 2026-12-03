# Architektur
## Zugriff auf Räume und Stationen

Der Visitor-Modus ist ohne Konto und Anmeldung nutzbar. Eine Raumseite zeigt die freigeschalteten Stationen dieses Raums. Der Server prüft den Stationsstatus auch bei Direktaufrufen der Station und ihrer Inhalte.

Erstellende legen ihr Konto selbst an und melden sich für den Admin-Modus an. Die von ihnen angelegten Räume und Stationen sind ihrem Konto zugeordnet. Der Server prüft bei jedem Verwaltungszugriff, ob die angefragten Räume, Stationen und Inhalte dem angemeldeten Konto gehören. Erstellende schalten ihre Stationen einzeln für den Visitor-Modus frei.

## Gemeinsame Stationsseite

Eine Stationsvorlage zeigt den Titel, den Link zum Raum und darunter eine einspaltige Liste von Modulen. Alle drei Ansichten verwenden dieselbe Vorlage. Die Ansicht bestimmt, welche Fassung geladen wird und welche Bearbeitungsfunktionen sichtbar sind.

| Ansicht | Fassung | Bedienung |
| --- | --- | --- |
| Visitor | Zuletzt veröffentlichte Fassung einer freigeschalteten Station | Inhalte lesen, Medien abspielen, Links öffnen und interaktive Module bedienen. |
| Admin · Bearbeiten | Entwurf | Stationskopf und Module bearbeiten, Entwurf speichern und veröffentlichen. |
| Admin · Vorschau | Gespeicherter Entwurf | Stationsseite wie im Visitor-Modus nutzen. Eine Leiste kennzeichnet die Entwurfsvorschau und führt zurück zum Editor. |

```text
Admin · Bearbeiten                 Visitor / Admin · Vorschau
+-------------------------------+  +-------------------------------+
| Entwurf speichern | Vorschau  |  | Zurück zum Raum               |
| Veröffentlichen               |  | Stationstitel                 |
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

| Modul | Editor | Stationsansicht |
| --- | --- | --- |
| Rich-Text | Formatierter Text mit Überschriften, Listen und Links | Formatierter Text |
| Bild | Datei, Alternativtext und optionale Bildunterschrift | Bild und optionale Bildunterschrift |
| Audio | Titel und Audiodatei | Audioplayer mit Start und Pause |
| Video | Titel und Videodatei | Videoplayer mit Start und Pause |
| Dokument oder Link | Anzeigetext und Dokumentdatei oder Zieladresse | Link zum Öffnen |
| Code-Modul | Titel, HTML, CSS und JavaScript. Bei Geräteanbindung können freigegebene Operationen ausgewählt werden. | Bedienbare Interaktion an ihrer Position im Modulstapel. |

Ein abgelehnter Upload wird am betroffenen Modul angezeigt. Beim Speichern bleiben Modultyp, Inhalt beziehungsweise Medienverweis und Reihenfolge im Entwurf erhalten. Beim Veröffentlichen übernimmt die öffentliche Fassung den gesamten Modulstapel einschließlich seiner Reihenfolge. Die öffentliche Stationsadresse bleibt dabei gleich.

### Eigene Interaktionen und Geräte-APIs

Über **Modul hinzufügen → Code-Modul** legen Erstellende eine eigene Interaktion an. In der Vorschau können sie den gespeicherten Entwurf ausprobieren. Im Visitor-Modus erscheint die veröffentlichte Interaktion, etwa ein bedienbares Caesar-Chiffre-Rad. Der Modulcode läuft in beiden Ansichten vom Guide isoliert. Die Sitzung und die Verwaltungsfunktionen bleiben für ihn unzugänglich. Bei einem Modulfehler bleiben die übrigen Inhalte bedienbar.

Ein Caesar-Chiffre-Rad kann vollständig im Browser laufen. Ist eine Geräteanbindung eingerichtet, kann ein Modul über die Schnittstelle des Guides freigegebene Messwerte abrufen oder Aktionen anfragen. Der Server prüft die Stationsfreigabe, die freigegebene Operation und ihre Parameter. Für Steuerbefehle prüft er zusätzlich die aktive Steuerungssitzung. Anschließend spricht der Server die Geräte-API an. Die Zugangsdaten bleiben auf dem Server.

## Technischer Entwurf mit Django

Eine Django-Webanwendung bedient Visitor- und Admin-Modus. Ihre Views wählen die passende Stationsfassung und rendern die Seite als HTML. Der Editor ist Teil dieser Anwendung und verwendet Django-Konten und Sitzungen. JavaScript ergänzt gezielt den Rich-Text-Editor und die Bedienung des Modulstapels. [Django-URL-Konfiguration](https://docs.djangoproject.com/en/5.2/topics/http/urls/) · [Django-Templates](https://docs.djangoproject.com/en/5.2/topics/templates/) · [Django-Authentifizierung](https://docs.djangoproject.com/en/5.2/topics/auth/default/)

### Views und Templates

| Beispielpfad | Aufgabe der Django-View |
| --- | --- |
| `/raeume/<raum-id>/` | Den Raum mit seinen freigeschalteten Stationen anzeigen. |
| `/stationen/<station-id>/` | Die Freigabe prüfen und die veröffentlichte Fassung anzeigen. Der Stations-QR-Code enthält diese Adresse. |
| `/redaktion/stationen/<station-id>/` | Anmeldung und Kontozuordnung prüfen. Den Entwurf mit Editierfunktionen anzeigen. |
| `/redaktion/stationen/<station-id>/vorschau/` | Dieselben Rechte prüfen und den gespeicherten Entwurf im Layout des Visitor-Modus anzeigen. |
| `/stationen/<station-id>/medien/<medium-id>/` | Prüfen, ob die Station freigeschaltet ist und die veröffentlichte Fassung das Medium referenziert. Die Datei aus dem privaten S3-Speicher ausliefern. Für die Entwurfsvorschau gilt ein eigener geschützter Medienpfad. |

Alle drei Stationsansichten rendern `station_detail.html`. Je nach Modultyp bindet das Template ein passendes Teiltemplate ein, etwa für Text, Audio oder Video. Die Redaktions-View ergänzt die Bearbeitungsleiste und die Modulaktionen. Schreibzugriffe laufen über serverseitig validierte Formulare mit CSRF-Schutz und eigener Rechteprüfung. [Django-Templates](https://docs.djangoproject.com/en/5.2/topics/templates/)

### Datenmodell und Veröffentlichung

| Modell | Inhalt und Beziehungen |
| --- | --- |
| Konto und Raum | Ein Raum ist einem Konto zugeordnet und hat eine stabile öffentliche ID. |
| Station | Gehört zu einem Raum und hat eine stabile öffentliche ID, einen Freigabestatus und Verweise auf den Entwurf und die zuletzt veröffentlichte Fassung. |
| Stationsfassung | Enthält Titel, optionale Lageangabe und die Module dieser Fassung. |
| Modul | Enthält Typ, Position und typabhängige Inhalte. Medienmodule referenzieren einen Mediendatensatz. |
| Medium | Speichert S3-Objektschlüssel und Dateimetadaten in PostgreSQL. Die Datei liegt im privaten S3-Speicher. Ein Dateiaustausch erhält einen neuen Objektschlüssel, damit ältere Fassungen ihre Dateien behalten. |

Beim Veröffentlichen erstellt Django aus dem gespeicherten Entwurf eine eigenständige Fassung mit allen Modulen in ihrer Reihenfolge. Eine Datenbanktransaktion legt die Fassung an und setzt den öffentlichen Verweis zusammen mit dem Freigabestatus. Beim Deaktivieren entfällt die Freigabe. Öffentliche Views prüfen sie beim nächsten Seiten- oder Medienabruf. Der Entwurf bleibt für das zugeordnete Konto bearbeitbar. [Django-Transaktionen](https://docs.djangoproject.com/en/5.2/topics/db/transactions/)

### Code-Module und Gerätezugriff

Für Code-Module rendert das Teiltemplate einen isolierten Frame. Django liefert den Modulinhalt getrennt von der Stationsseite aus und prüft je nach Ansicht die Freigabe oder die Berechtigung für den Entwurf. Eine optionale Geräteanbindung erhält einen eigenen Django-Endpunkt. Dieser akzeptiert stationsbezogen freigegebene Operationen und ruft die Geräte-API serverseitig auf.
