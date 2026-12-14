# Excel_ZellenMarkieren

**Kategorie:** Excel  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Färbt einen Zellbereich ein, z. B. um auffällige Zeilen zu markieren.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Dateipfad` | String | Excel-Datei | `Testdaten\Beispiel.xlsx` |
| `in_Blatt` | String | Blattname | `Daten` |
| `in_Bereich` | String | Bereich, z. B. "A5:D5" | `A3:C3` |
| `in_Farbname` | String | Farbname nach System.Drawing.Color, z. B. "Yellow" | `Yellow` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| – | – | Keine Ausgabeargumente (Ergebnis: Datei bzw. Log) |

## Verwendete Aktivitäten

- Set Range Color Workbook (UiPath.Excel.Activities.SetRangeColor)
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Excel_ZellenMarkieren.xaml`.

## Testdaten (fiktiv)

Werden von `tools/erzeuge_baustein_testdaten.py` erzeugt und liegen im Ordner `Testdaten/` (bzw. `Data/`).

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Excel_ZellenMarkieren.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Excel_ZellenMarkieren.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Achtung: verändert die angegebene Datei. Für den Test vorher eine Kopie von `Testdaten\Beispiel.xlsx` anlegen oder danach mit `git checkout` zurücksetzen. Weitere Formatierungen (Schrift, Zahlenformat) bieten die modernen Excel-Aktivitaeten *Format Cells* innerhalb von *Use Excel File* (benötigen installiertes Excel).

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
