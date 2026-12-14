# Text_LesenSchreiben

**Kategorie:** CSV/Text  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Schreibt oder hängt Text an eine Textdatei an und liest sie wieder.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Pfad` | String | Textdatei | `Ausgabe\Notiz.txt` |
| `in_Text` | String | Zu schreibender Text | `Testzeile (fiktiv)` |
| `in_Anhaengen` | Boolean | True = anhaengen, False = überschreiben | `True` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Inhalt` | String | Inhalt nach dem Schreiben |

## Verwendete Aktivitäten

- Append Line
- Write Text File
- Read Text File
- Create Folder
- If
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Text_LesenSchreiben.xaml`.

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Text_LesenSchreiben.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Text_LesenSchreiben.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Write Text File ohne `Encoding` schreibt UTF-8 ohne BOM.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
