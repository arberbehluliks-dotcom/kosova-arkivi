"""Prova pa rrjet: kontrollon logjikën e nxjerrjes, krahasimit dhe shtimit vetëm-shtim."""
import json, os, re, shutil, tempfile, motor

TEKST = "Inflacioni mesatar në tremujorin e dytë arriti 6,8 % ndërsa kreditë u rritën 12,5 %."

def test_nxjerrja():
    r = {"regex": r"inflacion\w*[^.]{0,120}?(\d+[.,]\d)\s*%"}
    assert motor.nxirr(TEKST, r) == 6.8
    assert motor.nxirr("asgjë këtu", r) is None

def test_krahasimi():
    obs = [{"id": "a__00", "s": "a", "p": "T2", "v": 6.0, "collected": "2026-11-01", "seq": 1}]
    assert motor.krahaso(obs, "a", "T2", 6.0, "2026-11-24") is None
    n = motor.krahaso(obs, "a", "T2", 6.5, "2026-11-24")
    assert n["seq"] == 2 and n["shqyrtim"] is False
    assert motor.krahaso(obs, "a", "T2", 9.9, "2026-11-24")["shqyrtim"] is True
    assert motor.krahaso(obs, "a", "T3", 7.0, "2026-11-24")["lloji"] == "periudhë e re"

def test_vetem_shtim():
    d = tempfile.mkdtemp()
    json.dump([], open(f"{d}/series.json", "w"))   # apliko() lexon series.json
    obs = [{"id": "a__00", "s": "a", "p": "T2", "v": 6.0, "collected": "2026-11-01", "seq": 1}]
    nd = [{"lloji": "x", "seri": "a", "periudha": "T2", "e_vjetra": 6.0, "e_reja": 6.5, "data": "2026-11-24", "seq": 2, "shqyrtim": False,
           "burimi": "u", "burimi_emri": "B", "metodologjia": "m", "publikuar": None, "hash": "0" * 64},
          {"lloji": "x", "seri": "a", "periudha": "T3", "e_vjetra": None, "e_reja": 99.0, "data": "2026-11-24", "seq": 1, "shqyrtim": True,
           "burimi": "u", "burimi_emri": "B", "metodologjia": "m", "publikuar": None, "hash": "0" * 64}]
    motor.apliko(d, obs, nd, "2026-11-24")
    saved = json.load(open(f"{d}/observations.json"))
    assert len(saved) == 2 and saved[0]["v"] == 6.0 and saved[1]["v"] == 6.5   # e vjetra mbetet
    assert len(json.load(open(f"{d}/pending.json"))) == 1                       # e madhja pret miratim
    shutil.rmtree(d)

def test_rregullat_aktive_kundrejt_tekstit_real():
    """Çdo rregull aktiv duhet të gjejë vlerën te teksti real i ruajtur dhe ajo të përputhet me arkivin."""
    p = "../debug/bqk-vte.txt"
    if not os.path.exists(p): return
    t = open(p, encoding="utf-8").read()
    obs = json.load(open("../data/observations.json", encoding="utf-8"))
    for b in json.load(open("burimet.json", encoding="utf-8")):
        if b["id"] != "bqk-vte": continue
        for r in b["nxjerrjet"]:
            if not r.get("aktiv"): continue
            v = motor.nxirr(t, r)
            ekz = [o for o in obs if o["s"] == r["seri"] and o["p"] == r["periudha"]]
            assert v is not None, (r["seri"], r["periudha"])
            assert ekz and max(ekz, key=lambda o: (o["collected"], o["seq"]))["v"] == v, (r["seri"], r["periudha"], v)

def test_zbulimi():
    b = {"id": "x", "zbulo": {"model": "https://s/{vit_ngarkimi}/{muaj:02d}/V_TM{q}_{vit}.pdf", "q": 4, "vit": 2026}}
    r = motor.zbulo(b, "2027-01-15", head=lambda u: 200 if u.endswith("2027/02/V_TM1_2027.pdf") else 404)
    assert r == [{"burimi": "x", "tremujori": "TM1 2027", "url": "https://s/2027/02/V_TM1_2027.pdf"}], r
    assert motor.zbulo(b, "2027-01-15", head=lambda u: 404) == []

def test_institucionet_nderkombetare():
    import nderkombetare as nk, datetime
    y = str(datetime.date.today().year)
    assert nk.lexo_imf({"values": {"X": {"UVK": {y: 3.52, "1999": 1}}}}, "X") == {y: 3.5}
    es = {"id": ["geo", "time"], "size": [1, 2], "dimension": {"time": {"category": {"index": {"2026-09": 0, "2026-10": 1}}}}, "value": {"0": 3.8, "1": 4.0}}
    assert nk.lexo_es(es) == {"2026-09": 3.8, "2026-10": 4.0}
    try: nk.lexo_es({**es, "size": [2, 2]}); assert False
    except ValueError: pass
    s = {"a": {"emri": "E", "institucioni": "I", "vlerat": {"2026": 3.5}}}
    assert nk.te_reja(s, {"a": {"vlerat": {"2026": 3.5}}}) == [] and nk.te_reja(s, {"a": {"vlerat": {"2026": 3.3}}})[0][2] == {"2026": 3.5}

def test_parashikimet_ne_faqe_perputhen_me_fmn():
    """Rregull i pronarit 25.12.2026: parashikimet në faqe janë ato të botimit të fundit të FMN-së që kemi shqyrtuar."""
    import re
    q = json.load(open("../data/nderkombetare-shqyrtuar.json", encoding="utf-8")); h = open("../site/index.html", encoding="utf-8").read()
    for i, t in (("fmn-rritja", "Rritja reale e PBB-së"), ("fmn-inflacioni", "Inflacioni mesatar vjetor"), ("fmn-llogaria", "Deficiti i llogarisë korrente (% e PBB-së)"), ("fmn-bilanci", "Deficiti i përgjithshëm (% e PBB-së)")):
        r = re.search(r't: "' + re.escape(t) + r'", u: "%", d: \[\[.*', h).group(0); v = float(re.search(r'\["2026 \(parashikim\)", ([\d.]+)', r).group(1))
        assert v == abs(q[i]["vlerat"]["2026"]), (t, v, q[i]["vlerat"])

