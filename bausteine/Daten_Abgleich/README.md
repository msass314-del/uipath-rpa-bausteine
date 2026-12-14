# Daten_Abgleich

**Kategorie:** Daten  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Gleicht zwei Tabellen per Schlüssel ab (Left Join) und liefert Zeilen ohne Partner.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Links` | DataTable | Haupttabelle; leer = Beispieldaten | – |
| `in_Rechts` | DataTable | Vergleichstabelle; leer = Beispieldaten | – |
| `in_Schluessel` | String | Schlüsselspalte (in beiden Tabellen gleich benannt) | `ISIN` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Verbunden` | DataTable | Ergebnis des Left Join (Join Data Tables) |
| `out_OhnePartner` | DataTable | Zeilen links ohne Treffer rechts |

## Verwendete Aktivitäten

- Join Data Tables (Left)
- Assign (LINQ, HashSet-Lookup)
- Read CSV (nur Beispieldaten)
- If
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Excel.Activities | [2.24.6] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Daten_Abgleich.xaml`.

## Testdaten (fiktiv)

- `Testdaten/Bestand_fiktiv.csv`
- `Testdaten/Kurse_fiktiv.csv`

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Daten_Abgleich.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Daten_Abgleich.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Erwartung mit den Testdaten: 3 verbundene Zeilen, 1 Zeile ohne Partner (XFDEMO000009). Join Data Tables benennt gleichnamige Spalten der rechten Tabelle um (z. B. ISIN_1).

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
