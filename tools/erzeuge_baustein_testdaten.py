#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Erzeugt die FIKTIVEN Testdateien der Bausteine, die nicht als reiner Text vorliegen
(Excel, PDF) sowie die lokalen HTML-Testseiten fuer die Web-Bausteine.

Aufruf:  python3 tools/erzeuge_baustein_testdaten.py      (benoetigt openpyxl)
"""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font

ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "bausteine"

BEISPIEL = [("Vorgang", "Kategorie", "Betrag"),
            ("V-001", "Material (fiktiv)", "1.234,56"),
            ("V-002", "Reise (fiktiv)", "89,90"),
            ("V-003", "Schulung (fiktiv)", "450,00"),
            ("V-004", "Software (fiktiv)", "100,00"),
            ("V-005", "Porto (fiktiv)", "12,30"),
            ("V-006", "Beratung (fiktiv)", "2.000,00")]


def xlsx(pfad: Path, blatt: str, zeilen):
    pfad.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = blatt
    for z in zeilen:
        ws.append(list(z))
    for c in ws[1]:
        c.font = Font(bold=True)
    wb.save(pfad)


def csv(pfad: Path, zeilen):
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text("\r\n".join(";".join(z) for z in zeilen) + "\r\n", encoding="utf-8")


def config(pfad: Path):
    pfad.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Settings"
    for z in [("Name", "Value", "Description"),
              ("EingangOrdner", "C:\\RPA\\Eingang", "Fiktiver Eingangsordner"),
              ("AusgabeOrdner", "C:\\RPA\\Ausgabe", "Fiktiver Ausgabeordner"),
              ("PortalCredentialAsset", "Demo_Portal_Login", "Name eines Credential-Assets - KEIN Passwort hier eintragen")]:
        ws.append(list(z))
    ws2 = wb.create_sheet("Constants")
    for z in [("Name", "Value", "Description"), ("MaxVersuche", 3, "Anzahl Wiederholungen"),
              ("Abweichungsgrenze", 0.1, "10 %")]:
        ws2.append(list(z))
    for w in (ws, ws2):
        for c in w[1]:
            c.font = Font(bold=True)
    wb.save(pfad)


def pdf(pfad: Path):
    zeilen = ["Rechnung (fiktiv) - nur Testdaten", "Musterlieferant (fiktiv), Beispielweg 1, 00000 Musterstadt",
              "Belegnummer: DEMO-0001   Datum: 30.11.2026", "Nettobetrag: 1.000,00 EUR", "USt 19 %: 190,00 EUR",
              "Gesamtbetrag: 1.190,00 EUR"]
    stream = "BT /F1 12 Tf 50 780 Td 16 TL\n" + "\n".join(
        "(" + z.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)") + ") Tj T*" for z in zeilen) + "\nET"
    objs = ["<< /Type /Catalog /Pages 2 0 R >>",
            "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 5 0 R >> >> /Contents 4 0 R >>",
            f"<< /Length {len(stream.encode('latin-1'))} >>\nstream\n{stream}\nendstream",
            "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"]
    out = b"%PDF-1.4\n"
    offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += f"{i} 0 obj\n{o}\nendobj\n".encode("latin-1")
    xref = len(out)
    out += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode()
    for o in offs:
        out += f"{o:010d} 00000 n \n".encode()
    out += f"trailer\n<< /Size {len(objs) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_bytes(out)


def kurs_de(wert: float) -> str:
    """Zahl im deutschen Format mit zwei Nachkommastellen."""
    return f"{wert:.2f}".replace(".", ",")


KOPF = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>{titel}</title>
<style>body{{font-family:Segoe UI,Arial,sans-serif;margin:24px;max-width:760px}}
.demo{{background:#fff3cd;border:1px solid #ffecb5;padding:8px 12px;margin-bottom:16px;font-weight:bold}}
label{{display:block;margin-top:10px}} input,textarea{{width:100%;padding:6px;box-sizing:border-box}}
button{{margin-top:14px;padding:8px 16px}} table{{border-collapse:collapse}} td,th{{border:1px solid #999;padding:4px 10px}}</style>
</head><body>
<div class="demo">Nur Demo: lokale Testseite mit fiktiven Daten. Es wird nichts an einen Server gesendet.</div>
"""

