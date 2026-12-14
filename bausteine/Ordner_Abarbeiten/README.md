# Ordner_Abarbeiten

**Kategorie:** Dateien  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Arbeitet alle passenden Dateien eines Eingangsordners ab und verschiebt sie nach Erledigt bzw. Fehler.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Eingangsordner` | String | Abzuarbeitender Ordner | `Testdaten\Eingang` |
| `in_Muster` | String | Dateimuster, z. B. "*.csv" | `*.csv` |
| `in_ErledigtOrdner` | String | Ziel für erfolgreich verarbeitete Dateien | `Ausgabe\Erledigt` |
| `in_FehlerOrdner` | String | Ziel für fehlerhafte Dateien | `Ausgabe\Fehler` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_AnzahlErledigt` | Int32 | Erfolgreich verarbeitete Dateien |
| `out_AnzahlFehler` | Int32 | Fehlerhafte Dateien |

## Verwendete Aktivitäten

- Assign (Directory.GetFiles)
- For Each
- Try Catch
- Read Text File
- Move File
- Throw (BusinessRuleException)
- Create Folder
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Ordner_Abarbeiten.xaml`.

## Testdaten (fiktiv)

- `Testdaten/Eingang/Datei_A.csv`
- `Testdaten/Eingang/Datei_B.csv`
- `Testdaten/Eingang/Datei_leer.csv`

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Ordner_Abarbeiten.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Ordner_Abarbeiten.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Die Testdateien werden VERSCHOBEN. Vor einem zweiten Testlauf `Testdaten\Eingang` aus dem Repository wiederherstellen (`git checkout -- .`). Erwartung: 2 erledigt, 1 Fehler (leere Datei). Für echtes Überwachen (Ereignis bei neuer Datei) gibt es den Trigger *File Change Trigger*; dieser Baustein arbeitet bewusst als einfacher Durchlauf, der z. B. zeitgesteuert gestartet wird.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
