# Web_FormularAbsenden

**Kategorie:** Web  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Füllt ein Webformular aus, sendet es ab und liest die Bestätigung.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_SeitenUrl` | String | URL bzw. Pfad des Formulars | `file:///C:/RPA/uipath-rpa-bausteine/bausteine/_testseiten/formular.html` |
| `in_Name` | String | Name (fiktiv) | `Erika Beispiel` |
| `in_Email` | String | E-Mail (fiktiv, z. B. @example.org) | `erika.beispiel@example.org` |
| `in_Betrag` | String | Betrag im deutschen Format | `1.234,56` |
| `in_Kommentar` | String | Freitext | `Testeingabe (fiktiv)` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Bestaetigung` | String | Text der Bestätigungsmeldung |

## Verwendete Aktivitäten

- Use Application/Browser
- Type Into
- Click
- Get Text
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.System.Activities | [24.10.10] |
| UiPath.UIAutomation.Activities | [24.10.14] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Web_FormularAbsenden.xaml`.

## Testseite

Lokale, fiktive HTML-Seite im Ordner [`bausteine/_testseiten`](../_testseiten/). Es werden keine echten Webseiten verwendet.
Voraussetzung: Chrome mit aktiver **UiPath-Browsererweiterung**; für `file://`-Seiten in den Erweiterungs-Details *Zugriff auf Datei-URLs zulassen* aktivieren.
Die Selektoren sind per HTML-ID von Hand geschrieben (z. B. `<webctrl id='benutzer' tag='INPUT' />`), weil ohne Windows keine Live-Erfassung möglich war. In Studio jedes Ziel einmal mit *Validate* bzw. *Indicate* bestätigen.

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Web_FormularAbsenden.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Web_FormularAbsenden.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Die Testseite sendet nichts an einen Server; sie zeigt die Bestätigung nur im Browser an.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
