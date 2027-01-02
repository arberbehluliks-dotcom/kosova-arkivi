#!/usr/bin/env python3
"""Roboti i teksteve të vjetruara: gjen çfarë duhet dhe nuk shqetëson kot (rregull i pronarit, 2.1.2027)."""
import datetime, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import vjeteruar as v
S = datetime.date(2027, 1, 2); G = {"rreshtat": [["11/L-099", 1, "d", "Ligji provë"]], "gz": {"1": "28.12.2026"}}
def nr(t, lev=(), shq=None, sot=S): return len(v.gjej(sot, {"X 1": ["Vonuar", t]}, list(lev), G, shq or {}))
L = [{"lloji": "plan", "siguria": "e qartë", "kodi": "X 1", "data": "2027-01-01", "cka_ndodhi": "Ligji u botua."}]
R = [
 ("afati i kaluar gjendet", nr("Projektligji është planifikuar për 30 nëntor 2026."), 1),
 ("afati i ardhshëm jo", nr("Projektligji është planifikuar për 30 nëntor 2027."), 0),
 ("teksti tashmë i përditësuar jo", nr("Projektligji ishte planifikuar për 30 nëntor 2026, por miratimin nuk e gjetëm."), 0),
 ("ligji i botuar gjendet", nr("Ligji 11/L-099 pret votimin në Kuvend."), 1),
 ("ngjarje e kryer jo", nr("Qeveria e miratoi projektligjin më 30 mars 2026."), 0),
 ("lëvizja e re gjendet", nr("Ligji po hartohet.", L), 1),
 ("lëvizja e shqyrtuar jo", nr("Ligji po hartohet.", L, {"X 1": "2027-01-02"}), 0),
 ("lëvizja e re gjendet edhe pas shqyrtimit të muajit", nr("Ligji po hartohet.", [dict(L[0], data="2027-01-09")], {"X 1": "2027-01-02"}, datetime.date(2027, 1, 10)), 1),
 ("shifra vjetore pas 1 prillit", len(v.ende("Shifra e vitit 2026 nuk ka dalë ende", datetime.date(2027, 4, 2))), 1),
 ("shifra vjetore në janar jo", len(v.ende("Shifra e vitit 2026 nuk ka dalë ende", S)), 0),
 ("ligji që mungon te lista", len(v.faqja(S, "", "[]", G)), 1),
]
k = [e for e, a, b in R if a != b]
for e in k: print("❌", e)
print("Tekstet e vjetruara: " + ("❌" if k else f"{len(R)} raste ✅")); sys.exit(bool(k))
