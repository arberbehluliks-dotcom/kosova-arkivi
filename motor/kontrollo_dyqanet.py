"""Kontrollon që platforma mbetet e pranueshme për App Store dhe Google Play.

Përdorimi: python3 motor/kontrollo_dyqanet.py
Del me kod 1 nëse gjen gabim. Rregullat: docs/DYQANET.md
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
gabime, verejtje = [], []


def lexo(p):
    try:
        return (SITE / p).read_text(encoding="utf-8")
    except FileNotFoundError:
        gabime.append(f"Mungon skedari site/{p}")
        return ""


idx = lexo("index.html")
priv = lexo("privatesia.html")
mb = lexo("mbeshtetja.html")
sw = lexo("sw.js")

# 1. Shënimi i pavarësisë (Google Play: informacion qeveritar)
if not re.search(r'id="mpfoot"[\s\S]{0,400}Nuk përfaqëson Qeverinë', idx):
    gabime.append("index.html: mungon shënimi i pavarësisë në fund (#mpfoot).")
if "rks-gov.net" not in idx:
    gabime.append("index.html: asnjë lidhje te burimet zyrtare (*.rks-gov.net).")

# 2. Privatësia dhe fshirja e llogarisë
for frag, msg in [('id="fshirja"', "seksioni i fshirjes së llogarisë"), ('id="kushtet"', "kushtet e përdorimit"), ("Nuk përfaqëson", "shënimi i pavarësisë")]:
    if frag not in priv:
        gabime.append(f"privatesia.html: mungon {msg}.")
if 'id="accdel"' not in idx:
    gabime.append("index.html: mungon butoni për fshirjen e llogarisë (#accdel).")
if 'href="privatesia.html"' not in idx:
    gabime.append("index.html: mungon lidhja te privatesia.html.")

# 3. Dhurimet/pagesat të fshehura në aplikacion
if "var MPAPP" not in idx or 'html[data-app] [data-m="friend"]' not in idx:
    gabime.append("index.html: mungon mbrojtja MPAPP që fsheh dhurimet në aplikacion.")
if not re.search(r"function drawFriend\(\)\s*\{[\s\S]{0,200}if \(MPAPP\)", idx):
    gabime.append("index.html: drawFriend() duhet të kthehet pa lidhje pagese kur MPAPP është aktiv.")
if idx.find("var MPAPP") > idx.find("function drawFriend"):
    gabime.append("index.html: MPAPP duhet të përcaktohet para drawFriend().")

if not re.search(r"function drawRap\(\)\s*\{[\s\S]{0,260}if \(MPAPP &&", idx) or "else if (!MPAPP) h += '<div class=\"rapp\">'" not in idx:
    gabime.append("index.html: çmimet dhe porosia e raportit duhet të fshihen kur MPAPP është aktiv.")

# 4. Pa gjurmues/reklama/hyrje sociale
for pat, emri in [(r"googletagmanager|google-analytics|gtag\(", "Google Analytics"), (r"connect\.facebook\.net|fbq\(", "Facebook Pixel"),
                  (r"adsbygoogle|doubleclick", "reklama"), (r"signInWithOAuth|accounts\.google\.com/gsi", "hyrje me Google/Facebook")]:
    if re.search(pat, idx):
        gabime.append(f"index.html: u gjet {emri}. Shih docs/DYQANET.md.")

# 5. Manifesti
try:
    m = json.loads(lexo("manifest.webmanifest") or "{}")
    for k in ["id", "name", "short_name", "start_url", "display", "icons"]:
        if not m.get(k):
            gabime.append(f"manifest.webmanifest: mungon '{k}'.")
    if not any(i.get("sizes") == "512x512" for i in m.get("icons", [])):
        gabime.append("manifest.webmanifest: duhet ikona 512x512.")
except json.JSONDecodeError as e:
    gabime.append(f"manifest.webmanifest: JSON i pavlefshëm ({e}).")

# 6. Punimi pa internet
for f in ["privatesia.html", "mbeshtetja.html"]:
    if f not in sw:
        verejtje.append(f"sw.js: {f} nuk ruhet për përdorim pa internet.")

# 7. Kontakti (kërkohet nga të dy dyqanet para dorëzimit)
if "publikohet para nisjes" in priv + mb:
    verejtje.append("Kontakti (email) ende nuk është vendosur te privatesia.html/mbeshtetja.html: i detyrueshëm para dorëzimit në dyqane.")

for v in verejtje:
    print("⚠️ ", v)
for g in gabime:
    print("❌", g)
print("✅ Gati për dyqanet (sipas kontrollit automatik)." if not gabime else f"{len(gabime)} gabime.")
sys.exit(1 if gabime else 0)
