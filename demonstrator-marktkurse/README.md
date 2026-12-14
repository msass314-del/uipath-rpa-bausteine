# Demonstrator „Marktkursimport“ (Marktkurs_Demonstrator)

> **Nur fiktive Testdaten.** Bankportal, Anleihen, ISINs und Kurse sind frei erfunden. Die ISINs beginnen mit `XFDEMO` – „XF“ ist kein vergebener Ländercode, die Kennungen existieren nicht.

**Teststatus:** ungetestet – kein Windows/UiPath Studio verfügbar. Die Fachlogik wurde mit einer **Logik-Gegenprobe in Python, nicht in UiPath** geprüft (siehe unten).

## Inhalt

| Pfad | Inhalt |
|---|---|
| `Marktkurs_Demonstrator/project.json` | Studio-Projekt: Process, Windows, VB |
| `Marktkurs_Demonstrator/Main.xaml` | Hauptablauf |
| `Marktkurs_Demonstrator/Workflows/Config_Lesen.xaml` | liest `Data/Config.xlsx` (Blatt *Settings*) in ein Dictionary |
| `Marktkurs_Demonstrator/Data/Config.xlsx` | alle Pfade und Parameter (Name/Value/Description) |
| `testdaten/Bankportal_Kursservice_fiktiv.html` | fiktives Bankportal (eine Datei, kein Server) |
| `testdaten/Kursliste_30112026.csv` | dieselbe Kursliste wie der Portal-Export, als Datei zum Testen |
| `testdaten/Kurse_Vormonat.xlsx` | Blatt *Vormonat*, Spalten *ISIN*, *Kurs* (numerisch), 160 ISINs |

Alle Testdateien werden reproduzierbar von `tools/erzeuge_testdaten.py` erzeugt (fester Zufalls-Seed).

## Fiktives Bankportal

- Login-Formular mit den HTML-IDs `benutzer`, `passwort`, `btnAnmelden`. Demo-Zugang **demo / demo1234** (fiktiv; die Prüfung erfolgt nur im Browser, gut sichtbarer Hinweis „Nur Demo“).
- Nach dem Login erscheint der Button `btnExport` „Kursliste exportieren (CSV)“. Er erzeugt die CSV im Browser (JavaScript-Blob) und lädt sie als `Kursliste_30112026.csv` herunter.
- CSV: UTF-8 mit BOM, Trennzeichen Semikolon, Kopfzeile `ISIN;Bezeichnung;Kurs;Waehrung;Stichtag`, 160 fiktive Anleihen, Stichtag 30.11.2026, deutsches Zahlenformat (z. B. `101,25`).

### Eingebaute Testfälle

„**Zeile N**“ bedeutet in diesem Projekt immer die **N-te Datenzeile der CSV, 1-basiert, ohne Kopfzeile** (also Zeile 1 = `XFDEMO000001`, steht in der Datei in Textzeile 2).

| Zeile | ISIN | Kurs | Vormonat | erwarteter Status |
|---|---|---|---|---|
| 18 | XFDEMO000018 | *leer* | 107,68 | Fehler (Kurs fehlt) |
| 59 | XFDEMO000059 | 0,00 | 96,76 | Fehler (Kurs ≤ 0) |
| 94 | XFDEMO000094 | 118,61 | 105,43 | Prüfen (+12,50 %) |
| 132 | XFDEMO000132 | 75,58 | 88,92 | Prüfen (−15,00 %) |
| alle anderen 156 | | | | OK (Abweichung höchstens 4,48 %) |

**Erwartetes Ergebnis: 156 OK, 2 Prüfen, 2 Fehler.**

## Ablauf in Main.xaml

