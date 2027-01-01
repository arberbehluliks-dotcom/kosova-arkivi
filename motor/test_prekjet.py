#!/usr/bin/env python3
"""Rregulli i pronarit: kudo që preket një komunë, në ekran duhet të dalin menjëherë të dhënat e saj.
Raportuar më 22.12.2026: prekja te «Të gjitha komunat në këtë shtresë» dukej sikur s'bënte asgjë (paneli ndryshonte jashtë ekranit)."""
import pathlib, re, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
SHIH = """() => { const p = document.querySelector('#mpanel'), h = p && p.querySelector('h3'); if (!h || !h.offsetParent) return null;
  const r = h.getBoundingClientRect(); return [h.innerText.trim(), Math.round(r.top), innerHeight, p.innerText.includes('Sa para ka komuna')]; }"""
RASTET = [("lista e hartës", "map", '#mlist button[data-k="{}"]'), ("pika në hartë", "map", '#mapsvg g[data-k="{}"]'), ("lista e buxhetit", "bux", '#kbxbox [data-kgo="{}"]'), ("kartat e komunave", "kom", '#komcards [data-kgo="{}"]'), ("gjej komunën tënde", "kom", '#kmpick [data-kgo="{}"]')]

KONTRAST = """s => { const c = x => { let m = x.match(/[\\d.]+/g).map(Number); if (/^color\\(srgb/.test(x)) m = m.map((v, i) => i < 3 ? v * 255 : v); return m.length < 4 ? [...m, 1] : m; }, L = m => { const f = m.slice(0, 3).map(v => (v /= 255) <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4)); return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const out = []; document.querySelectorAll(s + ' *').forEach(e => { if (!e.offsetParent || ![...e.childNodes].some(n => n.nodeType === 3 && /[a-z0-9]/i.test(n.textContent))) return;
    let b = e, bg = null, gr = null; while (b) { const q = c(getComputedStyle(b).backgroundColor); const gi = getComputedStyle(b).backgroundImage; if (/linear-gradient/.test(gi)) { gr = (gi.match(/rgba?\\([^)]*\\)/g) || []).map(c).filter(v => v[3] > .9); if (gr.length) { bg = gr[0]; break; } } if (q[3] > .9) { bg = q; break; } b = b.parentElement; } if (!bg) return;
    const st = getComputedStyle(e), a = L(c(st.color)), k = Math.min(...(gr && gr.length ? gr : [bg]).map(v => { const z = L(v); return (Math.max(a, z) + .05) / (Math.min(a, z) + .05); })), madh = parseFloat(st.fontSize) >= 24 || (parseFloat(st.fontSize) >= 18.6 && st.fontWeight >= 700);
    if (k < (madh ? 3 : 4.5)) out.push(k.toFixed(1) + ' «' + e.textContent.trim().slice(0, 40) + '»'); }); return out; }"""

FAQET = "home min plan pas kom eu eco rank p30 chain map zot qual sdg about prio krah mat skzh bes fav acc priv friend ark bux yrs hul".split()

