"""Botimet e ASK-së: hap faqen zyrtare «Releases» (ndërtohet me JavaScript), ruan listën e njoftimeve
dhe tekstin e dokumenteve për tregun e punës. Faqja ndjek vetëm adresat që i jep vetë ASK-ja."""
import json, re, subprocess, sys, tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urljoin

R = Path(__file__).resolve().parents[1]
BAZA = "https://ask.rks-gov.net/Releases"
PUNA = re.compile(r"fuqis[ëe]\s+pun[ëe]tore|tregu\w*\s+(i|të|e)\s+pun[ëe]s|labou?r force", re.I)


def pastro(t):
    return re.sub(r"\s+", " ", t or "").strip()


def lidhjet(faqe):
    return faqe.evaluate("""() => [...document.querySelectorAll('a[href]')].map(a => {
        const k = a.closest('li,tr,article,.card,.row,div') || a;
        return [a.textContent, a.href, k.textContent.slice(0, 300)] })""")


def hap(faqe, u):
    """Faqja e ASK-së mban lidhje të hapura, prandaj «networkidle» nuk arrihet kurrë: pritet derisa të dalin lidhjet."""
    faqe.goto(u, wait_until="domcontentloaded", timeout=120000)
    for _ in range(20):
        faqe.wait_for_timeout(1500)
        if faqe.locator("a[href*='/Details/'], a[href*='askapi']").count() > 3: break
    faqe.wait_for_timeout(2500)


def main():
    from playwright.sync_api import sync_playwright
    dal, regj = R / "data" / "ask-botimet.json", R / "debug" / "ask"
    regj.mkdir(parents=True, exist_ok=True)
    pergjigjet = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        f = b.new_page(locale="sq-AL")

        def ruaj(r):
            if "json" in (r.headers.get("content-type") or ""):
                try: pergjigjet.append((r.url, r.text()))
                except Exception: pass
        f.on("response", ruaj)
        hap(f, BAZA)
        lista = {}
        for t, u, k in lidhjet(f):
            if "/Releases/Details/" in u: lista[u] = pastro(t if len(pastro(t)) > 12 else k)
        (regj / "releases.txt").write_text(f.inner_text("body"), encoding="utf-8")
        (regj / "api.txt").write_text("\n\n".join(u + "\n" + t[:6000] for u, t in pergjigjet), encoding="utf-8")
        gjetur = []
        for u, t in lista.items():
            if not PUNA.search(t): continue
            hap(f, u)
            dok = sorted({urljoin(u, h) for _, h, _ in lidhjet(f) if re.search(r"askapi\.rks-gov\.net/Custom/|\.pdf$", h, re.I)})
            nr = u.rstrip("/").rsplit("/", 1)[-1]
            (regj / f"{nr}.txt").write_text(f.inner_text("body"), encoding="utf-8")
            for i, d in enumerate(dok[:6]):
                try:
                    r = f.request.get(d, timeout=90000)
                    if not r.ok or not r.body().startswith(b"%PDF"): continue
                    with tempfile.NamedTemporaryFile(suffix=".pdf") as tf:
                        tf.write(r.body()); tf.flush()
                        subprocess.run(["pdftotext", "-layout", tf.name, str(regj / f"{nr}-{i}.txt")], check=False)
                except Exception as e: print("dokumenti:", d, str(e)[:120])
            gjetur.append({"titulli": t, "url": u, "dokumentet": dok})
        b.close()
    if not lista:
        print("teksti i faqes:", (regj / "releases.txt").read_text(encoding="utf-8")[:1500]); print("API:", [u for u, _ in pergjigjet][:15])
    if not lista: print("ASK: lista doli bosh; skedari i vjetër mbetet"); return 1
    dal.write_text(json.dumps({"perditesuar": date.today().isoformat(), "burimi": BAZA, "tregu_i_punes": gjetur,
                               "njoftimet": [{"titulli": t, "url": u} for u, t in lista.items()]}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("ASK:", len(lista), "njoftime,", len(gjetur), "për tregun e punës")
    return 0


if __name__ == "__main__":
    sys.exit(main())
