#!/usr/bin/env python3
"""Faqja duhet të jetë e lehtë për qytetarin (kritikë e raportuar më 1.1.2027: «shumë informacione, qytetari nuk gjendet»).
Kufijtë: faqja e parë e shkurtër, asnjë faqe më e gjerë se ekrani, butonat poshtë çojnë ku duhet, prekjet së paku 44 px."""
import pathlib, sys
from playwright.sync_api import sync_playwright
from test_prekjet import FAQET
U = "file://" + str(pathlib.Path(__file__).resolve().parent.parent / "site" / "index.html"); gab = []
def prit(k, t):
    if not k: gab.append(t)
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in ((390, 844), (360, 640)):
        c = b.new_context(viewport={"width": w, "height": h}, is_mobile=True, has_touch=True, service_workers="block"); g = c.new_page(); g.on("pageerror", lambda e: gab.append("JS: " + str(e)))
        g.goto(U); g.wait_for_timeout(1200)
        L, F, G = g.evaluate("[document.documentElement.scrollHeight, document.body.innerText.split(/\\s+/).length, document.documentElement.scrollWidth]")
        prit(L < 2300, f"faqja e parë {w}px është e gjatë: {L}px (kufiri 2300)"); prit(F < 260, f"faqja e parë ka {F} fjalë (kufiri 260)"); prit(G <= w, f"faqja e parë del jashtë ekranit {w}px: {G}")
        prit(g.evaluate("document.getElementById('hpq').getBoundingClientRect().bottom < innerHeight / 2"), "kutia e pyetjes nuk duket në krye")
        prit(g.evaluate("document.querySelector('.topbar').offsetHeight") < 70, "koka e faqes thyhet në dy rreshta")
        keq = g.evaluate("[...document.querySelectorAll('#hub button, #hub summary, #hub select, #tabbar button')].filter(e => e.offsetParent && !e.closest('#board,.hpmap .hm,.hpind') && e.getBoundingClientRect().height < 43.5).map(e => e.textContent.slice(0, 25))")
        prit(not keq, "butona të vegjël: " + "; ".join(keq[:5]))
        for t, prova in (("map", "MODE === 'map'"), ("home", "MODE === 'home'"), ("find", "document.activeElement.id === 'q'"), ("home", "document.getElementById('q').offsetParent === null"), ("menu", "!document.getElementById('menupanel').hidden")):
            g.click(f'#tabbar [data-tb="{t}"]'); g.wait_for_timeout(250); prit(g.evaluate(prova), f"butoni poshtë «{t}» nuk punon ({w}px)")
        g.click("#menuclose"); g.fill("#hpq", "Sa është paga minimale?"); g.click("#hpask button"); g.wait_for_timeout(700); prit("€500" in g.inner_text("#asmsgs"), "pyetja nga faqja e parë nuk merr përgjigje"); g.click("#asx")
        g.click('#tabbar [data-tb="map"]'); g.select_option("#mapsel", "Prizren"); g.wait_for_timeout(1200); prit(g.evaluate("document.querySelector('#mpanel h3').innerText.startsWith('Prizren')"), "zgjedhja e komunës nuk e hap komunën")
        for m in FAQET:
            g.evaluate("m => goMode(m)", m); g.wait_for_timeout(200); x = g.evaluate("document.documentElement.scrollWidth"); prit(x <= w + 1, f"faqja {m} del jashtë ekranit {w}px: {x}")
        c.close()
    b.close()
for x in gab: print("GABIM:", x)
print(f"Pamja: {len(gab)} gabime"); sys.exit(1 if gab else 0)
