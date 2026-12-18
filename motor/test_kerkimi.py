#!/usr/bin/env python3
"""Testi i kërkimit në dokumente (te «Pyete Kosovën»): faqja shërbehet lokalisht, kërkimi ekzekutohet në shfletues.
Pyetjet e arta duhet të kthejnë pasazh me fjalën e pritur; pyetja pa kuptim nuk duhet të kthejë asgjë (fshih, mos hamendëso)."""
import functools, http.server, re, socketserver, sys, threading
from pathlib import Path
R = Path(__file__).resolve().parent.parent
ARTA = [  # (pyetja, fjala që duhet të shfaqet në citatet)
    ("politika për rininë dhe startup", "rinin"),
    ("sa kushton ndërtimi i spitalit", "spital"),
    ("çmimi i energjisë elektrike", "energji"),
    ("rishikimi i sistemit pensional", "pension"),
    ("mësuesit dhe shkollat", "mesues"),
]
JO = ["xqzvw lorem ipsumx", "blablabla qwertyui"]

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def main():
    from playwright.sync_api import sync_playwright
    srv = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(R)))
    port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
    gabime = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); err = []
        pg.on("pageerror", lambda e: err.append(str(e)))
        pg.goto(f"http://127.0.0.1:{port}/site/index.html"); pg.wait_for_timeout(1500)
        pl = lambda h: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).lower().replace("ë", "e").replace("ç", "c")
        for q, fjala in ARTA:
            h = pg.evaluate("q=>window.pyeteKerkoDok(q)", q)
            if not h or fjala not in pl(h): gabime.append((q, "nuk ktheu pasazh me «%s»" % fjala))
            if h and ("Burimi origjinal" not in h or "faqja " not in h): gabime.append((q, "mungon burimi ose faqja"))
        for q in JO:
            if pg.evaluate("q=>window.pyeteKerkoDok(q)", q): gabime.append((q, "ktheu rezultat për pyetje pa kuptim"))
        # offline: pasi faqja është vizituar një herë, hapet dhe kërkon pa rrjet
        pg.wait_for_timeout(1500); pg.context.set_offline(True); pg.reload(); pg.wait_for_timeout(2000)
        if len(pg.inner_text("body")) < 1000: gabime.append(("offline", "faqja nuk hapet pa rrjet"))
        h = pg.evaluate("q=>window.pyeteKerkoDok(q).catch(()=>'')", ARTA[1][0])
        if not h: gabime.append(("offline", "kërkimi nuk punon pa rrjet për pyetje të përdorur më parë"))
        if err: gabime.append(("JS", "; ".join(err[:3])))
        b.close()
    srv.shutdown()
    print(f"Kërkimi në dokumente: {len(ARTA)+len(JO)} pyetje, {len(gabime)} gabime")
    for g in gabime: print("  GABIM:", g)
    sys.exit(1 if gabime else 0)

if __name__ == "__main__":
    main()
