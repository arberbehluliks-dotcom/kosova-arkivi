#!/usr/bin/env python3
"""Rregull i pronarit, 1.1.2027: «Ne nuk duam të largojmë të dhëna». Kur faqja e qytetarit thjeshtohet, çdo e dhënë mbetet te «Për hulumtues»."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; gab = []
L = lambda f: json.loads((R / "data" / f).read_text(encoding="utf-8"))
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 390, "height": 844}); g.on("pageerror", lambda e: gab.append("JS: " + str(e)))
    g.goto("file://" + str(R / "site" / "index.html")); g.wait_for_timeout(1500); g.evaluate("goMode('hul')"); g.wait_for_timeout(600)
    T = {k: g.evaluate("k => (document.getElementById(k) || {textContent: ''}).textContent", k) for k in ("hul-vite", "hul-ndq", "hul-qar", "hul-pqv", "hul-b", "hul-lx", "hul-pl")}
    def ka(k, x, c):
        if x not in T[k]: gab.append(f"{c} mungon te {k}: {x[:60]}")
    S = L("krahasime.json")["seri"]
    for s in S:
        ka("hul-vite", s["t"], "seria"); ka("hul-vite", s["src"], "burimi")
    if {"gdp-usd", "gdpg-bb", "dhun"} - {s["id"] for s in S}: gab.append("një seri e vjetër u hoq nga data/krahasime.json")
    n = g.evaluate("[...document.querySelectorAll('#hul-vite tbody td')].filter(x => x.textContent !== '–').length")
    if n != sum(len(s["d"]) for s in S): gab.append(f"vlera në tabelë {n}, te të dhënat {sum(len(s['d']) for s in S)}")
    for r in L("ndryshimet-qeverise.json")["rreshtat"]: ka("hul-ndq", r["t"], "ndryshimi"); ka("hul-ndq", r["s"], "shënimi")
    for r in L("qeveria-arritjet.json")["tregues"]: ka("hul-qar", r["t"], "shifra e Qeverisë")
    for r in L("pohimet-qeverise.json")["rreshtat"]: ka("hul-pqv", r["tema"], "pohimi")
    for r in L("bilanci-interpretim.json")["sektoret"].values(): ka("hul-lx", r["lexim"], "leximi"); ka("hul-lx", r["kujdes"], "kujdesi")
    for q, v, c in g.evaluate("BOARDDATA.map(b => [b.q, b.v, b.cap])"): ka("hul-b", q + ": " + v, "treguesi"); ka("hul-b", c, "synimi")
    if g.evaluate("[...document.querySelectorAll('#hul-pl tbody tr')].reduce((a, r) => a + +r.children[1].textContent, 0) !== PKZH.length"): gab.append("aktivitetet e planit nuk mbyllen")
    if g.evaluate("[...document.querySelectorAll('#hul-pl tbody tr')].some(r => +r.children[1].textContent !== [2,3,4,5,6].reduce((a, i) => a + +r.children[i].textContent, 0))"): gab.append("një rresht i planit nuk mbyllet")
    if g.evaluate("document.documentElement.scrollWidth") > 390: gab.append("faqja del jashtë ekranit")
    for m in ("home", "min", "kom", "yrs"):
        g.evaluate("m => goMode(m)", m); g.wait_for_timeout(200)
        if not g.evaluate("document.getElementById('hulbar').checkVisibility()"): gab.append(f"{m}: mungon hyrja për hulumtues")
    g.evaluate("goMode('yrs')"); g.wait_for_timeout(300)
    if g.evaluate("document.querySelectorAll('.yr-a[open]').length") or g.evaluate("document.documentElement.scrollHeight") > 844 * 7: gab.append("«Ndër vite» nuk është e shkurtër")
    b.close()
for x in gab: print("GABIM:", x)
print(f"Për hulumtues: {len(gab)} gabime"); sys.exit(1 if gab else 0)
