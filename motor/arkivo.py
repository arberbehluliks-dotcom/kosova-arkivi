#!/usr/bin/env python3
"""Arkivi i dokumenteve: ruan kopjen e çdo dokumenti (PDF, Word, Excel) të përmendur në të dhënat.

Pse: një dokument publik (program partie, plan, raport) mund të hiqet nga faqja e burimit.
Platforma duhet të mbajë vetë kopjen, me datën e marrjes dhe gjurmën SHA-256.

Rregulla:
- Çdo URL në data/*.json që mban .pdf/.doc/.docx/.xls/.xlsx/.ppt/.pptx, plus data/arkivi-shtese.json.
- Një skedar i ruajtur nuk mbishkruhet kurrë. Nëse burimi ndryshon, ruhet versioni i ri si skedar i ri.
- Vetëm dokumente të vërteta (kontroll i kokës së skedarit); faqet HTML nuk ruhen.
- Nuk dështon kurrë: gabimet shkruhen në indeks dhe procesi del me kod 0.
- Teksti i nxjerrë (.txt) ruhet pranë skedarit për kërkim.
"""
import argparse, glob, hashlib, json, os, re, subprocess, sys, time, zipfile, datetime
from urllib.parse import urlparse, unquote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rezerva import kopja_ia, eshte_gabim_rrjeti

EXT = r"(?:pdf|docx?|xlsx?|pptx?)"
MAX_FILE = 40 * 1024 * 1024        # mbi 40 MB: shënohet "tepër i madh"
MAX_ARKIVI = 3000 * 1000 * 1000    # kufiri i arkivit në GitHub (nuk publikohet te Pages, shih _config.yml; GitHub këshillon depo nën 5 GB)
MAX_RUN = 300 * 1024 * 1024        # sa shkarkohet në një ekzekutim
MAGIC = {
    "pdf": [b"%PDF"], "doc": [b"\xd0\xcf\x11\xe0"], "xls": [b"\xd0\xcf\x11\xe0"], "ppt": [b"\xd0\xcf\x11\xe0"],
    "docx": [b"PK\x03\x04"], "xlsx": [b"PK\x03\x04"], "pptx": [b"PK\x03\x04"],
}


def sot():
    return datetime.date.today().isoformat()


def gjej_urlt(data_dir):
    """Rendi: shtesat e dorëzuara dorazi (programet e partive) së pari, pastaj çdo URL tjetër."""
    dalja, parë = [], set()

    def shto(u, grupi, titulli=""):
        u = u.strip().replace("&amp;", "&")
        if re.match(r"https://(chhmoyqhhcvqudaewnjw\.supabase\.co|arberbehluliks-dotcom\.github\.io)/", u): return  # kopjet tona nuk riarkivohen
        if u and u not in parë:
            parë.add(u)
            dalja.append({"url": u, "grupi": grupi, "titulli": titulli})

    sh = os.path.join(data_dir, "arkivi-shtese.json")
    if os.path.exists(sh):
        for x in json.load(open(sh, encoding="utf8")).get("dokumentet", []):
            shto(x["url"], x.get("grupi", "shtesë"), x.get("titulli", ""))
    for f in sorted(glob.glob(os.path.join(data_dir, "**", "*.json"), recursive=True)):
        if os.path.basename(f) == "arkivi-shtese.json":
            continue
        try:
            t = open(f, encoding="utf8").read()
        except Exception:
            continue
        for u in re.findall(r"https?://[^\"\s\\\)\]]+\.%s(?:\?[^\"\s\\]*)?" % EXT, t, re.I):
            shto(u, os.path.basename(f)[:-5])
    return dalja


# Dokumente që mund të kenë emra banorësh (kërkesa në takime publike, lista me nënshkrime, vlerësime dëmesh):
# nuk hyjnë në depon publike pa u parë. Pas shikimit adresa shkon te «lejuar» ose te «perjashtuar» në data/arkivi-perjashtuar.json.
PRIVAT_RE = re.compile(r"raport\w*[-\s].*takimi?t?[-\s].*publik|proces-?verbal|list\w*[-\s]e[-\s]pjes[eë]marr|nënshkrimet|vler[eë]simi?t?[-\s]t?[eë]?[-\s]?d[eë]me|p[eë]rfituesve[-\s]t[eë][-\s](ndihm|banes)", re.I)

# Edhe përmbajtja: data e lindjes, numri personal ose aktakuza ndaj një personi të emëruar (vendimet 265/2025 dhe 2/2026).
PRIVAT_TEKST = re.compile(r"\b[ie] lindur m[eéë] ?\d|data e vdekjes:? ?\d|numri? personal:? ?\d{6}|ndaj (tij|saj|t[eéë] nj[eéë]jtit)[^.]{0,40}ngritur aktakuz", re.I)


