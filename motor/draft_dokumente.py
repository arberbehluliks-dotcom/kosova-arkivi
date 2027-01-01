#!/usr/bin/env python3
"""Drafti me AI për dokumentet e reja: AI lexon, pronari miraton.

Rruga:
  krijo   — për çdo dokument të palexuar (data/dokumente-te-reja.json, "lexuar": false) që ka tekst në arkiv,
            AI përgatit: përmbledhjen, shifrat (me citimin e saktë dhe faqen) dhe aktivitetet e planit me të cilat lidhet.
            Ruhet te data/draftet-dokumente.json me "gjendja": "pret-miratimin" dhe shkruhet trupi i njoftimit (issue).
  mirato  — lexon trupin e njoftimit pasi pronari i shënon kutitë; draftet e shënuara bëhen "miratuar"
            dhe dokumenti shënohet "lexuar": true me shënimin e draftit.

Rregullat (parimi i platformës: fshih, mos hamendëso):
  - Një shifër mbahet vetëm nëse citimi i saj gjendet fjalë për fjalë në tekstin e dokumentit dhe e përmban vlerën.
  - Një aktivitet mbahet vetëm nëse është në listën e kandidatëve që i jepet AI-së (ID ekzistuese).
  - Ky skript NUK prek statuset e realizimit dhe NUK publikon shifra në faqe: shifrat e miratuara presin futjen në seancë.
  - Pa ANTHROPIC_API_KEY del me kod 0 dhe një shënim (asnjë dështim i workflow-t).
Vetëm bibliotekë standarde."""
import hashlib, json, os, re, sys, urllib.request, urllib.error
from datetime import date
from pathlib import Path

R = Path(__file__).resolve().parent.parent
MODELI = os.environ.get("AI_MODEL", "claude-haiku-5-5")
MAKS_DOK = int(os.environ.get("DRAFT_MAKS", "10"))      # dokumente për ekzekutim
MAKS_SHKRONJA = 60000                                     # ~ nën 100 mijë tokena: çmimi më i ulët i Haiku
MAKS_KANDIDATE = 40
SHENJA = "Mirato"
VIJA = re.compile(r"^- \[([ xX])\] " + SHENJA + r" · `([0-9a-f]{10})`", re.M)