def _rrenja():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def test_numrat_e_komunave_perputhen_me_te_dhenat():
    """Çdo numër i shkruar dorazi në faqe duhet të përputhet me të dhënat. Gabim = dështim i ndërtimit."""
    import re
    R = _rrenja()
    s = open(os.path.join(R, "site", "index.html"), encoding="utf8").read()
    d = json.load(open(os.path.join(R, "data", "komunat-dokumentet.json"), encoding="utf8"))
    K = d["komunat"]
    assert len(K) == 38, "Duhen 38 komuna në dosjen e dokumenteve"
    P = d["permbledhje"]
    for w in ("plani", "raporti", "pzhk"):
        for l in ("dok", "faqe", "pjes", "fin", "-"):
            real = sum(1 for k in K if (k.get(w) or {"lloji": "-"})["lloji"] == l)
            assert P.get(w + "_" + l) == real, "permbledhje e vjetëruar: %s_%s %s != %s" % (w, l, P.get(w + "_" + l), real)
    m = re.search(r"var KOM = \[(.*?)\n\];", s, re.S)
    rows = re.findall(r'\[\s*"([^"]+)"\s*,\s*([^,]+),\s*([^,]+),\s*([^,\]]+)', m.group(1))
    assert len(rows) == 38, "KOM duhet të ketë 38 rreshta"
    grant = sum(1 for r in rows if r[3].strip() in ("true", "1"))
    for n in re.findall(r"Vetëm (\d+) nga 38 komunat i plotësuan", s):
        assert int(n) == grant, "Granti i performancës: teksti thotë %s, të dhënat %s" % (n, grant)
    assert re.search(r'(\d+) nga 38</span></summary><div class="body">\s*<p class="lead">Vetëm', s).group(1) == str(grant)
    meas = len(set(re.findall(r'\{ n: "([^"]+)", t: ', s)))
    for n in re.findall(r"Vetëm (\d+) nga 38 komunat kanë të dhëna të tilla", s):
        assert int(n) == meas, "Matjet: teksti thotë %s, të dhënat %s" % (n, meas)


def test_pyetesori_pa_formulime_te_gabuara():
    """Pyetësori «Prioritetet e mia»: formulime të korrigjuara gjuhësore (17.12.2026), pa përgjigje të gjinisë mashkullore."""
    import re
    s = open(os.path.join(_rrenja(), "site", "index.html"), encoding="utf-8").read()
    b = re.search(r"var PRIO = (\[\[.*?\]\]\]);", s, re.S).group(1)
    for e in ("sa nerva", "vihet në vend", "do ta marrë ndihmën", "Jam i sigurt", "jam i qetë", "Po, zakonisht", "Në treg:"):
        assert e not in b, "Formulim i vjetër në pyetësor: " + e


def test_rezerva_internet_archive():
    """Kur faqja zyrtare refuzon lidhjen: kopja e Internet Archive, e shënuar; 404 nuk zëvendësohet; kopja e vjetër refuzohet."""
    import urllib.error
    from datetime import date
    from rezerva import merr_me_rezerve, kopja_ia
    sot = date(2026, 12, 17)
    def hap(url, timeout):
        if "/save/" in url: return b"", url
        return b"PERMBAJTJA", "https://web.archive.org/web/20261215093000id_/https://kryeministri.rks-gov.net/dokumente/"
    def refuzon(u): raise ConnectionRefusedError("[Errno 111] Connection refused")
    trup, info = merr_me_rezerve("https://kryeministri.rks-gov.net/dokumente/", refuzon, hap=hap, sot=sot, ruaj=False)
    assert trup == b"PERMBAJTJA" and info["burimi"] == "internet-archive" and info["data_kopjes"] == "2026-12-15" and info["mosha_dite"] == 2
    trup, info = merr_me_rezerve("https://x.rks-gov.net/", lambda u: b"OK", hap=hap, sot=sot)
    assert info == {"burimi": "zyrtar"}
    def e404(u): raise urllib.error.HTTPError(u, 404, "Not Found", None, None)
    try: merr_me_rezerve("https://x.rks-gov.net/a.pdf", e404, hap=hap, sot=sot, ruaj=False); assert False, "404 nuk duhet të zëvendësohet"
    except urllib.error.HTTPError: pass
    vjeter = lambda url, t: (b"", url) if "/save/" in url else (b"V", "https://web.archive.org/web/20260101000000id_/https://x/")
    try: kopja_ia("https://x/", max_dite=21, hap=vjeter, sot=sot, ruaj=False); assert False, "kopja e vjetër duhet refuzuar"
    except RuntimeError as e: assert "e vjetër" in str(e)


def test_komunat_e_veprimtarive_kane_panel():
    """Çdo komunë te data/komunat-plani-veprimit.json duhet të ketë të njëjtin emër si paneli (MAPLL), përndryshe aktivitetet nuk lidhen me komunën (gabim i 18.12.2026: Kllinë/Klinë, Skenderaj/Skënderaj)."""
    import re, json
    s = open(os.path.join(_rrenja(), "site", "index.html"), encoding="utf-8").read()
    m = re.search(r"MAPLL\s*=\s*(\{.*?\});", s, re.S)
    panel = set(re.findall(r'"([^"]+)":\s*\[', m.group(1)))
    kpv = json.load(open(os.path.join(_rrenja(), "data", "komunat-plani-veprimit.json"), encoding="utf-8"))["rreshtat"]
    pa = sorted({r["k"] for r in kpv} - panel)
    assert not pa, "Komuna pa panel: " + ", ".join(pa)


def test_lexuesi_i_artikujve_te_ministrive():
    """Tri strukturat e parë më 21.12.2026: data para titullit (MASHTI), data brenda artikullit (MPB, MMPHI). Pa datë = pa hyrje."""
    import aktivitetet as A
    mash = '<div>18/12/2026</div><a href="https://m.net/news/titulli-i-pare/"><img></a><h3><a href="https://m.net/news/titulli-i-pare/">Titulli i parë i lajmit</a></h3><div>16/12/2026</div><a href="https://m.net/news/titulli-i-dyte/">Titulli i dytë i lajmit</a><a href="/news/">Të gjitha lajmet e ministrisë</a>'
    r = A.lexo_artikuj(mash.encode(), "https://m.net", r"/news/[^/?#]{8,}")
    assert [(x[0], x[2].date().isoformat()) for x in r] == [("Titulli i parë i lajmit", "2026-12-18"), ("Titulli i dytë i lajmit", "2026-12-16")], r
    mpb = '<a href="/f/57/1/A,ç">18.12.2026</a><a href="/f/57/1/A,ç">Ministri priti në takim</a><a href="/f/57/1/A,ç">Lexo më shumë</a><a href="/f/57/2/B">16.12.2026</a><a href="/f/57/2/B">Miratohet lista kombëtare</a>'
    r = A.lexo_artikuj(mpb.encode(), "https://p.net", r"/f/57/\d+/")
    assert [(x[0], x[2].day) for x in r] == [("Ministri priti në takim", 18), ("Miratohet lista kombëtare", 16)] and r[0][1].isascii(), r
    mm = '<a href="/News/NewsArticle?ArticleID=9"><img></a><a href="/News/NewsArticle?ArticleID=9">MARRËVESHJE BASHKËPUNIMI</a><p>tekst 01.09.2026</p><span>02.11.2026</span><a href="/News/NewsArticle?ArticleID=9">LEXO MË SHUMË</a><a href="/News/NewsArticle?ArticleID=7">Lajm pa asnjë datë</a>'
    r = A.lexo_artikuj(mm.encode(), "https://q.net", r"/News/NewsArticle\?ArticleID=\d+")
    assert len(r) == 1 and r[0][0] == "MARRËVESHJE BASHKËPUNIMI" and r[0][2].month == 11, r


