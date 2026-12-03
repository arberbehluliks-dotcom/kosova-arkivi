"""Kontroll i koherencës së shifrave para publikimit.

Ekzekutimi: python motor/kontrollo_koherencen.py  (nga rrënja e arkivit)
Del me kodin 1 nëse gjen gabime, që workflow-i të mos publikojë shifra të pakontrolluara.
"""
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
gabime, kujdes = [], []


def lexo(emri):
    return json.loads((DATA / emri).read_text(encoding="utf-8"))


# 1. Çdo shifër e konfirmuar ose pjesërisht e konfirmuar duhet të ketë burim dhe URL.
ver = lexo("verifikimi-bilancit.json")
for t in ver["tregues"]:
    if t["status"] != "pa-verifikim" and not (t.get("url") and t.get("burimi")):
        gabime.append(f"{t['id']}: status '{t['status']}' pa burim/URL")
    if t["status"] not in ver["statuset"]:
        gabime.append(f"{t['id']}: status i panjohur '{t['status']}'")
    # ✅ vetëm kur dallimi është saktësisht zero; çdo dallim tjetër duhet të shfaqet.
    a, b = t.get("pohimi_v"), t.get("pavarur_v")
    if t["status"] != "pa-verifikim" and (a is None or b is None):
        gabime.append(f"{t['id']}: mungon vlera numerike për llogaritjen e dallimit")
    elif a is not None and b is not None:
        if t["status"] == "perputhet" and a != b:
            gabime.append(f"{t['id']}: shënuar ✅ por dallimi është {a - b:+g} {t['njesia']}")
        if a != b and t["status"] not in ("dallim", "kundershtim"):
            gabime.append(f"{t['id']}: dallim {a - b:+g} pa status 'dallim'")
    na, nb = t.get("nga_pohimi"), t.get("nga_pavarur")
    if t["status"] == "perputhet" and na is not None and nb is not None and na != nb:
        gabime.append(f"{t['id']}: shënuar ✅ por vlera e nisjes ndryshon ({na} vs {nb})")

# 2. Përqindjet e BPV-së llogariten nga BPV-ja e verifikuar, jo merren nga dokumenti.
bv = lexo("bilanci-verifikime.json")["vlerat"]
pbb_mln = bv["pbb"]["v"] * 1000
arr = {t["id"]: t for t in lexo("qeveria-arritjet.json")["tregues"]}
if "mbrojtja" in arr:
    pct = arr["mbrojtja"]["deri"] / pbb_mln * 100
    if pct < 2:
        kujdes.append(f"Mbrojtja: {pct:.2f}% e BPV-së; pohimi 'mbi 2%' nuk mbështetet nga shifrat")

# 3. Viti i treguesit në faqe nuk mund të jetë më i ri se viti i fundit i publikuar nga burimi.
viti_fundit = {"Papunësia": int(bv["papunesia"]["periudha"])}
for rresht in lexo("ekonomia.json")["rows"]:
    for st in json.loads(rresht[4]):
        m = re.match(r"(\w+), (\d{4})$", st[1])
        if m and m.group(1) in viti_fundit and int(m.group(2)) > viti_fundit[m.group(1)]:
            gabime.append(f"ekonomia/{rresht[0]}: '{st[1]}' por burimi ka të dhëna deri në {viti_fundit[m.group(1)]}")

# 4. Vendimet: numri i mbledhjes përsëritet në mandate të ndryshme, prandaj data është e detyrueshme.
for r in lexo("vendimet.json")["rows"]:
    if not re.match(r"\d{1,2}\.\d{1,2}\.\d{4}$", str(r[1])):
        gabime.append(f"vendimet: mbledhja {r[0]} pa datë të vlefshme")

for k in kujdes:
    print("KUJDES:", k)
for g in gabime:
    print("GABIM:", g)
print(f"{len(gabime)} gabime, {len(kujdes)} paralajmërime")
sys.exit(1 if gabime else 0)
