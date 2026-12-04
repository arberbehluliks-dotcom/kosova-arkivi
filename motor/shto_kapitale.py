#!/usr/bin/env python3
"""Shton/përditëson një rresht në data/komunat-kapitale-2025.json (realizimi i investimeve kapitale sipas raportit vjetor të vetë komunës).
Përdorimi: shto_kapitale.py KOMUNA BUXHETI_FINAL SHPENZUAR URL [PCT_RAPORTUAR] [SHENIM]"""
import json, sys, os
P = os.path.join(os.path.dirname(__file__), "..", "data", "komunat-kapitale-2025.json")
d = json.load(open(P, encoding="utf-8")) if os.path.exists(P) else {"viti": 2025, "shenim": "Burimi: raporti financiar i vetë komunës për janar–dhjetor 2025. Buxheti final = buxheti i fundit i investimeve kapitale (kodi 300 / shpenzime kapitale). Përqindja = shpenzuar / buxheti final.", "rreshtat": {}}
k, b, s, u = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
b = None if b in ("-", "") else float(b); s = float(s)
pr = float(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] not in ("-", "") else None
sh = sys.argv[6] if len(sys.argv) > 6 else ""
pct = round(s / b * 100, 1) if b else None
if pr is not None and pct is not None and abs(pr - pct) > 0.6: print("KUJDES: përqindja e raportuar", pr, "ndryshon nga e llogaritura", pct)
d["rreshtat"][k] = {"buxheti_final": b, "shpenzuar": s, "pct": pct, "pct_raportuar": pr, "burimi": u, "shenim": sh}
json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(k, pct)
