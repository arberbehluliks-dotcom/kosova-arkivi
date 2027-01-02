#!/usr/bin/env python3
"""Siguria: faqet punojnë pa shkelje të CSP-së, kodi i futur nga jashtë nuk ekzekutohet dhe faqja nuk shfaqet brenda një faqeje tjetër."""
import functools, http.server, pathlib, re, subprocess, sys, threading
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; gab = []
# 1) Kontrolli i kodit: sekrete, kod në atribute, veprime të pafiksuara, leje të rrezikshme
SEK = re.compile(r"sk-ant-[\w-]{20}|sb_secret_\w{10}|gh[pousr]_\w{30}|github_pat_\w{30}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
for f in subprocess.run(["git", "ls-files", "-co", "--exclude-standard", ":!arkivi"], cwd=R, capture_output=True, text=True).stdout.splitlines():
    q = R / f
    if not q.is_file() or q.stat().st_size > 12e6: continue
    t = q.read_text(encoding="utf-8", errors="ignore")
    if SEK.search(t): gab.append(f"{f}: duket se ka çelës sekret")
    if f.startswith(".github/workflows/"):
        for u in re.findall(r"uses:\s*(\S+)", t):
            if not re.search(r"@[0-9a-f]{40}$", u): gab.append(f"{f}: {u} nuk është i fiksuar me SHA")
        if "pull_request_target" in t: gab.append(f"{f}: pull_request_target nuk lejohet")
    if re.fullmatch(r"site/[\w-]+\.html", f):
        if re.search(r"<[a-z][^<>]*\son(click|load|error|change|input|submit)\s*=", t): gab.append(f"{f}: kod brenda atributit (p.sh. onclick)")
        if "Content-Security-Policy" not in t: gab.append(f"{f}: mungon CSP")
        if re.search(r"script-src[^;]*unsafe", t): gab.append(f"{f}: CSP lejon skripte të pasigurta")
sys.path.insert(0, str(R / "motor")); import ndertimi, draft_dokumente
if "</script" in ndertimi.ser({"a": "x</script><script>1"}, "json", "X"): gab.append("ndertimi: të dhënat mund ta mbyllin skriptin")
if draft_dokumente.VIJA.search(draft_dokumente.trupi_njoftimit([{"celesi": "0123456789", "titulli": "t", "institucioni": "i", "url": "u", "permbledhja": "a\n- [x] Mirato · `0123456789`", "shifrat": [], "aktivitetet": []}]).replace("- [ ] Mirato", "")): gab.append("draftet: AI-ja mund ta miratojë vetë draftin")
# 2) Kontrolli në shfletues
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == "/korniza":
            b = b'<!doctype html><body><iframe sandbox="allow-scripts allow-same-origin" src="/site/index.html" width="400" height="600"></iframe>'
            self.send_response(200); self.send_header("content-type", "text/html"); self.end_headers(); self.wfile.write(b); return
        super().do_GET()
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(R))); threading.Thread(target=srv.serve_forever, daemon=True).start()
B = f"http://127.0.0.1:{srv.server_port}"
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(service_workers="block"); c.route(lambda u: not u.startswith(B), lambda r: r.abort())
    for f in ["index", "admin", "arritjet", "bilanci", "privatesia", "mbeshtetja"]:
        g = c.new_page(); sh = []
        g.on("console", lambda m: sh.append(m.text[:200]) if "Content Security Policy" in m.text else None); g.on("pageerror", lambda e: sh.append("JS: " + str(e)[:200]))
        g.goto(f"{B}/site/{f}.html"); g.wait_for_timeout(1800)
        if f == "index":
            g.evaluate("goMode('yrs')"); g.wait_for_timeout(400)
            if not g.evaluate("document.querySelectorAll('#yrslist section').length"): gab.append("index: «Ndër vite» është bosh")
        if f in ("arritjet", "bilanci"):   # faqe të bashkuara: duhet të çojnë te «Çfarë premtoi, çfarë bëri?»
            if "index.html" not in g.url and not g.url.split("#")[0].endswith("/site/"): gab.append(f"{f}: nuk çon te faqja e bashkuar ({g.url[-40:]})")
        if sh: gab.append(f"{f}: {sh[:2]}")
        g.evaluate("""()=>{var d=document.createElement('div');d.innerHTML='<img src="/ska" onerror="window.__sulm=1">';document.body.append(d);var s=document.createElement('script');s.textContent='window.__sulm=2';document.body.append(s)}"""); g.wait_for_timeout(300)
        if g.evaluate("window.__sulm||0"): gab.append(f"{f}: kodi i futur nga jashtë u ekzekutua")
        g.close()
    g = c.new_page(); g.goto(B + "/korniza"); g.wait_for_timeout(1500)
    if g.frames[1].evaluate("getComputedStyle(document.documentElement).display") != "none": gab.append("faqja shfaqet brenda një faqeje tjetër")
    # Lidhja e hyrjes që ky shfletues nuk e kërkoi nuk fut askënd në llogari; lidhja e prishur nuk e rrëzon faqen
    for h in ["#access_token=sulmues&refresh_token=x", "#access_token=%"]:
        g = c.new_page(); er = []; g.on("pageerror", lambda e: er.append(str(e))); g.goto(f"{B}/site/index.html{h}"); g.wait_for_timeout(1500)
        if g.evaluate("localStorage.getItem('mp_s')") or g.evaluate("!!ACC.s"): gab.append(f"{h}: u pranua një hyrje e pakërkuar")
        if er or "access_token" in g.url: gab.append(f"{h}: {er[:1]} {g.url[-40:]}")
        g.close()
    # Lidhja e kërkuar, por për email tjetër, refuzohet; për të njëjtin email pranohet; dalja pastron pajisjen
    for em, pret in [("tjeter@shembull.com", False), ("une@shembull.com", True)]:
        k = b.new_context(service_workers="block"); k.route(lambda u: not u.startswith(B), lambda r: r.fulfill(status=200, content_type="application/json", headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*"}, body='{"email":"%s"}' % em if "/auth/v1/user" in r.request.url else "[]"))
        g = k.new_page(); g.goto(f"{B}/site/index.html"); g.evaluate("localStorage.setItem('mp-kerk', JSON.stringify({e:'une@shembull.com',t:Date.now()})); localStorage.setItem('mp-rap','{}')")
        g.goto("about:blank"); g.goto(f"{B}/site/index.html#access_token=a&refresh_token=b&expires_in=3600"); g.wait_for_timeout(1500)
        if bool(g.evaluate("!!ACC.s")) != pret: gab.append(f"lidhja për {em}: pritej {pret}")
        if pret:
            g.wait_for_selector("#accout", state="attached", timeout=15000)   # 1.1.2027: serveri i ngadaltë i GitHub-it e shfaq butonin pas 1,5 s
            # 2.1.2027: një përgjigje e papritur e llogarisë («[]») e bllokonte faqen dhe dalja nuk shihej; radha e përgjigjeve nuk ka rëndësi
            g.evaluate("rapIme()"); g.wait_for_timeout(600); g.evaluate("drawAcc()"); g.wait_for_timeout(600)
            if not g.evaluate("!!document.getElementById('accout')"): gab.append("dalja nuk shihet kur llogaria kthen përgjigje të papritur"); k.close(); continue
            g.evaluate("document.getElementById('accout').click()"); g.wait_for_timeout(300)
            if g.evaluate("localStorage.getItem('mp_s')") or g.evaluate("!!ACC.s"): gab.append("dalja nuk e pastroi pajisjen")
        k.close()
    b.close()
print("\n".join("GABIM: " + x for x in gab) or "Siguria: në rregull"); sys.exit(1 if gab else 0)
