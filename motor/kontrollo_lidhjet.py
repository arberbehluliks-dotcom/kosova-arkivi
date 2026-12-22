#!/usr/bin/env python3
"""Kontrollon lidhjet e burimeve te site/index.html dhe data/*.json (vetëm bibliotekë standarde).
Përdorim: python3 motor/kontrollo_lidhjet.py [--vetem-nxirr] [--dalja data/lidhjet-raport.json]
Kodet 401/403/405/429 shënohen "e bllokuar" (faqja shpesh bllokon robotët), jo "e prishur"."""
import argparse, json, re, sys, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

R = Path(__file__).resolve().parent.parent
URL = re.compile(r'https?://[^\s"\'<>\\\]}]+')
MOSKONTROLLO = ("localhost", "127.0.0.1", "supabase.co", "fonts.googleapis.com", "fonts.gstatic.com", "schemas.", "w3.org", "example.", "wa.me/?", "sharer.php", "twitter.com/intent", "x.com/intent", "t.me/share")

def nxirr():
    ku = {}
    for fp in [R / "site" / "index.html", *sorted((R / "data").glob("*.json")), *sorted((R / "data" / "qellimet").glob("*.json"))]:
        if not fp.exists() or fp.name in ("motor.log", "raportet-komunat.json", "lidhjet-raport.json", "aktivitetet-raport.json", "aktivitetet-institucionet.json", "ndryshime.json"):
            continue
        for u in URL.findall(fp.read_text(encoding="utf-8", errors="ignore")):
            u = u.rstrip(".,;:'\"")
            while u.endswith(")") and u.count(")") > u.count("("):  # kllapa mbyllëse që i përket tekstit, jo adresës
                u = u[:-1].rstrip(".,;:")
            if any(x in u for x in MOSKONTROLLO) or len(u) < 14:
                continue
            ku.setdefault(u, set()).add(str(fp.relative_to(R)))
    return ku

def kontrollo(u):
    h = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36 MonitoriIPlanit/1.0", "Accept": "text/html,application/pdf,*/*;q=0.8", "Accept-Language": "sq,en;q=0.8"}
    for metoda in ("HEAD", "GET"):
        try:
            rq = urllib.request.Request(u, headers=h, method=metoda)
            with urllib.request.urlopen(rq, timeout=20) as r:
                return r.status
        except urllib.error.HTTPError as e:
            if metoda == "HEAD" and e.code in (400, 403, 404, 405, 501):
                continue
            return e.code
        except Exception as e:
            if metoda == "HEAD":
                continue
            return str(type(e).__name__)
    return "pa pergjigje"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vetem-nxirr", action="store_true")
    ap.add_argument("--dalja", default=str(R / "data" / "lidhjet-raport.json"))
    a = ap.parse_args()
    ku = nxirr()
    print("lidhje unike:", len(ku))
    if a.vetem_nxirr:
        return 0
    with ThreadPoolExecutor(8) as ex:
        kodet = dict(zip(ku, ex.map(kontrollo, ku)))
    prishura, bllokuara = [], []
    for u, k in kodet.items():
        if isinstance(k, int) and k < 400:
            continue
        rr = {"url": u, "kodi": k, "ku": sorted(ku[u])}
        (bllokuara if k in (401, 403, 405, 429) else prishura).append(rr)
    out = {"data": date.today().isoformat(), "kontrolluar": len(ku), "shenim": "404/500 nga serveri i GitHub mund të jetë bllokim i robotëve: disa adresa që këtu dalin 404 shfaqen në kërkues. Kontrollo me dorë para se të hiqet një burim.", "te_prishura": prishura, "te_bllokuara": bllokuara}
    Path(a.dalja).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("kontrolluar", len(ku), "| të prishura", len(prishura), "| të bllokuara", len(bllokuara))
    return 0

if __name__ == "__main__":
    sys.exit(main())
