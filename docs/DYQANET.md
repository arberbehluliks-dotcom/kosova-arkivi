# Pasqyra e Kosovës në App Store dhe Google Play

Ky dokument është rregull i përhershëm: **çdo ndryshim në platformë kontrollohet ndaj kësaj liste para se të publikohet.**
Kontrolli automatik: `python3 motor/kontrollo_dyqanet.py` (duhet të dalë pa gabime).

## 1. Rreziqet kryesore dhe si i shmangim

| Rreziku | Dyqani | Si e shmangim në platformë |
|---|---|---|
| Aplikacioni duket si faqe interneti e mbështjellë (rregulli 4.2) | Apple | Veçoritë vendase te pika 3. Pa to nuk dorëzohet në Apple. |
| "Grumbullues lidhjesh" (4.2.2) | Apple | Çdo ekran jep analizë tonën (shkallë, shirita, vlerësim). Lidhjet e burimeve janë vetëm dëshmi, jo përmbajtja kryesore. |
| Informacion qeveritar pa burim dhe pa shënim pavarësie | Google Play | Fundi i çdo faqeje: "Platformë e pavarur qytetare. Nuk përfaqëson Qeverinë...". Çdo shifër qeveritare ka lidhje te faqja zyrtare (`*.rks-gov.net`, ZKA, ASK). Përshkrimi në dyqan e përsërit këtë. |
| Mbledhje dhurimesh në aplikacion | Apple 3.2.2, Google Play (pagesat) | Në aplikacion (`?app=ios` / `?app=android`) butoni "Miku i platformës" fshihet dhe nuk ka asnjë lidhje pagese. Dhurimet vetëm në shfletues. Ndryshon vetëm pas miratimit si OJQ nga Apple (Apple Pay) ose dokumentit të statusit tatimor për Google. |
| Pretendim lidhjeje me Qeverinë | Të dy | Pa stema shtetërore, pa "zyrtar" në emër/ikonë. Emri: "Pasqyra e Kosovës". |
| Përmbajtje shpifëse për politikanët (1.1.1) | Apple | Çdo pohim për një person ka dokument burimi; pa vlerësime personale, vetëm fakte dhe citime. |
| Privatësia | Të dy | Faqe publike `site/privatesia.html` (privatësia, kushtet, fshirja). Fshirja e llogarisë brenda aplikacionit (Raporti im). |
| Llogari pa fshirje (5.1.1 v) | Të dy | Butoni "Fshij llogarinë dhe të dhënat" duhet të mbetet gjithmonë. |
| Hyrje me Google/Facebook | Apple (4.8) | Nuk e shtojmë. Nëse shtohet ndonjëherë, duhet edhe "Sign in with Apple". |
| Llogari e detyrueshme | Apple (5.1.1) | Platforma përdoret plotësisht pa llogari. Vetëm «Raporti i detajuar» sipas porosisë kërkon llogari dhe pagesë (vendim i pronarit, 23.12.2026), si edhe shkarkimi i tabelave në Excel për abonentë (1.1.2027). |
| Shitje e përmbajtjes digjitale (3.1.1) | Të dy | Në aplikacion (`MPAPP`) nuk ka çmim, buton porosie as lidhje pagese. Kush e ka blerë në shfletues, e hap raportin pasi të hyjë. Para dorëzimit në Apple vendoset nëse shtohet blerja brenda aplikacionit (rregulli 3.1.3 b). |

## 2. Llogaritë e zhvilluesit (para dorëzimit)

- Hapen në emër të **organizatës** (OJQ-ja), jo personale: duhet numri **D-U-N-S** (falas, nga Dun & Bradstreet) dhe faqe interneti me domen të organizatës.
- **Google Play:** llogaria e organizatës nuk e ka kushtin e testimit të mbyllur (12 testues për 14 ditë) që e kanë llogaritë personale të reja. Tarifa: 25 USD një herë.
- **Apple:** 99 USD në vit. Nga Kosova ka probleme të njohura me pagesën dhe verifikimin e dokumentit. Përdor kartë që pranon tarifim në USD; nëse nuk kalon, kërko ndihmë nga Apple Developer Support me numrin e rastit.
- Emaili i kontaktit me domenin tonë (info@...) duhet të jetë aktiv: vendoset te `privatesia.html` dhe `mbeshtetja.html` (`id="kontakti"`).

## 3. Veçoritë vendase për aplikacionin (që të kalojë rregullin 4.2 të Apple)

Prioriteti 1 (para dorëzimit të parë):
1. ✅ (23.12.2026, në faqe; në aplikacionin vendas duhen lidhur me APNs/FCM) **Njoftime të personalizuara**: kur del një vendim i Qeverisë ose ndryshon statusi i një premtimi në temat/komunën e zgjedhur.
2. ✅ (23.12.2026, në faqe) **Ndjek këtë premtim** ⭐: përdoruesi ruan premtime/komuna dhe ka listën e vet "Të ndjekurat", me ndryshimet që nga vizita e fundit.
3. **Funksionim i plotë pa internet**: të dhënat ruhen në pajisje, me datën e përditësimit të fundit.
4. **Widget në ekranin kryesor**: "Komuna ime" (realizimi në shirit) dhe "Premtimi i ditës".
5. **Ndarje vendase si kartë-imazh** (fleta e ndarjes së telefonit) për çdo kartë.

Prioriteti 2:
6. Shkurtore (3D Touch / prekje e gjatë mbi ikonë): Qeveria, Komuna ime, Raporti im (në manifest janë shtuar).
7. Kërkim nga Spotlight/Siri për komunat dhe ministritë.
8. Lexim me zë i përmbledhjes së kartës (për qytetarët që lexojnë më pak).
9. Kujtues për afatet: "Afati i këtij premtimi mbaron pas 30 ditësh".

Rregull: veçoritë duhet të punojnë realisht në shqyrtim. Njoftimet e thjeshta vetëm nuk mjaftojnë.

## 4. Mënyra e ndërtimit

- **Android:** Trusted Web Activity (Bubblewrap/PWABuilder) me `start_url` `./?app=android` dhe Digital Asset Links (`.well-known/assetlinks.json` në domenin tonë).
- **iOS:** mbështjellës me Capacitor, me `?app=ios`, plus veçoritë vendase të pikës 3 si shtojca.
- Faqja e njëjtë shërben për të tri (shfletues, Android, iOS). Ndryshimet që varen nga dyqani bëhen vetëm me `MPAPP` / `html[data-app]`, kurrë me kopje të veçantë të faqes.

## 5. Para çdo publikimi (lista e shkurtër)

- [ ] `python3 motor/kontrollo_dyqanet.py` pa gabime.
- [ ] Asnjë lidhje pagese, dhurimi ose shitjeje nuk shfaqet kur `MPAPP` është aktiv.
- [ ] Çdo shifër e re qeveritare ka lidhje te burimi zyrtar.
- [ ] Shënimi i pavarësisë mbetet në fund të faqes.
- [ ] Asnjë mbledhje e re e të dhënave personale pa e shtuar te `privatesia.html` dhe te etiketa e privatësisë në dyqane.
- [ ] Asnjë skript i palëve të treta për gjurmim/reklama (do të kërkonte App Tracking Transparency).
