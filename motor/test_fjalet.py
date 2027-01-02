#!/usr/bin/env python3
"""Asnjë fjalë nuk pritet në mes dhe asnjë faqe nuk del jashtë ekranit në telefon.
Raportuar nga pronari më 2.1.2027: te orientimi i partive dilte «Sigur-ia», «marr-ëdhë-niet». Kontrollohen të gjitha faqet, me çdo pjesë të hapur, në 360 dhe 412 px."""
import pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
JS = r"""() => { const o = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), r = document.createRange(); let n;
while (n = w.nextNode()) { const e = n.parentElement; if (!e || /^(SCRIPT|STYLE|TEXTAREA|OPTION)$/.test(e.tagName) || !e.checkVisibility()) continue;
  const re = /[A-Za-zÀ-ž]{3,}/g; let m; while (m = re.exec(n.data)) { r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length); const q = [...r.getClientRects()].filter(x => x.width > 0);
    if (q.length > 1 && q[q.length - 1].top - q[0].top > q[0].height * .6) o.push(m[0] + " (" + e.tagName.toLowerCase() + "." + e.className + ")"); } } return [...new Set(o)]; }"""
M = "home min plan pas kom eu eco rank p30 chain map zot qual sdg about prio krah mat skzh bes fav acc priv friend ark bux yrs hul".split()
def main():
    gab = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for W in (360, 412):
            g = b.new_page(viewport={"width": W, "height": 780}); g.goto("file://" + str(R / "site" / "index.html")); g.wait_for_timeout(1200)
            for m in M:
                g.evaluate("m => goMode(m)", m); g.wait_for_timeout(120)
                if m == "krah":   # edhe tabela, përputhja dhe orientimi pas përgjigjeve
                    for i in range(12): g.click('#kmq [data-a="%s"]' % ["Pajtohem", "Nuk pajtohem", "Neutral"][i % 3])
                if m == "map": g.evaluate("MAPSEL = 'Fushë Kosovë'; drawMap()")
                g.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)"); g.wait_for_timeout(80)
                x = g.evaluate(JS); h = g.evaluate("document.documentElement.scrollWidth")
                if x: gab.append(f"{W}px, faqja {m}: fjalë të prera: " + "; ".join(x[:6]))
                if h > W: gab.append(f"{W}px, faqja {m}: del jashtë ekranit ({h})")
            g.close()
        b.close()
    for x in gab: print("GABIM:", x)
    print(f"Fjalët: {len(gab)} gabime"); return 1 if gab else 0
if __name__ == "__main__": sys.exit(main())
