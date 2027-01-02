#!/usr/bin/env python3
"""Faqja e partive: nis me pyetjet, pastaj krahasimi me fjalë, dhe kërkimi i çështjeve në programet e partive (kërkesa të pronarit, 1.1.2027).
Raportuar 1.1.2027: kutia e pyetjeve ishte bosh, sepse dy elemente kishin të njëjtin id («kmq»). Asnjë id nuk përsëritet në faqe.
Po atë ditë: pozicionet e LDK-së vinin nga programi i vitit 2024, ndërsa 113 zotimet e vitit 2026 ishin të lexuara; «pensioni» duhet të japë 300 €."""
import functools, http.server, json, pathlib, subprocess, sys, threading
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; gab = []; K = {q[0]: q for q in json.loads((R / "data" / "pohimet-partive.json").read_text(encoding="utf-8"))}
IK = {"po": "E mbështet", "ndryshe": "Ofron diçka tjetër", "hesht": "Nuk e trajton"}
# pyetja e qytetarit → çështja që duhet të dalë, dhe partia me fjalën që duhet të shihet te teksti i programit
KERKO = [("Sa do të jetë pensioni?", "pensione", "LDK", "300 euro"), ("pensionet", "pensione", "AAK", "250 euro"), ("Sa do të rriten pagat?", "pagat", "PDK", "50%"), ("A do të ulet rryma?", "tvsh-en", "PDK", "TVSH"),
         ("drita", "tvsh-en", "LDK", "energjis"), ("Çfarë marrin fëmijët?", "femije", "PDK", "50 euro"), ("A do të ketë sigurime shëndetësore?", "shendet", "LDK", "3.5%"), ("A ka ndihmë për banesë?", "banesa", "LDK", "100,000"),
         ("çerdhe", "cerdhe", "LDK", "çerdhe"), ("korrupsioni", "antikorrupsion", "VV", "korrupsion"), ("uji", "uji", "VV", "uj"), ("papunësia", "fondpun", "PDK", "Papunësi"), ("policia", "", "PDK", "Polici"), ("Trepça", "", "VV", "Trepç"), ("hekurudha", "hekurudha", "VV", "Gjakov"), ("diaspora", "diaspora", "VV", "Diaspor")]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def main():
    T = json.loads((R / "data" / "programet-teksti.json").read_text(encoding="utf-8"))["dok"]
    if [d["p"] for d in T] != ["AAK", "LDK", "LDK", "PDK", "VV"]: gab.append("programet-teksti.json: mungon një program")
    for d in T:
        if sum(len(f[1]) for f in d["f"]) < 45000: gab.append(f"{d['p']} {d['t']}: teksti është i cunguar")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(R))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={"width": 390, "height": 844}); g.on("pageerror", lambda e: gab.append("JS: " + str(e)))
        g.goto(f"http://127.0.0.1:{srv.server_port}/site/index.html"); g.wait_for_timeout(2000)
        for m in "home min plan pas kom eu eco rank p30 chain map zot qual sdg about prio krah mat skzh bes fav acc priv friend ark bux yrs hul".split():
            g.evaluate("m => goMode(m)", m); g.wait_for_timeout(60)
        d = g.evaluate("(() => { const n = {}; document.querySelectorAll('[id]').forEach(e => n[e.id] = (n[e.id] || 0) + 1); return Object.keys(n).filter(k => n[k] > 1); })()")
        if d: gab.append("id të përsëritura: " + ", ".join(d[:8]))
        g.evaluate("goMode('krah')"); g.wait_for_timeout(300)
        w = g.evaluate("(() => { const t = document.querySelector('#krahwrap').innerText; return t.slice(0, t.indexOf('Pajtohem')).split(/\\s+/).length; })()")
        if w > 45: gab.append(f"para përgjigjes së parë ka {w} fjalë (kufiri 45)")
        if not g.evaluate("document.getElementById('tmin').checkVisibility() && document.querySelectorAll('#tmq button').length >= 6"): gab.append("kërkimi nuk shihet pa u hapur")
        y = g.evaluate("[...document.querySelectorAll('#kmq, #tmcard')].map(e => e.getBoundingClientRect().top)")
        if not y[0] < y[1]: gab.append("pyetjet duhet të vijnë para kërkimit")
        # kërkimi
        for q, ces, pt, fj in KERKO:
            g.fill("#tmin", q); g.wait_for_timeout(300); g.wait_for_selector("#tmres .pg-p[data-p=VV]", timeout=8000)
            rr = g.evaluate("[...document.querySelectorAll('#tmres details[data-q]')].map(r => r.dataset.q)")
            if ces and ces not in rr and not any(ces in x for x in rr[:4]): gab.append(f"«{q}»: mungon çështja {ces} ({rr[:4]})")
            t = g.evaluate("p => document.querySelector(`#tmres .pg-p[data-p=\"${p}\"]`).textContent", pt)
            if fj.lower() not in t.lower(): gab.append(f"«{q}»: te {pt} nuk del «{fj}»: {t[:120]}")
            if g.evaluate("[...document.querySelectorAll('#tmres .pg-p')].map(x => x.dataset.p).join()") != "AAK,LDK,PDK,VV": gab.append("kërkimi: partitë jo sipas alfabetit")
            if g.evaluate("document.documentElement.scrollWidth") > 390: gab.append(f"«{q}»: del jashtë ekranit")
            if g.evaluate("[...document.querySelectorAll('#tmres .pg-d p')].some(x => !x.querySelector('a[href^=http]'))"): gab.append(f"«{q}»: pjesë pa lidhje te burimi")
        g.fill("#tmin", "<img src=x onerror=alert(1)> pensioni"); g.wait_for_timeout(500)
        if g.evaluate("document.querySelectorAll('#tmres img').length"): gab.append("kërkimi nuk e pastron tekstin e shkruar")
        g.fill("#tmin", "xyzqwv"); g.wait_for_timeout(600)
        if g.evaluate("document.querySelectorAll('#tmres .pg-d').length"): gab.append("fjala e pakuptimtë jep rezultate")
        g.fill("#tmin", ""); g.wait_for_timeout(400)
        if g.evaluate("document.getElementById('tmres').textContent.length || document.getElementById('tmq').hidden"): gab.append("fshirja e kërkimit nuk e pastron faqen")
        # pyetësori
        pare = set()
        for i in range(3):   # të tri grupet e pyetjeve
            n = 0
            while g.locator("#kmq [data-a]").count() and n < 20:
                a = ["Pajtohem", "Nuk pajtohem", "Neutral"][n % 3]; g.click(f'#kmq [data-a="{a}"]'); n += 1
                if not g.evaluate("!document.getElementById('kmq').hidden"): break
            if n != 12: gab.append(f"grupi {i + 1}: {n} pyetje, duhen 12")
            # 2.1.2027: tabela me ✅🔄➖ «e pakuptueshme edhe për mua»; u kthye paraqitja e mëhershme me fjalë: orientimi, pasqyra ✔/✕, përputhja, pastaj çdo çështje
            tt = g.evaluate("[...document.querySelectorAll('#kmres .km-t > h3')].map(x => x.textContent)")
            if not g.evaluate("[...document.querySelectorAll('#kmres .km-t')].pop().classList.contains('or-card')"): gab.append("orientimi duhet të jetë i fundit (kërkuar 2.1.2027)")
            if tt != ["Pasqyra: ku përputhen përgjigjet e tua", "Përputhja e përgjigjeve të tua me programet", "Orientimi im sipas çështjeve"]: gab.append(f"renditja e rezultateve ka ndryshuar: {tt}")
            # raportuar 2.1.2027: «këtu duhet të përfshihen 12 përgjigjet»; «Neutral» mungonte te pasqyra
            mx = g.evaluate("[...document.querySelectorAll('#kmres .mx tr')].slice(1).map(x => x.querySelector('small').textContent)")
            if len(mx) != 12 or sum("neutral" in x for x in mx) != 4: gab.append(f"pasqyra ka {len(mx)} përgjigje, duhen 12: {mx}")
            if g.evaluate("/[✅🔄➖]/u.test(document.querySelector('#kmres').textContent)"): gab.append("tabela me simbole u kthye")
            rr = g.evaluate("[...document.querySelectorAll('#kmres .km-t[data-q]')].map(r => [r.dataset.q, [...r.querySelectorAll('.km-p')].map(x => [x.querySelector('b').firstChild.textContent, (x.querySelector('.km-b') || {}).textContent || '?']), r.querySelector('.km-chip:last-of-type').textContent])")
            if len(rr) != 12: gab.append(f"janë {len(rr)} çështje, duhen 12")
            for q, c, ti in rr:
                pare.add(q)
                if [x[0] for x in c] != ["AAK", "LDK", "PDK", "VV"]: gab.append("partitë nuk janë sipas alfabetit")
                if any(IK.get((K[q][3].get(pt) or ["?"])[0], "?") not in t for pt, t in c): gab.append(f"{q}: etiketa nuk pajtohet me programin")
                # kërkuar 2.1.2027: te secila përgjigje shkruhet me programin e cilës parti përputhet
                po = ", ".join(x for x in ("AAK", "LDK", "PDK", "VV") if (K[q][3].get(x) or ["?"])[0] == "po"); me = g.evaluate("q => document.querySelector(`#kmres .km-t[data-q=\"${q}\"] .km-me`).textContent", q)
                if me not in ([f"Përputhet me: {po}", f"Nuk përputhet me: {po}", f"E kanë në program: {po}"] if po else ["Asnjë parti nuk e ka këtë në program"]): gab.append(f"{q}: «{me}», por e kanë {po}")
                if "Përgjigjja ime" not in ti: gab.append(f"{q}: mungon përgjigjja ime")
            if g.evaluate("document.documentElement.scrollWidth") > 390: gab.append("rezultatet dalin jashtë ekranit")
            # kërkuar 2.1.2027: «Pyetësori i ri» lart, që ta shohë qytetari
            if not g.evaluate("document.querySelector('#kmres').firstElementChild.id === 'kmre'"): gab.append("«Pyetësor i ri» nuk është në krye të rezultateve")
            g.click("#kmre"); g.wait_for_timeout(150)
        if len(pare) != len(K): gab.append(f"tri grupet mbulojnë {len(pare)} nga {len(K)} çështje")
        b.close()
    srv.shutdown()
    for x in gab[:14]: print("GABIM:", x)
    print(f"Partitë: {len(gab)} gabime"); return 1 if gab else 0
if __name__ == "__main__": sys.exit(main())
