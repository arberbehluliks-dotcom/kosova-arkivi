#!/usr/bin/env python3
"""Roja e platformës: mbledh në një raport të vetëm çdo problem që përndryshe kalon pa u vënë re
(hapa me continue-on-error, workflow që ndalojnë, lidhje të prishura, dokumente që nuk u arkivuan).
Hyrja: skedari JSON i ekzekutimeve (gh run list --json ...), opsional.
Dalja: Markdown në stdout; kodi 2 nëse ka probleme, 0 nëse jo (workflow-i nuk dështon prej tij).
Përdorim: python3 motor/roja.py [--ekzekutimet runs.json]"""
import argparse, json, re, sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

R = Path(__file__).resolve().parent.parent
# Sa ditë pa ekzekutim pranohen për workflow-t me orar (emri në GitHub -> ditë).
AFATI = {"Mbaj bazën e të dhënave aktive": 2, "Arkivo dokumentet": 2, "Përditëso të dhënat": 2, "Të dhënat ekonomike": 2, "Njoftimet": 2,
         "Kontrolli javor i faqes live": 8, "Kopja rezervë jashtë GitHub-it": 8}
# Gabime rrjeti (jo HTTP): serverët e GitHub nuk arrijnë faqen — zakonisht bllokim gjeografik, jo lidhje e prishur.
RRJETI = {"URLError", "TimeoutError", "pa pergjigje", "ConnectionResetError", "RemoteDisconnected"}

