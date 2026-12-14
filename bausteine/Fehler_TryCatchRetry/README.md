# Fehler_TryCatchRetry

**Kategorie:** Fehler/Log  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Zeigt Retry Scope für vorübergehende Fehler und Try Catch mit Unterscheidung Geschaefts-/Systemfehler.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_Dateipfad` | String | Datei, die gelesen werden soll (darf zeitweise fehlen) | `Testdaten\Eingabe.txt` |
| `in_Versuche` | Int32 | Anzahl Wiederholungen | `3` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Inhalt` | String | Dateiinhalt |
| `out_Fehlerart` | String | leer, "Geschäftsfehler" oder "Systemfehler" |

## Verwendete Aktivitäten

- Retry Scope
- Try Catch (BusinessRuleException und Exception)
- Throw
- Rethrow
- Read Text File
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Fehler_TryCatchRetry.xaml`.

## Testdaten (fiktiv)

- `Testdaten/Eingabe.txt`

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Fehler_TryCatchRetry.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Fehler_TryCatchRetry.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Geschäftsfehler (BusinessRuleException) werden NICHT wiederholt, Systemfehler werden nach allen Versuchen mit *Rethrow* weitergegeben (Stacktrace bleibt erhalten). Zum Testen des Retry den Dateinamen vorübergehend ändern; zum Testen des Geschaeftsfehlers eine leere Datei übergeben.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
