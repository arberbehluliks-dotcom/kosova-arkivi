#!/usr/bin/env python3
"""Mbledh aktivitetet e punës që institucionet i publikojnë vetë (furnizim RSS/Atom i faqeve zyrtare).
Hyrja: data/burime-aktivitetet.json. Dalja: data/aktivitetet-institucionet.json (30 ditët e fundit, maks 25 për burim)
dhe data/aktivitetet-raport.json (cilat burime u përgjigjën). Vetëm bibliotekë standarde.
Këto janë njoftime të institucionit, JO vlerësim i realizimit; faqja i shënon kështu."""
import argparse, json, re, sys, urllib.request, urllib.parse, html
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

R = Path(__file__).resolve().parent.parent
RRUGET = ("/feed/", "/rss.xml", "/?feed=rss2")
WPAPI = "/wp-json/wp/v2/posts?per_page=15&_fields=date,link,title"
NS = {"a": "http://www.w3.org/2005/Atom"}

def merr(url):
    rq = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36 MonitoriIPlanit/1.0", "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, text/html;q=0.8, */*;q=0.5", "Accept-Language": "sq,en;q=0.8"})
    with urllib.request.urlopen(rq, timeout=12) as r:
        return r.read()

def pastro(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t or ""))).strip()

def data_nga(txt):
    if not txt:
        return None
    try:
        d = parsedate_to_datetime(txt)
    except Exception:
        try:
            d = datetime.fromisoformat(txt.replace("Z", "+00:00"))
        except Exception:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)

def lexo_feed(bajt):
    rr = ET.fromstring(bajt)
    out = []
    for it in rr.iter("item"):
        out.append((pastro(it.findtext("title")), (it.findtext("link") or "").strip(), data_nga(it.findtext("pubDate"))))
    for it in rr.findall("a:entry", NS):
        l = it.find("a:link", NS)
        out.append((pastro(it.findtext("a:title", namespaces=NS)), (l.get("href") if l is not None else "") or "", data_nga(it.findtext("a:updated", namespaces=NS) or it.findtext("a:published", namespaces=NS))))
    return out

def lexo_wp(bajt):
    out = []
    for p in json.loads(bajt):
        t = p.get("title", {}).get("rendered", "") if isinstance(p.get("title"), dict) else p.get("title", "")
        out.append((pastro(t), p.get("link", ""), data_nga(p.get("date"))))
    return out

def gjej_feed(html_bajt, baza):
    """Faqja ktheu HTML: kërko adresën e feed-it te <link rel=alternate>."""
    t = html_bajt.decode("utf-8", "ignore")
    for m in re.finditer(r"<link[^>]+>", t, re.I):
        tag = m.group(0)
        if re.search(r"alternate", tag, re.I) and re.search(r"(rss|atom)\+xml", tag, re.I):
            h = re.search(r"href=[\"']([^\"']+)", tag)
            if h:
                return urllib.parse.urljoin(baza + "/", html.unescape(h.group(1)))
    return None

def diag(bajt):
    """Diagnostikë për raport: sa lidhje /news/, sa data DD/MM/YYYY, dhe copëz HTML rreth lidhjes së parë."""
    t = bajt.decode("utf-8", "ignore")
    i = t.find("/news/")
    cop = re.sub(r"\s+", " ", t[max(0, i - 60):i + 260]) if i >= 0 else re.sub(r"\s+", " ", t[:200])
    return "[%d bajt, %d lidhje /news/, %d data; %s]" % (len(t), t.count("/news/"), len(re.findall(r"\d{1,2}/\d{1,2}/20\d{2}", t)), cop)

def lexo_lista(bajt, baza):
    """Rezervë: faqja e lajmeve (HTML) kur nuk ka feed. Merr lidhjet /news/... me titull dhe <time datetime>; pa datë anashkalohet."""
    t = bajt.decode("utf-8", "ignore")
    out, parë = [], set()
    for m in re.finditer(r"<a\b[^>]*href=[\"']([^\"']*/news/[^\"'#?]+)[\"'][^>]*>(.*?)</a>", t, re.I | re.S):
        url = urllib.parse.urljoin(baza + "/", html.unescape(m.group(1)))
        tit = pastro(m.group(2))
        if url in parë or len(tit) < 8:
            continue
        pas = t[m.end():m.end() + 600] + t[max(0, m.start() - 600):m.start()]
        d = re.search(r"datetime=[\"']([^\"']+)", pas)
        dt = data_nga(d.group(1)) if d else None
        DRE = r"\b(\d{1,2})[/.](\d{1,2})[/.](20\d{2})\b"
        if not dt:
            # data si tekst DD/MM/YYYY: brenda lidhjes (kartë e tërë) ose pas saj (deri 1200 shenja)
            e = re.search(DRE, tit) or re.search(DRE, pastro(t[m.end():m.end() + 1200]))
            if e:
                try:
                    dt = datetime(int(e.group(3)), int(e.group(2)), int(e.group(1)), tzinfo=timezone.utc)
                except ValueError:
                    dt = None
        tit = re.sub(DRE, "", tit).strip(" -–|")[:200]
        if len(tit) < 8:
            continue
        if dt:
            parë.add(url); out.append((tit, url, dt))
    return out

