# Ditari i punës — Pasqyra e Kosovës

Ky skedar është kujtesa e punës mes seancave. Çdo seancë e re nis duke e lexuar, çdo seancë mbyllet duke e përditësuar.
Rregullat e punës: aftësia `pasqyra-e-kosoves` dhe manuali «Manuali i punës me Claude për Pasqyrën e Kosovës».

## Rutina

**Në fillim të seancës**
1. Lexo këtë skedar, `CLAUDE.md` dhe `data/punet-e-hapura.md`.
2. Kontrollo workflow-t: `gh run list -L 10` (të gjithë duhet të jenë `success`).
3. Merr prioritetin e parë të pambyllur nga lista më poshtë, përveç kur pronari cakton tjetër.

**Para çdo commit-i**
- `python3 motor/kontrollo_dyqanet.py` pa gabime.
- Çdo shifër e re: burimi origjinal + burimi i dytë, të shënuara në `data/`.

**Në fund të seancës**
- Shto një hyrje te «Regjistri i seancave» (çfarë u bë, çfarë mbetet, rreziqet).
- Përditëso «Prioritetet» dhe «Presin vendimin e pronarit».

## Prioritetet (renditja sipas rëndësisë për publikim)

1. **Lansimi publik — i shtyrë, pa datë (vendos pronari).** Deri atëherë `noindex` dhe `Disallow: /` mbeten; mos i hiq pa urdhër të qartë. Kur të caktohet data, ndiq listën te `docs/AFATET.md`:
   - [ ] Hiq `noindex` (index.html, site/index.html, site/bilanci.html, site/arritjet.html; admin.html mbetet).
   - [ ] `robots.txt`: lë vetëm rregullat e komentit në krye.
   - [ ] Pas publikimit: kontrollo faqen live, pamjen e lidhjes së ndarë dhe të dhënat e strukturuara.
