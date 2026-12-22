#!/usr/bin/env python3
"""Gjen vetë dokumentet e reja (raporte, buxhete, korniza, plane pune, investime) te faqet zyrtare të komunave dhe ministrive.
Rruga: sitemap_index.xml -> sitemap-et e postimeve/lajmeve/dokumenteve -> faqet e ndryshuara së fundi -> lidhjet PDF/Word/Excel.
Shton te data/arkivi-shtese.json (që arkivo.yml i ruan) dhe regjistron te data/dokumente-te-reja.json me "lexuar": false.
Asnjë shifër nuk nxirret këtu: dokumenti pret leximin dhe kontrollin. Vetëm bibliotekë standarde."""
import argparse, html, json, re, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aktivitetet import merr, pastro

R = Path(__file__).resolve().parent.parent
PO = re.compile(r"raport|izvestaj|izvješ|извешта|buxhet|budzet|budžet|буџет|korniz|okvir|оквир|\bkab\b|pasqyrat?-financ|finansij|plani?-(i-)?(punes|vjetor|veprim)|plan-rada|invest|kapital|tabela-4|realizim|performanc", re.I)
JO = re.compile(r"konkurs|njoftim-per-pun|oglas|ftes|poziv|zapisnik|procesverbal|debat|degjim|rasprav|statut|vnm|ndikimit-ne-mjedis|deklarat|rekrutim|kandidat|intervist|gjobe|njoftim-publik|njoftim-me|konsult|komsult|rregullor|pravilnik|vleresimet-perfundimtare|asistent|menaxher-kontrat|qasje-ne-dok|statistikor|subvencion|lejeve?-|formular|nenshkrimin-e-kontrat|dezinfekt|deratiz|kontrat\w*.{0,4}furnizim|korrje|poziten|punesim-i-te", re.I)
SITEMAP = re.compile(r"/(post|page|news|lajme|document|dokument|alldocuments|raport)[a-z_-]*?-?sitemap\d*\.xml", re.I)
MAX_FAQE, MAX_BURIM, MAX_DITE = 12, 6, 25   # kufij që depoja të mos fryhet dhe faqet zyrtare të mos ngarkohen

VLERA = [(re.compile(x, re.I), n) for x, n in (
    (r"kapital|investim", 5), (r"kryetar|gradonacel|predsednik", 4), (r"financiar|finansij|shpenzim|buxhet|budzet|kab\b|korniz", 3), (r"raport|izvest", 2), (r"plan", 1))]
def vlera(d):
    """Dokumentet që mbajnë projekte dhe shpenzime dalin para vendimeve formale, sepse vendi në arkiv është i kufizuar."""
    t = (d["titulli"] + " " + urllib.parse.unquote(d["url"].split("/")[-1])).replace("_", "-")
    if d.get("mbledhja"): return 20
    return sum(n for r, n in VLERA if r.search(t)) - (3 if re.search(r"vendim|odluka", t, re.I) else 0)

def pa_dyfishe(l):
    """I njëjti dokument në Word/Excel dhe PDF: mbahet versioni i lexueshëm nga makina."""
    ren, m = {"xlsx": 0, "docx": 1, "xls": 2, "doc": 3, "pdf": 4}, {}
    for d in l:
        k = (d["id"], d.get("mbledhja"), re.sub(r"\W+", "", re.sub(r"\((word|pdf|excel)\)|\b(word|pdf|excel)\b", "", d["titulli"].lower())))
        e = lambda x: ren.get(x["url"].rsplit(".", 1)[-1].lower(), 9)
        m.setdefault(k, []).append(d)
    out = []
    for g in m.values():
        w = [d for d in g if e(d) < 4]; out += w[:1] + [d for d in g if e(d) == 4][:0 if w else 3] if len(g) > 1 else g
    return out

def tekst(url, merr_fn): return merr_fn(url).decode("utf-8", "ignore")

def hyrjet(xml):
    """(adresa, lastmod) nga një sitemap; pranon edhe CDATA."""
    out = []
    for b in re.findall(r"<(?:url|sitemap)>(.*?)</(?:url|sitemap)>", xml, re.S):
        l = re.search(r"<loc>\s*(?:<!\[CDATA\[)?\s*(.*?)\s*(?:\]\]>)?\s*</loc>", b, re.S)
        m = re.search(r"<lastmod>\s*(?:<!\[CDATA\[)?\s*(\d{4}-\d\d-\d\d)", b)
        if l: out.append((html.unescape(l.group(1)), m.group(1) if m else ""))
    return out

def burimi(b, qe_nga, merr_fn=merr):
    baza = b["baza"].rstrip("/"); hosti = urllib.parse.urlparse(baza).hostname
    try: idx = hyrjet(tekst(baza + "/sitemap_index.xml", merr_fn))
    except Exception as e: return b["id"], None, "sitemap: %s" % (getattr(e, "code", "") or type(e).__name__)
    if not idx: return b["id"], None, "sitemap: bosh"
    faqe = {}
    for u, lm in idx:
        if urllib.parse.urlparse(u).hostname != hosti or not SITEMAP.search(u) or (lm and lm < qe_nga): continue
        try:
            for f, d in hyrjet(tekst(u, merr_fn)):
                slug = urllib.parse.unquote(urllib.parse.urlparse(f).path)
                if d >= qe_nga and PO.search(slug) and not JO.search(slug) and urllib.parse.urlparse(f).hostname == hosti: faqe[f] = d
        except Exception: continue
    out, pare = [], set()
    for f, d in sorted(faqe.items(), key=lambda t: t[1], reverse=True)[:MAX_FAQE]:
        try: h = tekst(f, merr_fn)
        except Exception: continue
        ti = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I) or re.search(r"<title>(.*?)</title>", h, re.S | re.I)
        titulli = pastro(ti.group(1))[:180] if ti else urllib.parse.unquote(f.rstrip("/").split("/")[-1])
        for x in re.findall(r"href=[\"']([^\"'?#]+\.(?:pdf|docx?|xlsx?))[\"'?#]", h, re.I):
            url = urllib.parse.urljoin(f, html.unescape(x)); pu = urllib.parse.urlparse(url)
            em = urllib.parse.unquote(pu.path.split("/")[-1])
            # Skedari duhet të jetë i ngarkuar këtë ose vitin e kaluar: menutë e faqes mbajnë statute dhe rregullore të vjetra.
            v = re.search(r"/uploads/(20\d\d)/", pu.path)
            if pu.hostname != hosti or url in pare or JO.search(em) or not v or int(v.group(1)) < date.today().year - (date.today().month < 3): continue
            pare.add(url); out.append({"id": b["id"], "institucioni": b["emri"], "titulli": titulli, "url": url, "faqja": f, "data": d})
    return b["id"], out[:MAX_BURIM], None