def lexo_artikuj(bajt, baza, modeli):
    """Lexues për faqe pa feed. `modeli` = shprehje e rregullt për adresën e artikullit.
    Lidhjet e njëpasnjëshme me të njëjtën adresë janë një artikull. Titulli: teksti më i gjatë i lidhjeve.
    Data: brenda artikullit (e fundit), përndryshe ajo që i paraprin menjëherë. Pa datë ose titull: anashkalohet, nuk hamendësohet."""
    t = re.sub(r"<(script|style)\b.*?</\1>", " ", bajt.decode("utf-8", "ignore"), flags=re.I | re.S)
    grupe = []
    for m in re.finditer(r"<a\b[^>]*?href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", t, re.I | re.S):
        h = html.unescape(m.group(1)).strip()
        if not re.search(modeli, h):
            continue
        if grupe and grupe[-1]["h"] == h:
            grupe[-1]["fund"] = m.end(); grupe[-1]["tekste"].append(pastro(m.group(2)))
        else:
            grupe.append({"h": h, "nis": m.start(), "fund": m.end(), "tekste": [pastro(m.group(2))]})
    DRE = re.compile(r"\b(\d{1,2})[/.](\d{1,2})[/.](20\d{2})\b")
    out, pare, para = [], set(), 0
    for g in grupe:
        brenda = pastro(t[g["nis"]:g["fund"]]); perpara = pastro(t[max(para, g["nis"] - 3000):g["nis"]])
        para = g["fund"]
        d = (DRE.findall(brenda) or DRE.findall(perpara) or [None])[-1]
        tekste = [x for x in (DRE.sub("", y).strip(" -–|") for y in g["tekste"]) if len(x) >= 12 and not re.match(r"(lexo|më) (më )?shumë", x, re.I)]
        url = urllib.parse.quote(urllib.parse.urljoin(baza + "/", g["h"]), safe="/:?=&,%.-_~+")
        if not d or not tekste or url in pare:
            continue
        try:
            dt = datetime(int(d[2]), int(d[1]), int(d[0]), tzinfo=timezone.utc)
        except ValueError:
            continue
        if dt > datetime.now(timezone.utc) + timedelta(days=1):
            continue
        pare.add(url); out.append((max(tekste, key=len)[:200], url, dt))
    return out

