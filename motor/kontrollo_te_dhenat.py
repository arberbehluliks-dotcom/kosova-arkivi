#!/usr/bin/env python3
"""Kontrolli i integritetit të platformës (pa rrjet, vetëm bibliotekë standarde + node nëse ka).
Kap gabimet para se t'i shohë qytetari:
  1. Çdo skedar JSON i të dhënave lexohet pa gabim.
  2. Kodi JavaScript i faqeve publike nuk ka gabime sintakse (faqe e bardhë).
  3. Lidhjet e brendshme (skedarë, ikona, faqe) ekzistojnë.
  4. Asnjë burim nga portalet e lajmeve (rregull i pronarit).
  5. Shumat ≥ 1000 milionë shkruhen në miliardë (rregull i pronarit).
  6. «Drenas», jo «Gllogoc», në tekstin publik.
  7. Workflow-t e GitHub janë YAML i vlefshëm.
  8. Asnjë datë «gjetur/verifikuar» në të ardhmen.
Përdorim: python3 motor/kontrollo_te_dhenat.py   (kodi 1 nëse ka ❌)"""
import json, re, shutil, subprocess, sys, tempfile
from datetime import date
from pathlib import Path

R = Path(__file__).resolve().parent.parent
FAQET = ["index.html", "arritjet.html", "bilanci.html", "privatesia.html", "mbeshtetja.html"]
GABIME, PARALAJMERIME = [], []

def sot_kosove(tani=None):
    """Data sipas orës së Kosovës (jo UTC)."""
    from datetime import datetime, timezone
    from zoneinfo import ZoneInfo
    return (tani or datetime.now(timezone.utc)).astimezone(ZoneInfo("Europe/Belgrade")).date().isoformat()


def gabim(m): GABIME.append(m)
def kujdes(m): PARALAJMERIME.append(m)

# Portalet e lajmeve (jo burime të lejuara). OJQ-të që botojnë hulumtime (p.sh. BIRN, Internews) lejohen.
PORTALET = ["koha.net", "telegrafi.com", "gazetaexpress.com", "insajderi.org", "insajderi.com", "indeksonline.net",
            "nacionale.com", "periskopi.com", "kosovaonline.com", "kosovo-online.com", "rtklive.com", "klankosova.tv",
            "ekonomiaonline.com", "epokaere.com", "zeri.info", "botasot.info", "lajmi.net", "dukagjini.com",
            "kanal10.tv", "gazetablic.com", "reporteri.net", "sinjali.com", "kosovapress.com", "nacionale.al",
            "kosova.info", "t7.tv", "tv21.tv", "ballkani.info", "pressonline.net", "kallxo.com"]
# kallxo.com: rrjeti BIRN botimi i lajmeve — i lejuar vetëm për raportet hulumtuese, prandaj del paralajmërim, jo gabim.
VETEM_PARALAJMERIM = {"kallxo.com"}

def skedaret_json():
    yield from sorted((R / "data").rglob("*.json"))
    yield from sorted((R / "motor").glob("*.json"))
    yield R / "site" / "manifest.webmanifest"

def k1_json():
    for fp in skedaret_json():
        if not fp.exists(): continue
        try: json.loads(fp.read_text(encoding="utf-8"))
        except Exception as e: gabim(f"JSON i prishur: {fp.relative_to(R)} — {e}")

def k2_js():
    node = shutil.which("node")
    if not node:
        kujdes("node mungon: sintaksa e JavaScript nuk u kontrollua"); return
    for emri in FAQET + ["admin.html"]:
        fp = R / "site" / emri
        if not fp.exists(): continue
        html = fp.read_text(encoding="utf-8")
        for i, m in enumerate(re.finditer(r"<script(?![^>]*\bsrc=)(?![^>]*application/ld\+json)[^>]*>(.*?)</script>", html, re.S)):
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as t:
                t.write(m.group(1)); p = t.name
            r = subprocess.run([node, "--check", p], capture_output=True, text=True)
            Path(p).unlink(missing_ok=True)
            if r.returncode:
                rr = [l for l in r.stderr.splitlines() if "Error" in l] or ["?"]
                gabim(f"Gabim sintakse JavaScript te site/{emri}, skripti {i+1}: {rr[0][:200]}")
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try: json.loads(m.group(1))
            except Exception as e: gabim(f"Të dhënat e strukturuara (ld+json) te site/{emri} nuk janë JSON i vlefshëm: {e}")
    for js in ("sw.js", "cloud-config.js"):
        fp = R / "site" / js
        if fp.exists():
            r = subprocess.run([node, "--check", str(fp)], capture_output=True, text=True)
            if r.returncode: gabim(f"Gabim sintakse te site/{js}")

