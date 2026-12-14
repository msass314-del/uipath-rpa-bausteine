# Quellen

Stand: 14.12.2026. Nur vertrauenswürdige Quellen (offizielle UiPath-Dokumentation und offizielle UiPath-Repositories). Code wurde nur übernommen, wenn die Lizenz es erlaubt, sonst nur verlinkt.

## Übernommene bzw. als Vorlage genutzte Inhalte

| Quelle | Link | Lizenz | Wie genutzt |
|---|---|---|---|
| UiPath Skills (`uipath-rpa`: Common Activity Card, Common Pattern Card, XAML-Grundregeln, Placeholder-Selector-Muster) | https://github.com/UiPath/skills | Apache-2.0 | Die XAML-Grundform von Standardaktivitäten (Sequence, If, Try Catch, Catch/Rethrow, Assign, Log Message, For Each, Retry Scope, Invoke Workflow File, Read CSV/Write CSV, Text- und Dateiaktivitäten) und die Projektregeln (Body immer in Sequence, `x:Class` = Dateipfad mit Unterstrich, `System.Private.CoreLib` für Windows-Projekte) folgen diesen Snippets. Es wurden keine ganzen Dateien kopiert. Apache-2.0 erlaubt die Nutzung mit Quellenangabe; diese Tabelle ist die Quellenangabe. |
| UiPath-Aktivitätsdokumentation (Excel-Paket 3.6, im Skill enthalten): Read Range Workbook, Write Range Workbook, Append Range Workbook, Set Range Color Workbook, Read CSV, Write CSV | https://docs.uipath.com/activities/other/latest/productivity | Dokumentation (UiPath, Nutzungsbedingungen von docs.uipath.com) | Nur Eigenschaftsnamen und Aktivitätsklassen nachgeschlagen, kein Text kopiert. |

## Nur verlinkt / nachgeschlagen (nichts kopiert)

| Quelle | Link | Lizenz | Zweck |
|---|---|---|---|
| REFramework | https://github.com/UiPath/ReFrameWork | MIT (Copyright 2019 UiPath), am 14.12.2026 in der LICENSE-Datei geprüft | Vorbild für das Config-Muster (Config.xlsx mit Blättern *Settings*/*Constants*, Spalten *Name*/*Value*, Dictionary). Obwohl MIT das Kopieren erlauben würde, wurde `Config_Lesen.xaml` bewusst **selbst und verkleinert** geschrieben (keine Assets, keine Abhängigkeiten zum REFramework). |
| Wait for Download (`UiPath.Core.Activities.GetLastDownloadedFile`) | https://docs.uipath.com/activities/other/latest/workflow/get-last-downloaded-file | Dokumentation | Klassenname, Eigenschaften (Downloads folder, File/FileResource). |
| Extract Table Data (`UiPath.UIAutomationNext.Activities.NExtractData`) | https://docs.uipath.com/activities/other/latest/ui-automation/n-extract-data | Dokumentation | Klassenname und Einsatz innerhalb von Use Application/Browser. |
| UI Automation (Use Application/Browser, Type Into, Click, Get Text) | https://docs.uipath.com/activities/other/latest/ui-automation | Dokumentation | Aktivitätsnamen und Eigenschaften. |
| UiPath-Paketfeed (öffentlich) | https://pkgs.dev.azure.com/uipath/Public.Feeds/_packaging/UiPath-Official/nuget/v3/index.json | – | Verfügbare Paketversionen (24.10-Linie) abgefragt; nichts heruntergeladen. |
| UiPath Studio – Projekt-/Selektor-Grundlagen | https://docs.uipath.com/studio/standalone/latest | Dokumentation | Allgemeine Referenz. |

## Zur Orientierung eingesehen, nicht übernommen

| Quelle | Link | Lizenz | Hinweis |
|---|---|---|---|
| UiPath-TAM-Team / UiBankTestSuiteDemo, Datei „Apply for Loan.xaml“ | https://github.com/UiPath-TAM-Team/UiBankTestSuiteDemo | nicht geprüft | Gehört nicht zur Organisation github.com/UiPath. Nur angesehen, um die Serialisierung moderner UI-Aktivitäten (`uix:NApplicationCard`, `uix:TargetApp`, `uix:TargetAnchorable`) zu verstehen. **Nichts kopiert.** |

## Eigene Inhalte

Alle Workflows, Testdaten, HTML-Testseiten, Python-Skripte und Dokumente in diesem Repository sind eigene Arbeit unter der [MIT-Lizenz](LICENSE) (Copyright (c) 2026 T N), soweit oben nicht anders angegeben.
