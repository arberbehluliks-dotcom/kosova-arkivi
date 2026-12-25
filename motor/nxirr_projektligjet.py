#!/usr/bin/env python3
"""Nxjerr projektligjet nga Programi i Projektligjeve 2026–2028 (botimi i 6 tetorit 2026, vendimi 01/05) te data/projektligjet-2026-2028.json.
Botimi i mëparshëm (20.2.2026, 174 projektligje) mbetet në arkiv; numrat e tij nuk përputhen me këta."""
import re, json, glob, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
F = glob.glob(str(R / "arkivi/dokumentet/kryeministri.rks-gov.net/PROGRAMI-I-PROJEKTLIGJEVE-PER-VITET-2026-2028-*.txt"))[0]
L = re.sub(r"[\ue000-\uf8ff]", "", open(F, encoding="utf-8").read()).replace("\f", "\n").split("\n")
HD = re.compile(r"^\s*([IVX]+)\.\s+((?:ZYRA|MINISTRIA).*)$")
ENT = re.compile(r"^\s{0,8}(\d{1,3})\.\s+(?:\d+\.?\s*)(Proj\w*.*)$")
DT = re.compile(r"(\d{2}\.\d{2}\.\s?\d{4})")
MIR = re.compile(r"I miratuar me|Vendimin\s+Nr\.?|\b\d{1,2}/\d{2}\.?\s*dt\.?")
rows, sec, cur = [], None, None
for l in L:
    h = HD.match(l)
    if h:
        sec = re.sub(r"\s*\(.*$", "", h.group(2).strip()).strip(); cur = None; continue
    if not sec: continue
    m = ENT.match(l)
    if m:
        cur = {"n": int(m.group(1)), "m": sec, "t": "", "d": None, "mir": False, "alb": True}; rows.append(cur); s = m.group(2)
    elif cur: s = l.strip()
    else: continue
    if not s or re.match(r"^\d+/30$", s): continue
    if not m and s[0] in "-−–": cur["alb"] = False
    if MIR.search(s): cur["mir"] = True
    d = DT.search(s)
    if d and not cur["d"]: cur["d"] = re.sub(r"\s", "", d.group(1))
    if cur["alb"]: cur["t"] += " " + MIR.sub("", DT.sub("", s))
# miratimet e Qeverisë pas 6 tetorit 2026, sipas vendimeve të arkivuara (numri i vendimit në koment)
MIRA = {21: "11.12.2026", 43: "02.11.2026", 102: "07.12.2026", 12: "07.12.2026", 181: "07.12.2026", 193: "08.12.2026", 120: "08.12.2026", 166: "24.12.2026",
        # mbledhja e 11-të, 16.11.2026 (faqja e Kryeministrisë; vendimet në PDF nuk janë gjetur ende)
        19: "16.11.2026", 20: "16.11.2026", 29: "16.11.2026", 185: "16.11.2026", 187: "16.11.2026"}  # 01/19, 01/09, 01/16, 02/16, 03/16, 01/17, 02/17, 01/26
out = []
for r in rows:
    t = re.sub(r"\s+", " ", r["t"]).strip().rstrip(";.,").strip().replace("Projektligii", "Projektligji").replace("Projktligji", "Projektligji").replace("Projekligji", "Projektligji").replace("Mbrojten Sociale dhe Perftimeve Sociale", "Programet e Mbrojtjes Sociale dhe Përfitimeve Sociale")
    x = {"n": r["n"], "m": r["m"], "t": t, "d": None if r["mir"] else r["d"]}
    if r["mir"]: x["st"] = "Miratuar nga Qeveria më " + (r["d"] or "?")
    if r["n"] in MIRA: x["d"], x["st"] = None, "Miratuar nga Qeveria më " + MIRA[r["n"]]
    out.append(x)
if __name__ == "__main__":
    ns = [x["n"] for x in out]
    json.dump(out, open(R / "data/projektligjet-2026-2028.json", "w"), ensure_ascii=False, indent=0)
    print(len(out), "projektligje; miratuar:", sum(1 for x in out if "st" in x), "; pa afat:", [x["n"] for x in out if not x["d"] and "st" not in x], "; numra të munguar:", sorted(set(range(1, max(ns) + 1)) - set(ns)))
