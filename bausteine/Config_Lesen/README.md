# Config_Lesen

**Kategorie:** Konfiguration  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Liest Einstellungen aus Config.xlsx (Spalten Name/Value) in ein Dictionary - Muster wie im REFramework, eigene Umsetzung.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_ConfigPfad` | String | Pfad der Config.xlsx | `Data\Config.xlsx` |
| `in_Blaetter` | String[] | Zu lesende Blätter | `[{"Settings", "Constants"}]` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Config` | Dictionary(String, Object) | Name -> Wert (Gross-/Kleinschreibung egal) |

## Verwendete Aktivitäten

- Read Range Workbook
- For Each
- For Each Row
- Assign (Dictionary-Indexer)
- If
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Config_Lesen.xaml`.

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Config_Lesen.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Config_Lesen.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Muster angelehnt an *InitAllSettings.xaml* aus dem REFramework (github.com/UiPath/ReFrameWork, MIT-Lizenz). Es wurde KEIN Code kopiert; der Baustein ist eine eigene, verkleinerte Umsetzung. Orchestrator-Assets werden bewusst nicht gelesen - dafuer im Aufrufer *Get Asset* / *Get Credential* verwenden. Passwörter gehören nie in die Config.xlsx. Erwartung mit den Testdaten: 5 Einträge.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

Das Muster (Blätter *Settings*/*Constants*, Spalten *Name*/*Value*, Dictionary) ist an das [REFramework](https://github.com/UiPath/ReFrameWork) (MIT-Lizenz, Copyright 2019 UiPath) angelehnt. Es wurde kein Code daraus kopiert.

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