def k3_lidhjet_e_brendshme():
    for emri in FAQET + ["admin.html"]:
        fp = R / "site" / emri
        if not fp.exists(): continue
        for ref in re.findall(r'(?:href|src)="([^"#?]+)', fp.read_text(encoding="utf-8")):
            if re.match(r"^(https?:|mailto:|tel:|data:|javascript:|//|\$|\{)", ref) or "+" in ref or "${" in ref: continue
            if not (fp.parent / ref).resolve().exists():
                gabim(f"Lidhje e brendshme e prishur te site/{emri}: {ref}")
    man = R / "site" / "manifest.webmanifest"
    if man.exists():
        try:
            for ik in json.loads(man.read_text(encoding="utf-8")).get("icons", []):
                if not (man.parent / ik["src"]).exists(): gabim(f"Ikona e manifestit mungon: {ik['src']}")
        except Exception: pass

def teksti_publik():
    for fp in [R / "site" / f for f in FAQET] + sorted((R / "data").rglob("*.json")):
        if fp.exists(): yield fp, fp.read_text(encoding="utf-8", errors="ignore")

def k4_portalet():
    for fp, t in teksti_publik():
        for d in PORTALET:
            if re.search(r"https?://(?:[a-z0-9-]+\.)*" + re.escape(d) + r"\b", t):
                (kujdes if d in VETEM_PARALAJMERIM else gabim)(f"Burim nga portal lajmesh ({d}) te {fp.relative_to(R)}")

MILIONE = re.compile(r"(?<![\d.,])(-?\d{1,3}(?:,\d{3})+(?:\.\d+)?|-?\d{4,}(?:[.,]\d+)?)\s?(mln|milion[ëe]?)\b")
def k5_miliardet():
    for fp, t in teksti_publik():
        if fp.name == "programet-teksti.json": continue   # fjalët e vetë partive, të pandryshuara (p.sh. LDK 2024, f. 97)
        for m in MILIONE.finditer(t):
            n = float(m.group(1).replace(",", ""))
            if abs(n) >= 1000:
                gabim(f"Shumë ≥ 1 miliard e shkruar në milionë te {fp.relative_to(R)}: «{m.group(0)}» (shkruaje në miliardë)")

def k6_drenas():
    for emri in FAQET:
        fp = R / "site" / emri
        if not fp.exists(): continue
        for m in re.finditer(r"(?<![/\w.-])Gllogoc\w*", fp.read_text(encoding="utf-8")):
            gabim(f"«{m.group(0)}» te site/{emri}: përdor «Drenas»")

def k7_workflow():
    try: import yaml
    except ImportError:
        kujdes("PyYAML mungon: workflow-t nuk u kontrolluan"); return
    for fp in sorted((R / ".github" / "workflows").glob("*.yml")):
        try:
            d = yaml.safe_load(fp.read_text(encoding="utf-8"))
            if not isinstance(d, dict) or "jobs" not in d: gabim(f"Workflow pa 'jobs': {fp.name}")
        except Exception as e: gabim(f"Workflow me YAML të prishur: {fp.name} — {str(e)[:150]}")

def k8_datat():
    sot = sot_kosove()  # GitHub punon në UTC: pas mesnate në Kosovë atje është ende dje
    for fp in sorted((R / "data").rglob("*.json")):
        t = fp.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r'"(gjetur|verifikuar|perditesuar|data_kontrollit)"\s*:\s*"(\d{4}-\d{2}-\d{2})"', t):
            if m.group(2) > sot: gabim(f"Datë në të ardhmen te {fp.relative_to(R)}: {m.group(1)} = {m.group(2)}")

KONTROLLET = [("JSON i të dhënave", k1_json), ("Sintaksa e JavaScript", k2_js), ("Lidhjet e brendshme", k3_lidhjet_e_brendshme),
              ("Pa portale lajmesh", k4_portalet), ("Shumat në miliardë", k5_miliardet), ("«Drenas»", k6_drenas),
              ("Workflow-t", k7_workflow), ("Datat", k8_datat)]

if __name__ == "__main__":
    for emri, f in KONTROLLET:
        para = len(GABIME); f()
        print(("✅ " if len(GABIME) == para else "❌ ") + emri)
    for g in GABIME: print("  ❌", g)
    for p in PARALAJMERIME: print("  ⚠️", p)
    print("Integriteti: OK" if not GABIME else f"Integriteti: {len(GABIME)} gabime")
    sys.exit(1 if GABIME else 0)
