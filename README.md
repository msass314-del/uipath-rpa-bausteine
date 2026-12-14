# uipath-rpa-bausteine

> **Hinweis:** Geprüfte, in UiPath Studio erstellte Beispielprojekte findest du im neuen Repository [uipath-rpa-katalog](https://github.com/msass314-del/uipath-rpa-katalog).

Lernbibliothek mit kleinen, wiederverwendbaren **UiPath-Bausteinen** und einem durchgängigen Beispielprozess (**Marktkursimport**). Alle Workflows sind eigene Studio-Projekte (Process, Windows, VB) mit Argumenten nach dem Schema `in_…`/`out_…`, damit sie sich per *Invoke Workflow File* in eigene Prozesse übernehmen lassen.

> ⚠️ **Nur fiktive Testdaten.** Alle Firmen, Personen, Wertpapiere (ISINs mit Präfix `XFDEMO`), Beträge, Webseiten und E-Mail-Adressen (`@example.org`) sind frei erfunden. Es gibt keine echten Zugangsdaten im Repository. Das Passwort `demo1234` gehört ausschließlich zu den lokalen, fiktiven HTML-Testseiten.

> ℹ️ **Teststatus:** Alle Workflows sind **ungetestet – kein Windows/UiPath Studio verfügbar**. Sie wurden auf Linux erstellt und dort nur statisch geprüft (XML wohlgeformt, `project.json` gültig, Fachlogik des Demonstrators als Python-Gegenprobe). Details: [ABSCHLUSSBERICHT.md](ABSCHLUSSBERICHT.md).

Repository: https://github.com/msass314-del/uipath-rpa-bausteine (öffentlich seit 14.12.2026)

## Inhalt

| Bereich | Beschreibung |
|---|---|
| [demonstrator-marktkurse/](demonstrator-marktkurse/) | Beispielprozess: fiktives Bankportal → Login → CSV-Download → Plausibilitätsprüfung gegen Vormonat → Upload- und Protokolldatei |
| [bausteine/](bausteine/) | 21 kleine Studio-Projekte, je mit README |
| [bausteine/_testseiten/](bausteine/_testseiten/) | lokale HTML-Testseiten für die Web-Bausteine (Login, Tabelle, Download, Formular) |
| [tools/](tools/) | Testdaten-Generatoren, Logik-Gegenprobe, Prüfskript |
| [quellen.md](quellen.md) | alle genutzten Quellen mit Link und Lizenz |
| [ENTSCHEIDUNGEN.md](ENTSCHEIDUNGEN.md) | Design-Entscheidungen |
| [CHANGELOG.md](CHANGELOG.md) | was wann gebaut, geprüft und entschieden wurde |
| [ABSCHLUSSBERICHT.md](ABSCHLUSSBERICHT.md) | Stand, Testergebnisse, offene Punkte |

## Bausteine (Inhaltsverzeichnis)

**1. Web**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [Web_Login](bausteine/Web_Login/) | Meldet sich an einem (lokalen, fiktiven) Webportal an. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Web_TabelleAuslesen](bausteine/Web_TabelleAuslesen/) | Liest eine HTML-Tabelle einer Webseite als DataTable aus (Extract Table Data). | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Web_DownloadAbwarten](bausteine/Web_DownloadAbwarten/) | Klickt einen Download-Button und wartet, bis die Datei vollständig heruntergeladen ist. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Web_FormularAbsenden](bausteine/Web_FormularAbsenden/) | Füllt ein Webformular aus, sendet es ab und liest die Bestätigung. | ungetestet – kein Windows/UiPath Studio verfügbar |

