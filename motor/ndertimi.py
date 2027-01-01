#!/usr/bin/env python3
"""Ndërton site/index.html nga të dhënat në data/ (burimi i të vërtetës).

  python3 motor/ndertimi.py            -> fut të dhënat nga data/*.json në index.html
  python3 motor/ndertimi.py --kontrollo -> kontrollon që index.html përputhet me data/*.json

Skedarët:
  data/realizimi.json        -> var RZ    (statusi i secilit aktivitet, me burim)
  data/realizimi-matja.json  -> var RZM   (letër/terren dhe burimet e secilit vlerësim)
  data/aktivitetet-pkzh.json -> var PKZH  (aktivitetet e Planit Strategjik 2021-2025)
  data/observations.json     -> var D     (shifrat më të reja ekonomike; shih shifrat_e_faqes.py)
  data/pohimet-partive.json  -> var KM    (pohimet e partive te pyetësori "Kush e thotë?")

Faqja mbetet një skedar i vetëm (punon pa rrjet), por të dhënat ndryshohen te data/.
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shifrat_e_faqes, csp

R = pathlib.Path(__file__).resolve().parent.parent
HTML = R / "site" / "index.html"
SPEC = [  # (shenja, skedari, forma)
    ("RZ", R / "data" / "realizimi.json", "dict", "RZ"),
    ("RZM", R / "data" / "realizimi-matja.json", "json", "RZM"),
    ("PKZH", R / "data" / "aktivitetet-pkzh.json", "list", "PKZH"),
    ("PKK", R / "data" / "kodet-e-ndryshuara.json", "json", "PKK"),
    ("MNG", R / "data" / "plani-mungon.json", "mungon", "MNG"),   # sa aktivitete të planit mbeten për t'u lexuar, sipas ministrisë
    ("KM", R / "data" / "pohimet-partive.json", "line", "KM"),
    ("QL", R / "data" / "qellimet", "qell", "MGOAL"),
    ("KD", R / "data" / "komunat-dokumentet.json", "json", "KOMDOK"),
    ("KPV", R / "data" / "komunat-plani-veprimit.json", "json", "KPV"),
    ("SKP", R / "data" / "skzh-pkzh-2025-2027.json", "json", "SKP"),
    ("PRL", R / "data" / "projektligjet-2026-2028.json", "json", "PRL"),
    ("BES", R / "data" / "besimi-2026.json", "json", "BES"),
    ("SKT", R / "data" / "skzh-treguesit-2030.json", "json", "SKT"),
    ("CHG", R / "data" / "changes.json", "json", "CHG"),
    ("RJI", R / "data" / "rajonet-investimet-2024.json", "json", "RJI"),
    ("ARS", R / "data" / "arsimi-2025-26.json", "json", "ARS"),
    ("D", R / "data" / "observations.json", "shifrat", "D"),
    ("KBX", R / "data" / "komunat-buxheti-2026.json", "json", "KBX"),
    ("BEF", R / "data" / "be-fushat.json", "json", "BEF"),
    ("SLC", R / "data" / "jetesa-silc.json", "json", "SLC"),
    ("TEK", R / "data" / "komunat-teknologjia-2024.json", "json", "TEK"),
    ("MIG", R / "data" / "migrimi-2024.json", "json", "MIG"),
    ("GJN", R / "data" / "gjinia-2024.json", "json", "GJN"),
    ("GJP", R / "data" / "gjinia-2025.json", "json", "GJP"),
    ("TKP", R / "data" / "tik-2026.json", "json", "TKP"),
    ("PFX", R / "data" / "parashikimi-2027.json", "json", "PFX"),
    ("FKT", R / "data" / "pyetje-faktet.json", "json", "FKT"),
    ("PRJ", R / "data" / "parashikimi-popullsise.json", "json", "PRJ"),
    ("JOA", R / "data" / "joaktiviteti.json", "json", "JOA"),
    ("PQV", R / "data" / "pohimet-qeverise.json", "json", "PQV"),
    ("QAR", R / "data" / "qeveria-arritjet.json", "json", "QAR"),   # shifrat e vetë Qeverisë, të plota (faqja për hulumtues)
    ("QLX", R / "data" / "bilanci-interpretim.json", "json", "QLX"),
    ("NDQ", R / "data" / "ndryshimet-qeverise.json", "json", "NDQ"),
    ("JET", R / "data" / "komunat-jetesa-2024.json", "json", "JET"),
    ("KPU", R / "data" / "komunat-punesimi-2024.json", "json", "KPU"),
    ("MBX", R / "data" / "ministrite-buxheti-2026.json", "json", "MBX"),
    ("DGJ", R / "data" / "degjimet-publike-2025.json", "json", "DGJ"),
    ("PRF", R / "data" / "komunat-performanca-2025.json", "json", "PRF"),
    ("LIG", R / "data" / "ligjet-2026.json", "json", "LIG"),
    ("KAP", R / "data" / "komunat-kapitale-2025.json", "kap", "MAPKAP"),
]

def ngarko_qellimet(dosja):
    """data/qellimet/<ministria>.json -> {ministria: [[statusi, përmbledhja, [[burimi, lloji, gjetja, url], ...]], ...]}
    sipas rendit të qëllimeve te _hyrje.json; qëllim pa vlerësim = ["nd", "", []]."""
    hyrje = json.loads((dosja / "_hyrje.json").read_text(encoding="utf-8"))
    out = {}
    for k, v in hyrje.items():
        fp = dosja / (k + ".json")
        if not fp.exists():
            continue
        d = {q["qellimi"]: q for q in json.loads(fp.read_text(encoding="utf-8"))["qellimet"]}
        rows = []
        for q in v["qellimet"]:
            x = d.get(q)
            if not x:
                rows.append(["nd", "", []]); continue
            pr = [[b["burimi"], b["lloji"], b["gjetja"], b.get("url", "")] for b in x.get("prova", [])]
            st = x["status"]
            # rregulli: realizuar/vonesë/dështuar kërkon 2 burime nga lloje të ndryshme; ndryshe degradohet.
            # "ministria" dhe "biznes" (odat, investitorët) janë prova plotësuese: nuk e vendosin vetë statusin
            llojet = {b["lloji"] for b in x.get("prova", []) if b["lloji"] not in ("ministria", "biznes")}
            if st in ("done", "late", "fail") and len(llojet) < 2:
                st = "prog" if pr and llojet else "nd"
            if st == "prog" and not llojet:
                st = "nd"
            rows.append([st, x.get("permbledhje", ""), pr])
        out[k] = rows
    return out

def ser(v, forma, name):
    # «</script» ose «<!--» brenda të dhënave nuk guxon ta mbyllë skriptin
    j = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "\\u003c!--")
    if forma == "dict":
        return "var %s = {\n%s\n};" % (name, ",\n".join("  %s: %s" % (j(k), j(x)) for k, x in v.items()))
    if forma == "list":
        return "var %s = [\n%s\n];" % (name, ",\n".join("  " + j(x) for x in v))
    if forma == "qell":
        return "var %s = {\n%s\n};" % (name, ",\n".join("  %s: %s" % (j(k), j(x)) for k, x in v.items()))
    return "var %s = %s;" % (name, j(v))

def blloku(s, shenja):
    m = re.search(r"/\*@@%s-START\*/\n(.*?)\n/\*@@%s-END\*/" % (shenja, shenja), s, re.S)
    return m

def main():
    s = HTML.read_text(encoding="utf-8")
    kontroll = "--kontrollo" in sys.argv
    gabim = 0
    for shenja, fp, forma, name in SPEC:
        data = ngarko_qellimet(fp) if forma == "qell" else json.loads(fp.read_text(encoding="utf-8"))
        m = blloku(s, shenja)
        if not m:
            print("MUNGON shenja", shenja); sys.exit(2)
        if forma == "kap":
            data = {k: {"b": v["buxheti_final"], "s": v["shpenzuar"], "p": v["pct_raportuar"] or v["pct"], "u": v["burimi"], "n": v["shenim"], **({"g": v["gjyqesore"]} if v.get("gjyqesore") else {})} for k, v in data["rreshtat"].items()}
        if forma == "mungon":   # MZHR është lexuar me kodet DZHR
            ka = {x[0] for x in json.loads((R / "data" / "aktivitetet-pkzh.json").read_text(encoding="utf-8"))}
            nr = {}
            for x in data["aktivitetet"]:
                if x["i"] != "MZHR" and x["i"] + " " + x["k"] not in ka: nr[x["i"]] = nr.get(x["i"], 0) + 1
            data = dict(sorted(nr.items()))
        if forma == "shifrat":
            data = shifrat_e_faqes.ndreq(json.loads(m.group(1)[len("var D = "):-1]), data, json.loads((R / "data" / "series.json").read_text(encoding="utf-8")))
        new = ser(data, forma, name)
        if kontroll:
            if m.group(1) != new:
                print("NUK PËRPUTHET:", shenja); gabim += 1
            continue
        s = s[:m.start(1)] + new + s[m.end(1):]
    rz = json.loads((R / "data" / "realizimi.json").read_text(encoding="utf-8"))
    rzm = json.loads((R / "data" / "realizimi-matja.json").read_text(encoding="utf-8"))["aktivitetet"]
    mung = sorted(set(rz) - set(rzm))
    if mung:
        print("MUNGON lloji/burimet te realizimi-matja.json për:", ", ".join(mung)); gabim += 1
        if not kontroll: sys.exit(1)
    if kontroll:
        for f in csp.te_gjitha(True):
            print("VULA E KODIT (CSP) NUK PËRPUTHET:", f); gabim += 1
        print("OK" if not gabim else "Ka mospërputhje: ekzekuto motor/ndertimi.py"); sys.exit(1 if gabim else 0)
    HTML.write_text(s, encoding="utf-8"); csp.te_gjitha()
    print("U ndërtua", HTML)

if __name__ == "__main__":
    main()
