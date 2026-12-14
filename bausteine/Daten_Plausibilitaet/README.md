# Daten_Plausibilitaet

**Kategorie:** Daten  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Prüft Pflichtfelder, Wertebereich und Abweichung zum Vorwert und schreibt Status/Hinweis je Zeile.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Daten` | DataTable | Eingabetabelle; leer = Beispieldaten | – |
| `in_Pflichtspalten` | String[] | Spalten, die nicht leer sein dürfen | `[{"ID", "Wert"}]` |
| `in_Wertspalte` | String | Spalte mit dem Wert (deutsches Format) | `Wert` |
| `in_Vorwertspalte` | String | Spalte mit dem Vorwert | `Vorwert` |
| `in_Minimum` | Decimal | kleinster erlaubter Wert | `0.01` |
| `in_Maximum` | Decimal | größter erlaubter Wert | `10000` |
| `in_MaxAbweichung` | Decimal | max. relative Abweichung, 0.10 = 10 % | `0.1` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Ergebnis` | DataTable | Kopie der Eingabe mit Spalten Status und Hinweis |
| `out_AnzahlAuffaellig` | Int32 | Zeilen ungleich OK |

## Verwendete Aktivitäten

- Assign (LINQ, Regex)
- Add Data Column
- For Each Row
- If (verschachtelt)
- Read CSV (nur Beispieldaten)
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Daten_Plausibilitaet.xaml`.

## Testdaten (fiktiv)

- `Testdaten/Werte_fiktiv.csv`

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Daten_Plausibilitaet.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Daten_Plausibilitaet.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Erwartung mit den Testdaten: A-001 OK, A-002 Fehler (Pflichtfeld), A-003 Fehler (Bereich), A-004 Prüfen (30 %), A-005 OK (kein Vorwert = keine Abweichungsprüfung) - also 3 auffällige Zeilen. Alle Rechnungen mit Decimal, Zahlen in de-DE.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
