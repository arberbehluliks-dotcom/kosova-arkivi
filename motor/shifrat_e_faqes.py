"""Blloku `var D` i faqes («Si po ecën jeta», «E reja në të dhëna», kërkimi i shifrave) nga data/observations.json + series.json.

Faqja e rifreskon vetë këtë bllok kur ka rrjet (liveLoad); këtu ndërtohet kopja brenda faqes, që shifrat të jenë të reja edhe pa rrjet.
Kopja ndjek të njëjtat rregulla si liveLoad te site/index.html.
"""
import re

MUAJT = ["janar", "shkurt", "mars", "prill", "maj", "qershor", "korrik", "gusht", "shtator", "tetor", "nëntor", "dhjetor"]
MIRE = {"price": "down", "work": "down", "wage": "up", "growth": "up", "export": "up"}
TOL = {"price": .3, "work": .3, "wage": 10, "growth": .3, "export": 2}

def pk(p):
    y = re.search(r"(\d{4})", p); q = re.search(r"(?:T|TM)(\d)", p); m = re.match(r"\d{4}-(\d\d)", p)
    return (int(y.group(1)) * 100 if y else 0) + (int(q.group(1)) if q else int(m.group(1)) if m else 0)

def viti_i_kaluar(p):
    """2026-11 -> 2025-11; T3 2026 -> T3 2025; të tjerat: None."""
    if re.fullmatch(r"\d{4}-\d\d", p) or re.fullmatch(r"TM?\d \d{4}", p):
        return re.sub(r"\d{4}", lambda m: str(int(m.group(0)) - 1), p, count=1)
    return None

def titulli(t, p):
    m = re.fullmatch(r"\d{4}-(\d\d)", p)
    return re.sub(r", [a-zëç]+$", ", " + MUAJT[int(m.group(1)) - 1], t) if m else t

def ndreq(D, obs, ser):
    S = {x["id"]: x for x in ser}; cur = {}
    for o in obs:
        k = (o["s"], o["p"]); c = cur.get(k)
        if c is None or (o["collected"], o["seq"]) > (c["collected"], c["seq"]): cur[k] = o
    e_fundit = {}
    for (s, _), o in cur.items():
        if not o.get("f") and (s not in e_fundit or pk(o["p"]) > pk(e_fundit[s]["p"])): e_fundit[s] = o
    def pako(s, o=None):
        o = o or e_fundit[s]; b = (o.get("src") or [{}])[0]
        return {"s": s, "t": S[s]["t"], "u": S[s]["unit"], "p": o["p"], "v": o["v"], "src": b.get("t") or "", "url": b.get("u") or "", "m": (o.get("method") or "")[:160], "pub": o.get("pub")}
    tiles = []
    for t in D["tiles"]:
        s, o = t["s"], e_fundit.get(t["s"])
        para = viti_i_kaluar(o["p"]) if o else None
        if not para: tiles.append(t); continue      # seritë vjetore mbeten siç janë shkruar
        n = pako(s); b = cur.get((s, para)); ik = t["ik"]
        n.update(ik=ik, title=titulli(t["title"], o["p"]), fmt=t.get("fmt", n["u"]))
        n["prev"] = {"p": para, "v": b["v"]} if b else None
        n["d"] = round(o["v"] - b["v"], 1) if b else None
        n["st"] = "na" if not b else "same" if abs(n["d"]) <= TOL[ik] else "good" if (n["d"] > 0) == (MIRE[ik] == "up") else "bad"
        n["hist"] = [[x["p"], x["v"]] for x in sorted((x for (ss, _), x in cur.items() if ss == s and not x.get("f")), key=lambda x: pk(x["p"]))[-24:]]
        tiles.append(n)
    return {**D, "tiles": tiles, "search": [pako(x["id"]) for x in ser if x["id"] in e_fundit],
            "news": [pako(n["s"]) if n["s"] in e_fundit else n for n in D["news"]],
            "x": {k: (pako(k) if k in e_fundit else v) for k, v in D["x"].items()},
            "n_obs": len(obs), "n_ser": len(ser), "upd": max(o["collected"] for o in obs)}