**2. Excel und DataTable**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [Excel_BereichLesen](bausteine/Excel_BereichLesen/) | Liest einen Bereich (oder das ganze Blatt) einer Excel-Datei in eine DataTable. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Excel_BereichSchreiben](bausteine/Excel_BereichSchreiben/) | Schreibt eine DataTable ab einer Startzelle in ein Excel-Blatt. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Excel_ZeileAnhaengen](bausteine/Excel_ZeileAnhaengen/) | Hängt Zeilen einer DataTable unten an ein Excel-Blatt an. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Excel_ZellenMarkieren](bausteine/Excel_ZellenMarkieren/) | Färbt einen Zellbereich ein, z. B. um auffällige Zeilen zu markieren. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [DataTable_FilternSortieren](bausteine/DataTable_FilternSortieren/) | Filtert eine DataTable nach Mindestwert und sortiert das Ergebnis numerisch. | ungetestet – kein Windows/UiPath Studio verfügbar |

**3. CSV und Text**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [CSV_DeutschesFormat](bausteine/CSV_DeutschesFormat/) | Liest eine CSV mit Semikolon und deutschen Zahlen, rechnet und schreibt sie im selben Format zurück. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Text_LesenSchreiben](bausteine/Text_LesenSchreiben/) | Schreibt oder hängt Text an eine Textdatei an und liest sie wieder. | ungetestet – kein Windows/UiPath Studio verfügbar |

**4. Daten prüfen und abgleichen**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [Daten_Plausibilitaet](bausteine/Daten_Plausibilitaet/) | Prüft Pflichtfelder, Wertebereich und Abweichung zum Vorwert und schreibt Status/Hinweis je Zeile. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Daten_Duplikate](bausteine/Daten_Duplikate/) | Findet Zeilen mit doppeltem Schlüssel und liefert eine bereinigte Tabelle (erstes Vorkommen). | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Daten_Abgleich](bausteine/Daten_Abgleich/) | Gleicht zwei Tabellen per Schlüssel ab (Left Join) und liefert Zeilen ohne Partner. | ungetestet – kein Windows/UiPath Studio verfügbar |

**5. Dateien und Ordner**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [Ordner_Abarbeiten](bausteine/Ordner_Abarbeiten/) | Arbeitet alle passenden Dateien eines Eingangsordners ab und verschiebt sie nach Erledigt bzw. Fehler. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Datei_Archivieren](bausteine/Datei_Archivieren/) | Kopiert oder verschiebt eine Datei mit Zeitstempel im Namen in einen Archivordner. | ungetestet – kein Windows/UiPath Studio verfügbar |

**6. Fehlerbehandlung und Protokoll**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [Fehler_TryCatchRetry](bausteine/Fehler_TryCatchRetry/) | Zeigt Retry Scope für vorübergehende Fehler und Try Catch mit Unterscheidung Geschaefts-/Systemfehler. | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Protokoll_Schreiben](bausteine/Protokoll_Schreiben/) | Schreibt eine Protokollzeile (Zeitstempel;Level;Kontext;Nachricht) in eine Datei und ins UiPath-Log. | ungetestet – kein Windows/UiPath Studio verfügbar |

**7. Konfiguration**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [Config_Lesen](bausteine/Config_Lesen/) | Liest Einstellungen aus Config.xlsx (Spalten Name/Value) in ein Dictionary - Muster wie im REFramework, eigene Umsetzung. | ungetestet – kein Windows/UiPath Studio verfügbar |

**8. Optional**

| Baustein | Zweck | Teststatus |
|---|---|---|
| [PDF_TextAuslesen](bausteine/PDF_TextAuslesen/) | Liest den Text einer PDF-Datei (digitaler Text, kein OCR). | ungetestet – kein Windows/UiPath Studio verfügbar |
| [Email_EntwurfErstellen](bausteine/Email_EntwurfErstellen/) | Erstellt einen E-Mail-Entwurf als .eml-Datei - es wird NICHTS versendet. | ungetestet – kein Windows/UiPath Studio verfügbar |

## Voraussetzungen

