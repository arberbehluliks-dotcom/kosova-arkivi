#!/usr/bin/env python3
"""Kartat «Kosova sot» duhet t'i kuptojë qytetari laik (raportuar 1.1.2027: «E komplikuar për qytetarin laik»).
Karta e hapur ka pak fjalë, burimi hapet me prekje dhe shifra e thjeshtuar pajtohet me shifrën e plotë."""
import pathlib, re, sys
from playwright.sync_api import sync_playwright
U = "file://" + str(pathlib.Path(__file__).resolve().parent.parent / "site" / "index.html"); gab = []
def nr(t):   # numri i parë: «€6,459» / «€6.459» -> 6459; «44.6%» / «5,9%» -> 44.6 / 5.9
    m = re.search(r"\d[\d.,]*", t).group(0).rstrip(".,")
    return float(re.sub(r"[.,]", "", m)) if re.fullmatch(r"\d+[.,]\d{3}", m) else float(m.replace(",", "."))
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 390, "height": 844}); g.on("pageerror", lambda e: gab.append("JS: " + str(e))); g.goto(U); g.wait_for_timeout(1200)
    for q, v, t in g.evaluate("BOARDDATA.map(b => [b.q, b.v, (BOARDTHJ[b.q] || {}).v || ''])"):
        if not t: gab.append(f"{q}: pa përgjigje të thjeshtë")
        elif q not in ("Rruga drejt BE-së", "Gjyqësori") and abs(nr(v) - nr(t)) > 0.51: gab.append(f"{q}: shifra e thjeshtë «{t}» nuk pajtohet me «{v}»")
    # shiriti i një karte «X nga 100» tregon X, jo largësinë nga synimi
    for t, w in g.evaluate("[...document.querySelectorAll('#board details.kb')].map(d => [d.querySelector('.kb-v').textContent, d.querySelector('.kb-t i') ? parseFloat(d.querySelector('.kb-t i').style.width) : null])"):
        if w is not None and " nga 100" in t and abs(nr(t) - w) > 1: gab.append(f"«{t}»: shiriti tregon {w}%")
    for i, (w, lidhje, gj) in enumerate(g.evaluate("""[...document.querySelectorAll('#board details.kb')].map(d => { d.open = true; const a = d.innerText.split(/\\s+/).length, l = [...d.querySelectorAll('a')].filter(x => x.checkVisibility()).length;
            const h = d.querySelector('.kb-h'); h.open = true; const n = h.querySelectorAll('a').length; h.open = false; d.open = false; return [a, l, n]; })""")):
        if w > 60: gab.append(f"karta {i + 1}: {w} fjalë kur hapet (kufiri 60)")
        if lidhje: gab.append(f"karta {i + 1}: burimet duken para se të preken")
        if not gj: gab.append(f"karta {i + 1}: pa burim te hollësitë")
    if g.evaluate("document.documentElement.scrollWidth") > 390: gab.append("faqja del jashtë ekranit")
    b.close()
for x in gab: print("GABIM:", x)
print(f"Kartat: {len(gab)} gabime"); sys.exit(1 if gab else 0)
