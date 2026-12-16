# Rregullat e depos "Pasqyra e Kosovës"

- Faqja: `site/index.html` është burimi i vërtetë (shih `site/ndertimi/LEXOMA.md`). Arkitektura: `docs/ARKITEKTURA.md`.
- Ndryshimet zbatohen direkt në platformë (dega `main`), jo në version test.
- Çdo ndryshim që prek «Pyete Kosovën» (funksioni `answerCore`) ekzekuton `python3 motor/test_pyete.py` (testi i regresionit: komunë + temë, 304 pyetje); commit-i nuk bëhet nëse ka gabime. Çdo gabim i raportuar në chat shtohet si rast i ri te ky test para rregullimit.
- Çdo seancë nis duke lexuar `DITARI.md` dhe mbyllet duke e përditësuar (çfarë u bë, çfarë mbetet, rreziqet, prioritetet).

## Gatishmëria për App Store dhe Google Play (e detyrueshme për çdo ndryshim)

Platforma do të publikohet si aplikacion në App Store dhe Google Play. Çdo punë në këtë depo duhet të ruajë pranueshmërinë e saj:

1. Lexo `docs/DYQANET.md` para çdo ndryshimi që prek pamjen, llogaritë, pagesat, të dhënat personale ose lidhjet e jashtme.
2. Ekzekuto `python3 motor/kontrollo_dyqanet.py` para çdo commit-i. Nuk publikohet nëse ka gabime.
3. Mos shto: lidhje pagese/dhurimi të dukshme në aplikacion (`MPAPP`), hyrje me Google/Facebook, gjurmues ose reklama të palëve të treta, përmbajtje të kufizuar pas llogarisë, ose pretendime lidhjeje me Qeverinë.
4. Çdo të dhënë e re personale që mblidhet shtohet te `site/privatesia.html` dhe te seksioni Privatësia në `site/index.html`.
5. Çdo veçori e re vlerësohet edhe si veçori e mundshme vendase (pika 3 te `docs/DYQANET.md`).
