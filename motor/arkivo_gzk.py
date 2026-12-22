#!/usr/bin/env python3
"""Shkarkon aktet nga Gazeta Zyrtare (gzk.rks-gov.net), ku dokumenti hapet me butonin e titullit (formular ASP.NET), jo me lidhje të drejtpërdrejtë.
Aktet: data/gzk-aktet.json [{"id": 117682, "titulli": "..."}]. Ruan te arkivi/dokumentet/gzk.rks-gov.net/ dhe gjendjen te gzk-indeksi.json.
Nuk dështon kurrë: gabimet shkruhen në indeks."""
import datetime, hashlib, html, json, pathlib, re, subprocess
import requests

R = pathlib.Path(__file__).resolve().parent.parent
D = R / "arkivi" / "dokumentet" / "gzk.rks-gov.net"
BAZA = "https://gzk.rks-gov.net/"
KOKA = {"User-Agent": "MonitoriPlanit/1.0"}

def fushat(h):
    """Fushat e fshehura të formularit (__VIEWSTATE etj.)."""
    out = {}
    for tag in re.findall(r"<input[^>]+type=\"hidden\"[^>]*>", h, re.I):
        n = re.search(r'name="([^"]+)"', tag); v = re.search(r'value="([^"]*)"', tag)
        if n: out[n.group(1)] = html.unescape(v.group(1)) if v else ""
    return out

def ruaj(id_, r, nr):
    cd = r.headers.get("Content-Disposition", ""); b = r.content
    prapa = ".pdf" if b[:4] == b"%PDF" else ".zip" if b[:2] == b"PK" else None
    if not prapa: return None
    f = D / f"akt-{id_}-{nr}{prapa}"; f.write_bytes(b)
    if prapa == ".pdf": subprocess.run(["pdftotext", "-layout", str(f), str(f.with_suffix(".txt"))], check=False)
    return {"skedari": f"gzk.rks-gov.net/{f.name}", "bajte": len(b), "sha256": hashlib.sha256(b).hexdigest(), "emri": cd[:200]}

def main():
    D.mkdir(parents=True, exist_ok=True); ix = D / "gzk-indeksi.json"
    I = json.loads(ix.read_text(encoding="utf-8")) if ix.exists() else {}
    for a in json.loads((R / "data" / "gzk-aktet.json").read_text(encoding="utf-8")):
        k = str(a["id"])
        if I.get(k, {}).get("skedaret"): continue
        url = f"{BAZA}ActDetail.aspx?ActID={k}"; e = {"titulli": a["titulli"], "url": url, "provuar": datetime.date.today().isoformat(), "skedaret": []}
        try:
            s = requests.Session(); s.headers.update(KOKA)
            h = s.get(url, timeout=90); h.raise_for_status()
            n = re.search(r'name="(ctl00\$MainContent\$rAktet\$ctl00\$imgDownload)"', h.text)   # ikona e shkarkimit e vetë aktit
            if not n: raise RuntimeError("butoni i shkarkimit nuk u gjet (ndryshoi faqja?)")
            n = n.group(1); r = s.post(url, data={**fushat(h.text), "__EVENTTARGET": "", "__EVENTARGUMENT": "", n + ".x": "5", n + ".y": "5"}, timeout=300)
            x = ruaj(k, r, 1)
            if x: e["skedaret"].append(x)
            else: e["gabimi"] = f"përgjigjja nuk është dokument: {r.status_code} {r.headers.get('Content-Type', '')}"
        except Exception as x: e["gabimi"] = str(x)[:300]
        I[k] = e; print(k, len(e["skedaret"]), "skedarë", e.get("gabimi", ""))
    ix.write_text(json.dumps(I, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__": main()
