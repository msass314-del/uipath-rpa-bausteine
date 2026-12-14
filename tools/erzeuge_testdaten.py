#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Erzeugt die FIKTIVEN Testdaten fuer den Demonstrator "Marktkurs_Demonstrator".

Alle Daten sind frei erfunden. Die ISINs beginnen mit "XFDEMO" - "XF" ist kein
vergebener Laendercode, die Kennungen existieren also nicht als echte Wertpapiere.

Erzeugt:
  demonstrator-marktkurse/testdaten/Kursliste_30112026.csv
  demonstrator-marktkurse/testdaten/Kurse_Vormonat.xlsx         (Blatt "Vormonat")
  demonstrator-marktkurse/testdaten/Bankportal_Kursservice_fiktiv.html
  demonstrator-marktkurse/Marktkurs_Demonstrator/Data/Config.xlsx (Blatt "Settings")

Aufruf:  python3 tools/erzeuge_testdaten.py
Benoetigt: openpyxl
"""
import json
import random
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font

ROOT = Path(__file__).resolve().parent.parent
TESTDATEN = ROOT / "demonstrator-marktkurse" / "testdaten"
PROJEKT = ROOT / "demonstrator-marktkurse" / "Marktkurs_Demonstrator"

ANZAHL = 160
STICHTAG = "30.11.2026"
ZEILE_LEER = 18        # Datenzeile ohne Kurs  -> Fehler
ZEILE_NULL = 59        # Datenzeile mit Kurs 0 -> Fehler
ZEILE_PLUS = 94        # +12,50 % zum Vormonat -> Pruefen
ZEILE_MINUS = 132      # -15,00 % zum Vormonat -> Pruefen
ZWEI = Decimal("0.01")


def de(d: Decimal) -> str:
    """Decimal -> deutsches Zahlenformat ohne Tausenderpunkt (z. B. 101,25)."""
    return f"{d:.2f}".replace(".", ",")


def erzeuge_daten():
    rnd = random.Random(20261130)  # fester Seed -> reproduzierbar
    zeilen = []
    for n in range(1, ANZAHL + 1):
        isin = f"XFDEMO{n:06d}"
        kupon = Decimal(rnd.choice(range(50, 600, 25))) / Decimal(100)
        jahr = rnd.randint(2027, 2040)
        bezeichnung = f"Fiktivanleihe {de(kupon)} % {jahr} Serie {n:03d}"
        vormonat = (Decimal(rnd.randint(8500, 11500)) / Decimal(100)).quantize(ZWEI)
        if n == ZEILE_PLUS:
            kurs = (vormonat * Decimal("1.125")).quantize(ZWEI, ROUND_HALF_UP)
        elif n == ZEILE_MINUS:
            kurs = (vormonat * Decimal("0.85")).quantize(ZWEI, ROUND_HALF_UP)
        else:
            faktor = Decimal(rnd.randint(-450, 450)) / Decimal(10000)  # max. +/-4,5 %
            kurs = (vormonat * (1 + faktor)).quantize(ZWEI, ROUND_HALF_UP)
        if n == ZEILE_LEER:
            kurs_text = ""
        elif n == ZEILE_NULL:
            kurs_text = "0,00"
        else:
            kurs_text = de(kurs)
        zeilen.append({"ISIN": isin, "Bezeichnung": bezeichnung, "Kurs": kurs_text,
                       "Waehrung": "EUR", "Stichtag": STICHTAG, "Vormonat": vormonat})
    return zeilen


def csv_text(zeilen) -> str:
    kopf = "ISIN;Bezeichnung;Kurs;Waehrung;Stichtag"
    rumpf = [f"{z['ISIN']};{z['Bezeichnung']};{z['Kurs']};{z['Waehrung']};{z['Stichtag']}" for z in zeilen]
    return "\r\n".join([kopf] + rumpf) + "\r\n"


def schreibe_vormonat(zeilen):
    wb = Workbook()
    ws = wb.active
    ws.title = "Vormonat"
    ws.append(["ISIN", "Kurs"])
    for z in zeilen:
        ws.append([z["ISIN"], float(z["Vormonat"])])
    for c in ws[1]:
        c.font = Font(bold=True)
    for zelle in ws["B"][1:]:
        zelle.number_format = "#,##0.00"
    ws.column_dimensions["A"].width = 16
    ws.column_dimensions["B"].width = 12
    wb.save(TESTDATEN / "Kurse_Vormonat.xlsx")


def schreibe_config():
    (PROJEKT / "Data").mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Settings"
    ws.append(["Name", "Value", "Description"])
    eintraege = [
        ("PortalUrl", "file:///C:/RPA/Bankportal_Kursservice_fiktiv.html",
         "Adresse des FIKTIVEN Bankportals (lokale HTML-Datei)."),
        ("Benutzer", "demo", "Fiktiver Demo-Benutzer des lokalen Testportals."),
        ("PasswortAsset", "Marktkurs_Portal_Login",
         "Name des Orchestrator-Credential-Assets (Benutzer/Passwort). Wird zuerst versucht."),
        ("DemoPasswortFallback", "demo1234",
         "NUR fuer lokale Testlaeufe mit dem FIKTIVEN Portal. Kein echtes Passwort. Fuer echte Systeme leer lassen und ein Credential-Asset verwenden."),
        ("DownloadOrdner", "%USERPROFILE%\\Downloads", "Ordner, in den Chrome Downloads speichert."),
        ("VormonatPfad", "C:\\RPA\\Kurse_Vormonat.xlsx", "Excel-Datei mit den Vormonatskursen (Blatt Vormonat)."),
        ("VormonatBlatt", "Vormonat", "Blattname der Vormonatskurse."),
        ("AusgabeOrdner", "C:\\RPA\\Ausgabe", "Zielordner fuer Upload- und Protokolldatei."),
        ("UploadDatei", "Upload_TRM.xlsx", "Dateiname der Upload-Datei (nur Status OK)."),
        ("ProtokollDatei", "Protokoll.xlsx", "Dateiname des Pruefprotokolls (alle Zeilen)."),
        ("Abweichungsgrenze", 0.10, "Maximale relative Abweichung zum Vormonat (0,10 = 10 %)."),
        ("DownloadTimeoutSek", 60, "Wartezeit fuer den CSV-Download in Sekunden."),
    ]
    for e in eintraege:
        ws.append(list(e))
    for c in ws[1]:
        c.font = Font(bold=True)
    ws.column_dimensions["A"].width = 22
    ws.column_dimensions["B"].width = 52
    ws.column_dimensions["C"].width = 90
    wb.save(PROJEKT / "Data" / "Config.xlsx")


HTML_VORLAGE = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<title>Fiktivbank Kursservice (nur Demo)</title>
<style>
  body { font-family: Segoe UI, Arial, sans-serif; background:#f3f5f8; margin:0; }
  header { background:#22415e; color:#fff; padding:14px 24px; }
  .demo { background:#fff3cd; color:#664d03; border:1px solid #ffecb5; padding:10px 24px; font-weight:bold; }
  main { max-width:720px; margin:32px auto; background:#fff; padding:24px 32px; border-radius:6px; box-shadow:0 1px 4px rgba(0,0,0,.15); }
  label { display:block; margin-top:12px; }
  input { width:100%; padding:8px; box-sizing:border-box; }
  button { margin-top:18px; padding:10px 18px; background:#22415e; color:#fff; border:0; border-radius:4px; cursor:pointer; }
  #fehler { color:#b00020; margin-top:10px; min-height:1em; }
  #bereichExport { display:none; }
</style>
</head>
<body>
<header><h1>Fiktivbank &ndash; Kursservice</h1></header>
<div class="demo">Nur Demo: Dieses Portal ist frei erfunden. Alle Daten sind fiktiv, es findet keine echte Anmeldung statt.
Die Pr&uuml;fung der Zugangsdaten erfolgt nur im Browser (Demo-Zugang: demo / demo1234).</div>
<main>
  <section id="bereichLogin">
    <h2>Anmeldung</h2>
    <label for="benutzer">Benutzer</label>
    <input id="benutzer" name="benutzer" type="text" autocomplete="off">
    <label for="passwort">Passwort</label>
    <input id="passwort" name="passwort" type="password" autocomplete="off">
    <button id="btnAnmelden" type="button">Anmelden</button>
    <div id="fehler"></div>
  </section>
  <section id="bereichExport">
    <h2>Kursliste</h2>
    <p>Angemeldet als <span id="angemeldetAls"></span>. Stichtag: <b>__STICHTAG__</b>, __ANZAHL__ fiktive Anleihen.</p>
    <button id="btnExport" type="button">Kursliste exportieren (CSV)</button>
    <p id="exportStatus"></p>
  </section>
</main>
<script>
  // Fiktive Kursliste (identisch mit Kursliste_30112026.csv)
  const KURSLISTE_CSV = __CSV_JSON__;
  document.getElementById("btnAnmelden").addEventListener("click", function () {
    const b = document.getElementById("benutzer").value;
    const p = document.getElementById("passwort").value;
    if (b === "demo" && p === "demo1234") {
      document.getElementById("bereichLogin").style.display = "none";
      document.getElementById("bereichExport").style.display = "block";
      document.getElementById("angemeldetAls").textContent = b;
    } else {
      document.getElementById("fehler").textContent = "Anmeldung fehlgeschlagen (Demo-Zugang: demo / demo1234).";
    }
  });
  document.getElementById("btnExport").addEventListener("click", function () {
    const blob = new Blob(["\\ufeff" + KURSLISTE_CSV], { type: "text/csv;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "Kursliste_30112026.csv";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    document.getElementById("exportStatus").textContent = "Export gestartet: Kursliste_30112026.csv";
  });
</script>
</body>
</html>
"""


def main():
    TESTDATEN.mkdir(parents=True, exist_ok=True)
    zeilen = erzeuge_daten()
    text = csv_text(zeilen)
    # UTF-8 mit BOM, damit Excel die Umlaute korrekt anzeigt (wie der Browser-Export)
    (TESTDATEN / "Kursliste_30112026.csv").write_bytes(("\ufeff" + text).encode("utf-8"))
    schreibe_vormonat(zeilen)
    html = (HTML_VORLAGE.replace("__CSV_JSON__", json.dumps(text))
            .replace("__STICHTAG__", STICHTAG).replace("__ANZAHL__", str(ANZAHL)))
    (TESTDATEN / "Bankportal_Kursservice_fiktiv.html").write_text(html, encoding="utf-8")
    schreibe_config()
    print(f"{len(zeilen)} fiktive Anleihen erzeugt in {TESTDATEN}")


if __name__ == "__main__":
    main()
