# Abschlussbericht – UiPath-RPA-Demonstrator und Baustein-Bibliothek

Stand: 14.12.2026

## Repository

https://github.com/msass314-del/uipath-rpa-bausteine (geplant – Stand 14.12.2026 noch nicht angelegt und nicht gepusht, siehe Offene Punkte)

## Kurzfazit

- **Fertig gebaut:** Demonstrator „Marktkurs_Demonstrator“ (Main.xaml + Config_Lesen.xaml + Config.xlsx), alle fiktiven Testdateien, 21 Bausteine in 8 Kategorien, je mit project.json, Workflow, README und Testdaten, lokale HTML-Testseiten, Prüf- und Generator-Skripte, vollständige Dokumentation.
- **Nicht getestet:** Kein einziger Workflow wurde in UiPath Studio geöffnet oder ausgeführt. **Grund:** Es stand kein Windows-Rechner und kein UiPath Studio zur Verfügung (nur eine Linux-Umgebung; Studio läuft nur unter Windows). Alle Workflows sind deshalb als **„ungetestet – kein Windows/UiPath Studio verfügbar“** gekennzeichnet.
- **Was statt dessen geprüft wurde:** XML-Wohlgeformtheit aller XAML-Dateien, Gültigkeit aller project.json, die Fachlogik des Demonstrators als **Logik-Gegenprobe in Python, nicht in UiPath**, die HTML-Testseiten (JavaScript-Syntax, CSV-Gleichheit) sowie eine Suche nach Geheimnissen und echten personenbezogenen Daten.

## Ergebnis des Demonstrator-Testlaufs

Ein UiPath-Testlauf war nicht möglich. Die **Logik-Gegenprobe in Python** (`tools/verify_demonstrator.py`, gleiche Regeln, gleiche Reihenfolge, gleiche Grenze aus Config.xlsx) liefert auf den fiktiven Testdaten:

| Status | Anzahl | Zeilen (N-te Datenzeile ohne Kopf) |
|---|---|---|
| OK | **156** | alle übrigen (größte Abweichung 4,48 %) |
| Prüfen | **2** | 94 (+12,50 %), 132 (−15,00 %) |
| Fehler | **2** | 18 (Kurs leer), 59 (Kurs 0,00) |

Das entspricht exakt dem erwarteten Ergebnis **156 OK / 2 Prüfen / 2 Fehler**. Damit ist belegt, dass Testdaten und Prüfregeln zusammenpassen. Ob der UiPath-Workflow dasselbe liefert, zeigt erst ein Studio-Lauf.

## Statische Prüfungen (Linux, `tools/pruefe_repo.sh`)

| Prüfung | Ergebnis |
|---|---|
| `xmllint --noout` auf alle .xaml | 23/23 wohlgeformt |
| project.json: gültiges JSON, targetFramework Windows, expressionLanguage VisualBasic, outputType Process, main/entryPoints vorhanden | 22/22 ok |
| Logik-Gegenprobe Demonstrator | 156 / 2 / 2 ✔ |
| HTML-Testseiten: `node --check` auf das JavaScript | 5/5 ok |
| Eingebettete Portal-CSV = `Kursliste_30112026.csv` | identisch ✔ |
| PDF-Testdatei lesbar (`pdftotext`) | ✔ „Gesamtbetrag: 1.190,00 EUR“ |
| Suche nach Tokens/Schlüsseln/IBAN-Mustern/fremden E-Mail-Adressen | keine Funde; nur erklärte Treffer: fiktives Demo-Passwort `demo1234` der lokalen Testseiten und die Variablenbindung `Password="[secPasswort]"` |

## Stand je Projekt

| Projekt | gebaut | statisch geprüft | Studio-Test |
|---|---|---|---|
| Marktkurs_Demonstrator | ✔ | ✔ (+ Python-Gegenprobe) | ungetestet – kein Windows/UiPath Studio verfügbar |
| Web_Login, Web_TabelleAuslesen, Web_DownloadAbwarten, Web_FormularAbsenden | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |
| Excel_BereichLesen, Excel_BereichSchreiben, Excel_ZeileAnhaengen, Excel_ZellenMarkieren, DataTable_FilternSortieren | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |
| CSV_DeutschesFormat, Text_LesenSchreiben | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |
| Daten_Plausibilitaet, Daten_Duplikate, Daten_Abgleich | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |
| Ordner_Abarbeiten, Datei_Archivieren | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |
| Fehler_TryCatchRetry, Protokoll_Schreiben | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |
| Config_Lesen | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |
| PDF_TextAuslesen, Email_EntwurfErstellen (nur .eml-Entwurf, kein Versand) | ✔ | ✔ | ungetestet – kein Windows/UiPath Studio verfügbar |

