"""Prova pa rrjet: kontrollon logjikën e nxjerrjes, krahasimit dhe shtimit vetëm-shtim."""
import json, os, shutil, tempfile, motor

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


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"): f(); print("OK", n)
