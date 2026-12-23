#!/usr/bin/env python3
"""Gjen raportet financiare/të shpenzimeve të vitit te faqet e 38 komunave me kërkimin e vetë faqes (/?s=...), si çdo vizitor.
Lidhjet e reja shtohen te data/arkivi-shtese.json (grupi «raportet-financiare-komunat»), që arkivo.py t'i ruajë.
Raporti i kontrollit: data/raportet-komunat.json (çfarë u kërkua, çfarë u gjet, cilat faqe nuk u hapën). Nuk dështon kurrë."""
import datetime, html, json, pathlib, re, time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, urljoin, urlparse
import requests

R = pathlib.Path(__file__).resolve().parent.parent
VITI = datetime.date.today().year if datetime.date.today().month > 2 else datetime.date.today().year - 1
KOKA = {"User-Agent": "MonitoriPlanit/1.0 (+https://arberbehluliks-dotcom.github.io/kosova-arkivi/)"}
PYETJET = [f"raport financiar {VITI}", f"raporti i shpenzimeve {VITI}", f"raporti janar shtator {VITI}"]
# Faqet ku komuna i mban vetë të gjithë raportet e vitit; prej tyre merret çdo dokument i vitit, pa filtrin e emrit
FAQE = {"k-prishtine": ["raportet-e-punes-drejtoria-e-financave/", "shpenzimet-sipas-muajve/", "raportet-financiare/"]}
DOK = re.compile(r"\.(pdf|docx?|xlsx?)$", re.I)
PO = re.compile(r"rapor|shpenz|financ|finans|izve[sš]|izvj|budz|buxhet", re.I)
JO = re.compile(r"konkurs|njoftim-per-kontrat|audit|gjinor|integritet|zhurm|prokurim|tender|dhun|arsim|shendet|barazi|degjim|pzhk|harta|kab-|korniz", re.I)
KOHA = re.compile(rf"{VITI}|mujor|shtator|qershor|n[eë]ntor|tetor|dhjetor|\btm ?-?\d|septemb|jun|meseč|mesec", re.I)

def merr(u):
    r = requests.get(u, timeout=40, headers=KOKA); r.raise_for_status(); return r.text

def lidhjet(h, baza):
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', h, re.S | re.I):
        yield urljoin(baza, html.unescape(m.group(1)).split("?")[0].split("#")[0]), html.unescape(re.sub(r"<[^>]+>|\s+", " ", m.group(2))).strip()

def komuna(b):
    baza = b["baza"].rstrip("/") + "/"; dok, post, gab = {}, {}, []
    for q in PYETJET:
        try: h = merr(f"{baza}?s={quote(q)}")
        except Exception as e: gab.append(str(e)[:120]); continue
        for u, t in lidhjet(h, baza):
            if urlparse(u).netloc != urlparse(baza).netloc: continue
            if DOK.search(u): dok.setdefault(u, t)
            elif PO.search(t) and KOHA.search(t) and not JO.search(t) and len(t) < 200: post.setdefault(u, t)
        time.sleep(.5)
    for p, t in list(post.items())[:14]:
        try:
            for u, tt in lidhjet(merr(p), p):
                if DOK.search(u): dok[u] = t
        except Exception as e: gab.append(str(e)[:120])
        time.sleep(.4)
    fikse = {}
    for f in FAQE.get(b["id"], []):
        try: fikse.update({u: t or f for u, t in lidhjet(merr(baza + f), baza + f) if DOK.search(u) and f"/{VITI}/" in u and not JO.search(u.split("/")[-1])})
        except Exception as e: gab.append(f"{f}: {e}"[:120])
    mire = {u: t for u, t in dok.items() if f"/{VITI}/" in u and PO.search(u.split("/")[-1] + " " + t) and not JO.search(u.split("/")[-1])}
    mire = {**fikse, **mire}
    return b["id"], {"emri": b["emri"], "postime": len(post), "dokumente": mire, "gabime": gab[:3]}

def main():
    bur = json.loads((R / "data" / "burime-aktivitetet.json").read_text(encoding="utf-8"))
    bur = bur if isinstance(bur, list) else next(v for v in bur.values() if isinstance(v, list))
    bur = [b for b in bur if b["id"].startswith("k-")]
    with ThreadPoolExecutor(6) as ex: rez = dict(ex.map(komuna, bur))
    p = R / "data" / "arkivi-shtese.json"; sh = json.loads(p.read_text(encoding="utf-8")); ka = {x["url"] for x in sh["dokumentet"]}; reja = 0
    for k, v in rez.items():
        for u, t in list(v["dokumente"].items())[:12 if k not in FAQE else 60]:
            if u in ka: continue
            sh["dokumentet"].append({"grupi": "raportet-financiare-komunat", "titulli": f"{v['emri']}: {t}"[:200], "url": u}); ka.add(u); reja += 1
    p.write_text(json.dumps(sh, ensure_ascii=False, indent=1), encoding="utf-8")
    (R / "data" / "raportet-komunat.json").write_text(json.dumps({"kontrolluar": datetime.date.today().isoformat(), "viti": VITI, "komunat": rez}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(rez)} komuna, {sum(len(v['dokumente']) for v in rez.values())} raporte, {reja} të reja; pa asnjë: " + ", ".join(v["emri"] for v in rez.values() if not v["dokumente"]))

if __name__ == "__main__": main()
