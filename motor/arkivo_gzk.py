#!/usr/bin/env python3
"""Shkarkon aktet nga Gazeta Zyrtare (gzk.rks-gov.net), ku dokumenti hapet me butonin e titullit (formular ASP.NET), jo me lidhje të drejtpërdrejtë.
Aktet: data/gzk-aktet.json [{"id": 117682, "titulli": "..."}]. Ruan te arkivi/dokumentet/gzk.rks-gov.net/ dhe gjendjen te gzk-indeksi.json.
Nuk dështon kurrë: gabimet shkruhen në indeks."""
import datetime, hashlib, html, json, pathlib, re, subprocess, sys, time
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

def butonat(h):
    """[(teksti, objektivi)] për çdo __doPostBack brenda përmbajtjes kryesore."""
    out = []
    for blk, t in re.findall(r'<a([^>]+__doPostBack[^>]+)>(.*?)</a>', h, re.S):
        m = re.search(r"__doPostBack\((?:&#39;|')([^&']+)", blk)
        if m and "MainContent" in m.group(1): out.append((re.sub(r"<[^>]+>|\s+", " ", t).strip(), m.group(1)))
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
        url = f"{BAZA}ActDetail.aspx?ActID={k}"; e = {"titulli": a["titulli"], "url": url, "provuar": datetime.date.today().isoformat(), "skedaret": [], "hapat": []}
        try:
            s = requests.Session(); s.headers.update(KOKA)
            h = s.get(url, timeout=90); h.raise_for_status(); radha = [(url, h.text)]; pare = {url}
            for hapi in range(4):          # faqja e aktit -> faqja e dokumentit -> skedari
                if not radha: break
                u, t = radha.pop(0)
                (R / "debug" / f"gzk-{k}-{hapi}.html").write_text(re.sub(r'value="[^"]{400,}"', 'value="…"', t), encoding="utf-8")
                # butonat me figurë (p.sh. ikona e PDF-së) dhe korniza e dokumentit
                for n in dict.fromkeys(re.findall(r'<input[^>]+type="(?:image|submit)"[^>]*name="([^"]*MainContent[^"]+)"', t) + re.findall(r'<input[^>]+name="([^"]*MainContent[^"]+)"[^>]*type="(?:image|submit)"', t)):
                    r = s.post(u, data={**fushat(t), "__EVENTTARGET": "", "__EVENTARGUMENT": "", n + ".x": "5", n + ".y": "5", n: ""}, timeout=240)
                    x = ruaj(k, r, len(e["skedaret"]) + 1); e["hapat"].append(f"input {n} -> {r.status_code} {r.headers.get('Content-Type', '')} {len(r.content)}")
                    if x: e["skedaret"].append(x)
                for l in dict.fromkeys(re.findall(r'<(?:iframe|embed|object)[^>]+(?:src|data)="([^"]+)"', t, re.I)):
                    l = requests.compat.urljoin(u, html.unescape(l)); r = s.get(l, timeout=240); x = ruaj(k, r, len(e["skedaret"]) + 1)
                    e["hapat"].append(f"kornizë {l[:160]} -> {r.status_code} {r.headers.get('Content-Type', '')} {len(r.content)}")
                    if x: e["skedaret"].append(x)
                for teksti, obj in butonat(t)[:6]:
                    r = s.post(u, data={**fushat(t), "__EVENTTARGET": obj, "__EVENTARGUMENT": ""}, timeout=240)
                    x = ruaj(k, r, len(e["skedaret"]) + 1)
                    e["hapat"].append(f"{obj} [{teksti[:60]}] -> {r.status_code} {r.url} {r.headers.get('Content-Type', '')} {len(r.content)}")
                    if x: e["skedaret"].append(x)
                    elif r.url not in pare: pare.add(r.url); radha.append((r.url, r.text))
                    time.sleep(1)
                for l in dict.fromkeys(re.findall(r'(?:href|src|data)="([^"]+(?:\.pdf|\.zip|Download[^"]*|Handler[^"]*|ashx[^"]*))"', t, re.I)):
                    l = requests.compat.urljoin(u, html.unescape(l)); r = s.get(l, timeout=240); x = ruaj(k, r, len(e["skedaret"]) + 1)
                    e["hapat"].append(f"{l} -> {r.status_code} {r.headers.get('Content-Type', '')} {len(r.content)}")
                    if x: e["skedaret"].append(x)
        except Exception as x: e["gabimi"] = str(x)[:300]
        I[k] = e; print(k, len(e["skedaret"]), "skedarë", e.get("gabimi", ""), *e["hapat"], sep="\n  ")
    ix.write_text(json.dumps(I, ensure_ascii=False, indent=1), encoding="utf-8")

if __name__ == "__main__": main()
