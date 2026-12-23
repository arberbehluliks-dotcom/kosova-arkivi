#!/usr/bin/env python3
"""Njoftimet në telefon: enkriptimi (vektori RFC 8291), krahasimi i ditës me mburojën, butoni ndez/provo/fik dhe service worker-i i vërtetë."""
import functools, http.server, json, pathlib, subprocess, sys, threading
from playwright.sync_api import sync_playwright
import njoftimet as N
R = pathlib.Path(__file__).resolve().parent.parent
gab = []
def prit(k, t):
    if not k: gab.append(t)
def krahasimi():
    x = lambda k, d: {"k": k, "t": "Tema", "d": d}; nd = {"f": "Shpenzuar 2026", "a": "€1", "b": "€2"}; res = {"gj": {"re": 1}, "nd": [x("kom:Pejë", [nd]), x("pk:A", [{"f": "Shpjegimi", "b": "u përditësua"}]), x("pk:B", [{"f": "Njoftim i ri", "b": "Kuvendi e miratoi", "u": "https://x"}])]}
    gj, o = N.vendos({"a": 1}, res, {"ndryshimet": [{"id": "v" * 8, "d": "2026-11-01", "k": "x"}]}, "2026-12-23")
    prit([y["k"] for y in o["ndryshimet"]] == ["kom:Pejë", "pk:B"], "ndryshimet e gabuara: vetëm teksti shpjegues nuk njoftohet, të vjetrat hiqen"); prit(o["ndryshimet"][0]["b"] == "Shpenzuar 2026: €2 (më parë: €1)", "teksti i njoftimit")
    prit(not N.vendos({}, res, {}, "2026-12-23")[1]["ndryshimet"], "gjendja e parë nuk duhet të njoftojë"); prit(len(N.vendos({"a": 1}, res, o, "2026-12-23")[1]["ndryshimet"]) == 2, "njoftim i dyfishtë")
    shume = {"gj": {"re": 1}, "nd": [x(f"pk:{i}", [nd]) for i in range(41)]}; gj, o = N.vendos({"a": 1}, shume, {"ndryshimet": []}, "2026-12-23")
    prit(gj == {"a": 1} and o["pezull"]["numri"] == 41 and not o["ndryshimet"], "mburoja nuk i ndali ndryshimet masive"); prit(len(N.vendos({"a": 1}, shume, o, "2026-12-23", "--dergo")[1]["ndryshimet"]) == 41, "--dergo"); gj, o = N.vendos({"a": 1}, shume, o, "2026-12-23", "--hidhe"); prit(gj == {"re": 1} and not o["ndryshimet"] and o["pezull"] is None, "--hidhe")
    f = json.loads(N.NJ.read_text(encoding="utf-8")); prit(all(set(y) == {"id", "d", "k", "t", "b"} for y in f["ndryshimet"]), "forma e data/njoftimet.json")
STUB = """() => { window.__s = null; const mk = () => ({ endpoint: 'https://fcm.googleapis.com/fcm/send/prova-prova', toJSON() { return { endpoint: this.endpoint, keys: { p256dh: 'B'.repeat(87), auth: 'a'.repeat(22) } }; }, unsubscribe() { window.__s = null; return Promise.resolve(true); } });
  const reg = { pushManager: { getSubscription: () => Promise.resolve(window.__s), subscribe: o => { window.__k = o.applicationServerKey.length; window.__s = mk(); return Promise.resolve(window.__s); } } };
  Object.defineProperty(navigator, 'serviceWorker', { configurable: true, value: { ready: Promise.resolve(reg), register: () => Promise.resolve(reg) } });
  window.PushManager = window.PushManager || function () {}; window.__p = 'default'; window.Notification = function () {}; Object.defineProperty(window.Notification, 'permission', { get: () => window.__p }); window.Notification.requestPermission = () => { window.__p = window.__do || 'granted'; return Promise.resolve(window.__p); }; }"""
