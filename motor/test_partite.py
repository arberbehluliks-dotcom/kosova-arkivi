#!/usr/bin/env python3
"""Faqja e partive nis me pyetjet; pas përgjigjeve del tabela me ✅ (kërkesë e pronarit, 1.1.2027).
Raportuar 1.1.2027: kutia e pyetjeve ishte bosh, sepse dy elemente kishin të njëjtin id («kmq»). Asnjë id nuk përsëritet në faqe."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; gab = []; K = {q[0]: q for q in json.loads((R / "data" / "pohimet-partive.json").read_text(encoding="utf-8"))}
IK = {"po": "✅", "ndryshe": "🔄", "hesht": "➖"}
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 390, "height": 844}); g.on("pageerror", lambda e: gab.append("JS: " + str(e)))
    g.goto("file://" + str(R / "site" / "index.html")); g.wait_for_timeout(1500)
    for m in "home min plan pas kom eu eco rank p30 chain map zot qual sdg about prio krah mat skzh bes fav acc priv friend ark bux yrs hul".split():
        g.evaluate("m => goMode(m)", m); g.wait_for_timeout(60)
    d = g.evaluate("(() => { const n = {}; document.querySelectorAll('[id]').forEach(e => n[e.id] = (n[e.id] || 0) + 1); return Object.keys(n).filter(k => n[k] > 1); })()")
    if d: gab.append("id të përsëritura: " + ", ".join(d[:8]))
    g.evaluate("goMode('krah')"); g.wait_for_timeout(300)
    w = g.evaluate("(() => { const t = document.querySelector('#krahwrap').innerText; return t.slice(0, t.indexOf('Pajtohem')).split(/\\s+/).length; })()")
    if w > 45: gab.append(f"para përgjigjes së parë ka {w} fjalë (kufiri 45)")
    pare = set()
    for i in range(3):   # të tri grupet e pyetjeve
        n = 0
        while g.locator("#kmq [data-a]").count() and n < 20:
            a = ["Pajtohem", "Nuk pajtohem", "Neutral"][n % 3]; g.click(f'#kmq [data-a="{a}"]'); n += 1
            if not g.evaluate("!document.getElementById('kmq').hidden"): break
        if n != 12: gab.append(f"grupi {i + 1}: {n} pyetje, duhen 12")
        rr = g.evaluate("[...document.querySelectorAll('.km-r')].map(r => [r.dataset.q, [...r.querySelectorAll('summary [data-p]')].map(x => [x.dataset.p, x.textContent]), r.querySelectorAll('.km-p').length, r.querySelector('summary').children[1].textContent])")
        if len(rr) != 12: gab.append(f"tabela ka {len(rr)} rreshta")
        for q, c, nd, ti in rr:
            pare.add(q)
            if [x[0] for x in c] != ["AAK", "LDK", "PDK", "VV"]: gab.append("partitë nuk janë sipas alfabetit")
            if any(t != IK.get((K[q][3].get(pt) or ["?"])[0], "?") for pt, t in c): gab.append(f"{q}: shenja nuk pajtohet me programin")
            if nd != 4 or not ti: gab.append(f"{q}: mungojnë hollësitë ose përgjigjja ime")
        if g.evaluate("[...document.querySelectorAll('#kmres details')].some(x => x.open)"): gab.append("hollësitë janë të hapura që në fillim")
        if g.evaluate("document.documentElement.scrollWidth") > 390: gab.append("tabela del jashtë ekranit")
        g.evaluate("document.querySelector('.km-r').open = true")
        if not g.evaluate("document.querySelector('.km-r a').checkVisibility()"): gab.append("burimi nuk hapet me prekje")
        g.click("#kmre"); g.wait_for_timeout(150)
    if len(pare) != len(K): gab.append(f"tri grupet mbulojnë {len(pare)} nga {len(K)} çështje")
    b.close()
for x in gab[:12]: print("GABIM:", x)
print(f"Partitë: {len(gab)} gabime"); sys.exit(1 if gab else 0)
