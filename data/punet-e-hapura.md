# Punët e hapura (4.12.2026, para ngrirjes më 8.12)

## Aktivitetet PKZH (547)
- 540 kanë shumën e barabartë me totalin e rreshtit në PDF (kolona e fundit, ose shuma e viteve kur nuk ka total). 7 kanë shumën të fshehur (flag "a" te data/aktivitetet-pkzh.json): PKZH 1.3.10, MSH 2.6.1, MKRS 1.5.1, MAPL 1.2.1, MAPL 1.2.16, MMPHI 2.2.1, MINT 1.4.2 — kontrollo me dorë me PDF-në.
- Rreshti MAPL 1.2.3 u hoq (kod i pasaktë). Titujt janë përmbledhje, jo teksti zyrtar.

## Arkivi i dokumenteve
- 4 pa kopje: FMN CR 2026 (403), AAK «Kosova Fituese» (403), SIGMA 2024 (kthen HTML), AMKMK 2023 (404). Duhet shkarkim nga browser-i ose URL e re.
- Thirrja e funksionit arkivo: net.http_post te /functions/v1/arkivo me apikey + Authorization të çelësit publik.

## Komunat
- Raportet vjetore të kryetarit të gjetura sot: Malishevë (117 f.), Deçan (pjesërisht lexuar). Lexo plotësisht para përdorimit të shifrave.
- Shifrat nga OCR (Kaçanik, Vushtrri, Viti, Skenderaj) janë në data/ocr-pa-verifikuar.md, jashtë faqes.
- Pa raport vjetor të gjetur: Skenderaj, Istog, Fushë Kosovë, Junik, Kllokot, Mamushë, Vushtrri, Leposaviq, Zveçan, Zubin Potok, Shtërpcë.

## Pas datave
- Pas 18.12.2026: përditëso shifrat që varen nga PBB-ja.
- 23.12.2026: Anketa e Fuqisë Punëtore TM3-2026.
- Vjetari Statistikor 2026 dhe rishikimi i ASK Benchmark: kontrollo faqen e ASK-së.

