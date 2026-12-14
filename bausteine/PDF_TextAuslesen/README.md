# PDF_TextAuslesen

**Kategorie:** Optional  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Liest den Text einer PDF-Datei (digitaler Text, kein OCR).

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_PdfPfad` | String | PDF-Datei | `Testdaten\Rechnung_fiktiv.pdf` |
| `in_Seiten` | String | Seitenbereich, z. B. "All" oder "1-2" | `All` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_Text` | String | Ausgelesener Text |

## Verwendete Aktivitäten

- Read PDF Text
- Assign (Regex)
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.PDF.Activities | [3.14.1] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `PDF_TextAuslesen.xaml`.

## Testdaten (fiktiv)

Werden von `tools/erzeuge_baustein_testdaten.py` erzeugt und liegen im Ordner `Testdaten/` (bzw. `Data/`).

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `PDF_TextAuslesen.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `PDF_TextAuslesen.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Für gescannte PDFs wäre *Read PDF With OCR* nötig (nicht Teil dieses Bausteins). Erwartung mit der Testdatei: Gesamtbetrag 1.190,00.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
