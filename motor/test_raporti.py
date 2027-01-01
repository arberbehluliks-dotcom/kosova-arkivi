#!/usr/bin/env python3
"""Raporti sipas porosisë: çfarë sheh qytetari falas, i regjistruari dhe abonenti; porosia para hyrjes; aplikacioni pa çmime; administratori."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; U = "file://" + str(R / "site" / "index.html"); gab = []
def prit(k, t):
    if not k: gab.append(t)
def main():
    with sync_playwright() as p:
        b = p.chromium.launch(); er, th, gj = [], [], {"ime": None, "of": {}}
        H = {"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "*"}
        def rr(route):
            q, u = route.request, route.request.url; bd, st = "[]", 200
            if q.method == "POST": th.append((u.split("/")[-1].split("?")[0], json.loads(q.post_data or "{}"), q.headers.get("authorization", "")))
            if "raport_oferta" in u: bd = json.dumps(gj["of"])
            elif "llogaria_ime" in u: bd = json.dumps(gj["ime"])
            elif "porosit_raportin" in u: bd = "true"
            elif "auth/v1/verify" in u: bd = json.dumps({"access_token": "tok", "refresh_token": "r", "expires_in": 3600, "user": {"email": "a@b.c"}})
            elif "auth/v1/otp" in u: bd = "{}"
            elif "functions/v1/raporti" in u:
                j = json.loads(q.post_data or "{}"); ok = j.get("shembull") or (gj["ime"] or {}).get("abonim"); bd, st = (json.dumps({"html": '<article class="rap"><header><h2>Prova</h2></header><div class="rt"><table><thead><tr><th>Fusha</th><th class="n">Prishtinë</th><th class="n">Të ngjashmet</th><th class="n">38 komunat</th></tr></thead><tbody><tr><td>Hapësirat publike</td><td class="n">1</td><td class="n">2</td><td class="n">3</td></tr></tbody></table></div></article>'}), 200) if ok else ('{"gabim":"qasja"}', 403)
            elif "functions/v1/tabelat" in u: bd, st = ("PK-prove", 200) if (gj["ime"] or {}).get("abonim") else (json.dumps({"gabim": "abonimi"}), 403)
            route.fulfill(status=st, headers=H, content_type="application/json", body=bd)
        def e_re(par=""):
            c = b.new_context(viewport={"width": 390, "height": 900}); pg = c.new_page(); pg.on("pageerror", lambda e: er.append(str(e))); c.route("https://chhmoyqhhcvqudaewnjw.supabase.co/**", rr); pg.goto(U + par + "#m-acc"); pg.wait_for_timeout(1500); return pg
        ime = lambda **k: {"email": "a@b.c", "abonim": None, "raportet": [], "kerkesat": [], "udhezimi": None, **k}
        pg = e_re(); T = lambda s="#rapbody": pg.inner_text(s)
        prit("Çmimi caktohet së shpejti" in T(), "pa çmim të vendosur duhet thënë qartë"); prit(pg.locator('[data-rap="hap"]').count() == 0, "raporti hapet pa llogari"); prit(pg.evaluate("document.documentElement.scrollWidth") <= 390, "tejkalim horizontal")
        pg.click('[data-rap="shembull"]'); pg.wait_for_timeout(400); prit(pg.locator("#rapout .rap").count() == 1 and th[-1][1] == {"shembull": True}, "shembulli falas"); prit(pg.evaluate("(() => { const e = document.querySelector('#rapout .rt'); return e.scrollWidth - e.clientWidth; })()") <= 2, "tabela e raportit pritet në telefon"); pg.click('[data-rap="mbyll"]')
        pg.click('[data-rap="porosit"][data-v="raport"]'); prit("zgjidh komunën ose ministrinë" in T(), "porosi pa institucion")
        # numrat para pagesës janë të njëjtë me të dhënat e platformës
        pg.select_option("#rapsel", "Kaçanik"); n = pg.evaluate("KPV.rreshtat.filter(x => x.k === 'Kaçanik').length"); prit(f"do të ketë {n} aktivitete" in T("#rapn"), "numri i aktiviteteve")
        pg.click('[data-rap="f"][data-v="rru"]'); m = pg.evaluate("KPV.rreshtat.filter(x => x.k === 'Kaçanik' && /^Rrug|^Ura/.test(x.s)).length"); prit(f"do të ketë {m} aktivitet" in T("#rapn"), "filtri i fushës"); pg.click('[data-rap="g"][data-v="no"]'); pg.fill("#rapq", "stagovë"); prit("aktivitet" in T("#rapn"), "kërkimi me fjalë"); pg.fill("#rapx", "Dua edhe afatet"); pg.click('[data-rap="t"][data-v="letra"]')
        prit(pg.input_value("#rapx") == "Dua edhe afatet" and pg.input_value("#rapq") == "stagovë", "teksti humb kur prek një temë")
        # porosia para hyrjes nuk humbet
        k0 = len(th); pg.click('[data-rap="porosit"][data-v="raport"]'); pg.wait_for_timeout(300); prit(not [x for x in th[k0:] if x[0] == "porosit_raportin"], "porosia u dërgua pa hyrje"); prit("Hyr me email" in T(), "pa udhëzim për hyrje")
        gj["ime"] = ime(); pg.fill("#accmail", "a@b.c"); pg.check("#accok"); pg.click("#accf1 button[type=submit]"); pg.wait_for_timeout(400); pg.fill("#acccode", "123456"); pg.click("#accf2 button[type=submit]"); pg.wait_for_timeout(900)
        po = [x for x in th if x[0] == "porosit_raportin"]; prit(len(po) == 1 and po[0][1]["p"] == {"l": "raport", "s": "Kaçanik", "t": "plan,letra", "f": "rru", "g": "no", "q": "stagovë", "x": "Dua edhe afatet"} and po[0][2] == "Bearer tok", f"porosia pas hyrjes: {po}"); prit("U regjistrua" in T() or "u regjistrua" in T(), "pa konfirmim të porosisë"); prit("Përdorues falas" in T("#accbody"), "gjendja e përdoruesit falas")
        gj["ime"] = ime(kerkesat=[{"l": "raport", "k": "Kaçanik", "d": "2026-12-23"}]); pg.evaluate("rapIme()"); pg.wait_for_timeout(500); prit("Në pritje: Komuna Kaçanik" in T("#accbody"), "porosia në pritje")
        # një raport i blerë hap vetëm atë institucion
        gj["ime"] = ime(raportet=[{"k": "Kaçanik", "deri": "2027-01-23"}]); pg.evaluate("rapIme()"); pg.wait_for_timeout(500); prit(pg.locator('[data-rap="hap"]').count() == 1, "raporti i blerë nuk hapet"); pg.select_option("#rapsel", "Pejë"); prit(pg.locator('[data-rap="hap"]').count() == 0, "një raport i hap edhe komunat e tjera")
        gj["ime"] = ime(abonim="2027-12-23"); pg.evaluate("rapIme()"); pg.wait_for_timeout(500); pg.click('[data-rap="ll"][data-v="min"]'); pg.evaluate("window._rz = {}; Object.keys(RZ).filter(k => k.startsWith('MKRS ')).forEach(k => { _rz[k] = RZ[k]; delete RZ[k]; })"); pg.select_option("#rapsel", "mkrs"); prit("nuk e kemi shqyrtuar ende" in T("#rapn"), "mungon paralajmërimi për aktivitetet e pashqyrtuara"); pg.evaluate("Object.assign(RZ, _rz)");  # të gjitha ministritë janë shqyrtuar (24.12.2026): gjendja «pa shqyrtuar» simulohet
        pg.select_option("#rapsel", "mashti"); prit("nuk e kemi shqyrtuar ende" not in T("#rapn"), "Arsimi është shqyrtuar i tëri (23.12.2026); paralajmërimi nuk duhet të dalë"); pg.click('[data-rap="hap"]'); pg.wait_for_timeout(500)
        prit(th[-1][1]["s"] == "min:mashti" and th[-1][2] == "Bearer tok" and pg.locator("#rapout .rap").count() == 1, "raporti i ministrisë"); pg.emulate_media(media="print"); prit(pg.locator("#rapout .rap h2").is_visible() and pg.evaluate("getComputedStyle(document.querySelector('#rapbody')).visibility") == "hidden", "PDF-ja duhet të ketë vetëm raportin")
        keq = pg.evaluate("[...KOM.map(k => ['kom', k[0]]), ...MIN.map(m => ['min', m[0]])].filter(x => { RAP.ll = x[0]; RAP.s = x[1]; RAP.f = []; RAP.g = []; RAP.q = ''; RAP.t = ['plan']; return /undefined|NaN/.test(rapPara()); })"); prit(not keq, f"numërimi: {keq[:3]}")
        # Excel: vetëm për abonentë (vendim i pronarit, 1.1.2027)
        X = lambda: pg.inner_text("#hulxl"); pg.emulate_media(media="screen"); pg.evaluate("goMode('hul')"); pg.wait_for_timeout(600); prit("Shkarko në Excel" in X(), "abonenti nuk e sheh shkarkimin")
        with pg.expect_download() as sh: pg.click('[data-hxl="shkarko"]')
        prit(sh.value.suggested_filename == "Pasqyra e Kosoves.xlsx" and th[-1][0] == "tabelat" and th[-1][2] == "Bearer tok", "shkarkimi i abonentit"); pg.wait_for_timeout(300); prit("u shkarkua" in X(), "pa konfirmim të shkarkimit")
        gj["ime"] = ime(raportet=[{"k": "Kaçanik", "deri": "2027-01-23"}]); pg.evaluate("hulShkarko()"); pg.wait_for_timeout(500); prit("nuk ka abonim aktiv" in X(), "refuzimi i serverit nuk shpjegohet")
        pg.evaluate("rapIme()"); pg.wait_for_timeout(500); prit("për abonentë" in X() and pg.locator('[data-hxl="shkarko"]').count() == 0, "blerësi i një raporti sheh shkarkimin")
        gj["ime"] = None
        for par, pret in (("", "për abonentë"), ("?app=android", "")):
            pv = e_re(par); pv.evaluate("goMode('hul')"); pv.wait_for_timeout(400); x = pv.inner_text("#hulxl"); prit((pret in x) if pret else not x.strip(), f"vizitori {par or 'në shfletues'}: «{x[:60]}»"); prit(pv.locator('[data-hxl="shkarko"]').count() == 0, "vizitori sheh shkarkimin"); pv.close()
        # në aplikacion: asnjë çmim, asnjë porosi
        gj["ime"] = None; gj["of"] = {"cmimi_raport": "€5"}; pg = e_re("?app=android"); prit(pg.locator('[data-rap="porosit"]').count() == 0 and "€5" not in T("#accwrap") and "Çmimi" not in T("#accwrap"), "aplikacioni shfaq çmim ose porosi")
        pg = e_re(); prit("€5" in T(), "çmimi i vendosur nuk shfaqet")
        # administratori
        a = b.new_page(); a.on("pageerror", lambda e: er.append("admin: " + str(e))); keqb = "<img src=x onerror=window.KEQ=1>"; ad = []
        def ra(route):
            u = route.request.url; bd = "[]"; ad.append((u.split("/")[-1], json.loads(route.request.post_data or "{}")))
            if "get_prio" in u: bd = '[{"fusha":"mapl","w":2,"n":1}]'
            if "get_perdoruesit" in u: bd = json.dumps({"oferta": {"cmimi_raport": "€5"}, "kerkesat": [{"id": 7, "e": "x@y.z", "l": "raport", "k": "min:mashti", "d": "2026-12-23", "p": {"t": "plan", "x": keqb}}], "qasjet": [{"id": 3, "e": "x@y.z", "l": "abonim", "k": None, "nga": "2026-12-23", "deri": "2027-12-23", "sh": 30, "n": keqb}], "perdoruesit": [{"e": "x@y.z", "d": "2026-12-23", "h": None}], "gjithsej": 1})
            if "jep_qasje" in u or "hiq_qasje" in u: bd = "true"
            route.fulfill(status=200, headers=H, content_type="application/json", body=bd)
        a.route("**/rest/v1/**", ra); a.goto("file://" + str(R / "site" / "admin.html")); a.wait_for_timeout(400); a.fill("#k", "x"); a.click("#go"); a.wait_for_timeout(800)
        prit("Ministria e Arsimit" in a.inner_text("#perp") and "realizimi i planit" in a.inner_text("#perp"), "administratori nuk e sheh porosinë"); a.click("[data-pj]"); a.fill("#qs", "5,50"); a.click("#qgo"); a.wait_for_timeout(400)
        jq = [x[1] for x in ad if x[0] == "jep_qasje"]; prit(jq and jq[0]["p"] == {"e": "x@y.z", "l": "raport", "k": "min:mashti", "m": "1", "sh": "5.50", "n": ""} and jq[0]["kk"] == "x", f"dhënia e qasjes: {jq}"); a.click("[data-ph]"); a.wait_for_timeout(200); prit(not [x for x in ad if x[0] == "hiq_qasje"], "qasja hiqet pa konfirmim")
        prit(a.evaluate("window.KEQ === undefined") and a.locator("#perd img").count() == 0, "teksti i përdoruesit u ekzekutua te administratori"); b.close()
    if er: gab.append("gabime JS: " + "; ".join(er[:3]))
    for g in gab: print("GABIM:", g)
    print(f"Raporti sipas porosisë: {len(gab)} gabime"); return 1 if gab else 0
if __name__ == "__main__": sys.exit(main())
