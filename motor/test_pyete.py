#!/usr/bin/env python3
"""Test regresioni për «Pyete Kosovën»: pyetje me komunë + temë.
Rregulli: kur pyetja ka temë (p.sh. «autostrada e Gjilanit»), përgjigjja nuk guxon të jetë karta e përgjithshme e komunës
ose një listë aktivitetesh pa lidhje me temën. Ekzekuto para çdo commit-i që prek chat-in: python3 motor/test_pyete.py"""
import re, sys, pathlib
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
TEMAT = ["autostrada", "shkolla", "ujësjellësi", "spitali", "rruga", "mbeturinat", "stadiumi", "parku"]
JS = """q => new Promise(r => { var i = document.getElementById('asin'), n = document.getElementById('asmsgs');
  var c = n.children.length; i.value = q; var f = i.form;
  if (f) f.dispatchEvent(new Event('submit', {cancelable: true})); else i.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter', bubbles: true}));
  var t = 0, iv = setInterval(function () { t++; if (n.children.length > c + 1 && t > 2 || t > 40) { clearInterval(iv); r(n.lastElementChild ? n.lastElementChild.innerText : ''); } }, 50); })"""
def main():
    gabime = []; n = 0
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 412, "height": 900}); err = []
        pg.on("pageerror", lambda e: err.append(str(e)))
        import os; pg.goto("file://" + os.environ.get("PYETE_FAQJA", str(R / "site" / "index.html"))); pg.wait_for_timeout(1500)
        koms = pg.evaluate("Object.keys(window.MAPLL || {})") or []
        if not koms: print("GABIM: s'u gjetën komunat (MAPLL)"); return 1
        bare = {}
        for t in TEMAT:
            a0 = pg.evaluate(JS, t)
            # Vetëm plani kombëtar dhe vetëm titujt që nuk përmendin një komunë: deri më 22.12.2026 këtu merrej titulli i parë,
            # edhe kur ishte projekt i një komune tjetër, dhe testi e kërkonte gabimin (p.sh. «Rruga e Mamushë» → rrugët e Mitrovicës).
            komb = a0.split("Në planet e komunave")[0] if "Në planin e punës 2021–2025 ka" in a0 else ""
            # 24.12.2026: përgjigjja vjen në një rresht të vetëm; titulli mbaron te kodi «PKZH …». Më parë këtu hynte edhe shpjegimi, prandaj
            # çdo shpjegim i ri që përmendte një komunë e fikte kontrollin e temës.
            full = [x.split("PKZH ")[0].strip() for x in komb.split("•")[1:] if "PKZH " in x]
            tit = [x[:30] for x in full]
            bare[t] = [x for x, f in zip(tit, full) if not any(k.split()[0][:5].lower() in f.lower() for k in koms)]
        assert sum(1 for t in TEMAT if bare[t]) >= 3, "testi i temave kombëtare nuk po kontrollon asgjë"
        for k in koms:
            for t in TEMAT:
                q = f"{t.capitalize()} e {k}"; n += 1
                a = pg.evaluate(JS, q)
                if bare[t] and not any(x in a for x in bare[t]) and not re.search(r"kemi \d+ aktivitet[e]? për këtë temë", a):
                    gabime.append((q, "tema ka të dhëna kombëtare por përgjigja i humbi (u kthye vetëm komuna)"))
                if re.search(r"kemi \d+ aktivitet[e]?:", a) and "për këtë temë" not in a and "kombëtare" not in a:
                    gabime.append((q, "karta e komunës pa lidhje me temën"))
                if not a.strip(): gabime.append((q, "përgjigje bosh"))
                if "Në planet e komunave 2026" in a: gabime.append((q, "përgjigjja për një komunë sjell projekte të komunave të tjera"))   # raportuar 22.12.2026: «unaza e prishtines» → Dragash
                if "Rruga drejt BE-së" in a: gabime.append((q, "karta «Rruga drejt BE-së» e përputhur rastësisht me fjalën «rruga» (pyetja nuk është për BE)"))
            a = pg.evaluate(JS, k)
            if k.lower()[:5] not in a.lower(): gabime.append((k, "pyetja vetëm me emrin nuk e hap komunën"))
        import json
        for c in json.loads((R / "motor" / "pyete_pritjet.json").read_text(encoding="utf8")):
            a = pg.evaluate(JS, c["q"]); n += 1
            for x in c.get("te_gjitha", []):   # 31.12.2026: «ka» kërkon vetëm një përputhje dhe fshihte gabime në pjesën tjetër të përgjigjes
                if x not in a: gabime.append((c["q"], "mungon: " + x))
            if c["ka"] and not any(x in a for x in c["ka"]): gabime.append((c["q"], "mungon çfarë pritej: " + " / ".join(c["ka"])))
            if c.get("para") and c["para"] not in (a.split("•") + ["", ""])[1]: gabime.append((c["q"], "i pari duhet të jetë: " + c["para"]))
            for x in c["nuk"]:
                if x in a: gabime.append((c["q"], "përmban çfarë s'duhet: " + x))
        # Mbulimi: çdo aktivitet i planeve duhet të gjendet kur pyetet me titullin (kampion fiks: çdo i 14-ti i planit kombëtar, çdo i 7-ti i komunave).
        # Matja e plotë (17.12.2026): komunat 275/276, plani kombëtar 541/547 → kampioni duhet të kalojë plotësisht.
        import json as _j
        _pl = lambda x: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).lower()
        _kj = lambda t: re.sub(r"\s+", " ", t).lower()[:28]
        pk = pg.evaluate("(window.PKZH||[]).map(r=>r[1])") or []
        kv = _j.loads((R / "data" / "komunat-plani-veprimit.json").read_text(encoding="utf8"))["rreshtat"]
        pyet = [(t, t) for t in pk[::14]] + [(r["t"], r["k"] + ": " + r["t"]) for r in kv[::7]]
        for t, q in pyet:
            n += 1
            if _kj(t) not in _pl(pg.evaluate(JS, q)) and _kj(t)[:18] not in _pl(pg.evaluate(JS, q)): gabime.append((q[:80], "aktiviteti i planit nuk gjendet nga pyetja me titullin e tij"))
        if err: gabime.append(("JS", "; ".join(err[:3])))
        b.close()
    for g in gabime[:40]: print("GABIM:", *g)
    print(f"{n} pyetje komunë+temë; {len(gabime)} gabime"); return 1 if gabime else 0
sys.exit(main())