def main():
    krahasimi()
    r = subprocess.run(["node", "--experimental-strip-types", "--no-warnings", "supabase/functions/njoftimet/prova.mjs"], cwd=R, capture_output=True, text=True); prit(r.returncode == 0, "enkriptimi: " + (r.stdout + r.stderr)[-300:])
    pub = "BMsWdxYVcrt6PdKQI6GdZaqAhnnDt4f2k7A4YDIgqJPgpSuom-dAjCaqzVqf5_NKI1P9fzde9ytEoTgLngdns9Y"
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(R))); threading.Thread(target=srv.serve_forever, daemon=True).start(); BAZA = f"http://127.0.0.1:{srv.server_port}"
    with sync_playwright() as p:
        b = p.chromium.launch(); th, er = [], []
        def rr(route):
            u, q = route.request.url, route.request; hd = {"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "*"}
            if q.method == "POST" and ("push_" in u or "functions" in u): th.append((u.rsplit("/", 1)[1], json.loads(q.post_data)))
            route.fulfill(status=200, headers=hd, content_type="application/json", body=json.dumps(pub) if "push_celesi" in u else '{"ok":true}' if "functions" in u else "true")
        def e_re(stub=True):
            c = b.new_context(viewport={"width": 390, "height": 800}, service_workers="block"); pg = c.new_page(); pg.on("pageerror", lambda e: er.append(str(e))); c.route("https://chhmoyqhhcvqudaewnjw.supabase.co/**", rr)
            if stub: pg.add_init_script(f"({STUB})()")
            pg.goto(BAZA + "/site/index.html"); pg.wait_for_timeout(1500); pg.evaluate("goMode('fav')"); return pg
        pg = e_re(); prit("Së pari zgjidh" in pg.inner_text(".njc") and pg.locator(".njs").count() == 0, "pa asgjë të ndjekur karta nuk e udhëzon qytetarin"); pg.select_option("#fwkom", "Kaçanik"); pg.wait_for_timeout(200)
        prit(not th, "u dërgua diçka te serveri para se të ndizen njoftimet"); prit("ne nuk e shohim" in pg.inner_text("#favbody"), "shënimi i privatësisë")
        pg.click('[data-nj="ndez"]'); pg.wait_for_timeout(600); em = [x[0] for x in th]
        prit(em == ["push_celesi", "push_regjistro", "njoftimet"], f"radha e ndezjes: {em}"); prit(pg.evaluate("window.__k") == 65, "çelësi publik nuk është 65 bajtë")
        prit(th[1][1]["p"]["t"] == ["kom:Kaçanik"] and set(th[1][1]["p"]) == {"e", "k", "a", "t"} if len(th) > 1 else False, "te serveri shkojnë fusha të tjera")
        prit(pg.get_attribute(".njs", "aria-checked") == "true" and "U ndezën" in pg.inner_text(".njm"), "gjendja «ndezur»"); prit("ne nuk e shohim" not in pg.inner_text("#favbody"), "shënimi i privatësisë nuk u ndryshua pas ndezjes")
        th.clear(); pg.click('.fwz [data-fw="zot:Paga minimale €500"]'); pg.wait_for_timeout(400); prit(th and len(th[-1][1]["p"]["t"]) == 2, "lista e re nuk u barazua"); th.clear(); pg.evaluate("njSync()"); pg.wait_for_timeout(200); prit(not th, "barazim i panevojshëm")
        pg.click('[data-nj="prove"]'); pg.wait_for_timeout(400); prit("U dërgua" in pg.inner_text(".njm"), "prova"); th.clear()
        while pg.locator(".fwl .fwx").count(): pg.locator(".fwl .fwx").first.click(); pg.wait_for_timeout(250)
        prit(th and th[-1][0] == "push_hiq", "lista bosh nuk e fshiu pajisjen"); pg.select_option("#fwkom", "Pejë"); pg.wait_for_timeout(300); prit(th[-1][0] == "push_regjistro", "pas listës bosh nuk u regjistrua sërish"); th.clear()
        pg.click('[data-nj="fik"]'); pg.wait_for_timeout(400); prit([x[0] for x in th] == ["push_hiq"] and pg.evaluate("window.__s === null && !njOn()"), "fikja nuk e fshiu pajisjen")
        th.clear(); pg.evaluate("window.__do = 'denied'"); pg.click('[data-nj="ndez"]'); pg.wait_for_timeout(300); prit(not th and "bllokuara" in pg.inner_text(".njc") and not pg.evaluate("njOn()"), "leja e refuzuar")
        pg = e_re(); pg.select_option("#fwkom", "Kaçanik"); pg.evaluate("() => { Notification.requestPermission = () => new Promise(r => { window.__l = r; }); }"); th.clear(); pg.click('[data-nj="ndez"]'); pg.wait_for_timeout(6300)
        prit("pret lejen" in pg.inner_text(".njm") and pg.locator(".njs:disabled").count() == 0, "leja pezull e bllokon butonin pa shpjegim"); pg.evaluate("window.__p = 'granted'; window.__l('granted')"); pg.wait_for_timeout(500); prit(pg.evaluate("njOn()") and "U ndezën" in pg.inner_text(".njm"), "leja e vonuar nuk i ndezi")
        # Service worker-i i vërtetë: njoftimi i dorëzuar nga shfletuesi shfaqet, edhe kur mesazhi është i prishur
        c = b.new_context(); c.grant_permissions(["notifications"], origin=BAZA); c.route("https://chhmoyqhhcvqudaewnjw.supabase.co/**", rr); pg = c.new_page(); ids = []; cd = c.new_cdp_session(pg); cd.on("ServiceWorker.workerRegistrationUpdated", lambda e: ids.extend(x["registrationId"] for x in e["registrations"])); cd.send("ServiceWorker.enable")
        pg.goto(BAZA + "/site/index.html"); pg.evaluate("navigator.serviceWorker.ready.then(() => 1)"); pg.wait_for_timeout(800)
        sw = c.service_workers[0]; sw.evaluate("() => { self.__n = []; Object.defineProperty(self.registration, 'showNotification', { value: (t, o) => { self.__n.push([t, o.body, o.data.u]); return Promise.resolve(); } }); }")
        for t in (json.dumps({"t": "Titulli", "b": "Teksti", "u": "#m-fav", "g": "a"}), json.dumps({"t": "Keq", "u": "https://keq.example", "g": "b"}), "jo json"): cd.send("ServiceWorker.deliverPushMessage", {"origin": BAZA, "registrationId": ids[-1], "data": t}); pg.wait_for_timeout(300)
        nt = sw.evaluate("() => self.__n"); prit(nt == ([["Titulli", "Teksti", "#m-fav"], ["Keq", "", "#m-fav"], ["Pasqyra e Kosovës", "", "#m-fav"]]), f"service worker-i: {nt}")
        b.close()
    srv.shutdown()
    if er: gab.append("gabime JS: " + "; ".join(er[:3]))
    for g in gab: print("GABIM:", g)
    print(f"Njoftimet në telefon: {len(gab)} gabime"); return 1 if gab else 0
if __name__ == "__main__": sys.exit(main())
