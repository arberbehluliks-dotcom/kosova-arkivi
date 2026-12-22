#!/usr/bin/env python3
"""Rregullat me "aktiv": true aplikohen. Të tjerat vetëm raportohen te "prova" në ndryshime.json, që të kontrollohen para aktivizimit.
Motori i mbledhjes: burimet -> leximi -> nxjerrja -> krahasimi -> version i ri.
Përdorim:  python3 motor.py --arkivi ../data --dalja ndryshime.json
Kërkon rrjet të hapur dhe, për PDF, pdfplumber (pip install pdfplumber requests).
Nuk shkruan asgjë në arkiv vetë: prodhon propozime që shqyrtohen para publikimit."""
import argparse, os, io, json, re, datetime, hashlib, sys, time, itertools, collections
import requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rezerva import merr_me_rezerve
try: import pdfplumber
except ImportError: pdfplumber = None

def _merr_drejt(url):
    r = requests.get(url, timeout=60, headers={"User-Agent": "MonitoriPlanit/1.0"})
    r.raise_for_status()
    return r.content

def lexo(burimi):
    # Faqja zyrtare së pari; vetëm kur lidhja refuzohet nga serverët e GitHub-it, kopja e Internet Archive (shih rezerva.py).
    trup, info = merr_me_rezerve(burimi["url"], _merr_drejt)
    burimi["_marre_nga"] = info
    if info["burimi"] != "zyrtar": print(f"  ↪ {burimi['id']}: nga Internet Archive, kopja e {info['data_kopjes']}")
    hash_ = hashlib.sha256(trup).hexdigest()
    if burimi["lloji"] == "pdf":
        if not pdfplumber: sys.exit("Mungon pdfplumber")
        with pdfplumber.open(io.BytesIO(trup)) as p:
            tekst = "\n".join((pg.extract_text() or "") for pg in p.pages)
            tabela = [t for pg in p.pages for t in pg.extract_tables()]
    else:
        html = trup.decode("utf-8", errors="replace")
        lidhje = "\n".join(f"{re.sub(r'<[^>]+>', ' ', t).strip()} => {h}" for h, t in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', html, re.S))
        tekst, tabela = re.sub(r"<[^>]+>", " ", html) + "\n\nLIDHJET\n" + lidhje, []
    return tekst, tabela, hash_

def tremujori_pas(q, vit): return (q + 1, vit) if q < 4 else (1, vit + 1)

def zbulo(b, sot, head=None):
    """Kërkon dokumentin e tremujorit pasardhës duke provuar adresat e mundshme (muaji i ngarkimit ndryshon).
    Kthen listën e adresave që ekzistojnë. Nuk i aplikon: raporton, që rregullat të shkruhen sipas tekstit real."""
    head = head or (lambda u: requests.head(u, timeout=30, allow_redirects=True, headers={"User-Agent": "MonitoriPlanit/1.0"}).status_code)
    z = b["zbulo"]; q, vit = tremujori_pas(z["q"], z["vit"])
    d = datetime.date.fromisoformat(sot); gjetur = []
    for k in range(-1, 9):                       # nga muaji paraardhës deri 8 muaj përpara
        m = d.month - 1 + k; y = d.year + m // 12; mm = m % 12 + 1
        u = z["model"].format(vit_ngarkimi=y, muaj=mm, q=q, vit=vit)
        try:
            if head(u) == 200: gjetur.append({"burimi": b["id"], "tremujori": f"TM{q} {vit}", "url": u}); break
        except Exception: pass
    return gjetur

def px_katalog(baza, rruga="", thellesia=3, kufiri=None, vetem=None):
    """Kalon pemën e PxWeb (API zyrtare e ASK) dhe kthen tabelat: [{rruga, id, titulli}].
    `vetem`: shprehje për dosjet e nivelit të parë. Dosjet që nuk u hapën (thellësia ose kufiri) kthehen me "dosje": true, që mungesa të shihet."""
    kufiri = kufiri if kufiri is not None else [300]
    if kufiri[0] <= 0: return [{"rruga": rruga, "id": rruga.split("/")[-1], "titulli": "(kufiri i kërkesave)", "dosje": True}]
    kufiri[0] -= 1
    if vetem: time.sleep(0.4)
    r = requests.get(baza + rruga, timeout=60, headers={"User-Agent": "MonitoriPlanit/1.0"}); r.raise_for_status()
    out = []
    for n in r.json():
        p = (rruga + "/" if rruga else "") + n["id"]
        if n["type"] == "t": out.append({"rruga": p, "id": n["id"], "titulli": n["text"], "perditesuar": n.get("updated")})
        elif n["type"] == "l":
            if vetem and not rruga and not re.search(vetem, n["id"] + " " + n["text"], re.I): continue
            if thellesia > 1: out += px_katalog(baza, p, thellesia - 1, kufiri, vetem)
            else: out.append({"rruga": p, "id": n["id"], "titulli": n["text"], "dosje": True})
    return out

def px_tabela(url, n_periudha=12):
    """Merr nga API-ja PxWeb të ASK një tabelë (json-stat2), me n periudhat e fundit. Ruan edhe metadatat."""
    h = {"User-Agent": "MonitoriPlanit/1.0"}
    meta = requests.get(url, timeout=60, headers=h); meta.raise_for_status(); meta = meta.json()
    q = []
    for v in meta["variables"]:
        if v.get("time"): q.append({"code": v["code"], "selection": {"filter": "top", "values": [str(n_periudha)]}})
        else: q.append({"code": v["code"], "selection": {"filter": "all", "values": ["*"]}})
    r = requests.post(url, json={"query": q, "response": {"format": "json-stat2"}}, timeout=120, headers=h); r.raise_for_status()
    return {"meta": meta, "te_dhenat": r.json()}

def px_periudha(k):
    k = k.replace("/", "")
    m = re.match(r"(\d{4})(?:Q|TM)(\d)$", k)
    if m: return f"T{m.group(2)} {m.group(1)}"
    m = re.match(r"(\d{4})M(\d{2})$", k)
    if m: return f"{m.group(1)}-{m.group(2)}"
    return k

def px_vlera(tab, harta, ndryshorja=None):
    """Kthen [(seri, periudha, vlera)] nga json-stat2 sipas hartës {var_kodi: {seri, mln, nga}}.
    Koha mund të jetë në një dimension (2026Q3) ose në dy (viti × tremujori); çdo dimension tjetër duhet të jetë ndryshorja.
    `nga`: periudha e parë që merret (viti), kur tabela e burimit përzien seri të rishikuara me të vjetra."""
    t = tab["te_dhenat"]; ids = t["id"]; dims = t["dimension"]
    kat = [dims[i]["category"] for i in ids]
    iv = ids.index(ndryshorja) if ndryshorja else [n for n, c in enumerate(kat) if any(k in c["index"] for k in harta)][0]
    kodet = [list(c["index"]) for c in kat]; out = []
    def eti(n, k):
        l = kat[n]["label"][k]
        return l if l[:4].isdigit() or re.match(r"TM\d$", l) else k
    for poz, komb in enumerate(itertools.product(*kodet)):
        kv = komb[iv]
        if kv not in harta: continue
        val = t["value"][poz]
        if val is None: continue
        koha = [eti(n, k) for n, k in enumerate(komb) if n != iv]
        if len(koha) == 2:
            viti = [x for x in koha if re.match(r"\d{4}$", x)]; tm = [x for x in koha if re.match(r"TM\d$", x)]
            if not viti or not tm: continue   # p.sh. «Mesatarja vjetore»
            koha = [viti[0] + tm[0]]
        per = px_periudha(koha[0]); h = harta[kv]
        if h.get("nga") and int(re.search(r"\d{4}", per).group(0)) < h["nga"]: continue
        if h.get("mln") and abs(val) > 5000: val = round(val / 1000, 1)
        out.append((h["seri"], per, float(val)))
    return out

def numri(s): return float(s.replace(",", "."))

def nxirr(tekst, rregulli):
    m = re.search(rregulli["regex"], tekst, re.I | re.S)
    return numri(m.group(1)) if m else None

def krahaso(obs, seria, periudha, vlera, sot):
    """Kthen një ndryshim ose None, sipas vlerës më të fundit për atë periudhë."""
    ekz = [o for o in obs if o["s"] == seria and o["p"] == periudha]
    if ekz:
        e = max(ekz, key=lambda o: (o["collected"], o["seq"]))
        if e["v"] == vlera: return None
        return {"lloji": "regjistrim i ri (korrigjim)", "seri": seria, "periudha": periudha, "e_vjetra": e["v"], "e_reja": vlera, "data": sot,
                "seq": e["seq"] + 1, "shqyrtim": abs(vlera - e["v"]) > max(1.0, abs(e["v"]) * 0.2)}
    return {"lloji": "periudhë e re", "seri": seria, "periudha": periudha, "e_vjetra": None, "e_reja": vlera, "data": sot, "seq": 1, "shqyrtim": False}

def main():
    a = argparse.ArgumentParser(); a.add_argument("--arkivi", default="../data"); a.add_argument("--dalja", default="ndryshime.json"); a.add_argument("--apliko", action="store_true")
    a = a.parse_args()
    sot = datetime.date.today().isoformat()
    obs = json.load(open(f"{a.arkivi}/observations.json", encoding="utf-8"))
    burimet = json.load(open("burimet.json", encoding="utf-8"))
    ndryshime, gabime, prova, perputhen, te_reja = [], [], [], [], []
    for b in burimet:
        if b.get("lloji") == "pxtab":
            try:
                os.makedirs("../debug", exist_ok=True)
                tab = px_tabela(b["url"], b.get("periudha", 12))
                json.dump(tab, open(f"../debug/{b['id']}.json", "w", encoding="utf-8"), ensure_ascii=False)
                if b.get("harta"):
                    pub = tab["te_dhenat"].get("updated", "")[:10] or None
                    for seri, per, v in px_vlera(tab, b["harta"], b.get("ndryshorja")):
                        nd = krahaso(obs, seri, per, v, sot)
                        if nd is None: perputhen.append({"seri": seri, "periudha": per, "vlera": v}); continue
                        nd.update(burimi_emri=b["emri"], metodologjia=b["metodologjia"], publikuar=None, burimi=b["url"], hash="px-" + sot)
                        ndryshime.append(nd)
            except Exception as e: gabime.append({"burimi": b["id"], "gabim": str(e)[:300]})
            continue
        if b.get("lloji") == "px":
            try:
                kat = px_katalog(b["url"], thellesia=b.get("thellesia", 3), vetem=b.get("vetem")); os.makedirs("../debug", exist_ok=True)
                json.dump(kat, open(f"../debug/{b['id']}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
            except Exception as e: gabime.append({"burimi": b["id"], "gabim": str(e)})
            continue
        try: tekst, _, h = lexo(b)
        except Exception as e: gabime.append({"burimi": b["id"], "gabim": str(e)}); continue
        if b.get("zbulo"): te_reja += zbulo(b, sot)
        os.makedirs("../debug", exist_ok=True); open(f"../debug/{b['id']}.txt", "w", encoding="utf-8").write(tekst)
        for r in b["nxjerrjet"]:
            v = nxirr(tekst, r)
            if v is None: gabime.append({"burimi": b["id"], "seri": r["seri"], "gabim": "nuk u gjet vlera"}); continue
            if not r.get("aktiv"):
                prova.append({"burimi": b["id"], "seri": r["seri"], "periudha": r["periudha"], "vlera_e_gjetur": v}); continue
            nd = krahaso(obs, r["seri"], r["periudha"], v, sot)
            if nd is None: perputhen.append({"seri": r["seri"], "periudha": r["periudha"], "vlera": v})
            nd and nd.update(burimi_emri=b["emri"], metodologjia=b.get("metodologjia", "Sipas dokumentit të burimit"), publikuar=b.get("publikuar"))
            if nd:
                nd.update(burimi=b["url"], hash=h)
                if b.get("_marre_nga", {}).get("burimi") == "internet-archive": nd.update(kopja=b["_marre_nga"])  # shënohet qartë që erdhi nga kopja
                ndryshime.append(nd)
    json.dump({"data": sot, "ndryshime": ndryshime, "prova": prova, "perputhen": perputhen, "dokumente_te_reja": te_reja, "gabime": gabime}, open(a.dalja, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(ndryshime), "ndryshime,", len(prova), "vlera prove (rregull jo aktiv),", len(gabime), "gabime")
    if a.apliko: apliko(a.arkivi, obs, ndryshime, sot)

def apliko(dir_, obs, ndryshime, sot):
    """Vetëm SHTON regjistrime. Asgjë nuk fshihet e nuk mbishkruhet. Të mëdhatë shkojnë te pending.json."""
    f = f"{dir_}/changes.json"
    log = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    sf = f"{dir_}/series.json"; ser = json.load(open(sf, encoding="utf-8")); ids = {x["id"] for x in ser}
    for b in json.load(open("burimet.json", encoding="utf-8")):
        for h in (b.get("harta") or {}).values():
            if h["seri"] not in ids:
                ser.append({"id": h["seri"], "sec": h["sec"], "t": h["t"], "unit": h["unit"], "src": [{"k": b["id"], "t": b["emri"], "u": b["url"]}], "note": "", "method": b["metodologjia"], "checked": sot}); ids.add(h["seri"])
    json.dump(ser, open(sf, "w", encoding="utf-8"), ensure_ascii=False)
    pending = [n for n in ndryshime if n["shqyrtim"]]
    sa = collections.Counter(n["seri"] for n in ndryshime if not n["shqyrtim"])
    for n in ndryshime:
        if n["shqyrtim"]: continue
        obs.append({"id": f'{n["seri"]}__{n["periudha"]}__{n["seq"]}', "s": n["seri"], "p": n["periudha"], "v": n["e_reja"], "f": 0,
                    "pub": n.get("publikuar"), "src": [{"t": n["burimi_emri"], "u": n["burimi"]}], "method": n["metodologjia"],
                    "collected": sot, "seq": n["seq"], "note": "Mbledhur nga motori; hash i dokumentit " + n["hash"][:12]})
        if sa[n["seri"]] <= 6: log.append({"ts": sot, "kind": n["lloji"], "target": n["seri"], "summary": f'{n["periudha"]}: {n["e_vjetra"]} -> {n["e_reja"]}'})
    for k, nr in sa.items():   # seri e tërë njëherësh (tregues i ri ose rishikim nga burimi): një rresht i vetëm në regjistër
        if nr > 6: log.append({"ts": sot, "kind": "seri e tërë", "target": k, "summary": f"{nr} periudha u shtuan ose u rishikuan nga burimi"})
    if pending: log.append({"ts": sot, "kind": "për shqyrtim", "target": "Motori", "summary": f"{len(pending)} ndryshime të mëdha presin miratim në pending.json"})
    json.dump(pending, open(f"{dir_}/pending.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(obs, open(f"{dir_}/observations.json", "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(log, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__": main()
