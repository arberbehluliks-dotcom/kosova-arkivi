#!/usr/bin/env python3
"""«Të ndjekurat» dhe «Raporto gabim» (23.12.2026): lista ruhet në pajisje, ndryshimet dalin vetëm kur ka ndryshim të vërtetë,
raporti dërgohet pa të dhëna personale, pa internet pret në radhë dhe dërgohet vetë; te administratori teksti i qytetarit nuk ekzekutohet kurrë."""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
gab = []
def prit(k, t):
    if not k: gab.append(t)
def main():
    with sync_playwright() as p:
        b = p.chromium.launch(); c = b.new_context(viewport={"width": 390, "height": 800}); pg = c.new_page(); er = []; pg.on("pageerror", lambda e: er.append(str(e)))
        dalje, gj = [], {"ok": False}
        def rr(route):
            if "raporto_gabim" in route.request.url and gj["ok"]:
                if route.request.method == "POST": dalje.append(json.loads(route.request.post_data))
                route.fulfill(status=200, headers={"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "*"}, content_type="application/json", body="true")
            else: route.abort()
        c.route("**/rest/v1/**", rr); U = "file://" + str(R / "site" / "index.html")
        hap = lambda: (pg.goto("about:blank"), pg.goto(U), pg.wait_for_timeout(1300))
        hap(); pg.evaluate("goMode('fav')"); pg.select_option("#fwkom", "Kaçanik"); pg.click('.fwz [data-fw="zot:Paga minimale €500"]')
        kod = pg.evaluate("Object.keys(RZ)[0]"); fj = pg.evaluate("FJP[0].id")
        pg.evaluate("k => { $('q').value = k; render(); }", kod); pg.wait_for_timeout(400)
        prit(pg.locator(f'[data-fw="pk:{kod}"]').count() > 0, "aktiviteti i planit pa butonin Ndiq"); pg.locator(f'[data-fw="pk:{kod}"]').first.click()
        pg.evaluate("() => { ZOTM = 'fp'; goMode('zot'); drawZot(); }"); pg.locator(f'[data-fw="fj:{fj}"]').first.click()
        prit(pg.locator(f'[data-fw="fj:{fj}"]').first.inner_text().startswith("★"), "butoni nuk e tregon gjendjen «Po e ndjek»")
        hap(); prit(pg.evaluate("Object.keys(fwAll()).length") == 4, "lista nuk mbeti pas rihapjes"); prit(pg.evaluate("fwCnt()") == 0, "ndryshim i rremë pa asnjë ndryshim")
        # çdo komunë, aktivitet, premtim dhe fjalë ka gjendje të lexueshme
        keq = pg.evaluate("[...KOM.map(k => 'kom:' + k[0]), ...PKZH.map(r => 'pk:' + r[0]), ...ZOT26.map(z => 'zot:' + z.t), ...FJP.map(f => 'fj:' + f.id)].filter(k => { const o = fwNow(k); return !o || !Object.keys(o.k).length || Object.values(o.k).some(v => !v || /undefined|NaN/.test(v)); })")
        prit(not keq, f"pa gjendje: {keq[:5]}")
        prit(pg.evaluate("() => { const o = { 'pk:MAPL 1.1.14': { a: 1 }, 'pk:MAPL 1.3.10': { a: 2 }, 'pk:MINT 2.4.1': { a: 3 } }; fwKodet(o); return o['pk:MMPHI 1.1.14'].a === 1 && o['pk:PKZH 1.3.10'].a === 2 && o['pk:DZHR 2.4.1'].a === 3 && Object.keys(o).length === 3; }"), "kodet e korrigjuara nuk barten te lista e të ndjekurave")
        pg.evaluate("k => { const a = fwAll(); a['pk:' + k].k['Realizimi'] = 'Prova e vjetër'; fwSave(); }", kod); hap()
        prit("1 ndryshim" in pg.text_content("#fwhome"), "faqja e parë nuk e tregon ndryshimin"); pg.evaluate("goMode('fav')")
        prit("Prova e vjetër" in pg.inner_text(".fwd"), "ndryshimi nuk shfaqet"); pg.click("[data-fwseen]"); prit(pg.locator(".fwd").count() == 0, "«I pashë» nuk e mbylli ndryshimin")
        for k, pjesa in (("kom:Kaçanik", "#mpanel"), (f"pk:{kod}", "#qout"), (f"fj:{fj}", "#zbody")):
            pg.evaluate("goMode('fav')"); pg.locator(f'[data-fwo="{k}"]').click(); pg.wait_for_timeout(500); prit(pg.locator(pjesa).is_visible(), f"«Hape» nuk hapi {k}")
        # Raporto gabim
        pg.evaluate("() => { MAPSEL = 'Pejë'; goMode('map'); drawMap(); }"); pg.click("#mpanel [data-rg]"); pg.click('.rgl label:has(input[value="vjeter"])'); pg.fill("#rgtx", "Shuma është e vjetër"); pg.click("#rgf button[type=submit]"); pg.wait_for_timeout(400)
        prit("U ruajt në telefon" in pg.inner_text("#rgbody"), "pa internet raporti nuk u ruajt"); pg.click("#rgdone"); prit(not pg.locator("#rgp").is_visible(), "dritarja nuk u mbyll")
        gj["ok"] = True; pg.evaluate("rgFlush()"); pg.wait_for_timeout(500); prit(len(dalje) == 1 and pg.evaluate("rgQ().length") == 0, "raporti në radhë nuk u dërgua")
        pg.evaluate("window.scrollTo(0, 1e6)"); pg.click("#mpfoot [data-rg]"); pg.fill("#rgtx", "Provë e dytë"); pg.click("#rgf button[type=submit]"); pg.wait_for_timeout(400); prit("Faleminderit" in pg.inner_text("#rgbody"), "dërgimi pa konfirmim")
        if dalje:
            d = dalje[0]["p"]; prit(set(d) == {"l", "v", "t", "u"}, f"fusha të paparashikuara: {set(d)}"); prit(d["l"] == "vjeter" and d["v"].startswith("Komuna Pejë"), f"vendi ose lloji gabim: {d}")
        # Administratori: teksti i qytetarit është vetëm tekst
        a = c.new_page(); a.on("pageerror", lambda e: er.append("admin: " + str(e))); keqb = "<img src=x onerror=\"window.KEQ=1\"><script>window.KEQ=1</script>"
        def ra(route):
            u = route.request.url; bd = "[]"
            if "get_prio" in u: bd = '[{"fusha":"mapl","w":2,"n":1}]'
            if "get_gabimet" in u: bd = json.dumps([{"id": 1, "dita": "2026-12-23", "lloji": "shifra", "vendi": keqb, "teksti": keqb, "lidhja": None, "gjendja": "i ri"}])
            route.fulfill(status=200, headers={"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "*"}, content_type="application/json", body=bd)
        a.route("**/rest/v1/**", ra); a.goto("file://" + str(R / "site" / "admin.html")); a.wait_for_timeout(500); a.fill("#k", "x"); a.click("#go"); a.wait_for_timeout(800)
        prit(a.locator("#gabl select").count() == 1, "administratori nuk i sheh raportet"); prit(a.evaluate("window.KEQ === undefined") and a.locator("#gabl img").count() == 0, "teksti i qytetarit u ekzekutua te administratori")
        b.close()
    if er: gab.append("gabime JS: " + "; ".join(er[:3]))
    for g in gab: print("GABIM:", g)
    print(f"Të ndjekurat dhe Raporto gabim: {len(gab)} gabime"); return 1 if gab else 0
if __name__ == "__main__": sys.exit(main())
