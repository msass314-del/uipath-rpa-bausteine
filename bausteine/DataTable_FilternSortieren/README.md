# DataTable_FilternSortieren

**Kategorie:** Excel  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Filtert eine DataTable nach Mindestwert und sortiert das Ergebnis numerisch.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Daten` | DataTable | Eingabetabelle; leer = Beispieldaten | – |
| `in_Filterspalte` | String | Numerische Spalte für den Filter (de-DE) | `Betrag` |
| `in_Mindestwert` | Decimal | Zeilen mit Wert >= Mindestwert bleiben | `100` |
| `in_Sortierspalte` | String | Spalte für die Sortierung (de-DE) | `Betrag` |
| `in_Absteigend` | Boolean | True = absteigend | `True` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Ergebnis` | DataTable | Gefilterte, sortierte Tabelle |

## Verwendete Aktivitäten

- Assign mit LINQ (Where, OrderBy, CopyToDataTable)
- Read CSV (nur Beispieldaten)
- If
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `DataTable_FilternSortieren.xaml`.

## Testdaten (fiktiv)

Werden von `tools/erzeuge_baustein_testdaten.py` erzeugt und liegen im Ordner `Testdaten/` (bzw. `Data/`).

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `DataTable_FilternSortieren.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `DataTable_FilternSortieren.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Bewusst mit LINQ statt *Filter Data Table*/*Sort Data Table*, weil die Werte als deutscher Text vorliegen ("1.234,56") und numerisch verglichen werden müssen. Für reine Textfilter sind die Aktivitäten *Filter Data Table* und *Sort Data Table* einfacher. Erwartung mit den Testdaten: 4 von 6 Zeilen, absteigend nach Betrag.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