def merr_js(url):
    """Faqe që ndërtohen me JavaScript: hapen me shfletues pa pamje (Playwright), kur është i instaluar."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        try:
            f = b.new_page(locale="sq-AL"); f.goto(url, wait_until="networkidle", timeout=60000)
            return f.content().encode("utf-8")
        finally:
            b.close()

def lexo_sitemap(baza, merr_fn, dite=30, maks=12):
    """Kur feed-i heshti: faqet e reja sipas sitemap-it të lajmeve; titulli nga <h1>, data nga data e publikimit të vetë faqes."""
    from zbulo_dokumente import hyrjet
    kuf = datetime.now(timezone.utc) - timedelta(days=dite); k10 = kuf.date().isoformat()
    hyr = {}
    for u, lm in hyrjet(merr_fn(baza + "/sitemap_index.xml").decode("utf-8", "ignore")):
        if not re.search(r"/(news|post|lajme)-sitemap\d*\.xml", u) or (lm and lm < k10): continue
        try: hyr.update({f: d for f, d in hyrjet(merr_fn(u).decode("utf-8", "ignore")) if d >= k10})
        except Exception: continue
    return hap_njoftimet([f for f, _ in sorted(hyr.items(), key=lambda t: t[1], reverse=True)[:maks]], merr_fn, kuf)

def hap_njoftimet(adresat, merr_fn, kuf):
    """Hap çdo njoftim: titulli nga <h1>, data nga data e publikimit që shkruan vetë faqja. Pa datë: anashkalohet, nuk hamendësohet."""
    out = []
    for f in adresat:
        try: h = merr_fn(f).decode("utf-8", "ignore")
        except Exception: continue
        d = re.search(r"article:published_time[\"'][^>]*content=[\"']([^\"']+)", h) or re.search(r"\"datePublished\":\s*\"([^\"]+)", h)
        d = data_nga(d.group(1)) if d else None
        if not d:
            # faqet e reja të ministrive (dhjetor 2026): «24/12/2026 19:17» te rreshti i informatave të njoftimit
            e = re.search(r"elementor-post-info__item[^>]*>\s*(\d{1,2})/(\d{1,2})/(20\d{2})(?:\s+(\d{1,2}):(\d{2}))?\s*<", h)
            try: d = datetime(int(e.group(3)), int(e.group(2)), int(e.group(1)), int(e.group(4) or 12), int(e.group(5) or 0), tzinfo=timezone.utc) if e else None
            except ValueError: d = None
        tt = [pastro(x) for x in re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)] or [pastro(x) for x in re.findall(r"<title>(.*?)</title>", h, re.S | re.I)]
        slug = set(re.findall(r"[a-z0-9]{4,}", f.rstrip("/").rsplit("/", 1)[-1].lower()))
        perb = lambda x: len(slug & set(re.findall(r"[a-z0-9]{4,}", x.lower().replace("ë", "e").replace("ç", "c"))))
        ti = max(tt, key=perb)[:200] if tt else ""
        if d and kuf <= d <= datetime.now(timezone.utc) + timedelta(days=1) and len(ti) >= 8: out.append((ti, f, d))
    return out

def diag_data(baza, merr_fn):
    """Për raportin: si e shkruan faqja datën, në ballinë dhe te njoftimi i parë (shkurt, pa përmbajtje tjetër)."""
    out = []
    def cop(t, em):
        t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.I | re.S)
        m = re.search(r"\d{1,2}[/.-]\d{1,2}[/.-]20\d{2}|20\d{2}-\d{2}-\d{2}|\d{1,2}\s+[A-Za-zëç]{3,9},?\s+20\d{2}", t)
        out.append("%s[%d]: %s" % (em, len(t), re.sub(r"\s+", " ", t[max(0, m.start() - 420):m.end() + 420]) if m else "pa datë: " + re.sub(r"\s+", " ", pastro(t))[:200]))
    try:
        t = merr_fn(baza + "/").decode("utf-8", "ignore"); cop(t, "ballina")
        h = re.search(r"href=[\"'](" + re.escape(baza) + r"/news/[^\"'#?]{8,})", t)
        if h: cop(merr_fn(h.group(1)).decode("utf-8", "ignore"), "njoftimi")
    except Exception as e: out.append(str(getattr(e, "code", "") or type(e).__name__))
    return " || ".join(out)[:2600]

def lexo_ballinen(baza, merr_fn, dite=120, maks=12):
    """Rezerva e fundit (MBPZHR dhe ME nga 23.12.2026: feed-i dhe wp-json të mbyllura): adresat /news/… nga ballina, pastaj secili njoftim hapet vetë."""
    t = merr_fn(baza + "/").decode("utf-8", "ignore")
    adr = []
    for h in re.findall(r"<a\b[^>]*?href=[\"']([^\"'#?]+)", t, re.I):
        u = urllib.parse.urljoin(baza + "/", html.unescape(h).strip())
        if u.startswith(baza + "/news/") and len(u) > len(baza) + 14 and u not in adr: adr.append(u)
    return hap_njoftimet(adr[:maks], merr_fn, datetime.now(timezone.utc) - timedelta(days=dite))

def burimi(b, merr_fn=merr, merr_js_fn=merr_js):
    """Rrugët e zakonshme; nëse më i riu është mbi 30 ditë i vjetër (feed i braktisur), provohet edhe sitemap-i."""
    id_, it, rr = burimi_baze(b, merr_fn, merr_js_fn)
    dt = [d for _, _, d in (it or []) if d]
    if it is None or (dt and max(dt) < datetime.now(timezone.utc) - timedelta(days=30)):
        try: x = lexo_sitemap(b["baza"].rstrip("/"), merr_fn)
        except Exception: x = []
        if x: return id_, x + (it or []), "sitemap"
    return id_, it, rr

def burimi_baze(b, merr_fn=merr, merr_js_fn=merr_js):
    gabime = []
    baza = b["baza"].rstrip("/")
    if b.get("artikull"):
        rr = b.get("faqja", "/")
        try:
            it = lexo_artikuj((merr_js_fn if b.get("js") else merr_fn)(baza + rr), baza, b["artikull"])
            if it:
                return b["id"], it, "artikuj:" + rr
            gabime.append("artikuj %s: asnjë artikull me datë" % rr)
        except Exception as e:
            gabime.append("artikuj %s: %s" % (rr, getattr(e, "code", "") or type(e).__name__))
    for r in RRUGET:
        try:
            it = lexo_feed(merr_fn(baza + r))
            if it:
                return b["id"], it, r
            gabime.append(r + ": bosh")
        except Exception as e:
            gabime.append("%s: %s" % (r, str(getattr(e, "code", "") or type(e).__name__)))
    try:
        bajt = merr_fn(baza + "/")
        adr = gjej_feed(bajt, baza)
        if adr:
            it = lexo_feed(merr_fn(adr))
            if it:
                return b["id"], it, "autodiscovery"
            gabime.append("autodiscovery: bosh")
        else:
            gabime.append("autodiscovery: pa lidhje feed")
    except Exception as e:
        gabime.append("autodiscovery: %s" % (getattr(e, "code", "") or type(e).__name__))
    try:
        it = lexo_wp(merr_fn(baza + WPAPI))
        if it:
            return b["id"], it, "wp-json"
        gabime.append("wp-json: bosh")
    except Exception as e:
        gabime.append("wp-json: %s" % (getattr(e, "code", "") or type(e).__name__))
    for lp in ("/lajmet/", "/lajmet-2/", "/news/", "/"):
        try:
            it = lexo_lista(merr_fn(baza + lp), baza)
            if it:
                return b["id"], it, "html:" + lp
            gabime.append("html %s: pa lajme me datë %s" % (lp, diag(merr_fn(baza + lp))))
        except Exception as e:
            gabime.append("html %s: %s" % (lp, getattr(e, "code", "") or type(e).__name__))
    try:
        it = lexo_ballinen(baza, merr_fn)
        if it: return b["id"], it, "ballina"
        gabime.append("ballina: asnjë njoftim me datë; " + diag_data(baza, merr_fn))
    except Exception as e:
        gabime.append("ballina: %s" % (getattr(e, "code", "") or type(e).__name__))
    return b["id"], None, gabime

def pa_perkthime(lista):
    """I njëjti njoftim në shqip, anglisht dhe serbisht (…/en/news/x, …/sr/news/x): mbahet shqipja, përndryshe anglishtja."""
    rendi = lambda u: 1 if "/en/" in u else 2 if "/sr/" in u else 0
    m = {}
    for a in lista:
        k = re.sub(r"/(en|sr)/", "/", a["url"]).rstrip("/")
        if k not in m or rendi(a["url"]) < rendi(m[k]["url"]): m[k] = a
    return list(m.values())

def main(merr_fn=merr, hyrja=None, dalja=None):
    hyrja = hyrja or R / "data" / "burime-aktivitetet.json"
    dalja = dalja or R / "data"
    bur = json.loads(Path(hyrja).read_text(encoding="utf-8"))["burimet"]
    kufiri = datetime.now(timezone.utc) - timedelta(days=30)
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(lambda b: burimi(b, merr_fn), bur))
    ekz = {}
    pf = Path(dalja) / "aktivitetet-institucionet.json"
    if pf.exists():
        for a in json.loads(pf.read_text(encoding="utf-8")).get("aktivitetet", []):
            ekz[a["url"]] = a
    nga = {b["id"]: b for b in bur}
    raport = {"data": datetime.now(timezone.utc).date().isoformat(), "ok": [], "pa_feed": []}
    raport["pse"] = {}
    try: para = json.loads((Path(dalja) / "aktivitetet-raport.json").read_text(encoding="utf-8"))
    except Exception: para = {}
    pd = para.get("deshtime", {})   # {id: data e dështimit të parë radhazi}: një dështim i vetëm rrjeti nuk është problem
    raport["deshtime"] = {}
    raport["i_fundit"] = {}   # data e njoftimit më të ri që ka vetë faqja: zbulon burime që «punojnë» por heshtin
    for id_, items, rruga in res:
        if items is None:
            raport["pa_feed"].append(id_); raport["deshtime"][id_] = pd.get(id_, raport["data"]); raport["pse"][id_] = rruga; continue
        raport["ok"].append(id_)
        datat = [d for _, _, d in items if d]
        if datat: raport["i_fundit"][id_] = max(datat).date().isoformat()
        for t, u, d in sorted(items, key=lambda x: x[2] or kufiri, reverse=True)[:25]:
            if not t or not u or (d and d < kufiri):
                continue
            ekz.setdefault(u, {"id": id_, "emri": nga[id_]["emri"], "lloji": nga[id_]["lloji"], "ministria": nga[id_].get("ministria"), "titulli": t, "url": u, "data": (d or datetime.now(timezone.utc)).date().isoformat()})
    lista = [a for a in ekz.values() if a["data"] >= kufiri.date().isoformat()]
    lista = pa_perkthime(lista)
    lista.sort(key=lambda a: a["data"], reverse=True)
    pf.write_text(json.dumps({"azhurnuar": raport["data"], "shenim": "Njoftime të publikuara nga vetë institucionet; nuk janë vlerësim i realizimit.", "aktivitetet": lista}, ensure_ascii=False, indent=1), encoding="utf-8")
    (Path(dalja) / "aktivitetet-raport.json").write_text(json.dumps(raport, ensure_ascii=False, indent=1), encoding="utf-8")
    print("burime me feed:", len(raport["ok"]), "| pa feed:", len(raport["pa_feed"]), "| aktivitete:", len(lista))
    return 0

if __name__ == "__main__":
    sys.exit(main())
