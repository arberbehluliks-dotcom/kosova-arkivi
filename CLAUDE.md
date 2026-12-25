# Rregullat e depos "Pasqyra e Kosovës"

- Faqja: `site/index.html` është burimi i vërtetë (shih `site/ndertimi/LEXOMA.md`). Arkitektura: `docs/ARKITEKTURA.md`.
- Ndryshimet zbatohen direkt në platformë (dega `main`), jo në version test.
- Para çdo commit-i ekzekuto `python3 motor/kontrollo_gjithcka.py` (ndërtimi, testet e motorit, gatishmëria për dyqanet, «Pyete Kosovën»). Commit-i nuk bëhet nëse ka ❌. Çdo gabim i raportuar në chat shtohet së pari si rast te `motor/test_pyete.py` ose `motor/pyete_pritjet.json`, pastaj rregullohet.
- Porta lokale: `git config core.hooksPath .githooks` (një herë për kopje) e ekzekuton kontrollin vetë para çdo commit-i. Në GitHub, «Porta e cilësisë» (`porta.yml`) e përsërit në çdo push dhe «Roja e platformës» (`roja.yml`) kontrollon çdo ditë dështimet e heshtura; të dyja hapin një issue kur ka probleme.
- Çdo seancë nis duke lexuar `DITARI.md` dhe mbyllet duke e përditësuar (çfarë u bë, çfarë mbetet, rreziqet, prioritetet).

- Hulumtim i thellë për çdo temë (rregull i pronarit, 17.12.2026): kontrollohet çdo faqe e burimit deri në dokumentin e fundit, çdo PDF arkivohet, lexohet plotësisht dhe të dhënat nxirren; asnjë temë nuk mbyllet me përmbledhje faqeje ose me «nuk u gjet» pa listuar çfarë u kontrollua dhe çfarë mbetet.

- **FMN, Eurostat dhe Banka Qendrore Evropiane kontrollohen gjithmonë** (rregull i pronarit, 25.12.2026): para çdo shifre ekonomike shihet botimi i fundit i secilës (FMN: World Economic Outlook, prill dhe tetor, dhe Neni IV; Eurostat: seritë me `geo=XK` dhe eurozona; BQE: parashikimet e marsit, qershorit, shtatorit dhe dhjetorit). Roboti i pyet çdo ditë (`motor/nderkombetare.py` → `data/nderkombetare.json`) dhe «Roja» njofton për vlerë të re. Shifra ndryshohet vetëm pasi lexohet në burim; të dhënat për eurozonën përdoren vetëm si krahasim dhe shënohen si të tilla.

## Gatishmëria për App Store dhe Google Play (e detyrueshme për çdo ndryshim)

Platforma do të publikohet si aplikacion në App Store dhe Google Play. Çdo punë në këtë depo duhet të ruajë pranueshmërinë e saj:

1. Lexo `docs/DYQANET.md` para çdo ndryshimi që prek pamjen, llogaritë, pagesat, të dhënat personale ose lidhjet e jashtme.
2. Ekzekuto `python3 motor/kontrollo_dyqanet.py` para çdo commit-i. Nuk publikohet nëse ka gabime.
3. Mos shto: lidhje pagese/dhurimi të dukshme në aplikacion (`MPAPP`), hyrje me Google/Facebook, gjurmues ose reklama të palëve të treta, përmbajtje të kufizuar pas llogarisë (përjashtim, vendim i pronarit 23.12.2026: vetëm «Raporti i detajuar» sipas porosisë është me pagesë; çdo gjë tjetër mbetet falas; në aplikacion nuk shfaqen çmime as porosi), ose pretendime lidhjeje me Qeverinë.
4. Çdo të dhënë e re personale që mblidhet shtohet te `site/privatesia.html` dhe te seksioni Privatësia në `site/index.html`.
5. Çdo veçori e re vlerësohet edhe si veçori e mundshme vendase (pika 3 te `docs/DYQANET.md`).