def lista_private(data_dir):
    f = os.path.join(data_dir, "arkivi-perjashtuar.json")
    d = json.load(open(f, encoding="utf8")) if os.path.exists(f) else {}
    return d.get("perjashtuar", {}), set(d.get("lejuar", []))


def hiq_privatet(D, arkivi, perjashtuar):
    """Heq nga arkivi kopjen, tekstin dhe versionet e dokumenteve me të dhëna personale; në indeks mbetet vetëm arsyeja."""
    for u, arsye in perjashtuar.items():
        v = D.get(u) or {}
        for r in [v] + list(v.get("versione") or []):
            for k in ("skedari", "teksti"):
                if r.get(k) and os.path.exists(os.path.join(arkivi, r[k])): os.remove(os.path.join(arkivi, r[k]))
        D[u] = {"statusi": "privat", "arsyeja": arsye, "grupi": v.get("grupi", ""), "titulli": v.get("titulli", "")}


def lloji_nga(url, cd=""):
    m = re.search(r"\.(%s)(?:\?|$)" % EXT, url, re.I)
    return (m.group(1).lower() if m else "pdf")


def emri(url, lloji):
    p = urlparse(url)
    baza = unquote(os.path.basename(p.path)) or "dokument"
    baza = re.sub(r"\.%s$" % EXT, "", baza, flags=re.I)
    baza = re.sub(r"[^A-Za-z0-9._-]+", "-", baza).strip("-")[:70] or "dokument"
    h = hashlib.sha1(url.encode()).hexdigest()[:8]
    host = re.sub(r"[^a-z0-9.-]", "", p.netloc.lower())
    return os.path.join(host, "%s-%s.%s" % (baza, h, lloji))


def tekst_pdf(shteg):
    try:
        r = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", shteg, "-"], capture_output=True, timeout=180)
        return r.stdout.decode("utf8", "replace")[:6_000_000]
    except Exception:
        return ""


def tekst_ooxml(shteg, lloji):
    try:
        z = zipfile.ZipFile(shteg)
        pjes = {"docx": ["word/document.xml"], "pptx": [n for n in z.namelist() if n.startswith("ppt/slides/slide")],
                "xlsx": ["xl/sharedStrings.xml"]}.get(lloji, [])
        t = []
        for n in pjes:
            try:
                x = z.read(n).decode("utf8", "replace")
            except KeyError:
                continue
            x = re.sub(r"</w:p>|</a:p>|</si>", "\n", x)
            t.append(re.sub(r"<[^>]+>", "", x))
        return "\n".join(t)[:6_000_000]
    except Exception:
        return ""


def i_njejti_per_adresa_te_ndryshme(url, sha, D):
    """Faqe e ndërruar: serveri kthen të njëjtin skedar për çdo ?parametër (msh.rks-gov.net, 24.12.2026). Kopja do të kishte titull të gabuar."""
    a = urlparse(url)
    if not a.query: return None
    for u, v in D.items():
        b = urlparse(u)
        if u != url and v.get("sha256") == sha and b.query and b.query != a.query and (b.netloc.lower(), b.path) == (a.netloc.lower(), a.path): return u
    return None


KOPJET_IA = {}  # url -> info e kopjes, kur dokumenti erdhi nga Internet Archive
# Kufiri i kohës për rrugën rezervë në një ekzekutim: workflow-i ka afat 90 min dhe nuk guxon ta humbë punën e bërë.
KOHA_IA = {"perdorur": 0.0, "kufiri": float(os.environ.get("ARKIVO_KOHA_IA", "1200"))}