## Offene Punkte und Empfehlungen (nächste Schritte)

1. **Repository veröffentlichen:** Das öffentliche GitHub-Repository `msass314-del/uipath-rpa-bausteine` muss noch angelegt werden (leer, ohne automatisches README/Lizenz). Danach den Stand pushen und hier sowie in der README den Link bestätigen.
2. **Studio-Lauf unter Windows:** Jedes Projekt in UiPath Studio 2024.10+ öffnen, Pakete wiederherstellen, **Validate File** / **Analyze File** (Workflow Analyzer) ausführen und Fehler beheben. Erwartbar sind vor allem kleinere Abweichungen bei Eigenschaftsnamen, weil die XAML ohne Studio geschrieben wurde. Besonders prüfen:
   - *Wait for Download* (`ui:GetLastDownloadedFile`): Eigenschaften `DownloadsFolder` und `File`, ggf. auf `FileResource` umstellen.
   - *Extract Table Data* (`uix:NExtractData`): Metadaten mit dem Assistenten neu erzeugen (Anzeigename „TODO Indicate“).
   - *Read CSV* `DelimitatorForViewModel="Semicolon"` und *Join Data Tables* (Argumentliste).
   - *Save Mail Message* und *Read PDF Text*: Eigenschaftsnamen in der installierten Paketversion.
3. **Selektoren bestätigen:** Alle UI-Ziele sind per HTML-ID von Hand eingetragen (`<webctrl id='…' tag='…' />`). In Studio mit *Validate* bzw. *Indicate* bestätigen. Für die lokalen `file://`-Seiten in der UiPath-Chrome-Erweiterung „Zugriff auf Datei-URLs zulassen“ aktivieren.
4. **Paketversionen:** Festgelegt auf die 24.10-Linie (System 24.10.10, UIAutomation 24.10.14, Excel 2.24.6, PDF 3.14.1, Mail 1.24.1). Bei neuerem Studio die Aktualisierung über *Manage Packages* zulassen und erneut validieren.
5. **Demonstrator-Testlauf:** Testdateien nach `C:\RPA\` kopieren, `Main.xaml` starten, erwartet **156 OK / 2 Prüfen / 2 Fehler**. `Protokoll.xlsx` mit der Python-Gegenprobe vergleichen. Ergebnis in diesem Bericht und in den READMEs eintragen (läuft / läuft nicht).
6. **Bausteine einzeln testen:** Jeder Baustein hat Standardwerte und Testdaten; erwartete Ergebnisse stehen in der jeweiligen README.
7. **Produktiver Einsatz (falls gewünscht):** Credential-Asset `Marktkurs_Portal_Login` im Orchestrator anlegen und `DemoPasswortFallback` leeren; Upload-Schritt ins Zielsystem ergänzen; Abweichungsgrenze fachlich bestätigen; eventuell auf REFramework/Queues umstellen (eine Kursliste je Transaktion).
8. **Optional:** Automatisierte Tests als UiPath-Testfälle (Given-When-Then) ergänzen, sobald Studio verfügbar ist.

## Übernommene fremde Inhalte (Quelle und Lizenz)

| Inhalt | Quelle | Lizenz | Art der Nutzung |
|---|---|---|---|
| XAML-Grundform von Standardaktivitäten (Sequence, If, Try Catch/Catch/Rethrow, Assign, Log Message, For Each, Retry Scope, Invoke Workflow File, Read/Write CSV, Text-/Dateiaktivitäten) und Projektregeln | [github.com/UiPath/skills](https://github.com/UiPath/skills) (Skill `uipath-rpa`) | Apache-2.0 | als Vorlage für die Struktur genutzt, keine ganzen Dateien kopiert, Quelle genannt |
| Config-Muster (Settings/Constants, Name/Value → Dictionary) | [github.com/UiPath/ReFrameWork](https://github.com/UiPath/ReFrameWork) | MIT | nur als Vorbild verlinkt, **kein Code kopiert**, eigene Umsetzung |
| Aktivitätsnamen/Eigenschaften | [docs.uipath.com](https://docs.uipath.com/activities/other/latest) | Dokumentation | nachgeschlagen, kein Text kopiert |
| Serialisierung moderner UI-Aktivitäten | [UiPath-TAM-Team/UiBankTestSuiteDemo](https://github.com/UiPath-TAM-Team/UiBankTestSuiteDemo) | nicht geprüft | nur angesehen, **nichts übernommen** |

Alle übrigen Inhalte (Workflows, Testdaten, HTML-Seiten, Skripte, Texte) sind eigene Arbeit unter der MIT-Lizenz (Copyright (c) 2026 T N). Details: [quellen.md](quellen.md).
