# Excel_ZeileAnhaengen

**Kategorie:** Excel  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Hängt Zeilen einer DataTable unten an ein Excel-Blatt an.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Dateipfad` | String | Excel-Datei | `Ausgabe\Excel_ZeileAnhaengen.xlsx` |
| `in_Blatt` | String | Blattname | `Daten` |
| `in_Daten` | DataTable | Anzuhaengende Zeilen (ohne Kopfzeile geschrieben); leer = Beispielzeile | – |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| – | – | Keine Ausgabeargumente (Ergebnis: Datei bzw. Log) |

## Verwendete Aktivitäten

- Append Range Workbook
- Build Data Table
- Add Data Row
- Create Folder
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Excel_ZeileAnhaengen.xaml`.

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Excel_ZeileAnhaengen.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Excel_ZeileAnhaengen.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Append Range schreibt keine Kopfzeile. Existiert das Blatt nicht, wird es angelegt. Jeder Lauf hängt eine weitere Zeile an.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
