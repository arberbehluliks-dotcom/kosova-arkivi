#!/usr/bin/env python3
"""Nxjerr përmbajtjen e pyetësorëve (PRIO, KM) nga site/index.html te data/pyetesori.json.
Faqja mbetet burimi i të vërtetës; ky skedar është pamje (snapshot) për arkiv e analizë.
Përdorim: python3 motor/ekstrakto_pyetesorin.py  (kërkon playwright)."""
import json, http.server, threading, functools, os
from playwright.sync_api import sync_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=R)
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    pg = p.chromium.launch().new_page(); pg.goto(f"http://127.0.0.1:{srv.server_port}/site/index.html"); pg.wait_for_timeout(1500)
    d = pg.evaluate("({prio: PRIO, km: KM, partite: KMP, grupet: KMT.map(function(g){return {emoji:g[0],titulli:g[1],ceshtjet:g[2]}})})")
out = {
  "pershkrim": "Pamje e pyetësorëve të faqes: 'Prioritetet e mia' (situata, fusha, 3 përgjigje nga më e rëndësishmja) dhe 'Krahasimi i partive' (pohime dhe pozicionet e partive me burim). Gjeneruar nga site/index.html.",
  "prioritetet": [{"emoji": q[0], "situata": q[1], "fusha": q[2], "pergjigjet": q[3]} for q in d["prio"]],
  "krahasimi_partive": [{"id": q[0], "emoji": q[1], "pohimi": q[2], "pozicionet": q[3]} for q in d["km"]],
  "partite": [{"kodi": x[0], "emri": x[1], "burimi": x[2], "ulese": x[3]} for x in d["partite"]],
  "grupet": d["grupet"],
}
json.dump(out, open(os.path.join(R, "data", "pyetesori.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("OK", len(out["prioritetet"]), "situata;", len(out["krahasimi_partive"]), "pohime")
