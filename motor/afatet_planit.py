#!/usr/bin/env python3
"""Afatet e aktiviteteve nga PDF-ja e planit 2021–2025: python3 motor/afatet_planit.py 30 47 [MPB]
Titujt e tremujorëve merren GJITHMONË nga faqja e fundit që i ka (kolonat ndryshojnë nga ministria në ministri).
24.12.2026: kolona fikse, të matura te MINT-i, jepnin te MPB-ja afate një tremujor të gabuara; i kapi rishikuesi para publikimit."""
import pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
PDF = R / "arkivi/dokumentet/kryeministri.rks-gov.net/Plani-Strategjik-dhe-Operacional-54bf7366.pdf"
VITET = ["2021T2", "2021T3", "2021T4"] + [f"{v}T{t}" for v in range(2022, 2026) for t in (1, 2, 3, 4)]
def fjalet(f):
    s = subprocess.run(["pdftotext", "-bbox", "-f", str(f), "-l", str(f), str(PDF), "-"], capture_output=True, text=True).stdout
    return [(float(a), float(b), float(c), float(d), t) for a, b, c, d, t in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', s)]
def kolonat(f):
    while f > 0:
        q = sorted((w[0] + w[2]) / 2 for w in fjalet(f) if re.fullmatch(r"Q[1-4]", w[4]))
        if len(q) == 19: return q
        f -= 1
    raise SystemExit("nuk u gjet titulli i tremujorëve")
def afatet_pa_vija(f1, f2):
    """[(faqja, kodi, tremujori i parë, tremujori i fundit, sa shenja)]"""
    dalja = []
    for f in range(f1, f2 + 1):
        W = fjalet(f); xs = kolonat(f)
        K = [w for w in W if re.fullmatch(r"\d\.\d{1,2}\.\d{1,2}\.?", w[4]) and w[2] < xs[0]]
        if not K: continue
        maj = [w for w in K if any(abs(w[2] - v[2]) < 16 for v in K if v is not w)] or K
        maj.sort(key=lambda w: w[1])
        for i, k in enumerate(maj):
            lart = (maj[i-1][1] + k[1]) / 2 if i else k[1] - 15
            posht = (maj[i+1][1] + k[1]) / 2 if i + 1 < len(maj) else k[1] + 20
            q = sorted(min(range(19), key=lambda j: abs(xs[j] - (w[0] + w[2]) / 2)) for w in W if w[4] == "1" and lart <= (w[1] + w[3]) / 2 < posht and xs[0] - 8 <= (w[0] + w[2]) / 2 <= xs[-1] + 8)
            if q: dalja.append((f, k[4].rstrip("."), VITET[q[0]], VITET[q[-1]], len(q)))
    return dalja
def afatet(f1, f2):
    """Rreshti i çdo kodi merret nga vijat e tabelës në PDF (24.12.2026: pa to, shenjat e ZKM 2.3.7 i shkonin rreshtit sipër).
    Pa pdfplumber kthehet te mënyra e vjetër; kodet pa shenja shfaqen me ⚠."""
    try: import pdfplumber
    except ImportError: return afatet_pa_vija(f1, f2)
    dalja = []
    with pdfplumber.open(PDF) as pdf:
        for f in range(f1, f2 + 1):
            pg = pdf.pages[f - 1]; W = fjalet(f); xs = kolonat(f)
            H = [(e["top"], e["x0"], e["x1"]) for e in pg.edges if e["orientation"] == "h"]
            K = [w for w in W if re.fullmatch(r"\d\.\d{1,2}\.\d{1,2}\.?", w[4]) and w[2] < xs[0]]
            for k in sorted(K, key=lambda w: w[1]):
                cx, cy = (k[0] + k[2]) / 2, (k[1] + k[3]) / 2
                v = [t for t, a, b in H if a - 1 <= cx <= b + 1]
                lart = max((t for t in v if t <= cy + 1), default=0); posht = min((t for t in v if t > cy + 1), default=float(pg.height))
                q = sorted(min(range(19), key=lambda j: abs(xs[j] - (w[0] + w[2]) / 2)) for w in W if w[4] == "1" and lart - 0.5 <= (w[1] + w[3]) / 2 < posht and xs[0] - 8 <= (w[0] + w[2]) / 2 <= xs[-1] + 8)
                if q: dalja.append((f, k[4].rstrip("."), VITET[q[0]], VITET[q[-1]], len(q)))
    return dalja
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2]); pr = sys.argv[3] + " " if len(sys.argv) > 3 else ""
    D = afatet(a, b)
    for f, k, t1, t2, n in D: print(f"f. {f} | {pr}{k} | {t1} … {t2} | {n}")
    # 24.12.2026: te ZKM 2.3.7 shenjat i shkuan rreshtit sipër (2.3.6) pa asnjë njoftim; kodet pa shenja shihen gjithmonë në imazh, bashkë me fqinjin sipër.
    gjetur = {(f, k) for f, k, *_ in D}
    for f in range(a, b + 1):
        x0 = kolonat(f)[0]
        for w in sorted((w for w in fjalet(f) if re.fullmatch(r"\d\.\d{1,2}\.\d{1,2}\.?", w[4]) and w[2] < x0), key=lambda w: w[1]):
            if (f, w[4].rstrip(".")) not in gjetur: print(f"f. {f} | {pr}{w[4].rstrip('.')} | ⚠ PA SHENJA: shih imazhin e faqes")
