# Datei_Archivieren

**Kategorie:** Dateien  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Kopiert oder verschiebt eine Datei mit Zeitstempel im Namen in einen Archivordner.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Dateipfad` | String | Zu archivierende Datei | `Testdaten\Bericht_fiktiv.txt` |
| `in_Archivordner` | String | Archivordner (wird angelegt) | `Ausgabe\Archiv` |
| `in_NurKopieren` | Boolean | True = Original bleibt liegen | `True` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_ArchivPfad` | String | Neuer Pfad im Archiv |

## Verwendete Aktivitäten

- Path Exists
- Throw
- Create Folder
- Assign (Path, Zeitstempel)
- Copy File / Move File
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Datei_Archivieren.xaml`.

## Testdaten (fiktiv)

- `Testdaten/Bericht_fiktiv.txt`

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Datei_Archivieren.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Datei_Archivieren.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Zeitstempel im Format yyyyMMdd_HHmmss (sortierbar). Im Testmodus (in_NurKopieren = True) bleibt die Testdatei erhalten.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
