# Email_EntwurfErstellen

**Kategorie:** Optional  
**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar

## Zweck

Erstellt einen E-Mail-Entwurf als .eml-Datei - es wird NICHTS versendet.

## Eingaben (Argumente)

| Argument | Typ | Beschreibung | Standardwert (für Einzeltest) |
|---|---|---|---|
| `in_An` | String | Empfänger (fiktiv, z. B. @example.org) | `fachbereich@example.org` |
| `in_Betreff` | String | Betreff | `Marktkursimport: Ergebnis (Test, fiktiv)` |
| `in_Text` | String | Nachrichtentext | `Hallo, anbei das Ergebnis des Testlaufs. Dies ist ein fiktiver Entwurf.` |
| `in_Anhang` | String | optionaler Anhang (leer = keiner) | – |
| `in_EmlPfad` | String | Zieldatei .eml | `Ausgabe\Entwurf.eml` |

## Ausgaben

| Argument | Typ | Beschreibung |
|---|---|---|
| `out_EmlPfad` | String | Pfad des gespeicherten Entwurfs |

## Verwendete Aktivitäten

- Assign (System.Net.Mail.MailMessage)
- Invoke Method
- Save Mail Message
- Create Folder
- Log Message

## Pakete (aus project.json)

| Paket | Version |
|---|---|
| UiPath.Mail.Activities | [1.24.1] |
| UiPath.System.Activities | [24.10.10] |

Projekttyp: Process, Kompatibilität **Windows**, Sprache **VB**. Einstiegspunkt: `Email_EntwurfErstellen.xaml`.

## Aufruf aus einem anderen Workflow

*Invoke Workflow File* auf `Email_EntwurfErstellen.xaml` (Datei in das eigene Projekt kopieren) und die Argumente zuordnen. Ein Einzeltest ist direkt in Studio möglich: Projekt öffnen und `Email_EntwurfErstellen.xaml` ausführen – die Standardwerte zeigen auf die Testdaten.
Hinweis: Die Standardwerte der Web-Bausteine gehen davon aus, dass das Repository nach `C:\RPA\uipath-rpa-bausteine` geklont wurde.

## Hinweise

Es wird bewusst KEINE Send-Aktivitaet verwendet. Die .eml-Datei kann in Outlook geöffnet, geprueft und von Hand versendet werden. Alternative mit Outlook-Desktop: *Use Outlook 365* + *Send Email* mit der Option *Als Entwurf speichern*.

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../../LICENSE)). Aktivitätsnamen und Eigenschaften nach der offiziellen Dokumentation [docs.uipath.com/activities](https://docs.uipath.com/activities/other/latest) und den Snippets des UiPath-Skills `uipath-rpa` ([github.com/UiPath/skills](https://github.com/UiPath/skills), Apache-2.0). Die XAML-Grundform einzelner Standardaktivitäten (z. B. Try Catch, Retry Scope, Log Message, For Each) folgt diesen Snippets; Apache-2.0 erlaubt das mit Quellenangabe (siehe [quellen.md](../../quellen.md)).

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

- Automatisch geprüft (Linux): XAML wohlgeformt (`xmllint --noout`), `project.json` gültiges JSON.
- Nicht geprüft: Öffnen, Validieren (`uip rpa validate` / Studio *Analyze File*), Kompilieren und Ausführen in UiPath Studio.
- Nächster Schritt: In Studio öffnen, Pakete wiederherstellen lassen, *Validate File* ausführen, Einzeltest mit den Testdaten, Ergebnis hier eintragen (läuft / läuft nicht).
