#!/usr/bin/env python3
"""Rruga rezervë kur një faqe zyrtare (p.sh. *.rks-gov.net) refuzon lidhjen nga serverët e GitHub-it.

Përdorim:
    from rezerva import merr_me_rezerve
    trup, info = merr_me_rezerve(url, merr_drejt)   # merr_drejt(url) -> bytes, ngre përjashtim kur dështon

Rregullat:
- Gjithmonë provohet së pari faqja zyrtare. Rezerva përdoret VETËM për gabime rrjeti
  (lidhja refuzohet, skadon, ndërpritet), jo për HTTP 404/500 (ato janë përgjigje e vërtetë e faqes).
- Rezerva është kopja e Internet Archive (web.archive.org). Së pari kërkohet një kopje e re
  («Save Page Now»), pastaj lexohet kopja më e afërt me sot, në formën origjinale (id_).
- info tregon gjithmonë nga erdhi përmbajtja: {"burimi": "zyrtar"} ose
  {"burimi": "internet-archive", "kopja": URL, "data_kopjes": "YYYY-MM-DD", "mosha_dite": N}.
  Kjo shënohet në raporte, që asnjë shifër të mos paraqitet si e re kur kopja është e vjetër.
- Kopja nuk pranohet nëse është më e vjetër se `max_dite` (parazgjedhje 21 ditë)."""
import re, time, urllib.request, urllib.error
from datetime import date, datetime

UA = "Mozilla/5.0 (compatible; PasqyraEKosovesArkivi/1.0; +https://github.com/arberbehluliks-dotcom/kosova-arkivi)"
GABIME_RRJETI = ("ConnectionError", "ConnectTimeout", "ReadTimeout", "Timeout", "URLError", "TimeoutError",
                 "ConnectionRefusedError", "ConnectionResetError", "RemoteDisconnected", "NewConnectionError",
                 "MaxRetryError", "SSLError", "IncompleteRead", "ChunkedEncodingError")

def eshte_gabim_rrjeti(e):
    """True për gabime ku faqja nuk u arrit fare; False për përgjigje HTTP (404, 500...)."""
    if isinstance(e, urllib.error.HTTPError):
        return False
    resp = getattr(e, "response", None)
    if resp is not None and getattr(resp, "status_code", None):
        return False
    emrat = {type(e).__name__} | {k.__name__ for k in type(e).__mro__}
    return bool(emrat & set(GABIME_RRJETI)) or "Connection refused" in str(e) or "timed out" in str(e)

def _hap(url, timeout):
    rq = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(rq, timeout=timeout) as r:
        return r.read(), r.geturl()

def kopja_ia(url, max_dite=21, ruaj=True, timeout=90, hap=_hap, sot=None):
    """Kthen (bajtët, info) nga Internet Archive ose ngre RuntimeError."""
    sot = sot or date.today()
    if ruaj:
        try: hap("https://web.archive.org/save/" + url, min(120, timeout))
        except Exception: pass  # ruajtja është ndihmë, jo kusht; vazhdo me kopjen ekzistuese
        time.sleep(3)
    trup, fundi = hap(f"https://web.archive.org/web/{sot:%Y%m%d}id_/{url}", timeout)
    m = re.search(r"/web/(\d{8})\d*id_/", fundi or "")
    if not m:
        raise RuntimeError("Internet Archive nuk ka kopje për këtë adresë")
    dk = datetime.strptime(m.group(1), "%Y%m%d").date()
    mosha = (sot - dk).days
    if mosha > max_dite:
        raise RuntimeError(f"kopja e Internet Archive është e vjetër ({dk}, {mosha} ditë)")
    return trup, {"burimi": "internet-archive", "kopja": fundi, "data_kopjes": dk.isoformat(), "mosha_dite": mosha}

def merr_me_rezerve(url, merr_drejt, max_dite=21, **kw):
    try:
        return merr_drejt(url), {"burimi": "zyrtar"}
    except Exception as e:
        if not eshte_gabim_rrjeti(e):
            raise
        try:
            return kopja_ia(url, max_dite=max_dite, **kw)
        except Exception as e2:
            raise RuntimeError(f"{type(e).__name__} te faqja zyrtare; rezerva dështoi: {e2}") from e
