#!/usr/bin/env python3
"""Rregull i pronarit, 1.1.2027: «Nuk duhet të na humbin të dhënat.»
Krahason punën me versionin e fundit në depo (HEAD): asnjë skedar te data/, asnjë rresht, çelës ose burim i faqes nuk zhduket.
Vlera mund të ndryshojë (shifër e re); heqja lejohet vetëm me miratim të pronarit, e shënuar te data/heqjet-e-miratuara.json {"shtigjet": {"skedari:shtegu": "arsyeja, data"}}."""
import json, pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
git = lambda *a: subprocess.run(["git", "-C", str(R), *a], capture_output=True, text=True).stdout
fp = R / "data" / "heqjet-e-miratuara.json"; LEJE = set(json.loads(fp.read_text(encoding="utf-8"))["shtigjet"]) if fp.exists() else set()
def humbjet(a, b, sh=""):
    """Shtigjet që ishin te a dhe nuk janë te b."""
    if isinstance(a, dict):
        if not isinstance(b, dict): return [sh or "/"]
        return [x for k in a for x in ([f"{sh}/{k}"] if k not in b else humbjet(a[k], b[k], f"{sh}/{k}"))]
    if isinstance(a, list):
        if not isinstance(b, list): return [sh or "/"]
        if a and all(isinstance(x, dict) and "id" in x and "url" in x for x in a) and len({x["id"] for x in a}) < len(a):
            # i njëjti institucion ka shumë dokumente (2.1.2027): krahasimi bëhet sipas lidhjes, jo sipas id-së
            B = {x.get("url"): x for x in b if isinstance(x, dict)}
            return [y for x in a for y in ([f"{sh}[{x['url']}]"] if x["url"] not in B else humbjet(x, B[x["url"]], f"{sh}[{x['url']}]"))]
        if a and all(isinstance(x, dict) and "id" in x for x in a):
            B = {x.get("id"): x for x in b if isinstance(x, dict)}
            return [y for x in a for y in ([f"{sh}[{x['id']}]"] if x["id"] not in B else humbjet(x, B[x["id"]], f"{sh}[{x['id']}]"))]
        return [f"{sh} ({len(a)} → {len(b)} rreshta)"] if len(b) < len(a) else []
    return [sh] if a not in (None, "", []) and b in (None, "") else []
def main():
    gab = []
    ndr = [l.split("\t") for l in git("diff", "--name-status", "HEAD", "--", "data", "site").splitlines()]
    for s, *f in ndr:
        f = f[0]
        if s.startswith(("D", "R")): gab.append(f"skedari u hoq: {f}"); continue
        if s.startswith("M") and f.startswith("data/") and f.endswith(".json"):
            try: gab += [f"{f}:{x}" for x in humbjet(json.loads(git("show", "HEAD:" + f)), json.loads((R / f).read_text(encoding="utf-8")))]
            except ValueError: gab.append(f"{f}: nuk lexohet")
    U = lambda t: set(re.findall(r"https?://[^\s\"'<>\\]+", t))
    te = "".join(x.read_text(encoding="utf-8") for x in [R / "site" / "index.html"]); gab += [f"burimi u hoq nga faqja: {u}" for u in sorted(U(git("show", "HEAD:site/index.html")) - U(te))]
    gab = [g for g in gab if g not in LEJE]
    for g in gab[:40]: print("GABIM:", g)
    print(f"Humbje të dhënash: {len(gab)}"); return 1 if gab else 0
def prova():
    assert humbjet({"a": [{"id": 1, "v": 2}, {"id": 2}]}, {"a": [{"id": 1, "v": 3}]}) == ["/a[2]"]
    assert humbjet({"a": {"x": 1}}, {"a": {}}) == ["/a/x"] and humbjet([1, 2], [1]) == [" (2 → 1 rreshta)"] and not humbjet({"a": 1}, {"a": 5, "b": 1})
if __name__ == "__main__": prova(); sys.exit(main())
