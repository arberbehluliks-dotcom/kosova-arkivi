#!/usr/bin/env python3
"""Ndërton site/index.html nga të dhënat në data/ (burimi i të vërtetës).

  python3 motor/ndertimi.py            -> fut të dhënat nga data/*.json në index.html
  python3 motor/ndertimi.py --kontrollo -> kontrollon që index.html përputhet me data/*.json

Skedarët:
  data/realizimi.json        -> var RZ    (statusi i secilit aktivitet, me burim)
  data/aktivitetet-pkzh.json -> var PKZH  (aktivitetet e Planit Strategjik 2021-2025)
  data/pohimet-partive.json  -> var KM    (pohimet e partive te pyetësori "Kush e thotë?")

Faqja mbetet një skedar i vetëm (punon pa rrjet), por të dhënat ndryshohen te data/.
"""
import json, re, sys, pathlib

R = pathlib.Path(__file__).resolve().parent.parent
HTML = R / "site" / "index.html"
SPEC = [  # (shenja, skedari, forma)
    ("RZ", R / "data" / "realizimi.json", "dict", "RZ"),
    ("PKZH", R / "data" / "aktivitetet-pkzh.json", "list", "PKZH"),
    ("KM", R / "data" / "pohimet-partive.json", "line", "KM"),
]

def ser(v, forma, name):
    j = lambda x: json.dumps(x, ensure_ascii=False)
    if forma == "dict":
        return "var %s = {\n%s\n};" % (name, ",\n".join("  %s: %s" % (j(k), j(x)) for k, x in v.items()))
    if forma == "list":
        return "var %s = [\n%s\n];" % (name, ",\n".join("  " + j(x) for x in v))
    return "var %s = %s;" % (name, j(v))

def blloku(s, shenja):
    m = re.search(r"/\*@@%s-START\*/\n(.*?)\n/\*@@%s-END\*/" % (shenja, shenja), s, re.S)
    return m

def main():
    s = HTML.read_text(encoding="utf-8")
    kontroll = "--kontrollo" in sys.argv
    gabim = 0
    for shenja, fp, forma, name in SPEC:
        data = json.loads(fp.read_text(encoding="utf-8"))
        m = blloku(s, shenja)
        if not m:
            print("MUNGON shenja", shenja); sys.exit(2)
        new = ser(data, forma, name)
        if kontroll:
            if m.group(1) != new:
                print("NUK PËRPUTHET:", shenja); gabim += 1
            continue
        s = s[:m.start(1)] + new + s[m.end(1):]
    if kontroll:
        print("OK" if not gabim else "Ka mospërputhje: ekzekuto motor/ndertimi.py"); sys.exit(1 if gabim else 0)
    HTML.write_text(s, encoding="utf-8")
    print("U ndërtua", HTML)

if __name__ == "__main__":
    main()
