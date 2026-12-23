#!/usr/bin/env python3
"""Njoftimet në telefon: çdo ditë krahason gjendjen e sotme të platformës me atë të djeshmen dhe shkruan data/njoftimet.json.
Përdor vetë kodin e faqes (fwSnap/fwDiff te site/index.html), që njoftimi të thotë saktësisht atë që qytetari sheh te «Të ndjekurat».
Dërgimin e bën baza (Supabase, funksioni «njoftimet»), që i njeh vetëm pajisjet; këtu nuk ka asnjë të dhënë personale.
Mburoja: kur ndryshojnë më shumë se 40 gjëra njëherësh (zakonisht përditësim i madh ose gabim), asgjë nuk dërgohet derisa të miratohet.
  python3 motor/njoftimet.py             # kontrolli i ditës
  python3 motor/njoftimet.py --dergo     # miraton ndryshimet pezull
  python3 motor/njoftimet.py --hidhe     # i pranon si gjendje të re, pa njoftuar askënd"""
import functools, hashlib, http.server, json, pathlib, sys, threading
from datetime import datetime, timedelta, timezone
R = pathlib.Path(__file__).resolve().parent.parent
GJ, NJ, KUFI = R / "data" / "gjendja-ndjekjet.json", R / "data" / "njoftimet.json", 40
JS = """(vj) => { FWC = vj; const o = { gj: {}, nd: [] };
  [...KOM.map(k => 'kom:' + k[0]), ...PKZH.map(r => 'pk:' + r[0]), ...ZOT26.map(z => 'zot:' + z.t), ...FJP.map(f => 'fj:' + f.id)].forEach(k => {
    const s = fwSnap(k), d = vj[k] ? fwDiff(k) : []; if (!s) return; if (!s.n && vj[k]) s.n = vj[k].n; o.gj[k] = s; if (d.length) o.nd.push({ k, t: s.t, d }); });
  return o; }"""
def lexo(p, d): return json.loads(p.read_text(encoding="utf-8")) if p.exists() else d
def shkurto(t, n): t = " ".join(str(t).split()); return t if len(t) <= n else t[:n - 1].rsplit(" ", 1)[0] + "…"
def mesazhi(x, dita):
    """Ndryshimet vetëm në tekstin shpjegues nuk njoftohen: ato i sheh kush e hap faqen."""
    p = [f"{d['f']}: {d['b']} (më parë: {d['a']})" for d in x["d"] if "a" in d] + [f"Njoftim zyrtar: {d['b']}" for d in x["d"] if d["f"] == "Njoftim i ri"]
    if not p: return None
    b = shkurto(" · ".join(p), 280); return {"id": hashlib.sha256(f"{x['k']}|{dita}|{b}".encode()).hexdigest()[:20], "d": dita, "k": x["k"], "t": shkurto(x["t"], 90), "b": b}
def vendos(vj, res, nj, dita, m=""):
    """Kthen (gjendja e re, njoftimet e reja). Pa gjendje të mëparshme nuk njoftohet askush."""
    L = [y for y in (mesazhi(x, dita) for x in res["nd"]) if y] if vj else []
    if len(L) > KUFI and m not in ("--dergo", "--hidhe"):
        return vj, {**nj, "gjeneruar": dita, "pezull": {"nga": (nj.get("pezull") or {}).get("nga", dita), "numri": len(L), "shembuj": L[:8]}}
    kuf = (datetime.fromisoformat(dita) - timedelta(days=14)).date().isoformat(); ka = {x["id"] for x in nj.get("ndryshimet", [])}
    reja = [] if m == "--hidhe" else [x for x in L if x["id"] not in ka]
    return res["gj"], {"shenim": "Ndryshimet që u dërgohen atyre që i ndjekin. Prodhohet nga motor/njoftimet.py; nuk redaktohet me dorë.", "gjeneruar": dita, "pezull": None, "ndryshimet": reja + [x for x in nj.get("ndryshimet", []) if x["d"] >= kuf]}
def faqja(vj):
    from playwright.sync_api import sync_playwright
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(R))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_context(service_workers="block").new_page(); er = []; pg.on("pageerror", lambda e: er.append(str(e)))
        pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith("http://127.0.0.1") else r.abort())
        with pg.expect_response("**/data/levizjet.json") as rs: pg.goto(f"http://127.0.0.1:{srv.server_port}/site/index.html")
        assert rs.value.ok, "levizjet.json nuk u lexua"; pg.wait_for_timeout(2500); assert not er, er[:2]
        res = pg.evaluate(JS, vj); b.close()
    srv.shutdown(); assert len(res["gj"]) > 300 and sum(k.startswith("kom:") for k in res["gj"]) == 38, f"gjendje e paplotë: {len(res['gj'])}"
    return res
def main():
    m = sys.argv[1] if len(sys.argv) > 1 else ""; vj, nj = lexo(GJ, {}), lexo(NJ, {"ndryshimet": []}); dita = datetime.now(timezone.utc).date().isoformat()
    gj, nj2 = vendos(vj, faqja(vj), nj, dita, m)
    GJ.write_text(json.dumps(gj, ensure_ascii=False, sort_keys=True, indent=0) + "\n", encoding="utf-8"); NJ.write_text(json.dumps(nj2, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Gjendje: {len(gj)} · të reja sot: {sum(x['d'] == dita for x in nj2['ndryshimet'])} · pezull: {(nj2['pezull'] or {}).get('numri', 0)}")
if __name__ == "__main__": main()