def test_zbulimi_i_dokumenteve():
    """Merr vetëm dokumentet e reja me rëndësi: jo konkurse, jo statute të menysë, jo dokumente të njohura, jo faqe të jashtme."""
    import tempfile, json, pathlib, datetime as dt
    import zbulo_dokumente as Z
    sot = dt.date.today().isoformat(); v = sot[:4]; U = "https://k.net/wp-content/uploads/"
    faqe = {
      "https://k.net/sitemap_index.xml": f"<sitemap><loc>https://k.net/post-sitemap.xml</loc><lastmod>{sot}</lastmod></sitemap><sitemap><loc>https://k.net/author-sitemap.xml</loc></sitemap>",
      "https://k.net/post-sitemap.xml": f"<url><loc><![CDATA[https://k.net/raporti-financiar/]]></loc><lastmod><![CDATA[{sot}T10:00]]></lastmod></url><url><loc>https://k.net/konkurs-per-buxhet/</loc><lastmod>{sot}</lastmod></url><url><loc>https://k.net/raporti-i-vjeter/</loc><lastmod>2020-01-01</lastmod></url>",
      "https://k.net/raporti-financiar/": f'<h1>Raporti financiar</h1><a href="{U}{v}/12/Raporti.pdf">a</a><a href="{U}{v}/12/I-njohur.pdf">b</a><a href="{U}2019/02/Statut.pdf">c</a><a href="https://tjeter.net/wp-content/uploads/{v}/12/x.pdf">d</a>'}
    def m(u):
        if u not in faqe: raise RuntimeError(u)
        return faqe[u].encode()
    with tempfile.TemporaryDirectory() as t:
        D = pathlib.Path(t)
        (D / "arkivi-shtese.json").write_text(json.dumps({"dokumentet": [{"url": f"{U}{v}/12/I-njohur.pdf"}]}))
        (D / "burime-aktivitetet.json").write_text(json.dumps({"burimet": [{"id": "k-x", "emri": "Komuna X", "lloji": "komune", "baza": "https://k.net"}]}))
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()): Z.main(m, D); Z.main(m, D)
        r = json.loads((D / "dokumente-te-reja.json").read_text())["dokumentet"]; s = json.loads((D / "arkivi-shtese.json").read_text())["dokumentet"]
    assert [x["url"] for x in r] == [f"{U}{v}/12/Raporti.pdf"] and r[0]["lexuar"] is False and len(s) == 2, r


def test_pagesa_e_ministrise_nuk_eshte_perfundim():
    """Gabim i 21.12.2026: 28 projekte dilnin «Realizuar» vetëm sepse MZHR/MAPL kishte paguar pjesën e vet (te Rahoveci kontrata ishte 67,7%)."""
    import json
    k = json.load(open(os.path.join(_rrenja(), "data", "komunat-plani-veprimit.json"), encoding="utf-8"))["rreshtat"]
    keq = [x["k"] + ": " + x["t"] for x in k if x["rs"] == "Realizuar" and ("MZHR" in x["bl"] or "MAPL" in x["bl"])]
    assert not keq, keq[:5]


def test_levizjet_lidhen_me_objektiva_qe_ekzistojne():
    """data/levizjet.json shkruhet çdo natë pa njeri: çdo lëvizje duhet të ketë burim zyrtar dhe objektiv që gjendet te të dhënat."""
    import json, re
    d = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8"))
    kpv = {(x["k"], x["t"]) for x in d("komunat-plani-veprimit.json")["rreshtat"]}
    pk = d("aktivitetet-pkzh.json"); pk = {str(x[0]) for x in (pk if isinstance(pk, list) else list(pk.values())[0])}
    prl = {str(x["n"]) for x in d("projektligjet-2026-2028.json")}; zot = {x[0] for x in d("zotimet26.json")["rows"]}
    for x in d("levizjet.json")["levizjet"]:
        ku = x["titulli_objektivit"]
        assert re.match(r"\d{4}-\d\d-\d\d$", x["data"]) and x["cka_ndodhi"] and x["siguria"] in ("e qartë", "e mundshme"), ku
        assert re.match(r"https://([a-z0-9-]+\.)*(rks-gov\.net|mfa-ks\.net)/", x["url"]), "burim jo zyrtar: " + x["url"]
        ok = {"komune": (x["kodi"], ku) in kpv, "plan": x["kodi"] in pk, "projektligj": x["kodi"] in prl, "zotim": x["kodi"] in zot}
        assert ok.get(x["lloji"]), "objektiv i panjohur: %s %s %s" % (x["lloji"], x["kodi"], ku)
        assert len(x.get("citimi") or "") < 160, "citim i gjatë: " + ku


def test_vendimet_e_qeverise_gjenden_nga_lista():
    import zbulo_dokumente as Z
    l = "Vendim i mbledhjes së 25-të i Qeverisë\n   \n   21/12/2026 => https://kryeministri.rks-gov.net/wp-content/uploads/2026/12/V25.pdf\nLista e kandidatëve për pozitën X\n  18/12/2026 => https://kryeministri.rks-gov.net/wp-content/uploads/2026/12/L.pdf\nVendimet e mbledhjes së 2-të të Qeverisë\n 01/02/2020 => https://kryeministri.rks-gov.net/wp-content/uploads/2020/02/V2.pdf\n"
    r = Z.qeveria(l, "2026-12-01")
    assert [(x["mbledhja"], x["data"]) for x in r] == [(25, "2026-12-21")], r


def test_px_dy_dimensione_kohe():
    import motor
    d = lambda l: {"category": {"index": {k: i for i, k in enumerate(l)}, "label": l}}
    tab = {"te_dhenat": {"id": ["V", "Y", "P"], "dimension": {"V": d({"0": "Indeksi", "2": "Vjetor"}), "Y": d({"0": "2026", "1": "2024"}), "P": d({"0": "Mesatarja vjetore", "1": "TM3"})}, "value": [None, 160.7, 9, 151.5, None, 6.1, 9, 3.6]}}
    r = motor.px_vlera(tab, {"2": {"seri": "cci-2", "nga": 2025}}, "V")
    assert r == [("cci-2", "T3 2026", 6.1)], r

def test_shifrat_e_faqes_ndjekin_muajin():
    import shifrat_e_faqes as f
    o = lambda p, v: {"s": "cpi", "p": p, "v": v, "f": 0, "collected": "2026-12-20", "seq": 1, "src": []}
    D = {"tiles": [{"s": "cpi", "ik": "price", "title": "Inflacioni, tetor", "p": "2026-10", "v": 7.1}], "news": [], "x": {}}
    t = f.ndreq(D, [o("2025-11", 5.3), o("2026-10", 7.1), o("2026-11", 5.9)], [{"id": "cpi", "t": "I", "unit": "%"}])["tiles"][0]
    assert (t["title"], t["v"], t["prev"]["p"]) == ("Inflacioni, nëntor", 5.9, "2025-11"), t

