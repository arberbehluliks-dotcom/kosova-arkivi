#!/usr/bin/env python3
"""Kërkimi në dokumente pa AI dhe pa çelës: ndërton indeksin statik te site/kerkimi/ nga dokumentet e arkivuara.
Faqja e kërkon vetëm në shfletues (asgjë nuk dërgohet askund). Përdorim: python3 motor/ndertimi_kerkimit.py
Skedarët: meta.json (dokumentet), i/NN.json (64 kovë me lista të pasazheve sipas rrënjës së fjalës), p/NNN.json (tekstet e pasazheve, nga 100)."""
import json, re, sys, zlib, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from ndertimi_indeksit import pasazhet, norm

R = Path(__file__).resolve().parent.parent
OUT = R / "site" / "kerkimi"
KOVA, NGA = 64, 100
STOP = set("a e i u te ne me nga per ka kane jane eshte si sa kur ku qe dhe ose nje se do po jo por ky kjo keto ato ata ai ajo mbi nen pas para deri tek prej ishte duke edhe vet mund duhet dy tre ish i ky ka ket sipas gjate nese apo kete vetem shume mjaft cdo".split())

def rrenja(t):
    return t[:5] if len(t) >= 6 else t[:4] if len(t) == 5 else t

def rrenjat(tekst):
    out = set()
    for t in re.findall(r"[a-z0-9]+", norm(tekst)):
        if len(t) < 3 or t in STOP: continue
        out.add(rrenja(t))
    return out

def cilesore(t):
    pa = re.sub(r"\s", "", t)
    if len(pa) < 200: return False
    shk = sum(c.isalpha() for c in pa)
    fjale = re.findall(r"[^\W\d_]{3,}", t)
    return shk / len(pa) >= 0.6 and len(fjale) >= 25

def main():
    kopje = json.loads((R / "arkivi" / "dokumentet" / "kopja-publike.json").read_text(encoding="utf-8")); kopje = kopje.get("kopjet", kopje)
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT / "i").mkdir(parents=True); (OUT / "p").mkdir()
    dok, dokid, pas, post = [], {}, [], {}
    for url, v, nr, t in pasazhet():
        if not cilesore(t): continue
        if url not in dokid:
            dokid[url] = len(dok)
            dok.append([v.get("titulli") or url, url, v.get("grupi") or "", (v.get("skedari") or "") if (kopje.get(v.get("skedari")) or {}).get("url") else ""])
        pid = len(pas); pas.append([dokid[url], nr, t])
        for r in rrenjat(t): post.setdefault(r, []).append(pid)
    for k in range(0, len(pas), NGA):
        (OUT / "p" / f"{k // NGA}.json").write_text(json.dumps(pas[k:k + NGA], ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    kova = [dict() for _ in range(KOVA)]
    for r, L in post.items():
        if len(L) > max(3000, len(pas) // 10): continue  # fjalë shumë të zakonshme (mbi 10% e pasazheve); kufiri rritet me arkivin (24.12.2026: «politika» doli nga indeksi kur kaloi 3000)
        d, prev = [], 0
        for x in L: d.append(x - prev); prev = x
        kova[zlib.crc32(r.encode()) % KOVA][r] = d
    for i, b in enumerate(kova):
        (OUT / "i" / f"{i}.json").write_text(json.dumps(b, separators=(",", ":"), sort_keys=True), encoding="utf-8")
    (OUT / "meta.json").write_text(json.dumps({"n": len(pas), "nga": NGA, "kova": KOVA, "dok": dok}, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    tot = sum(f.stat().st_size for f in OUT.rglob("*.json"))
    print(f"dokumente: {len(dok)}, pasazhe: {len(pas)}, fjalë: {len(post)}, madhësia: {tot/1e6:.1f} MB")

if __name__ == "__main__":
    main()
