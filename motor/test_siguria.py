#!/usr/bin/env python3
"""Siguria: faqet punojnë pa shkelje të CSP-së, kodi i futur nga jashtë nuk ekzekutohet dhe faqja nuk shfaqet brenda një faqeje tjetër."""
import functools, http.server, pathlib, sys, threading
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; gab = []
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
        if f == "arritjet":
            g.click("#tb button:nth-child(2)")
            if not g.evaluate("document.querySelector('#tb button:nth-child(2)').className==='on'"): gab.append("arritjet: butonat nuk punojnë")
        if sh: gab.append(f"{f}: {sh[:2]}")
        g.evaluate("""()=>{var d=document.createElement('div');d.innerHTML='<img src="/ska" onerror="window.__sulm=1">';document.body.append(d);var s=document.createElement('script');s.textContent='window.__sulm=2';document.body.append(s)}"""); g.wait_for_timeout(300)
        if g.evaluate("window.__sulm||0"): gab.append(f"{f}: kodi i futur nga jashtë u ekzekutua")
        g.close()
    g = c.new_page(); g.goto(B + "/korniza"); g.wait_for_timeout(1500)
    if g.frames[1].evaluate("getComputedStyle(document.documentElement).display") != "none": gab.append("faqja shfaqet brenda një faqeje tjetër")
    b.close()
print("\n".join("GABIM: " + x for x in gab) or "Siguria: në rregull"); sys.exit(1 if gab else 0)