def test_buxheti_i_komunave_mbyllet():
    """Shumat e Tabelës 4.1 të Ligjit 10/L-001: çdo komunë mbyllet sipas kategorive, burimeve dhe sektorëve; gjithsej = ligji (pa bilancin 181,295 €)."""
    import json, pathlib
    d = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data" / "komunat-buxheti-2026.json").read_text(encoding="utf-8")); K = d["komunat"]
    assert len(K) == 38
    for n, b in K.items():
        assert abs(sum(b["k"]) - b["t"]) <= 2 and abs(sum(b["s"]) - b["t"]) <= 4 and abs(b["g"] + b["v"] - b["t"]) <= 46902, n
    assert abs(sum(b["t"] + b.get("kl", 0) for b in K.values()) + 181295 - d["gjithsej"]) <= 5
    assert sum(b["p"] for b in K.values()) == 1602515
    assert abs(sum(b["y27"]["t"] for b in K.values()) - d["gjithsej27"]) <= 5 and sum(b["y27"]["st"] for b in K.values()) == 45955
    for n, b in K.items(): assert abs(sum(b["y27"]["k"]) - b["y27"]["t"]) <= 2, n
    for n, b in K.items():   # shpenzimi 2026: brenda kufijve të arsyeshëm dhe investimet brenda totalit
        h = b.get("sh")
        if not h: continue
        assert 1 <= h["m"] <= 12 and (h["t"] is None or .2 * h["m"] / 12 < h["t"] / b["t"] < 1.25) and (h["k"] or 0) >= 0 and (h["t"] is None or (h["k"] or 0) < h["t"]) and (h.get("gj") or 0) <= (h["k"] or 0) + .01, n

def test_performanca_2025_perputhet_me_raportin():
    """16 fusha, 38 komuna: mesatarja e vlerave të nxjerra nga grafikët = mesatarja e botuar nga MAPL (vlera që mungon llogaritet 0, si në raport)."""
    import json, pathlib
    d = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data" / "komunat-performanca-2025.json").read_text(encoding="utf-8")); K = d["komunat"]
    assert len(K) == 38 and len(d["mesatarja"]) == 16
    for f, m in d["mesatarja"].items(): assert abs(sum(v.get(f, 0) for v in K.values()) / 38 - m) <= .015, f
    assert [(n, f) for n, v in K.items() for f in d["mesatarja"] if f not in v] == [("Leposaviq", "tra"), ("Leposaviq", "soc"), ("Leposaviq", "rru")]

def test_njoftimet_pa_perkthime():
    import aktivitetet as A
    L = [{"url": "https://k.net/sr/news/a/"}, {"url": "https://k.net/en/news/a/"}, {"url": "https://k.net/news/a/"}, {"url": "https://k.net/en/news/b/"}]
    assert [x["url"] for x in A.pa_perkthime(L)] == ["https://k.net/news/a/", "https://k.net/en/news/b/"]

def test_draftet_e_ai_mbajne_vetem_te_verifikueshmen():
    import draft_dokumente as Dr, pathlib, tempfile
    tekst = "[faqja 3]\nBuxheti për investime kapitale në vitin 2026 është 1,250,000 € sipas tabelës 4."
    kand = [{"id": "MF 1.1.1", "titulli": "Investimet kapitale", "tema": ""}]
    p = {"permbledhja": "Buxheti.", "shifrat": [
        {"vlera": "1,250,000 €", "pershkrimi": "investime", "citimi": "investime kapitale në vitin 2026 është 1,250,000 €", "faqja": 3},
        {"vlera": "9,999 €", "pershkrimi": "e shpikur", "citimi": "shuma e shpikur 9,999 €", "faqja": 3}],
        "aktivitetet": [{"id": "MF 1.1.1", "pse": "po"}, {"id": "XX 9.9.9", "pse": "jo"}]}
    v = Dr.verifiko(p, tekst, kand)
    assert [s["vlera"] for s in v["shifrat"]] == ["1,250,000 €"] and v["hequr"] == 1
    assert [a["id"] for a in v["aktivitetet"]] == ["MF 1.1.1"]
    # miratimi: vetëm kutitë e shënuara, dokumenti bëhet i lexuar
    d = pathlib.Path(tempfile.mkdtemp()); u1, u2 = "https://a.net/1.pdf", "https://a.net/2.pdf"
    Dr.shkruaj(d / "dokumente-te-reja.json", {"dokumentet": [{"url": u1, "lexuar": False}, {"url": u2, "lexuar": False}]})
    Dr.shkruaj(d / "draftet-dokumente.json", {"draftet": [dict(celesi=Dr.celesi(u), url=u, permbledhja="P.", gjendja="pret-miratimin") for u in (u1, u2)]})
    trupi = f"- [x] Mirato · `{Dr.celesi(u1)}` — A\n- [ ] Mirato · `{Dr.celesi(u2)}` — B"
    import contextlib, io; os.environ.pop("ANTHROPIC_API_KEY", None)
    with contextlib.redirect_stdout(io.StringIO()): Dr.mirato(trupi, d); k = Dr.krijo(d, d)
    r = json.loads((d / "dokumente-te-reja.json").read_text())["dokumentet"]
    assert [x["lexuar"] for x in r] == [True, False]
    assert [x["gjendja"] for x in json.loads((d / "draftet-dokumente.json").read_text())["draftet"]] == ["miratuar", "pret-miratimin"]
    assert k == 0   # pa çelës API: asnjë dështim

def test_arkivi_nuk_ruan_te_njejtin_skedar_per_adresa_te_ndryshme():
    """24.12.2026: faqja e re e MSH-së ktheu një njoftim kontrate për 7 adresa të vjetra dhe roboti i ruajti si raporte vjetore."""
    import arkivo as Ar, json, pathlib
    B = "https://m.net/Documents/DownloadDocument?fileName="; D = {B + "a.pdf": {"sha256": "1"}}
    assert Ar.i_njejti_per_adresa_te_ndryshme(B + "b.pdf", "1", D) == B + "a.pdf"
    assert not Ar.i_njejti_per_adresa_te_ndryshme(B + "b.pdf", "2", D)
    assert not Ar.i_njejti_per_adresa_te_ndryshme("https://m.net/x.pdf", "1", {"https://m.net/x.pdf?lang=en": {"sha256": "1"}})
    D = json.loads((pathlib.Path(__file__).resolve().parent.parent / "arkivi/dokumentet/indeksi.json").read_text(encoding="utf-8"))["dokumentet"]
    for u, v in D.items():
        if v.get("statusi") == "ruajtur" and v.get("sha256"): assert not Ar.i_njejti_per_adresa_te_ndryshme(u, v["sha256"], {k: w for k, w in D.items() if w.get("statusi") == "ruajtur"}), u



