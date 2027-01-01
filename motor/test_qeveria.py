#!/usr/bin/env python3
"""«Çfarë premtoi, çfarë bëri?»: një temë del vetëm një herë (raportuar 1.1.2027: «Më duken si të njëjta»), çdo shifër ka burim
dhe pajtohet me seritë e faqes; «burim i pavarur» nuk shkruhet kur burimi i vetëm është Qeveria."""
import json, pathlib, re, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent; gab = []
D = json.loads((R / "data" / "ndryshimet-qeverise.json").read_text(encoding="utf-8")); L = {r["id"]: r for r in D["rreshtat"]}
def nr(t):
    m = re.findall(r"\d[\d.,]*", t)[-1].rstrip(".,")
    return float(re.sub(r"[.,]", "", m)) if re.fullmatch(r"\d{1,3}([.,]\d{3})+", m) else float(m.replace(",", "."))
if len(L) != len(D["rreshtat"]): gab.append("id e dyfishtë")
if len({r["t"] for r in D["rreshtat"]}) != len(L): gab.append("temë e dyfishtë")
for r in D["rreshtat"]:
    if not r["src"]: gab.append(f"{r['id']}: pa burim")
    pav = [s for s in r["src"] if not s[0].startswith("Qeveria")]
    if r["k"] in ("ok", "sq") and not pav: gab.append(f"{r['id']}: shënohet me burim të pavarur, por ka vetëm Qeverinë")
    if r["k"] == "sq" and not r["s"]: gab.append(f"{r['id']}: «Lexo shënimin» pa shënim")
    for a, v in (("a", "av"), ("b", "bv")):
        if r[v] and r["id"] != "ihd" and abs(nr(r[a]) - r[v]) > max(0.51, r[v] * .01): gab.append(f"{r['id']}: teksti «{r[a]}» nuk pajtohet me shiritin {r[v]}")
    if r["av"] and r["bv"] and r["id"] not in ("eksporti", "papunesia", "borxhi", "uji", "pasaporta", "mediat", "cmimet", "rryma", "be") and (r["bv"] > r["av"]) != (r["d"] == "mire"): gab.append(f"{r['id']}: drejtimi")
KBX = json.loads((R / "data" / "komunat-buxheti-2026.json").read_text(encoding="utf-8"))["gjithsej"]
if abs(KBX / 1e6 - L["komunat"]["bv"]) > .5: gab.append("komunat: nuk pajtohet me ligjin e buxhetit")
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={"width": 390, "height": 844}); g.on("pageerror", lambda e: gab.append("JS: " + str(e)))
    g.goto("file://" + str(R / "site" / "index.html")); g.wait_for_timeout(1500)
    K = g.evaluate("Object.fromEntries(KRAH.seri.map(s => [s.id, s.d]))")
    for y, v in (("2020", "av"), ("2025", "bv")):
        if abs(K["une"][y] - L["papunesia"][v]) > .01: gab.append("papunësia nuk pajtohet me serinë e ASK-së")
    if abs(K["cpi"]["2025"] / K["cpi"]["2021"] * 100 - L["cmimet"]["bv"]) > .5: gab.append("çmimet nuk pajtohen me serinë")
    if [x[1] for x in g.evaluate("[EPR[0], EPR[EPR.length - 1]]")] != [L["rryma"]["av"], L["rryma"]["bv"]]: gab.append("rryma nuk pajtohet me serinë e ZRRE-së")
    if g.evaluate("document.querySelectorAll('a[href*=\"bilanci.html\"], a[href*=\"arritjet.html\"]').length"): gab.append("lidhje te faqja e vjetër e bilancit")
    if g.evaluate("document.querySelectorAll('#gs-gov [data-m=min]').length") != 1: gab.append("menyja: duhet një hyrje")
    g.evaluate("goMode('min')"); g.wait_for_timeout(700)
    if g.evaluate("document.querySelectorAll('#ndqbox .nd').length") != len(L): gab.append("jo të gjitha ndryshimet shfaqen")
    if g.evaluate("[...document.querySelectorAll('#ndqbox .nd')].filter(x => x.checkVisibility()).length") != len(D["kryesoret"]): gab.append("duhet të duken vetëm ndryshimet kryesore")
    if g.evaluate("document.documentElement.scrollHeight") > 844 * 9: gab.append("faqja është më e gjatë se 9 ekrane")
    for k in sorted({m for r in D["rreshtat"] for m in r["m"]}):
        g.evaluate("k => setSector(k, true)", k); g.wait_for_timeout(60)
        if g.evaluate("document.querySelectorAll('#secndq .nd').length") != sum(k in r["m"] for r in D["rreshtat"]): gab.append(f"{k}: ndryshimet mungojnë te ministria")
        if g.evaluate("document.documentElement.scrollWidth") > 390: gab.append(f"{k}: del jashtë ekranit")
    b.close()
for x in gab: print("GABIM:", x)
print(f"Qeveria: {len(gab)} gabime"); sys.exit(1 if gab else 0)
