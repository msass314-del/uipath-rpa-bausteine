# Excel_BereichLesen

**Kategorie:** Excel  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Liest einen Bereich (oder das ganze Blatt) einer Excel-Datei in eine DataTable.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Dateipfad` | String | Pfad der Excel-Datei | `Testdaten\Beispiel.xlsx` |
| `in_Blatt` | String | Blattname | `Daten` |
| `in_Bereich` | String | Bereich, z. B. "A1:C20"; leer = ganzes Blatt | – |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Daten` | DataTable | Gelesene Daten |

## Verwendete Aktivitäten

- Read Range Workbook (UiPath.Excel.Activities.ReadRange)
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Excel_BereichLesen.xaml`.

## Testdaten (fiktiv)

Werden von `tools/erzeuge_baustein_testdaten.py` erzeugt und liegen im Ordner `Testdaten/` (bzw. `Data/`).

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Excel_BereichLesen.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Excel_BereichLesen.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Read Range *Workbook* arbeitet dateibasiert und braucht kein installiertes Excel. Erwartung mit den Testdaten: 6 Zeilen, 3 Spalten.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