def test_plani_pa_dyfishe_dhe_me_ministrine_e_sakte():
    """Gabim i 24.12.2026: faqja 68 e planit mban titullin «MAPL» mbi tabelën e Mjedisit (15 aktivitete te ministria e gabuar), dhe 11 aktivitete ishin regjistruar dy herë."""
    import json, pathlib, re
    D = pathlib.Path(__file__).resolve().parent.parent / "data"; d = lambda n: json.loads((D / n).read_text(encoding="utf-8"))
    pk, k = d("aktivitetet-pkzh.json"), d("kodet-e-ndryshuara.json"); kode = [x[0] for x in pk]
    assert len(kode) == len(set(kode))
    for m in ("ministria_gabim", "dyfish", "kodi_gabim"):
        for v, r in k[m].items(): assert v not in kode and r in kode, (v, r)
    gab = [x[0] for x in pk if x[0].startswith("MINT") and x[2].startswith("DZHR")]; assert not gab, gab
    keq = [x[0] for x in pk if x[0].startswith("MAPL") and "mjedis" in x[3]]; assert not keq, keq
    fj = lambda t: {w[:5] for w in re.findall(r"\w+", t.lower()) if len(w) > 3}
    for i, x in enumerate(pk):
        for y in pk[i + 1:]:
            if x[0].split()[-1] == y[0].split()[-1]:
                a, b = fj(x[1]), fj(y[1]); assert len(a & b) < .75 * max(1, min(len(a), len(b))), ("dyfish", x[0], y[0])


def test_plani_eshte_i_plote_pa_total_te_vjeteruar():
    """Gabim i 26.12.2026: faqja thoshte «nga rreth 1,550», ndërsa lista e plotë kishte 1,581 aktivitete."""
    import json, pathlib
    R = pathlib.Path(__file__).resolve().parent.parent; d = lambda n: json.loads((R / "data" / n).read_text(encoding="utf-8"))
    kode = {x[0] for x in d("aktivitetet-pkzh.json")}; h = (R / "site" / "index.html").read_text(encoding="utf-8")
    assert "nga rreth 1,550" not in h
    mung = [x["i"] + " " + x["k"] for x in d("plani-mungon.json")["aktivitetet"] if x["i"].replace("MZHR", "DZHR") + " " + x["k"] not in kode]; assert not mung, mung


def test_njoftimet_lexohen_nga_ballina_kur_feed_i_mbyllet():
    """23.12.2026: MBPZHR dhe ME e mbyllën feed-in dhe wp-json; ballina i ka lidhjet, por karta e ka datën larg titullit."""
    import urllib.error
    from datetime import datetime, timezone, timedelta
    import aktivitetet as ak
    sot = datetime.now(timezone.utc); d1 = (sot - timedelta(days=2)).strftime("%Y-%m-%dT09:00:00+00:00")
    B = "https://x.rks-gov.net"
    faqet = {B + "/": '<a href="%s/news/miratohet-ligji-per-eficience/"><img></a><a href="/news/">Lajme</a><a href="%s/en/news/law-on-efficiency/"><img></a><a href="%s/news/njoftim-pa-date-fare/"><img></a>' % (B, B, B),
             B + "/news/miratohet-ligji-per-eficience/": '<meta property="article:published_time" content="%s"><h1>Miratohet ligji për eficiencë</h1>' % d1,
             B + "/news/njoftim-pa-date-fare/": "<h1>Njoftim pa datë fare</h1>",
             B + "/news/thirrje-per-fermeret/": '<h1>Ministria</h1><span class="elementor-icon-list-text elementor-post-info__item elementor-post-info__item--type-custom"> %s 19:17 </span><h1>Thirrje për fermerët</h1>' % (sot - timedelta(days=3)).strftime("%d/%m/%Y")}
    faqet[B + "/"] += '<a href="%s/news/thirrje-per-fermeret/"><img></a>' % B
    def merr(u):
        if u in faqet: return faqet[u].encode()
        raise urllib.error.HTTPError(u, 403, "", {}, None)
    _, it, rr = ak.burimi({"id": "x", "baza": B}, merr, merr)
    assert rr == "ballina" and [(a, b) for a, b, _ in it] == [("Miratohet ligji për eficiencë", B + "/news/miratohet-ligji-per-eficience/"), ("Thirrje për fermerët", B + "/news/thirrje-per-fermeret/")], (rr, it)


def test_vendimet_ne_faqe_jane_te_njejta_me_te_dhenat():
    """26.12.2026: mbledhja e re hyri te data/vendimet.json, por lista MATDEC në faqe mbahej veç dhe do të mbetej pas."""
    h = open(os.path.join(_rrenja(), "site", "index.html"), encoding="utf-8").read()
    blloku = h[h.index("var MATDEC = ["):]; blloku = blloku[:blloku.index("\n];")]
    ne_faqe = [(int(a), b) for a, b in re.findall(r'\{ n: (\d+), d: "([\d.]+)"', blloku)]
    te_dhenat = [(r[0], r[1]) for r in json.load(open(os.path.join(_rrenja(), "data", "vendimet.json"), encoding="utf-8"))["rows"]]
    assert ne_faqe == te_dhenat, (ne_faqe[:3], te_dhenat[:3])


def test_buxheti_i_ministrive_mbyllet():
    """26.12.2026: çdo ministri = shuma e kategorive + klauzola e investimeve; asnjë nuk e kalon totalin e ligjit."""
    b = json.load(open(os.path.join(_rrenja(), "data", "ministrite-buxheti-2026.json"), encoding="utf-8"))
    assert len(b["min"]) == 16
    for k, r in b["min"].items(): assert abs(sum(r["k"]) + r["kl"] - r["t"]) <= 2, (k, r)
    kb = json.load(open(os.path.join(_rrenja(), "data", "komunat-buxheti-2026.json"), encoding="utf-8"))["gjithsej"]
    assert abs(b["gjithsej"] + kb + b["interesi"] - b["shteti"]) <= 5
    assert sum(r["t"] for r in b["min"].values()) + sum(v[1] for v in b["vec"].values()) < b["gjithsej"] == 3024702043