2. [x] (22.12: 4.12%, nga ASKdata) **BPV TM3-2026 (ASK, 14.12.2026)** — lexo publikimin dhe përditëso rritjen ekonomike tremujore. Më 14.12 (22:40) nuk u arrit: faqja Releases ngarkohet me JS dhe tabelat PxWeb dalin nga kopje e vjetër (TM1/TM2). Provo nga Chrome ose kërko te askdata «Rritja reale e BPV-së … 2026/TM3».
3. **Seritë e rishikuara të BPV-së (ASK, 18.12.2026)** — [22.12: PBB dhe rritja u përditësuan; mbeten PBB/frymë dhe përqindjet ndaj PBB-së, kur t'i botojnë ASK/BQK/IMF] — përditëso PBB, PBB/frymë, rritjen, borxhin/PBB, remitencat/PBB, deficitin/PBB dhe çdo përqindje ndaj PBB-së.
4. **Anketa e Fuqisë Punëtore TM3-2026 (ASK, 23.12.2026)** — përditëso punësimin, papunësinë, pjesëmarrjen.
5. [x] **Testi në telefon (400 px), shpejtësia, PWA** — 14.12: 5 faqet pa tejkalim horizontal, pa butona më të vegjël se 24 px, ngarkim ~2.5–3 s lokalisht, pa gabime JS; manifesti dhe sw.js (v136) në rregull. Mbetet testi në një telefon të vërtetë (pronari). Shënim i vogël: ikonat kanë `purpose: "any maskable"` bashkë; më mirë dy ikona të ndara.
6. **PKZH: 6 shuma të fshehura** (MAPL 1.2.1, MMPHI 2.2.1, MASHTI 1.11.4, MAPL 3.2.1, ZKM 3.3.3, MPJD 2.4.1) — lexim manual i PDF-së.
7. **Shifrat nga OCR** (Kaçanik, Viti, Vushtrri, Skenderaj) — krahasim me PDF-në origjinale, pastaj publikim (`data/ocr-pa-verifikuar.md`).
8. **Komunat pa raport vjetor** dhe investimet kapitale 2025 në Word/docx — shih `data/punet-e-hapura.md`.
9. **PKZH, dallimet në numërim** te objektivat 6, 8 dhe 11 — kontrollo faqet e PDF-së.
10. **Rishikimi afatmesëm i SKZH 2030** — kur Qeveria ta miratojë, zëvendëso treguesit dhe caqet.
11. **Kryqëzimi i vlerësimeve me një burim (rregulli kundër lojës me numra)** — 32 nga 42 vlerësimet e realizimit (data/realizimi-matja.json) mbështeten në një burim të vetëm (kryesisht KE 2026 ose ZKA). Për secilin: faqja e ministrisë, vendimet e Qeverisë, ASK/raport ndërkombëtar ose OJQ; shto burimin te `burimet` vetëm kur e mbështet vërtet vlerësimin.
12. **🔁 Aktivitetet e bartura nga plani në plan** — krahaso PKZH 2021-2025 me SKZH/PKZH 2025-2027 dhe projektligjet 2026-2028; shëno ato që përsëriten. Rregulli në faqe thotë «Së shpejti»: pas zbatimit hiqe këtë fjalë.
13. **Klasifikimi letër/terren për aktivitetet e reja** — çdo hyrje e re te realizimi.json kërkon hyrje te realizimi-matja.json (ndertimi.py ndalon ndryshe).
14. **Faqet `rks-gov.net` refuzojnë serverët e GitHub-it** (17.12) — *rruga rezervë u ndërtua në të njëjtën ditë (`motor/rezerva.py`): motori dhe arkivimi marrin kopjen e Internet Archive kur faqja zyrtare refuzon; mbetet të shihet në ekzekutimin e parë nëse Internet Archive i arrin këto faqe.* 248 lidhje dhe 2 burime të motorit (vendimet e Qeverisë) nuk arrihen nga workflow-t, pra përditësimi automatik nga kryeministri.rks-gov.net nuk funksionon. Zgjidhje për t'u provuar: leximi përmes Internet Archive (`web.archive.org/web/2026/...`) ose një runner/ndërmjetës në Evropë. Deri atëherë këto burime përditësohen në seancë.
15. **Lidhje burimesh me 404/500 (Roja, 17.12):** amkmk.rks-gov.net (raporti ZKA 2023 MKRS), epi.yale.edu/measure/2024/EPI, vetevendosje.org (zotimet 2025-2029 — zgjidhur 31.12: programi gjendet te vetevendosje.ch), pdk.info (programi 2026) dhe një kopje e PDK-së, taxsummaries.pwc.com, internationalbudget.org. Për secilën: gjej adresën e re në faqen e institucionit ose lidhe me kopjen te `arkivi/`. Lista e përditësuar është te njoftimi «⚠️ Roja» në GitHub.

## Presin vendimin e pronarit

- **PBB për frymë te zotimi «mbi €10,000» (22.12):** ASK e rishikoi PBB-në (2024: €10.35 → €12.65 mld; 2025: €13.64 mld). Me popullsinë e ASK-së (1,582,322) kjo jep rreth €8,620 për 2025 (llogaritje jona), pra rreth 86% e synimit dhe jo 65%. Kartat e zotimit NUK u prekën. **Pronari (22.12, 08:54): «Njëherë mos ndrysho asgjë»: mbetet €6,459 / 65%, pa shënim, deri me urdhër.** Kujdes: ASK llogariti €6,459 me 1,602,515 banorë; me këtë numër 2025 del €8,514 (85%).

- Sekreti `ANTHROPIC_API_KEY` te GitHub Actions për draftet e AI-së (23.12).
- Data e re e lansimit publik.
- Adresa e emailit për kontakt dhe korrigjime (e detyrueshme për App Store dhe Google Play; `kontrollo_dyqanet.py` e paralajmëron).
- Domeni (nëse ndryshon adresa, shih `docs/AFATET.md`).
- Google Search Console dhe Bing Webmaster Tools (me llogarinë e pronarit).
- Testi me 2 persona dhe testi i statistikave nga telefoni.
- Autori / «Rreth nesh».

## Regjistri i seancave

### 31.12.2026 (vazhdim) — ekspozeja e Kurtit për programin qeveritar (13.09.2026)
- Lexuar e plotë nga Kryeministria (lidhja nga pronari); teksti i plotë ruhet te `arkivi/dokumentet/kryeministri.rks-gov.net/ekspoze-kurti-programi-qeveritar-2026-09-13.txt` (arkivimi automatik nuk ruan faqe HTML).
- 14 zotime fjalë për fjalë te `data/fjalet-publike.json` (+ FJP në faqe; gjithsej 21): Buxheti 2027 «në tetor» → u dërgua më 2.11 (🟡 me vonesë, dëshmi: vendimi i mbledhjes 9); municioni «brenda 2026» (afati sot); Superpuna për gratë deri 13.03.2027; shtesat 60/90 €; investimet kapitale > 1 mld €; 1,000 gra në FSK; 200 inspektorë; 15 qendra inovacioni; aviokompani publike; Xhandarmëria; deponia e Mirashit; paga e 13-të; hekurudha Gjakovë–Shkodër; Brezovica.
- Dallim i dukshëm me programin zgjedhor: në ekspoze, 90 € për fëmijë lidhen me «familjet me tre e më shumë fëmijë»; aviokompania dhe Xhandarmëria janë zotime të reja.
- Kurti thotë se edhe ekspozeja e shkurtit 2026 (11.02.2026, para votimit 66–49) mbetet e vlefshme → **në radhë**. Provuar pa sukses (31.12): kërkimi në faqe `?s=ekspoze` (nuk ngarkohet në shfletuesin në re), 3 kërkime në ueb (shqip/anglisht); gjenden vetëm fjalimet e 12.02 dhe 17.02. Mbetet: lista «Fjalimet» faqe pas faqe për shkurtin 2026, faqja e Kuvendit (transkripti i seancës së 11.02.2026).
- Pas 1.1.2027: kontrollo nisjen e prodhimit të municionit (Ministria e Mbrojtjes, vendimet e Qeverisë).
- **Të arriturat e Qeverisë (faqja kryeministri.rks-gov.net/te-arriturat-kryesore-te-qeverise-kurti/, nga pronari):** 4 PDF (Kurti 1, 2, 3 dhe «Kurti 4 – 100 ditëshi», ngarkuar 11/2026) u radhitën te `arkivi-shtese.json`. **Në radhë pas arkivimit:** lexo raportin 100 ditë të Kurti 4 dhe Kurti 3, krahaso çdo pohim me shifrat tona (ASK, BQK, FMN) dhe me 14 zotimet e ekspozesë; shto te `qeveria-arritjet.json`/bilanci si vetëvlerësim, jo si dëshmi e pavarur.

### 31.12.2026 — programi i VV-së në platformë
- **Gjetja:** programi zyrtar i VV-së «Zotimet: Siguri dhe Begati» (zgjedhjet 28.12.2025, mandati 2025–2029) gjendet te faqja e degës së VV-së në Zvicër, https://vetevendosje.ch/programi-vv/ (lidhja e dhënë nga pronari), me PDF në vetevendosje.org/zotimet-siguri-dhe-begati.pdf. Platforma deri tani shkruante «VV nuk e ka publikuar programin», gjë që nuk qëndron më.
- **Lexuar i plotë** në shfletues: letra e Kurtit, «Pesë vendimet e para», 24 fusha. Për zgjedhjet e 7.6.2026 nuk gjetëm program tjetër të VV-së.
- **Futur:** qëndrimi i VV-së te 36 pohimet e «Kush e thotë?» (`pohimet-partive.json`), te 16 nga 18 çështjet (`programet-partive.json`; pa rresht: media, banesat për çiftet e reja), te 21 nga 29 propozimet krah për krah (`propozimet-partive.json`, edhe kolona VV në faqe) dhe te «Çfarë u premtua në fushatë» (4 parti). Burimi `vvprog` → vetevendosje.ch. Referencat janë sipas seksionit, jo faqes së PDF-së.
- **Verifikim i pavarur** (agjent i veçantë, me shfletues): asnjë shifër e shpikur, asnjë qëndrim i gabuar; 8 korrigjime formulimi u zbatuan (gazi natyror «nuk e përmend», check-up «brenda vitit», arsimi falas si masë e realizuar, «mësimdhënës me doktoraturë», PBB 12 mld € «në 2026, projeksion», pensioni 150 € «në dhjetor 2025», Kosova A, diaspora).
- **Arkivimi:** PDF-ja në vetevendosje.org jep 404 (roboti dhe shfletuesi, 31.12); u hoq nga `arkivi-shtese.json` dhe u shënua «hequr» te `lidhjet-verifikuara.json`. Teksti i plotë i faqes vetevendosje.ch (letra, 5 vendimet, 24 fushat) ruhet te `arkivi/dokumentet/vetevendosje.ch/vv-zotimet-siguri-dhe-begati-2025.txt`. Internet Archive është i bllokuar për shfletuesin e seancës.
- **Mbetet:** pas arkivimit, të shtohen numrat e faqeve të PDF-së te `vendi` dhe të kontrollohet që PDF-ja = teksti i faqes; zotimet e VV-së (p.sh. 5 vendimet e para: paga e 13-të, ligji për çmimet tavan, pakoja kundër inflacionit 200 mln €) të lidhen me ndjekjen e realizimit te «Qeveria 2026-2030».

### 17.12.2026 (mbrëmje) — kontrollet automatike
- **Porta e cilësisë** (`.github/workflows/porta.yml`): në çdo push ekzekuton `kontrollo_gjithcka.py`; kur dështon hap issue «❌ Porta e cilësisë nuk kaloi» (pronari merr email), e mbyll kur kalon.
- **Kontrolli i integritetit** (`motor/kontrollo_te_dhenat.py`, pjesë e portës): JSON i të dhënave, sintaksa JavaScript e faqeve, lidhjet e brendshme dhe ikonat, pa portale lajmesh, shumat ≥ 1 miliard në miliardë, «Drenas», YAML i workflow-ve, data në të ardhmen. U provua me 6 gabime të futura qëllimisht: të gjitha u kapën.
- **Roja e platformës** (`motor/roja.py` + `roja.yml`): çdo ditë dhe pas motorit/arkivimit kontrollon workflow-t e dështuar ose të ndalur, gabimet që fsheh `continue-on-error`, lidhjet 404/500 (të ndara nga ato të paarritshme nga GitHub), dokumentet e paarkivuara dhe faqen live; një issue i vetëm «⚠️ Roja» me gjendjen e fundit.
- **Porta lokale** `.githooks/pre-commit` (aktivizim: `git config core.hooksPath .githooks`).
- `kontrollo_lidhjet.py`: nuk i numëron më butonat «Shpërndaje» si lidhje të prishura dhe nuk i pret adresat me kllapa (EULEX).
- Rregulli i miliardëve: 4 shuma te «mint» (IHD 1.10 miliardë; bilanci i mallrave -3.57/-4.93/-5.63 miliardë) u kthyen nga milionë në miliardë.
- Gjetje: prioritetet 14 dhe 15 më lart.

### 17.12.2026 (vazhdim, 20:40) — vendimet 13–21 në faqe, rruga rezervë
- **Vendimet e Qeverisë:** faqja tregonte vetëm mbledhjet 4–12 (lista `MATDEC` në `site/index.html`). U shtuan mbledhjet 13–21 (23.11–14.12.2026) nga PDF-të zyrtare të arkivuara, me pikat kryesore në gjuhë të thjeshtë; edhe `data/vendimet.json` (kontrolluar 17.12). Datat u kryqëzuan me listën në kryeministri.rks-gov.net/dokumente. Etiketa tani thotë «N pika kryesore», jo «N vendime» (p.sh. mbledhja 18 ka 17 vendime, ne japim 5 pikat kryesore). Verifikimi i pavarur (agjent i veçantë): të gjitha shifrat dhe datat përputhen; u korrigjuan «nis shpronësimi» → «vazhdon shqyrtimi i kërkesës» (15, 18), qiradhënia në Hanin e Elezit (Dogana është qiradhënëse, 13), data 26.08 (njoftimi i thirrjes), «kontingjencat» (14).
- **Mbledhja e 22-të (16.12.2026):** adresa e PDF-së u gjet dhe u shtua te `data/arkivi-shtese.json`; pas arkivimit lexohet dhe shtohet.
- **Mbledhja e 22-të (16.12.2026)** u arkivua nga roboti (pas shtimit te arkivi-shtese), u lexua dhe u shtua në faqe: lirimi doganor i veturave nga BE/MB/EFTA nga 1.1.2027, pagesa me prapavepruese e shtesës për përvojën (36.45 mln €, KO79/23), 30 mln € dividendë nga ndërmarrjet publike, Lista e Infrastrukturës Kritike, peizazhi i mbrojtur i Përlepnicës, propozimi për drejtorin e Policisë. Verifikuar nga agjent i pavarur; u saktësuan «i rekomandohet Kryeministrit» dhe përjashtimi për shtesën tranzitore.
- **Ekzekutimi i parë pas rrugës rezervë:** motori 0 gabime (burimet e Qeverisë u lexuan); arkivimi: 12 dokumente të reja, dështimet 18 → 7. Kufi 20 min për rezervën në arkivim (afati i workflow-t).
- **Lidhjet e prishura (prioriteti 15), 21:40–22:10:** EPI ishte bllokim i robotit; burimi u korrigjua te EPI 2026 (epi.yale.edu/node/51146, Evropa Lindore), vlerat 46/55/56/69/76 u verifikuan, Kosova nuk përfshihet. PwC dhe IBP: 500 vetëm për robotin (pa ndryshim). VV «Zotimet 2025–2029»: 404 i vërtetë, faqja u hoq nga partia (kërkimi në faqe nuk e gjen) — shënuar te burimet. PDK «programi 2026»: 404, menyja lidh vetëm Programin Elektoral 2025 (i arkivuar, i lexuar) — paralajmërimi u përditësua. ZKA MKRS 2025 (reportId=8302, PDF 2026_eb32250e…) u gjet në faqen e ZKA-së dhe u radhit për arkivim; pas arkivimit duhet lexuar dhe zëvendësuar prova e auditimit 2023 te `mkrs`.
- **ZKA, auditimet 2025 (publikuar qershor 2026):** MKRS u lexua me OCR (59 f.; tabela e buxhetit f. 35 e kthyer anash, lexuar si figurë) dhe u shtua si prova më e re te qëllimi «Trashëgimia kulturore»: opinion i kualifikuar, investimet kapitale 34.87/43.96 mln € (79%), 24 rekomandime (10 të përsëritura), nga 17 të 2024: 6 zbatuar, 1 pjesërisht, 10 jo. Verifikuar nga agjent i pavarur; u korrigjuan: draft-rregulloret (ishin për klasifikimin e pozitave, u hoqën), 54% i atribuohet raportit të 2023, 12.99 → 13.00 mln €. Në radhë për arkivim dhe leximi: MMPHI (reportId 8262), MPB (8306), MASHTI (8250) për 2025 — platforma përdor ende auditimet 2023/2024 për këto ministri. OCR-ja e MKRS ruhet si `…174d7f38.ocr2.txt`.
- **ZKA 2025 edhe për MPB, MMPHI, MASHTI** (OCR; tabelat e buxhetit lexuar si figurë): MPB 78% investime kapitale, 10.07 mln € paga policie me vendime gjyqësore të keqklasifikuara, 7/12 rekomandime të përsëritura; MMPHI 74% (179.91/244.35 mln €), asnjë nga 13 rekomandimet e 2024 i zbatuar plotësisht; MASHTI 90% (33.39/37.16 mln €), 8/15 rekomandime të pazbatuara. Verifikuar nga agjent i pavarur: të gjitha OK.
- **Kryeministria ndryshoi adresat:** lidhjet `?p=NNN` nuk punojnë më; faqet kanë adresa me emër (`/news/…`). U zëvendësuan dy: fjalimi 30.10.2024 (projektbuxheti 2025) dhe mbledhja 273 (31.10.2025). Kërkimi në faqe (`?s=…`) i gjen.
- **Roja më e saktë:** `data/lidhjet-verifikuara.json` — lidhjet e kontrolluara me shfletues (PwC, IBP, EPI punojnë; VV dhe PDK «hequr», të ruajtura si dëshmi) dalin si «të njohura» për 30 ditë; dështimet e para të kopjes publike për dokumente të reja nuk dalin si problem para 2 ditësh (`gabim_qe_nga`).
- **Bllokuar nga kontrolli i sigurisë:** etiketimi automatik `faqja-vNN` te Porta (do t'i jepte workflow-t `contents: write`); seancat e Claude-it nuk mund të shtyjnë etiketa. Vendim i pronarit (shih përmbledhjen e seancës).
- **Seancë paralele:** një seancë tjetër Claude (commit c5e5926, 21:42) punoi njëkohësisht në të njëjtat skedarë (Roja «cancelled», AMMKM → kopja e arkivit, `docs/RIKTHIMI.md`). Pa konflikt; rreshti im i dyfishtë te Roja u hoq.
- **Kopja publike (Supabase) — rrezik i hapur:** funksioni `arkivi-ngarko` e lexon regjistrin (GET 200) dhe pastaj ngec 150 s pa e ngarkuar skedarin (503), për 10 dokumente; këtë mëngjes funksionoi. Për ta mos humbur kohën: `arkivo_kopje.py` ndalon pas 3 dështimeve radhazi dhe riprovon herën tjetër; Roja e raporton. Duhet hetuar funksioni në Supabase (leximi i trupit të kërkesës). 2 dokumente me 403 janë sepse regjistrimi lexon indeksin para commit-it; kalojnë në ekzekutimin tjetër.
- **Rruga rezervë** `motor/rezerva.py`: vetëm për gabime rrjeti (jo 404), «Save Page Now» + kopja më e afërt e Internet Archive; motori e refuzon kopjen më të vjetër se 21 ditë dhe e shënon (`kopja`) në çdo ndryshim; arkivimi e shënon te `marre_nga`. Prova pa rrjet te `test_motor.py`.

### 14.12.2026
- U krijua ky ditar dhe aftësia `pasqyra-e-kosoves`; u shkrua manuali i punës me Claude.
- Gjendja: të gjithë workflow-t `success` (Publiko, Përditëso të dhënat, Arkivo dokumentet); `kontrollo_dyqanet.py` kalon, me paralajmërimin për emailin e kontaktit.
- Puna e fundit para kësaj seance: moduli «Shqetësimet e qytetarit» në faqen e parë (14.12, 16:38).
- Testi në telefon (400 px) dhe PWA: kaloi (shih prioritetin 5).
- BPV TM3-2026: publikimi i ASK-së ende i paarritshëm nga mjetet; provohet në seancën e radhës.
- 22:23: pronari njoftoi se lansimi i 15.12 është shtyrë, pa datë të re. Puna vazhdon me prioritetet 2–10; lansimi pret vendimin e tij.

### 14.12.2026 (seanca e dytë, 23:00)
- **Shifrat e kryefaqes u konfirmuan nga dokumenti origjinal:** inflacioni 6.8% (BQK, VTE TM2 2026, f. 9) dhe rritja 4.1% TM2 (po aty, f. 7); paga në sektorin publik €840 (ASK, Niveli i pagave 2025, f. 1); Komunat 43.46% (MAPL, Raporti i Performancës 2025, f. 9). Burimi i kartës «Komunat» u korrigjua te raporti i performancës (më parë lidhej gabimisht me raportin e funksionimit).
- BPV TM3-2026: askdata PxWeb ende ka vetëm deri në TM2 2026; provo përsëri nga Chrome ose kur kopja të përditësohet.
- Prioriteti 6 (7 shumat e fshehura të PKZH): teksti i PDF-së është i ç'rregulluar (kodimi dhe kolonat); duhet pamje vizuale e faqeve (ZKM 3.3.3 f. 33, MPJD 2.4.1 f. 43, MPB 4.3.4 f. 30, MMPHI 2.2.1 f. 15). Nuk u përfundua; mbeten të fshehura.
- 23:10, leximi i 7 shumave të fshehura: faqet e PDF-së (A3, tabelë shumë e gjerë) nuk lexohen vizualisht në rezolucion normal; teksti me `pdftotext -layout` e gjen rreshtin vetëm për disa. Rezultat: asnjë shumë nuk u konfirmua, prandaj të 7-ta mbeten të fshehura. Vërejtje: «Granti për komunat sipas performancës» (MAPL 3.2.1, €0.04 mln në të dhënat tona) ka rresht të ngjashëm te 10.3.1 (f. 41) me shuma prej €4.5 mln — shuma jonë ka gjasa të jetë e gabuar; mos e shfaq pa kontroll me PDF-në në rezolucion të lartë (rreth 250 dpi, prerje e kolonës së shumave). MMPHI 2.2.1 (SPAK) dhe MPJD 2.4.1 (f. 43, rreshti 11.2.6 ka 60,000 €) kërkojnë po ashtu prerje të faqes.
- 22:50, përdoruesi dërgoi dokumentin «SKZH 2030 — Rishikimi Afatmesëm (nëntor 2026)». Arkivuar (docx + txt). Është draft i pamiratuar → treguesit në faqe nuk ndryshohen (prioriteti 10 mbetet i hapur deri në miratim). Shih data/punet-e-hapura.md. Rritja 3.6% (2025) e faqes përputhet me dokumentin.
- 23:45, arkivuar 4 dokumente të dërguara nga pronari: SKZH 2016–2021 Raporti i parë i zbatimit (tetor 2018, 71 f.; + .txt), ZPS Korniza e monitorimit SKZH 2030 (xlsx, 14.02.2022), ZPS Parimet dhe metodologjia e treguesve (docx), ZPS Tabela e përmbajtjes (xlsx). Plani Strategjik dhe Operacional (101 f.) ishte tashmë në arkiv (md5 i njëjtë). Precedent për realizimin: raporti 2016–2021 (fund 2017) – 7% e aktiviteteve të përfunduara, 24% progres i avancuar, vonesa te 25%; Shtylla 4: 5% plotësisht, 24% në rrugë, 57% filluar, 14% jo. Nuk u shtua asgjë në faqe (kërkesa e pronarit).
- 15.12 (prioriteti 7, Kaçanik): OCR-i i Raportit të Ekzekutivit 2025 u krahasua me PDF-në origjinale (f. 71, kontroll vizual): 1 projekt kapital në proces (kioskat për biznese, 2025→2026) dhe 3 të përfunduara (shkallët mbi Gurin e Shpuar, hapësirat rekreative faza I, ballkoni panoramik); shtuar 4 rreshta te komunat-plani-veprimit (pretendim i komunës, pa shuma). Viti, Vushtrri, Skenderaj: raportet/planet janë narrative ose plane pa status zbatimi; nuk dolën punë të gjysmuara të verifikueshme — presin raportet 6-mujore 2026. Mbeten: Kllinë, Malishevë, Rahovec, Dragash, Graçanicë.
- 15.12, komunat (vazhdim): Kllinë (Dresnik, në tenderim) dhe Dragash (5 projekte të ritenderuara 2025) shtuar nga raportet 2025, të verifikuara vizualisht me PDF-të (Kllinë f. 27; Dragash f. 8, 41). Malishevë (plan 2025, 156 rreshta OCR), Rahovec (plan 2026), Graçanicë (vendim 52 rreshta) nuk kanë status zbatimi; presin raporte 6-mujore 2026. Dragash raporton edhe ujësjellësin për 15 fshatra si të përfunduar (shtator 2025) — jo shtuar, OCR i paverifikuar.
- 15.12 (pasdite): Ferizaj – 5 projekte me përqindje nga Raporti i punës 2025 (teksti i PDF-së, jo OCR; f. 70, 71, 73, 91). Plani i Ferizajt 2026 është plan pune pa status. Podujevë (docx Programi 2026) dhe Mitrovicë e Jugut (draft PLV) mbeten për lexim.
- 15.12, Gjilan: 13 projekte kapitale nga tabela e Raportit të punës 2025 (f. 191, verifikuar vizualisht): 6 në proces, 2 në përgatitje, 1 pa të dhëna (Qarkorja €6 mln, MMPHI), 3 shkolla të përfunduara (FKEE; natyra e punimeve nuk thuhet në tabelë). Podujevë: RPT-2025 është raport prokurimi (pa status zbatimi) dhe Programi 2026 është plan; nuk shtuam rreshta. Mitrovicë e Jugut (draft PLV) pa lexuar.
- 15.12, Pejë: 5 LOTE kanale ujitjeje nga Raporti vjetor 2025 (tabela 3.1, PDF f. 30, verifikuar vizualisht): LOT 3 me punime të ndërprera (status «Ngecur», €41,000 paguar nga €128,994.50). Gjakovë: vetëm draft i planit të transparencës + plan pune 2026; pa status. Prishtinë: vetëm raport financiar. Shtime, Istog, Junik, Fushë Kosovë, Mamushë: plane/raporte financiare pa status. Drenas = Gllogoc (raporti 6-mujor 2026 i përdorur më parë).
- 15.12, komunat: dokumentet e arkivuara për Suharekë (tabelë kontratash pa progres), Mitrovicë e Jugut (draft PLV, buxhet), Gjakovë, Prishtinë nuk japin status zbatimi → asnjë rreshtë i ri. Në arkivo-shtese u shtuan për robotin: Kamenicë «Raporti i Kryetarit» 6-mujori 2026 (tabela e investimeve kapitale f. 163–168, kontratat DUPH f. 215–222: lexohet me PDF-në e arkivuar, jo me përmbledhje), Rahovec raporti 6-mujor 2026 (docx), Gjakovë Informata II financiare korrik 2026. Pas arkivimit: lexo dhe shto rreshta.
- 15.12 (17:50), Kamenicë: 14 rreshta nga Raporti 6-mujor 2026 (f. 163–164 tenderime; f. 215–222 tabela e kontratave DUPH, verifikuar vizualisht): sallë sportive (2.55%, ngecur), çerdhja në Roganë (vonuar; pagesë €44,957.82 e papaguar nga Ministria; kontratë e dytë ngecur: koordinata mbi prona private), trotuare dhe salla e Kuvendit vonuar. Kolona e statusit «Vonuar» dhe «Ngecur» të përdorura. Rreshti i katastrit (€5,476.25, 784 ditë) nuk u shtua: shënimi i komunës është i paqartë.
- 15.12 (18:00): Gjakovë – Informata II financiare (korrik 2026): vetëm shifra agregate (shpenzimet kapitale 57.99% e €11.29 mln të alokuara; buxheti 2026 €44.62 mln, 75.08% i shpenzuar nga alokimet); pa status projektesh, asnjë rresht i ri. Për robotin shtuar: Rahovec (2 raporte pune 6-mujore 2026), Malishevë (raporti vjetor 2025), Kamenicë (raport i bashkuar), Mitrovicë e Jugut (QKMF 6-mujor). Pas arkivimit: lexo për projekte kapitale me status.
- 15.12 (18:20): Rahovec (6 rreshta nga raporti 6-mujor 2026 i Drejtorisë së Shërbimeve Publike, docx, tekst i drejtpërdrejtë) dhe Malishevë (3 rreshta nga tregimi i raportit vjetor 2025, PDF f. 4). RREZIK I KREDIBILITETIT: tabelat e investimeve kapitale të raportit të Malishevës (f. 110–114) mbajnë etiketa «PR 2023»/«PR 2022» dhe #REF! (27 shfaqje «PR 2023») — duket se janë kopjuar nga viti i vjetër; NUK u përdorën. Rahovec dhe Malishevë: nuk kanë tabela me vlera për projekte. Tani 18 komuna me aktivitete të regjistruara.

## 15.12.2026 (mbrëmje) — Mitrovicë e Jugut QKMF, Kamenicë i bashkuar, Suharekë
- QKMF "Dr. Nexhat Çuni" (raport 6-mujor 2026): statistika shërbimesh shëndetësore, pa projekte kapitale → asnjë aktivitet i shtuar.
- Kamenicë `ilovepdf_merged-16`: i njëjti raport si "RAPORTI I KRYETARIT" (dallime vetëm hapësira/format) → asgjë e re.
- Suharekë raporti vjetor 2025: tabela e kontratave (vlera, operatori, sasi), pa përqindje/status të progresit → nuk shtohet (do të ishte hamendje).
- Shtuar për arkivim: Prishtinë, materialet e Kuvendit (mars 2026). Të lexohen pasi të arkivohen.
- Mbetet: Vushtrri, Skenderaj, Istog, Podujevë, Viti, Shtime, Junik, Fushë Kosovë, Mamushë, Gjakovë, Prishtinë (rreshta me status). noindex/Disallow mbeten.

## 15.12.2026 (mbrëmje) — regjistri i mbulimit dhe kontrolli i 50 shifrave
- Krijuar `data/mbulimi.md` (38 komuna: 17 me aktivitete, 13 me dokumente pa status projektesh, 8 pa asnjë dokument). Korrigjim: më parë thashë 18 komuna me aktivitete; saktë 17.
- Mostra e rastit (50 shifra), raporti te `data/kontrolli-mostres-2026-12-15.md`: 44 të sakta, 2 defekte të korrigjuara, 1 e paverifikuar (e fshehur), 3 të pakontrolluara (ASK PxWeb).
- Defekt live i korrigjuar: karta «Papunësia» 10.9% → periudha «2025 (3 tremujorët e parë)», burimi KE (f. 61–62). Vlera e vitit të plotë: 10.8% (2024).
- Suharekë «Festari»: lidhja e burimit u korrigjua.
- Të bëhet: përsëritje e mostrës me seed tjetër nga agjent i pavarur para lançimit; kartë «kontrolluar më» për çdo shifër; faqe metodologjie publike; arkivim i IMF Neni IV 2026 (për parashikimin 10.5%).
- Dokumenti CBK_AnnualReport_2025-1 është arkivuar dy herë (dy hash-e): të pastrohet dublikati.

## 15.12.2026 (natë) — rikontrolli i pavarur i 100 shifrave
- Raporti: `data/kontrolli-i-pavarur-2026-12-15.md`. 88 të sakta, 5 gabime (rreshta komunalë), 2 burime të gabuara, 5 të paverifikueshme (IMF).
- Korrigjuar: 3 rreshta Lipjani (buxheti i plotë, jo vetëm granti), Kamenicë qen → Në proces, Kamenicë 155.000 € hequr, shënimet «raporti nuk u hap», Deçan titulli, burimi i pagave 2019/2023. sw v146.
- Mbetet: PDF e IMF-së (Neni IV 2026 / CR 2026) nga pronari, sepse roboti merr HTTP 403; pastaj verifikim i `financat-0`.
- Mbetet: rishikim i çdo rreshti komunal me kod projekti në dy fonde (Granti/Të hyrat vetanake) në të gjitha komunat; rikontroll me seed tjetër.

## 15.12.2026 (natë) — faqja e parë
- «Shqetësimet e qytetarit» u kthye në kartelë të palosshme si të tjerat (Qeveria, Komuna ime…): e mbyllur tregon titullin dhe «Çfarë më intereson mua?»; e hapur tregon 10 shqetësimet dhe lidhjen te moduli. sw v147.

## 15.12.2026 (natë) — «Çfarë premton Qeveria e re?»
- Kartat e ministrive të reja shfaqnin vetëm numrin e projektligjeve. Shtuar aktivitetet e PKZH 2025–2027 (plani në fuqi, pasi Programi 2026–2030 nuk është publikuar), sipas ministrisë paraardhëse; «Shih aktivitetet» me objektivin/masën. Realizimi: «Pa të dhëna».
- Ministritë e ndara (Financa/Punë, Mjedis/Infrastrukturë, Kulturë/Sport) shfaqin aktivitetet e paraardhëses me shënim se ndarja nuk është publikuar. Digjitalizimi (ministri e re) mbetet pa aktivitete.
- 24 aktivitete pa institucion dhe 1 me kod «MMPH» nuk shfaqen. sw v148.
- Mbetet: lista e projektligjeve të secilës ministri (tituj, tremujori) nga Programi i Projektligjeve 2026–2028; kur të publikohet Programi 2026–2030, zëvendësohet.

## 16.12.2026 — projektligjet sipas ministrive
- Krijuar `motor/nxirr_projektligjet.py` → `data/projektligjet-2026-2028.json` (174 projektligje, numra 1–174 pa boshllëk, nga Programi i Projektligjeve 2026–2028 i arkivuar); injektuar me SPEC «PRL».
- DEFEKT i vjetër i gjetur: numrat e projektligjeve sipas ministrive në faqe ishin të pasaktë (Punët e Jashtme 10 → saktë 4; Drejtësia 11 → 23; Financa/Punë/Digjitalizim/Ekonomi pa numër). Zëvendësuar me të dhënat nga dokumenti; shfaqen titujt dhe afatet.
- Tre projektligje (n. 10, 39, 45) kanë kolonë shënimi të përzier në tekst; titujt janë vendosur dorazi nga kolona e parë, statusi «Miratuar nga Qeveria më 12.02.2026». Të rikontrollohen vizualisht kundrejt PDF-së (f. 3, 6, 8).
- Zhvillimi Rajonal dhe Komunitete nuk kanë seksion në Program. sw v150.

### 16.12 (vazhdim) — projektligjet: rikontroll
- Të 174 projektligjet krahasuar me tekstin e Programit 2026–2028: afatet përputhen për të gjitha (0 mospërputhje); titujt e n10, 38, 39, 40, 41, 45 vendosur dorazi (kolona e shënimit përzihej), me statusin «Miratuar nga Qeveria më 12.02.2026».
- Sinjalizimet e mëparshme «afati larg» ishin artefakt i kontrollit (struktura me dy kolona/tri gjuhë).
- Mbetet: lexo materialet e Kuvendit të Prishtinës; raportet 6-mujore për komunat pa regjistrime; PDF i FMN-së nga pronari.

### 16.12 (paradite) — QKSS
- Pronari dërgoi qkss.org/al/publikimet/cat/26 (51 publikime 2026). Radhitur për arkivim: Barometri Kosovar i Sigurisë 2026 (besimi në institucione, kërcënimet) dhe Vlerësimi i transformimit të sektorit të mbrojtjes (plani dhjetëvjeçar i FSK-së; plani nuk është publik, pa përqindje zbatimi).
- Shifrat nga faqja (faqja e publikimit, jo PDF-ja) NUK shtohen në platformë para leximit të PDF-ve të arkivuara.
- Mbetet: lexo të dyja PDF-të pas arkivimit; vlerëso nëse Barometri jep burim për «besimi në institucione» dhe «gatishmëria» (SDG 16 / siguria).

### 16.12 (paradite) — Besimi në institucione
- PDF-të e QKSS u arkivuan (workflow mori 60 min te hapi i Internet Archive; sukses). Shifrat e faqes u kontrolluan në PDF: përputhen (FSK 86, Policia 82, KFOR 77, MM 69, AME 63, AKI 57, Qeveria 34, Partitë 18; kërcënimet 82/81/79/78/75/73/71).
- Moduli i ri `bes` («Sa u besojnë qytetarët institucioneve?», karta te «Kosova dhe bota»), të dhënat te data/besimi-2026.json (vlerat e deklaruara në tekst; jo shuma të llogaritura, sepse rrumbullakimi jep ±1).
- Mbetet: lexo raportin e mbrojtjes (QKSS, plani dhjetëvjeçar i FSK-së; pa përqindje zbatimi); pyet pronarin për emailin e kontaktit.

### 16.12 (pasdite) — «Pyete Kosovën»: komuna + temë
- Gabim i raportuar nga pronari: «Autostrada e Gjilanit» ktheu kartën e Gjilanit pa marrë parasysh temën. Rregulluar: kur komuna nuk ka aktivitet për temën, përgjigjja e thotë këtë dhe tregon planet kombëtare për temën, të shënuara «nuk është specifike për komunën». Testuar me 5 pyetje (Gjilan; Shkollat në Gjilan; autostrada; Rruga në Lipjan).
- Mbetet: autostrada Prishtinë–Gjilan–Konçul nuk ka aktivitet në të dhënat tona; kontrollo MMPHI/PKZH dhe projektbuxhetin për të.
- Pronari: gabimi i njëjtë kishte ndodhur edhe më parë. Shtuar `motor/test_pyete.py` (304 pyetje komunë+temë; kap gabimin në versionin e vjetër me dhjetëra raste, 0 gabime tani) dhe rregulli në CLAUDE.md. Rregull: çdo gabim i chat-it bëhet test para rregullimit.
- 16.12 pasdite: katër defekte të tjera të chat-it të gjetura me pyetje testuese dhe rregulluar: «undefined» te modul besimi (TYPE), «paga mesatare» kthente pagën minimale, «kush është ministri…» kthente aktivitete pa lidhje, pyetja për të drejtat e platformës kthente ligjin e autorit; pyetjet për besimin tani përgjigjen drejtpërdrejt me burim. Papunësia: karta tregon 10.8% (2024) dhe përmend 10.9% (T1–T3 2025, KE) me burim.
- Shtuar `motor/pyete_pritjet.json` (pyetje të arta) dhe `motor/kontrollo_gjithcka.py` (porta e vetme para commit-it). CLAUDE.md përditësuar.
- 16.12 mbrëmje: «Shqetësimet e qytetarit» zhvendosur në fund të faqes së parë si pllakë që hap drejtpërdrejt pyetjet (pa karten e ndërmjetme me 10 ikona). sw v155.

### 16.12 (mbrëmje) — Kontroll i faqes së Zyrës së Kryeministrit
- Gjetjet (nga faqet e kryeministri.rks-gov.net, përmes parashikimit të faqes; NUK janë ende lexuar në PDF të arkivuar, prandaj nuk shkojnë në platformë): mbledhjet 17–22 (08–16.12.2026). Programi 2026–2030 nuk është publikuar; faqja lidh ende Programin 2021–2025; nuk ka raport realizimi.
- Vendime relevante për plan/aktivitete: 06/17 shpronësim për Autostradën Prishtinë–Gjilan–Dheu i Bardhë (segmenti Banullë–Bresalë, Lipjan); 01/17 Projektligji për Komunikimet Elektronike; 02/17 ndryshimi i Ligjit të Ndryshimeve Klimatike; 13/18 koncepti i Industrisë së Mbrojtjes; 14/18 Plani i Kontingjencës për migrantët; 16/18 Plani i Kompetencave Digjitale; 01/19 Projektligji për PPP; Nr.01/20 KEK detyrim shërbimi publik (Kosova B1, deri 31.01.2027); 21: ndarje €46.03 mln për subvencione sociale/pensione.
- Radhitur për arkivim: vendimet e mbledhjeve 17–21 dhe Projektligji i PPP. Mbledhja e 22-të (16.12): 13 pika, PDF ende pa gjetur.
- Mbetet: lexo PDF-të pas arkivimit, kryqëzo me Programin e Projektligjeve 2026–2028 (statusi «miratuar nga Qeveria»), gjej PDF-në e mbledhjes së 22-të, kontrollo gjithashtu mbledhjet 1–16 të periudhës 2026.
- 16.12 mbrëmje (vazhdim): pronari kërkon të kontrollohen TË GJITHA vendimet që lidhen me realizimin e planit. Radhitur për arkivim 17 dokumente të tjera (mbledhjet 3, 4, 9, 13–16; «Të arriturat kryesore të Qeverisë Kurti 2, 2021–2026» 56 f., vetëraportim; Strategjia kundër krimit të organizuar 2026–2030; Kodi Civil; AAP; Shërbimi i Jashtëm; kreditë BEI/CEB; koncepti i identitetit digjital; 3 raporte ex-post).
- Plani i punës (pas arkivimit): (1) lexo «Të arriturat…» dhe kryqëzo pohimet me burime të pavarura; shfaqe si «pohim i Qeverisë, i paverifikuar»; (2) nxirr vendimet e mbledhjeve dhe lidhi me aktivitetet PKZH/projektligjet sipas numrit të ligjit/titullit; vendimi ≠ realizim, shfaqet si «veprim i Qeverisë» pa ndryshuar statusin; (3) gjej mbledhjet 1–12 dhe të 2021–2025 (faqja /dokumente/ ka 348 faqe; filtri sipas kategorisë ?kategoria=<slug> nuk u konfirmua).
- Gjetur edhe mbledhjet 7 (mars), 19 (maj), 33 (gusht 2026) të Qeverisë së mëparshme; numërimi rifilloi në shtator 2026 (mbledhja 3 = shtator). Mbetet mbledhjet 1–6, 8–18, 20–32 të vitit dhe 5–8, 10–12 të sezonit të ri.

### 16.12 (natë) — Supabase: rreziku i pauzës
- Kontrolluar: org në planin falas; projekti «monitori» ACTIVE_HEALTHY; RLS e ndezur në të gjitha tabelat; `abonentet` 0 rreshta (ende pa llogari). Dokumentacioni: pauzë pas 7 ditësh me pak aktivitet, rikthim deri 90 ditë, pa kopje rezervë për shkarkim në planin falas.
- Zgjidhja 1 (e bërë): workflow `Mbaj bazën e të dhënave aktive` (çdo ditë 06:17 UTC) bën GET te `dokumentet`; provuar me dispatch: sukses, Supabase dha 200. Dizajnuar të mos dështojë (exit 0 + notice).
- Zgjidhja 2 (vendim i pronarit): plani Pro para nisjes publike (pa pauzë, kopje rezervë ditore). Emailet e llogarive KURRË në depon publike.
- Shënim: `gh workflow run` nuk punon në këtë seancë (GraphQL i bllokuar); përdor `gh api -X POST repos/.../actions/workflows/<id>/dispatches -f ref=main`.

## 2026-12-16 — Kontrolli i «Të arriturat» dhe vendimeve të mbledhjeve
- Lexuar teksti i arkivuar i «Të arriturat kryesore Kurti 2»; 7 shifra krahasuar me të dhënat tona (4 përputhen, 1 i 2024-ës paraqitet si i 2025-ës, 2 pa burim të pavarur). Detajet: `data/kontrolli-te-arriturat-2026-12-16.md`. Dy versionet e dokumentit ndryshojnë (4:1 vs 5:1).
- Vendimet e mbledhjeve 17–21 verifikuar në tekstin e arkivuar (autostrada Banullë–Bresalë, Industria e Mbrojtjes, Plani i Kontingjencës, 46,029,972.00 €). Vendim ≠ realizim: statusi nuk ndryshon.
- Mbetet: mbledhjet e tjera (1–6, 8–18, 20–32 të vjetra; 5–8, 10–12 të reja), PDF-ja e mbledhjes së 22-të, lidhja me projektligjet (PPP, Komunikimet Elektronike), autostrada Prishtinë–Gjilan pa aktivitet në PKZH.

## 2026-12-16 — Kopja jashtë GitHub-it dhe kontrolli javor (miratuar nga pronari)
- `.github/workflows/kontrolli-live.yml`: çdo të hënë kontrollon faqen live (hapet, noindex, sw.js, cloud-config, privatësia, manifesti, Supabase) dhe shkruan `data/kontrolli-live.md`; nuk dështon kurrë.
- `.github/workflows/kopja-rezerve.yml`: çdo të diel `git push --mirror` te një depo e dytë jashtë GitHub-it. **Presin pronarin:** të hapë llogari falas në GitLab/Codeberg, të krijojë depon e zbrazët `kosova-arkivi-kopje` dhe të shtojë sekretin `BACKUP_GIT_URL` (Settings → Secrets → Actions). Pa të, workflow-ja vetëm njofton.
- Kopja e Supabase (llogaritë/emailet) nuk shkon kurrë në depo; plani Pro mbetet zgjidhja për kopje të bazës.

## 2026-12-17 — Rregulli i hulumtimit të thellë; vendimet e 9 mbledhjeve të lexuara
- Rregull i pronarit (CLAUDE.md): për çdo temë kontrollohet çdo faqe deri në dokumentin e fundit, çdo PDF lexohet plotësisht dhe të dhënat nxirren.
- Arkivuar dhe lexuar mbledhjet 277, 280 (2025), 285 (janar), 2 (20.02.2026), 24 (19.06), 25 (24.06), 26 (30.06), 27 (10.07.2026). Regjistri: `data/vendimet-qeverise-2026.md` (70+ vendime; rreshtat «tekst i palexueshëm» duhen lexuar nga PDF: 04/24, 02/26, 09/280, 14/280, 11/02).
- Gjetje: 03/02 (20.02.2026) Programi i Projektligjeve 2026–2028 (përputhet me të dhënat tona); 16/25 €3 mln për Masën 4.5 «Mbështetja e Mërgatës» (Pako e Ringjalljes Ekonomike); 12/280 €2.297 mln për masat 3.6, 4.5, 3.8; shpronësime rrugësh (R112, R118, Sanimi i rrëshqitjes në Hani i Elezit, Kyçja e Vitisë në autostradën «Arbën Xhaferi»); RTK €2.24 mln (27). Në tekstin zyrtar del «Gllogoc»; në platformë shkruhet «Drenas».
- Mbetet: PDF-ja e mbledhjes së 22-të (nuk gjendet); mbledhjet e vjetra 1–6, 8–18, 20–23, 28–32 dhe të reja 5–8, 10–12; lidhja e vendimeve me veprimtaritë e PKZH (Ringjallja Ekonomike) dhe projektligjet.

## 2026-12-17 — Komunat: Gjakova (nga 0 në 20 aktivitete)
- Lexuar Word-i i arkivuar «Plani i punës së ekzekutivit 2026» të Gjakovës (12 tabela, 173 rreshta) dhe Informata II Financiare (korrik 2026). Shtuar 20 projekte kapitale ≥ €200 mijë te `data/komunat-plani-veprimit.json` (127→147), të gjitha «Pa të dhëna» (komuna raporton vetëm totalin: kapitale 57.99% e shpenzuar). Provuar në chat.
- Setet e Word-it (docx) lexohen me python-docx pa rrjet; ende të palexuara: Podujevë (vetëm plan inspektori, jo kapitale), Ferizaj (plani i kryetarit), Rahovec (plani + raporti 6-mujor), Istog (raport financiar TM1), Mitrovicë e Jugut (draft PLV).
- Komuna pa asnjë dokument të indeksuar nga kërkimi (Novobërdë, Kllokot, Ranillug, Partesh, Shtërpcë, Leposaviq, Zubin Potok, Zveçan): kërkimi me site: nuk dha asgjë; mbetet provim nga faqet e tyre direkt.

## 2026-12-17 (2) — «Asnjë dokument pa lexuar»: auditi i arkivit dhe OCR me rrotullim
- Audit i 252 dokumenteve të arkivuara: 25 PDF komunale janë skanime pa tekst. OCR-i i vjetër (anglisht, pa rrotullim) kishte dalë i pakuptueshëm për tabelat anësore (p.sh. Skenderaj 45 f.) — dokumentet nuk ishin lexuar realisht.
- Shtuar `motor/ocr_rrotullim.py` (zbulon rrotullimin 0/90/180/270 për çdo faqe, normalizon ë/ç, shkruan `<pdf>.ocr2.txt`) dhe `motor/shto_veprimtari.py` (shton rreshta te komunat-plani-veprimit.json pa dublikate). OCR2 po ekzekutohet për 17 dokumente (log në skratch); përfunduar: Dragash (2), Fushë Kosovë, Kaçanik, Kllinë plani 2026.
- Lexuar dhe regjistruar: Dragash +10 rreshta (ujësjellësi 15 fshatra, QMF Krushevë, kapitalet 2025 89.24%, programi 2026 69 projekte €3.67 mln), Kaçanik +14 (rrugë, ura Nerdome, shtretërit e lumenjve të ndërprerë, kapitalet 2025: €751 mijë nga €1.16 mln).
- Word të lexuar pa projekte të matshme: Ferizaj (plani i kabinetit/zyrave), Rahovec (ZBGJ, ZKIE, plan kryetari), Istog TM1 (kapitale €2.94 mln të pashpenzuara deri në mars), Podujevë (plani i inspektorit), Mitrovicë e Jugut (draft PLV, serbisht, sektorë socialë). Mbeten për lexim: Kllinë, Obiliq, Skenderaj, Vushtrri, Viti, Mitrovicë e Veriut, Malishevë, Lipjan, Mitrovicë e Jugut (2 dok.), Rahovec (plani 2026), LDK booklet, Koncept-dokumenti i Qeverisë (91 f.).
- Kllinë +16 rreshta (plani 2026: ndriçim €219,832.50, gropa €290,850, zhavor €299,500 etj.; raporti 2025: Sferkë fushë sportive Në proces, kapitalet arsim 78.72%, FKEE €648k) — të gjitha me status sipas dokumentit; KPV tani 187 rreshta. Lipjan (raport takimi publik 26.06.2026), Malishevë (plani 2025, pa projekte të matshme në hyrje) dhe Mitrovicë e Jugut (takimi publik 30.12.2025) lexuar: përmbajtje procedurale/të përgjithshme, pa projekte me shumë — nuk shtohet asgjë pa burim të matshëm.
- Kamenicë: dokumenti 317-faqesh (procesverbalet e Kuvendit + raporti i kryetarit janar–qershor 2026) lexuar; +15 rreshta nga tabela e kontratave të komunës (vlerë, shpenzuar, %, vonesa) — 4 «Vonuar» sipas ditëve të vonesës që raporton vetë komuna, 1 «Ngecur» (salla e sporteve, probleme pronësore), 1 «Realizuar» si pretendim i komunës. Mitrovicë e Veriut: +7 prioritete të planit 2025 (pa status; raporti Janar–Qershor 2025 pret OCR). Fushë Kosovë (raport shqyrtimi publik i PZHK) lexuar: procedurë planifikimi, pa projekte. KPV: 209 rreshta.
- (3) Mitrovicë e Veriut: raporti Janar–Qershor 2025 (100 f.) lexuar — 4 projekte rrugore/parku «Realizuar» si pretendim i komunës (vlera e paguar €119,872–€248,123), muri në Bërgjan Në proces, asfaltimi 3-vjeçar €740,750 Në proces, varrezat dhe parku te Komuna Në përgatitje; Rahovec +8 (plan 2026: QMF Fortesë/Opterushë, parku industrial, ujësjellësi zona III etj., të gjitha pa status), Obiliq +3 (arsim, kapitale). Rreshtat KPV: 227→224 pas heqjes së një dublikate. Mbeten për lexim: Skenderaj, Vushtrri, Viti (OCR në vazhdim), Shtime (plan kabineti, pa projekte me shuma), Kamenicë (dokumente të tjera), Lipjan/Malishevë/Mitrovicë e Jugut (procedurale, lexuar).
- (4) Skenderaj +3 (banim social: UÇK kompleks, 15 shtëpi të reja, renovim 30; financues MMPHI, pa shumë/status), Viti +5 (KfW inkubator, Sodovinë/Buzovik efikasitet, Ramnishtë, kamion zjarrfikës >€500k — pretendim i komunës). Tabelat e prirura të Skenderajt (f. 17–44) janë plane mujore të inspektimeve të tatimit në pronë, jo projekte. Mbetet: Vushtrri plan 2026 (OCR në vazhdim). KPV: 235.
- (5) 8 komuna pa dokumente — kontroll 17.12.2026: kërkime sipas domenit për Novobërdë, Ranillug, Partesh, Kllokot (shqip) dhe Leposaviq, Zveçan, Zubin Potok, Shtërpcë (serbisht). Rezultat: faqet e tyre zyrtare tregojnë vetëm formate boshe (Kllokot: format raporti financiar 2017), procesverbal 2018 (Novobërdë), draft statuti (Zubin Potok), raport shqyrtimi publik për ORP (Shtërpcë, 14.10.2025). Asnjë plan/raport pune me projekte. Dokumentet institucionale që i mbulojnë (MAPL: performanca komunale 2024, transparenca 2025, Agjenda Evropiane, raporti për funksionimin e komunave) shtuar te data/arkivi-shtese.json për arkivim (11). Faqet kryesore nuk hapen me WebFetch (lista e lejuar) — mbetet kontroll nga shfletuesi. Lajmet e Kosovo-Online (portal) NUK përdoren si burim.
- (6) Vushtrri +13 nga plani 2026 (shkolla «Naim Frashëri» €567,698, SHFMU «Emin Duraku» €364,951, çerdhe €730,799, SHFMU «7 Marsi» €220,000 sipas tabelës së arsimit; ujësjellës, kolektor, rezervuar, stacion autobusësh, treg, rrugë — pa status). KPV: 248 aktivitete në 22 komuna. Mbetet për lexim: koncept-dokumenti i Qeverisë (91 f.), broshura e LDK (92 f.), plani i levizjafol (OCR me rrotullim), 7 xlsx, Shtime plani i kabinetit (pa projekte me shuma).
- (7) Koncept-dokumenti i Qeverisë (91 f.) lexuar: është Koncept-dokumenti për Identifikimin Elektronik/Kuletën e Identitetit Digjital (vendimi 20/11, 16.11.2026), jo dokument tjetër; shënuar te vendimet-qeverise-2026.md me lidhjen me PKZH 2.6.1. HAP I HAPUR: përditëso realizimi.json për këtë aktivitet (çelësi ME vs MDAP). Broshura e LDK (92 f.) në OCR.
- (8) Broshura «113 zotimet e LDK» (92 f.) u lexua e plotë me OCR me rrotullim dhe u indeksua te data/programet-partive.json: LDK shtuar te 13 çështje ekzistuese (shëndetësi, rrugë, turizëm, NATO, antikorrupsion, banesa, punësim i të rinjve, mësues, polici, biznes, digjital, mjedis, kulturë/sport) me numrin e zotimit dhe faqen. Çështjet pa rresht LDK (gjinia, personat me aftësi, uji, media) nuk u gjetën si zotime të qarta. HAP I MBETUR: të shtohen çështje të reja që ekzistojnë vetëm te LDK (çmimet e energjisë/TVSH, pensione, paga koeficienti 150, shtesa për lindje) kur të kenë të dhëna krahasuese nga partitë e tjera.
- (9) Prishtinë +14 (raporti financiar 2025: €71.5 mln kapitale, 98.95% e shpenzuar; projektet pa status sepse shpenzimi ≠ përfundim), Junik +8 (pjesë e shpenzimeve të 2025 janë vendime gjyqësore përmbarimore për borxhe të vjetra — shënuar në çdo rresht), Podujevë +6 (raporti vjetor i prokurimit: dy shkolla, pishina €4 mln etj.). KPV: 276. Mbeten pa aktivitete: Mamushë (doc turqisht), Istog (raport TM1), Shtime, Graçanicë, Fushë Kosovë — dokumentet nuk kanë projekte të matshme.
- (10) Pyetësori «Prioritetet e mia»: korrigjuar gjuhësisht 10 situatat dhe përgjigjet (kalke «sa nerva», «vihet në vend», «do ta marrë ndihmën»; përgjigje asnjanëse ndaj gjinisë). Shtuar test te `motor/test_motor.py`; sw v165.
- (11) Stabiliteti: Roja nuk e numëron më «cancelled» (anulim nga ekzekutim më i ri) si dështim; lidhja e prishur e raportit të AMMKM zëvendësuar me kopjen e arkivit (SHA te indeksi); dublikati PDK (media1…onlinefiles) hequr nga arkivi-shtese (programi është arkivuar nga pdk.info); shtuar docs/RIKTHIMI.md dhe etiketat faqja-vNN. MBETEN: 5 lidhje 404/500 (PwC, IBP, Yale EPI, kryeministri ?p=260084, VV programi 2025–2029) — duhet burim zëvendësues i verifikuar; kontrolli mujor i shifrave; testi i ngarkesës; butoni «Raporto gabim».
- (12) Burime: kontrolluar 5 lidhjet 404/500 të Rojës. Kryeministria ?p=260084 ekziston (adresimi 30.10.2024, buxheti 2025) — 404 vjen nga bllokimi i serverëve të GitHub-it; IBP/OBS 2025 Kosova: faqja nuk u verifikua (GAP e ka kryer anketimin; mbetet për kontroll me shfletues); Yale EPI: faqja 2024 e vjetër, faqja përdor tashmë EPI 2026 (node/51146), lidhja është vetëm te lidhjet-raport.json; VV Zotimet 2025–2029: faqja hequr nga partia, pa zëvendësim të verifikuar. PwC: data «rishikuar 07.08.2026» nuk përputhej me faqen (13.01.2026) — data u hoq, u shtua Deloitte Tax Highlights 2026 (të njëjtat norma 0/8/10- (12) Burime: kontrolluar 5 lidhjet 404/500 të Rojës. Kryeministria ?p=260084 ekziston (adresimi 30.10.2024, buxheti 2025): 404 vjen nga bllokimi i serverëve të GitHub-it. IBP/OBS 2025 Kosova: faqja nuk u verifikua (GAP e ka kryer anketimin), mbetet për kontroll me shfletues. Yale EPI: lidhja e vjetër 2024 është vetëm te lidhjet-raport.json, faqja përdor EPI 2026 (node/51146). VV Zotimet 2025–2029: faqja hequr nga partia, pa zëvendësim të verifikuar. PwC: data «rishikuar 07.08.2026» nuk përputhej me faqen (13.01.2026), ndaj u hoq; u shtua Deloitte Tax Highlights 2026 (normat 0/8/10%) dhe u vu për arkivim. sw v168.
- (13) 18.12.2026: pronari vendosi që «Pyete Kosovën» kalon në kërkim me AI mbi dokumentet. Supozuar: hibrid me citim + Claude API. Shtuar (pa aktivizuar në faqe): `docs/PYETE-AI.md`, `motor/ndertimi_indeksit.py` (36,313 pasazhe nga 246 dokumente), `supabase/pyete-ai.sql`, `supabase/functions/pyete-ai/index.ts` (të paprovuara). HAPA TË HAPUR: çelësi ANTHROPIC_API_KEY (pronari), SQL, ngarkimi i indeksit, deploy, testet e arta, privatësia, vlerësimi për dyqanet.
- (14) 18.12.2026 GABIM i raportuar nga pronari: «Rruga dollc - gjakove» u përgjigj me kartën «Rruga drejt BE-së (0 nga 7)». SHKAKET: (1) rrënja e fjalës «rruga» (5 shkronja) nuk priste fundoren dhe nuk gjente «rrugës/rrugëve», ndaj 9 rrugët e Gjakovës nuk gjendeshin; (2) kartat e përgjithshme pranoheshin kur 1 nga 2 fjalët përputhej me titullin, pa kontroll rëndësie; (3) testet e vjetra e kërkonin vetë atë përgjigje (baza «bare» ishte karta e BE-së) dhe nuk kontrollonin rëndësinë. RREGULLIMI: rrënja 4 shkronja për fjalët 5-shkronjëshe; fjalë specifike pa përputhje («dollc») japin «Nuk gjetëm …» + aktivitetet e tjera të temës; fallback kombëtar vetëm për aktivitete të planit 2021–2025; karta e BE-së vetëm kur pyetja është për BE. TESTE: 5 raste te pyete_pritjet.json + kontroll për të 38 komunat × temat. sw v169.
- (15) Mbulimi i «Pyete Kosovën» (kërkesa e pronarit 18.12: çdo aktivitet i planeve të Qeverisë, ministrive dhe komunave duhet të përgjigjet): matje me pyetje me titullin e secilit aktivitet → komuna 275/276, plani kombëtar 541/547. Rregulluar: «Zbatimi i Planit të Veprimit për shëndet mendor» (kapej nga pyetja e përgjithshme «sa u realizua plani»), komunë+aktivitet kombëtar (Unaza e Jashtme). MBETEN: «Granti për komunat sipas performancës» (kapet nga karta e komunave), «Kapacitete për njësitë e zjarrëfikjes» (shkrim i ndryshëm i titullit), Hani i Elezit hekurudha, Gjakovë ngrohtorja, Kllinë/Malishevë shpronësime. Teste: kampion i çdo aktiviteti te test_pyete.py; MATJE E PLOTË + pyetje me fjalë të ndryshme (jo vetëm titull) = hapi tjetër. sw v170.
- (16) 18.12.2026 «Pyete Kosovën»: GABIM i rëndë i gjetur gjatë matjes: «Mitrovica e Veriut» hapte Mitrovicën e Jugut (përputhje me 6 shkronjat e para; edhe aktivitetet e dy komunave përzieheshin). Rregulluar: sameK() + dallim Jugut/Veriut; pa dallues pyetet «Cilën komunë ke parasysh?». Rreshtat PKZH me flamur «a» (nxjerrë automatikisht nga PDF-ja zyrtare, shuma e paverifikuar) tani përgjigjen, me «shuma: shih dokumentin zyrtar». Fjalë të përgjithshme (ben, ministria, planifikuar…) hiqen nga kërkimi; «uji» → ujësjellës. Rastet e mbetura nga matja (Granti për komunat, zjarrëfikja, ngrohtorja, hekurudha Hani i Elezit) u mbyllën me teste. sw v172. HAPI TJETËR: matje me pyetje të rinisura për secilin aktivitet, ministritë sipas emrit (PMC), sinonime më të gjera.
- (17) 18.12.2026: GABIM i të dhënave: 17 aktivitete të «Kllinë» dhe 3 të «Skenderaj» ishin regjistruar me emër ndryshe nga paneli («Klinë», «Skënderaj»), ndaj paneli i komunës dhe «Pyete Kosovën» nuk i gjenin. Emrat u korrigjuan; shtuar test te test_motor.py (çdo komunë e KPV duhet të ekzistojë te MAPLL). Matja pas rregullimeve: plani kombëtar 547/547, komunat 275/276 (para rregullimit të emrit). sw v173.
- (18) 18.12.2026 «Pyete Kosovën»: kërkim në dokumentet e arkivuara PA AI dhe pa çelës (vendim i pronarit pas alternativës). `motor/ndertimi_kerkimit.py` ndërton `site/kerkimi/` (29,192 pasazhe nga 245 dokumente, 34 MB të pangjeshura, ~30 KB të ngjeshura për kovë/pjesë); faqja kërkon vetëm në shfletues (asgjë nuk dërgohet askund), shfaq citate me dokumentin, faqen, kopjen në arkivin tonë dhe burimin origjinal, me shënim se nuk është vlerësim i platformës. Aktivizohet kur motori thotë «Nuk kam të dhëna» / «Nuk gjetëm». Pa AI: nuk ka rrezik shpikjeje. Rindërtimi: `python3 motor/ndertimi_kerkimit.py` pas çdo arkivimi të ri (ende manual). Test: motor/test_kerkimi.py te porta. MBETEN: rindërtim automatik, sinonime, kërkim me kuptim (embeddings), plani me AI mbetet opsion. sw v174.
- (19) 18.12.2026 Offline: faqja kryesore + të dhënat e ngulitura punojnë pa rrjet pas vizitës së parë (provuar me Playwright). sw v175: precache i manifestit, ikonave, të dhënave JSON dhe meta.json; cache e kërkimit në dokumente sipas përdorimit; rezervë te index.html për navigim. Kufizime: pjesët e kërkimit që s'janë përdorur online nuk ka pa rrjet; llogaritë/Supabase, arkivi PDF dhe fontet Google kërkojnë rrjet (fonti ka rezervë sistemi). Ide: buton «Ruaj për pa internet».
- (20) 18.12.2026 Komunat: Istog +11 projekte kapitale (raporti financiar TM1 2026; tabela ishte figurë EMF — nxjerrë me soffice→SVG; buxheti/alokuar/zotim/paguar; 'Në përgatitje' vetëm ku ka zotim kontraktual dhe pagesë 0, përndryshe 'Pa të dhëna'), Shtime +12 (plani i kabinetit 2026, pa shuma/status). Lexuar pa rezultat: Mamushë (administratë, turqisht), Fushë Kosovë (plan për komunitete; tabela e buxhetit e palexueshme). MBETEN: (a) arkivo raportin MZHR «Masa 1: investime kapitale 2025» (mzhr.rks-gov.net/wp-content/uploads/2026/02/838DC68B-AB0F-4DD3-B892-517A5E9B9823.pdf, ~45 f., 30 projekte me pagesa dhe kontrata — ka p.sh. Shtime tregu i hapur faza II €99,802 nga €100,000; lexo plotësisht nga origjinali, jo nga përmbledhje) dhe raportin MAPL «Capital Investment Report 2025» (mapl.rks-gov.net/en/?p=112223); (b) Graçanicë: arkivo vendim.NR55-2024-KG.pdf dhe 06-2026-2025.pdf; (c) Fushë Kosovë raporti i kryetarit; (d) 8 komuna pa dokument.
- (21) 19.12.2026 Roja #3: (a) workflow-t javorë dukeshin «pa ekzekutim» sepse `gh run list -L 200` i humbiste kur ka shumë push-e → roja.yml tani merr 5 të fundit për secilin workflow; (b) 3 lidhje Banka Botërore 500 → të verifikuara dhe shtuar te lidhjet-verifikuara; (c) arkivo.py pastron dështimet e URL-ve që s'përmenden më (PDK media1); mbeten 5 dokumente 403 (shih punet-e-hapura).
- (22) 19.12.2026 MZHR Masa 1 (investime kapitale 2025): arkivuar nga roboti dhe lexuar plotësisht (tabela 1 dhe 5 + aneksat); totalet u kontrolluan me llogaritje (3,799,333.36 / 2,901,304.36 / 76.36%). +30 rreshta komunalë; «Realizuar» vetëm ku MZHR ka paguar 100% të grantit dhe projekti nuk është dyvjeçar (realizim financiar, pa verifikim në terren — thuhet te rl). MBETEN nga ky raport: aneksat (kontrata, kontraktues, bashkëfinancim) mund të plotësojnë rreshtat; MAPL raporti përmbledhës 2025 (tabela e projekteve për çdo komunë) — për t'u lexuar.
- (23) 19.12.2026 MAPL raporti përmbledhës 2025: +26 rreshta (Lipjan «Ajet Kozhani» pa përqindje — raporti ka financim MAPL > vlerën e kontratës). MBETEN të lexohen nga arkivi: MAPL «Raport për funksionimin e komunave 2025», raporti i Agjendës Evropiane 2025 (vlerësim për komuna), PNZHEL 2030, Graçanicë (2 dok.), Deçan 2025, MFPT tabela 4.2 (financimi i investimeve kapitale 2026 për çdo komunë — burim për planin e 2026), aneksat e MZHR (kontrata/bashkëfinancim).
- (24) 19.12.2026 Vushtrri +46 rreshta nga Tabela 4.2 (MFPT) e arkivuar; statusi: Në proces = shpenzim deri më 2025 >0; Në përgatitje = fillim 2026+; Pa progres = zero shpenzim edhe pse fillimi ≤2025. Pa përdorur: raporti i Graçanicës 2024 (i vjetër), Deçan/Graçanicë pasqyra financiare. IDE: Tabela 4.2 ekziston për çdo komunë (Buxheti 2026) — kërko kopjet në faqet e komunave/MFPT, është burim i standardizuar për të gjitha komunat.
- (25) 19.12.2026 Dragash +21 (H1 2026), Hani i Elezit +29 (Tabela 4.2). Mësim: Tabela 4.2 nuk përfshin grantet e ministrive (MZHR/MAPL), prandaj zero shpenzim nuk do të thotë «pa progres»: përdoret «Pa të dhëna». Vushtrri ka 2 rreshta «Pa progres» (stacioni i autobusëve 2025, ura Lummadh 2023), për t'u rishikuar nëse del provë tjetër. MBETEN për lexim (të arkivuara): Kamenicë (3), Kaçanik TM2, Rahovec H1 2026, Gjakovë buxheti 2026, Istog TM3, Mitrovicë e Jugut.
- (26) 19.12.2026 Kaçanik +29 (TM2 2026, tabela 11 nga EMF; totali përputhet me raportin). Rregull: pagesa gjyqësore ≠ progres. MBETEN: Kamenicë (3), Rahovec H1 2026, Gjakovë buxheti 2026, Istog TM3, Mitrovicë e Jugut.
- (27) 19.12.2026 Kamenicë +38 (Q1 2026), Rahovec +3. Gjakovë H1 2026: s'ka listë projektesh me emër → kërko Tabelën 4.2/projektet kapitale. MBETEN: Istog TM3 (vjetër, anashkalo), Mitrovicë e Jugut «Material shtesë», Kamenicë raporti i kryetarit.
- (28) 19.12.2026 Mitrovicë e Jugut +28 (buxheti 2026–2028). Material shtesë = qarkore pa projekte. MBETEN: Kamenicë raporti i kryetarit, Gjakovë (lista e projekteve), komuna pa dokument (Chrome).
- (29) 19.12.2026 Kamenicë +11 (Raporti i Kryetarit). MBETEN: Gjakovë (lista e projekteve), komunat pa dokument (Chrome), rigjenero indeksin e kërkimit.
- (30) 19.12.2026 Skënderaj +3. Ferizaj plan 2026 pa projekte. MBETEN: Viti (plani/raporti 2025 të lexuar pjesërisht), Malishevë (pa dokument 2026 në arkiv), Gjakovë, komuna pa dokument (Chrome).
- (31) 19.12.2026 Chrome u lidh (plan i paguar). Novobërdë: 4 dokumente arkivuar, +2 rreshta. Metoda sitemap për komunat e tjera. MBETEN: Ranillug, Partesh, Shtërpcë, Leposaviq, Zubin Potok, Zveçan; Fushë Kosovë; Graçanicë; Gjakovë.
- (32) 20.12.2026 Chrome: Ranillug/Shtërpcë/Zubin Potok/Zveçan/Leposaviq/Partesh/Kllokot kontrolluar (shih punet-e-hapura.md): vetëm vendime/lajme, pa projekte; Partesh refuzon lidhjen. Gjakovë: Buxheti 2026 (10 f.) pa listë projektesh. Hapi: Tabela 4.2 (Buxheti 2026) për komunat e tjera, p.sh. në formën vushtrri.rks-gov.net/wp-content/uploads/2026/01/Tabela-4.2-...; kërko në çdo komunë (Chrome, sitemap). MBETEN: Fushë Kosovë, Graçanicë, Partesh (rilidhje).
- (33) 20.12.2026 Lipjan +15 (H1 2026). Dragash KAB 2027–2029 lista PIP në imazhe f. 23–25 (e pa-transkriptuar). Ferizaj Q1 2026 e arkivuar, pa lexuar. MBETEN: Ferizaj Q1 2026, Podujevë KAB, Fushë Kosovë, Graçanicë, Partesh.
- (34) 20.12.2026 Podujevë +35 (KAB, plan). MBETEN: Fushë Kosovë, Graçanicë, Partesh (rilidhje), transkriptimi i Dragash PIP 2027–2029 (opsionale), raporti i 2026 i Podujevës.

### 20.12.2026 (35) Fushë Kosovë + Graçanicë
- Fushë Kosovë: +63 rreshta KPV (Tabela 10 e Informatës së III, janar–shtator 2026); shumat përputhen me dokumentin. Graçanicë: 4 dokumente nëntori 2026 në radhën e arkivimit (Chrome, sitemap). KPV gjithsej: 678.
- Mbetet: OCR e 5 dokumenteve të tjera të Fushë Kosovës, leximi i Graçanicës pas arkivimit, Partesh, Leposaviq (6 sitemap), Tabela 4.2 e Vushtrrisë dhe e tjerave, rigjenerimi i indeksit të kërkimit.

### 20.12.2026 (36) Rahovec +7, Graçanicë pa rreshta
- KPV 685. Chrome pa lidhje: Malishevë/Viti/Ferizaj 2026 ruajtur te punet-e-hapura.

### 20.12.2026 (37) Malishevë +32 (Chrome), Viti/Ferizaj kontrolluar
- KPV 717. Mbeten: Viti (pasqyrat Q3 pas arkivimit), Ferizaj (raporte H1/Q3 pa gjetur), Graçanicë, Partesh, Leposaviq.

### 20.12.2026 (38) Partesh, Leposaviq, Viti, Ferizaj kontrolluar
- Partesh: vetëm totale ekonomike (kapitale 321.637,28 nga 645.836 €); Leposaviq: pa dokumente 2026 (11 sitemap); Viti/Ferizaj: pa listë projektesh 2026. KPV 717. Mbeten: Graçanicë (raporti i kryetarit), Ferizaj H1/Q3 (raporte të gjetura vetëm nga Kuvendi/prokurimi), Dragash PIP 2027–2029.

### 21.12.2026 (39) Automatizimi, hapat 1 dhe 2
- Njoftimet merren çdo ditë (më parë vetëm të hënave). Shtuar MPJD (mfa-ks.net) dhe MKRS (faqja zyrtare në rikonstruktim, provohet çdo ditë). Lexues i ri për MASHTI, MPB, MMPHI dhe MFPT (kjo me shfletues). Feed-et e braktisura (Prishtinë, Graçanicë, Partesh, Junik, Kaçanik) merren nga sitemap-i. Burime të lexuara: 47 → 53 nga 54; njoftime 673 → 827.
- `motor/zbulo_dokumente.py`: gjen vetë dokumentet e reja te sitemap-et, i rendit sipas vlerës dhe i vë në arkivim; 12 faqe nuk kanë sitemap (lista te `pa_sitemap`), përfshirë Ferizajn, MSH, MBPZHR, ME dhe MM.
- RREZIK: arkivi 902 MB; GitHub Pages dhe plani falas i Supabase pranojnë rreth 1 GB. `arkivo.py` ndalon te 950 MB dhe Roja jep alarm. Duhet vendim i pronarit për ruajtjen.
- Njoftimet dhe lëvizjet ende NUK shfaqen në faqe: hapi tjetër është paraqitja «Lëvizje e re» te aktiviteti dhe te komuna.
- Leximi ditor: rregullat te `docs/LEXIMI-DITOR.md`. PSO-ja në faqe është plani 2021–2025, ndaj lidhja bëhet edhe me zotimet 2026–2030.
- Për t'u lexuar të parat: Rahovec (raporti vjetor i kryetarit, dhjetor 2026), Drenas (lista e investimeve kapitale 2027–2029), Prizren (projekt-raporti 2026), Graçanicë (vendimi 52/2026).

### 21–22.12.2026 (40) Punë nate: Rahovec, Drenas, Prizren, «Lëvizje e re»
- KPV 717 → 824: Rahovec +30, Drenas +42, Prizren +36, një dublikatë e hequr te Rahoveci. Statuse të korrigjuara: 28 «Realizuar» → «Pa të dhëna» (pagesë ministrie ≠ përfundim); Ballkoni panoramik → «Në proces»; Petrova Kulla 4 → «Vonuar».
- «Lëvizje e re» 🔔 te aktivitetet e planit, projektligjet dhe komunat: faqja lexon `data/levizjet.json` vetë, pa rindërtim; vetëm «e qartë», 60 ditët e fundit. 7 lëvizje të para, 6 të shfaqura.
- Kërkimi: kopja e arkivit hapet nga Supabase (jo më nga Pages) dhe vetëm kur kopja ekziston. Parakusht i kryer për kalimin e Pages te «GitHub Actions» (vendim i pronarit). 15 dokumente ende pa kopje në Supabase (shërbimi 503); roboti i riprovon.
- Presin miratimin e pronarit: propozimet e statusit te `data/levizjet.json` (Bair, Hajrullah Zymi → «Në proces»; Qendra e Kulturës në Mitrovicë, Rogova → «Në përgatitje»; Ligji për Inovacion → miratuar në lexim të dytë).
- Në radhë: Rahovec, plani 2026 dhe KAB i Drenasit; të skanuarat (Shtime, Prizren EkoRegjioni, Mitrovicë rialokimi); 77 dokumentet e tjera të gjetura nga roboti.

### 22.12.2026 (41) VENDIM I PRONARIT: vlerësimi i realizimit nuk preket për momentin
- Statuset e realizimit, mënyra e vlerësimit dhe etiketat («Realizuar», «Pa të dhëna» etj.) mbeten siç janë derisa pronari të thotë ndryshe. Asnjë seancë dhe asnjë detyrë e planifikuar nuk i ndryshon.
- Pezull, pa u zbatuar: tabela e provës vendimtare sipas llojit të aktivitetit, ndarja «U krye» / «Dha rezultat», riemërtimi i «Pa të dhëna» dhe propozimet e statusit te `data/levizjet.json`.
- Parimi i pronarit: realizimi nuk varet nga numri i burimeve; kërkohet shumë kujdes, sepse çështja është shumë e ndjeshme.

### 22.12.2026 (42) Vendimet e Qeverisë 23–25 dhe automatizimi i tyre
- Shtuar mbledhjet 23, 24 dhe 25 (18–21.12.2026) në faqe; shumat u kontrolluan me totalet e PDF-ve (Aneksi B i vendimit 03/23 u lexua vizualisht: veteranët 6.887.783 €).
- Roboti i merr vetë PDF-të e vendimeve, projektligjeve dhe strategjive nga lista zyrtare e Kryeministrisë; Roja jep alarm kur një mbledhje është arkivuar, por mungon në faqe.
- Arkivi: kufiri i GitHub-it 2 GB (nuk publikohet te Pages), kufiri i Supabase 950 MB; dokumentet mbi të ruhen në GitHub dhe Internet Archive. Pagesa për Supabase nuk është më urgjente.
- Njoftimet mbahen në një gjuhë (shqipja e para).

### 22.12.2026 (43) — të dhënat ekonomike nga burimi, çdo ditë
- Proces i ri «Të dhënat ekonomike» (`ekonomia.yml`, 04:20 UTC, ~8 min), i ndarë nga leximi i institucioneve. Lexon ASKdata, BQK, vendimet; i fut shifrat vetë edhe brenda faqes (`motor/shifrat_e_faqes.py`, blloku `D`).
- Seri të reja: bpv-0 (rritja, nga 2025), bpv-1 (PBB nominale nga 2010), qev-0/qev-1 (të hyrat/shpenzimet qeveritare), cci-0/cci-2 (kostoja e ndërtimit).
- PBB e rishikuar: shuma e tremujorëve të tabelës BPV_CurrentT05; rritja vjetore = shuma me çmime të vitit paraprak / shuma nominale e vitit para. Metoda u provua me serinë e vjetër (2023: 4.1%, 2024: 4.6% = zyrtare). KUJDES: `gdp09_1.px` i mban vitet 2021–2024 ende sipas serisë së vjetër; rritja tremujore nuk llogaritet me këtë metodë, merret siç e jep ASK.
- U rregullua: titulli «Inflacioni, tetor» rrinte i ngrirë edhe kur shifra ishte e nëntorit.
- Roja: një dështim i vetëm leximi nuk është më alarm (vetëm nga dita e dytë).
- Mbetet: Anketa e Fuqisë Punëtore (ASK e ka paralajmëruar për 23.12); tabelat pxt-afp-* lexohen çdo ditë, por ende pa lidhje me seritë punesimi-*. Tabelat vjetore të BPV-së (gdp09–gdp14) janë ende të tetorit 2025.

### 22.12.2026 (44) — sa para ka secila komunë (kërkesë e pronarit)
- Ligji 10/L-001 (Buxheti 2026, 728 f.) dhe rishikimi 11/L-013 u morën nga Gazeta Zyrtare (`motor/arkivo_gzk.py`, aktet te `data/gzk-aktet.json`; ekzekutohet me arkivo.yml). Kuvendi refuzon robotët (403): nuk anashkalohet.
- `data/komunat-buxheti-2026.json` (blloku KBX): 38 komuna, Tabela 4.1: kategoritë, burimet, 9 sektorë, punonjësit, banorët; mbyllet me ligjin (test). Klauzola e investimeve: Prishtinë 1,953,100; Prizren 1,400,000. Rishikimi i nëntorit nuk i ndryshon komunat.
- Shpenzimi 2026 i lexuar për 12 komuna (raportet e tyre). Gjakovë: gabim shtypi në raport (6,644,662 → 6,544,662, sipas totalit dhe 57.99%). Prishtina jep vetëm muajin, nuk u përdor. Mungojnë 26 komuna.
- Kapitalet 2025: +Kamenicë, +Fushë Kosovë, +Gjilan (vetëm shpenzimi).
- Mbetet: Ligji 11/L-028 (Buxheti 2027, miratuar 17.12.2026): kur të dalë në Gazetën Zyrtare, shto ActID te `data/gzk-aktet.json`, nxirr Tabelën 4.1 dhe shto krahasimin 2026→2027.

### 22.12.2026 (45) — Chrome: buxheti 2027 dhe shpenzimet e komunave
- Kuvendi (Chrome): tabelat e Ligjit 11/L-028 u lexuan; 907,937,515 € për 38 komunat (+4.6%), krahasimi 2026→2027 në kartë dhe në listë. Pas botimit në Gazetën Zyrtare: krahaso (amendamentet).
- `motor/kerko_raportet.py` (i ri, të hënave me arkivo.yml): gjen raportet financiare me kërkimin e vetë faqes së komunës; hera e parë: rreth 170 raporte.
- Shpenzimi 2026: nga 12 në 25 komuna. Fusha `gj` = pjesa e investimeve që shkoi për vendime gjyqësore (Prizren 75%, Deçan 87%, Vushtrri 79%…). Vetëm kur raporti e jep.
- Pa raport 2026 të përdorshëm: Graçanicë, Junik (ka vetëm 2025), Kllokot, Leposaviq, Mamushë, Mitrovicë e Veriut (vetëm TM1), Novobërdë, Prishtinë (vetëm mujor), Ranillug (vetëm vendimi), Shtërpcë, Viti (skedar i paqartë), Zubin Potok, Zveçan.
- Shtime: investimet nuk u veçuan (tabela e skanuar sipas programeve); u përdor vetëm totali.
- Faqet që kthejnë 127.0.0.1 për disa kërkime mbrohen vetë; nuk anashkalohen.

### 22.12.2026 (46) — prekja e një komune (raportuar nga pronari me foto)
- Lista «Të gjitha komunat në këtë shtresë» dhe pikat e hartës nuk e çonin ekranin te paneli i komunës (lista rivizatohej para se të kontrollohej vendi i prekjes). Rregulluar me `komShow()`; shtuar «← Kthehu te lista» dhe të gjitha aktivitetet e planit të komunës, jo vetëm 6.
- Karta e buxhetit kishte sfond të bardhë në pamjen e errët (token i paqenë `--card`). Rregulluar te të gjitha vendet.
- Test i ri në portë: `motor/test_prekjet.py` (4 vende × 2 komuna, paneli i të 38 komunave, kontrasti në të dy pamjet).

### 22.12.2026 (47) — «Pyete Kosovën»: vetëm komuna që u pyet (raportuar nga pronari me foto)
- «unaza e prishtines» sillte edhe Dragashin. Tani, kur pyetja ka komunë: projektet e komunave të tjera nuk shfaqen (as nga planet e komunave, as nga plani kombëtar kur titulli përmend komunë tjetër); kur projekti kombëtar është për atë komunë, thuhet qartë «Në planin e komunës nuk e gjetëm. Këtë e ka plani i Qeverisë».
- Gabimet e shkrimit në emrin e komunës njihen («Peishtines», «Prizeni», «Ferizja») dhe tregohen: «E kuptova si: …».
- Kontroll i ri për 38 komuna × 8 tema te `motor/test_pyete.py`.
- Testi i vjetër e mbante vetë gabimin (kërkonte projekte të një komune tjetër si «të dhëna kombëtare»); tani kërkon vetëm aktivitete të planit kombëtar që nuk përmendin komunë.

### 22.12.2026 (48) — Shkrimi që nuk lexohej (raportuar nga pronari me foto, pamja e errët)
- Karta e buxhetit të komunës (e ndrequr më c24eaf3). Pas raportimit u kontrolluan të gjitha 27 faqet në të dyja pamjet: u ndreqën butonat me shkrim të bardhë mbi bojëqielli (e errët), dy kartat e faqes së parë (e çelët), teksti «Pse jo një numër i saktë?», butoni «Më dërgo kodin e hyrjes».
- `motor/test_prekjet.py` tani ndalon publikimin kur ndonjë shkrim ka kontrast të dobët në cilëndo faqe, ose kur përdoret një ngjyrë e papërcaktuar.

### 22.12.2026 (49) — Paneli i komunës me fjalë dhe figura të thjeshta (kërkuar nga pronari me foto)
- Hequr: «1 pikë në treguesit e arsimit, maksimumi 6» (të dhëna të vitit 2023). Vendosur: karta «Si po i kryen komuna punët e veta? · 2025» me 16 fusha (ikonë, shirit, vizë për mesataren e Kosovës, Mirë/Mesatar/Dobët; prekja tregon çfarë matet) dhe karta «A janë paratë në rregull?» (auditimi 2023–2025, gjetjet me fjalë të thjeshta, transparenca e buxhetit, granti).
- Burimi: MAPL, Raporti i performancës 2025 (në arkiv), i nxjerrë nga grafikët me `motor/nxirr_performancen.py` → `data/komunat-performanca-2025.json`. Kontrolli: mesatarja e 38 komunave = mesatarja e botuar në të 16 fushat. Tri vlera të Leposaviqit mungojnë në raport.
- U ndreq pohimi i gabuar «Nuk ka tregues të ndarë për mbeturina, ujë ose rrugë për komunë»: raporti 2025 i ka.
- 0% shfaqet gri «Pa punë ose pa dëshmi», sepse MAPL jep 0 edhe kur të dhënat e komunës janë të pavlefshme (f. 14). Kufijtë e ngjyrave: tabela 3 e raportit.
- Harta: shtresat Shkollat, Mjeku i familjes, Uji dhe mbeturinat, Rrugët (2025). «Pyete Kosovën» jep vlerën 2025 për temën.
- Mbetet: kartat te faqja «Komuna ime» përdorin ende pikët e Grantit (puna e 2024).

### 23.12.2026 (50) — «Të ndjekurat», «Raporto gabim», «Komuna ime» 2025
- **Të ndjekurat** (`goMode('fav')`): butoni «☆ Ndiq» te komuna (paneli), aktivitetet e PKZH, premtimet 2026–2030 dhe fjalët publike. Lista dhe gjendja e fundit ruhen vetëm në pajisje (`mp-fw`); ndryshimi = krahasimi i gjendjes së ruajtur me të dhënat e sotme. Punon pa internet dhe pa llogari. Kreu tregon numrin e ndryshimeve.
- **Raporto gabim**: formë te kartat dhe në fund të çdo faqeje. Supabase: tabela `gabimet` (RLS, pa qasje direkte), `raporto_gabim` (kufi 200 në ditë; heq emailet dhe telefonat), `get_gabimet`/`set_gabim` me çelësin e administratorit. Pa internet pret në telefon. Lista: `admin.html` → «Gabimet e raportuara». Fshihen pas 12 muajsh. Privatësia u përditësua. Teksti nuk eksportohet kurrë në depo.
- **Komuna ime**: kartat, renditja dhe harta e kreut përdorin 16 fushat 2025 (MAPL) në vend të pikëve të grantit për 2024.
- Shtuar: ikona të veçanta «maskable», shkurtorja «Të ndjekurat», `#m-acc` nga manifesti dhe privatësia tani hapet (më parë injorohej), «Drenas» te letrat e administratorit, shënimi se dërgimi i raporteve me email ende nuk ka nisur.
- Testi i ri: `motor/test_ndiq.py` (në portë).
- **Mbetet:** njoftimet në telefon (Web Push: duhet lejimi i pronarit për krijimin e çiftit të çelësave VAPID dhe një tabelë për pajisjet); emaili (duhet domeni dhe shërbimi i dërgimit); paketimi Android/iOS (duhet domeni dhe llogaritë e OJQ-së).

### 23.12.2026 (51) — Shpenzimet e komunave me raportet më të reja
- **Podujevë** 11 muaj: 33.198.630,60 € (investime 7.842.135,74 €); pjesa janar–shtator përputhet në cent me raportin 9-mujor. **Gjakovë** 11 muaj: 41.227.117,44 € (investime 12.340.320,06 € nga 14.977.674,57 €), lexuar me sy nga raporti i skanuar, kategoritë mbyllen. **Dragash** 9 muaj: 9.389.546,10 € (investime 2.124.618,86 € nga 4.232.062,98 €).
- Roboti merr tani çdo raport mujor të Prishtinës nga faqet e saj (jo vetëm tre të fundit).
- Anketa e Fuqisë Punëtore: ende e pabotuar te askdata (shih punet-e-hapura).
- **Prishtinë, për herë të parë** (11 muaj): 134.264.937,27 €; investime 41.655.757,75 € nga 65.063.496,27 € (64%), prej tyre 17.909.320,28 € (43%) për vendime gjyqësore. Llogaritja: TM1 27.663.593,88 + TM2 45.015.910,79 + TM3 34.537.914,51 (raportet tremujore) + tetor 14.789.447,78 + nëntor 12.258.070,31 (raportet mujore). Kontroll i dytë: 11 tabelat mujore xlsx = 134.037.128,93 € (−0,17%, donacione dhe korrigjime). Roboti arkivoi 36 dokumente të Prishtinës.
- Komuna pa shpenzime 2026: 12 (Graçanicë, Junik, Kllokot, Leposaviq, Mamushë, Mitrovicë e Veriut, Novobërdë, Ranillug, Shtërpcë, Viti, Zubin Potok, Zveçan).

### 23.12.2026 (52) — Njoftimet në telefon (leja e pronarit: «Po, bëji njoftimet»)
- **Si punon:** `motor/njoftimet.py` (workflow «Njoftimet», 08:10 UTC) krahason 595 gjëra me gjendjen e djeshme dhe shkruan `data/njoftimet.json`. Baza (pg_cron, 09:20/12:20/15:20/18:20 UTC) e lexon dhe dërgon një njoftim të vetëm për pajisje, vetëm për ato që ndjek.
- **Çelësat:** çifti VAPID dhe çelësi i orarit u krijuan brenda bazës (`push_cfg`); nuk janë në depo e as në chat. Mos i lexo dhe mos i kopjo. Po të humbin, të gjitha pajisjet duhet t'i ndezin njoftimet sërish.
- **Baza:** tabelat `push_cfg`, `push_pajisjet`, `push_derguar`, `push_log` (pa qasje nga jashtë); funksionet publike `push_celesi`, `push_regjistro`, `push_hiq`; Edge Function `njoftimet` (kodi te `supabase/functions/njoftimet`).
- **Mburoja:** mbi 40 ndryshime njëherësh nuk dërgohen; hapet issue «⏸️ Njoftimet presin miratimin». Pastaj: workflow «Njoftimet» me `dergo` ose `hidhe`. Pas ndryshimit masiv të të dhënave (p.sh. raport i ri vjetor) ky është rasti normal.
- Ndryshimet vetëm në tekstin shpjegues nuk njoftohen. Njoftimi i institucionit shënohet «Njoftim zyrtar», jo realizim.
- **Privatësia:** `site/privatesia.html` dhe seksioni Privatësia u plotësuan. Adresat e pajisjeve nuk eksportohen kurrë në depo.
- **Teste:** `motor/test_njoftimet.py` (vektori RFC 8291, mburoja, ndez/provo/fik, service worker-i).
- **Pas provës së pronarit (Android):** «Raporto gabim» mbërriti nga telefoni (raporti «Prove»); njoftimet nuk u ndezën (asnjë kërkesë te serveri). Karta tani del edhe pa asgjë të ndjekur, shpjegon lejen pezull dhe bllokimin në Android (v210).
- **Mbetet:** prova në telefonin e pronarit; në aplikacionin vendas njoftimet duhen lidhur me FCM/APNs.

### 23.12.2026 (53) — Shkollat sot, Graçanica, investimet sipas rajoneve
- **Arsimi 2025/26** (`data/arsimi-2025-26.json`, blloku `ARS`): karta «🏫 Shkollat sot» te objektivi 4 («Jeta në Kosovë») dhe te Ministria e Arsimit; «Pyete Kosovën» përgjigjet për maturën, kopshtet, klasën e 9-të, braktisjen, nxënësit për klasë. Vlerat 2024/25 përputhen me Raportin e KE-së 2026. Shpenzimet ndaj PBB-së (4,1%) nuk shfaqen: PBB-ja u rishikua më 18.12.
- **SKZH 2030:** 5 tregues arsimi morën vlerën «Tani» pranë synimit, pa gjykim realizimi.
- **Graçanicë:** 9 muaj 2026 = 6.666.093,46 € (kategoritë mbyllen në cent). Pa shpenzime 2026 mbeten 11 komuna.
- **Investimet e shtetit për banor sipas 7 rajoneve, 2024** (`data/rajonet-investimet-2024.json`, blloku `RJI`): te «Buxheti» dhe te paneli i secilës komunë. Ndarja e 38 komunave u vërtetua me popullsinë e raportit.
- **Buxheti 2027** u kryqëzua me vendimet e Vushtrrisë, Kamenicës dhe Podujevës: përputhet.
- Gabim i kapur nga porta: `IDX.push` pas llogaritjes së `r.h` e ndal kërkimin; hyrjet e reja vihen para rreshtit `IDX.forEach` të dytë.
- **Mbeten 50 dokumente**, ndër to: tabelat sipas komunave te analiza e MZHR-së 2024, raporti i KRM Ekoregjioni 2025 (57 f., skanim), projektet 2027 të Istogut dhe Hanit të Elezit, tri vlerësimet ex-post, planet 2027 të Skënderajt.

### 23.12.2026 (54) — Raporti i detajuar sipas porosisë dhe përdoruesit (vendim i pronarit)
- **Vendimi:** raporti i detajuar është vetëm me pagesë (një raport ose abonim); përdoruesi zgjedh vetë komunën ose ministrinë, temat, fushat, gjendjet, fjalën dhe kërkesën shtesë. Çdo gjë tjetër në platformë mbetet falas. Shembulli falas: Kaçaniku.
- **Llojet e përdoruesve:** vizitor, përdorues falas (email + kod), blerës i një raporti (një institucion), abonent (të gjitha), administrator (`admin.html`).
- **Baza:** tabelat `qasjet`, `qasje_kerkesat`, `raport_cfg` (pa qasje nga jashtë); funksionet `llogaria_ime`, `porosit_raportin`, `raport_oferta`, dhe për administratorin `get_perdoruesit`, `jep_qasje`, `hiq_qasje`, `mbyll_kerkesen`, `set_oferta`. Qasja lidhet me emailin e verifikuar.
- **Serveri:** Edge Function `raporti`. Kodi i raportit ruhet vetëm te Supabase, jo në depo (kërkesa e pronarit për mbrojtje nga kopjimi); merret me `get_edge_function`. Përdor statuset ekzistuese, pa vlerësim të ri. «Ende të pashqyrtuara nga ne» ndahen nga «Pa dëshmi publike».
- **Aplikacioni (MPAPP):** pa çmime dhe pa porosi; kontrollohet nga `kontrollo_dyqanet.py` dhe `test_raporti.py`.
- **Kufizim:** ministritë kanë pak aktivitete të vlerësuara (p.sh. MASHTI 6 nga 42, MKRS 3 nga 139). Qytetari e sheh këtë para porosisë. Për ta shitur raportin e ministrive duhet hulumtuar pjesa tjetër.
- **Presin pronarin:** çmimet dhe udhëzimi i pagesës (te `admin.html`), mënyra e pagesës (transfer ose kartelë), domeni dhe shërbimi i emailit (pa të kodet e hyrjes nuk u shkojnë qytetarëve), kushtet e shitjes dhe kthimit të parave nga juristi.
- **U pastrua (23.12.2026):** përdoruesi testues u fshi me konfirmimin e pronarit; baza ka 0 përdorues, 0 qasje, 0 porosi.

### 23.12.2026 (55) — Draftet e AI-së për dokumentet e reja (kërkesa e pronarit: platforma të punojë vetë)
- **Çka u ndërtua:** `motor/draft_dokumente.py` + `.github/workflows/draftet.yml`. Çdo ditë në 06:05 UTC, AI (Claude Haiku 5.5, `AI_MODEL` e ndryshon) lexon deri në 10 dokumente të palexuara që kanë tekst në arkiv dhe përgatit: përmbledhjen, shifrat me citim e faqe, aktivitetet e lidhura (PKZH për ministritë, plani i veprimit për komunat).
- **Kontrolli automatik:** shifra mbahet vetëm kur citimi gjendet fjalë për fjalë në dokument dhe e përmban vlerën; aktiviteti vetëm kur ID ekziston te kandidatët. Testi: `test_draftet_e_ai_mbajne_vetem_te_verifikueshmen`.
- **Miratimi me një prekje:** draftet dalin në një issue me etiketën `draftet`. Pronari shënon kutinë (edhe nga GitHub në telefon) → workflow e shënon draftin «miratuar» dhe dokumentin «lexuar» me përmbledhjen. Vetëm redaktimet e pronarit pranohen. Kur shënohen të gjitha, issue mbyllet.
- **Çka NUK bën:** nuk prek statuset e realizimit (vendimi i pronarit 22.12) dhe nuk fut shifra në faqe; shifrat e miratuara te `data/draftet-dokumente.json` futen në seancë. Dokumentet pa tekst (17 skanime) mbeten për OCR/lexim.
- **Pret pronarin:** sekreti `ANTHROPIC_API_KEY` te GitHub (Settings › Secrets and variables › Actions). Pa të workflow nuk bën asgjë dhe nuk dështon. Kosto e vlerësuar: nën 1 cent për dokument.
- **Rrezik:** thirrja e vërtetë e API-së nuk u provua nga kjo seancë (pa çelës); shiko ekzekutimin e parë pas vendosjes së sekretit.

### 23.12.2026 (56) — Ministritë: Arsimi u shqyrtua i tëri (kërkesa e pronarit: «Po shqyrto ministrit»)
- **Rregulli:** statuset ekzistuese dhe metoda nuk preken (vendimi 22.12); shtohen vetëm aktivitetet e pashqyrtuara të PKZH-së.
- **U bë:** 36 aktivitete të MASHTI-t te `data/realizimi.json` + `realizimi-matja.json` (tani 42/42). Kryesorja: vetëm 7 licenca të avancuara nga 6,000 të premtuara; 121 vlerësime shkollash nga 400; ekipet vlerësuese pa përbërje të plotë në 3 komunat e audituara.
- **Dokumentet e lexuara:** Vlerësimi i ZKM-së për Strategjinë e Arsimit 2022–2023 (111 f., vetëvlerësim me % për çdo veprim), Plani Institucional i MASH 2026–2028, raporti i monitorimit 2025, KE 2025 e 2026, ETF 2025, auditimet e ZKA-së (2024, 2025, nxënësit me nevoja të veçanta), raporti i progresit ZKM/KiE, AKA 2025. 9 dokumente të reja në arkiv.
- **Kontrolli i pavarur:** rishikues i veçantë gjeti gabime në 12 tekste (mes tyre një pohim i gabuar për PISA-n dhe faqe të gabuara të KE 2025) dhe 7 statuse të diskutueshme; u rregulluan para publikimit.
- **Zbulim për metodën:** treguesit e PKZH-së janë në kolonën e djathtë të planit (`pdftotext -layout`), një për çdo grup x.y; pa ta vlerësimi nuk ka bazë.
- **Në vazhdim, Shëndetësia (47 të pashqyrtuara):** 14 dokumente u futën për arkivim (raportet vjetore të MSH 2022–2024, SISh, SHSKUK, FSSH, ZKA). Baza e gatshme: KE 2025 f. kap. 28, KE 2026 f. 79–80, Riinvest prill 2026, Programi i projektligjeve 2026–2028 (ligjet e shëndetësisë ende projektligje).
- **Radha pas Shëndetësisë:** MAPL ✅ dhe 18 të Mjedisit ✅ (58); MINT ✅ (59); MPB ✅ (60); MBPZHR ✅ (61); mbeten MMPHI 14, ZKM 49, MPJD 70, MKRS 136, pastaj të voglat.

### 24.12.2026 (57) — Shëndetësia u shqyrtua e tëra; gabim i arkivit i rregulluar
- **U bë:** 47 aktivitete të MSH-së te `data/realizimi.json` + `realizimi-matja.json` (tani të gjitha). Të reja: Vonuar 21, Pjesërisht 9, Realizuar 7, Në zbatim 4, Me mangësi 3, Pa të dhëna 2, Pretendim 1. Statuset e vjetra nuk u prekën.
- **Kryesorja:** 5 nga ligjet e premtuara për 2021–2024 ende nuk janë miratuar; dy u miratuan (sëmundjet ngjitëse, çmimi i barnave); hospici nuk ka nisur; aktet për sigurimin shëndetësor janë planifikuar për 2026–2027; vetë ministria i cakton 48 pozitat e Fondit përsëri.
- **Gabimi i arkivit:** faqja e re e MSH-së kthen të njëjtin njoftim kontrate për çdo adresë të vjetër `DownloadDocument?fileName=…`; roboti e ruajti 7 herë si «raport vjetor». U hoqën skedarët; `motor/arkivo.py` tani i njeh skedarët e njëjtë për adresa që ndryshojnë vetëm te `?parametri` dhe i shënon «jo-dokument». Testi: `test_arkivi_nuk_ruan_te_njejtin_skedar_per_adresa_te_ndryshme`.
- **Dokumentet e reja (18):** Strategjia 2025–2030 dhe plani i saj, Plani Institucional MSH 2026 (xlsx), plani për Ligjin 10/L-028 (skanim, OCR), IKSHPK (4), FSSH (2), ZKA 2024, ligjet 08/L-200 e 08/L-220 etj.
- **Kontrolli i pavarur:** 27 vërejtje; u ndryshuan 4 statuse (2.6.1, 1.2.3, 2.3.2, 2.8.1) dhe rreth 20 tekste, pasi u verifikuan në burim.
- **E paverifikuar:** përmbajtja e Ligjit 08/L-043 (ndryshimi i Ligjit për Shëndetësi, prill 2022); raportet vjetore të MSH-së 2022–2024 nuk hapen më në adresat e vjetra; raporti i plotë i ZKA-së për furnizimin me barna (vetëm përmbledhja në faqen e saj).
- **Njoftimet:** 47 ndryshime kalojnë kufirin 40, prandaj njoftimi pret miratim (issue «Njoftimet presin miratimin»: `dergo` ose `hidhe`).
- **Radha:** MAPL 38, MINT 28, MPB 24, MBPZHR 20, MMPHI 16, ZKM 49, MPJD 72, MKRS 136, pastaj të voglat.
- **«Pyete Kosovën»:** titulli i aktivitetit tani peshon më shumë se përshkrimi dhe togfjalëshi njihet («sigurimi shëndetësor» → ligji për sigurimin, jo vaksinat e COVID-it). Testi i temave kombëtare lexonte edhe shpjegimin; tani lexon vetëm titullin.

### 24.12.2026 (58) — Pushteti Lokal dhe uji/mbeturinat; dy gabime të planit të rregulluara
- **Gabim i dokumentit të Qeverisë:** faqja 68 e planit mban titullin «MAPL» mbi tabelën e Ministrisë së Mjedisit. 15 aktivitete kaluan nga MAPL te MMPHI (statusi i 1.2.18 nuk u prek); ndjekësit barten vetë te kodi i ri (`data/kodet-e-ndryshuara.json`).
- **Dyfishe:** 11 aktivitete ishin regjistruar dy herë; u hoqën vetëm rreshtat pa vlerësim. Lista: 536. Test i ri: `test_plani_pa_dyfishe_dhe_me_ministrine_e_sakte`.
- **Pohim i pasaktë në faqe:** «të gjitha aktivitetet e planit» → «536 nga rreth 1,550».
- **U shqyrtuan 36:** MAPL 18, MMPHI 14, ARPL (PKZH) 4: Pjesërisht 12, Vonuar 9, Realizuar 8, Pa të dhëna 5, Në zbatim 1, Pretendim 1.
- **Rishikuesi i pavarur** gjeti raportin e MAPL-së për 2022, që nuk e kishim: ai ndryshoi 5 përfundime (studimi i pandemisë ekziston; E-Komunat u hap në 2022, jo 2024; Gjakova është në OGP). Mësim: para «Pa të dhëna» kontrollo raportet vjetore të ministrisë për ÇDO vit 2021–2025.
- **Pa u verifikuar nga ne drejtpërdrejt** (i lexoi rishikuesi në ueb): AMMK «Degradimi i lumenjve» (HTTP 403 për robotin), MCC, OGP Gjakova, KfW/GTAI, UN-Habitat. Portali i ajrit kërkon kontroll me Chrome.

### 24.12.2026 (59) — Industria, tregtia dhe turizmi (MINT)
- **U bë:** 27 aktivitete të MINT-it u vlerësuan: 10 Pjesërisht, 9 Vonuar, 5 Pa të dhëna, 3 Realizuar. Statuset ekzistuese nuk u prekën. Burimet kryesore: raporti përfundimtar i Bankës Botërore (CERP, 2024), raporti vjetor i KIESA-s 2024, studimi i parqeve industriale 2026, auditimi i ZKA-së 2023, raporti i turizmit janar–qershor 2025, KE 2025/2026, buxhetet 2021, 2022, 2026.
- **Gabim i rregulluar:** «MINT 2.4.1» ishte në të vërtetë DZHR 2.4.1 (plani, f. 99). U shtua `kodi_gabim` te `data/kodet-e-ndryshuara.json`, me test. Kur të shtohet aktiviteti i vërtetë MINT 2.4.1 (f. 88), ai rresht duhet hequr.
- **Rishikuesi i pavarur** ndryshoi 3 statuse dhe 14 tekste (p.sh. vendet e punës në buxhet nuk janë njerëz të punësuar; raporti i turizmit 2025 mungonte në arkiv). Statusi i 1.6.4 u bë «Pjesërisht» pas leximit të atij raporti.
- **Mësim:** mint.rks-gov.net ridrejton te minti.rks-gov.net; dokumentet e vjetra kërkohen te minti.rks-gov.net/wp-content/uploads/2026/05/ (të njëjtat emra UUID).
- **Pa u verifikuar në origjinal:** faqja e AMK-së për laboratorin e parapaketimeve (nuk u hap; u lexua vetëm teksti nga kërkimi), raporti i përgjithshëm i inspektimeve 2025 (Google Drive, inspektorati.rks-gov.net/raportet-vjetore/), raportet vjetore të KIESA-s 2021–2023 dhe 2025, datat e katër studimeve të zinxhirit të vlerës.

### 24.12.2026 (60) — Punët e Brendshme (MPB)
- **U bë:** 24 aktivitete u vlerësuan: 8 Vonuar, 7 Pa të dhëna, 6 Pjesërisht, 3 Realizuar (Evofinder, akreditimi i forenzikës, adresa zyrtare). 3.15.1 dhe 3.6.1 nuk u prekën. 21 dokumente të reja në arkiv (grupi `realizimi-punet-e-brendshme`).
- **Gabim i kapur para publikimit:** vegla e afateve përdorte kolonat e MINT-it; te MPB-ja jepte një tremujor më vonë (15 tekste me afat të gabuar). Tani `motor/afatet_planit.py` i merr titujt nga vetë ministria, me test. U rikontrolluan afatet në tekstet e publikuara të MASHTI-t, MSH-së, MAPL-së, MMPHI-së dhe MINT-it (rreth 65): të gjitha përputhen.
- **Rishikuesi i pavarur** kërkoi ndryshim në 23 nga 24 tekste. Më të rëndësishmet: vlerësimi i strategjisë kundër krimit të organizuar ekziston (77%); 831,478 janë regjistrime për anëtarë të familjes, jo persona me deklarim; katër kontratat e sigurisë te ZKA 2023, f. 39.
- **MPB 2.4.7 (radha)** mbeti «Pa të dhëna»: tenderi i shtatorit 2026 u pa vetëm te kopja në utender.eu; njoftimi zyrtar te e-prokurimi pret Chrome.
- **MPB 4.3.4:** shuma €1,313,000 u konfirmua në PDF (f. 47) dhe tani shfaqet.
- **Pa u verifikuar:** planet dhe raportet e performancës së AME-së 2025/2026 (ame.rks-gov.net ridrejton), raportet vjetore të IKAP-it 2021–2023, raportet e ARC-së dhe ASHI-së. Buxhetet 2023–2025 nuk i kemi: rrugët e shpenzimit janë nxjerrë nga totalet 2021/2022/2026.
- **Radha:** MBPZHR 20, MMPHI 14, ZKM 49, MPJD 70, MKRS 136, pastaj të voglat. Për afatet përdor vetëm `motor/afatet_planit.py`.

### 24.12.2026 (61) — Bujqësia (MBPZHR)
- **U bë:** 20 aktivitete u vlerësuan: 7 Vonuar, 7 Pjesërisht, 4 Realizuar (1.1.1 strategjia dhe programi, 2.2.1 strategjia e pylltarisë, 2.3.2 ujitja, 3.1.7 mjalti), 2 Në zbatim (3.1.5 shpezët, 3.1.6 përpunimi). 1.1.2, 1.1.3 dhe 1.3.1 nuk u prekën. Dokumentet: grupi `realizimi-bujqesia`.
- **Rishikuesi i pavarur** solli prova që drafti nuk i kishte: FADN 2024 te rishikimi i SKZH 2030 (1.1.32: Vonuar → Pjesërisht); ZKA 2022, f. 78, dy sisteme për inventarin e tokës që nuk përdoreshin (2.1.5, 4.1.2); strategjia e pylltarisë u miratua brenda afatit (Raporti i Gjelbër 2025, f. 76).
- **Mospajtim me rishikuesin:** 1.3.2 (këshillimet) ai e propozoi «Realizuar»; mbeti «Pjesërisht», sepse treguesi kërkon fermerë të këshilluar DHE të trajnuar, shifrat i jep vetëm ministria dhe raportet 2023 e 2024 kanë shifra krejt të njëjta (6,535; 2,175; 4,891).
- **Pa u gjetur:** Raporti i Gjelbër 2022 (HTTP 404 te mbpzhr-ks.net) dhe 2024; ndarja e 50 kontratave të Masës 7 (programi 2023) sipas fushave, që mund të ndryshojë 3.1.3–3.1.6; vendimi i plotë i Qeverisë për strategjinë 2022–2028; akreditimi i laboratorëve të IBK-së (dak.rks-gov.net nuk u hap). PPSE 2024 u arkivua pa tekst; studimi i SWG RRD nuk u shkarkua.
- **Kujdes:** GIZ (korrik 2026) tregon vetëm përzgjedhjen e fituesve, jo kontratat. Kur të lidhen kontratat, rishiko 3.1.5 dhe 3.1.6.
- **Radha:** MMPHI 14, ZKM 49, MPJD 70, MKRS 136, pastaj të voglat.

### 24.12.2026 (62) — Mjedisi dhe planifikimi hapësinor (MMPHI)
- **U bë:** 14 aktivitetet e fundit u vlerësuan: 5 Pjesërisht (2.3.11 gjeoportali, 2.4.9 odat, 2.4.14 shtëpitë për të moshuar, 3.3.3 rrugët ajrore, 4.1.9 qendrat e parqeve), 4 Pa të dhëna (2.1.8, 2.1.9, 2.4.11, 4.1.3), 3 Vonuar (2.2.1 SPAK, 2.3.13 shpronësimet, 4.1.4 e-lejet), 2 Realizuar (2.3.10 aerofotografimi, 4.1.10 uebaplikacionet mjedisore). Statuset ekzistuese nuk u prekën. Dokumentet: grupi `realizimi-mjedisi-2`.
- **Rishikuesi i pavarur** ndryshoi 2 statuse: 2.4.11 (studimi i shkurtit 2022 është treguesi i 2.4.10, pra numërohej dy herë) dhe 4.1.9. Solli edhe vendimin 03/23 të 18.12.2026 (Aneksi A, f. 7): kursime €100,000 te E-Lejet, €200,000 te baza e planifikimit, rreth €47 mijë te qendrat e parqeve (shifra 47,484 lexohet me mjegull). U kontrollua në imazhin e faqes.
- **Mësim:** para çdo vlerësimi me buxhetin 2026 kontrollo edhe vendimin 03/23 (kursimet) — p.sh. aty janë edhe banimi social €550,000 dhe kadastri €245,000.
- **Të lexuara vetëm në ueb (roboti merr HTTP 403 nga AMMK):** raporti i natyrës 2018–2021, plani i menaxhimit Bjeshkët e Nemuna 2024–2033, lajmi 807. Memorandumet e odave: OARK është PDF i skanuar, OIRK 2025/2026 nuk u hapën; shumat u panë vetëm te mediat, prandaj nuk u shkruan.
- **Kërkuar e pa gjetur:** numri i të trajnuarve të IKMN-së dhe IHMK-së, studimi për 5 shtëpitë, raporti kombëtar i banimit, sistemi i gjurmimit të lejeve, gjendja e SESH-it dhe SPAK-ut pas mesit të 2023.
- **Pret pronarin:** teksti i MMPHI 2.4.13 thotë se ligji për banim social «nuk është ende ligj», por Ligji 10/L-022 u botua në Gazetën Zyrtare nr. 8, 8.5.2026. Nuk u prek pa lejen e tij.
- **Radha:** ZKM 49, MPJD 70, MKRS 136, pastaj të voglat.

### 24.12.2026 (63) — Zyra e Kryeministrit (ZKM)
- **U bë:** 49 aktivitete u vlerësuan: 24 Pjesërisht, 14 Pa të dhëna, 7 Realizuar (1.1.2 SKZH 2030, 1.1.3 sektorët e buxhetit, 3.4.2 prona e përbashkët, 3.4.3 fushatat, 3.8.3 plani për PAK, 3.9.1 aktet për fëmijët, 4.1.1 Strategjia e Sigurisë), 3 Vonuar (2.3.7, 3.2.2, 4.4.2), 1 Pretendim (3.5.6). Statuset ekzistuese nuk u prekën. 32 dokumente, grupi `realizimi-zkm`.
- **Rishikuesi i pavarur** kërkoi ndryshim në 28 nga 49 tekste. Statuset e ndryshuara: 3.6.3 (Pretendim → Pjesërisht, KE 2023 f. 37), 3.6.4 (Realizuar → Pjesërisht), 5.1.1 (Vonuar → Pa të dhëna: SIGMA 2024 nuk mund të arkivohet, prandaj nuk përdoret si provë). Gabimet e drafit: afati i 2.3.7 (fundi 2023, jo 2022), PKIE 2025–2029 ekziston si draft, trajnimet e policisë 2022–2024.
- **Gabim i veglës:** `motor/afatet_planit.py` ia jepte shenjat e 2.3.7 rreshtit sipër (2.3.6) pa njoftuar. Tani kodet pa shenja shfaqen me ⚠ dhe shihen në imazh. Detyrë: për MASHTI, MSH, MAPL, MINT, MPB, MBPZHR, MMPHI kontrollo afatin vetëm te kodet me ⚠ dhe te rreshti sipër tyre.
- **Tituj të gabuar në arkiv, të rregulluar:** «Konsultimet 2022» ishte programi i barrës administrative, «2021» programi legjislativ, «2024» raporti i vitit 2023. Fjalët kyçe të ZKM 4.4.1–4.4.3 ishin «inteligjencë»; KHAIA heton aksidentet e aeroplanëve.
- **Data e SKZH 2030:** raporti i Qeverisë (korrik 2023) thotë 8.3.2023; rishikimi i nëntorit 2026 thotë «prill 2023». U përdor 8.3.2023.
- **Kërkuar e pa gjetur:** artikujt në gazeta të huaja, takimet me redaktorë, fushatat (€420 mijë), trajnimet e komunikimit, fjalori i sigurisë, memorandumet e KHAIA-s, pajisjet e saj, tri hulumtimet e ABGJ-së, mbledhjet e Këshillit për PAK pas qershorit 2022, orët e gjuhës së shenjave pas 2022. Raporti i RrGK-së (nëntor 2026) u pa vetëm në faqen e parë të saj.
- **Radha:** MPJD 70, MKRS 136, pastaj të voglat.

### 24.12.2026 (64) — Punët e Jashtme dhe Diaspora (MPJD)
- **U bë:** 70 aktivitete u vlerësuan: 31 Pjesërisht, 25 Pa të dhëna, 8 Realizuar (1.2.1 projektligji për diplomacinë, 2.4.2 marrëveshjet dypalëshe, 3.2.2 misionet dhe SOFA, 3.2.3 atashetë ushtarakë, 3.5.2 organizatat rajonale, 5.1.4 Expo Dubai, 5.2.1 EFTA/CEFTA, 5.5.2 Departamenti për Diplomaci Publike), 3 Vonuar (1.2.4, 1.3.1, 1.3.4), 3 Pretendim (4.4.8, 5.1.2, 5.5.3). 3.4.5 nuk u prek. Dokumentet: grupi `realizimi-mpjd`.
- **Afatet e publikuara më herët:** të gjitha tekstet e ministrive të mëparshme u rikontrolluan me metodën e re (vijat e tabelës): 98 automatikisht, 50 në sy. Asnjë afat i gabuar.
- **Rishikuesi i pavarur** ndryshoi 5 statuse: 4.2.2 (Realizuar → Pjesërisht), 4.4.6 (Vonuar → Pa të dhëna), 4.1.1, 4.1.6 dhe 4.3.3 (Pa të dhëna → Pjesërisht), si dhe rreth 18 tekste. Burimet që drafti nuk i kishte përdorur: ICMPD 2023 f. 111, Banka Botërore 2024 f. 50–51, KIESA 2024 f. 3–4. Mësim: para «Pa të dhëna» kërko edhe në raportet e huaja të arkivit, jo vetëm në ato të ministrisë.
- **Nuk u pranua:** vërejtja për 1.7.2 (faqja e ministrisë ia atribuon shkollën Akademisë Diplomatike). Faqja 125 e ICMPD-së që citoi rishikuesi nuk u gjet me atë përmbajtje; u përdor f. 111.
- **Kujdes për 5.1.1:** raporti i MINT-it 2024 (f. 37) përmend forume edhe me Hungarinë, Maltën e Gjermaninë; KIESA e quan Maltën webinar. Me to numri mund ta kalojë 16. Nëse vërtetohen, rishiko statusin.
- **Të lexuara vetëm në ueb:** faqet e MPJD-së, gov.pl, ambasadat hungareze e çeke, Anadolu, WAM. Projektligji për Maqedoninë e Veriut kthen HTTP 403 për robotin. EUDiF 2024 HTTP 404.
- **Kërkuar e pa gjetur:** rregullorja, planet, bordi dhe botimet e Akademisë Diplomatike, auditimi i punësimeve dhe i gradave, strategjitë e lobimit, analizat e remitencave të ministrisë, baza e ekspertëve, shoqatat e juristëve, kuizet, udhërrëfyesi i kalave, festivalet me fëmijë, Këshilli i Diasporës, strategjia për diplomaci publike. Auditimet e ZKA-së për MPJD-në 2023–2025 nuk dalin në kërkim (menuja «Institucioni» te zka-rks.org pret Chrome).
- **Kërkimi sipas domenit** (`allowed_domains`: mfa-ks.net, arkivi.mfa-ks.net) dha shumë më tepër se kërkimi i përgjithshëm.
- **Radha:** MKRS 136, pastaj të voglat (MMK 9, MFPT 3, ME 3, MM, PKZH, DL, DRAKD nga 2, ShKK, DZHR, DPTTIK, AKK nga 1).

### 24.12.2026 (65) — Kultura, Rinia dhe Sporti (MKRS)
- **U bë:** 136 aktivitete u vlerësuan: 54 Pjesërisht, 37 Pa të dhëna, 29 Realizuar, 14 Vonuar, 2 Pretendim (3.x/4.x). Statuset ekzistuese nuk u prekën. Dokumentet: grupi `realizimi-mkrs` dhe buxheti 2021, vjetari i ASK-së 2023, SHSKUK 2024.
- **Dy rishikues të pavarur** kërkuan ndryshim në 62 nga 136 tekste dhe në 9 statuse. Çdo vërejtje u kontrollua në burim para se të pranohej. Statuset: 1.3.3, 2.5.2 dhe 3.1.4 u bënë Realizuar; 1.5.1, 3.2.4, 3.4.1, 3.4.4 dhe 4.8.4 Pa të dhëna; 4.4.2 Vonuar.
- **Mësim 1:** kolona «Baza» e planit 2025–2027 NUK ka vit. Mos shkruaj «në vitin 2025 ishin…»; shkruaj «plani niset nga…». Disa vlera janë marrë nga plani 2023–2025.
- **Mësim 2:** raporti i Qeverisë për gjysmën e parë të vitit 2023 lexohet nga Excel-i (`arkivi/dokumentet/ngarkuar/230725_…TM1_TM2_2023.xlsx`, fleta «PKZH e vleresuar »), jo nga .txt: në tekst përgjigjja ndahet nga rreshti i vet dhe del te aktiviteti i gabuar.
- **Mësim 3:** shuma «shpenzuar deri 2025» në buxhet mblidhet që nga nisja e projektit (p.sh. 2009 ose 2012); krahaso me buxhetin 2021 para se ta quash punë të këtij plani.
- **Vetëm nga titujt e kërkimit (mkrs-ks.org kthen HTTP 403):** 1.2.1, 1.7.2, 1.4.6, 1.5.2, 2.3.1, 2.3.2, 3.3.3, 4.1.5. Kontrolloji me Chrome.
- **Kërkuar e pa gjetur:** plani i ri për konservimin e integruar, kinematë, fondi i skenës së pavarur, numri i lexuesve pas 2021, kodi i qeverisjes së mirë në sport, qendra e rehabilitimit për të rinj, stadiumet e përshtatura për personat me aftësi të kufizuara.
- **Radha:** të voglat (28): MMK 9, MFPT 3, ME 3, MM, PKZH, DL, DRAKD nga 2, ShKK, DZHR, DPTTIK, AKK nga 1.

### 24.12.2026 (66) — Të voglat (27) dhe mbyllja e «Po shqyrto ministrit»
- **U bë:** 27 aktivitete: 12 Pjesërisht, 11 Realizuar, 2 Vonuar (PKZH 1.2.2 vetingu, MMK 1.1.3 ligji për të zhvendosurit), 2 Pa të dhëna (PKZH 4.6.2, DZHR 2.4.1). MMK 9, MFPT 3, ME 3, MM 2, DL 2, DRAKD 2, PKZH 2, ShKK, DZHR, DPTTIK, AKK nga 1. **Të gjitha aktivitetet e regjistruara tani kanë vlerësim.** Statuset ekzistuese nuk u prekën. Dokumentet: grupi `realizimi-te-voglat`.
- **Rishikuesi i pavarur** ndryshoi 2 statuse (MMK 3.3.2 Vonuar → Pjesërisht; DRAKD 4.3.1 Pretendim → Pjesërisht) dhe 16 tekste. Burimi që drafti s'e kishte: Barometri i EPIK/GLPS, shkurt 2025, f. 52–54, që mat zbatimin masë për masë; përdore edhe për ministri të tjera.
- **Nuk u pranua:** MMK 2.2.1 → Realizuar (rishikuesi vetë e quajti me siguri mesatare; numri për pesë vitet nuk dihet). Shifrat e faqes së MKK-së për vitin 2023 (103 me material ndërtimor, 373 pako, 285 projekte, 751 vende pune) nuk u përdorën: u lexuan vetëm përmes përkthimit dhe nënshumat nuk mbyllen (361 kundrejt 285).
- **Pret Chrome:** faqet e MKK-së (rezultatet 2023; ceremonia në Graçanicë 30.4.2024) dhe faza II e DRC-së për qendrat kolektive në Leposaviq e Zveçan.
- **Testi i raportit** (`motor/test_raporti.py`) tani e simulon vetë gjendjen «pa shqyrtuar», sepse asnjë ministri nuk ka më aktivitete të tilla.
- **Kërkimet në ueb:** buxheti prej 100 u shpenzua.
- **Radha:** faqja ka 536 nga rreth 1,550 aktivitetet e planit; mbeten rreth 1,000 për t'u nxjerrë nga PDF-ja, pastaj për vlerësim.
- **Alarm i rremë, i rregulluar:** kur një commit i ri e ndërpret «Portën e cilësisë», roboti hapte issue «nuk kaloi» (issue 16). Tani kontrolli i ndërprerë nuk quhet dështim (`porta.yml`).
- **Hapësira e arkivit:** ishte 1,911 nga 2,000 MB, pra dokumentet e reja së shpejti nuk do të ruheshin. Kufiri u ngrit në 3,000 MB (GitHub këshillon nën 5 GB; depoja tani është rreth 1.8 GB). Zgjidhje afatgjatë: ruajtje e jashtme, kur pronari të ketë buxhet.

### 25.12.2026 (67) — Arsimi (MASHTI): 59 aktivitete që mungonin
- **Lista e punës:** `data/plani-mungon.json` ka 1,043 rreshta të planit 2021–2025 që nuk ishin në faqe (kodi, titulli, afati, faqja). Është skedar pune, nuk shfaqet në faqe. Mostra e kontrolluar në imazh: f. 48–53.
- **MASHTI:** u shtuan 59 aktivitete me vlerësim: Pjesërisht 23, Vonuar 12, Pa të dhëna 11, Realizuar 8, Me mangësi 3, Në zbatim 2. Faqja ka tani 595. Vlerësimet e mëparshme nuk u prekën. Versioni: monitori-v228.
- **Rishikuesi i pavarur** ndryshoi 7 statuse dhe 15 tekste. Mësimet: (1) te Vlerësimi i Strategjisë së Arsimit kolona «Produkti» është synimi, jo rezultati («800 mësimdhënës» ishte cak); vetëm kolona e fundit tregon progresin. (2) «Vlera bazë» te Plani Institucional është gjendja, jo plani. (3) «Nuk gjetëm vlerësim të pavarur» shkruhet vetëm pasi të lexohet edhe ETF-ja.
- **Arkivi:** 10 nga 12 dokumentet e reja u ruajtën. Nuk u ruajtën Plani i Institutit Pedagogjik (ipkmasht.rks-gov.net) dhe programi MASHTI/ASCAP; të dy u lexuan në ueb. Provo me Chrome.
- **Lidhje:** disa faqe të vjetra te masht.rks-gov.net tani çojnë te ballina e ministrisë; Roja t'i kontrollojë.
- **Për t'u ndjekur:** Ligji për Arsimin e Lartë dhe Ligji për tekstet shkollore ishin parashikuar për 30.11.2026; miratim nuk gjetëm.
- **Radha:** MSH (22; f. 48–49 të lexuara, provat në nisje), pastaj blloqet e tjera në grupe rreth 45. Mbeten 984 rreshta.
- **Porta ra pas mesnate:** kontrolli i datave krahasonte me orën UTC të GitHub-it. Tani përdor orën e Kosovës; testi: `test_data_sipas_ores_se_kosoves`.

### 25.12.2026 (68) — Shëndetësia (MSH): 21 aktivitete që mungonin
- **U shtuan 21** me vlerësim: Pjesërisht 11, Realizuar 3, Vonuar 3, Me mangësi 2, Në zbatim 1, Pa të dhëna 1. Faqja ka tani 616. Vlerësimet e mëparshme nuk u prekën. Versioni: monitori-v229.
- **Kod i dyfishtë:** plani e ka dy herë 2.6.1. I dyti, «Edukimi dhe shpërndarja e burimeve njerëzore sipas Planit» (2022T1–2024T3), nuk u shtua, sepse faqja kërkon kode unike.
- **Shuma të përbashkëta në plan (f. 48–49):** 1.1.4–1.1.9 ndajnë €9.74 mln, 3.3.1–3.3.3 ndajnë €187.8 mln. Karta tani e thotë këtë («shuma te …», «së bashku me …») në vend të €0. 3.3.5 dhe 3.6.2 nuk kanë shumë. Mësim: qeliza bosh nuk është €0; shiko foton e faqes para se të shkruash shumën.
- **Rishikuesi i pavarur** ndryshoi 1 status (1.2.1 Pa të dhëna → Pjesërisht) dhe 14 tekste; citimet e tij u verifikuan në dokumentet lokale. Burimet që drafti s'i kishte: Ligji i buxhetit 2026 f. 137 (Barnatari), Buletini vjetor i IKSHPK-së 2025 f. 58, raporti për të drejtat e njeriut 2021–2022 f. 50, Plani i Veprimit f. 19.
- **Të lexuara vetëm në ueb (përmbledhje):** OBSH 2025 (f. 12, 15), IKSHPK Analiza 2023 dhe Vizitat 2024, Swiss TPH 2025. U shtuan në radhën e arkivit; kur të ruhen, rikontrollo numrat e faqeve dhe 2.5.1 (a ka numra referimesh).
- **Kërkuar e pa gjetur:** numri i qytetarëve me mjek familjar pas 2024, regjistri i mjekëve të mërgatës, raporti i testimit të sistemit SMSN, EVP për infermierët, përditësimi i udhëzimit klinik për COVID-19 në 2022.
- **Kërkime në ueb:** 24 nga 40.
- **Radha:** MBPZHR (50); shënimet e para janë gati (ligjet në fuqi, projektligjet e shtyra, KE 2024–2026). Pastaj MZHR, ME, ZKM. Mbeten 963 rreshta (përfshirë 2.6.1 e dyfishtë).

### 25.12.2026 (69) — Bujqësia (MBPZHR): 50 aktivitete që mungonin
- **U shtuan 50** me vlerësim: Vonuar 18, Realizuar 17, Pjesërisht 8, Pa të dhëna 5, Me mangësi 2. Faqja ka tani 666. Vlerësimet e mëparshme nuk u prekën. Versioni: monitori-v230.
- **Çfarë del:** ligjet e reja për bujqësinë, ushqimin, pijet alkoolike, tregun, verërat dhe pyjet dolën, të gjitha me vonesë. Toka bujqësore, veterinaria, farërat, pesticidet, bujqësia organike dhe Instituti Bujqësor mbeten pa ligj të ri.
- **Afatet dhe shumat** u kontrolluan në fotot e faqeve 81–85: të 50 rreshtat kanë €0 të shënuar (jo qelizë bosh).
- **Rishikuesi i pavarur** ndryshoi 1 status (1.1.9 Pjesërisht → Realizuar: Qeveria, mbledhja e 69-të, 13.4.2022) dhe rreth 20 tekste. Mësime: (1) Barometri i Reformave i shkurtit 2025 vlerëson janar–dhjetor 2024; mos shkruaj «në shkurt 2025 nuk ishte miratuar». (2) Lista vjetore e koncept-dokumenteve nuk dëshmon mosmiratim: lista e korrikut 2022 e mbante dokumentin e tregut edhe pasi ishte miratuar. (3) Projektligji «për mbrojtjen e bimëve» në faqen e Qeverisë (mbledhja 72) është i vitit 2012.
- **Kërkuar e pa gjetur:** miratimi i koncept-dokumenteve për verërat, veterinarinë dhe Institutin Bujqësor; vendimi për Task Forcën e tokës; udhëzimi për «masat financiare»; auditimet e brendshme; komisioni i kutisë së ankesave; matja e barrës administrative; udhëzimi për zhvillimin rural 2025.
- **Rrezik:** miratimet e Qeverisë për 2025–2026 u kontrolluan vetëm pjesërisht, sepse arkivi ka pak mbledhje. Kur të lidhet Chrome, kalo vendimet e të gjitha mbledhjeve 2025–2026 për projektligjet e bujqësisë.
- **Të lexuara vetëm në ueb:** rregulloret 01/2025, 02/2025, 02/2026, listat e koncept-dokumenteve, projektligjet 2021–2022; u shtuan në radhën e arkivit.
- **Kërkime në ueb:** 36 nga 40.
- **Pret pronarin (kërkon mesazh të qartë që i emërton):** fjalia për ligjin e banimit social te MMPHI 2.4.13; njoftimet e ndalura (`dergo`/`hidhe`). Një përpjekje më 25.12 u ndal nga kontrolli i sigurisë; asgjë nuk ndryshoi.
- **Radha:** MZHR (46), ME (62), ZKM (68), MD (74). Mbeten 913 rreshta.
- **Pas publikimit (09:40):** kontrolli live 0 probleme; «Porta e cilësisë» dhe «Roja» kaluan.
- **Dokumentet shëndetësore të (68):** u arkivuan 5 nga 7 dhe citimet u kontrolluan në tekst: OBSH 2025 (f. 12 dhe 15 sipas numrave të shtypur, faqet 20 dhe 23 të PDF-së), IKSHPK 2023 (f. 4), vizitat 2024 (nuk ka të dhëna për dërgimet në spital, siç shkruan MSH 2.5.1), Swiss TPH (pajisjet 65% → 82%). Dy njoftimet e AKPPM-së për «Barnatari» nuk u shkarkuan; vlerësimi MSH 2.4.8 mbështetet te Ligji i buxhetit, jo tek ato.

## 25.12.2026 (70) — dëgjimet publike sipas komunave dhe MZHR (+46)
- **Kërkesë e pronarit:** vlerësimi i komunave sipas dëgjimeve publike, në profilin e çdo komune. U bë: karta «Sa herë i dëgjoi komuna banorët, viti 2025» te 38 profilet, lista «Dëgjimet publike sipas komunave» te Komunat, përgjigjet te «Pyete Kosovën», v232.
- **Burimet:** GAP 2025 (f. 15–46, numëron deri në 4), MAPL transparenca 2025 (grafikët e dokumentit: Fig. 26, 34, 36), ZKM konsultimet 2025 (f. 21–23), raportet e 10 komunave. 20 raporte komunash u arkivuan.
- **Pikët:** dëgjimet 2 / 1 / 0, konsultim për rregullore e plane 1, raporti i dëgjimeve 0,5, raporti vjetor 0,5. Pa dëgjim të gjetur nuk jepet notë.
- **Rishikimi i pavarur ndryshoi:** Gjakovë 139 pjesëmarrës (jo 132), Obiliq 16 (jo 22: 9 ishin votime), Pejë 12 (me KAB), Ferizaj e Kaçanik «4+» (raportet kanë tekst të bartur), Shtërpcë ka pasur shqyrtim publik të PZHK-së, pesha e vlerësimit (Deçani dilte «Dobët» me 9 dëgjime).
- **MZHR:** 46 aktivitete, gjithsej 712 (Realizuar 22, Pjesërisht 10, Pa të dhëna 14). Rishikuesi: tri «Vonuar» u bënë «Pa të dhëna», 15 tekste u saktësuan. 16 nga 22 dokumentet e vjetra të MZHR-së (desk/inc/media) nuk u arkivuan, sepse serveri nuk i jep më; citohen me adresën e faqes.
- «Pyete Kosovën»: titulli i saktë i një aktiviteti tani fiton mbi kartën e shpejtë të arsimit (3 raste nga 712).
- **Mbetet:** ME 62 aktivitete; dëgjimet 2026.

## 25.12.2026 (71) — FMN, Eurostat, Banka Qendrore Evropiane: rregull i përhershëm
- **Rregull i pronarit:** këto tre institucione kontrollohen gjithmonë. `motor/nderkombetare.py` i pyet çdo ditë (workflow «Të dhënat ekonomike»), «Roja» njofton për vlerë të re; faqja nuk ndryshohet vetë.
- **FMN, tetor 2026 (konfirmuar nga API-ja e FMN-së):** rritja 2026 3.5% (ishte 3.3%), inflacioni 6.8% (5.9%), llogaria korrente −9.3% (−10.5%), deficiti 2.4% (1.6%), borxhi 18.1%; deficiti 2024/2025 u rishikua 0.2/0.7%.
- U shtua krahasimi i inflacionit me eurozonën (BQE 17.12.2026: 3.1%). `prc_hicp_manr` i Eurostatit ngriu te 12/2025; përdoret `prc_hicp_minr`.
- **Pret pronarin:** vlerësimi i qëllimit fiskal të MFPT-së citon ende parashikimin e prillit (1.6%) dhe thotë «brenda rregullës fiskale»; sipas porosisë vlerësimet nuk preken, por FMN tani pret 2.4% kundrejt kufirit 2%.

## 25.12.2026 (72) — Ministria e Ekonomisë (+62)
- **ME:** 62 aktivitete, gjithsej 774: Realizuar 23, Pjesërisht 14, Pa të dhëna 14, Vonuar 11. v234.
- **Burimet kryesore:** KE 2022-2026, raporti gjashtëmujor 2023, PRE 2022-2024, Buxheti 2026 (f. 173-175), Plani Kombëtar 2025-2027, vendimet 9.10.2024 dhe 8.12.2026, Banka Botërore (KODE), ARKEP 2024, raporti minerar 2022, UNDP, KDI, INDEP. 13 nga 20 dokumentet e reja u arkivuan; 7 jo (404/403).
- **Rishikimi i pavarur:** 4 ndryshime statusi (ekodizajni → Vonuar; siguria kibernetike e energjisë dhe dokumenti për KREN → Pa të dhëna; projektligji për komunikimet → Pjesërisht, njësoj si projektligjet e energjisë), rreth 20 tekste. Propozimi «Realizuar» për projektligjet nuk u pranua: ligji ende nuk vlen për qytetarin. Miratimi i 14 prillit 2026 për energjinë elektrike nuk u vërtetua, prandaj nuk u shkrua.
- **Mësim:** Qeveria shkroi në tetor 2024 se PKEK «u miratua»; raporti i vetë ministrisë dhe KE 2026 thonë të kundërtën (ME 1.1.11). Burimi qeveritar krahasohet gjithmonë.
- **«Pyete Kosovën» (gjetur nga porta):** titulli «Kodi i sjelljes për drejtuesit…» hapte kartën e të drejtave të platformës; pyetjet për ligje, strategji dhe ankande të energjisë hapnin çmimin e rrymës. U rregulluan, me 9 raste të reja te `motor/pyete_pritjet.json`; u provuan të 774 titujt.
- **FMN/Eurostat/BQE:** ky bllok nuk ka shifra makroekonomike, prandaj nuk u përdorën.
- **Pret pronarin:** ME 1.2.4, ME 1.2.3 (faqja) dhe DPTTIK 2.1.5, shih `data/punet-e-hapura.md`; edhe të mëparshmet (vlerësimi fiskal i MFPT-së, MMPHI 2.4.13, njoftimet e ndalura).
- **Radha:** ZKM (68), MD (74), MFPT (76), MM (88), MINT (109), MMPHI (156), MPB (178). Mbeten 805 rreshta.

## 25.12.2026 (73) — Zyra e Kryeministrit (+68)
- **ZKM:** 68 aktivitete, gjithsej 842: Pjesërisht 24, Pa të dhëna 18, Realizuar 13, Vonuar 10, Pretendim i Qeverisë 2, Me mangësi 1. v235.
- **Burimet kryesore:** KE 2022–2026, raporti gjashtëmujor 2023, raporti i MPB-së për reformën e administratës (viti 2024, f. 12–24 dhe 41–46), Rregullorja 17/2024, programet kundër burokracisë 2022–2027 dhe 2025–2028, plani 2025–2027, programet e projektligjeve 2023–2028, ZKM dhe Këshilli i Evropës 2022–2024. 7 nga 11 dokumentet e reja u arkivuan (Gazeta Zyrtare dhe WBIF janë faqe HTML; Kuvendi i refuzon robotët, 403).
- **Rishikimi i pavarur:** 22 tekste u saktësuan, 5 ndërruan status (2.2.4 dhe 2.3.3 citonin trajnerë të një teme tjetër; 2.3.4, 2.3.5 dhe 5.3.4 kishin dëshmi në arkiv). Programi 2025–2028, i lexuar pas arkivimit, ndryshoi edhe 2.2.2, 2.2.4, 2.3.2 dhe 2.3.3.
- **Rregull koherence:** projektligji i miratuar nga Qeveria që pastaj nuk u bë ligj dhe nis nga fillimi = «Vonuar» (ZKM 2.1.2, 3.5.3, 3.5.4), njësoj si MAPL 1.1.1, MSH 2.2.5 dhe MINT 5.2.4. Propozimi i rishikuesit «Pjesërisht» nuk u pranua për këtë arsye.
- **Mësim:** drafti i rishikimit të SKZH-së (nëntor 2026) është i pamiratuar; u përdor vetëm te ZKM 1.2.7, i shënuar si draft.
- **FMN/Eurostat/BQE:** ky bllok nuk ka shifra makroekonomike, prandaj nuk u përdorën.
- **Pret pronarin:** vlerësimet ekzistuese ME 1.2.4, ME 1.2.3, DPTTIK 2.1.5; vlerësimi fiskal i MFPT-së; MMPHI 2.4.13; njoftimet e ndalura; faqja e cituar te ZKM 3.5.7 (KE 2026: f. 40, jo 41).
- **Radha:** MD (74), MFPT (76), MM (88), MINT (109), MMPHI (156), MPB (178). Mbeten 737 rreshta.

## 25.12.2026 (74) — Ministria e Drejtësisë (+76) dhe karta e ministrisë te «Pyete Kosovën»
- **MD:** 76 aktivitete, gjithsej 918: Realizuar 47, Pa të dhëna 13, Pjesërisht 8, Vonuar 6, Pretendim i Qeverisë 2. v236. Dy rreshta mungonin te `plani-mungon.json`: MD 2.4.2 (në plan «2..4.2») dhe rreshti pa kod pas 3.3.1 (ligji për personat e zhdukur), te ne MD 3.3.2.
- **Pse kaq shumë «Realizuar»:** treguesi i planit është shpesh «ligji/udhëzimi i miratuar». Shumica u kryen me vonesë 1–4 vjet dhe kjo shkruhet te secili tekst. «Realizuar» nuk do të thotë se drejtësia u përmirësua.
- **Burimet kryesore:** KE 2021–2026, raporti 2023 i Strategjisë për Sundimin e Ligjit, raporti gjashtëmujor 2023, Gazeta Zyrtare, lista e ligjeve e Odës së Avokatëve, plani 2025–2027, programi i projektligjeve 2026–2028, Avokati i Popullit (burgjet 2024), MD (marrëveshjet me Francën, 27.7.2026).
- **Rishikimi i pavarur:** 9 statuse ndryshuan (2.1.9, 2.4.2, 2.6.7, 2.6.8, 2.8.1 → Realizuar; 2.8.2, 2.11.1 → Pjesërisht; 2.9.1, 2.9.2 → Pretendim i Qeverisë, jo «Pjesërisht» siç propozoi rishikuesi, sepse e thotë vetëm ministria), u shtua 3.3.2 dhe rreth 15 tekste u saktësuan. Vërejtjet që ndërronin status ose burim u kontrolluan në dokumentin origjinal.
- **Rregull koherence:** kur treguesi është koncept-dokumenti dhe vendimi nuk gjendet, por ligji që doli prej tij është në fuqi = «Realizuar» (2.1.9, 2.10.10).
- **«Pyete Kosovën»:** «Cilat aktivitete ka Ministria e Drejtësisë?» sillte aktivitete të arsimit. Tani pyetja vetëm për një ministri jep kartën e saj: shirit me ngjyra, numrat, shembuj, dhe paralajmërim kur plani i saj nuk është lexuar i gjithi (`MNG`, llogaritet vetë nga `motor/ndertimi.py`). 6 prova të reja te `motor/pyete_pritjet.json`.
- **Raporti i detajuar:** Ministria e Drejtësisë mungonte në listën e institucioneve (`RAPX`); u shtua.
- **Arkivi:** 12 dokumente të tjera në radhë për robotin; pas arkivimit lexo KO46/23, koncept-dokumentin e Fondit të Konfiskimit dhe UA 14/2023 e krahaso me MD 2.4.1, 2.4.2 dhe 2.8.1.
- **FMN/Eurostat/BQE:** ky bllok nuk ka shifra makroekonomike, prandaj nuk u përdorën.
- **Pret pronarin:** si më parë (ME 1.2.4, ME 1.2.3, DPTTIK 2.1.5; MFPT; MMPHI 2.4.13; ZKM 3.5.7; njoftimet e ndalura).
- **Radha:** MFPT (76), MM (88), MINT (109), MMPHI (155), MPB (173); pastaj MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 656 rreshta.

## 25.12.2026 (75) — Ministria e Financave, Punës dhe Transfereve (+76) dhe programi i ri i projektligjeve
- **MFPT:** 76 aktivitete, gjithsej 994: Vonuar 28, Pjesërisht 20, Realizuar 16, Pa të dhëna 8, Me mangësi 4. v237. Bashkë me 11 të vjetrat, karta e ministrisë numëron 87.
- **Gjetje kryesore:** ligjet për prokurimin, punën, sigurinë në punë, TVSH-në dhe tatimet presin ende; u miratuan nga Qeveria vetëm në fund të vitit 2026 ligji për depozitat (16.11) dhe ai për partneritetin publiko-privat (11.12).
- **Gabim yni i gjetur:** lista e projektligjeve në faqe ishte nga botimi i shkurtit 2026 (174). Qeveria miratoi botimin e ri më 6.10.2026 (vendimi 01/05): 200 projektligje me afate të reja. `motor/nxirr_projektligjet.py` u rishkrua; miratimet pas 6 tetorit mbahen te `MIRA` (30 të miratuara). Test i ri: `test_projektligjet_jane_te_plota_dhe_nga_botimi_i_fundit`.
- **Mësim:** para se të citohet një program ose plan i Qeverisë, kontrollohet nëse ka botim më të ri. 33 tekste ekzistuese citojnë ende botimin e shkurtit; presin mesazhin e pronarit (`data/punet-e-hapura.md`).
- **Rishikimi i pavarur:** 6 statuse ndryshuan pas kontrollit në dokument (1.1.4, 3.2.1 → Vonuar; 2.2.1, 4.3.2 → Realizuar; 2.2.3, 4.2.2 → Pjesërisht); 1.4.3 → Pjesërisht nga kërkimi im (mbledhja e 11-të). Rreth 15 tekste u saktësuan.
- **FMN/Eurostat/BQE:** FMN 2026 (Neni IV) u përdor për tatimet; blloku nuk ka shifra të Eurostatit a BQE-së.
- **Kërkimi:** «inspektorë shëndetësorë» nxirrte inspektorët e punës; u ndreq dhe u shtuan 4 prova.
- **Pret pronarin:** si më parë, plus afatet e projektligjeve dhe MFPT 4.3.3.
- **Radha:** MM (88), MINT (109), MMPHI (155), MPB (173); pastaj MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 580 rreshta.

## 25.12.2026 (76) — Ministria e Mbrojtjes (+88)
- **MM:** 88 aktivitete, gjithsej 1,082: Realizuar 23, Pa të dhëna 23, Pjesërisht 17, Pretendim i Qeverisë 16, Vonuar 6, Me mangësi 3. v238. Bashkë me MM 2.5.1 dhe 2.5.2, karta e ministrisë numëron 90.
- **Gjetje kryesore:** katër ligjet bazë janë në fuqi; ligji për inteligjencën ushtarake u miratua nga Qeveria në mars 2023, nuk u bë ligj dhe është riplanifikuar për 30.6.2027; dokumenti për rezervën pret prej vitit 2021; ZKA dha opinion me vërejtje për vitet 2021 dhe 2022, pa vërejtje për 2023–2025; kujdestaritë e papaguara 2025 rreth €2.87 milionë.
- **Burimet kryesore:** raportet vjetore të MM-së 2021–2025, QKSS (tetor 2026), ZKA 2023–2025 (2024 dhe 2025 me OCR), KE 2025–2026, plani i integritetit 2026–2028, Strategjia e Mbrojtjes 2023, Udhëzimi 03/2020. 15 dokumente u arkivuan; plani i prokurimit 2026 është në radhë.
- **Rregull:** kur vetëm raporti i ministrisë e thotë dhe rezultati nuk shihet askund tjetër = «Pretendim i Qeverisë, pa verifikim»; kur e konfirmon ZKA, KE, QKSS, partneri ose një dokument publik = «Realizuar».
- **Rishikimi i pavarur:** 5 statuse ndryshuan pas kontrollit në dokument (1.1.1, 1.4.2 → Pa të dhëna; 1.4.8, 1.4.9 → Pjesërisht; 1.4.12 → Pjesërisht nga koherenca me 1.4.9), rreth 25 tekste u saktësuan. Një vërejtje u refuzua: 182 ushtarët nga komunitetet janë edhe në f. 29 të raportit, siç e citojmë.
- **Kundërthënie të shkruara hapur:** plani afatgjatë (raporti 2024 «i përfunduar», raporti 2025 «nis hartimi»), regjimenti i tretë (QKSS f. 21 dhe 30), atashetë (raporti 2024, f. 18).
- **«Pyete Kosovën»:** «Sa ushtarë ka Kosova?» nxirrte atashetë; te pyetjet «Sa …», në barazim fiton aktiviteti që jep numrin. 4 prova të reja; 1,473 pyetje nga titujt pa gabime.
- **FMN/Eurostat/BQE:** ky bllok nuk ka shifra makroekonomike, prandaj nuk u përdorën.
- **Pret pronarin:** si më parë (shih `data/punet-e-hapura.md`).
- **Radha:** MINT (109), MMPHI (155), MPB (173); pastaj MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 492 rreshta.

## 25.12.2026 (77) — Ministria e Industrisë, Ndërmarrësisë dhe Tregtisë (+109)
- **MINT:** 109 aktivitete, gjithsej 1,191: Realizuar 44, Pa të dhëna 22, Pjesërisht 21, Vonuar 18, Pretendim i Qeverisë 3, Me mangësi 1. v239. Bashkë me 28 të vjetrat, karta e ministrisë numëron 137. Asnjë vlerësim ekzistues nuk u ndryshua.
- **Pse shumë «Realizuar»:** treguesi i planit është shpesh «projektligji i miratuar» ose «dokumenti i miratuar». Shumica u kryen me vonesë, dhe kjo shkruhet te secili tekst.
- **Gjetje kryesore:** ligji për inovacionin nuk është miratuar nga Kuvendi (KE 2026, f. 61 dhe 86), ndonëse Qeveria shkruan se e miratoi dhe se krijoi fondin; paneli i ankesave të investitorëve ende pa rregulla (Agjenda e Reformave, hapi 3.1.1); EFTA në fuqi më 1.10.2026; strategjia industriale 51% e kryer.
- **Burimet kryesore:** KE 2022–2026, raporti gjashtëmujor 2023, programi i reformave 2022–2024, monitorimi i strategjisë industriale 2024, KIESA 2024, ZKA 2023, GLPS dhe EPIK 2025, plani 2025–2027, programi i projektligjeve tetor 2026, Gazeta Zyrtare. Nga 6 dokumentet e reja në radhë, dy për Agjendën e Reformave (3.1.1.3, 3.1.1.4) u lexuan para publikimit.
- **Rishikimi i pavarur:** 21 drafte me vërejtje; secila u kontrollua në dokument. 9 statuse ndryshuan (2.1.1, 4.1.11, 1.1.5, 5.2.3 → Pa të dhëna; 2.4.3, 3.3.4, 5.1.2, 5.5.1 → Pjesërisht; 4.4.1 → Realizuar); 1.4.3 → Pjesërisht nga leximi im i 3.1.1.3.
- **Kundërthënie burimesh:** KE 2026 (f. 85) thotë shkurt 2026 për strukturën e agjencisë së investimeve; rregullorja mban datën 14.1.2026. KE (f. 59) thotë se u miratuan të dy strukturat, raporti i Qeverisë thotë se e dyta ende po përfundohej.
- **Gabim i mundshëm yni, nuk u prek:** MINT 2.2.1 thotë «miratuar Ligji për inovacion» sipas KE 2026, por KE thotë se Kuvendi nuk e ka miratuar. Pret mesazhin e pronarit.
- **Kodi MINT 2.4.1:** rreshti i vjetër te `data/kodet-e-ndryshuara.json` u hoq, siç ishte shënuar më 24.12.
- **FMN/Eurostat/BQE:** ky bllok nuk ka shifra makroekonomike, prandaj nuk u përdorën.
- **Radha:** MMPHI (155), MPB (173); pastaj MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 383 rreshta.

## 25.12.2026 (78) — Ministria e Mjedisit, pjesa e parë (+91)
- **MMPHI, kodet 1.x dhe 2.x:** 91 aktivitete, gjithsej 1,282: Realizuar 30, Pa të dhëna 23, Vonuar 21, Pjesërisht 17. v240. Bashkë me 35 të vjetrat, karta numëron 126. Asnjë vlerësim ekzistues nuk u ndryshua. Pjesa e dytë (kodet 3.x dhe 4.x, 64 rreshta) mbetet.
- **Gjetje kryesore:** ligji për financimin e ujërave (10/L-021) është në Gazetën Zyrtare që nga 13.5.2026; ligji i ri për mjedisin, natyrën, zhurmën, planifikimin dhe shpronësimin ende mungojnë; Plani Hapësinor i Kosovës dhe Harta Zonale janë ende draft; OSBE: rreth 36,000 kërkesa për legalizim, më shumë se gjysma pa vendim.
- **Mësim:** mungesa nga programi i projektligjeve i tetorit 2026 nuk vërteton që ligji nuk ekziston: ai mund të jetë miratuar ndërkohë. Drafti ynë për 1.3.4 ishte «Vonuar» dhe do të ishte gabim. Para çdo «Vonuar» për ligj kontrollohet Gazeta Zyrtare 2026.
- **Rishikimi i pavarur:** 15 drafte për ndryshim, secili u kontrollua në dokument. Statuse të ndryshuara: 2.4.3, 1.3.3 dhe 1.3.4 → Realizuar; 2.3.6, 1.2.8 dhe 2.4.8 → Pjesërisht.
- **Burimet:** KE 2021–2026, AMMK 2024 dhe 2025, raporti gjashtëmujor 2023, strategjia për ujërat, raporti i strategjisë së mbeturinave, GLPS dhe EPIK, EC Ma Ndryshe, OSBE, ZKA 2025, AKK 2025, vendimet e mbledhjeve 208, 223, 3 dhe 7, LuxDev. 15 nga 17 dokumente të reja u arkivuan; dy dështuan (Komuniteti i Energjisë, mars 2025; drafti i planit të Sharrit).
- **«Pyete Kosovën»:** foljet «ndërtohet», «u ndërtua», «bëhet» nuk numërohen më si temë kur pyetja ka komunë; «Ku do të ndërtohet deponia e re e Prishtinës?» jepte rrugë. U shtua prova. Edhe «Çka ka bërë komuna e Pejës?» tani i nxjerr aktivitetet e komunës (emri i lakuar i komunës merrej si temë).
- **FMN/Eurostat/BQE:** pa shifra makroekonomike në këtë bllok.
- **Radha:** MMPHI pjesa e dytë (64), MPB (173); pastaj MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 292 rreshta.

## 26.12.2026 (79) — Rrugët, hekurudhat, aviacioni dhe siguria rrugore (+64); ligjet e vitit 2026
- **MMPHI, kodet 3.x dhe 4.x:** 64 aktivitete, gjithsej 1,346: Vonuar 24, Pa të dhëna 18, Realizuar 13, Pjesërisht 7, Pretendim i Qeverisë 1, Me mangësi 1. v241. Karta e ministrisë numëron 190 dhe është e plotë. Asnjë vlerësim ekzistues nuk u ndryshua.
- **Ligjet e vitit 2026 (Gazeta Zyrtare, lista e ligjeve):** dy tekste ekzistuese janë të vjetruara. MD 2.4.1: ligji 11/L-006 për Byronë e konfiskimit u botua më 16.11.2026 (teksti ynë thotë «pret votimin»). ZKM 4.2.1: ligji 08/L-287 për Këshillin e Sigurisë u botua më 10.12.2026. Presin mesazhin e pronarit. Të panjohur mbeten disa numra 10/L-002 deri 10/L-037; evidenca e Kuvendit nuk hapet (403) dhe nuk u anashkalua.
- **Gjetje kryesore:** Linja 10 Fushë Kosovë-Mitrovicë rreth 63% në fund të vitit 2025, përfundim i pritur maj 2027 (INFRAKOS); sinjalet dhe faza e tretë ende pa tender; pjesa 8 e autostradës Prishtinë-Gjilan, pjesa 1 e rrugës Prizren-Tetovë dhe pjesa 3 e Prishtinë-Podujevës të papërfunduara në mars 2026 (ZKA); 112 viktima në rrugë në vitin 2025.
- **Gabim yni i gjetur:** barometri i GLPS dhe EPIK, tabela «Kriteri 2» (f. 17-19), mat nëse plani e përmban obligimin, jo nëse u krye. Zbatimi është vetëm te «Kriteri 3» (f. 20-21). MMPHI 1.1.7, i publikuar më 25.12, e përdor gabimisht f. 19 (statusi «Pa të dhëna» nuk preket). Pret pronarin.
- **Rishikimi i pavarur:** 11 gabime dhe 9 dyshime, secila e kontrolluar në dokument. Statuse të ndryshuara: 3.4.22 dhe 3.1.10 → Pa të dhëna; 3.4.16 → Pjesërisht; 3.4.9 dhe 4.1.12 → Vonuar.
- **«Pyete Kosovën»:** «Rruga Deçan-Plavë» dhe «Rruga Prizren-Tetovë» jepnin vetëm rrugët e komunës; tani japin projektin e Qeverisë. U shtuan gjashtë prova.
- **Dokumente të reja:** 6 u arkivuan dhe u lexuan (Komuniteti i Transportit 2024, 2025, 2026 dhe komiteti i hekurudhave; INFRAKOS 2025; plani ITS). Dy të INFRAKOS-it dështuan (404). Në radhë: ZKA, auditimi i Linjës 10 (mars 2025).
- **FMN/Eurostat/BQE:** pa shifra makroekonomike në këtë bllok.
- **Radha:** MPB (173), pastaj MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 228 rreshta.

## 26.12.2026 (80) — Ministria e Punëve të Brendshme, pjesa e parë: policia, kufiri, migrimi (+86)
- **MPB, kodet 1.x:** 86 aktivitete, gjithsej 1,432: Realizuar 37, Pjesërisht 25, Pa të dhëna 15, Pretendim i Qeverisë 6, Vonuar 3. v242. Bashkë me 26 të vjetrat, karta e ministrisë numëron 112. Asnjë vlerësim ekzistues nuk u ndryshua. Pjesa e dytë (kodet 2.x, 3.x, 4.x, 92 rreshta) mbetet.
- **Kodet e cunguara te PDF-ja:** «1.3.1» në f. 32 është 1.3.2; pesë rreshtat «1.12.1» (f. 38-39) janë 1.12.10-1.12.14; «1.13.1» të tjerët janë 1.13.10-1.13.12.
- **Gjetje kryesore:** ligji për kufirin dhe ai për pensionimin e parakohshëm të policëve ende mungojnë (planifikuar për 31.12.2026 dhe 30.6.2027); €64 milionë të bllokuara kundrejt €566 mijë të konfiskuara në vitin 2025; 95 nga 161 vendet e departamentit të inteligjencës të plotësuara; njësia për identifikimin e të zhdukurve ishte ende projekt në nëntor 2024; Europol, SIENA dhe zyrtari në Hagë punojnë.
- **Rishikimi i pavarur:** 41 drafte me vërejtje, secila e kontrolluar në faqen e plotë. 10 statuse ndryshuan: 1.1.4, 1.1.13, 1.8.4, 1.12.11 → Realizuar (kjo e fundit pastaj Pretendim); 1.8.2, 1.5.1, 1.6.2 → Pjesërisht; 1.8.6 → Vonuar; 1.1.9, 1.5.3 → Pa të dhëna. Rregulli i datës 25.12 (76) u zbatua edhe këtu: kur vetëm raporti i vetë institucionit e thotë = «Pretendim i Qeverisë, pa verifikim» (6 aktivitete).
- **Gabim yni i shmangur:** drafti për pensionimin e policëve thoshte se ligji nuk është në programin e projektligjeve; ishte në faqen tjetër (f. 16). Mësim: programi lexohet i tëri, jo vetëm faqja e parë e ministrisë.
- **Të dhëna personale:** dokumenti i Agjendës së Reformave 5.3.1.1 (tetor 2026) përmban telefona dhe e-maila zyrtarësh; u hoq nga arkivi brenda pak minutash dhe faqja çon te burimi. Kontrollo dokumente të tilla para se t'i vësh në radhë. (Mbetet në historikun e Git-it.)
- **Burimet:** KE 2021-2026, raportet e Policisë 2021, 2023, 2025 dhe SOCTA 2025, profilet e migrimit 2021, 2018-2022, 2024, raporti i strategjisë për migrim (qershor 2022), Agjencia e Forenzikës 2024 dhe 2025, ZKA 2025, GLPS dhe EPIK, Avokati i Popullit 2024, ICMP 2025. U lexua edhe auditimi i ZKA-së për Linjën 10 (mars 2025): pajtohet me tekstet tona; afati i ri 2027, 27 ndryshime të kontratave, €30 milionë kosto shtesë.
- **«Pyete Kosovën»:** «A është Kosova anëtare e Interpolit?» nxirrte internetin dhe organizata të tjera; u ndreq. Tetë prova të reja.
- **FMN/Eurostat/BQE:** pa shifra makroekonomike në këtë bllok.
- **Radha:** MPB pjesa e dytë (92), pastaj MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 147 rreshta.

## 26.12.2026 (81) — Ministria e Punëve të Brendshme, pjesa e dytë: siguria, administrata publike, emergjencat, Inspektorati i Policisë (+92)
- **MPB, kodet 2.x, 3.x, 4.x:** 92 aktivitete, gjithsej 1,524: Realizuar 26, Pa të dhëna 20, Pjesërisht 18, Vonuar 17, Pretendim i Qeverisë 9, Me mangësi 2. v243. Karta e ministrisë numëron 204 dhe është e plotë. Asnjë vlerësim ekzistues nuk u ndryshua. Kode të cunguara në këtë pjesë nuk ka.
- **Gjetje kryesore:** në vitin 2024 ushtruesit e detyrës mbanin 72% të vendeve më të larta drejtuese; nga 2,980 vende të planifikuara u plotësuan 1,096; lista e infrastrukturës kritike u miratua më 16.12.2026, pesë vjet me vonesë; faqja e të dhënave të hapura për periudha të gjata nuk punonte (OGP 2026); vlerësimi i rrezikut nga fatkeqësitë nuk ishte përditësuar që nga 2016; brigada e mbrojtjes civile pret ligjin; dokumenti për vetingun në polici nuk doli në kohë.
- **Ligje të gjetura në Gazetën Zyrtare:** 08/L-274 (sigurimi privat, 12.8.2024), 10/L-024 (lëndët plasëse, 13.5.2026), 08/L-166 (tubimet publike), 08/L-063 (agjencitë, 5.9.2022), 08/L-262 (procedura administrative). Pa këtë kontroll dy do të dilnin gabimisht «Vonuar».
- **Rishikimi i pavarur:** 26 drafte me vërejtje, secila e kontrolluar në faqen e plotë. Statuse të ndryshuara: 2.2.2 → Pjesërisht; 2.2.4, 2.2.5, 4.1.1 → Vonuar. U ndreqën edhe faqet e cituara (KE 2026 f. 5, programi f. 15), 3.2.2 (72%), 3.13.4 (44 nga 81 ligje) dhe 4.2.1 (2 nga 9 rekomandime).
- **Pa u kontrolluar:** raportet vjetore të Inspektoratit Policor 2020-2025 nuk hapen me mjetet e seancës. Prandaj 4.4.1, 4.4.2 dhe 4.4.4 janë «Pretendim», 4.4.3 «Pa të dhëna». Nuk u vunë në radhë për robotin, sepse nuk dimë nëse kanë të dhëna personale.
- **«Pyete Kosovën»:** nëntë prova të reja; prova «presin radhën» kaloi nga MPB te MPJD, sepse MPB u plotësua.
- **FMN/Eurostat/BQE:** pa shifra makroekonomike në këtë bllok.
- **Radha:** MPJD 26, MAPL 18, MKRS 8, MMK 3. Mbeten 55 rreshta.

## 26.12.2026 (82) — Aktivitetet e fundit: MPJD, MAPL, MKRS, MMK dhe MSH (+57); lista e planit u plotësua
- **57 aktivitete, gjithsej 1,581:** MPJD 26 (tani 97), MAPL 19 (39), MKRS 8 (147), MMK 3 (12), MSH 1 (73). Pa të dhëna 14, Pjesërisht 14, Realizuar 11, Vonuar 11, Pretendim i Qeverisë 6, Me mangësi 1. v244. Asnjë vlerësim ekzistues nuk u ndryshua. Nga `data/plani-mungon.json` nuk mungon më asnjë rresht (46 të MZHR-së janë në faqe me kodin DZHR).
- **Kode të gabuara në vetë planin:** «123.3» (f. 67) është MAPL 1.2.3; në f. 48 kodi MSH 2.6.1 shtypet dy herë, i dyti është regjistruar si MSH 2.6.2; në f. 67 ka edhe një rresht pa kod («Programimi i programit Kosovë-Mali i Zi, IPA III»), që nuk u shtua sepse s'ka numër. MAPL 2.1.1 i vërtetë u shtua dhe rreshti i tij u hoq nga `data/kodet-e-ndryshuara.json`.
- **Gjetje kryesore:** projektligji për diplomatët doli nga Qeveria më 7.12.2026, pesë vjet me vonesë; ligjet për protokollin dhe për mërgatën janë shtyrë për 25.12.2027; projekti «Komunat për të rinjtë» përfundoi 195 nisma dhe trajnoi 3,188 të rinj (Banka Botërore), ndërsa projekti i dytë për ekonominë lokale nuk nisi; autoriteti i auditimit për fondet e BE-së ende mungon (KE 2026); programet IPA III me tre fqinjët nisën vonë (2024-2026).
- **Rishikimi i pavarur:** 20 drafte me vërejtje, secila e kontrolluar në burim. Statuse të ndryshuara: MAPL 1.2.2 → Vonuar; MPJD 3.3.4 → Pretendim; MPJD 3.4.6 → Pretendim. U ndreq edhe një shifër e keqkuptuar (922 pjesëmarrës nga grupe në vështirësi, jo vetëm nga tri komunitetet).
- **Botimet e KE 2026:** tekstet e reja citojnë botimin e parlament.gv.at; katër tekste ekzistuese (MPJD 3.4.2, MPJD 3.4.8, MKRS 3.5.1, MKRS 3.8.1) citojnë botimin e Komisionit, ku faqet dalin 3-4 më tutje. Për t'u njësuar me leje.
- **«Pyete Kosovën»:** tetë prova të reja; prova «presin radhën» e MPJD-së u kthye në numër të plotë.
- **Gabim yni i gjetur:** faqja «Pyete Kosovën» shkruante «nga rreth 1,550» aktivitete; numri ishte i vjetruar. U hoq dhe u shtua provë në `motor/test_motor.py`, që kontrollon edhe se nga plani nuk mungon asnjë rresht.
- **FMN/Eurostat/BQE:** pa shifra makroekonomike në këtë bllok.
- **Radha:** lista e planit 2021-2025 është e plotë. Vijojnë punët te `punet-e-hapura` (me Chrome) dhe mesazhet e pronarit.

## 26.12.2026 (83) — Shumat e planit: 1,581 karta kundrejt PDF-së
- **Pse:** kontrolli i kartave të MASHTI-t me «€0» tregoi një gabim më të gjerë. Tabela e planit u lexua sipas vijave (kodi, pesë vitet, totali) dhe u krahasua me çdo kartë.
- **U ndreqën 122 shuma:** 14 karta thoshin «€0» kur plani parasheh €1,500 deri €4,500 (ZKM 8, MPJD 5, MPB 1); 23 thoshin «€0» aty ku plani e ka qelizën bosh, tani «pa shumë» (MASHTI 21, MFPT 2.6.1, MMPHI 3.3.2); shuma të vogla ishin rrumbullakuar deri në dyfish (€5,000 si «€0.01 mln»); MMPHI 2.2.1 ishte €0.2 mln, plani ka €100,000; ZKM 3.3.3 ishte €0.02 mln, plani ka €10,000; ShKK 2.7.4 nuk kishte shumë, plani ka €4,404,648. Shumat nën një milion tani shkruhen të plota (€25,000, jo €0.03 mln).
- **Gjashtë shuma të fshehura u konfirmuan dhe u hapën:** ZKM 3.3.3, MPJD 2.4.1, MASHTI 1.11.4, MAPL 1.2.1, MAPL 3.2.1, MMPHI 2.2.1.
- **Totali i gabuar në vetë planin (5 rreshta):** ZKM 3.2.1, MPJD 1.4.1, MPJD 4.4.1, MM 2.2.1, MASHTI 2.1.1. Tregojmë shumën e viteve dhe e themi në kartë.
- **Rishikimi i pavarur:** 122 nga 122 shuma pa gabim. Gjeti titullin e pasaktë te ZKM 3.6.3 (pret pronarin).
- **Kontroll i përhershëm:** `data/buxheti-plani.json` dhe `test_shumat_e_kartave_perputhen_me_planin`. Asnjë vlerësim, status apo tekst realizimi nuk u ndryshua. v245.
- **Programi i projektligjeve:** ndryshimi i 25 nëntorit 2026 (vendimi 01/14) nuk prek tekstet tona. Afatet e reja për 33 tekstet që presin lejen u përgatitën te `punet-e-hapura`. E re: MPB 3.13.3 thotë «nuk ka pasur përparim», por Qeveria e miratoi projektligjin më 16.11.2026.
- **Chrome:** nuk ishte i lidhur; puna me shfletues mbetet te `punet-e-hapura`.
- **FMN/Eurostat/BQE:** pa shifra makroekonomike në këtë bllok.
- **Radha:** punët me Chrome, dëgjimet publike 2026, mesazhet e pronarit.

## 26.12.2026 (84) — Mbledhja 26, buxheti i ministrive, planet 2027, njoftimet e MBPZHR-së dhe ME-së
- **Vendimet e Qeverisë:** mbledhja 26 (24.12.2026) u lexua e tëra, bashkë me annekset e buxhetit si imazh, dhe hyri në faqe me nëntë pika. Testi i ri ndalon mospërputhjen mes `data/vendimet.json` dhe listës në faqe.
- **«Pyete Kosovën», buxheti i ministrisë:** më parë sillte shpenzimet e gjithë Qeverisë. Tani 16 ministritë dalin nga Ligji 10/L-001, Tabela 3.1 dhe 3.1.B (`data/ministrite-buxheti-2026.json`), me shirit sipas kategorive; totali i tabelës përputhet me ligjin. Shuma del edhe te karta e ministrisë. «Kosova B» nxjerr të parin aktivitetin e duhur.
- **Komunat:** planet e punës 2027 të Skenderajt (69 f.) dhe Hanit të Elezit (79 f.) u lexuan me OCR dhe shifrat u panë në imazh: 31 projekte të reja. Te Hani i Elezit €1,114,000 për Gorancë–Krivenik nuk tregohet, sepse nuk pajtohet me buxhetin e drejtorisë.
- **Roboti i njoftimeve:** MBPZHR dhe ME e mbyllën listën automatike më 23.12; shtuar rruga rezervë nga ballina (data merret nga vetë njoftimi) dhe testi. U provua live: të dyja lexohen sërish. Mbeten pa u lexuar MKRS (në rikonstruktim) dhe MPJD (refuzon herë pas here, provohet çdo ditë). Lajmet e para sollën burimin zyrtar për dy ligjet e energjisë (24.12.2026); prekin ME 1.1.3 dhe 1.1.17, pret pronarin.
- **Kontrolluar pa gjetje të re:** Anketa e Fuqisë Punëtore TM3 2026 nuk doli në kërkimin te ASK; PBB-ja TM3 është tashmë në faqe. FMN, Eurostat dhe BQE: roboti i lexoi sot, asnjë shifër e faqes nuk ndryshon në këtë bllok.
- **Pa ndryshuar:** asnjë vlerësim ekzistues. MPB 3.13.3 ka edhe një dëshmi të re (vendimi 05/26), pret pronarin.
- **Radha:** punët me Chrome (IPK, vendimet 2024-2026, 65 dokumente), planet 2027 të komunave të tjera, Anketa e Fuqisë Punëtore.
- **Lidhjet e burimeve:** faqet e reja të ministrive ndërruan adresat e dokumenteve. Ligji 08/L-190 dhe rregulloret 21, 32 dhe 34/2024 tani hapen nga Gazeta Zyrtare, plani i IPK-së nga adresa e re, raporti i energjisë nga faqja e ministrisë; shtatë lidhje të tjera presin Chrome (`punet-e-hapura`).

## 26.12.2026 (85) — Investimet e komunave dhe gjykatat, «Pyete Kosovën» me vite, dokumentet me emra banorësh
- **Investimet kapitale 2025:** u shtuan Dragash, Suharekë, Ferizaj, Malishevë, Istog dhe Mitrovicë e Veriut (16 komuna gjithsej). Te Malisheva raporti i kryetarit (f. 95) ka tabelën e vitit 2023; u përdor raporti financiar 2025.
- **Karta e re «Sa nga paratë e investimeve shkojnë për vendime gjykatash?»:** 17 komuna, kodi 34000 nga raportet e vetë komunave (2026 për 12, 2025 për 5). Shpjegimi vjen nga analiza e Institutit GAP (tetor 2025). Pjesa del edhe te profili i komunës dhe te «Pyete Kosovën».
- **Gabime tona, tashmë live, të ndrequra:** Vushtrri €4,3 mln → €2,84 mln (ishte shuma e të gjitha kategorive), Deçan €2,63 → €2,79 mln (mungonte fondi 21), Suharekë 781.512,31 → 781.173,01. Rishikuesi i pavarur kontrolloi 38 shifra në dokument; edhe Lipjani u ndreq para publikimit (€3,44 mln).
- **«Pyete Kosovën», gabim i rëndë i ndrequr:** çdo pyetje me «në vitin 2025» merrte përgjigje për komunën e Vitisë. Tani viti dallohet nga komuna dhe pyetjet me vit marrin shifrën e atij viti (inflacioni, papunësia, rritja, paga, borxhi, eksporti, importi, remitencat, banorët, largimet, buxheti i shtetit). Kërkimi në plan përputhet vetëm në fillim të fjalës («jetes» nuk është më «ndërmjetësues»). 32 prova të reja.
- **Buxheti i shtetit 2026:** €3.955.595.904 (qendra 3,02 mld, komunat 867,6 mln, interesi 63,2 mln), me provë që mbyllet.
- **Të dhëna personale:** roboti kishte ruajtur shtatë dokumente me emra banorësh, nënshkrime ose dëme shtëpish. U hoqën nga depoja dhe nga kërkimi (`data/arkivi-perjashtuar.json`); roboti tani i ndalon vetë. Historiku i git-it i mban ende versionet e vjetra.
- **Komunat:** tri kontrata të Suharekës (€1.789.162,45; €428.187; €10.945) dhe rialokimi i Mitrovicës së Jugut (€487.274,50) hynë te planet. 22 dokumente u lexuan, 26 mbeten.
- **FMN/Eurostat/BQE:** pa shifra të reja makroekonomike; seritë u lidhën me pyetjet, jo u ndryshuan.
- **Pa ndryshuar:** asnjë vlerësim i aktiviteteve të planit të Qeverisë.
- **Radha:** 26 dokumentet e palexuara, punët me Chrome, mesazhet e pronarit.

## 26.12.2026 (86) — Ligjet e vitit 2026, raportet e ministrive (me Chrome)
- **Karta e re «Ligjet e vitit 2026»** (te «Kush bën çfarë») dhe tri lloje pyetjesh te «Pyete Kosovën»: sa ligje, sa kredi, cilat ligje priten. 56 ligje në 20 numra të Gazetës Zyrtare: 18 për punët e vendit, 13 kredi, 8 marrëveshje me BE-në, 17 marrëveshje të tjera. Në vitin 2025: 2.
- **Gabim i shmangur:** «Lista e ligjeve në fuqi» jepte asnjë ligj për 2025 dhe 52 për 2026, sepse i lë jashtë ligjet ndryshuese. U lexua faqja e secilit numër; testi `test_ligjet_2026`.
- **Rishikimi i pavarur:** asnjë gabim te ligjet; pesë kredi/marrëveshje dhe pesë data u konfirmuan në dokumente të tjera. Gjeti se prova e re ishte pas bllokut të nisjes dhe nuk ekzekutohej; u ndreq dhe tani e ndalon një provë tjetër. Gazeta nuk i hapet rishikuesit, prandaj numërimi 56 dhe 2 mbështetet te leximi ynë i drejtpërdrejtë.
- **Vushtrri:** 9 dëgjime buxhetore në vitin 2025 (më parë «katër ose më shumë»), nga raporti i vetë komunës. Lipjani ka vetëm oraret, prandaj mbetet shifra e GAP-it.
- **Radha e arkivit:** 29 dokumente të reja nga ME, MPB, MSH, MAPL, MASHTI dhe Vushtrria, përveç 86 vendimeve të Qeverisë dhe dokumenteve të MZHR-së nga v249.
- **FMN/Eurostat/BQE:** pa shifra makroekonomike në këtë bllok.
- **Pa ndryshuar:** asnjë vlerësim i aktiviteteve të planit të Qeverisë. Gazeta e konfirmon botimin e ligjeve për MD 2.4.1 dhe ZKM 4.2.1; pret pronarin.
- **Radha:** leximi i vendimeve dhe i raporteve të ministrive sapo t'i ruajë roboti; 26 dokumentet e palexuara; mesazhet e pronarit.

## 26.12.2026 (87) — Vendimet e Qeverisë 2–10 dhe mbrojtja e të dhënave personale
- **Faqja thoshte gabim** se vendimet e mbledhjeve 2, 3, 5, 7, 8, 9 dhe 10 nuk gjenden. Dokumentet u gjetën me Chrome, u lexuan dhe hynë në faqe; mungon vetëm mbledhja 1. Mbledhja 11: gjashtë marrëveshje për ratifikim, jo pesë.
- **Rishikimi i pavarur (mbledhjet 3–10):** datat, shumat dhe numri i projektligjeve pa gabim; dy formulime të pasakta u ndreqën (rezervuari i Prizrenit, Korporata e Ruajtjes së Energjisë) dhe u shtuan nëntë vendime që mungonin.
- **«Pyete Kosovën»:** «Çfarë vendosi Qeveria në mbledhjen e fundit?» dhe sipas numrit të mbledhjes.
- **Të dhëna personale:** dy dokumente vendimesh (2/2026 dhe 265/2025) kishin emra me aktakuzë, datëlindje dhe të dhëna të një të vdekuri. U hoqën nga depoja (gjithsej 9). Roboti tani e lexon edhe përmbajtjen para se ta ruajë. Edhe këto dy mbeten në historikun e git-it: hyjnë te «Pastro historikun».
- **FMN/Eurostat/BQE:** pa shifra makroekonomike.
- **Pa ndryshuar:** asnjë vlerësim i aktiviteteve të planit.
- **Radha:** raportet 2023–2025 të Ministrisë së Ekonomisë, MSH-së, MAPL-së dhe performanca e MPB-së; vendimet 2024–2025 kundrejt punëve «për t'u konfirmuar».

## 31.12.2026 (88) — Rahoveci me vitin e plotë 2026, punësimi te «Pyete Kosovën»
- **Rahovec:** komuna e parë me vitin e plotë 2026: 21,751,087.47 € të shpenzuara (92.86% e buxhetit final), 5,265,409 € investime; 4,799,633.54 € shkuan për kontratën kolektive në arsim me përmbarim. Tabela u kontrollua në imazh (f. 16–17) dhe mblidhet saktë. Shuma gjyqësore nuk hyn te karta e investimeve, sepse raporti nuk e ndan sa u mor nga investimet.
- **Punësimi:** faqja thoshte se viti 2024 është i fundit i publikuar nga ASK; u korrigjua. Shifrat 2025 nuk hynë, sepse dokumenti origjinal nuk u hap (hollësitë te punet-e-hapura.md). «Pyete Kosovën» përgjigjet tani për të punësuarit, gratë dhe joaktivët, me vitin 2024 nga ASK.
- **FMN/Eurostat/BQE:** pa shifra të reja në këtë bllok.
- **Pa ndryshuar:** asnjë vlerësim.

## 31.12.2026 (89) — Anketa e Fuqisë Punëtore 2025 dhe TM3 2026
- **Nga dokumentet zyrtare të ASK-së (f. 10–11, të lexuara në Chrome):** 2025: punësimi 44.6%, papunësia 10.9%, joaktivë 537,176 (50.0%; gratë 67.8%). TM3 2026: 45.2%, 10.9%, 523,030 (49.3%; gratë 66.4%). U përditësuan ekonomia, dy tabelat e kryefaqes, seritë dhe «Pyete Kosovën» (100 pika).
- **Paralajmërimi i ASK-së:** për 2025 ndryshuan mostra dhe pyetësori; dallimi me 2024 mund të jetë metodë. Prandaj viti 2025 nuk hyn te krahasimi i qeverive dhe kudo tregohet shënimi.
- **FMN/Eurostat/BQE:** nuk u kontrolluan për punësimin në këtë bllok; të bëhet në leximin e radhës.
- **Pa ndryshuar:** statuset e zotimeve; dy zotimet e punësimit presin pronarin.

## 31.12.2026 (90) — Kontrolli i dyfishimeve
- **Pa dyfishime:** radha e arkivit (1090 adresa), 1581 aktivitetet e planit dhe vlerësimet e tyre, vëzhgimet statistikore, 21 fjalët publike, propozimet e partive.
- **U pastrua (v255):** një pyetje prove e përsëritur, një listë e vjetër sektorësh që nuk përdorej, një emër variabli i përdorur dy herë.
- **Mbeten me qëllim:** 11 skedarë të njëjtë të ruajtur nga dy adresa (40,4 MB); dy rreshta që përsëriten te PKZH 2025–2027 (7.2.4 dhe 7.5.1), sepse përsëriten në vetë planin: te 7.5.1 u pa në dokument, te 7.2.4 rreshtat vijnë pas dy ligjeve të ndryshme.
- **Pa ndryshuar:** asnjë vlerësim, asnjë shifër.

## 31.12.2026 (91) — Punësimi sipas komunave (regjistrimi 2024)
- **Burimi:** ASK, «Të dhënat e tregut të punës sipas komunave», 331 faqe, 19.3.2026 (d2a3424d), tabelat 2 dhe 3, lexuar në Chrome. ed657210 ishte vetëm njoftimi me 3 faqe. Të 15 kolonat e 38 komunave mblidhen saktësisht në totalin e Kosovës; testi `test_punesimi_sipas_komunave_mbyllet`.
- **Në faqe (v256):** te profili i komunës (100 pika, gra/burra, vendi), karta «Ku ka punë pjesa më e madhe e banorëve?» dhe pyetjet «Sa njerëz punojnë në …?», «Cila komunë ka më shumë papunësi?». Më parë pyetja për një komunë merrte shifrën e gjithë Kosovës.
- **Rishikimi i pavarur:** 38 komuna × 2 tabela pa asnjë dallim; u ndreqën para publikimit rrumbullakimi i dyfishtë, pyetjet për burrat, joaktivët, vitet pa të dhëna, «Gllogoc» dhe ndarësi i mijësheve (11 prova të reja). Mbetet: `toLocaleString("sq")` në pjesët e tjera të faqes del «39,072» në shfletues që s’e mbështesin shqipen.
- **Kujdes:** regjistrimi dhe anketa matin ndryshe (ASK e quan regjistrimin burim plotësues); katër komunat e veriut nuk renditen.
- **Arkivi:** serverët e GitHub-it nuk arrijnë te askapi.rks-gov.net (ConnectTimeout): 8 dokumentet e ASK-së nuk u ruajtën. Mbeten në radhë; nëse dështojnë prapë, pronari mund t'i shkarkojë dhe ngarkojë.
- **Radha:** profilet e 38 komunave (ASK, 2.7.2026, disa të korrigjuara më 21.12.2026), Atlasi (28.12), Profili gjinor (30.12), qasja në teknologji sipas komunave (18.2), kushtet e jetesës sipas komunave (10.2).
- **FMN/Eurostat/BQE:** nuk kanë të dhëna sipas komunave.
- **Pa ndryshuar:** asnjë vlerësim; dy zotimet e punësimit presin pronarin.

## 31.12.2026 (92) — Uji, kanalizimi, ngrohja dhe nga çka jetojnë banorët, sipas komunave
- **Burimet (ASK, regjistrimi 2024, lexuar në Chrome):** «Banesat dhe ndërtesat sipas komunave» (7ad0666b, Tab. 1.3–1.5) dhe «Kushtet dhe organizimi i jetesës sipas komunave» (9e75ceaf, Tab. 1). 38 komuna; çdo rresht dhe çdo kolonë mbyllet me totalin e Kosovës (`test_jetesa_sipas_komunave_mbyllet`).
- **Në faqe (v257):** blloku «Si jetojnë banorët» te profili, karta me katër butona (uji, kanalizimi, druri, paratë nga jashtë) dhe pyetjet; te uji dhe kanalizimi dalin edhe projektet e komunës që ndjekim.
- **Rishikimi i pavarur:** 0 dallime te të dhënat; u ndreqën para publikimit pyetjet për rrymën, qymyrin, peletin, gropat septike dhe cilësinë e ujit, etiketa («brenda banesës») dhe shënimet për Mamushën, Graçanicën dhe Termokosin (24 prova të reja).
- **Fjali e pasaktë e ndrequr:** faqja thoshte se uji dhe kanalizimi sipas komunës gjenden vetëm si mesatare kombëtare.
- **Provat:** fusha e re `te_gjitha` te `pyete_pritjet.json` kërkon çdo fjalë të pritur; «ka» kërkon vetëm njërën.
- **FMN/Eurostat/BQE:** nuk kanë të dhëna sipas komunave.
- **Pa ndryshuar:** asnjë vlerësim.
- **Lexuar pa vlerë për faqen:** «Plani i punës 2027» dhe «Raporti vjetor 2026» i Rahovecit janë vetëm për bujqësinë; «Realizimi i planit» është raporti i prokurimit (50 aktivitete, 33 kontrata, 4,744,607.37 €).
- **Radha:** qasja në teknologji sipas komunave (ASK, 18.2.2026), profilet e komunave, «Migrimi Kosovar 2024» (2.12.2026), «Parashikimi i popullsisë 2025–2060» (2.7.2026).

## 31.12.2026 (93) — «Çfarë thotë Qeveria, çfarë thonë burimet»
- **Burimi:** katër dokumentet «Të arriturat kryesore» (Kurti 1–4), të ruajtura në arkiv. 14 pohime u krahasuan me ASK-në, BQK-në dhe Komisionin Evropian: 7 përputhen, 5 duhen sqaruar, 2 pa burim të pavarur. Rishikimi i pavarur ndaloi tri gjykime të padrejta para publikimit (eksporti: 1 me 6,6 del për vitin 2026; ligjet e energjisë: vetë dokumenti thotë «projektligjet»; ekonomia: baza ishte viti 2019). Hollësitë dhe çfarë mbeti jashtë: `data/kontrolli-te-arriturat-2026-12-16.md`.
- **Në faqe (v258):** skedë e re te Regjistri i zotimeve, kërkimi dhe «Pyete Kosovën» («A janë të vërteta të arriturat e Qeverisë?»). `bilanci.html` mbetet për shifrat para dhe pas mandatit.
- **FMN/Eurostat/BQE:** FMN-ja u përdor për borxhin (17,5%); pa shifra të reja.
- **Pa ndryshuar:** asnjë status aktiviteti ose zotimi.
- **Radha:** Raporti i KE-së për Kosovën 2025 dhe tabela e buxhetit 2027 në arkiv.

## 1.1.2027 (101) — Viti 2027 (v267) dhe pikat e hapura të sigurisë

- **Siguria:** ngarkimi i arkivit me dëshminë OIDC punoi (373 skedarë, 0 gabime). `njoftimet` (versioni 2 në Supabase, njësoj me depon): pajisjet me çelës të pavlefshëm fshihen vetë; lista lexohet sipas id-së, sepse me `offset` fshirjet gjatë dërgimit kapërcenin pajisje.
- **Viti 2027:** komunat dhe «Pyete Kosovën» tregojnë së pari buxhetin 2027 (`kbY`, `kbV`), me krahasim me 2026; kutia «Çfarë dimë për vitin 2027»; përgjigje për parashikimet e FMN-së (`data/parashikimi-2027.json`; testi njofton kur FMN-ja i ndryshon).
- **Mbetet:** buxheti 2027 sipas ministrive (Kuvendi kërkon verifikim robotësh; prit Gazetën Zyrtare); ministritë tregojnë ende 2026. CAPTCHA. Radha në Chrome (kompjuteri nuk u lidh): Atlasi, TIK në ndërmarrje, mirëqenia sociale nëntor 2026, pjesa e mbetur e «Gratë dhe burrat».

## 1.1.2027 (100) — Forcimi i sigurisë (v265), me urdhër të pronarit «Rregulloje sigurinë»

- **Shkaku:** pronari mori vërejtje nga ekspertë të sigurisë (teksti ende nuk është dorëzuar).
- **Baza (`supabase/siguria-2027.sql`):** fjalëkalimi i administratorit vetëm si bcrypt; fjalëkalimi i saktë nuk bllokohet më nga provat e gabuara të të tjerëve; kufi i veçantë për statistikat, kërkimet, raportet e gabimeve dhe njoftimet; publikut iu hoqën lejet e panevojshme te tabelat.
- **Funksionet:** `arkivo` u mbyll (410); `arkivi-ngarko` pranon vetëm workflow-n `arkivo.yml` nga `main` (token OIDC i GitHub-it, pa sekret të ruajtur).
- **Faqja:** CSP me vula SHA-256 (`motor/csp.py`, thirret nga `ndertimi.py`), pa `unsafe-inline` për skriptet; faqja nuk shfaqet brenda një faqeje tjetër. Pas çdo ndryshimi në HTML ekzekutohet `python3 motor/ndertimi.py`, përndryshe skripti bllokohet. Mos përdor `onclick="…"` në HTML.
- **GitHub:** veprimet e workflow-ve të fiksuara me SHA. Testi i ri `motor/test_siguria.py` është pjesë e portës.
- **Rishikimi i pavarur (v266), asgjë kritike, pa XSS; u rregulluan:** lidhja e hyrjes e pakërkuar (login CSRF), pastrimi i pajisjes pas daljes, memoria e aplikacionit fqinj, kufiri i provave të fjalëkalimit (600/min) dhe i regjistrimeve për njoftime (60/min), njoftimet e rreme në GitHub, vetëmiratimi i drafteve të AI-së, `</script` te të dhënat.
- **Mbetet hapur:** CAPTCHA për kodin me email, raportet e gabimeve dhe «Pyete Kosovën» me AI; rishikimi i funksioneve të pagesës brenda Supabase nga një i tretë.
- **Mbetet te pronari:** hyrja me dy hapa (GitHub, Supabase, emaili), domeni i veçantë (github.io ndahet me «Hap pas Hapi»; pa domen nuk vihen as titujt HTTP), mbrojtja e degës `main` nga fshirja dhe push-i i detyruar, ndryshimi i fjalëkalimit të panelit (i vjetri qëndroi i pakoduar deri sot), «Pastro historikun».
- **Mbetet si kufizim:** stilet kanë ende `unsafe-inline`; kufijtë janë për krejt faqen, jo për secilin vizitor (që të mos mblidhen IP).

## 31.12.2026 (99) — Lindjet, vdekjet, dhuna në familje, gratë në shtet, interneti (v264)

- **Burimet (lexuar në Chrome):** ASK «Gratë dhe burrat 2024–2025» (29.12.2026; f. 5–18, 21–22, 39–41, 48–55 nga 57) dhe anketat TIK 2026, 2025 e 2024 (të plota vetëm 2026). Të gjitha në radhën e arkivit; serveri i ASK-së nuk i përgjigjet robotit.
- **Në faqe:** tri seri të reja te «Ndër vite» (lindjet, vdekjet 2011–2025, rastet e dhunës në familje 2019–2025), kutitë «Dhuna në familje» dhe «Interneti dhe inteligjenca artificiale», rreshtat «Kush vendos» dhe «Kush punon në shtet», numrat e ndihmës 192 dhe 0800 11112.
- **Gabime të burimit që nuk u morën:** ASK shtyp përqindje të gabuara te gjyqtarët (60% dhe 60% në 2025; del 37,6%), totalin e nëpunësve civilë 2025 (përsërit 2024), viktimat e dhunës 2018–2019 (Tab. 2 dhe Tab. 3 nuk përputhen; Strategjia jep 1.978 viktima për 2019). Rastet u morën nga raportet vjetore të Policisë.
- **Lindjet:** para 2011 dhe në 2013 nuk krahasohen (Vjetari 2025, f. 52).
- **Inteligjenca artificiale:** qëllimi dhe mosha (Fig. 5.2, 5.3) nuk përdoren; te Fig. 5.3 moshat mblidhen në 100, pra ASK i lexon gabim si përdorim.
- **Rishikimi i pavarur** (143 pyetje) gjeti që «Pyete Kosovën» jepte totalin edhe për pyetje më specifike (p.sh. «Sa gra vdesin nga dhuna?»). Tani `vetemKeto()` lejon përgjigje vetëm kur pyetja nuk ka fjalë jashtë temës; përdore edhe për përgjigjet e ardhshme.
- **Buxheti 2027 sipas ministrive:** faqja e Kuvendit kërkoi verifikim «a jeni robot» edhe në Chrome; nuk u anashkalua. Pritet Gazeta Zyrtare, ose pronari ta ruajë tabelën vetë.
- **Radha:** Atlasi (28.12), TIK në ndërmarrje 2025 (30.12), mirëqenia sociale nëntor 2026, faqet e mbetura të «Gratë dhe burrat» (arsimi f. 25–31, mbrojtja sociale f. 34–37).

## 31.12.2026 (98) — Sa banorë do të ketë Kosova deri në 2060? (v263)

- **ASK, Parashikimi i popullsisë 2025–2060** (2.7.2026): `data/parashikimi-popullsise.json`: 1,59 mln (2025) → 1,01 mln (2060, varianti i mesëm); fëmijët 338 → 116 mijë, 65+ 188 → 313 mijë. Shënohet qartë se është parashikim, me tri variantet.

## 31.12.2026 (97) — Kosovarët jashtë, gratë dhe burrat, të zhvendosurit nga lufta (v262)

- **«Migrimi Kosovar 2024»** (ASK, 2.12.2026): `data/migrimi-2024.json`: 526.988 të regjistruar jashtë, sipas shtetit, arsyes, periudhës dhe 38 komunave; lëvizjet mes komunave. Të gjitha shumat dalin saktësisht. ASK thotë se numri i vërtetë është pothuajse dyfish (f. 29).
- **Dy burime të ASK-së për largimet në vit:** vlerësimi vjetor (42.728 në 2021 … 29.656 në 2025) dhe regjistrimi (më pak). Në faqe përdoret vetëm vlerësimi vjetor.
- **«Profili gjinor»** (30.12.2026): `data/gjinia-2024.json`. **Të zhvendosurit nga lufta** (31.12.2026): seri 2008–2025 (IDMC).
- **Rishikimi i pavarur** kapi para publikimit: funksioni i ri `drawMig` mbishkruante të vjetrin dhe prishte skedën «Migrimi» (tani ka test kundër emrave të dyfishtë), dhe pyetje që kapeshin gabim.
- **Popullsia 2024:** 1.602.515 përfshin edhe 16.949 banorë të katër komunave të veriut (i gjithë dallimi me 1.585.566 është atje; i verifikuar me tabelat e komunave). Rënia −8,9% krahason bazat pa veriun (1.739.825 → 1.585.566), pra është e saktë. Shpjegimi i parë i botuar në v262 («banesa të zakonshme») ishte i gabuar dhe u ndreq në v263.
- **Radha në Chrome:** «Gratë dhe burrat 2024–2025» (6a638822), «Parashikimi i popullsisë 2025–2060», «TIK 2026», Atlasi, buxheti 2027.

## 31.12.2026 (96) — A i përballojnë familjet shpenzimet? Interneti dhe pajisjet sipas komunave (v261)

- **SILC 2025** (ASK, 30.12.2026) dhe shtatë anketat 2018–2024 u lexuan në Chrome: `data/jetesa-silc.json`. Tregues i ri në kryefaqe «Shpenzim i papritur €200» (46,6%), dy grafikë ndër vite (mishi, ngrohja), «Pyete Kosovën». **Kujdes:** deri në 2022 pyetja ishte për €100, nga 2023 për €200; nuk krahasohen. Në 2019 pushimi dhe mishi janë të dyja 32,0% / 68,0% edhe në faqet e brendshme (f. 16–17), pra kështu i ka botuar ASK.
- **Teknologjia sipas komunave** (ASK, 18.2.2026): `data/komunat-teknologjia-2024.json`; 38 komunat japin saktësisht totalin në çdo kolonë. Te kartela e komunës dhe te renditja «Si jetojnë banorët».
- **Pohimi «14 fusha u ngritën një shkallë»** (Kurti 2, f. 53) u kontrollua me raportet e KE-së 2021 dhe 2025 → «Përputhet» (13 nga lista + gjykatat; korrupsioni i njëjtë; 1 ra).
- **Dokumentet e ASK-së** janë në radhën e arkivit, por serveri i ASK-së nuk u përgjigjet serverëve të GitHub-it.
- **Rishikimi i pavarur:** 190 vlerat e komunave dhe të gjitha vlerat SILC përputhen me pamjet e dokumenteve; u ndreq rreshti i pagesave (21% me vështirësi + 35% me disa vështirësi) dhe 8 pyetje që kapeshin gabim. **Për t’u shqyrtuar:** «asnjë fushë nuk shënoi regres» (Kurti 2, f. 53); «Sa kushton interneti/mishi?» dhe «Sa vetura importohen?» marrin përgjigje të dobëta.
- **Të reja te ASK për radhën tjetër:** «Zhvendosja e popullsisë si pasojë e luftës» (31.12.2026), «Profili gjinor» (30.12), «Gratë dhe burrat 2024–2025» (29.12), «TIK 2026» (23.10), «Migrimi Kosovar 2024», «Parashikimi i popullsisë 2025–2060».

## 31.12.2026 (95) — Raporti i BE-së: të gjitha 38 fushat, 2024–2026 (v260)

- **Gjetja:** «Rruga drejt BE-së» mbulonte 7 fusha dhe thoshte 0 me progres të mirë; raporti 2026 ka 38 fusha me notë progresi: 1 e mirë (lëvizja e kapitalit), 9 disi, 17 e kufizuar, 11 pa progres. Fusha me progres: 36 (2024), 35 (2025), 27 (2026). Kapitulli 31 nuk ka notë progresi.
- **Të dhënat:** `data/be-fushat.json`, nga raportet në arkiv. Rishikimi i pavarur: 228 nga 228 vlera të sakta.
- **Pohimi i Qeverisë «35 nga 38»** u vërtetua për raportin 2025 (dokumenti e thotë vetë vitin, f. 53) → «Përputhet». Shënimi i mëparshëm se raporti 2025 mungon në arkiv ishte i gabuar.
- **Faqja:** moduli «Integrimi evropian», karta në kryefaqe, «Pyete Kosovën» (15+ raste). Ngjyra e treguesit nuk u ndryshua. Data e raportit u ndreq: 4 nëntor 2026 (jo 5).
- **Në radhë te roboti:** versioni shqip i raportit 2025 (EEAS), për termat zyrtarë.
- **Pa kontrolluar:** pohimi «14 fusha u ngritën një shkallë» (kërkon raportet 2021–2023, që janë në arkiv).

## 31.12.2026 (94) — Tregues më vete: «As punojnë, as kërkojnë punë»
- **Kërkesa e pronarit:** gjysma e njerëzve në moshë pune që nuk numërohen te papunësia të jenë tregues më vete.
- **Burimet (lexuar në Chrome):** tabela vjetore e ASK-së 2012–2024 (tab1b.px), raporti 2025, TM3 2026 (49,3%; gra 66,4; burra 32,2) dhe arsyet nga regjistrimi 2024 (Tab. 20; nëntë arsye mblidhen saktësisht në 548.896).
- **Në faqe (v259):** treguesi i 11-të në kryefaqe me 100 pika, arsyet dhe grafiku 2012–2025; seria te «Ndër vite»; pyetjet «Pse nuk punojnë gratë?», «Sa ishte joaktiviteti në 2017?».
- **Kontrolli i FMN/Eurostat/BQE:** nuk u gjet seri e joaktivitetit për Kosovën në arkivin tonë; Eurostati nuk u kontrollua drejtpërdrejt.
- **Pa ndryshuar:** asnjë vlerësim. Treguesi është pa synim, vetëm për orientim.
- **Rishikimi i pavarur (para publikimit)** gjeti: «Pse nuk punon rryma/mjekët?» merrte përgjigje për tregun e punës; të rinjtë merrnin shifrën e të gjithëve; burrat shifrën e përgjithshme. U ndreqën: vetëm fjalët për njerëzit në përgjithësi hapin përgjigjen, u shtua mosha 15–24 (Tab. 20: 165.364, prej tyre 68% nxënës e studentë), burra/gra veç, 13 raste të reja te `pyete_pritjet.json`. Te karta u shtua «të tjera» dhe fjalia se arsyet janë nga regjistrimi 2024.
- **E pakonfirmuar në PDF të arkivuar:** 2025 dhe korrik–shtator 2026 (u lexuan në Chrome; ASK nuk u përgjigjet serverëve të GitHub-it). Vitet 2022–2024 u kontrolluan në raportet e arkivuara.
- **Mbetet (pret pronarin):** teksti «Të dhënat e 2025 nuk janë publikuar ende nga ASK» te dy zotimet e punësimit është i vjetëruar → «Përditëso dy zotimet e punësimit».

## 1.1.2027 (102) — «Pyete Kosovën»: 78 pyetje të përditshme (v268)
- U provuan 78 pyetje siç i bën qytetari; rreth gjysma sillnin aktivitete pa lidhje. Tani kanë përgjigje të shkurtër me burim ose thonë hapur që shifrën nuk e kemi: aksidentet, vrasjet, turistët, shkollat, studentët, mjekët, pritja në spital, pagat e mjekëve, pensioni, shtesat, lehonia, sigurimi shëndetësor, BE/NATO, njohjet, treni, tatimet, tregtia, investimet sipas shteteve, pyjet, subvencionet, çmimet e shportës (ASK 2024), zgjedhjet, borxhi për banor, krahasimi i komunave, premtimet.
- Burimi i vetëm: `motor/pyetje_faktet.py` → `data/pyetje-faktet.json` (blloku FKT). Funksionet `fktAns`, `krhAns`. Përgjigjja jepet vetëm kur pyetja nuk ka fjalë jashtë temës (`vetemKeto`).
- Rishikim i pavarur: gjeti 2 gabime (humbjet e ujit ishin te «Bifurkacioni», jo Mitrovica; infermierët) dhe 4 të dhëna më të mira në arkiv; u ndreqën para publikimit.
- Nuk u përdor: humbja e ujit 63% (2024, ARRU), sepse del vetëm në draftin e pamiratuar të rishikimit të SKZH-së. Të gjendet raporti i ARRU-së.
- Mbetet: paga e mësuesit dhe e zyrtarëve, numri i veturave (MPB), tarifat e kopshteve; rezultati i KQZ-së për 7.6.2026 të arkivohet me lidhje; shpërndarja e ulëseve vjen nga të dhënat e mëparshme të faqes.
- Asnjë status aktiviteti ose mënyrë numërimi nuk u ndryshua.

## 1.1.2027 (103) — «Pyete Kosovën», raundi i dytë (v269)
- 52 pyetje të tjera të përditshme. 23 përgjigje të reja: martesat, shkurorëzimet, aeroporti, autoudhët, bizneset, shpenzimet për shëndetësi/arsim/mbrojtje, ku shkojnë taksat, importi i rrymës, ndihma sociale, gratë deputete, vizat, paga e 13-të, ajri, gjyqtarët, sa veta paguan shteti etj.
- Rishikimi i pavarur gjeti 2 gabime (paga e 13-të: mbledhja 12, jo 13, dhe u pagua në mars 2026; rryma: rrjedhat fizike ishin marrë si blerje) dhe shifra më të reja (ndihma sociale tetor 2026: 14.444 familje; 85.983 në listën e pagave, ZKA). U ndreqën para publikimit.
- Në radhën e robotit: ARRU 2024 (humbja e ujit: 61% në 2023, 63% në 2024, f. 17–18), ASK Transporti 2024 (411.372 vetura), Ligji 08/L-196 dhe 08/L-332. Hyjnë në përgjigje vetëm pasi kopja të lexohet në arkiv. Paga = (koeficienti + 1) × €110 (Ligji i buxhetit 2026, nenet 30–31); metoda përputhet me pagat e mjekëve dhe infermierëve që jep Qeveria.
- KQZ: ulëset e 7.6.2026 (53/22/18/7) u konfirmuan te resultsparliamentary2026.kqz-ks.org.
- Pret pronarin: te vendimet e Qeverisë, fjalia për pagën e 13-të thotë «Nuk kemi ende dëshmi se është paguar»; tani ka dëshmi (mars 2026). Mesazhi: «Përditëso fjalinë për pagën e 13-të».
- Nuk u gjet: numri i lëndëve që presin (KGJK ka vetëm platformë dinamike; raporti i fundit i gjetur është i vitit 2023), shkalla e varfërisë, udhëtarët e vitit 2025 në dokument të ASK-së.

## 1.1.2027 (104) — Uji, veturat dhe pagat publike (v270)
- Nga dokumentet e arkivuara sot: humbja e ujit 63% (ARRU 2024, f. 17–19), 411.372 vetura (ASK 2024, tab. 3), pagat bazë sipas Ligjit 08/L-196 (shtojcat 1, 4, 5, 8, 9) dhe Ligjit të buxhetit 2026 (nenet 30–31): (koeficienti + 1) × €110, bruto.
- Mospërputhje: «Të arriturat» e Qeverisë shkruajnë €990 për mjekun e përgjithshëm; ligji (koeficienti 7,4) jep €924. Përgjigjja i tregon të dyja.
- Kuvendi refuzon robotin (HTTP 403) për Ligjin 08/L-332; rritja prej 1 njësie u lexua te neni 31 i Ligjit të buxhetit 2026. Për 2027 koeficienti pret botimin e ligjit në Gazetën Zyrtare.

## 1.1.2027 (105) — Pamja e thjeshtë (v271) u provua dhe u kthye (v272)
- Pronari solli kritikën se faqja ka shumë informacione. U publikua një faqe e parë e re (v271, commit bb73301); më 18:08 pronari kërkoi: «Ktheje gjendjen e ekranit si ka qene». U kthye pamja e v270.
- Mos e riktheni pamjen e v271 pa mesazh të ri të pronarit. Koment i tij për kartën «Rruga drejt BE-së»: «E komplikuar per qytetarin laik» — ende pa zgjidhje të miratuar.

## 1.1.2027 (106) — Kartat «Kosova sot» me fjalë të thjeshta (v273)
- Pronari: «Dhe nga aty fillojme me permiresimet», pastaj «Vazhdo» pas fotos me propozimin për kartën e BE-së. Pamja e faqes mbetet ajo e mëparshmja; ndryshojnë vetëm 12 kartat.
- Çdo kartë: pyetje, përgjigje e shkurtër, një fjali, një figurë. Teksti i plotë, grafiku ndër vite dhe burimet hapen te «Hollësitë dhe burimi». Shifrat, ngjyrat dhe numërimi i statuseve nuk ndryshuan; «Ngadalë» (BE) shënohet si përmbledhja jonë.
- Test i ri në portë: `motor/test_kartat.py` (fjalët, burimet, pajtimi i shifrës së thjeshtë me të plotën). Kur ndryshohet një shifër te `B` në `drawBoard`, ndryshohet edhe te `THJ`.
- Mënyra e punës për pamjen: një hap në herë; ndryshimet e mëdha i tregohen pronarit me foto para publikimit.
- v274: shiriti i kartave «X nga 100» tregon X (më parë tregonte afërsinë me synimin: 45 nga 100 dukej pothuajse plot). Rasti është te testi.

## 1.1.2027 (107) — Plani dhe Bilanci u bashkuan në një faqe (v275)
- Pronari, me foto: «Më duken si të njëjta… duhet ose të integrohen bashkë, t'i përdorim të dhënat e njërës për ta plotësuar tjetrën». Propozimi iu tregua me foto; ai shkroi «Vazhdo».
- Një hyrje: «Çfarë premtoi, çfarë bëri? 2021–2026». Rendi: 37%, çfarë mbeti, çfarë ndryshoi (6 kryesore + 29 me prekje), ministritë, hollësitë. Te secila ministri: «Çfarë ndryshoi në këtë fushë». 37% dhe statuset nuk u prekën.
- Burimi i vërtetë: `motor/ndryshimet_qeverise.py` → `data/ndryshimet-qeverise.json` (blloku NDQ). `bilanci.html` dhe `arritjet.html` (kopja e tretë, pa lidhje nga menyja) tani çojnë te faqja e bashkuar. Testi: `motor/test_qeveria.py` (në portë).
- Rishikimi i pavarur i 35 shifrave para publikimit ndreqi: eksportin (€7,5 për €1, jo 7,4; nga 2021 u përkeqësua), hektarët (baza 2020, +34% e jo +97%), grantin e komunave dhe buxhetin e Policisë (nga ligjet e buxhetit), burimet për borxhin, IHD-në, e-Kosovën, lehonat. «1 me 7,4» u ndreq në «1 me 7,5» edhe te pohimet e Qeverisë.
- Liria e mediave: RSF 78 (2021), 61 (2022, metodë e re), 99 (2025), 84 (2026). Transparency: 104 (2020), 76 nga 182 (2025).
- E pazgjidhur: pensioni bazë €150 sipas Qeverisë, kurse te ASK (tetor 2026) mesatarja del €159; Zatriqi 70 MW pa burim të pavarur; PDF-ja e Anketës së Fuqisë Punëtore 2025 mungon në arkiv. «7 + 2 + 16 = 25» përballë «7 nga 26» (një objektiv pa emër) pret vendimin e pronarit, sepse prek numërimin.

## 1.1.2027 (108) — Faqja «Komunat» e thjeshtuar (v276)
- Propozimi iu tregua pronarit me foto; ai shkroi «Vazhdo». Nga rreth 23 ekrane në 5: «Gjej komunën tënde» (kërkim + 38 emra), «Krahaso komunat» (nëntë pyetje që hapen me prekje). Asnjë e dhënë nuk u hoq dhe asnjë shifër nuk ndryshoi.
- U ndreq: «Parteš» dhe «Skenderaj» te `data/komunat-dokumentet.json` nuk hapnin komunën (tani «Partesh», «Skënderaj»); «Shtërpca» → «Shtërpcë» te transparenca. Rastet janë te `motor/test_prekjet.py`.
- Hapi tjetër i propozuar: «Ndër vite» (rreth 23 ekrane), me foto para publikimit.

## 1.1.2027 (109) — «Ndër vite» e thjeshtuar, «Për hulumtues» dhe roja e të dhënave (v277)
- Pronari: «Ne nuk duam të largojmë të dhëna… duhet një ndarje» dhe «Nuk duhet të na humbin të dhënat». Kontrolli i v272 kundrejt v276 gjeti se nga pamja kishin dalë: emri dhe synimi zyrtar i 12 kartave, leximet sipas 11 fushave dhe shifrat e plota të Qeverisë nga «Bilanci». Skedarët ishin në depo. Të gjitha u kthyen.
- Tri nivele: qytetari (shkurt) → «🔬 Për hulumtues» (të gjitha tabelat, falas; hyrja në fund të faqeve dhe te Menyja) → raporti i porositur (me pagesë, siç u vendos më 23.12.2026).
- «Ndër vite»: nga rreth 23 ekrane në 5; 26 rreshta me vijë të vogël, hapen me prekje.
- Madhësia dhe rritja e ekonomisë marrin serinë e rishikuar të ASK-së (2025: €13,64 mld; +4,3%); seritë e Bankës Botërore ruhen si `gdp-usd` dhe `gdpg-bb`. Mesataret sipas qeverive u rillogaritën me serinë e re.
- Roja: `motor/test_humbjet.py` (krahason me HEAD) dhe `motor/test_hulumtues.py`, të dyja në portë.
- Pret pronarin: çmimet, mënyra e pagesës, a hyn shkarkimi i tabelave (Excel) te abonimi, raportet sipas temës.

## 1.1.2027 (110) — Tabelat në Excel vetëm për abonentë (v278)
- Vendim i pronarit: «Vetëm për abonentët». Leximi i çdo të dhëne mbetet falas; skedari Excel kërkon abonim aktiv.
- Serveri: Edge Function `tabelat` (index.ts, libri.js, fletat.js; kodi vetëm te Supabase, merret me `get_edge_function`) dhe `abonim_aktiv(e)` në bazë, e thirrshme vetëm nga `service_role`. Rendi: hyrja → abonimi → kufijtë (3 në minutë për abonent, 30 gjithsej) → libri me 11 fletë nga `data/*.json`, pa vlerësim të ri.
- Rishikimi i pavarur para vendosjes: asnjë rrugë pa abonim; u ndreqën vlerat e zëvendësuara te treguesit (kolona «A vlen?»), burimet dhe shënimet e munguara (fletë e re), keshi, kufiri për abonent, prerja e tekstit. Prova live: pa hyrje 401, token i rremë 401, GET 405; këshilltari i Supabase pa gjetje të reja.
- Aplikacioni (MPAPP): jo-abonenti nuk sheh asgjë për Excel-in. Testi: `test_raporti.py`.
- Kufizim i njohur: depoja në GitHub është publike, prandaj kush di programim i merr `data/*.json` prej andej. Mbyllja kërkon depo private dhe strehim tjetër (vendim i pronarit).
- Ende pa provuar: shkarkimi i vërtetë nga një abonent (duhet hyrja me email; pronari provon pas «Emaili gati»).
- Propozimi i çmimeve iu dërgua pronarit; asnjë çmim nuk u vendos në platformë. Kontrollo te burimi: 17 projekte komunale ku shpenzimi del mbi dyfishin e planit (p.sh. Vushtrri).

## 1.1.2027 (111) — Faqja e partive nis me pyetjet, pastaj tabela me ✅ (v279)

- **Gabim imi, i rregulluar:** kutia e pyetjeve te partitë ishte bosh që nga v276, sepse kërkimi i komunave mori të njëjtin id («kmq»). Kontrolli live nuk e kapi. Tani `motor/test_partite.py` është pjesë e portës: asnjë id i përsëritur, pyetja me butona, 12 rreshta në tabelë, shenjat sipas `data/pohimet-partive.json`, partitë sipas alfabetit.
- **Sipas kërkesës së pronarit:** faqja hapet direkt me pyetjen; pas përgjigjeve del «Kush e ka në program?» (✅ e ka, 🔄 ofron diçka tjetër, ➖ nuk e përmend). Prekja e rreshtit hap tekstin, faqen dhe burimin.
- Asgjë nuk u hoq: kërkimi sipas çështjes, propozimet krah për krah, shpjegimi, orientimi dhe përputhja janë në pjesë që hapen me prekje.
- U ndreq shënimi i vjetruar se programi i VV-së mungon; ai është përfshirë («Zotimet», 28.12.2025).
- **Kufizim:** LDK ishte ende programi i dhjetorit 2024; u përditësua në v280 (shih 112).

## 1.1.2027 (112) — Kërkimi në programet e partive dhe pozicionet e reja të LDK-së (v280)

- **Kërkesë e pronarit:** «duhet të ketë edhe një search engine për pyetjet, çështjet që u interesojnë qytetarëve dhe se ku gjenden në programet e partive». Kërkimi shihet menjëherë nën pyetësor (edhe butoni «🔎 Kërko» lart): tabela me ✅, shifrat krah për krah dhe vendi në tekstin e plotë, me faqen dhe lidhjen te dokumenti. Tetë pyetje të gatshme. Gjithçka në shfletues; pyetja nuk dërgohet askund.
- `motor/programet_teksti.py` → `data/programet-teksti.json` (rreth 0,8 MB, ngarkohet vetëm kur kërkohet): AAK 2026–2029, LDK «113 zotimet» 2026 dhe Programi Politik 2024, PDK 2025, VV 2025. Kur arkivohet program i ri, shtohet aty dhe ekzekutohet skripti.
- U kthyen të hapura përputhja dhe orientimi pas përgjigjeve, siç ishin më parë.
- **Gabim i gjetur:** pyetësori për LDK-në mbante programin e dhjetorit 2024, ndonëse 113 zotimet (28.5.2026) ishin lexuar më 17.12. U përditësuan 27 pozicione dhe 22 shifra krah për krah; pozicioni i vjetër ruhet dhe shihet si «Më herët, dhjetor 2024». P.sh. pensioni: nga «asnjë nën €150» te «asnjë nën €300» (✅). Në bisedë u tha gabimisht se zotimet nuk ishin lexuar.
- **Rishikimi i pavarur** (74 të dhëna): asnjë shifër e gabuar te të rejat; u ndreqën faqe të gabuara të programit 2024, vetingu, diaspora, fondi i papunësisë, bursat, legalizimi, stadiumi i vjetër dhe uji.
- **Kufizim:** PDK dhe VV kanë vetëm programet për zgjedhjet e 28.12.2025; për 7.6.2026 nuk u gjet program i tyre. Faqja e fjalës nuk është vetvetiu premtim; kjo shkruhet në faqe.

## 2.1.2027 (113) — Fjalët e prera në telefon (v281)

- **Raportuar nga pronari** (foto 1.1., 23:15): te «Orientimi im» fjalët priteshin në mes («Sigur-ia»). Te partitë ishte ndrequr në v280; i njëjti gabim u gjet te dokumentet e komunave, buxheti i komunave, BE-ja, Strategjia dhe «Ndër vite» në telefona të ngushtë.
- Shkaku: `overflow-wrap: anywhere`, që e lejon kolonën të ngushtohet nën gjerësinë e fjalës. U zëvendësua me `break-word`. Te orientimi zerot nuk shkruhen më («👍 1 pajtohem» në vend të «1 pajtohem, 0 neutral, 0 nuk pajtohem»).
- Testi i ri `motor/test_fjalet.py` (në portë): të gjitha faqet, çdo pjesë e hapur, 360 dhe 412 px.
- **Porta në GitHub** dështoi një herë te `test_siguria.py`: përgjigjja e simuluar «[]» për llogarinë e prishte faqen kur vinte e para. U forcua `rapIme` (pranon vetëm përgjigje të plotë) dhe testi e provon radhën e kundërt (v282).

## 2.1.2027 (114) — Partitë: u kthye krahasimi i mëhershëm me fjalë (v283)

- **Vendim i pronarit** për tabelën me ✅🔄➖ (v279): «nuk më pëlqen … e pakuptueshme edhe për mua. Kthe versionin e më hershëm». U kthyen orientimi, pasqyra ✔/✕, përputhja dhe kartat e çdo çështjeje me etiketa me fjalë. **Mos e kthe tabelën me simbole.**
- Mbeten: kërkimi në programe (tani edhe ai me fjalë), të dhënat e reja të LDK-së me pozicionin e vjetër, dhe fjalët e paprera.
- Shtuar sipas mesazhit tjetër të pronarit: te secila përgjigje shkruhet «Përputhet me: LDK, PDK», «Nuk përputhet me: …» ose, për «Neutral», «E kanë në program: …».
- v284, sipas pronarit: «Pasqyra» i ka të 12 përgjigjet, edhe «Neutral» dhe të kapërcyerat (✔ gri = partia e ka në program, ti pa qëndrim). Përputhja me numra vazhdon të numërojë vetëm «Pajtohem» dhe «Nuk pajtohem».
- v284, sipas pronarit: «Orientimi im sipas çështjeve» renditet i fundit, pas kartave të çdo përgjigjeje.
- v284, sipas pronarit: butoni «Pyetësor i ri, 12 pyetje të tjera» është në krye të rezultateve (mbetet edhe në fund) dhe e kthen faqen lart.

## 2.1.2027 (115) — Tekstet e vjetruara: u përditësuan dhe tani përditësohen vetë (v285)
- Mesazhi i pronarit (09:54): tekstet e vjetruara përditësohen pa pritur kujtesën e tij; duhet të jetë automatike. Leja vlen për tekste; statuset nuk u prekën (0 ndryshime, e kontrolluar me krahasim).
- **50 tekste te `data/realizimi.json`:** ligjet e botuara, afatet sipas programit të tetorit 2026, afatet që kaluan më 31.12. Para/pas: historiku i depos.
- **Lista e projektligjeve:** numri dhe data e ligjit për çdo ligj të botuar; afati i kaluar shfaqet vetë si «afati ishte …».
- **Punësimi:** 44.6% (2025), 45.2% (TM3 2026); pjesëmarrja 50.0% dhe 50.7%; shënimi për ndryshimin e metodës. Distinktivët nuk u prekën.
- **Paga e 13-të:** u pagua në mars 2026.
- **Mbledhja 27 e Qeverisë (30.12.2026)** në faqe; u lexua me OCR (56 faqe të skanuara). Shuma e përgjithshme e kursimeve nuk u shkrua, sepse nuk lexohet qartë.
- **Automatika:** `motor/vjeteruar.py` (4 shenja + lista e projektligjeve), `data/vjeteruar.json` çdo ditë nga `perditeso.yml`, «Roja» 4e, `motor/test_vjeteruar.py` në portë, rregullat te `docs/LEXIMI-DITOR.md` dhe detyra e mbrëmjes 19:38.
- `test_humbjet.py`: dokumentet e të njëjtit institucion krahasohen sipas lidhjes (jepte 68 alarme të rreme).
- **Mbetet:** dokumenti i Programit të Qeverisë 2026–2030; 14 lidhje të prishura (issue 3); statuset te `data/punet-e-hapura.md`.
- **Rishikim i pavarur:** 36 nga 50 tekste pa vërejtje, asnjë fakt i shpikur; u ndreqën 9 faqe citimi të KE 2026, MD 2.4.1, MD 2.1.3, dhe statuset e projektligjeve 62–64, 68, 71, 164.
