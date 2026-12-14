#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Logik-Gegenprobe in Python, NICHT in UiPath.

Wendet exakt dieselben Pruefregeln wie Main.xaml des Marktkurs_Demonstrators auf
die fiktiven Testdaten an und gibt die Zaehler aus. Damit laesst sich die Fachlogik
ohne Windows/UiPath Studio pruefen. Ein Studio-Testlauf wird dadurch NICHT ersetzt.

Regeln (identisch zu Main.xaml):
  1. Kurs leer, nicht als deutsche Zahl lesbar oder <= 0      -> "Fehler"
  2. Kein Vormonatskurs zur ISIN gefunden (oder Vormonat <= 0) -> "Pruefen"
  3. |Kurs - Vormonat| / Vormonat > Abweichungsgrenze          -> "Pruefen"
  4. sonst                                                     -> "OK" (+ Upload-Zeile)

"Zeile N" = N-te Datenzeile der CSV (1-basiert, ohne Kopfzeile).

Aufruf: python3 tools/verify_demonstrator.py [--csv PFAD] [--vormonat PFAD] [--config PFAD]
Exit-Code 0, wenn das erwartete Ergebnis (156 OK, 2 Pruefen, 2 Fehler; Fehler in
Zeilen 18 und 59, Pruefen in Zeilen 94 und 132) exakt erreicht wird, sonst 1.
"""
import argparse
import csv
import re
import sys
from decimal import Decimal
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
DEMO = ROOT / "demonstrator-marktkurse"

# gleicher regulaerer Ausdruck wie in Main.xaml (deutsches Zahlenformat)
DE_ZAHL = re.compile(r"^-?(\d{1,3}(\.\d{3})+|\d+)(,\d+)?$")


def parse_de(text: str):
    """Entspricht Decimal.Parse(text, NumberStyles.Number, CultureInfo("de-DE"))
    nach erfolgreicher Formatpruefung."""
    t = (text or "").strip()
    if not DE_ZAHL.match(t):
        return None
    return Decimal(t.replace(".", "").replace(",", "."))


def lade_config(pfad: Path) -> dict:
    ws = load_workbook(pfad, data_only=True)["Settings"]
    cfg = {}
    for name, wert, *_ in ws.iter_rows(min_row=2, values_only=True):
        if name is not None and str(name).strip():
            cfg[str(name).strip()] = wert
    return cfg


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=DEMO / "testdaten" / "Kursliste_30112026.csv", type=Path)
    ap.add_argument("--vormonat", default=DEMO / "testdaten" / "Kurse_Vormonat.xlsx", type=Path)
    ap.add_argument("--config", default=DEMO / "Marktkurs_Demonstrator" / "Data" / "Config.xlsx", type=Path)
    a = ap.parse_args()

    cfg = lade_config(a.config)
    grenze = Decimal(str(cfg["Abweichungsgrenze"]))
    blatt = str(cfg.get("VormonatBlatt") or "Vormonat")

    # Dictionary ISIN -> Vormonatskurs, VOR der Schleife aufgebaut (wie Main.xaml)
    ws = load_workbook(a.vormonat, data_only=True)[blatt]
    vormonat = {}
    for isin, kurs, *_ in ws.iter_rows(min_row=2, values_only=True):
        if isin is None or kurs is None:
            continue
        vormonat.setdefault(str(isin).strip(), Decimal(str(kurs)))

    with open(a.csv, encoding="utf-8-sig", newline="") as f:
        zeilen = list(csv.DictReader(f, delimiter=";"))

    zaehler = {"OK": 0, "Prüfen": 0, "Fehler": 0}
    upload, auffaellig = [], []
    for nr, z in enumerate(zeilen, start=1):
        isin = (z.get("ISIN") or "").strip()
        roh = (z.get("Kurs") or "").strip()
        kurs = parse_de(roh)
        vm = vormonat.get(isin)
        if kurs is None or kurs <= 0:
            status, grund = "Fehler", "Kurs leer" if roh == "" else f"Kurs ungueltig/<=0 ({roh})"
        elif vm is None or vm <= 0:
            status, grund = "Prüfen", "kein Vormonatskurs"
        else:
            abw = abs(kurs - vm) / vm
            if abw > grenze:
                status, grund = "Prüfen", f"Abweichung {abw * 100:.2f} %"
            else:
                status, grund = "OK", ""
                upload.append((isin, kurs))
        zaehler[status] += 1
        if status != "OK":
            auffaellig.append((nr, isin, roh, vm, status, grund))

    max_ok_abw = max(abs(k - vormonat[i]) / vormonat[i] for i, k in upload)
    print("Logik-Gegenprobe in Python (nicht in UiPath)")
    print(f"Datenzeilen: {len(zeilen)}  |  Abweichungsgrenze: {grenze}")
    print(f"OK: {zaehler['OK']}  |  Prüfen: {zaehler['Prüfen']}  |  Fehler: {zaehler['Fehler']}")
    print(f"Upload-Zeilen: {len(upload)}  |  groesste Abweichung bei OK: {max_ok_abw * 100:.2f} %")
    print("Auffaellige Zeilen (Zeile = Datenzeile ohne Kopf):")
    for nr, isin, roh, vm, status, grund in auffaellig:
        print(f"  Zeile {nr:3d}  {isin}  Kurs='{roh}'  Vormonat={vm}  -> {status} ({grund})")

    erwartet_ok = (zaehler == {"OK": 156, "Prüfen": 2, "Fehler": 2}
                   and sorted(n for n, *_, s, g in auffaellig if s == "Fehler") == [18, 59]
                   and sorted(n for n, *_, s, g in auffaellig if s == "Prüfen") == [94, 132])
    print("ERGEBNIS:", "wie erwartet (156/2/2)" if erwartet_ok else "ABWEICHUNG vom erwarteten Ergebnis!")
    return 0 if erwartet_ok else 1


if __name__ == "__main__":
    sys.exit(main())