def test_dokumentet_me_emra_banoresh_nuk_ruhen():
    """26.12.2026: roboti ruajti raporte takimesh me emra banorësh dhe lista nënshkrimesh në depon publike."""
    import arkivo as Ar, tempfile
    for t in ("Raport-takimi-i-dyte-publik-i-kryetarit.pdf", "Procesverbal-ne-degjimin-publik.docx", "Ekstrakti-dhe-Lista-e-pjesemarresve.pdf", "raporti i vleresimit te demeve.pdf"):
        assert Ar.PRIVAT_RE.search(t), t
    for t in ("Raporti-financiar-janar-dhjetor-2025.pdf", "Raporti-i-degjimeve-buxhetore-2026.pdf", "Plani-i-punes-2027.pdf"): assert not Ar.PRIVAT_RE.search(t), t
    r = _rrenja(); pj, _ = Ar.lista_private(os.path.join(r, "data")); D = json.load(open(os.path.join(r, "arkivi/dokumentet/indeksi.json"), encoding="utf-8"))["dokumentet"]
    assert len(pj) >= 9
    for x in ("Z. X, i lindur më 24 janar", "data e vdekjes 8 korrik", "ndaj të njëjtit është ngritur aktakuzë"): assert Ar.PRIVAT_TEKST.search(x), x
    for x in ("aktakuza është ngritur nga prokurori", "fëmijë të lindur në vitin 2025"): assert not Ar.PRIVAT_TEKST.search(x), x
    for u in pj: assert D[u]["statusi"] == "privat" and not D[u].get("skedari"), u
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "a.pdf"), "w").write("x"); K = {"u": {"statusi": "ruajtur", "skedari": "a.pdf"}}
        Ar.hiq_privatet(K, d, {"u": "emra"}); assert not os.path.exists(os.path.join(d, "a.pdf")) and K["u"]["statusi"] == "privat"


def test_investimet_e_komunave_dhe_vendimet_gjyqesore():
    """26.12.2026: pjesa për vendime gjyqësore nuk e kalon kurrë shpenzimin; Malisheva mos merret nga tabela e vitit 2023 (raporti i kryetarit)."""
    lexo = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8"))
    R = lexo("komunat-kapitale-2025.json")["rreshtat"]
    for k, r in R.items():
        assert r["shpenzuar"] <= (r["buxheti_final"] or 1e12) and r["burimi"].startswith("https://"), k
        if r["buxheti_final"]: assert abs(r["shpenzuar"] / r["buxheti_final"] * 100 - r["pct"]) < 0.06, k
        assert 0 <= r.get("gjyqesore", 0) < r["shpenzuar"], k
        if r["pct_raportuar"]: assert abs(r["pct_raportuar"] - r["pct"]) <= 0.6, k
    assert R["Malishevë"]["shpenzuar"] == 6717680.34
    for k, b in lexo("komunat-buxheti-2026.json")["komunat"].items():
        h = b.get("sh") or {}
        if h.get("gj"): assert 0 < h["gj"] < (h.get("gk") or h["k"]), k
    B = lexo("komunat-buxheti-2026.json")["komunat"]   # rishikimi i pavarur 26.12.2026: Vushtrria kishte shumën e të gjitha kategorive, Deçanit i mungonte fondi 21
    assert (B["Vushtrri"]["sh"]["gj"], B["Deçan"]["sh"]["gj"], B["Lipjan"]["sh"]["gj"]) == (2843163.70, 2789179.94, 3435627.69)


def test_punesimi_sipas_komunave_mbyllet():
    """31.12.2026: regjistrimi 2024, tabelat 2 dhe 3 të ASK-së. Çdo komunë mbyllet brenda vetes dhe 38 komunat japin saktësisht totalin e Kosovës."""
    lexo = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8"))
    d = lexo("komunat-punesimi-2024.json"); K = d["komunat"]
    assert set(K) == set(lexo("komunat-buxheti-2026.json")["komunat"]) and len(K) == 38
    for n, k in list(K.items()) + [("Kosova", d["kosova"])]:
        for s in "gfm": assert k[s][0] == k[s][1] + k[s][2] + k[s][3], (n, s)
        assert k["g"] == [a + b for a, b in zip(k["f"], k["m"])], n
    for s in "gfm": assert [sum(k[s][i] for k in K.values()) for i in range(4)] == d["kosova"][s], s
    assert set(d["veri"]) <= set(K)


def test_jetesa_sipas_komunave_mbyllet():
    """31.12.2026: uji, kanalizimi, ngrohja dhe burimi i jetesës (regjistrimi 2024): çdo rresht dhe çdo kolonë mbyllet me totalin e Kosovës."""
    lexo = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8"))
    d = lexo("komunat-jetesa-2024.json"); K, z = d["komunat"], d["kosova"]
    assert set(K) == set(lexo("komunat-buxheti-2026.json")["komunat"])
    for n, k in list(K.items()) + [("Kosova", z)]:
        assert sum(k["u"]) == sum(k["k"]), n
        assert k["n"][0] == sum(k["n"][1:]) <= sum(k["u"]), n
    for f in "uknj": assert [sum(k[f][i] for k in K.values()) for i in range(len(z[f]))] == z[f], f


def test_pohimet_e_qeverise():
    """31.12.2026: çdo pohim ka dokumentin e Qeverisë dhe burimin; llogaritjet tona dalin nga seritë në depo."""
    lexo = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8"))
    d = lexo("pohimet-qeverise.json"); R = {r["id"]: r for r in d["rreshtat"]}
    for r in d["rreshtat"]:
        assert r["v"] in ("ok", "sq", "jo", "pa") and r["q"][1] in d["dok"] and r["q"][2] > 0, r["id"]
        assert (r["v"] == "pa") == (not r["b"][1]) and (r["v"] == "pa" or r["b"][2].startswith("https://")), r["id"]
    Y = {}
    for o in lexo("observations.json"):
        if o["s"] == "bpv-1": Y.setdefault(o["p"][-4:], []).append(o["v"])
    a, b = sum(Y["2019"]) / 1000, sum(Y["2025"]) / 1000   # rishikimi i pavarur: baza e Qeverisë (rreth €7 mld) është viti 2019, jo 2020
    assert (round(a, 1), round(b, 1), round((b / a - 1) * 100)) == (8.8, 13.6, 56)
    # 1 me 6,6 del për vitin 2026: pa këtë kontroll karta do të thoshte padrejtësisht «nuk përputhet»
    T = {k: sum(o["v"] for o in lexo("observations.json") if o["s"] == k and "2026-01" <= o["p"] <= "2026-11") for k in ("tj-eksport", "tj-import")}
    assert round(T["tj-import"] / T["tj-eksport"], 1) == 6.6
    assert round((9.7 + 4.5 + 4.4 + 4.9 + 4.3) / 5, 1) == 5.6 and round((4.5 + 4.4 + 4.9 + 4.3) / 4, 1) == 4.5
    assert (round((666 / 380 - 1) * 100), round((666 / 411 - 1) * 100), round((840 / 624 - 1) * 100)) == (75, 62, 35)
    assert (round(3500 / 383.5), round(4600 / 755.7), round(7000 / 942.1, 1)) == (9, 6, 7.4)


def test_asnje_funksion_i_dyfishte():
    """31.12.2026: një funksion i ri me emrin e një të vjetri (drawMig) e prishi skedën «Migrimi» pa asnjë gabim në konsolë."""
    import re, collections
    f = open(os.path.join(_rrenja(), "site", "index.html"), encoding="utf-8").read()
    d = [k for k, v in collections.Counter(re.findall(r"^function (\w+)\(", f, re.M)).items() if v > 1]
    assert not d, d


