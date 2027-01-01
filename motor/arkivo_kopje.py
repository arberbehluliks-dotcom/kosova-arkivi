#!/usr/bin/env python3
"""Ngarkon skedarët e arkivit në kovën publike të Supabase (përmes funksionit arkivi-ngarko),
i verifikon duke i shkarkuar përsëri (SHA-256) dhe i dorëzon në Internet Archive (Wayback).
Nuk dështon kurrë: rezultatet shkruhen në kopja-publike.json."""
import argparse, hashlib, json, os, sys, time, datetime
import requests
BAZA = "https://chhmoyqhhcvqudaewnjw.supabase.co"
FN = BAZA + "/functions/v1/arkivi-ngarko"
MAX_KOPJE = 950 * 1000 * 1000   # plani falas i Supabase mban rreth 1 GB; mbi këtë dokumenti mbetet në GitHub dhe Internet Archive
PUB = BAZA + "/storage/v1/object/public/arkivi/"

def deshmia():
    """Token afatshkurtër i GitHub-it (OIDC); funksioni pranon vetëm workflow-n arkivo.yml nga dega main."""
    u, t = os.environ.get("ACTIONS_ID_TOKEN_REQUEST_URL"), os.environ.get("ACTIONS_ID_TOKEN_REQUEST_TOKEN")
    if not u or not t: return {}
    try: return {"x-deshmia": requests.get(u + "&audience=pasqyra-arkivi", headers={"Authorization": "bearer " + t}, timeout=30).json()["value"]}
    except Exception as e: print("dëshmia dështoi", type(e).__name__); return {}

def sha(b): return hashlib.sha256(b).hexdigest()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--arkivi", default="arkivi/dokumentet"); ap.add_argument("--wayback", type=int, default=30)
    a = ap.parse_args()
    ip = os.path.join(a.arkivi, "indeksi.json"); kp = os.path.join(a.arkivi, "kopja-publike.json")
    idx = json.load(open(ip, encoding="utf8"))["dokumentet"]
    kop = json.load(open(kp, encoding="utf8")) if os.path.exists(kp) else {}
    s = requests.Session()
    try:
        r = s.post(FN + "?veprim=sinkro", headers=deshmia(), timeout=60); print("sinkro", r.status_code, r.text[:120])
    except Exception as e: print("sinkro dështoi", e)
    today = datetime.date.today().isoformat(); ok = bad = 0
    perdorur = sum(v.get("bajte", 0) for v in idx.values() if (kop.get(v.get("skedari")) or {}).get("verifikuar"))
    radhazi = 0  # dështime radhazi të shërbimit (5xx/afat): pas 3 shtyhet pjesa tjetër për ekzekutimin e ardhshëm
    for url, v in idx.items():
        f = v.get("skedari")
        if not f or v.get("statusi") != "ruajtur": continue
        loc = os.path.join(a.arkivi, f)
        if not os.path.exists(loc): continue
        h = v.get("sha256") or sha(open(loc, "rb").read())
        k = kop.get(f, {})
        if k.get("sha256") == h and k.get("verifikuar"): ok += 1; continue
        if perdorur + os.path.getsize(loc) > MAX_KOPJE:
            kop[f] = {"burimi": url, "sha256": h, "pret_hapesire": today, "wayback": k.get("wayback", "")}; continue
        if radhazi >= 3:
            kop[f] = {**k, "gabim": "shtyrë: shërbimi i ngarkimit nuk përgjigjet (3 dështime radhazi)", "provuar": today, "gabim_qe_nga": k.get("gabim_qe_nga") or today}; bad += 1; continue
        try:
            b = open(loc, "rb").read()
            if sha(b) != h: raise RuntimeError("vula lokale nuk përputhet")
            ct = {"pdf": "application/pdf", "docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document", "xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}.get(f.rsplit(".", 1)[-1].lower(), "application/octet-stream")
            r = s.put(FN, params={"path": f}, data=b, headers={"content-type": ct, **deshmia()}, timeout=(15, 170))
            if r.status_code != 200: raise RuntimeError(f"ngarkimi {r.status_code} {r.text[:100]}")
            d = s.get(PUB + f, timeout=300)
            if d.status_code != 200 or sha(d.content) != h: raise RuntimeError(f"verifikimi dështoi {d.status_code}")
            kop[f] = {"url": PUB + f, "sha256": h, "verifikuar": today, "burimi": url, "wayback": k.get("wayback", "")}
            ok += 1; radhazi = 0; perdorur += len(b)
        except Exception as e:
            bad += 1; kop[f] = {**k, "gabim": str(e)[:160], "provuar": today, "gabim_qe_nga": k.get("gabim_qe_nga") or today}; print("GABIM", f, e)
            radhazi = radhazi + 1 if (" 5" in str(e)[:14] or "Timeout" in type(e).__name__ or "timed out" in str(e)) else 0
    # Wayback
    n = 0
    for f, k in kop.items():
        if n >= a.wayback: break
        if k.get("wayback") or k.get("wayback_gabim") == 200 and False or not k.get("burimi", "").startswith("http"): continue
        try:
            r = s.get("https://web.archive.org/save/" + k["burimi"], timeout=120, allow_redirects=True)
            loc = r.headers.get("content-location") or ""
            if r.status_code == 200 and loc.startswith("/web/"): k["wayback"] = "https://web.archive.org" + loc; k.pop("wayback_gabim", None)
            elif r.status_code == 200 and "/web/" in r.url and "/save/" not in r.url: k["wayback"] = r.url; k.pop("wayback_gabim", None)
            else:
                k["wayback_gabim"] = r.status_code
                if r.status_code == 429: break
        except Exception as e: k["wayback_gabim"] = str(e)[:80]
        n += 1; time.sleep(15)
    json.dump(kop, open(kp, "w", encoding="utf8"), ensure_ascii=False, indent=1, sort_keys=True)
    print(f"ngarkuar/verifikuar {ok}, gabime {bad}, wayback provuar {n}")

if __name__ == "__main__":
    try: main()
    except Exception as e: print("gabim i përgjithshëm", e)
