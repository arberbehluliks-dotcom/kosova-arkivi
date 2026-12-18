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
2. **BPV TM3-2026 (ASK, 14.12.2026)** — lexo publikimin dhe përditëso rritjen ekonomike tremujore. Më 14.12 (22:40) nuk u arrit: faqja Releases ngarkohet me JS dhe tabelat PxWeb dalin nga kopje e vjetër (TM1/TM2). Provo nga Chrome ose kërko te askdata «Rritja reale e BPV-së … 2026/TM3».
3. **Seritë e rishikuara të BPV-së (ASK, 18.12.2026)** — përditëso PBB, PBB/frymë, rritjen, borxhin/PBB, remitencat/PBB, deficitin/PBB dhe çdo përqindje ndaj PBB-së.
4. **Anketa e Fuqisë Punëtore TM3-2026 (ASK, 23.12.2026)** — përditëso punësimin, papunësinë, pjesëmarrjen.
5. [x] **Testi në telefon (400 px), shpejtësia, PWA** — 14.12: 5 faqet pa tejkalim horizontal, pa butona më të vegjël se 24 px, ngarkim ~2.5–3 s lokalisht, pa gabime JS; manifesti dhe sw.js (v136) në rregull. Mbetet testi në një telefon të vërtetë (pronari). Shënim i vogël: ikonat kanë `purpose: "any maskable"` bashkë; më mirë dy ikona të ndara.
6. **PKZH: 7 shuma të fshehura** (MAPL 1.2.1, MMPHI 2.2.1, MASHTI 1.11.4, MPB 4.3.4, MAPL 3.2.1, ZKM 3.3.3, MPJD 2.4.1) — lexim manual i PDF-së.
7. **Shifrat nga OCR** (Kaçanik, Viti, Vushtrri, Skenderaj) — krahasim me PDF-në origjinale, pastaj publikim (`data/ocr-pa-verifikuar.md`).
8. **Komunat pa raport vjetor** dhe investimet kapitale 2025 në Word/docx — shih `data/punet-e-hapura.md`.
9. **PKZH, dallimet në numërim** te objektivat 6, 8 dhe 11 — kontrollo faqet e PDF-së.
10. **Rishikimi afatmesëm i SKZH 2030** — kur Qeveria ta miratojë, zëvendëso treguesit dhe caqet.
11. **Kryqëzimi i vlerësimeve me një burim (rregulli kundër lojës me numra)** — 32 nga 42 vlerësimet e realizimit (data/realizimi-matja.json) mbështeten në një burim të vetëm (kryesisht KE 2026 ose ZKA). Për secilin: faqja e ministrisë, vendimet e Qeverisë, ASK/raport ndërkombëtar ose OJQ; shto burimin te `burimet` vetëm kur e mbështet vërtet vlerësimin.
12. **🔁 Aktivitetet e bartura nga plani në plan** — krahaso PKZH 2021-2025 me SKZH/PKZH 2025-2027 dhe projektligjet 2026-2028; shëno ato që përsëriten. Rregulli në faqe thotë «Së shpejti»: pas zbatimit hiqe këtë fjalë.
13. **Klasifikimi letër/terren për aktivitetet e reja** — çdo hyrje e re te realizimi.json kërkon hyrje te realizimi-matja.json (ndertimi.py ndalon ndryshe).
14. **Faqet `rks-gov.net` refuzojnë serverët e GitHub-it** (17.12) — *rruga rezervë u ndërtua në të njëjtën ditë (`motor/rezerva.py`): motori dhe arkivimi marrin kopjen e Internet Archive kur faqja zyrtare refuzon; mbetet të shihet në ekzekutimin e parë nëse Internet Archive i arrin këto faqe.* 248 lidhje dhe 2 burime të motorit (vendimet e Qeverisë) nuk arrihen nga workflow-t, pra përditësimi automatik nga kryeministri.rks-gov.net nuk funksionon. Zgjidhje për t'u provuar: leximi përmes Internet Archive (`web.archive.org/web/2026/...`) ose një runner/ndërmjetës në Evropë. Deri atëherë këto burime përditësohen në seancë.
15. **Lidhje burimesh me 404/500 (Roja, 17.12):** amkmk.rks-gov.net (raporti ZKA 2023 MKRS), epi.yale.edu/measure/2024/EPI, vetevendosje.org (zotimet 2025-2029), pdk.info (programi 2026) dhe një kopje e PDK-së, taxsummaries.pwc.com, internationalbudget.org. Për secilën: gjej adresën e re në faqen e institucionit ose lidhe me kopjen te `arkivi/`. Lista e përditësuar është te njoftimi «⚠️ Roja» në GitHub.

## Presin vendimin e pronarit

- Data e re e lansimit publik.
- Adresa e emailit për kontakt dhe korrigjime (e detyrueshme për App Store dhe Google Play; `kontrollo_dyqanet.py` e paralajmëron).
- Domeni (nëse ndryshon adresa, shih `docs/AFATET.md`).
- Google Search Console dhe Bing Webmaster Tools (me llogarinë e pronarit).
- Testi me 2 persona dhe testi i statistikave nga telefoni.
- Autori / «Rreth nesh».

## Regjistri i seancave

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
