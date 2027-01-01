#!/usr/bin/env python3
"""Ndërton data/programet-teksti.json: teksti i programeve të partive, faqe për faqe, për kërkimin te faqja e partive.
Burimi janë vetëm dokumentet e arkivuara. «f.» është faqja e PDF-së; te VV-ja (faqe interneti) është titulli i seksionit."""
import json, pathlib, re, subprocess
R = pathlib.Path(__file__).resolve().parent.parent; D = R / "arkivi" / "dokumentet"
def past(t):
    t = re.sub(r"(\w)-\n(\w)", r"\1\2", t); t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"PROGRAMI POLITIK I LIDHJES DEMOKRATIKE TË KOSOVËS|PROGRAMI ELEKTORAL 2025|RRUGA E RE për Kosovën", "", t).strip()
    return re.sub(r"^\d{1,3} | \d{1,3}$", "", t).strip()
def pdf(p, pa=()):   # pa = faqet e përmbajtjes, pa tekst të vetin
    t = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True, check=True).stdout
    return [[i + 1, past(x)] for i, x in enumerate(t.split("\f")) if len(past(x)) > 60 and i + 1 not in pa]
def pa_tituj(t):
    """Titujt me shkronja të mëdha dhe mbeturinat e fotove hiqen nga leximi optik; teksti i zotimit mbetet i plotë."""
    w, o, i = t.split(), [], 0
    madh = lambda x: x != "¶" and not re.search(r"[a-zëç]", x)
    while i < len(w):
        j = i
        while j < len(w) and madh(w[j]): j += 1
        r = w[i:j]
        if sum(len(re.sub(r"[^A-ZËÇ]", "", x)) >= 4 for x in r) >= 1 and len(r) >= 2:
            o.append("¶"); o += [r[-1]] if r[-1].strip(",") == "LDK" else []; i = j
        elif r: o += r; i = j
        else: o.append(w[i]); i += 1
    nis = next((k for k in range(len(o)) if sum(len(re.sub(r"[^A-Za-zëçËÇ]", "", x)) for x in o[k:k + 6]) >= 22 and len(o[k]) > 2), 0)
    return re.sub(r"(¶ ?)+", "¶ ", " ".join(o[nis:])).strip(" ¶")
def ldk113():
    x = re.split(r"=== faqja (\d+) ===", (D / "lidhjademokratike.eu" / "113_ZOTIMET_LDK_BOOKLET-60304b1a.ocr2.txt").read_text(encoding="utf-8")); o = []
    for i in range(1, len(x), 2):
        t = x[i + 1]
        t = re.sub(r"\bKOSOVA ?- ?(SHTET|DESTINACION)[^\n]*", "", t); t = re.sub(r"= +(?=\d)", " ¶ ", t); t = re.sub(r"[~|=_—–]+|7~|-—", " ", t); t = past(t)
        # gabimet e përsëritura të leximit optik, të kontrolluara me faqet e PDF-së
        for a, b in ((r"G?€do\b|\bGdo\b|(?<!\w)do (?=çift|fëmijë|familje|mjek|pensionist)", "Çdo"), (r"\bPages\b", "Paqes"), (r"\bcdo\b", "çdo"), (r"\bgë\b", "që"), (r"\bcfarë\b", "çfarë"), (r"\bcmim", "çmim"), (r"cçmim", "çmim"), (r"\bcift", "çift"), (r"vjeg\b", "vjeç"), (r"\bvier", "vler"), (r"bujg", "bujq"), (r"fugiz", "fuqiz"), (r"efig", "efiç"), (r"vegan", "veçan"), (r"vegantë", "veçantë"), (r"mirëgen", "mirëqen"), (r"përfagës", "përfaqës"), (r"gytetar", "qytetar"), (r"gëllim", "qëllim"), (r"garkullim", "qarkullim"), (r"ushgim", "ushqim"), (r"gjygës", "gjyqës"), (r"\bcerdhe", "çerdhe"), (r"\bCerdhe", "Çerdhe"), (r"gerdhe", "çerdhe"), (r"gështje|\bcështje", "çështje"), (r"&është", "është"), (r"Lajgak", "Lajçak"), (r"Trepga|Trepgë", "Trepça"), (r"shogëri", "shoqëri"), (r"gendr", "qendr"), (r"vjecar", "vjeçar"), (r"vilerë", "vlerë"), (r"gëndr", "qëndr"), (r"\bMied", "Mjed"), (r"\bcmuar", "çmuar"), (r"në fui që", "në fuqi që"), (r"\bAl-së", "AI-së"), (r"qëi\b", "që i"), (r"gëi\b", "që i")): t = re.sub(a, b, t)
        t = pa_tituj(t)
        if int(x[i]) > 3 and len(t) > 90 and sum(c.isalpha() or c == " " for c in t) / len(t) > .86: o.append([int(x[i]), t])
    return o
def vv():
    t = (D / "vetevendosje.ch" / "vv-zotimet-siguri-dhe-begati-2025.txt").read_text(encoding="utf-8").split("\n\n", 1)[1]
    o, s, b = [], "Letra", []
    def mbyll():
        if b and len(" ".join(b)) > 40: o.append([s, past("\n".join(b))])
        b.clear()
    for l in (x.strip() for x in t.split("\n")):
        if not l: continue
        m = re.match(r"^\d+\. ([^a-zëç]{4,})$", l)
        if m: mbyll(); s = m.group(1).capitalize(); continue
        if l.isupper() and len(l) < 70: mbyll(); s = "Letra" if l in ("SIGURIA", "BEGATIA") else l.capitalize(); continue
        b.append(l if re.search(r"[.;:,!?]$", l) else l + ".")
    mbyll(); return o
def main():
    L = "https://lidhjademokratike.eu/wp-content/uploads/"
    out = {"pershkrim": "Teksti i programeve të partive për kërkim. Burimi: dokumentet e arkivuara të vetë partive. Gjetja e një fjale nuk do të thotë vetvetiu premtim.", "azhurnuar": "2027-01-01", "dok": [
        {"p": "AAK", "t": "Programi Zgjedhor 2026–2029", "u": "https://cdnc.heyzine.com/files/uploaded/v3/ca936ed5450348262d5fdc4e959a33c618400298.pdf", "f": pdf(next((D / "cdnc.heyzine.com").glob("*.pdf")), (2, 3))},
        {"p": "LDK", "t": "113 zotimet, 2026", "u": L + "113_ZOTIMET_LDK_BOOKLET.pdf", "ocr": 1, "f": ldk113()},
        {"p": "LDK", "t": "Programi Politik, dhjetor 2024", "u": L + "Programi_Botimi-i-trete.pdf", "f": pdf(next((D / "lidhjademokratike.eu").glob("Programi_*.pdf")), (34, 35, 36))},
        {"p": "PDK", "t": "Programi Elektoral 2025", "u": "https://pdk.info/wp-content/uploads/2026/06/pdk-programi-elektoral.pdf", "f": pdf(next((D / "pdk.info").glob("*.pdf")), (2,))},
        {"p": "VV", "t": "Zotimet: Siguri dhe Begati, 2025", "u": "https://vetevendosje.ch/programi-vv/", "f": vv()}]}
    fp = R / "data" / "programet-teksti.json"; fp.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    for d in out["dok"]: print(d["p"], d["t"], len(d["f"]), "pjesë", sum(len(x[1]) for x in d["f"]))
    print(fp.stat().st_size)
if __name__ == "__main__": main()