def main():
    gab = []
    # Ngjyra që përdoren por nuk janë përcaktuar (kështu u bë e bardhë karta e buxhetit në pamjen e errët, 22.12.2026)
    s = (R / "site" / "index.html").read_text(encoding="utf8")
    pa = set(re.findall(r"var\((--[\w-]+)", s)) - set(re.findall(r"(--[\w-]+)\s*:", s)) - set(re.findall(r"setProperty\([\"'](--[\w-]+)", s))
    if pa: gab.append("ngjyra të papërcaktuara: " + ", ".join(sorted(pa)))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 390, "height": 800}, has_touch=True)
        pg.goto("file://" + str(R / "site" / "index.html")); pg.wait_for_timeout(1500)
        for emri, mode, sel in RASTET:
            for k in ("Pejë", "Zveçan"):
                pg.evaluate("m => goMode(m)", mode); pg.wait_for_timeout(400)
                pg.evaluate("s => { const e = document.querySelector(s); e.scrollIntoView({block: 'center'}); e.dispatchEvent(new MouseEvent('click', {bubbles: true})); }", sel.format(k)); pg.wait_for_timeout(1400)
                r = pg.evaluate(SHIH)
                if not r or r[0] != k or not (0 <= r[1] < r[2] * .5) or not r[3]: gab.append(f"{emri}, {k}: {r}")
        n = pg.evaluate("Object.keys(MAPLL).filter(n => { MAPSEL = n; drawMap(); return !document.querySelector('#mpanel').innerText.includes('Sa para ka komuna'); })")
        if n: gab.append("pa të dhëna në panel: " + ", ".join(n))
        # v276: «Komunat» nis me emrat e 38 komunave; krahasimet hapen me prekje; çdo emër në tabelat e faqes është komunë e njohur («Parteš», «Skenderaj» nuk hapnin asgjë)
        pg.evaluate("goMode('kom')"); pg.wait_for_timeout(400)
        if pg.evaluate("document.querySelectorAll('#kmpick [data-kgo]').length") != 38: gab.append("«Gjej komunën tënde» nuk i ka 38 komunat")
        if pg.evaluate("document.querySelectorAll('.km-a[open]').length"): gab.append("krahasimet e komunave janë të hapura që në fillim")
        if pg.evaluate("document.documentElement.scrollHeight") > 800 * 7: gab.append("faqja «Komunat» është më e gjatë se 7 ekrane")
        n = pg.evaluate("[...document.querySelectorAll('.km-a > summary .cnt')].filter(x => !x.textContent.trim()).length")
        if n: gab.append(f"{n} krahasime pa përgjigje të shkurtër")
        n = pg.evaluate("[...document.querySelectorAll('#komwrap .kdr > b, #komwrap [data-kgo]')].map(x => (x.getAttribute('data-kgo') || x.textContent).trim()).filter(x => !MAPLL[x])")
        if n: gab.append("emra komunash që nuk hapin asgjë: " + ", ".join(sorted(set(n))))
        pg.fill("#kmfind", "peje"); n = pg.evaluate("[...document.querySelectorAll('#kmpick button')].filter(x => !x.hidden).map(x => x.dataset.kgo)"); pg.fill("#kmfind", "")
        if n != ["Pejë"]: gab.append(f"kërkimi «peje» jep {n}")
        # Kërkuar 25.12.2026: numri i dëgjimeve publike del te profili i çdo komune; mungesa e dëshmisë nuk shkruhet si «0»
        n = pg.evaluate("Object.keys(MAPLL).filter(n => { MAPSEL = n; drawMap(); const c = document.querySelector('#mpanel .dgj'); return !c || !/^(–|[1-9]\\d*\\+?)$/.test(c.querySelector('.kbu-t > b').textContent); })")
        if n: gab.append("pa dëgjimet publike në profil: " + ", ".join(n))
        # Raportuar 22.12.2026: «1 pikë në treguesit e arsimit, maksimumi 6» nuk kuptohej. Paneli flet me shërbime, shirita dhe fjalë të zakonshme.
        n = pg.evaluate("Object.keys(MAPLL).filter(n => { MAPSEL = n; drawMap(); const p = document.querySelector('#mpanel'), t = p.innerText; return p.querySelectorAll('details.shr').length !== 16 || !t.includes('Shkollat') || /Maksimumi në tabelë|pikë në treguesit|undefined|\\bNaN\\b/.test(t); })")
        if n: gab.append("paneli pa shërbimet e lexueshme: " + ", ".join(n))
        # Pamja e errët dhe e çelët: teksti i kartës së komunës dhe i listës së buxhetit duhet të lexohet (kontrast ≥ 4.5 për tekstin, ≥ 3 për titujt e mëdhenj)
        for tema in ("dark", "light"):
            pg.emulate_media(color_scheme=tema); pg.evaluate("() => { goMode('map'); MAPSEL = 'Pejë'; drawMap(); }"); pg.wait_for_timeout(300)
            keq = pg.evaluate(KONTRAST, "#mpanel"); pg.evaluate("goMode('bux')"); pg.wait_for_timeout(300); keq += pg.evaluate(KONTRAST, "#kbxbox")
            if keq: gab.append(f"kontrast i dobët ({tema}): " + "; ".join(keq[:5]))
            for m in FAQET:   # çdo faqe, me të gjitha pjesët e hapura
                pg.evaluate("m => goMode(m)", m); pg.wait_for_timeout(250); pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                keq = sorted(set(pg.evaluate(KONTRAST, "body")), key=lambda x: float(x.split()[0]))
                if keq: gab.append(f"kontrast i dobët ({tema}, faqja {m}, {len(keq)}): " + "; ".join(keq[:4]))
        b.close()
    for g in gab: print("GABIM:", g)
    print(f"{len(RASTET) * 2} prekje; {len(gab)} gabime"); return 1 if gab else 0
if __name__ == "__main__": sys.exit(main())
