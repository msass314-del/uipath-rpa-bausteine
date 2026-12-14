# CSV_DeutschesFormat

**Kategorie:** CSV/Text  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Liest eine CSV mit Semikolon und deutschen Zahlen, rechnet und schreibt sie im selben Format zurück.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_EingabePfad` | String | CSV-Datei (Semikolon, Kopfzeile) | `Testdaten\Buchungen_fiktiv.csv` |
| `in_AusgabePfad` | String | Ziel-CSV | `Ausgabe\Buchungen_mit_Brutto.csv` |
| `in_Betragsspalte` | String | Spalte mit deutschem Betrag | `Betrag` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Summe` | Decimal | Summe der Beträge |

## Verwendete Aktivitäten

- Read CSV
- Write CSV (AppendWriteCsvFile)
- Add Data Column
- For Each Row
- Assign
- Create Folder
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `CSV_DeutschesFormat.xaml`.

## Testdaten (fiktiv)

- `Testdaten/Buchungen_fiktiv.csv`

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `CSV_DeutschesFormat.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `CSV_DeutschesFormat.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Erwartete Summe der Testdaten: 2.187,45. Zahlen werden immer mit `CultureInfo("de-DE")` gelesen und geschrieben, unabhängig von der Windows-Region. Write CSV setzt Felder mit Semikolon automatisch in Anführungszeichen.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
