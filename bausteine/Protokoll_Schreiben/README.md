# Protokoll_Schreiben

**Kategorie:** Fehler/Log  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Schreibt eine Protokollzeile (Zeitstempel;Level;Kontext;Nachricht) in eine Datei und ins UiPath-Log.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Protokollpfad` | String | Protokolldatei (CSV mit Semikolon, wird angelegt) | `Ausgabe\Protokoll.csv` |
| `in_Level` | String | Info, Warn oder Error | `Info` |
| `in_Kontext` | String | z. B. Prozess-/Schrittname | `Protokoll_Schreiben` |
| `in_Nachricht` | String | Meldungstext | `Testeintrag (fiktiv)` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| – | – | Keine Ausgabeargumente (Ergebnis: Datei bzw. Log) |

## Verwendete Aktivitäten

- Path Exists
- Append Line
- Assign
- Switch
- Log Message
- Create Folder

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Protokoll_Schreiben.xaml`.

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Protokoll_Schreiben.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Protokoll_Schreiben.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Keine personenbezogenen Daten oder Passwörter protokollieren. Die Datei ist ein einfaches CSV mit Semikolon und lässt sich in Excel öffnen.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
