#!/usr/bin/env python3
"""Ndërton indeksin e pasazheve nga dokumentet e arkivuara për «Pyete Kosovën» (AI mbi dokumentet).
Përdorim:
  python3 motor/ndertimi_indeksit.py --statistika            # vetëm numëron
  python3 motor/ndertimi_indeksit.py --dalja /tmp/pasazhet.jsonl
  SUPABASE_URL=... SUPABASE_SERVICE_KEY=... python3 motor/ndertimi_indeksit.py --ngarko   # vetëm nga workflow-i, çelësi nuk futet kurrë në depo
Çdo pasazh: dokumenti (titulli, lidhja origjinale, grupi), faqja, teksti, teksti i normalizuar për kërkim (ë→e, ç→c)."""
import argparse, json, os, re, sys, hashlib, urllib.request
from pathlib import Path

R = Path(__file__).resolve().parent.parent
D = R / "arkivi" / "dokumentet"
MAX, MIN = 1200, 200  # shkronja për pasazh

def norm(s):
    s = s.lower().replace("ë", "e").replace("ç", "c")
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s%.,€/-]", " ", s)).strip()

def tekst_i_dokumentit(v):
    """Teksti i lexueshëm; nëse jo, OCR-ja me rrotullim (.ocr2.txt) kur ekziston."""
    p = D / v["teksti"] if v.get("teksti") else None
    t = p.read_text(encoding="utf-8", errors="ignore") if p and p.exists() else ""
    if v.get("tekst_i_lexueshem") is False or len(t.strip()) < 500:
        pdf = D / v["skedari"]
        o = Path(str(pdf) + ".ocr2.txt")
        if o.exists():
            t = o.read_text(encoding="utf-8", errors="ignore")
    return t

def pasazhet():
    idx = json.loads((D / "indeksi.json").read_text(encoding="utf-8"))["dokumentet"]
    for url, v in sorted(idx.items()):
        if v.get("statusi") != "ruajtur": continue
        t = tekst_i_dokumentit(v)
        if len(t.strip()) < 500: continue
        for nr, faqe in enumerate(t.split("\f"), 1):
            fq = re.sub(r"[ \t]+", " ", faqe).strip()
            if len(fq) < MIN: continue
            # ndaj faqen në pasazhe në kufij paragrafësh
            buf = ""
            for par in re.split(r"\n\s*\n", fq):
                if buf and len(buf) + len(par) > MAX:
                    yield url, v, nr, buf.strip(); buf = ""
                buf += par + "\n\n"
                while len(buf) > MAX * 1.6:  # paragraf shumë i gjatë
                    yield url, v, nr, buf[:MAX].strip(); buf = buf[MAX:]
            if len(buf.strip()) >= MIN: yield url, v, nr, buf.strip()

def rresht(url, v, nr, t):
    return {"id": hashlib.sha1(f"{url}|{nr}|{t[:80]}".encode()).hexdigest()[:20], "dok_url": url, "titulli": v.get("titulli") or url,
            "grupi": v.get("grupi") or "", "faqja": nr, "teksti": t, "norm": norm(t)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--statistika", action="store_true"); ap.add_argument("--dalja"); ap.add_argument("--ngarko", action="store_true")
    a = ap.parse_args()
    n = dok = 0; kaluar = set(); batch = []
    out = open(a.dalja, "w", encoding="utf-8") if a.dalja else None
    base = os.environ.get("SUPABASE_URL", "").rstrip("/"); key = os.environ.get("SUPABASE_SERVICE_KEY", "")
    if a.ngarko and not (base and key): sys.exit("Mungon SUPABASE_URL ose SUPABASE_SERVICE_KEY")
    def dergo(b):
        rq = urllib.request.Request(base + "/rest/v1/pasazhet?on_conflict=id", data=json.dumps(b).encode(), method="POST",
            headers={"apikey": key, "Authorization": "Bearer " + key, "Content-Type": "application/json", "Prefer": "resolution=merge-duplicates,return=minimal"})
        urllib.request.urlopen(rq, timeout=60).read()
    for url, v, nr, t in pasazhet():
        r = rresht(url, v, nr, t); n += 1; kaluar.add(url)
        if out: out.write(json.dumps(r, ensure_ascii=False) + "\n")
        if a.ngarko:
            batch.append(r)
            if len(batch) >= 200: dergo(batch); batch = []
    if batch: dergo(batch)
    print(f"dokumente: {len(kaluar)}, pasazhe: {n}")

if __name__ == "__main__":
    main()
