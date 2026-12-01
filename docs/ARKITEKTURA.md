# Monitori i Planit: arkitektura

## Parimi
Të dhënat dhe kodi jetojnë këtu (GitHub), jo në bisedë. Faqja është vetëm një pamje e të dhënave.

## Shtresat
1. **Të dhënat** (`data/`): vëzhgime të shtuara pa fshirë historikun; çdo vlerë ka burim, periudhë, metodologji.
2. **Motori** (`motor/` + `.github/workflows/`): çdo javë lexon burimet zyrtare (ASK, BQK, vendimet e Qeverisë), krahason me periudhat e mëparshme, ruan versionet e reja.
3. **Ndërtuesi** (`site/ndertimi/`): ndërton faqen nga të dhënat. Sot është gjysmë manual, synimi është të ekzekutohet vetë pas çdo përditësimi të motorit. **Kujdes:** `site/index.html` është tani burimi i vërtetë; shih `site/ndertimi/LEXOMA.md` para çdo rindërtimi.
4. **Faqja** (`site/index.html`): faqe statike, e hapshme në çdo telefon; mund të instalohet si aplikacion (PWA).

## Gjendja
- `site/index.html` është kopja e fundit e faqes së publikuar në claude.ai.
- Shifrat e disa moduleve janë ende të ngulitura në faqe, jo të lexuara nga `data/`. Kjo është hapi tjetër.

## Hapat tjetër
1. Aktivizo GitHub Pages (Settings, Pages, Branch main, folder / (root)) që faqja të ketë adresë publike.
2. Faqja lexon `data/*.json` në vend të numrave të ngulitur.
3. Ndërtimi automatik në Actions pas çdo përditësimi.


## Shënim (28.11.2026)
`/index.html` në rrënjë është vetëm ridrejtim te `site/index.html` (që GitHub Pages ta shërbejë nga rrënja, por manifesti, ikonat, service worker dhe `../data/` të punojnë nga `site/`). Mos e kopjo më faqen në rrënjë.

## Të dhënat e faqes (burimi i të vërtetës: data/)
Realizimi (RZ), aktivitetet e planit (PKZH) dhe pohimet e partive (KM) ndryshohen te `data/realizimi.json`, `data/aktivitetet-pkzh.json` dhe `data/pohimet-partive.json`. Pas ndryshimit ekzekuto `python3 motor/ndertimi.py`, që i fut në `site/index.html` (mes shenjave `/*@@RZ-START*/ ... /*@@RZ-END*/`). `python3 motor/ndertimi.py --kontrollo` kontrollon që faqja përputhet me skedarët. Faqja mbetet një skedar i vetëm dhe punon pa rrjet.