1. **Konfiguration lesen** – *Invoke Workflow File* `Workflows\Config_Lesen.xaml` (Argument `in_ConfigPfad`, Standard `Data\Config.xlsx`). Danach werden alle Pfade und Parameter per *Assign* aus dem Dictionary übernommen. Es gibt keine fest verdrahteten Pfade im Workflow.
2. **Zugangsdaten ermitteln** – *Get Credential* liest das Orchestrator-Credential-Asset aus `PasswortAsset` (Standard `Marktkurs_Portal_Login`). Ist es nicht verfügbar (z. B. lokaler Lauf ohne Orchestrator), wird mit Warnung auf `DemoPasswortFallback` aus der Config zurückgegriffen. Dieses Passwort ist **fiktiv** und gehört nur zum lokalen Testportal. Für echte Systeme bleibt das Feld leer, dann bricht der Prozess mit einer BusinessRuleException ab. Das Passwort liegt im Workflow nur als SecureString vor.
3. **Portal (Try Catch)** – *Use Application/Browser* (Chrome, URL aus der Config) → *Type Into* `#benutzer` → *Type Into* `#passwort` (SecureText) → *Click* `#btnAnmelden` → **Wait for Download** um *Click* `#btnExport` → Dateipfad in `strCsvPfad`.
4. **Dateien einlesen (Try Catch)** – *Read CSV* (Trennzeichen Semikolon, mit Kopfzeile) → `dtPortal`; *Read Range Workbook* (`VormonatPfad`, Blatt `Vormonat`) → `dtVormonat`.
5. **Build Data Table** – `dtUpload` (ISIN, Kurs) und `dtProtokoll` (Zeile, ISIN, Kurs, Vormonat, Status, Hinweis). *Zeile* und *Hinweis* sind Ergänzungen zu den geforderten Spalten, damit jede auffällige Zeile nachvollziehbar ist.
6. **Vormonats-Dictionary** – vor der Schleife einmal `ISIN → Kurs` aufbauen (bei doppelten ISINs zählt der erste Eintrag).
7. **For Each Row über dtPortal** mit diesen Prüfregeln in dieser Reihenfolge:
   1. Kurs leer, nicht im deutschen Zahlenformat lesbar oder ≤ 0 → **Fehler**
   2. kein Vormonatskurs zur ISIN (oder Vormonat ≤ 0) → **Prüfen** (*bewusste Festlegung*: ohne Vergleichswert ist keine Abweichungsprüfung möglich, deshalb manuelle Prüfung statt Upload)
   3. |Kurs − Vormonat| / Vormonat **>** `Abweichungsgrenze` (0,10) → **Prüfen** (genau 10,00 % ist also noch OK)
   4. sonst → **OK**, Zeile zusätzlich in `dtUpload`
   
   Jede Zeile kommt ins Protokoll. Der Kurs wird mit `CultureInfo("de-DE")` geparst (vorher prüft ein regulärer Ausdruck das Format, damit z. B. „abc“ sauber als Fehler endet statt mit einer Exception). Gerechnet wird mit `Decimal`.
8. **Ausgabe (Try Catch)** – Ausgabeordner anlegen, alte Dateien entfernen, *Write Range Workbook* nach `AusgabeOrdner\Upload_TRM.xlsx` (Blatt *Upload*) und `AusgabeOrdner\Protokoll.xlsx` (Blatt *Protokoll*).
9. **Message Box** mit OK/Prüfen/Fehler und den Dateipfaden. *Log Message* an allen wichtigen Stellen (Start, Config, Download, Einlesen, jede auffällige Zeile als *Warn*, Ergebnis, Ende).

Fehler in Portal-, Lese- und Schreibschritten werden protokolliert (*Log Message* Level *Error*) und mit *Rethrow* weitergegeben, damit der Job sichtbar fehlschlägt und der Stacktrace erhalten bleibt.

## Konfiguration (Data/Config.xlsx, Blatt „Settings“)

| Name | Standardwert | Bedeutung |
|---|---|---|
| PortalUrl | `file:///C:/RPA/Bankportal_Kursservice_fiktiv.html` | fiktives Portal |
| Benutzer | `demo` | fiktiver Benutzer |
| PasswortAsset | `Marktkurs_Portal_Login` | Orchestrator-Credential-Asset (wird zuerst versucht) |
| DemoPasswortFallback | `demo1234` | **nur** für das fiktive lokale Portal; für echte Systeme leer lassen |
| DownloadOrdner | `%USERPROFILE%\Downloads` | Download-Ordner von Chrome |
| VormonatPfad | `C:\RPA\Kurse_Vormonat.xlsx` | Vormonatskurse |
| VormonatBlatt | `Vormonat` | Blattname |
| AusgabeOrdner | `C:\RPA\Ausgabe` | Zielordner |
| UploadDatei | `Upload_TRM.xlsx` | nur Status OK |
| ProtokollDatei | `Protokoll.xlsx` | alle Zeilen |
| Abweichungsgrenze | `0,1` (numerisch) | 10 % |

## Voraussetzungen

