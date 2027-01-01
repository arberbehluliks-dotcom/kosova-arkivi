#!/usr/bin/env python3
"""Vula e kodit (CSP): shfletuesi ekzekuton vetëm skriptet e faqes, me SHA-256. Kodi i futur nga jashtë nuk punon.
Thirret nga motor/ndertimi.py pas çdo ndryshimi; `ndertimi.py --kontrollo` del me gabim nëse një vulë nuk përputhet."""
import base64, hashlib, pathlib, re
SITE = pathlib.Path(__file__).resolve().parent.parent / "site"
FAQET = ["index.html", "admin.html", "arritjet.html", "bilanci.html"]
SKRIPT = re.compile(r"<script((?:\s[^>]*)?)>(.*?)</script>", re.S | re.I)
def vulat(h):
    out = []
    for a, b in SKRIPT.findall(h):
        if re.search(r"\ssrc\s*=", a) or "ld+json" in a: continue
        v = "'sha256-" + base64.b64encode(hashlib.sha256(b.encode("utf-8")).digest()).decode() + "'"
        if v not in out: out.append(v)
    return out
def vulos(h):
    n, k = re.subn(r"script-src 'self'[^;\"]*", lambda m: "script-src 'self' " + " ".join(vulat(h)), h, count=1)
    if k != 1: raise SystemExit("CSP mungon te një faqe")
    return n
def te_gjitha(kontroll=False):
    keq = []
    for f in FAQET:
        p = SITE / f; h = p.read_text(encoding="utf-8"); n = vulos(h)
        if n != h:
            keq.append(f)
            if not kontroll: p.write_text(n, encoding="utf-8")
    return keq
