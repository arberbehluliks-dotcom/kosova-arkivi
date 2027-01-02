#!/usr/bin/env python3
"""Gjen vetë tekstet e vjetruara të faqes (rregull i pronarit, 2.1.2027: «duhet të bëhet në mënyrë automatike»).
  python3 motor/vjeteruar.py            -> lista për «Leximin ditor» dhe «Rojën»
  python3 motor/vjeteruar.py --json     -> data/vjeteruar.json
Katër shenja: (1) data e planifikuar ka kaluar; (2) teksti thotë «pret / nuk është ligj», por ligji me atë numër është botuar;
(3) një lëvizje zyrtare më e re flet për të njëjtin aktivitet; (4) «nuk janë publikuar ende» me vit të kaluar.
Roboti vetëm i gjen. Fjalia ndryshohet pasi lexohet burimi zyrtar (docs/LEXIMI-DITOR.md); statusi nuk preket."""
import datetime, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
MJ = {m: i + 1 for i, m in enumerate("janar shkurt mars prill maj qershor korrik gusht shtator tetor nëntor dhjetor".split())}
DATA = re.compile(r"(\d{1,2})\s+(" + "|".join(MJ) + r")\s+(20\d\d)"); LIGJ = re.compile(r"\b(?:08|10|11)/L-\d{3}\b")
PLAN = re.compile(r"(planifik|parashik|caktuar|shty(u|rë)|afat(?! ishte)|pritet|deri më)[^.;]{0,90}$", re.I)
PRET = re.compile(r"(nuk është ende ligj|pret votimin|ende nuk ka përfunduar|ende nuk u miratua|nuk është miratuar ende)", re.I)
BERE = re.compile(r"(u miratua|e miratoi|miratoi|u botua|doli në Gazetën|ia dërgoi|u caktua)", re.I)
def lexo(p): return json.loads((R / p).read_text(encoding="utf-8"))
ENDE = re.compile(r"(20\d\d)[^.\"]{0,60}nuk (?:ka dalë|janë (?:publikuar|botuar)|është (?:publikuar|botuar)) ende")
def ende(t, sot):  # shifra vjetore: nga 1 prilli i vitit pasues kërkohet botimi i ri
    return ["«nuk ka dalë ende» për vitin " + m.group(1) for m in ENDE.finditer(t) if sot >= datetime.date(int(m.group(1)) + 1, 4, 1)]
def faqja(sot=None, html=None, pl=None, ligjet=None):
    """Tekstet jashtë tabelës së aktiviteteve: faqja, premtimet dhe lista e projektligjeve."""
    sot = sot or datetime.date.today(); html = html if html is not None else (R / "site/index.html").read_text(encoding="utf-8"); out = []
    for m in ENDE.finditer(html):
        for a in ende(m.group(0), sot): out.append({"kodi": "faqja", "arsyet": [a], "teksti": html[max(0, m.start() - 120):m.end()]})
    pl = pl if pl is not None else json.dumps(lexo("data/projektligjet-2026-2028.json"), ensure_ascii=False); g = ligjet or lexo("data/ligjet-2026.json")
    for r in g["rreshtat"]:
        if r[0].startswith("11/") and r[0] not in pl and r[0] not in JASHTE: out.append({"kodi": "projektligjet", "arsyet": [f"ligji {r[0]} u botua më {g['gz'][str(r[1])]}, por lista e projektligjeve nuk e tregon"], "teksti": r[3]})
    return out
JASHTE = {"11/L-031"}  # ligje që nuk ishin në Programin e projektligjeve
def gjej(sot=None, rz=None, lev=None, ligjet=None, shq=None):
    sot = sot or datetime.date.today(); rz = rz or lexo("data/realizimi.json"); lev = lev if lev is not None else lexo("data/levizjet.json")["levizjet"]
    g = ligjet or lexo("data/ligjet-2026.json"); bot = {r[0]: g["gz"][str(r[1])] for r in g["rreshtat"]}; out = []
    shq = shq if shq is not None else (lexo("data/vjeteruar-shqyrtuar.json") if (R / "data/vjeteruar-shqyrtuar.json").exists() else {})
    fundit = {}
    for x in lev:
        if x.get("lloji") == "plan" and x.get("siguria") == "e qartë": fundit.setdefault(x["kodi"], []).append(x)
    for k, v in rz.items():
        t = v[1]; ar = []
        for m in DATA.finditer(t):
            d = datetime.date(int(m.group(3)), MJ[m.group(2)], min(int(m.group(1)), 28)); para = t[max(0, m.start() - 110):m.start()]; para = para[para.rfind(". ") + 1:]
            pas = t[m.end():m.end() + 130]
            if d < sot and not re.search(r"nuk (e )?gjetëm", pas) and PLAN.search(para) and not BERE.search(para) and not re.search(r"\b(ishte|kishte|u zgjat|para afatit|shtyu)\b", para): ar.append("afati ka kaluar: " + m.group(0))
        if PRET.search(t):
            for n in LIGJ.findall(t):
                if n in bot: ar.append(f"ligji {n} u botua më {bot[n]}")
        for x in fundit.get(k, []):
            if x["data"] > max(shq.get(k, ""), "2026-12-31") and (sot - datetime.date.fromisoformat(x["data"])).days <= 120: ar.append(f"lëvizje e re {x['data']}: {x['cka_ndodhi'][:110]}")
        ar += ende(t, sot); levizje = any(a.startswith("lëvizje") for a in ar)
        if ar and (levizje or shq.get(k, "") < sot.isoformat()[:8] + "01"): out.append({"kodi": k, "statusi": v[0], "arsyet": sorted(set(ar)), "teksti": t})
    return out
if __name__ == "__main__":
    o = gjej() + faqja()
    if "--json" in sys.argv: (R / "data" / "vjeteruar.json").write_text(json.dumps({"kontrolluar": datetime.date.today().isoformat(), "tekstet": o}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x in o: print(x["kodi"], "|", "; ".join(x["arsyet"]))
    print(f"Tekste për përditësim: {len(o)}")
