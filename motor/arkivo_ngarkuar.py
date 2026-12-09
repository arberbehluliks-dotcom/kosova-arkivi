#!/usr/bin/env python3
"""Arkivon skedarët që i ka dhënë vetë përdoruesi (jo nga URL): kopjon në arkivi/dokumentet/ngarkuar/ dhe i shton në indeks."""
import hashlib, json, os, re, shutil, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arkivo
src, dst = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(dst, "ngarkuar"), exist_ok=True)
ixp = os.path.join(dst, "indeksi.json")
ix = json.load(open(ixp, encoding="utf8")) if os.path.exists(ixp) else {"pershkrim": "", "dokumentet": {}}
D = ix["dokumentet"]
sot = datetime.date.today().isoformat()
for f in sorted(os.listdir(src)):
    m = re.match(r"^[0-9a-f]{8}-(.+\.(pdf|docx?|xlsx?|pptx?))$", f, re.I)
    if not m:
        continue
    emri, lloji = m.group(1), m.group(2).lower()
    b = open(os.path.join(src, f), "rb").read()
    sha = hashlib.sha256(b).hexdigest()
    rel = "ngarkuar/" + emri
    shutil.copyfile(os.path.join(src, f), os.path.join(dst, rel))
    tx = arkivo.tekst_pdf(os.path.join(dst, rel)) if lloji == "pdf" else arkivo.tekst_ooxml(os.path.join(dst, rel), lloji)
    txs = ""
    if tx.strip():
        txs = rel.rsplit(".", 1)[0] + ".txt"
        open(os.path.join(dst, txs), "w", encoding="utf8").write(tx)
    D["ngarkuar:" + emri] = {"statusi": "ruajtur", "skedari": rel, "teksti": txs, "bajte": len(b), "sha256": sha, "arkivuar": sot,
                              "kontrolluar": sot, "grupi": "ngarkuar-nga-përdoruesi", "titulli": emri, "lloji": lloji,
                              "tekst_i_lexueshem": bool(txs), "versione": []}
ix["permbledhje"] = {k: sum(1 for v in D.values() if v.get("statusi") == k) for k in ("ruajtur", "dështuar", "tepër i madh", "jo-dokument")}
json.dump(ix, open(ixp, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print("Ngarkuar:", sum(1 for k in D if k.startswith("ngarkuar:")))