SEITEN = {
    "login.html": ("Fiktives Login (nur Demo)", """<h1>Fiktives Login</h1>
<label for="benutzer">Benutzer</label><input id="benutzer" type="text" autocomplete="off">
<label for="passwort">Passwort</label><input id="passwort" type="password" autocomplete="off">
<button id="btnAnmelden" type="button">Anmelden</button>
<div id="status" style="margin-top:12px"></div>
<p><small>Demo-Zugang: demo / demo1234 (fiktiv, Pruefung nur im Browser)</small></p>
<script>
document.getElementById("btnAnmelden").addEventListener("click", function () {
  var ok = document.getElementById("benutzer").value === "demo" && document.getElementById("passwort").value === "demo1234";
  document.getElementById("status").textContent = ok ? "Willkommen, demo!" : "Anmeldung fehlgeschlagen.";
});
</script>"""),
    "tabelle.html": ("Fiktive Kurstabelle (nur Demo)", "<h1>Fiktive Kurstabelle</h1>\n<table id=\"kurstabelle\">\n<thead><tr><th>ISIN</th><th>Bezeichnung</th><th>Kurs</th></tr></thead>\n<tbody>\n"
                     + "\n".join(f"<tr><td>XFDEMO{n:06d}</td><td>Fiktivanleihe Serie {n:03d}</td><td>{kurs_de(95 + n * 0.75)}</td></tr>"
                                 for n in range(1, 11))
                     + "\n</tbody>\n</table>"),
    "download.html": ("Fiktiver Download (nur Demo)", """<h1>Fiktiver Download</h1>
<button id="btnDownload" type="button">Datei herunterladen</button>
<script>
document.getElementById("btnDownload").addEventListener("click", function () {
  var text = "ID;Wert\\r\\n1;10,00\\r\\n2;20,50\\r\\n";
  var a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" }));
  a.download = "Testdownload_fiktiv.csv";
  document.body.appendChild(a); a.click();
  setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
});
</script>"""),
    "formular.html": ("Fiktives Formular (nur Demo)", """<h1>Fiktives Formular</h1>
<label for="name">Name</label><input id="name" type="text">
<label for="email">E-Mail</label><input id="email" type="email">
<label for="betrag">Betrag (z. B. 1.234,56)</label><input id="betrag" type="text">
<label for="kommentar">Kommentar</label><textarea id="kommentar" rows="3"></textarea>
<button id="btnAbsenden" type="button">Absenden</button>
<div id="bestaetigung" style="margin-top:12px"></div>
<script>
document.getElementById("btnAbsenden").addEventListener("click", function () {
  var name = document.getElementById("name").value.trim();
  var betrag = document.getElementById("betrag").value.trim();
  var ok = name !== "" && /^-?(\\d{1,3}(\\.\\d{3})+|\\d+)(,\\d+)?$/.test(betrag);
  document.getElementById("bestaetigung").textContent = ok
    ? "Eingang bestaetigt (fiktiv): " + name + ", Betrag " + betrag + " EUR"
    : "Bitte Name und Betrag im deutschen Format angeben.";
});
</script>"""),
}


def main():
    xlsx(B / "Excel_BereichLesen" / "Testdaten" / "Beispiel.xlsx", "Daten", BEISPIEL)
    xlsx(B / "Excel_ZellenMarkieren" / "Testdaten" / "Beispiel.xlsx", "Daten", BEISPIEL)
    for name in ("Excel_BereichSchreiben", "DataTable_FilternSortieren"):
        csv(B / name / "Testdaten" / "Beispiel.csv", BEISPIEL)
    config(B / "Config_Lesen" / "Data" / "Config.xlsx")
    pdf(B / "PDF_TextAuslesen" / "Testdaten" / "Rechnung_fiktiv.pdf")
    ts = B / "_testseiten"
    ts.mkdir(parents=True, exist_ok=True)
    for datei, (titel, inhalt) in SEITEN.items():
        (ts / datei).write_text(KOPF.format(titel=titel) + inhalt + "\n</body></html>\n", encoding="utf-8")
    print("Baustein-Testdaten erzeugt")


if __name__ == "__main__":
    main()
