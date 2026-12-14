# Daten_Duplikate

**Kategorie:** Daten  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Findet Zeilen mit doppeltem Schlüssel und liefert eine bereinigte Tabelle (erstes Vorkommen).

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Daten` | DataTable | Eingabetabelle; leer = Beispieldaten | – |
| `in_Schluesselspalte` | String | Spalte mit dem Schlüssel | `ISIN` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Duplikate` | DataTable | Alle Zeilen, deren Schlüssel mehrfach vorkommt |
| `out_Bereinigt` | DataTable | Je Schlüssel nur die erste Zeile |

## Verwendete Aktivitäten

- Assign (LINQ GroupBy)
- Read CSV (nur Beispieldaten)
- If
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Daten_Duplikate.xaml`.

## Testdaten (fiktiv)

- `Testdaten/Liste_mit_Duplikaten.csv`

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Daten_Duplikate.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Daten_Duplikate.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Erwartung mit den Testdaten: 4 Duplikat-Zeilen (XFDEMO000001 und XFDEMO000002 je zweimal), 3 eindeutige Zeilen. Für exakt gleiche Zeilen gibt es zusaetzlich die Aktivität *Remove Duplicate Rows*.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