QPO = re.compile(r"vendim\w* i?e? ?mbledhjes|projektligj|projekt ?kod|strategji|koncept.?dokument|ex.?post|raport|program|plan\w* (i|e) (veprimit|punes)", re.I)
def qeveria(tekst_i_listes, qe_nga):
    """Dokumentet e reja nga lista zyrtare e Kryeministrisë, siç e lexon motor.py te debug/kryeministri-vendime.txt (titulli, pastaj «DD/MM/VVVV => adresa»)."""
    out, titulli = [], ""
    for l in tekst_i_listes.splitlines():
        m = re.match(r"\s*(\d\d)/(\d\d)/(20\d\d) => (https://kryeministri\.rks-gov\.net/\S+\.(?:pdf|docx?))\s*$", l)
        if not m:
            if l.strip(): titulli = html.unescape(l.strip())
            continue
        d = f"{m.group(3)}-{m.group(2)}-{m.group(1)}"
        n = norm0(titulli)
        if d < qe_nga or not QPO.search(n) or JO.search(n): continue
        x = {"id": "qeveria", "institucioni": "Qeveria / Kryeministria", "titulli": titulli[:180], "url": m.group(4), "faqja": "https://kryeministri.rks-gov.net/dokumente/", "data": d}
        nr = re.search(r"mbledhjes se (\d+)", n)
        if nr: x["mbledhja"] = int(nr.group(1))
        out.append(x)
    return out

def norm0(t): return t.lower().replace("ë", "e").replace("ç", "c").replace("–", "-")

def main(merr_fn=merr, data=None, dite=None):
    D = Path(data or R / "data"); pr, ps = D / "dokumente-te-reja.json", D / "arkivi-shtese.json"
    reg = json.loads(pr.read_text(encoding="utf-8")) if pr.exists() else {"shenim": "Dokumente të gjetura vetë nga roboti; «lexuar» bëhet true vetëm pasi dokumenti të lexohet dhe shifrat të kontrollohen.", "dokumentet": []}
    sht = json.loads(ps.read_text(encoding="utf-8")); bur = json.loads((D / "burime-aktivitetet.json").read_text(encoding="utf-8"))["burimet"]
    sot = datetime.now(timezone.utc).date()
    fundit = date.fromisoformat(reg["kontrolluar"]) if reg.get("kontrolluar") else sot - timedelta(days=30)
    qe_nga = (sot - timedelta(days=dite) if dite else min(fundit - timedelta(days=2), sot)).isoformat()
    with ThreadPoolExecutor(6) as ex: res = list(ex.map(lambda b: burimi(b, qe_nga, merr_fn), bur))
    kl = D.parent / "debug" / "kryeministri-vendime.txt"
    if kl.exists(): res.append(("qeveria-dokumente", qeveria(kl.read_text(encoding="utf-8", errors="ignore"), qe_nga), None))
    njohur = {d["url"] for d in sht["dokumentet"]} | {d["url"] for d in reg["dokumentet"]}
    ix = R / "arkivi" / "dokumentet" / "indeksi.json"
    if ix.exists(): njohur |= set(json.loads(ix.read_text(encoding="utf-8")).get("dokumentet", {}))
    kand = sorted((d for _, l, _ in res for d in pa_dyfishe(l or []) if d["url"] not in njohur), key=lambda d: d["data"], reverse=True)
    rinj, pare = [], set()
    for d in kand:
        if d["url"] not in pare: pare.add(d["url"]); rinj.append(d)
    rinj = sorted(rinj, key=lambda d: (vlera(d), d["data"]), reverse=True)
    presin, rinj = rinj[MAX_DITE:], rinj[:MAX_DITE]
    for d in rinj:
        sht["dokumentet"].append({"grupi": "Komunat" if d["id"].startswith("k-") else "Qeveria", "titulli": f"{d['institucioni']}: {d['titulli']}", "url": d["url"]})
        reg["dokumentet"].append({**d, "gjetur": sot.isoformat(), "lexuar": False})
    # Kur kufiri ditor arrihet, data nuk çohet përpara, që të mbeturat të merren nesër.
    if not presin: reg["kontrolluar"] = sot.isoformat()
    reg["pa_sitemap"] = {i: g for i, l, g in res if l is None}
    pr.write_text(json.dumps(reg, ensure_ascii=False, indent=1), encoding="utf-8")
    if rinj: ps.write_text(json.dumps(sht, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"dokumente të reja: {len(rinj)} | presin për nesër: {len(presin)} | që nga {qe_nga} | pa sitemap: {len(reg['pa_sitemap'])} nga {len(bur)}")
    return 0

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--dite", type=int); a = ap.parse_args()
    sys.exit(main(dite=a.dite))
