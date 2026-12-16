#!/usr/bin/env python3
"""Nxjerr projektligjet nga Programi i Projektligjeve 2026–2028 (dokumenti i arkivuar) te data/projektligjet-2026-2028.json."""
import re, json, glob, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
F = glob.glob(str(R / "arkivi/dokumentet/kryeministri.rks-gov.net/Programi-i-Projekligjeve-per-vitet-2026-2028-*.txt"))[0]
L = [re.sub(r"[\ue000-\uf8ff]", "", x) for x in open(F, encoding="utf-8").read().split("\n")]
HD = re.compile(r"^\s*([IVX]+)\.\s+((?:ZYRA|MINISTRIA).*)$")
ENT = re.compile(r"^\s{0,8}(\d{1,3})\s+(?:\d+\.\s+)?(Proj\w*.*)$")
DT = re.compile(r"(\d{2}\.\d{2}\.\s?\d{4})")
rows, sec, cur = [], None, None
for l in L:
    h = HD.match(l)
    if h:
        name = re.sub(r"\s*\(([A-Z ]+)\)\s*$", "", h.group(2).strip()); sec = name.strip(); cur = None; continue
    if not sec:
        continue
    m = ENT.match(l)
    if m:
        cur = {"n": int(m.group(1)), "m": sec, "t": m.group(2).strip(), "d": None, "alb": True}; rows.append(cur)
        d = DT.search(l)
        if d: cur["d"] = d.group(1); cur["t"] = DT.sub("", cur["t"]).strip()
        continue
    if cur and cur["alb"]:
        s = l.strip()
        if not s or re.match(r"^\d+/26$", s): continue
        if s[0] in "-−–" : cur["alb"] = False; continue
        d = DT.search(l)
        if d: cur["d"] = d.group(1); s = DT.sub("", l).strip()
        cur["t"] += " " + s
# tre projektligje kanë kolonë të dytë (shënim miratimi) që përzihet në tekst; titujt janë nga kolona e parë e dokumentit
OVR = {
    10: "Projektligji për Ratifikimin e “Marrëveshjes Ndërmjet Republikës së Kosovës dhe Bashkimit Evropian mbi Aranzhimet për Zbatimin e Përkrahjes së Unionit për Kosovën në Kuadër të Instrumentit për Reforma dhe Rritje”",
    39: "Projektligji për Ratifikimin e Marrëveshjes së Kredisë në mes të Republikës së Kosovës, e përfaqësuar nga Ministria e Financave, Punës dhe Transfereve, dhe Asociacionit Ndërkombëtar për Zhvillim për Projektin “Kompas” - Qasja Gjithëpërfshirëse e Kosovës për Forcimin e Sistemit të Shëndetësisë",
    45: "Projektligji mbi Ndarjet Buxhetore për Buxhetin e Republikës së Kosovës, për vitin 2026",
}
out = []
for r in rows:
    if r["n"] in OVR:
        out.append({"n": r["n"], "m": r["m"], "t": OVR[r["n"]], "d": None, "st": "Miratuar nga Qeveria më 12.02.2026"}); continue
    t = re.sub(r"\s+", " ", DT.sub("", r["t"])).strip().rstrip(";.").strip()
    t = re.sub(r"^\d+\.\s*", "", t).replace("Projktligji", "Projektligji").replace("Projektligii", "Projektligji")
    out.append({"n": r["n"], "m": r["m"], "t": t, "d": re.sub(r"\s", "", r["d"]) if r["d"] else None})
ns = [x["n"] for x in out]
json.dump(out, open(R / "data/projektligjet-2026-2028.json", "w"), ensure_ascii=False, indent=0)
print(len(out), "projektligje;", "pa afat:", sum(1 for x in out if not x["d"]), "; numra të munguar:", sorted(set(range(1, max(ns) + 1)) - set(ns)))
