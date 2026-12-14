# Web_Login

**Kategorie:** Web  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Meldet sich an einem (lokalen, fiktiven) Webportal an.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_PortalUrl` | String | URL bzw. Pfad der Login-Seite | `file:///C:/RPA/uipath-rpa-bausteine/bausteine/_testseiten/login.html` |
| `in_Benutzer` | String | Benutzername | `demo` |
| `in_Passwort` | SecureString | Passwort als SecureString (z. B. aus Get Credential) | – |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Angemeldet` | Boolean | True, wenn die Willkommensmeldung erscheint |

## Verwendete Aktivitäten

- Use Application/Browser (NApplicationCard)
- Type Into (NTypeInto, Text und SecureText)
- Click (NClick)
- Get Text (NGetText)
- Assign
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.System.Activities | [24.10.10] |
| UiPath.UIAutomation.Activities | [24.10.14] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Web_Login.xaml`.

## Testseite

Lokale, fiktive HTML-Seite im Ordner [`bausteine/_testseiten`](../_testseiten/). Es werden keine echten Webseiten verwendet.
Voraussetzung: Chrome mit aktiver **UiPath-Browsererweiterung**; für `file://`-Seiten in den Erweiterungs-Details *Zugriff auf Datei-URLs zulassen* aktivieren.
Die Selektoren sind per HTML-ID von Hand geschrieben (z. B. `<webctrl id='benutzer' tag='INPUT' />`), weil ohne Windows keine Live-Erfassung möglich war. In Studio jedes Ziel einmal mit *Validate* bzw. *Indicate* bestätigen.

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Web_Login.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Web_Login.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Das Passwort kommt als SecureString herein (z. B. aus *Get Credential*). Im Test ohne Orchestrator kann es im Aufrufer mit `New System.Net.NetworkCredential("", "demo1234").SecurePassword` erzeugt werden (fiktives Demo-Passwort der Testseite). Der Browser bleibt geöffnet (CloseMode Never), damit Folgeschritte weiterarbeiten können.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