def merr(url, kufi):
    import requests
    s = requests.Session()
    s.headers["User-Agent"] = "Mozilla/5.0 (compatible; MonitoriPlanitArkivi/1.0)"
    gabim, gabim_rrjeti = "", False
    for prov in range(3):
        try:
            r = s.get(url, timeout=(15, 90), stream=True, allow_redirects=True)
            if r.status_code != 200:
                return None, "HTTP %d" % r.status_code
            gj = int(r.headers.get("Content-Length") or 0)
            if gj > kufi:
                return None, "tepër i madh (%d MB)" % (gj // 1048576)
            buf = bytearray()
            for ch in r.iter_content(262144):
                buf += ch
                if len(buf) > kufi:
                    return None, "tepër i madh (>%d MB)" % (kufi // 1048576)
            return bytes(buf), ""
        except Exception as e:
            gabim = type(e).__name__ + ": " + str(e)[:120]
            gabim_rrjeti = eshte_gabim_rrjeti(e)
            time.sleep(2 * (prov + 1))
    # Faqja zyrtare nuk u arrit (p.sh. rks-gov.net refuzon serverët e GitHub-it): provo kopjen e Internet Archive.
    # Për një dokument (PDF/Word) kopja është i njëjti skedar, prandaj mosha e kopjes nuk e kufizon.
    if gabim_rrjeti and KOHA_IA["perdorur"] < KOHA_IA["kufiri"]:
        t0 = time.time()
        try:
            trup, info = kopja_ia(url, max_dite=36500, timeout=60)
            if len(trup) > kufi:
                return None, "tepër i madh (>%d MB)" % (kufi // 1048576)
            KOPJET_IA[url] = info
            return trup, ""
        except Exception as e2:
            gabim += " | Internet Archive: " + str(e2)[:100]
        finally:
            KOHA_IA["perdorur"] += time.time() - t0
    elif gabim_rrjeti:
        gabim += " | Internet Archive: u kalua (kufiri i kohës për këtë ekzekutim)"
    return None, gabim


def ruaj_ia(url):
    import urllib.request
    rq = urllib.request.Request("https://web.archive.org/save/" + url, headers={"User-Agent": "PasqyraEKosovesArkivi/1.0"})
    urllib.request.urlopen(rq, timeout=90).read(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--arkivi", default="arkivi/dokumentet")
    ap.add_argument("--rikontrollo", action="store_true", help="shkarko edhe të ruajturit për të gjetur ndryshime")
    ap.add_argument("--max-run", type=int, default=MAX_RUN)
    ap.add_argument("--max-arkivi", type=int, default=MAX_ARKIVI)
    a = ap.parse_args()
    os.makedirs(a.arkivi, exist_ok=True)
    ix_shteg = os.path.join(a.arkivi, "indeksi.json")
    ix = json.load(open(ix_shteg, encoding="utf8")) if os.path.exists(ix_shteg) else {"pershkrim": "", "dokumentet": {}}
    ix["pershkrim"] = ("Kopje e dokumenteve publike të përmendura në platformë, me datën e marrjes dhe SHA-256. "
                       "Nuk mbishkruhen; ndryshimet e burimit ruhen si version i ri.")
    D = ix["dokumentet"]
    urls = gjej_urlt(a.data)
    perjashtuar, lejuar = lista_private(a.data)
    hiq_privatet(D, a.arkivi, perjashtuar)
    shkarkuar = 0
    gjithsej = sum(v.get("bajte", 0) for v in D.values() if v.get("statusi") == "ruajtur")
    stat = {"ri": 0, "ekzistues": 0, "dështuar": 0, "ndryshuar": 0}
    for x in urls:
        u = x["url"]
        rec = D.get(u)
        if u in perjashtuar: continue
        if not (rec and rec.get("statusi") == "ruajtur") and u not in lejuar and PRIVAT_RE.search(unquote(u.rsplit("/", 1)[-1]) + " | " + x["titulli"]):
            D[u] = {"statusi": "pret shikim", "arsyeja": "mund të ketë emra banorësh", "grupi": x["grupi"], "titulli": x["titulli"]}
            continue
        if rec and rec.get("statusi") == "ruajtur" and not a.rikontrollo:
            stat["ekzistues"] += 1
            continue
        if rec and rec.get("statusi") in ("tepër i madh", "jo-dokument") and not a.rikontrollo:
            continue
        if rec and rec.get("statusi") == "pret hapësirë" and gjithsej + rec.get("bajte", 0) > a.max_arkivi:
            continue
        if shkarkuar >= a.max_run:
            break
        lloji = lloji_nga(u)
        trup, gabim = merr(u, MAX_FILE)
        if trup is None:
            D[u] = {"statusi": "tepër i madh" if gabim.startswith("tepër") else "dështuar", "gabimi": gabim,
                    "provuar": sot(), "grupi": x["grupi"], "titulli": x["titulli"]}
            stat["dështuar"] += 1
            continue
        if not any(trup.startswith(m) for m in MAGIC.get(lloji, [b"%PDF"])):
            D[u] = {"statusi": "jo-dokument", "gabimi": "përgjigja nuk është skedar %s (ndoshta faqe HTML)" % lloji,
                    "provuar": sot(), "grupi": x["grupi"], "titulli": x["titulli"]}
            stat["dështuar"] += 1
            continue
        sha = hashlib.sha256(trup).hexdigest()
        if rec and rec.get("sha256") == sha and rec.get("statusi") == "ruajtur":
            rec["kontrolluar"] = sot()
            stat["ekzistues"] += 1
            continue
        tjetri = i_njejti_per_adresa_te_ndryshme(u, sha, D)
        if tjetri:
            for q in (u, tjetri):
                v = D.get(q) or {}
                for k in ("skedari", "teksti"):
                    if v.get(k) and os.path.exists(os.path.join(a.arkivi, v[k])): os.remove(os.path.join(a.arkivi, v[k]))
                D[q] = {"statusi": "jo-dokument", "gabimi": "serveri kthen të njëjtin skedar për adresa të ndryshme", "sha256": sha,
                        "provuar": sot(), "grupi": v.get("grupi", x["grupi"]), "titulli": v.get("titulli", x["titulli"])}
            stat["dështuar"] += 1
            continue
        if gjithsej + len(trup) > a.max_arkivi:
            # Nuk ruhet te ne, por kërkohet kopje te Internet Archive, që dokumenti të mos humbet nëse burimi e heq.
            D[u] = {"statusi": "pret hapësirë", "bajte": len(trup), "sha256": sha, "provuar": sot(), "grupi": x["grupi"], "titulli": x["titulli"]}
            try: ruaj_ia(u)
            except Exception as e: D[u]["kopja_ia"] = "dështoi: " + type(e).__name__
            continue
        gjithsej += len(trup)
        rel = emri(u, lloji)
        if rec and rec.get("skedari"):
            rel = rel.rsplit(".", 1)[0] + "--" + sot() + "." + lloji
            stat["ndryshuar"] += 1
        shteg = os.path.join(a.arkivi, rel)
        os.makedirs(os.path.dirname(shteg), exist_ok=True)
        with open(shteg, "wb") as f:
            f.write(trup)
        shkarkuar += len(trup)
        tx = tekst_pdf(shteg) if lloji == "pdf" else tekst_ooxml(shteg, lloji)
        txs = ""
        if u not in lejuar and PRIVAT_TEKST.search(re.sub(r"\s+", " ", tx)):
            os.remove(shteg)
            D[u] = {"statusi": "pret shikim", "arsyeja": "përmbajtja ka të dhëna personale", "grupi": x["grupi"], "titulli": x["titulli"]}
            gjithsej -= len(trup)
            continue
        if tx.strip():
            txs = rel.rsplit(".", 1)[0] + ".txt"
            open(os.path.join(a.arkivi, txs), "w", encoding="utf8").write(tx)
        versione = (rec or {}).get("versione", [])
        if rec and rec.get("skedari"):
            versione = versione + [{"skedari": rec["skedari"], "sha256": rec["sha256"], "arkivuar": rec["arkivuar"]}]
        D[u] = {"statusi": "ruajtur", "skedari": rel, "teksti": txs, "bajte": len(trup), "sha256": sha, "arkivuar": sot(),
                "kontrolluar": sot(), "grupi": x["grupi"], "titulli": x["titulli"], "lloji": lloji,
                "tekst_i_lexueshem": bool(txs), "versione": versione}
        if u in KOPJET_IA:
            D[u]["marre_nga"] = KOPJET_IA[u]  # faqja zyrtare nuk u arrit; skedari erdhi nga Internet Archive
        stat["ri"] += 1
    # plotëso tekstin që mungon për skedarët e ruajtur (p.sh. kur pdftotext nuk ishte i instaluar)
    for v in D.values():
        if v.get("statusi") == "ruajtur" and not v.get("tekst_i_lexueshem") and v.get("skedari"):
            shteg = os.path.join(a.arkivi, v["skedari"])
            if not os.path.exists(shteg):
                continue
            tx = tekst_pdf(shteg) if v.get("lloji") == "pdf" else tekst_ooxml(shteg, v.get("lloji", ""))
            if len(tx.strip()) > 200:
                txs = v["skedari"].rsplit(".", 1)[0] + ".txt"
                open(os.path.join(a.arkivi, txs), "w", encoding="utf8").write(tx)
                v["teksti"], v["tekst_i_lexueshem"] = txs, True
    # Gjurmët e dështimeve për URL që nuk përmenden më askund (nuk u ruajt asgjë) pastrohen: s'janë më problem i platformës.
    aktive = {x["url"] for x in urls}
    for u in [u for u, v in D.items() if v.get("statusi") == "dështuar" and u not in aktive]:
        del D[u]
    ix["azhurnuar"] = sot()
    ix["permbledhje"] = {k: sum(1 for v in D.values() if v.get("statusi") == k) for k in ("ruajtur", "dështuar", "tepër i madh", "jo-dokument", "pret hapësirë", "privat", "pret shikim")}
    ix["permbledhje"]["bajte"], ix["permbledhje"]["kufiri"] = gjithsej, a.max_arkivi
    ix["permbledhje"]["total_urla"] = len(urls)
    json.dump(ix, open(ix_shteg, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("Arkivi:", stat, ix["permbledhje"], "MB shkarkuar:", shkarkuar // 1048576)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # nuk dështon kurrë
        print("Arkivi: gabim i papritur, ndërpritet pa dështim:", type(e).__name__, e)
        sys.exit(0)