- 2026-12-04: PKZH 1.3.10 (€1 mln), MSH 2.6.1 (€0.005 mln), MKRS 1.5.1 (€0.02 mln) korrigjuar sipas totalit në PDF. Mbeten të fshehura 4: MAPL 1.2.1 (kod i përplasur në PDF), MAPL 1.2.16, MMPHI 2.2.1, MINT 1.4.2 — kërkojnë lexim manual.
- 2026-12-04: rishikuar manualisht 15 rreshta 'v': 5 shuma korrigjuar (MPJD 1.2.1, 1.7.2, 4.1.2, 4.3.11, ZKM 3.6.2), 3 fshehur (MASHTI 1.11.4, MPB 4.3.4, MAPL 3.2.1 — nuk u gjet rreshti i saktë në PDF). Pjesa tjetër e 'v' (rreth 430) verifikuar me rregullin e totalit më herët.
- 2026-12-04: kontroll automatik i 437 rreshtave 'v' me totalin e PDF (përputhje titulli+kodi): 434 përputhen; 2 të fshehur (ZKM 3.3.3 — ose €0.01 ose €0.02 mln, e paqartë; MPJD 2.4.1 — rreshti nuk u gjet); MSH 2.6.1 konfirmuar dorazi.
- 2026-12-04: MAPL 1.2.16 (€0.05 mln) dhe MINT 1.4.2 (€0.192 mln) konfirmuar nga PDF. Mbeten të fshehura 7: MAPL 1.2.1, MMPHI 2.2.1 (SPAK €100,000 por kodi s'u konfirmua), MASHTI 1.11.4, MPB 4.3.4, MAPL 3.2.1, ZKM 3.3.3, MPJD 2.4.1.

## Investimet kapitale sipas komunave 2025 (4.12.2026)
- Nuk ka tabelë publike të përbashkët për 38 komunat; çdo komunë e publikon raportin e vet financiar janar–dhjetor 2025.
- Lexuar nga PDF: Hani i Elezit, Rahovec, Prishtinë, Junik, Obiliq, Pejë (me përqindje); Prizren (vetëm shpenzimi, pa buxhet kapital).
- Të pa lexueshme me mjetin aktual (Word/docx): Deçan, Klinë, Kaçanik, Drenas, Dragash, Kamenicë, Mitrovicë e Veriut, Istog, Gjakovë, Skenderaj, Malishevë (raporti i kryetarit nuk ka total).
- Vetëm janar–shtator në faqe: Ferizaj, Mitrovicë e Jugut. Pa raport të gjetur: Gjilan, Lipjan, Fushë Kosovë, Vushtrri, Viti, Shtime, komunat e veriut dhe serbe.
- Suharekë: tabela e gjetur vlen vetëm për një drejtori (shërbime publike), jo për gjithë komunën; nuk përdoret.
- Shtim i radhës: motor/shto_kapitale.py (shton rreshtin në data/ dhe duhet ri-ngulitur te blloku /*@@KAP*/ në site/index.html).

## Plane veprimi të komunave (5.12.2026)
- data/komunat-plani-veprimit.json: 36 aktivitete të matshme nga 7 komuna (Hani i Elezit, Kamenicë, Lipjan, Pejë, Obiliq, Suharekë, Mitrovicë e Jugut). Mitrovica e Jugut vjen nga Buxheti komunal 2026–2028 (kapitale €7.71 mln).
- Rezultati vihet vetëm kur raporti i vetë komunës e thotë. Mungojnë: Rahovec (plani 2026 nuk u hap, vetëm Word), Gjakovë (plan transparence, jo kapitale), Ferizaj (faqja e projekteve nuk u hap), Gjilan (pa plan pune 2026), Podujevë (Word) dhe komunat e tjera.

## SKZH 2030 (6.12.2026)
- Treguesit (205) u rindërtuan nga dokumenti i publikuar (mars 2023), jo nga drafti i gushtit 2022. Rreshtat 11.4 dhe 11.5 janë pa emër/vlera edhe në dokument.
- PKZH 2025-2027: të 11 objektivat (1,375 aktivitete). Përmbledhja e PDF-së numëron 1,385; dallime te objektivat 6 (166 kundrejt 162), 8 (175 kundrejt 164), 11 (66 kundrejt 91). Kontrollo me dorë nëse mungojnë faqe në PDF për objektivin 11.
- Rishikimi afatmesëm (vendimi 10/03, 30.9.2026): kur Qeveria ta miratojë, zëvendëso treguesit dhe caqet. Vlerësimi afatmesëm nuk është publikuar në faqen e Kryeministrisë; kërko dokumentin origjinal (lajmet e nëntorit e citojnë, por nuk përdoren si burim).
- Anketa e Fuqisë Punëtore 2025: mediat raportojnë shkallë punësimi 44.6% pas rishikimit me regjistrimin 2024. Gjej publikimin e ASK-së (PxWeb ka vetëm deri 2024) dhe përditëso kartat e punësimit.
- WGI (efektiviteti i qeverisë): metodologjia u rishikua në dhjetor 2025; kontrollo nëse vlera e re krahasohet me nisjen -0.32.

## SKZH 2030 — Rishikimi Afatmesëm (dokument i marrë 14.12.2026)
- Arkivuar: arkivi/dokumentet/kryeministri.rks-gov.net/SKZH-2030-Rishikimi-Afatmesem-Nentor-2026.docx (+ .txt). Titulli: «Rishikimi Afatmesëm, nëntor 2026».
- Statusi: DRAFT i pamiratuar (vlerat «në konfirmim nga institucionet», shtojcat do t'i bashkëngjiten versionit përfundimtar). Prandaj treguesit në faqe (data/skzh-treguesit-2030.json) NUK zëvendësohen; zëvendësohen vetëm pas miratimit nga Qeveria.
- Çfarë sjell: 11 QZH + 44 QS; 6 tregues të Ndikimit Kombëtar (BPV/banor, punësimi sipas gjinisë e moshës, varfëria, Indeksi i Kapitalit Njerëzor, shpresa e jetës, emetimet GHG/banor); vlera bazë 2025; synime të reja 2030 (p.sh. industria prodhuese 12,51% → 25% e BPV-së; IHD 9,5% → 16%).
- Kontroll i shifrave të faqes me këtë dokument: rritja reale 3.6% (2025), 4.6% (2024) përputhen. Dokumenti jep edhe: inflacioni mesatar 3.9% (2025), deficiti 0.8% (2025), borxhi 16.7% e BPV-së (fund 2025), popullsia 1,602,515 (RPP 2024), zbatimi mesatar i aktiviteteve PKZH 25–50% — të verifikohen me burim të dytë para se të përdoren.

## Të bllokuara nga Chrome (ruajtur 18.12.2026; vazhdo kur Claude në Chrome të lidhet)
Rregull: kur Chrome nuk lidhet, detyra ruhet këtu dhe vazhdohet sapo shtesa të jetë e kyçur; mos u fsheh pas «nuk u arrit».
1. Arkivo dhe lexo plotësisht raportin MZHR «Masa 1: investime kapitale 2025» (janar 2026, ~45 f.): https://mzhr.rks-gov.net/wp-content/uploads/2026/02/838DC68B-AB0F-4DD3-B892-517A5E9B9823.pdf — shto projektet te data/komunat-plani-veprimit.json me pagesat e vërteta (Tabela 5, faqe 16; Anekset 1–7 me kontrata dhe pagesa). Përmbledhja e pakontrolluar (mos e publiko pa origjinalin): totali MM €3,799,333.36, realizuar €2,901,304.36 (76.36%); më të ulëtat Partesh 48.07%, Kamenicë 65.40%, Hani i Elezit 69.61%; 6 pa realizim: Shtime faza III, Mitrovicë Omni Sport, Gjakovë stacioni i autobusëve, Vushtrri Rrethoja e Çelikut, Gjilan parqet, Zubin Potok shëtitorja; Shtime tregu faza II €99,802 nga €100,000.
2. Raporti MAPL «Capital Investment Report 2025»: https://mapl.rks-gov.net/en/?p=112223 (gjej PDF-në, arkivo, kryqëzo me pikën 1).
3. Graçanicë: arkivo https://gracanica.rks-gov.net/wp-content/uploads/2025/02/vendim.NR55-2024-KG.pdf dhe https://gracanica.rks-gov.net/wp-content/uploads/2026/03/06-2026-2025.pdf; kërko raportin e kryetares 2025 (qershor–nëntor).
4. Fushë Kosovë: raporti i kryetarit/plani 2026 nga faqja e komunës; 8 komuna pa dokument (Novobërdë, Kllokot, Ranillug, Partesh, Shtërpcë, Leposaviq, Zubin Potok, Zveçan): provo menutë e faqeve në Chrome.
5. Çdo shkarkim tjetër që shelli e bllokon (403/proxy) hyn këtu.

- 19.12.2026 (pa shfletues): dokumentet e pikave 1–3 u shtuan te data/arkivi-shtese.json që roboti i GitHub (arkivo.yml, çdo ditë 03:30 UTC) t'i shkarkojë vetë; MAPL: raporti përmbledhës i projekteve 2025 (Tabela e projekteve të financuara në komunë, SH+EN), raporti i funksionimit të komunave 2025, PNZHEL 2030, Agjenda Evropiane 2025; plus Graçanicë (2), Deçan, Rahovec, MFPT Tabela 4.2. Hapi tjetër: kur të jenë arkivuar (kontrollo indeksin), lexoji plotësisht nga kopja jonë dhe shto rreshtat. Pika 4 (Fushë Kosovë, 8 komunat) mbetet për Chrome.
- 19.12.2026 Arkivi: 5 dokumente që GitHub nuk i shkarkon (403): aak-ks.com KosovaFituese 2025, imf.org CR/2026/001 (1kosea2026001), energy-community.org IR2024_Kosovo, sigmaweb.org Public-administration-in-Kosovo-2024; kryeministri.rks-gov.net 100DITE_Kthese-drejt-Zhvillimit.pdf (timeout). Me Chrome: shkarkoji dhe ngarkoji te arkivi (motor/arkivo_ngarkuar.py).
- 19.12.2026 Shtuar për arkivim (komunat, 2026): Hani i Elezit Tabela 4.2 + raporti H1 2026; Dragash H1 2026 (lista e projekteve kapitale); Kamenicë (3 raporte); Kaçanik TM2 2026; Rahovec Q1+H1 2026; Gjakovë buxheti 2026; Istog TM3 2025; Mitrovicë e Jugut. Pas arkivimit: lexo dhe shto rreshta (përparësi: Dragash H1 2026 dhe Hani i Elezit Tabela 4.2 — më të rejat).
- 19.12.2026 (me Chrome, plan i paguar): Novobërdë — gjetur përmes sitemap-it të WordPress (/post-sitemap.xml, /post-sitemap2.xml) 4 dokumente të shtuar te arkivi-shtese.json (KAB 2026–2028, Buxheti 2025–2027, raporti financiar Q4 2025, raporti Q2 2025). Metoda funksionon për 7 komunat e tjera: hap faqen, merr sitemap-in, filtro sipas raport/buxhet/plan, nxirr lidhjet .pdf/.docx nga çdo postim. Mbeten: Kllokot, Ranillug, Partesh, Shtërpcë, Leposaviq, Zubin Potok, Zveçan; pastaj lexo dokumentet pasi roboti t'i arkivojë.
- 19.12.2026 (Chrome) Kllokot: sitemap-et kontrolluar (post, page, news, event, thirrje-publike); vetëm lajm për miratimin e buxhetit 2026–2028 (shtator 2025), pa dokument të bashkëngjitur; faqet /degjimet-buxhetore/ dhe /buxhetimi-me-pjesemarrje/ nuk u hapën ende. Provo: ../degjimet-buxhetore/, kërkimin brenda faqes, dhe raportet e MAPL/MZHR për Kllokotin.
- 20.12.2026 (Chrome) Shtërpcë: gjetur vetëm vendimi i PZHK 2026–2034 dhe raporti i shqyrtimit publik (shtuar për arkivim). Ranillug: 2 vendime për raportet financiare H1 dhe Q3 2026 (shtuar për arkivim; kontrollo nëse raporti i plotë është brenda PDF-së); faqja ka KAB 2027–2029 dhe plan vjetor 2026 (postimet pa lidhje direkte .pdf: provo faqen në gjuhën serbe /sr/). Kujdes: sitemap-i i Ranillugut është i madh (6490 URL), mos e përpuno krejt në një thirrje JS (timeout). Mbeten: Partesh, Leposaviq, Zubin Potok, Zveçan.
- 20.12.2026 (Chrome) kontrolli i komunave pa dokument: Partesh — faqja refuzon lidhjen (ERR_CONNECTION_REFUSED, 2 provime; provo përsëri në një seancë tjetër; menutë: /raportet/, /projektet-e-realizuara/, /shpenzimet/, /investime-kapitale-dhe-menaxhim-i-kontratave/). Leposaviq — sitemap-i (post/page/news, 779 URL) vetëm konkurse pune; pa raporte pas janarit 2025; mbeten 6 sitemap-e pa kontrolluar. Zubin Potok — vetëm vendimi i buxhetit 2024 (publikuar dhjetor 2026) → shtuar për arkivim; /raportet-financiare/ pa skedarë. Zveçan — vetëm lajme për dëgjime buxhetore dhe miratim raportesh, pa dokument. Ranillug/Shtërpcë: vetëm vendime (pa të dhëna projektesh). Konkluzion: për këto komuna burimi i vetëm për projekte mbeten raportet e MAPL/MZHR dhe Buxheti i Kosovës (Tabela 4.2) — kërko Tabelën 4.2 për to.
- 20.12.2026 (Chrome) Fushë Kosovë (fushekosove.rks-gov.net): 6 dokumente 2026 të shtuara për arkivim (Q1, H1, Q3 2026, Jan–Dhj 2025, KAB dhe Buxheti 2027–2029); pas arkivimit lexo listat e projekteve kapitale. Raporti i performancës komunale 2025 (shtator 2026) ende pa lidhje.
- 20.12.2026 (Chrome) Graçanicë: 4 dokumente nëntor 2026 për arkivim (tabela e buxhetit 2026 xls, vendimi 54/2026 raporti 9-mujor, raporti i dëgjimeve buxhetore, vendimi 48/2026 buxheti 2027–2029). Raporti i plotë 9-mujor kërkohet te faqja (shih seksionin e Komisionit për politikë dhe financa). Kujdes: sitemap-i i Graçanicës ka 5.588 postime: mos e përpuno krejt në një thirrje JS.
- 20.12.2026 Fushë Kosovë: mbeten të pa-OCR-uara Raporti financiar janar–qershor 2026 (34 f.), Informata janar–mars 2026, Informata janar–dhjetor 2025, KAB 2027–2029 dhe Buxheti 2027–2029 (të gjitha të skanuara). Të lexohen për krahasim dhe për listën e projekteve 2027–2029. Graçanicë: 4 dokumente në radhën e arkivimit; pas arkivimit lexo tabelën e buxhetit 2026 (.xls) dhe vendimin 54/2026.
- 20.12.2026 Graçanicë (kontrolluar): Tab-1 buxheti 2026 (xls) jep vetëm totale sipas sektorëve (kapitale totale sipas programeve), fleta «Plani i projekteve kapitale» është shabllon bosh; vendimet 54/2026 dhe 48/2026 janë tekst miratimi (2–3 f.), raporti i dëgjimeve buxhetore pa listë projektesh. Pa rreshta KPV nga këto. Mbetet: raporti i kryetarit 2025/2026 dhe lista e investimeve kapitale (kërkohet te seksioni Investime kapitale/Prokurimi i Graçanicës).
- 20.12.2026 (Chrome pa lidhje) Malishevë: kemi vetëm dokumente 2025 (raporti vjetor i kryetarit, plani 2025). Të kërkohen me sitemap në malisheve.rks-gov.net: raporti 6-mujor/9-mujor 2026, plani i kryetarit 2026, buxheti dhe KAB 2027–2029. Njësoj Viti (viti.rks-gov.net) dhe Ferizaj (vetëm totale për Q1 2026).
- 20.12.2026 (Chrome) Malishevë: 6 dokumente 2026 në arkivim (raporti i të hyrave/shpenzimeve Q3 dhe H1, docx+pdf, raporti i arsimit H1, dëgjimet KAB). Pas arkivimit: lexo listën e investimeve kapitale. Mbeten Viti dhe Ferizaj.
- 20.12.2026 (Chrome) Viti: sitemap kontrolluar: 2026 ka vetëm pasqyra financiare Q3, buxhet 2027–2029 (4 dokumente në arkivim); NUK ka raport gjashtëmujor/kryetari 2026 ose listë projektesh. Plani i kryetarit 2026 dhe raporti 2025 janë arkivuar më parë.
- 20.12.2026 (Chrome) Ferizaj: nuk ka sitemap, wp-json dhe /?s= bllokohen; /dokumentet-e-financave/, /dokumentet-e-infrastruktures/, /raportet/ jepin vetëm plane 2026 (2 të reja në arkivim: plani i Infrastrukturës dhe i Financave) dhe raportin 2025. Raporte H1/Q3 2026 të Ferizajt: provo /prokurimi/, /dokumentet-e-administrates/, /dokumente-nga-kuvendi/ (raporte të Kuvendit), /plane-te-ndryshme/.
- 20.12.2026 Viti: dokumentet e arkivuara (pasqyrat financiare Q3 pdf të skanuar 30 f.; xlsx brenda është 'pasqyrat 2025'; buxheti MFPT/Plani 2027–2029 të skanuara) nuk japin listë projektesh 2026; përdoren vetëm si kontekst. KPV Viti mbetet 5.
- 20.12.2026 (Chrome) Partesh tani hapet: 4 dokumente në arkivim (raporti financiar 9-mujor dhe 6-mujor 2026, buxheti 2027, KAB 2027–2029; faqet shqipe /raportet*, /shpenzimet-kapitale/ janë pa skedarë, dokumentet janë te versioni /sr/). Pas arkivimit: lexo listën e investimeve kapitale.
- 20.12.2026 (Chrome) Leposaviq: të 11 sitemap-et (post, page, news, document, thirrje-publike, video, kategori…) kontrolluar; asnjë raport financiar/projektesh 2026; faqet degjimet-buxhetore dhe buxhetimi-me-pjesemarrje pa skedarë; seksioni document ka vetëm 2 vendime 2025. Mbyllet pa rreshta KPV (shih pyetjet te Ministria e Administrimit të Pushtetit Lokal).
- 20.12.2026 Partesh (lexuar vizualisht, 6 f.): raporti 9-mujor 2026 jep vetëm kategori ekonomike: buxheti total 2.766.660 €, kapitale 645.836 € (grant 504.099 + të ardhura vetanake 141.737), shpenzuar kapitale 321.637,28 € (49,8%) deri në shtator; NUK ka listë projektesh. Pa rreshta KPV. Mund të përdoret si total komunal. Raporti 6-mujor dhe KAB/buxheti 2027 mbeten të palexuar (pritet të njëjtë).
- 20.12.2026 (Chrome) Graçanicë: +6 vendime 2026 në arkivim (52/2026 rialokim projektesh kapitale, 43, 41, 38, 37, 30). Lexo 52/2026 për listë projektesh; të tjerat janë tekst miratimi (raportet e plota nuk janë të publikuara me vendimet).
- 22.12.2026 MASHTI, Raporti i monitorimit 2025 të Strategjisë së Arsimit 2022–2026 (`arkivi/dokumentet/mash.rks-gov.net/Raporti-i-monitorimit-2025-…`): realizimi i përgjithshëm i raportuar 55,4% (OS1 63,9; OS2 53,4; OS3 73,0; OS4 65,4; OS5 digjitalizimi 20,6). NUK është vënë në faqe: vlerësimi i realizimit është i ndalur me vendim të pronarit (22.12.2026). Vërejtje: teksti i raportit jep edhe intervale paksa të ndryshme nga tabela.
- 22.12.2026 Buxheti 2027 (Ligji 11/L-028, miratuar 17.12): Kuvendi i refuzon robotët (403) te https://www.kuvendikosoves.org/Uploads/Data/Documents/Tabele_6xc486ruXE.pdf (serbisht) dhe https://www.assembly-kosova.org/Uploads/Data/Documents/Draftlaw-table_vyYsbpbDDz.pdf (anglisht): shkarkoji me Chrome, ose prit botimin te Gazeta Zyrtare dhe shto ActID te data/gzk-aktet.json.
