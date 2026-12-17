#!/usr/bin/env python3
"""OCR i PDF-ve të skanuara me korrigjim automatik të rrotullimit (0/90/180/270).
Përdorim: python3 motor/ocr_rrotullim.py <pdf> [<pdf> ...]  → shkruan <pdf>.ocr2.txt
Tesseract ka vetëm anglisht: ë del si é, ç si ¢; normalizohen në fund. Teksti mbetet «pa verifikuar»."""
import sys, subprocess, tempfile, os, re, shutil
from PIL import Image
FJALE = {"të","e","dhe","për","në","i","me","së","nga","është","që","ka","për","komunës","komuna","kryetarit","drejtoria","projekti","vitin","2026","2025"}
def tess(img, psm="6"):
    return subprocess.run(["tesseract", img, "-", "--psm", psm, "-l", "eng"], capture_output=True, text=True).stdout
def pikë(t):
    w = re.findall(r"[A-Za-zÀ-ÿ]+", t.lower().replace("é","e"))
    return sum(1 for x in w if x in {"te","e","dhe","per","ne","i","me","se","nga","eshte","qe","ka","komunes","komuna","kryetarit","drejtoria","projekti","vitin"})
def normalizo(t):
    return t.replace("é","ë").replace("¢","ç").replace("€é","€")
def faqe(png):
    im = Image.open(png)
    small = im.copy(); small.thumbnail((900, 900))
    best, bt = -1, 0
    for ang in (0, 90, 180, 270):
        tmp = png + f".r{ang}.png"; small.rotate(-ang, expand=True).save(tmp)
        s = pikë(tess(tmp)); os.remove(tmp)
        if s > best: best, bt = s, ang
        if ang == 0 and s >= 25: break          # faqja është drejt
    if bt: im = im.rotate(-bt, expand=True); im.save(png)
    return normalizo(tess(png))
def pdf(p):
    d = tempfile.mkdtemp()
    try:
        subprocess.run(["pdftoppm", "-r", "170", "-png", p, d + "/p"], check=True)
        out = []
        for f in sorted(os.listdir(d)):
            out.append(f"\n\n=== faqja {int(re.findall(r'(\d+)\.png', f)[0])} ===\n" + faqe(os.path.join(d, f)))
        open(p[:-4] + ".ocr2.txt", "w", encoding="utf8").write("".join(out))
    finally:
        shutil.rmtree(d, ignore_errors=True)
if __name__ == "__main__":
    for p in sys.argv[1:]:
        pdf(p); print("OK", p, flush=True)
