#!/usr/bin/env python3
"""Shton rreshta te data/komunat-plani-veprimit.json nga një skedar JSON (listë objektesh me çelësat k,s,t,af,pl,sp,rs,rl,bu,bl).
Nuk shton dublikate (k + t). Statuset e lejuara: Realizuar, Në proces, Në përgatitje, Pa progres, Vonuar, Ngecur, Pa të dhëna.
Pas shtimit: python3 motor/ndertimi.py"""
import json, sys, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "data" / "komunat-plani-veprimit.json"
OK = {"Realizuar", "Në proces", "Në përgatitje", "Pa progres", "Vonuar", "Ngecur", "Pa të dhëna"}
def main(f):
    d = json.load(open(P, encoding="utf8")); new = json.load(open(f, encoding="utf8"))
    have = {(r["k"], r["t"]) for r in d["rreshtat"]}; n = 0
    for r in new:
        assert r["rs"] in OK, r
        assert all(k in r for k in ("k","s","t","af","pl","sp","rs","rl","bu","bl")), r
        if (r["k"], r["t"]) in have: continue
        d["rreshtat"].append(r); n += 1
    json.dump(d, open(P, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("shtuar", n, "gjithsej", len(d["rreshtat"]))
main(sys.argv[1])