- Windows 10/11 mit **UiPath Studio 2024.10** oder neuer (Community Edition genügt). Das Projekt wurde für Studio 2024.10 angelegt (`studioVersion` 24.10.1.0). Neuere Studio-Versionen bieten beim Öffnen ein Upgrade an.
- Pakete (aus `project.json`, Linie 24.10):

  | Paket | Version |
  |---|---|
  | UiPath.System.Activities | 24.10.10 |
  | UiPath.UIAutomation.Activities | 24.10.14 |
  | UiPath.Excel.Activities | 2.24.6 |

- Google Chrome mit installierter und aktivierter **UiPath-Browsererweiterung** (Studio → *Tools* → *Extensions* → *Chrome*). Weil das Portal eine lokale Datei ist, in `chrome://extensions` → UiPath → *Details* die Option **„Zugriff auf Datei-URLs zulassen“** einschalten.
- Kein installiertes Excel nötig (*Read/Write Range Workbook* arbeiten dateibasiert).

## So führst du den Demonstrator aus

1. Repository klonen, z. B. nach `C:\RPA\uipath-rpa-bausteine`.
2. `testdaten\Bankportal_Kursservice_fiktiv.html` und `testdaten\Kurse_Vormonat.xlsx` nach `C:\RPA\` kopieren (oder die Pfade in `Data\Config.xlsx` anpassen).
3. `Marktkurs_Demonstrator\project.json` in Studio öffnen, Pakete wiederherstellen lassen.
4. Einmal **Validate File** bzw. **Analyze File** auf `Main.xaml` ausführen. Die vier UI-Ziele (`#benutzer`, `#passwort`, `#btnAnmelden`, `#btnExport`) sind per HTML-ID von Hand eingetragen; bei Bedarf mit *Indicate* neu erfassen.
5. `Main.xaml` starten (F5). Erwartet: Message Box mit **OK 156 · Prüfen 2 · Fehler 2**, Dateien in `C:\RPA\Ausgabe`.
6. Ergebnis in `../ABSCHLUSSBERICHT.md` und hier unter „Teststatus“ nachtragen.

## Logik-Gegenprobe in Python, nicht in UiPath

`tools/verify_demonstrator.py` wendet **dieselben Regeln in derselben Reihenfolge** (gleiches Zahlenformat-Muster, Decimal, gleiche Grenze aus der Config.xlsx, Dictionary vor der Schleife) auf `Kursliste_30112026.csv` und `Kurse_Vormonat.xlsx` an:

```
python3 tools/verify_demonstrator.py
OK: 156  |  Prüfen: 2  |  Fehler: 2
Zeile  18  XFDEMO000018  Kurs=''        -> Fehler (Kurs leer)
Zeile  59  XFDEMO000059  Kurs='0,00'    -> Fehler
Zeile  94  XFDEMO000094  Kurs='118,61'  -> Prüfen (Abweichung 12.50 %)
Zeile 132  XFDEMO000132  Kurs='75,58'   -> Prüfen (Abweichung 15.00 %)
ERGEBNIS: wie erwartet (156/2/2)
```

Das belegt, dass **Testdaten und Regeln** zum erwarteten Ergebnis passen. Es belegt **nicht**, dass der UiPath-Workflow fehlerfrei kompiliert und läuft. Das ist erst mit einem Studio-Lauf unter Windows bewiesen.

## Teststatus

**ungetestet – kein Windows/UiPath Studio verfügbar.**

| Prüfung | Ergebnis |
|---|---|
| XAML wohlgeformt (`xmllint --noout`) | ✔ Main.xaml, Config_Lesen.xaml |
| `project.json` gültiges JSON, Windows/VB/Process | ✔ |
| Logik-Gegenprobe Python | ✔ 156 OK / 2 Prüfen / 2 Fehler |
| HTML-Portal: JavaScript-Syntax (`node --check`), eingebettete CSV identisch mit `Kursliste_30112026.csv` | ✔ |
| Öffnen/Validieren/Ausführen in UiPath Studio | ✘ nicht möglich (kein Windows/Studio) |
| Selektoren gegen das Portal | ✘ nicht geprüft |

## Quelle / Lizenz

Eigene Umsetzung, MIT-Lizenz (siehe [LICENSE](../LICENSE)). Aktivitätsnamen und Eigenschaften nach [docs.uipath.com](https://docs.uipath.com/activities/other/latest) und den Snippets aus [github.com/UiPath/skills](https://github.com/UiPath/skills) (Apache-2.0). Details: [quellen.md](../quellen.md).
