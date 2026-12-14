#!/usr/bin/env bash
# Prueft das Repository ohne Windows/UiPath Studio:
#  1. alle .xaml wohlgeformt (xmllint)
#  2. alle project.json gueltiges JSON + Pflichtfelder (Windows, VisualBasic, Process)
#  3. Logik-Gegenprobe des Demonstrators in Python (nicht in UiPath)
#  4. einfache Suche nach Geheimnissen / echten persoenlichen Daten
# Aufruf: bash tools/pruefe_repo.sh      (benoetigt xmllint, python3, openpyxl)
set -u
cd "$(dirname "$0")/.."
FEHLER=0

echo "== 1. XAML (xmllint --noout) =="
N=0
while IFS= read -r -d '' f; do
  N=$((N+1))
  if ! xmllint --noout "$f"; then echo "FEHLER: $f"; FEHLER=1; fi
done < <(find . -name '*.xaml' -not -path './.git/*' -print0)
echo "$N XAML-Dateien geprueft"

echo "== 2. project.json =="
python3 - <<'PY' || FEHLER=1
import json, pathlib, sys
ok = True
dateien = sorted(pathlib.Path(".").rglob("project.json"))
for p in dateien:
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        print("FEHLER", p, e); ok = False; continue
    soll = {"targetFramework": "Windows", "expressionLanguage": "VisualBasic"}
    for k, v in soll.items():
        if d.get(k) != v:
            print("FEHLER", p, k, d.get(k)); ok = False
    if d["designOptions"]["outputType"] != "Process":
        print("FEHLER", p, "outputType"); ok = False
    main = p.parent / d["main"]
    if not main.exists():
        print("FEHLER", p, "main fehlt:", d["main"]); ok = False
    for ep in d["entryPoints"]:
        if not (p.parent / ep["filePath"]).exists():
            print("FEHLER", p, "entryPoint fehlt", ep["filePath"]); ok = False
print(len(dateien), "project.json geprueft")
sys.exit(0 if ok else 1)
PY

echo "== 3. Logik-Gegenprobe Demonstrator (Python, nicht UiPath) =="
python3 tools/verify_demonstrator.py || FEHLER=1

echo "== 4. Suche nach Geheimnissen / persoenlichen Daten =="
MUSTER='(api[_-]?key|secret|token|bearer|BEGIN (RSA|OPENSSH|PRIVATE)|ghp_[A-Za-z0-9]{20,}|github_pat_|xox[bap]-|AKIA[0-9A-Z]{16}|password\s*=|passwort\s*=|[A-Z]{2}[0-9]{2}( ?[0-9A-Z]{4}){4,7})'
TREFFER=$(git grep -nIiE "$MUSTER" -- . ':!tools/pruefe_repo.sh' || true)
if [ -n "$TREFFER" ]; then
  echo "Bitte pruefen (Treffer muessen fiktiv/erklaert sein):"; echo "$TREFFER"
else
  echo "keine Treffer"
fi
echo "-- E-Mail-Adressen (nur @example.org / noreply erlaubt):"
git grep -nIoE "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" -- . | grep -viE "@example\.(org|com)|noreply" || echo "keine anderen Adressen"
echo "-- Passwort 'demo1234' (fiktives Demo-Passwort der lokalen Testseiten) kommt vor in:"
git grep -lI "demo1234" -- . || true

if [ "$FEHLER" -eq 0 ]; then echo "GESAMT: OK"; else echo "GESAMT: FEHLER"; fi
exit $FEHLER