def test_pyetje_faktet():
    """1.1.2027: përgjigjet e shkurtra kanë burim për çdo shifër dhe pajtohen me seritë e faqes."""
    l = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8")); F = {r["id"]: r for r in l("pyetje-faktet.json")["rreshtat"]}; K = {s["id"]: s["d"] for s in l("krahasime.json")["seri"]}
    for r in F.values():
        re.compile(r["re"]); re.compile(r["fj"]); re.compile(r.get("kusht") or "")
        assert not r["v"] or r["b"], r["id"] + ": shifër pa burim"
        assert all(b[1].startswith("https://") for b in r["b"]), r["id"]
    assert str(round(K["cpi"]["2025"] - 100, 1)).replace(".", ",") + "%" in F["cmimet"]["h"][0]


def test_parashikimi_2027():
    """1.1.2027: parashikimet e FMN-së në faqe janë të njëjta me ato që merr roboti; buxheti 2027 mblidhet saktë."""
    l = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8")); D = l("parashikimi-2027.json"); N = l("nderkombetare.json")["serite"]; B = l("komunat-buxheti-2026.json")
    for k in ("rritja", "inflacioni", "borxhi"):
        for y, v in D[k].items(): assert N["fmn-" + k]["vlerat"].get(y, v) == v, f"FMN-ja e ndryshoi {k} {y}: përditëso data/parashikimi-2027.json"
    assert abs(sum(b["y27"]["t"] for b in B["komunat"].values()) - int(B["gjithsej27"])) <= 38  # rrumbullakimi për çdo komunë
    for n, b in B["komunat"].items():
        y = b["y27"]; assert abs(y["g"] + y["v"] + (y.get("h") or 0) - y["t"]) <= 3 and abs(sum(y["k"]) - y["t"]) <= 3, (n, y)


def test_gjinia_2025():
    """31.12.2026: rajonet japin totalin e viktimave; lindjet jashtë vendit (2013, para 2011) nuk përzihen; seritë njësoj në të dy skedarët."""
    l = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8")); D = l("gjinia-2025.json"); H = D["dhuna"]; K = {x["id"]: x["d"] for x in l("krahasime.json")["seri"]}
    assert [sum(r[i] for r in H["rajonet"]) for i in (1, 2)] == [H["viktima"]["gra"], H["viktima"]["burra"]] == [2137, 699]
    assert "2013" not in D["lindje"] and min(D["lindje"]) == "2011" and (D["lindje"]["2025"], D["vdekje"]["2025"]) == (22045, 10351)
    assert (K["lind"], K["vdek"], K["dhun"]) == (D["lindje"], D["vdekje"], H["raste"])


def test_parashikimi_dhe_veriu():
    """31.12.2026: shumat e parashikimit përputhen me tekstin e ASK-së; dallimi 1.602.515 − 1.585.566 është vetëm te katër komunat e veriut."""
    l = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8")); V = {y: sum(v) for y, v in l("parashikimi-popullsise.json")["vitet"].items()}
    assert (V["2025"], V["2060"]) == (1585689, 1009947) and list(V.values()) == sorted(V.values(), reverse=True)
    M, J = l("migrimi-2024.json")["komunat"], l("komunat-jetesa-2024.json")["komunat"]; d = {n: M[n][0] - sum(J[n]["u"]) for n in M}
    assert {n for n in d if d[n]} == {"Leposaviq", "Zubin Potok", "Zveçan", "Mitrovicë e Veriut"} and sum(d.values()) == 16949


def test_migrimi_2024():
    """31.12.2026: komunat, shtetet, arsyet dhe periudhat japin totalin e ASK-së; lëvizjet e brendshme bilancohen."""
    D = json.load(open(os.path.join(_rrenja(), "data", "migrimi-2024.json"), encoding="utf-8")); K = D["komunat"]
    assert len(K) == 38 and [sum(v[i] for v in K.values()) for i in range(5)] == [1602515, 71511, 526988 - D["pa_komune"], 226297, 226297]
    for f in ("shtetet", "arsyet"): assert sum(r[2] for r in D[f]) == D["gjithsej"] == D["burra"] + D["gra"], f
    assert sum(r[1] for r in D["periudhat"]) == D["gjithsej"]


def test_jetesa_silc_dhe_teknologjia():
    """31.12.2026: komunat japin totalin e Kosovës; pragu €100 (deri 2022) nuk përzihet me €200."""
    l = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8"))
    T = l("komunat-teknologjia-2024.json"); assert len(T["komunat"]) == 38 and T["kosova"] == [366595, 355848, 196911, 278246, 4409]
    assert [sum(v[i] for v in T["komunat"].values()) for i in range(5)] == T["kosova"] and all(max(v) == v[0] for v in T["komunat"].values())
    S = l("jetesa-silc.json"); K = {x["id"]: x["d"] for x in l("krahasime.json")["seri"]}; D = {x["id"]: x["d"] for x in S["seri"]}
    assert set(D["sh200"]) == {"2023", "2024", "2025"} and set(S["sh100"]) == {"2018", "2019", "2020", "2021", "2022"}
    assert K["silc-mish"] == D["mish"] and K["silc-ngr"] == D["ngr"]
    P = {"2018": (17.4, 26.6), "2019": (14.2, 24.8), "2020": (12.7, 16.9), "2021": (21.6, 28.3), "2022": (8.1, 20.1), "2023": (5.4, 15.3), "2024": (5.4, 17.3), "2025": (5.5, 15.8)}
    assert all(round(a + b, 1) == D["pag"][y] for y, (a, b) in P.items())


def test_be_fushat():
    """31.12.2026: numrat e fushave sipas raporteve të KE-së; 35 nga 38 (2025) është edhe pohimi i Qeverisë, i verifikuar në raport."""
    D = json.load(open(os.path.join(_rrenja(), "data", "be-fushat.json"), encoding="utf-8")); R = D["rreshtat"]
    n = {y: [sum(r[y][1] == p for r in R) for p in range(4)] for y in ("2024", "2025", "2026")}
    assert len(R) == 38 and n == {"2024": [2, 20, 12, 4], "2025": [3, 20, 14, 1], "2026": [11, 17, 9, 1]}
    assert all(r[y][0] in (1, 1.5, 2, 2.5, 3) for r in R for y in n) and len({r["n"] for r in R}) == 38


def test_joaktiviteti_perputhet_me_punesimin():
    """31.12.2026: tregues më vete me kërkesë të pronarit. Seria del nga punësimi dhe papunësia (dallim deri 0,2 pikë) dhe treguesi në kryefaqe përputhet me të."""
    S = {x["id"]: x["d"] for x in json.load(open(os.path.join(_rrenja(), "data", "krahasime.json"), encoding="utf-8"))["seri"]}
    assert set(S["joa"]) == set(S["emp"])
    for y, v in S["joa"].items(): assert abs(v - (100 - S["emp"][y] / (1 - S["une"][y] / 100))) <= .2, y
    J = json.load(open(os.path.join(_rrenja(), "data", "joaktiviteti.json"), encoding="utf-8")); A = J["arsyet"]["rreshtat"]
    assert J["seria"]["g"] == S["joa"]
    assert all(r[2] == r[3] + r[4] for r in A) and [sum(r[i] for r in A) for i in (2, 3, 4)] == [548896, 200605, 348291]
    assert sum(r[5] for r in A) == 165364   # mosha 15–24
    f = open(os.path.join(_rrenja(), "site", "index.html"), encoding="utf-8").read()
    l = next(x for x in f.split("\n") if 'q: "As punojnë, as kërkojnë punë"' in x)
    assert all('["%s", %s]' % (y, v) in l for y, v in S["joa"].items())


