# Excel_BereichSchreiben

**Kategorie:** Excel  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Schreibt eine DataTable ab einer Startzelle in ein Excel-Blatt.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Dateipfad` | String | Zieldatei (wird angelegt) | `Ausgabe\Excel_BereichSchreiben.xlsx` |
| `in_Blatt` | String | Blattname (wird angelegt) | `Ergebnis` |
| `in_Startzelle` | String | Startzelle, z. B. "A1" | `A1` |
| `in_Daten` | DataTable | Zu schreibende Daten; leer = Beispieldaten | – |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| – | – | Keine Ausgabeargumente (Ergebnis: Datei bzw. Log) |

## Verwendete Aktivitäten

- Write Range Workbook
- Read CSV (nur Beispieldaten)
- Create Folder
- Assign
- If
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Excel_BereichSchreiben.xaml`.

## Testdaten (fiktiv)

Werden von `tools/erzeuge_baustein_testdaten.py` erzeugt und liegen im Ordner `Testdaten/` (bzw. `Data/`).

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Excel_BereichSchreiben.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Excel_BereichSchreiben.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
