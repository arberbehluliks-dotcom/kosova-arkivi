#!/usr/bin/env python3
"""Kontrolli i përditshëm i FMN-së, Eurostatit dhe Bankës Qendrore Evropiane (rregull i pronarit, 25.12.2026: gjithmonë).
Pyet vetëm shërbimet publike të të dhënave (API) të vetë institucioneve dhe i ruan te data/nderkombetare.json.
NUK ndryshon asnjë shifër në faqe: «Roja e platformës» njofton kur një vlerë ndryshon nga data/nderkombetare-shqyrtuar.json,
pastaj shifra lexohet në burim, përditësohet në faqe dhe shënohet si e shqyrtuar (python3 motor/nderkombetare.py --shqyrtuar)."""
import json, sys, pathlib
from datetime import date
R = pathlib.Path(__file__).resolve().parent.parent
DALJA, SHQ = R / "data" / "nderkombetare.json", R / "data" / "nderkombetare-shqyrtuar.json"
IMF = "https://www.imf.org/external/datamapper/api/v1/"
ES = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
ECB = "https://data-api.ecb.europa.eu/service/data/"
# prc_hicp_manr ngriu te dhjetori 2025; nga janari 2026 Eurostati përdor prc_hicp_minr (coicop18).
# [id, emri, institucioni, lloji, adresa, parametri]
SERITE = [
    ["fmn-rritja", "Kosovë: rritja reale e ekonomisë, %", "FMN, World Economic Outlook", "imf", IMF + "NGDP_RPCH/UVK", "NGDP_RPCH"],
    ["fmn-inflacioni", "Kosovë: inflacioni mesatar, %", "FMN, World Economic Outlook", "imf", IMF + "PCPIPCH/UVK", "PCPIPCH"],
    ["fmn-llogaria", "Kosovë: llogaria korrente, % e PBB-së", "FMN, World Economic Outlook", "imf", IMF + "BCA_NGDPD/UVK", "BCA_NGDPD"],
    ["fmn-borxhi", "Kosovë: borxhi publik, % e PBB-së", "FMN, World Economic Outlook", "imf", IMF + "GGXWDG_NGDP/UVK", "GGXWDG_NGDP"],
    ["fmn-bilanci", "Kosovë: bilanci i buxhetit, % e PBB-së", "FMN, World Economic Outlook", "imf", IMF + "GGXCNL_NGDP/UVK", "GGXCNL_NGDP"],
    ["es-inflacioni-xk", "Kosovë: inflacioni vjetor (HICP), %", "Eurostat, prc_hicp_minr", "es", ES + "prc_hicp_minr?format=JSON&geo=XK&coicop18=TOTAL&unit=RCH_A&lastTimePeriod=6", None],
    ["es-rryma-xk", "Kosovë: çmimi i rrymës për familjet, €/kWh", "Eurostat, nrg_pc_204", "es", ES + "nrg_pc_204?format=JSON&geo=XK&nrg_cons=KWH2500-4999&tax=I_TAX&currency=EUR&lastTimePeriod=4", None],
    ["es-inflacioni-ea", "Eurozona: inflacioni vjetor (HICP), %", "Eurostat, prc_hicp_minr", "es", ES + "prc_hicp_minr?format=JSON&geo=EA&coicop18=TOTAL&unit=RCH_A&lastTimePeriod=6", None],
    ["es-pbb-ea", "Eurozona: rritja tremujore e PBB-së, %", "Eurostat, namq_10_gdp", "es", ES + "namq_10_gdp?format=JSON&geo=EA&unit=CLV_PCH_PRE&s_adj=SCA&na_item=B1GQ&lastTimePeriod=4", None],
    ["bqe-norma", "Eurozona: norma e depozitave e BQE-së, %", "Banka Qendrore Evropiane", "ecb", ECB + "FM/D.U2.EUR.4F.KR.DFR.LEV?lastNObservations=1&format=jsondata", None],
]

def lexo_imf(j, kodi):
    v = j["values"][kodi]["UVK"]; y = date.today().year
    return {k: round(float(x), 1) for k, x in sorted(v.items()) if y - 2 <= int(k) <= y + 1}

def lexo_es(j):
    """JSON-stat me një seri të vetme: çdo dimension tjetër përveç kohës duhet të ketë vetëm një vlerë."""
    for d, n in zip(j["id"], j["size"]):
        if d != "time" and n != 1: raise ValueError(f"dimensioni {d} ka {n} vlera")
    t = {str(i): p for p, i in j["dimension"]["time"]["category"]["index"].items()}
    return {t[i]: v for i, v in sorted(j["value"].items(), key=lambda x: int(x[0]))}

def lexo_ecb(j):
    s = next(iter(j["dataSets"][0]["series"].values()))["observations"]; k = j["structure"]["dimensions"]["observation"][0]["values"]
    return {k[int(i)]["id"]: o[0] for i, o in s.items()}

def te_reja(tani, shq):
    """Vlerat që ndryshojnë nga ato që i kemi shqyrtuar. Te norma e BQE-së krahasohet vlera, jo data e ditës."""
    out = []
    for i, s in tani.items():
        v, w = s.get("vlerat") or {}, (shq.get(i) or {}).get("vlerat") or {}
        if i == "bqe-norma": nd = {k: x for k, x in v.items() if x not in w.values()}
        else: nd = {k: x for k, x in v.items() if w.get(k) != x}
        if nd: out.append((s["emri"], s["institucioni"], nd))
    return out

def main():
    J = json.loads(DALJA.read_text(encoding="utf-8")) if DALJA.exists() else {"serite": {}}
    if "--shqyrtuar" in sys.argv:
        SHQ.write_text(json.dumps({i: {"vlerat": s.get("vlerat", {}), "me": str(date.today())} for i, s in J["serite"].items()}, ensure_ascii=False, indent=1), encoding="utf-8"); return 0
    import requests
    for i, emri, inst, lloji, url, p in SERITE:
        s = J["serite"].setdefault(i, {}); s.update(emri=emri, institucioni=inst, url=url)
        try:
            r = requests.get(url, timeout=60, headers={"Accept": "application/json"}); r.raise_for_status(); j = r.json()
            v = lexo_imf(j, p) if lloji == "imf" else lexo_es(j) if lloji == "es" else lexo_ecb(j)
            if not v: raise ValueError("përgjigje pa vlera")
            s["vlerat"], s["marre"] = v, str(date.today()); s.pop("gabim", None); s.pop("gabim_qe_nga", None)
        except Exception as e:
            s["gabim"] = f"{type(e).__name__}: {e}"[:160]; s.setdefault("gabim_qe_nga", str(date.today()))
        print(i, s.get("gabim") or s["vlerat"])
    DALJA.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); return 0
if __name__ == "__main__": sys.exit(main())
