#!/usr/bin/env python3
"""Nxjerr përqindjet e çdo komune nga grafikët e Raportit të performancës së komunave (MAPL) → data/komunat-performanca-2025.json.
Shkrimi në grafikë është i kthyer 90°: vlera dhe emri i komunës kanë të njëjtin x. Kontrolli: 38 komuna për fushë dhe mesatarja e tyre = mesatarja e botuar."""
import json, pathlib, re, sys, collections
import pdfplumber
R = pathlib.Path(__file__).resolve().parent.parent
PDF = next((R / "arkivi/dokumentet/mapl.rks-gov.net").glob("Raporti-i-performances-komunale-2025-*.pdf"))
EMRA = "Deçan Dragash Ferizaj|Fushë Kosovë|Gjakovë Gjilan Drenas Graçanicë|Hani i Elezit|Istog Junik Kaçanik Kamenicë Klinë Kllokot Leposaviq Lipjan Malishevë Mamushë|Mitrovicë e Jugut|Mitrovicë e Veriut|Novobërdë Obiliq Partesh Pejë Podujevë Prishtinë Prizren Rahovec Ranillug Shtime Shtërpcë Skënderaj Suharekë Viti Vushtrri|Zubin Potok|Zveçan"
EMRA = [e for g in EMRA.split("|") for e in ([g] if g in ("Fushë Kosovë", "Hani i Elezit", "Mitrovicë e Jugut", "Mitrovicë e Veriut", "Zubin Potok") else g.split())]
def n(s):
    s = re.sub(r"[^a-zçë]", "", s.lower()).replace("ë", "e").replace("ç", "c")
    return s
ALIAS = {"gllogoc": "Drenas", "gllogovc": "Drenas", "shterpc": "Shtërpcë", "skenderaj": "Skënderaj", "mitroviceveriore": "Mitrovicë e Veriut", "mitrovicejugore": "Mitrovicë e Jugut"}
HARTA = {n(e): e for e in EMRA} | ALIAS
FUSHAT = [("sht", 1), ("tra", 2), ("lla", 3), ("soc", 4), ("kul", 5), ("fat", 6), ("pla", 7), ("hap", 8), ("rru", 9), ("bus", 10), ("uji", 11), ("mje", 12), ("gra", 13), ("shk", 14), ("mjk", 15), ("eko", 16)]
FAQET = {15: [1], 16: [2], 18: [3], 19: [4, 5], 20: [6], 21: [7], 22: [8], 23: [9, 10], 24: [11], 25: [12], 26: [13], 28: [14], 29: [15, 16]}
# Mesataret e botuara në tabelën 2 të raportit (viti 2025)
MES = {1: 74.01, 2: 59.64, 3: 54.88, 4: 33.81, 5: 63.21, 6: 45.44, 7: 50.84, 8: 31.52, 9: 28.77, 10: 24.79, 11: 40.81, 12: 47.87, 13: 34.13, 14: 32.28, 15: 41.73, 16: 31.69}

def faqja(p):
    """Kthen grafikët e faqes nga lart poshtë: [{emri: vlera}]"""
    cols = collections.defaultdict(list)
    for c in p.chars:
        m = c["matrix"]
        if abs(m[0]) < .01 and m[1] > .5 and c["text"].strip(): cols[round(c["x0"], 1)].append(c)
    bashk = []   # i njëjti emër mund të ketë x që ndryshon për 0.1 pt nga rrumbullakimi
    for x in sorted(cols):
        if bashk and x - bashk[-1][0] <= .35: bashk[-1][1].extend(cols[x])
        else: bashk.append([x, list(cols[x])])
    cifte = []
    for x, cs in bashk:
        cs.sort(key=lambda c: -c["top"]); seg, prev = [[]], None
        for c in cs:
            if prev is not None and prev - c["bottom"] > 4: seg.append([])
            seg[-1].append(c); prev = c["top"]
        t = [("".join(c["text"] for c in s), s[-1]["top"]) for s in seg]
        for (a, ya), (b, _) in zip(t[::2], t[1::2]):
            assert re.fullmatch(r"[\d.]+", b), (a, b)
            cifte.append((ya, a, float(b)))
    cifte.sort(); gr = []
    for y, a, b in cifte:   # emrat e një grafiku mbarojnë në të njëjtën lartësi (boshti)
        if gr and y - gr[-1][0] < 25: gr[-1][1].append((a, b))
        else: gr.append([y, [(a, b)]])
    return [g[1] for g in gr]

def main():
    kom = {e: {} for e in EMRA}; gab = []
    with pdfplumber.open(PDF) as d:
        for pg, fs in FAQET.items():
            gg = faqja(d.pages[pg - 1])
            if len(gg) != len(fs): gab.append(f"faqja {pg}: {len(gg)} grafikë"); continue
            for f, g in zip(fs, gg):
                k = dict(FUSHAT_N)[f]; vl = {}
                for a, b in g:
                    if a == "Mesatarja":
                        if abs(b - MES[f]) > .015: gab.append(f"fusha {f}: mesatarja në grafik {b}, në tabelë {MES[f]}")
                        continue
                    e = HARTA.get(n(a))
                    if not e: gab.append(f"fusha {f}: emër i panjohur {a}"); continue
                    if e in vl: gab.append(f"fusha {f}: {e} dy herë")
                    vl[e] = b; kom[e][k] = b
                m = sum(vl.values()) / 38
                mung = [e for e in EMRA if e not in vl]
                print(f"fusha {f:2} {k}: {len(vl)} komuna, mesatarja e llogaritur {m:.2f}, e botuar {MES[f]}" + (f", mungojnë {mung}" if mung else ""))
                if abs(m - MES[f]) > .06: gab.append(f"fusha {f}: mesatarja {m:.2f} ≠ {MES[f]}")
    return kom, gab
FUSHAT_N = [(b, a) for a, b in FUSHAT]
if __name__ == "__main__":
    kom, gab = main()
    for g in gab: print("GABIM:", g)
    (R / "data/komunat-performanca-2025.json").write_text(json.dumps({"id": "komunat-performanca-2025", "viti": 2025, "burimi": "MAPL, Raporti i performancës së komunave, janar–dhjetor 2025 (grafikët sipas fushave, f. 15–29)", "arkivi": str(PDF.relative_to(R)),
        "shenim": "Përqindje e përmbushjes së treguesve të fushës. MAPL jep 0 edhe kur të dhënat e komunës shpallen të pavlefshme (f. 14), prandaj 0 nuk do të thotë gjithmonë se shërbimi mungon.",
        "mesatarja": {dict(FUSHAT_N)[k]: v for k, v in MES.items()}, "komunat": kom}, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    sys.exit(0)