- Windows 10/11, **UiPath Studio 2024.10** oder neuer (Community Edition genügt). Die Projekte sind für 2024.10 angelegt; neuere Studios bieten beim Öffnen ein Upgrade an.
- Paketversionen (in jeder `project.json` fest eingetragen, Linie 24.10):

  | Paket | Version | genutzt von |
  |---|---|---|
  | UiPath.System.Activities | 24.10.10 | alle |
  | UiPath.UIAutomation.Activities | 24.10.14 | Web-Bausteine, Demonstrator |
  | UiPath.Excel.Activities | 2.24.6 | Excel-, CSV-, Daten-, Config-Bausteine, Demonstrator |
  | UiPath.PDF.Activities | 3.14.1 | PDF_TextAuslesen |
  | UiPath.Mail.Activities | 1.24.1 | Email_EntwurfErstellen |

- Für Web-Bausteine: Google Chrome mit aktiver **UiPath-Browsererweiterung**. Für die lokalen `file://`-Testseiten in den Erweiterungs-Details **„Zugriff auf Datei-URLs zulassen“** einschalten.
- Excel muss **nicht** installiert sein (es werden die dateibasierten *Workbook*-Aktivitäten genutzt).
- Optional zum Nachprüfen unter Linux/macOS/Windows: Python 3 mit `openpyxl`, `xmllint`.

## Schnellstart

```text
git clone <Repository-URL> C:\RPA\uipath-rpa-bausteine
```

1. Ein Projekt öffnen: in Studio *Open* → `…\bausteine\<Name>\project.json` bzw. `demonstrator-marktkurse\Marktkurs_Demonstrator\project.json`.
2. Pakete wiederherstellen lassen, dann **Validate File** / **Analyze File**.
3. Ausführen. Die Standardwerte der Argumente zeigen auf die mitgelieferten Testdaten (Pfade relativ zum Projektordner; Web-Bausteine erwarten den Klon unter `C:\RPA\uipath-rpa-bausteine`).
4. Ergebnis in der README des Bausteins unter „Teststatus“ eintragen (läuft / läuft nicht).

Statische Prüfung ohne Studio:

```bash
pip install openpyxl
bash tools/pruefe_repo.sh          # XAML, project.json, Logik-Gegenprobe, Geheimnis-Suche
python3 tools/verify_demonstrator.py
```

## Teststatus-Übersicht

| Projekt | XAML wohlgeformt | project.json gültig | Logik-Gegenprobe | Studio-Lauf |
|---|---|---|---|---|
| Marktkurs_Demonstrator | ✔ | ✔ | ✔ Python: 156 OK / 2 Prüfen / 2 Fehler | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Web_Login | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Web_TabelleAuslesen | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Web_DownloadAbwarten | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Web_FormularAbsenden | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Excel_BereichLesen | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Excel_BereichSchreiben | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Excel_ZeileAnhaengen | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Excel_ZellenMarkieren | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| DataTable_FilternSortieren | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| CSV_DeutschesFormat | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Text_LesenSchreiben | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Daten_Plausibilitaet | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Daten_Duplikate | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Daten_Abgleich | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Ordner_Abarbeiten | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Datei_Archivieren | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Fehler_TryCatchRetry | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Protokoll_Schreiben | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Config_Lesen | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| PDF_TextAuslesen | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |
| Email_EntwurfErstellen | ✔ | ✔ | – | ✘ ungetestet – kein Windows/UiPath Studio verfügbar |

## Konventionen

- Argumente: `in_`, `out_`, `io_`; Variablen mit Typ-Präfix (`str`, `int`, `dec`, `dt`, `dict`, `bln`, `sec`).
- Sprechende Anzeigenamen für alle Aktivitäten, *Log Message* an den wichtigen Stellen.
- Zahlen im deutschen Format immer mit `CultureInfo("de-DE")`, Geldbeträge als `Decimal`.
- Keine Pfade im Workflow fest verdrahtet: Argumente mit Standardwerten bzw. `Config.xlsx`.
- UI-Selektoren über stabile HTML-IDs (`<webctrl id='…' tag='…' />`).
- Passwörter nur als `SecureString` (Orchestrator-Credential), nie in Config oder Code.

## Lizenz

Eigener Code: [MIT](LICENSE), Copyright (c) 2026 T N. Fremdinhalte und deren Lizenzen: [quellen.md](quellen.md).
