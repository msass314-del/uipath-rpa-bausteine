# Changelog

## 2026-12-14

### Veröffentlicht
- Öffentliches Repository auf GitHub angelegt und gepusht: https://github.com/msass314-del/uipath-rpa-bausteine

### Geprüft
- Kein Zugriff auf einen Windows-Rechner oder UiPath Studio vorhanden (nur Linux-Umgebung). Entscheidung: alles statisch bauen und als „ungetestet – kein Windows/UiPath Studio verfügbar“ kennzeichnen (siehe ENTSCHEIDUNGEN E1).
- Lizenzen geprüft: `UiPath/ReFrameWork` = MIT, `UiPath/skills` = Apache-2.0.
- Paketversionen der 24.10-Linie im offiziellen UiPath-Feed nachgeschlagen.

### Gebaut
- Repository angelegt: MIT-Lizenz, `.gitignore` (u. a. `.local/`, `.objects/`, `.settings/`, `.project/`, `*.log`, `Ausgabe/`).
- `tools/erzeuge_testdaten.py`: fiktives Bankportal (HTML, Login demo/demo1234 nur clientseitig, CSV-Export per JavaScript-Blob), `Kursliste_30112026.csv` (160 Anleihen, Stichtag 30.11.2026, Semikolon, deutsches Zahlenformat), `Kurse_Vormonat.xlsx` (Blatt *Vormonat*), `Config.xlsx`. Eingebaute Testfälle: Zeile 18 ohne Kurs, Zeile 59 Kurs 0, Zeilen 94 (+12,5 %) und 132 (−15 %).
- `demonstrator-marktkurse/Marktkurs_Demonstrator`: `project.json` (Process/Windows/VB), `Main.xaml` (Config → Credential/Fallback → Use Browser, Type Into, Click, Wait for Download → Read CSV, Read Range Workbook → Build Data Table → Dictionary → For Each Row mit Prüfregeln → Write Range Workbook → Message Box; Try Catch um Portal-, Lese- und Schreibschritte; Log Message), `Workflows/Config_Lesen.xaml`.
- 21 Bausteine unter `bausteine/`, je mit `project.json`, Workflow, README und ggf. fiktiven Testdaten: Web (4), Excel/DataTable (5), CSV/Text (2), Daten (3), Dateien (2), Fehler/Log (2), Konfiguration (1), Optional PDF/E-Mail (2).
- `tools/erzeuge_baustein_testdaten.py`: Beispiel.xlsx/.csv, Config.xlsx, fiktive Rechnung als PDF, lokale HTML-Testseiten (Login, Tabelle, Download, Formular).
- `tools/verify_demonstrator.py`: Logik-Gegenprobe in Python (nicht in UiPath).
- `tools/pruefe_repo.sh`: XAML-, project.json-, Logik- und Geheimnisprüfung.
- Dokumentation: README, quellen.md, ENTSCHEIDUNGEN.md, ABSCHLUSSBERICHT.md, README je Projekt.

### Getestet (statisch, Linux)
- `xmllint --noout`: 23 von 23 XAML-Dateien wohlgeformt.
- 22 von 22 `project.json` gültig (Windows, VisualBasic, Process, Einstiegspunkte vorhanden).
- Logik-Gegenprobe: **156 OK, 2 Prüfen, 2 Fehler** (Fehler: Zeilen 18, 59; Prüfen: Zeilen 94, 132), größte OK-Abweichung 4,48 %.
- HTML-Testseiten: JavaScript-Syntax mit `node --check` geprüft. Die im Portal eingebettete CSV ist byte-gleich mit `Kursliste_30112026.csv`.
- PDF-Testdatei mit `pdftotext` gelesen (Gesamtbetrag 1.190,00 gefunden).
- Geheimnis-Suche: keine Tokens/Schlüssel/echten Adressen. Einzige Treffer sind das dokumentierte fiktive Demo-Passwort und die Bindung `Password="[secPasswort]"`.

### Nicht getestet
- Kein Workflow wurde in UiPath Studio geöffnet, validiert, kompiliert oder ausgeführt (kein Windows).