def lexo(p, z=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return z


def shkruaj(p, d):
    Path(p).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def celesi(url):
    return hashlib.sha1(url.encode()).hexdigest()[:10]


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip().lower()


def me_faqe(tekst):
    """PDF-të kanë \f mes faqeve: i shënojmë që AI të japë faqen e saktë. Word nuk ka faqe."""
    faqet = tekst.split("\f")
    if len(faqet) < 2:
        return tekst[:MAKS_SHKRONJA], None
    jashte, n = [], 0
    for i, f in enumerate(faqet, 1):
        pjesa = f"\n[faqja {i}]\n{f}"
        if n + len(pjesa) > MAKS_SHKRONJA:
            break
        jashte.append(pjesa); n += len(pjesa)
    return "".join(jashte), len(jashte)


# ---------- kandidatët: aktivitetet e planit që mund të lidhen me dokumentin ----------
FJALE_BOSH = set("dhe per për në nga të te së me një në ose që si i e u kjo ky ka janë është viti vitin komuna komunës".split())


def fjalet(s):
    return {w for w in re.findall(r"[a-zçë]{4,}", norm(s)) if w not in FJALE_BOSH}


def kandidatet(dok, tekst, d=None):
    D = Path(d or R / "data"); kand = []
    inst = (dok.get("institucioni") or ""); kod = (dok.get("id") or "").upper()
    if (dok.get("id") or "").startswith("k-"):
        emri = inst.replace("Komuna e ", "").replace("Komuna ", "").strip()
        for i, r in enumerate((lexo(D / "komunat-plani-veprimit.json", {}) or {}).get("rreshtat", [])):
            if norm(r.get("k")) == norm(emri):
                kand.append({"id": f"KPV-{i}", "titulli": r.get("t", ""), "tema": r.get("s", "")})
    else:
        te_gjitha = [{"id": a[0], "titulli": a[1], "tema": a[3] if len(a) > 3 else ""}
                     for a in lexo(D / "aktivitetet-pkzh.json", []) or [] if len(a) >= 2]
        kand = [k for k in te_gjitha if k["id"].startswith(kod + " ")] or te_gjitha   # pa kod në PKZH: të gjitha, sipas fjalëve
    ft = fjalet(tekst[:30000] + " " + dok.get("titulli", ""))
    kand.sort(key=lambda k: -len(fjalet(k["titulli"] + " " + k["tema"]) & ft))
    return kand[:MAKS_KANDIDATE]


# ---------- AI ----------
SISTEMI = """Je analist i planifikimit strategjik për platformën qytetare «Pasqyra e Kosovës».
Lexon një dokument zyrtar dhe kthen VETËM JSON, pa tekst tjetër, në këtë formë:
{"permbledhja": "2 fjali në shqip standarde: çka është dokumenti dhe çka përmban",
 "shifrat": [{"vlera": "p.sh. 1,250,000 €", "pershkrimi": "çka mat, shkurt", "citimi": "fjalia e saktë nga dokumenti që e përmban vlerën", "faqja": numër ose null}],
 "aktivitetet": [{"id": "ID nga lista e kandidatëve", "pse": "një fjali: si lidhet dokumenti me këtë aktivitet"}]}
Rregulla:
- Maksimum 12 shifra: buxhete, shuma, numra projektesh, përqindje realizimi, afate. Vetëm shifra që janë shkruar në dokument.
- «citimi» kopjohet fjalë për fjalë nga teksti (pa ndryshime), maksimum 30 fjalë.
- «faqja» merret nga shënjuesi [faqja N] para citimit; null nëse nuk ka shënjues.
- Aktivitete vetëm nga lista e kandidatëve, vetëm kur lidhja është e qartë. Asnjë vlerësim nëse aktiviteti është realizuar.
- Nëse nuk je i sigurt, lëre jashtë."""


def pyet_ai(tekst, dok, kand, celes_api):
    lista = "\n".join(f"{k['id']}: {k['titulli']}" for k in kand) or "(asnjë kandidat)"
    msg = (f"Institucioni: {dok.get('institucioni')}\nTitulli: {dok.get('titulli')}\n\n"
           f"KANDIDATËT:\n{lista}\n\nDOKUMENTI:\n{tekst}")
    trupi = json.dumps({"model": MODELI, "max_tokens": 2500, "temperature": 0, "system": SISTEMI,
                        "messages": [{"role": "user", "content": msg}]}).encode()
    kerk = urllib.request.Request("https://api.anthropic.com/v1/messages", data=trupi, headers={
        "x-api-key": celes_api, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    with urllib.request.urlopen(kerk, timeout=180) as r:
        p = json.loads(r.read().decode())
    t = "".join(c.get("text", "") for c in p.get("content", []) if c.get("type") == "text")
    m = re.search(r"\{.*\}", t, re.S)
    return json.loads(m.group(0)) if m else {}


def verifiko(pergjigja, tekst, kand):
    """Mban vetëm atë që mund të kontrollohet në dokument dhe në listën tonë."""
    nt = norm(tekst); ids = {k["id"]: k for k in kand}; shifrat, akt = [], []
    for s in (pergjigja.get("shifrat") or [])[:12]:
        c = norm(s.get("citimi")); shifrat_c = re.findall(r"\d", s.get("vlera") or "")
        if len(c) >= 12 and c in nt and shifrat_c and "".join(shifrat_c)[:3] in re.sub(r"\D", "", c):
            shifrat.append({k: s.get(k) for k in ("vlera", "pershkrimi", "citimi", "faqja")})
    for a in pergjigja.get("aktivitetet") or []:
        if a.get("id") in ids and a["id"] not in {x["id"] for x in akt}:
            akt.append({"id": a["id"], "titulli": ids[a["id"]]["titulli"], "pse": a.get("pse", "")})
    return {"permbledhja": (pergjigja.get("permbledhja") or "").strip(), "shifrat": shifrat, "aktivitetet": akt,
            "hequr": len(pergjigja.get("shifrat") or []) - len(shifrat)}


# ---------- njoftimi ----------
def nje_rresht(x):
    """Rreshti i ri brenda tekstit të AI-së ose dokumentit do të mund të sajonte një kuti «Mirato» të shënuar."""
    if isinstance(x, dict): return {k: nje_rresht(v) for k, v in x.items()}
    if isinstance(x, list): return [nje_rresht(v) for v in x]
    return " ".join(x.split()) if isinstance(x, str) else x


def trupi_njoftimit(draftet):
    draftet = nje_rresht(draftet)
    r = ["## 📝 Draftet e AI-së presin miratimin", "",
         "Shëno kutinë te çdo dokument që e miraton. Miratimi e shënon dokumentin si të lexuar; "
         "shifrat e miratuara futen në faqe në seancën e radhës. Asnjë status realizimi nuk preket.",
         "Çdo shifër këtu është kontrolluar automatikisht: citimi gjendet fjalë për fjalë në dokument.", ""]
    for d in draftet:
        r.append(f"- [ ] {SHENJA} · `{d['celesi']}` — **{d['titulli']}** ({d['institucioni']}) · [dokumenti]({d['url']})")
        r.append(f"  > {d['permbledhja'] or '(pa përmbledhje)'}")
        for s in d["shifrat"]:
            f = f", f. {s['faqja']}" if s.get("faqja") else ""
            r.append(f"  - **{s['vlera']}** — {s['pershkrimi']}{f}: «{s['citimi']}»")
        for a in d["aktivitetet"]:
            r.append(f"  - 🔗 `{a['id']}` {a['titulli']} — {a['pse']}")
        if not d["shifrat"] and not d["aktivitetet"]:
            r.append("  - (asnjë shifër e verifikueshme as aktivitet i lidhur)")
        r.append("")
    return "\n".join(r)


def krijo(d=None, arkivi=None, dalja="/tmp/draftet.md"):
    D = Path(d or R / "data"); A = Path(arkivi or R / "arkivi/dokumentet")
    celes_api = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not celes_api:
        print("draftet: mungon sekreti ANTHROPIC_API_KEY në GitHub; asnjë draft nuk u krijua."); return 0
    reja = (lexo(D / "dokumente-te-reja.json", {}) or {}).get("dokumentet", [])
    indeksi = (lexo(A / "indeksi.json", {}) or {}).get("dokumentet", {})
    df = D / "draftet-dokumente.json"
    dr = lexo(df, {}) or {}
    dr.setdefault("shenim", "Drafte të AI-së për dokumentet e reja. Asnjë shifër nuk publikohet pa miratimin e pronarit; statuset e realizimit nuk preken.")
    dr.setdefault("draftet", [])
    njohur = {x["celesi"] for x in dr["draftet"]}; te_reja = []
    for dok in reja:
        if len(te_reja) >= MAKS_DOK: break
        if dok.get("lexuar") or celesi(dok["url"]) in njohur: continue
        e = indeksi.get(dok["url"]) or {}
        if e.get("statusi") != "ruajtur" or not e.get("teksti"):
            continue   # pa tekst (skanim): mbetet për lexim/OCR në seancë
        try:
            teksti_plote = (A / e["teksti"]).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        tekst, faqe = me_faqe(teksti_plote)
        kand = kandidatet(dok, teksti_plote, D)
        try:
            v = verifiko(pyet_ai(tekst, dok, kand, celes_api), teksti_plote, kand)
        except (urllib.error.URLError, ValueError, TimeoutError, KeyError) as g:
            print(f"draftet: {dok['titulli'][:60]} — gabim: {g}"); continue
        x = {"celesi": celesi(dok["url"]), "url": dok["url"], "titulli": dok.get("titulli", ""),
             "institucioni": dok.get("institucioni", ""), "krijuar": date.today().isoformat(), "modeli": MODELI,
             "faqe_te_lexuara": faqe, "gjendja": "pret-miratimin", **v}
        dr["draftet"].append(x); te_reja.append(x)
        print(f"draftet: ✓ {x['titulli'][:60]} — {len(v['shifrat'])} shifra, {len(v['aktivitetet'])} aktivitete, {v['hequr']} shifra të hequra")
    if te_reja:
        shkruaj(df, dr); Path(dalja).write_text(trupi_njoftimit(te_reja), encoding="utf-8")
    print(f"draftet: {len(te_reja)} drafte të reja")
    return 0


def mirato(trupi, d=None):
    D = Path(d or R / "data"); df, rf = D / "draftet-dokumente.json", D / "dokumente-te-reja.json"
    dr, rj = lexo(df, {}) or {}, lexo(rf, {}) or {}
    shenuar = {c for x, c in VIJA.findall(trupi) if x.lower() == "x"}
    sot = date.today().strftime("%d.%m.%Y"); n = 0
    for x in dr.get("draftet", []):
        if x["celesi"] in shenuar and x["gjendja"] == "pret-miratimin":
            x["gjendja"] = "miratuar"; x["miratuar"] = date.today().isoformat(); n += 1
            for dok in rj.get("dokumentet", []):
                if dok["url"] == x["url"] and not dok.get("lexuar"):
                    dok["lexuar"] = True
                    dok["shenim"] = f"Lexuar nga AI dhe miratuar nga pronari më {sot}: {x['permbledhja']} Shifrat e miratuara: data/draftet-dokumente.json."
    if n:
        shkruaj(df, dr); shkruaj(rf, rj)
    print(f"draftet: {n} të miratuara")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["krijo"]:
        sys.exit(krijo())
    if a[:1] == ["mirato"] and len(a) == 2:
        sys.exit(mirato(Path(a[1]).read_text(encoding="utf-8")))
    print(__doc__); sys.exit(0)