def lexo(p):
    try: return json.loads((R / p).read_text(encoding="utf-8"))
    except Exception: return None

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--ekzekutimet"); a = ap.parse_args()
    probleme, info = [], []
    tani = datetime.now(timezone.utc)

    # 1. Workflow-t: ekzekutimi i fundit i secilit dhe afati.
    if a.ekzekutimet and Path(a.ekzekutimet).exists():
        runs = json.loads(Path(a.ekzekutimet).read_text())
        fundit = {}
        for r in sorted(runs, key=lambda x: x["createdAt"], reverse=True):
            # «cancelled» = anuluar nga një ekzekutim më i ri (concurrency), jo dështim: kalohet te ekzekutimi i mëparshëm.
            if r.get("status") == "completed" and r.get("conclusion") != "cancelled": fundit.setdefault(r["workflowName"], r)
        for emri, r in sorted(fundit.items()):
            if r["conclusion"] not in ("success", "skipped", "neutral"):
                probleme.append(f"Workflow **{emri}** përfundoi me «{r['conclusion']}» ({r['createdAt'][:10]}): {r.get('url','')}")
        for emri, dite in AFATI.items():
            r = fundit.get(emri)
            if not r: probleme.append(f"Workflow **{emri}** nuk ka asnjë ekzekutim të fundit (orari mund të jetë çaktivizuar)"); continue
            kur = datetime.fromisoformat(r["createdAt"].replace("Z", "+00:00"))
            if tani - kur > timedelta(days=dite):
                probleme.append(f"Workflow **{emri}** nuk është ekzekutuar që nga {r['createdAt'][:10]} (pritet çdo {dite if dite > 2 else 1} ditë)")
        info.append(f"Workflow të kontrolluar: {len(fundit)}")
    else:
        info.append("Lista e ekzekutimeve nuk u dha: workflow-t nuk u kontrolluan")

    # 2. Motori: gabimet që continue-on-error i fsheh.
    log = (R / "data" / "motor.log").read_text(encoding="utf-8", errors="ignore") if (R / "data" / "motor.log").exists() else ""
    if "Traceback" in log: probleme.append("Motori ka një gabim programi (Traceback) te `data/motor.log`")
    il = R / "data" / "institucionet.log"
    if il.exists() and "Traceback" in il.read_text(encoding="utf-8", errors="ignore"): probleme.append("Leximi i institucioneve ka një gabim programi (Traceback) te `data/institucionet.log`")
    nd = lexo("data/ndryshime.json") or {}
    g = nd.get("gabime", [])
    if g:
        rr = [x for x in g if re.search(r"Connection refused|NewConnectionError|timed out|Max retries", x.get("gabim", ""))]
        if rr: probleme.append(f"Motori nuk arriti {len(rr)} burime zyrtare (lidhja refuzohet nga serverët e GitHub): " + ", ".join(sorted({x['burimi'] for x in rr})[:8]))
        if len(g) > len(rr): probleme.append(f"Motori: {len(g)-len(rr)} burime pa vlerë/me gabim tjetër: " + ", ".join(sorted({x['burimi'] for x in g if x not in rr})[:8]))

    # 3. Lidhjet e burimeve: ndaj të prishurat e vërteta nga ato të paarritshme nga GitHub.
    lr = lexo("data/lidhjet-raport.json") or {}
    pr = lr.get("te_prishura", []) if isinstance(lr.get("te_prishura"), list) else []
    # Lidhjet e kontrolluara me dorë (shfletues) — të njohura deri në skadim (30 ditë).
    njohura = {}
    for v in (lexo("data/lidhjet-verifikuara.json") or {}).get("lidhjet", []):
        try:
            if (tani.date() - datetime.fromisoformat(v["kontrolluar"]).date()).days <= 30: njohura[v["url"]] = v
        except Exception: pass
    ruajtur = {u for u, d in ((lexo("arkivi/dokumentet/indeksi.json") or {}).get("dokumentet") or {}).items() if isinstance(d, dict) and d.get("statusi") == "ruajtur"}
    kemi = [x for x in pr if isinstance(x.get("kodi"), int) and x["url"] in ruajtur and x["url"] not in njohura]
    if kemi: info.append(f"{len(kemi)} dokumente nuk u hapën te burimi në kontrollin e fundit, por kopja jonë është e ruajtur")
    vertet = [x for x in pr if isinstance(x.get("kodi"), int) and x["url"] not in njohura and x["url"] not in ruajtur]
    tnjohura = [x for x in pr if x["url"] in njohura]
    if tnjohura:
        info.append(f"{len(tnjohura)} lidhje të njohura (kontrolluar me shfletues, shih data/lidhjet-verifikuara.json): " +
                    "; ".join(f"{njohura[x['url']]['statusi']} — {x['url'][:60]}" for x in tnjohura[:8]))
    rrjeti = [x for x in pr if not isinstance(x.get("kodi"), int) and x["url"] not in njohura]
    if vertet:
        probleme.append(f"{len(vertet)} lidhje burimesh të prishura (404/500), kontrolloji dhe zëvendësoji me kopjen e arkivit:\n" +
                        "\n".join(f"  - `{x['kodi']}` {x['url']} ({', '.join(x['ku'])})" for x in vertet[:20]))
    if rrjeti:
        domenet = {}
        for x in rrjeti:
            d = re.sub(r"^https?://(www\.)?", "", x["url"]).split("/")[0]; domenet[d] = domenet.get(d, 0) + 1
        info.append(f"{len(rrjeti)} lidhje të paarritshme nga GitHub (jo domosdoshmërisht të prishura), kryesisht: " +
                    ", ".join(f"{d} ({n})" for d, n in sorted(domenet.items(), key=lambda t: -t[1])[:6]))
    if lr.get("data"): info.append(f"Kontrolli i lidhjeve: {lr['data']}, {lr.get('kontrolluar','?')} lidhje")

    # 4. Arkivi i dokumenteve.
    ix = lexo("arkivi/dokumentet/indeksi.json") or {}
    pm = ix.get("permbledhje", {})
    if pm.get("dështuar"): probleme.append(f"Arkivi: {pm['dështuar']} dokumente nuk u ruajtën (nga {pm.get('total_urla','?')}); shih `arkivi/dokumentet/indeksi.json`")
    if pm.get("pret hapësirë"): probleme.append(f"Arkivi është mbushur: {pm['pret hapësirë']} dokumente presin hapësirë (duhet vendim i pronarit për ruajtjen)")
    if pm.get("bajte"): info.append(f"Hapësira e arkivit: {pm['bajte'] // 10**6} nga {pm['kufiri'] // 10**6} MB")
    dr = [d for d in (lexo("data/dokumente-te-reja.json") or {}).get("dokumentet", []) if not d.get("lexuar")]
    if dr: info.append(f"{len(dr)} dokumente të reja presin leximin: " + "; ".join(d["institucioni"] + " – " + d["titulli"][:50] for d in dr[:6]))
    if pm: info.append(f"Arkivi: {pm.get('ruajtur','?')} dokumente të ruajtura")
    if pm.get("pret shikim"): info.append(f"{pm['pret shikim']} dokumente presin shikim, sepse mund të kenë emra banorësh (shih data/arkivi-perjashtuar.json)")
    ia = [u for u, d in (ix.get("dokumentet") or {}).items() if isinstance(d, dict) and d.get("marre_nga")]
    if ia: info.append(f"{len(ia)} dokumente erdhën nga Internet Archive, sepse faqja zyrtare refuzoi serverët e GitHub-it")

    kp = lexo("arkivi/dokumentet/kopja-publike.json") or {}
    kp = kp.get("kopjet", kp) if isinstance(kp, dict) else {}
    def vjeter(v):  # dështimi i parë i një dokumenti të ri zakonisht rregullohet në ekzekutimin pasues
        try: return (tani.date() - datetime.fromisoformat(v.get("gabim_qe_nga") or v.get("provuar")).date()).days >= 2
        except Exception: return True
    ph = sum(1 for v in kp.values() if isinstance(v, dict) and v.get("pret_hapesire"))
    if ph: info.append(f"{ph} dokumente ruhen vetëm në GitHub dhe Internet Archive: hapësira falas e Supabase është mbushur")
    pa = [f for f, v in kp.items() if isinstance(v, dict) and v.get("gabim") and vjeter(v)]
    ri = [f for f, v in kp.items() if isinstance(v, dict) and v.get("gabim") and not vjeter(v)]
    if ri: info.append(f"Kopja publike: {len(ri)} dokumente të reja presin ngarkimin (riprovohen në ekzekutimin e ardhshëm)")
    if pa: probleme.append(f"Kopja publike (Supabase): {len(pa)} dokumente nuk u ngarkuan (shembull: {pa[0]} — {kp[pa[0]]['gabim'][:60]}); dokumentet janë të ruajtura në GitHub")

    # 4b. Institucionet: faqe që nuk lexohen dhe faqe që lexohen por heshtin (mbi 45 ditë pa njoftim).
    ar = lexo("data/aktivitetet-raport.json") or {}
    bur = {b["id"]: b for b in (lexo("data/burime-aktivitetet.json") or {}).get("burimet", [])}
    emri = lambda i: bur.get(i, {}).get("emri", i)
    pal = [i for i in ar.get("pa_feed", []) if i in bur]
    njohur = [i for i in pal if "rikonstruktim" in bur[i].get("statusi", "")]
    dje = (tani - timedelta(days=1)).date().isoformat()
    sot_vetem = [i for i in pal if (ar.get("deshtime") or {}).get(i, "") > dje and i not in njohur]
    mins = [i for i in pal if bur[i]["lloji"] != "komune" and i not in njohur and i not in sot_vetem]
    if sot_vetem: info.append("Nuk u lexuan sot (provohen sërish nesër): " + ", ".join(emri(i) for i in sot_vetem))
    kom = [i for i in pal if bur[i]["lloji"] == "komune" and i not in sot_vetem]
    if mins: probleme.append("Njoftimet nuk lexohen nga: " + ", ".join(emri(i) for i in mins))
    if njohur: info.append("Faqja zyrtare në rikonstruktim (provohet çdo ditë): " + ", ".join(emri(i) for i in njohur))
    if kom: info.append("Komuna pa njoftime të lexueshme: " + ", ".join(emri(i) for i in kom))
    kuf = (tani - timedelta(days=45)).date().isoformat()
    hesht = [f"{emri(i)} ({d})" for i, d in sorted((ar.get("i_fundit") or {}).items(), key=lambda t: t[1]) if d < kuf and i in bur]
    if hesht: info.append(f"{len(hesht)} institucione pa njoftim të ri mbi 45 ditë (njoftimi i fundit): " + ", ".join(hesht[:15]))

    # 4c. Mbledhjet e Qeverisë që janë arkivuar, por ende nuk janë te lista e vendimeve në faqe.
    try:
        vd = lexo("data/vendimet.json")["rows"]; nr0, d0 = vd[0][0], datetime.strptime(vd[0][1], "%d.%m.%Y").date().isoformat()
        mb = [d for d in (lexo("data/dokumente-te-reja.json") or {}).get("dokumentet", []) if d.get("mbledhja") and d["data"] >= d0 and d["mbledhja"] != nr0 and not d.get("lexuar")]
        if mb: probleme.append("Vendime të Qeverisë që presin të shtohen në faqe: " + ", ".join(f"mbledhja {d['mbledhja']} ({d['data']})" for d in mb))
    except Exception as e: info.append("Kontrolli i mbledhjeve të Qeverisë nuk u bë: " + type(e).__name__)

    # 4d. FMN, Eurostat, BQE (rregull i pronarit 25.12.2026): vlera e re = duhet lexuar në burim dhe përditësuar në faqe.
    nk = (lexo("data/nderkombetare.json") or {}).get("serite", {})
    if nk:
        import nderkombetare
        for e_, i_, v_ in nderkombetare.te_reja(nk, lexo("data/nderkombetare-shqyrtuar.json") or {}):
            probleme.append(f"Shifër e re, {i_}: {e_}: " + ", ".join(f"{k} = {x}" for k, x in v_.items()) + ". Lexoje në burim, përditëso faqen, pastaj `python3 motor/nderkombetare.py --shqyrtuar`")
        pn = [s["emri"] + f" (që nga {s['gabim_qe_nga']})" for s in nk.values() if s.get("gabim")]
        if pn: info.append("Pa përgjigje nga institucionet ndërkombëtare, kontrolloji me kërkim: " + "; ".join(pn))

    # 4e. Tekstet e vjetruara (rregull i pronarit 2.1.2027): «Leximi ditor» i përditëson vetë; Roja njofton nëse mbeten.
    try:
        import vjeteruar
        vj = vjeteruar.gjej() + vjeteruar.faqja()
        if vj: (probleme if len(vj) > 10 else info).append(f"Tekste të vjetruara që presin «Leximin ditor»: {len(vj)} (" + ", ".join(x["kodi"] for x in vj[:12]) + ")")
    except Exception as e: probleme.append("Kontrolli i teksteve të vjetruara nuk u bë: " + type(e).__name__)

    # 5. Kontrolli i faqes live.
    kl = (R / "data" / "kontrolli-live.md")
    if kl.exists():
        for l in kl.read_text(encoding="utf-8").splitlines():
            if l.startswith("- ❌"): probleme.append("Faqja live: " + l[4:])

    print("# Roja e platformës\n")
    print(f"Kontrolluar: {tani:%Y-%m-%d %H:%M} UTC\n")
    print("## ❌ Probleme\n" if probleme else "## ✅ Asnjë problem\n")
    for p in probleme: print(f"- {p}")
    print("\n## Gjendja\n")
    for i in info: print(f"- {i}")
    return 2 if probleme else 0

if __name__ == "__main__":
    sys.exit(main())