def test_shumat_e_kartave_perputhen_me_planin():
    """26.12.2026: 14 karta thoshin «€0» kur plani parasheh €1,500–€4,500, 23 thoshin «€0» aty ku plani e ka qelizën bosh, dhe shumat e vogla ishin rrumbullakuar deri në dyfish (€5,000 si «€0.01 mln»)."""
    lexo = lambda f: json.load(open(os.path.join(_rrenja(), "data", f), encoding="utf-8"))
    B = lexo("buxheti-plani.json")["shumat"]; gab = []
    for r in lexo("aktivitetet-pkzh.json"):
        m = re.search(r"€\s?([\d.,]+)\s*(mln|mld)?", r[2])
        v = float(m.group(1).replace(",", "")) * {"mln": 1e6, "mld": 1e9}.get(m.group(2), 1) if m else None
        if m and m.group(2) == "mln" and v < 1e6: gab.append((r[0], "nën një milion shkruhet i plotë: " + r[2]))
        if r[0] not in B: continue
        p = B[r[0]][0]
        if (p is None) != (v is None) or (p is not None and abs(v - p) > 0.02 * p): gab.append((r[0], r[2], p))
    assert not gab, gab[:10]
    assert len(B) >= 1500


def test_afatet_e_planit_sipas_titujve_te_ministrise():
    """Gabim i 24.12.2026: kolona fikse e tremujorëve jepte te MPB-ja afate një tremujor më vonë se plani."""
    import shutil, afatet_planit as a
    if not shutil.which("pdftotext"): return
    m = {k: (x, y) for _, k, x, y, _ in a.afatet(42, 42)}
    assert m["2.3.3"] == ("2021T4", "2021T4") and m["2.4.1"][1] == "2022T2" and m["2.4.5"] == ("2022T1", "2022T4"), m
    m = {k: (x, y) for _, k, x, y, _ in a.afatet(88, 88)}
    assert m, "faqja 88 (MINT) pa afate"
    try: import pdfplumber
    except ImportError: return
    m = {k: (x, y, n) for _, k, x, y, n in a.afatet(4, 4)}
    assert m["2.3.7"] == ("2021T4", "2023T4", 3) and m["2.3.6"][2] == 3, m  # shenjat e ZKM 2.3.7 i shkonin rreshtit sipër


def test_data_sipas_ores_se_kosoves():
    # 25.12.2026: porta në GitHub (UTC) ra pas mesnate, sepse e quante «të ardhme» datën e sotme të Kosovës.
    from datetime import datetime, timezone
    import kontrollo_te_dhenat as k
    assert k.sot_kosove(datetime(2026, 12, 24, 23, 27, tzinfo=timezone.utc)) == "2026-12-25"
    assert k.sot_kosove(datetime(2026, 12, 24, 22, 30, tzinfo=timezone.utc)) == "2026-12-24"

def test_projektligjet_jane_te_plota_dhe_nga_botimi_i_fundit():
    """25.12.2026: faqja mbante botimin e shkurtit (174), kur Qeveria kishte miratuar të riun më 6 tetor (200)."""
    import json
    L = json.load(open(os.path.join(_rrenja(), "data", "projektligjet-2026-2028.json"), encoding="utf-8"))
    assert [x["n"] for x in L] == list(range(1, len(L) + 1)) and len(L) >= 200
    for x in L: assert (x["d"] or x.get("st")) and x["t"].startswith("Projekt") and "Nacrt" not in x["t"], x
    h = open(os.path.join(_rrenja(), "site", "index.html"), encoding="utf-8").read()
    assert 'n: "%d", l: "projektligje' % len(L) in h, "numri i projektligjeve te faqja nuk përputhet me të dhënat"
    lev = {str(x["n"]): x["t"] for x in L}
    for x in json.load(open(os.path.join(_rrenja(), "data", "levizjet.json"), encoding="utf-8"))["levizjet"]:
        if x["lloji"] == "projektligj": assert lev[x["kodi"]] == x["titulli_objektivit"], x["kodi"]


def test_ligjet_2026():
    """26.12.2026: «Lista e ligjeve në fuqi» i lë jashtë ligjet ndryshuese; numërimi bëhet sipas numrave të Gazetës."""
    L = json.load(open(os.path.join(_rrenja(), "data", "ligjet-2026.json"), encoding="utf-8"))
    R = L["rreshtat"]
    kodet = [r[0] for r in R]
    assert len(kodet) == len(set(kodet)) == 56
    assert {r[1] for r in R} == set(range(1, 21)) == {int(k) for k in L["gz"]}, "çdo numër i Gazetës ka së paku një ligj"
    assert all(r[2] in L["llojet"] and r[3] for r in R)
    assert {"10/L-025", "11/L-013", "11/L-017", "08/L-291"} <= set(kodet)
    lloj = lambda x: sum(r[2] in x for r in R)
    assert (lloj("vnb"), lloj("k"), lloj("e"), lloj("rdt")) == (18, 13, 8, 17)
    assert len(L["viti2025"]) == 2


def test_asnje_prove_pas_nisjes():
    """26.12.2026: një provë e shkruar pas bllokut __main__ nuk ekzekutohej kurrë, pa asnjë paralajmërim."""
    t = open(os.path.join(_rrenja(), "motor", "test_motor.py"), encoding="utf-8").read()
    assert "\ndef test_" not in t[t.rindex("\nif __name__"):]


def test_krahasimet_ne_faqe_si_te_dhenat():
    """31.12.2026: data/krahasime.json kishte vitin 2025, por kopja brenda faqes ndalej te 2024."""
    f = open(os.path.join(_rrenja(), "site", "index.html"), encoding="utf-8").read()
    i = f.index("var KRAH = ") + 11
    assert json.loads(f[i:f.index("\n", i)].rstrip().rstrip(";")) == json.load(open(os.path.join(_rrenja(), "data", "krahasime.json"), encoding="utf-8"))


def test_arkivi_ruhet_para_kopjeve():
    """31.12.2026: ruajtja ishte hapi i fundit; me shumë dokumente kufiri i kohës mund ta ndalte para saj."""
    t = open(os.path.join(_rrenja(), ".github", "workflows", "arkivo.yml"), encoding="utf-8").read()
    assert t.index("name: Ruaj në depo") < t.index("name: Kopje publike")


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"): f(); print("OK", n)
