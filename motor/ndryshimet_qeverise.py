#!/usr/bin/env python3
"""«Çfarë ndryshoi 2021–2026»: një shifër për temë, me burimin më të ri (shkruan data/ndryshimet-qeverise.json, blloku NDQ).
Zëvendëson faqen e veçantë «Bilanci i Qeverisë». Nuk prek asnjë status aktiviteti dhe as përqindjen 37%.
Fushat: id, g tema, m ministritë, ic, t, a/av para (teksti/numri), ay viti, b/bv tani, by, d mire|keq|pa, k ok|sq|q, s shënimi, src.
k: ok = burim i pavarur e konfirmon; sq = burimi i pavarur jep kontekst ose vlerë tjetër; q = vetëm Qeveria e thotë."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
K2 = "https://kryeministri.rks-gov.net/wp-content/uploads/2026/11/Kurti-2.pdf"
def q(f): return ["Qeveria, «Të arriturat kryesore», f. %d" % f, K2]
VJ = ["ASK, Vjetari 2025, Tab. 9.1", "https://askapi.rks-gov.net/Custom/19d9c9c5-5ce7-4e49-b968-10bddfbc9e39.pdf"]
PG = ["ASK, Niveli i pagave 2025", "https://askapi.rks-gov.net/Custom/6710f2b6-7a5e-48cd-bded-80d9df03c8b7.pdf"]
BV = ["ASK, llogaritë kombëtare (seria e dhjetorit 2026)", "https://askdata.rks-gov.net/pxweb/sq/ASKdata/ASKdata__National%20and%20government%20accounts__National%20accounts__Quarterly%20national%20accounts/BPV_CurrentT05_AL.px/"]
AF = ["ASK, Anketa e Fuqisë Punëtore", "https://askapi.rks-gov.net/Custom/c986eade-e7e5-413c-8948-f6e065652d9c.pdf"]
BQ = ["Banka Qendrore, Raporti vjetor 2025", "https://bqk-kos.org/wp-content/uploads/2026/07/CBK_AnnualReport_2025-1.pdf"]
ZR = ["ZRRE, Raporti vjetor 2025", "https://www.ero-ks.org/zrre/sites/default/files/Publikimet/Raportet%20Vjetor/ERO_Annual%20Report%202025%20-_0.pdf"]
WB = ["Banka Botërore, çmimet e konsumit", "https://data.worldbank.org/indicator/FP.CPI.TOTL?locations=XK"]
GJ = ["Ministria e Bujqësisë, Raporti i Gjelbër 2025", "https://mbpzhr.rks-gov.net/wp-content/uploads/2026/01/Raporti_i_Gjelber_2025_Final.pdf"]
K26 = ["Komisioni Evropian, Raporti 2026", "https://enlargement.ec.europa.eu/document/download/fbf2d883-1d14-4e09-8aba-c904ba0d5d9b_en?filename=kosovo-report-2026.pdf"]
K25 = ["Komisioni Evropian, Raporti 2025", "https://www.ecoi.net/en/file/local/2132161/kosovo-report-2025.pdf"]
KEA = ["Komisioni Evropian, Raporti 2026 me shtojcë statistikore", "https://www.parlament.gv.at/dokument/XXVIII/EU/101654/imfname_11697336.pdf"]
K22 = ["Komisioni Evropian, Raporti 2022", "https://enlargement.ec.europa.eu/system/files/2022-10/Kosovo%20Report%202022.pdf"]
K23 = ["Komisioni Evropian, Raporti 2023", "https://enlargement.ec.europa.eu/document/download/760aacca-4e88-4667-8792-3ed08cdd65c3_en?filename=SWD_2023_692+Kosovo+report_0.pdf"]
L21 = ["Ligji i buxhetit 2021", "https://www.sipri.org/sites/default/files/2022-09/20210106_mof-ksv_finance_law_2021.pdf"]
L22 = ["Ligji i buxhetit 2022", "https://www.sipri.org/sites/default/files/2023-06/20211231_mof-ksv_finance_law_2022_a.pdf"]
L26 = ["Ligji nr. 10/L-001 për buxhetin 2026", "https://gzk.rks-gov.net/ActDetail.aspx?ActID=117682"]
MS = ["ASK, Mirëqenia sociale, tetor 2026", "https://askapi.rks-gov.net/Custom/d592150d-efd6-4fd9-864d-96278142b5b5.pdf"]
TEMAT = [["xhepi", "💶", "Xhepi i qytetarit"], ["ekonomia", "📈", "Ekonomia dhe puna"], ["shendeti", "🏥", "Shëndetësia"], ["arsimi", "🎓", "Arsimi"], ["siguria", "🛡️", "Siguria"],
         ["energjia", "⚡", "Energjia dhe uji"], ["bujqesia", "🌾", "Bujqësia"], ["komunat", "🏘️", "Komunat dhe shërbimet"], ["bota", "🌍", "Si na sheh bota"]]
def r(id, g, m, ic, t, a, av, ay, b, bv, by, d, k, s, src): return dict(id=id, g=g, m=m, ic=ic, t=t, a=a, av=av, ay=ay, b=b, bv=bv, by=by, d=d, k=k, s=s, src=src)
RR = [
 r("paga", "xhepi", ["mfpt"], "💶", "Paga mesatare në dorë", "€432", 432, "2021", "€636", 636, "2025", "mire", "ok", "Në të njëjtën kohë çmimet u rritën 24%.", [VJ, PG]),
 r("cmimet", "xhepi", ["mfpt", "mint"], "🛒", "Blerja që në 2021 kushtonte €100", "€100", 100, "2021", "€124", 124, "2025", "keq", "ok", "Në nëntor 2026 çmimet ishin edhe 5,9% më të larta se një vit më parë.", [WB, ["ASK, çmimet e konsumit", "https://askdata.rks-gov.net/pxweb/sq/ASKdata/"]]),
 r("papunesia", "xhepi", ["mfpt"], "🧑‍🔧", "Papunësia", "25,9%", 25.9, "2020", "10,9%", 10.9, "2025", "mire", "sq", "Numëron vetëm ata që kërkojnë punë. Gjysma e njerëzve në moshë pune as punojnë, as kërkojnë. Në 2025 ndryshoi metoda.", [AF, q(2)]),
 r("rryma", "xhepi", ["me"], "⚡", "Rryma për familjet, 1 kWh", "5,60 cent", 5.60, "2021", "8,17 cent", 8.17, "2025", "keq", "ok", "Pa TVSH. Me taksa, në gjysmën e parë të 2026: 8,69 cent (Eurostat).", [ZR, ["Eurostat, çmimet e rrymës", "https://ec.europa.eu/eurostat/databrowser/view/nrg_pc_204/default/table?lang=en"]]),
 r("pensioni", "xhepi", ["mfpt"], "👵", "Pensioni bazë", "€90", 90, "2021", "€150", 150, "nëntor 2025", "mire", "q", "", [q(27)]),
 r("paga-min", "xhepi", ["mfpt"], "🧾", "Paga minimale, para tatimit", "€130–170", 170, "deri 2024", "€500", 500, "korrik 2026", "mire", "ok", "€130 ishte për të rinjtë nën 35 vjeç.", [["Instituti GAP, Paga minimale", "https://www.institutigap.org/documents/83097_Pagaminimale.pdf"], ["Instituti GAP, rritja e 2026", "https://www.institutigap.org/news/3586"], q(2)]),
 r("lindja", "xhepi", ["mfpt"], "🤱", "Shtesa mujore për lehonat", "€170", 170, "në fillim", "€500", 500, "korrik 2026", "mire", "sq", "€500 e konfirmon Komisioni Evropian. Vlerën €170 e jep vetëm Qeveria.", [K26, MS, q(28)]),
 r("femijet", "xhepi", ["mfpt"], "👶", "Shtesa për fëmijë", "", None, "", "€30", None, "2026", "pa", "ok", "Në muaj për fëmijë; €45 kur familja ka tre ose më shumë. E marrin 375.185 fëmijë (ASK, tetor 2026).", [K26, MS, q(27)]),
 r("bpv", "ekonomia", ["mfpt"], "🏦", "Madhësia e ekonomisë", "€8,8 miliardë", 8.76, "2019", "€13,6 miliardë", 13.64, "2025", "mire", "sq", "Pjesë e rritjes janë çmimet. Qeveria përdor serinë e vjetër: nga €7 në €11,4 miliardë.", [BV, q(8)]),
 r("ihd", "ekonomia", ["mint", "mfpt"], "🌍", "Investimet e huaja", "€421 mln", 420.7, "2021", "€1,1 miliardë", 1100, "2025", "mire", "ok", "70% e tyre shkuan në patundshmëri.", [BQ, KEA, q(9)]),
 r("borxhi", "ekonomia", ["mfpt"], "🧾", "Borxhi publik, pjesa e ekonomisë", "22,4%", 22.4, "2020", "16,4%", 16.4, "2025", "mire", "ok", "Në 2019, para pandemisë, ishte 17,6%. Përqindja llogaritet ende me serinë e vjetër të ekonomisë.", [BQ, K22, q(8)]),
 r("eksporti", "ekonomia", ["mint"], "🚚", "Për €1 eksport, sa importojmë", "€6,2", 6.2, "2021", "€7,5", 7.5, "2025", "keq", "sq", "Në janar–nëntor 2026: €6,6. Qeveria flet për përmirësim sepse nis nga 2019, kur ishte €9.", [["ASK, Vjetari 2025, Tab. 17.1", VJ[1]], KEA, q(9)]),
 r("vende-pune", "ekonomia", ["mfpt"], "💼", "Vende aktive pune", "368 mijë", 368, "2021", "433 mijë", 433, "2025", "mire", "q", "Numëron vende pune, jo njerëz.", [q(8)]),
 r("bizneset", "ekonomia", ["mint"], "🏪", "Biznese të reja në pesë vjet", "49.529", 49529, "2015–2020", "58.704", 58704, "2021–2026", "mire", "q", "Sa prej tyre u mbyllën, dokumenti nuk e thotë.", [q(17)]),
 r("qarkullimi", "ekonomia", ["mint"], "💰", "Shitjet e bizneseve", "€12,5 miliardë", 12.5, "2019", "€25 miliardë", 25, "2025", "mire", "q", "Nuk gjetëm burim të pavarur.", [q(8)]),
 r("shendeti", "shendeti", ["msh"], "🏥", "Buxheti i shëndetësisë", "€233 mln", 233, "2019", "€396 mln", 396.1, "2026", "mire", "sq", "ASK-ja mat shpenzimin: €221 mln në 2019, €276 mln në 2021, €320 mln në 2024. Nuk tregon sa shpejt shërbehet pacienti.", [["ASK, Vjetari 2025, Tab. 19.3", VJ[1]], q(22)]),
 r("mjeku", "shendeti", ["msh"], "👩‍⚕️", "Paga bazë e mjekut specialist", "€659", 659, "më parë", "€1.430", 1430, "2026", "mire", "sq", "Para tatimit, pa shtesat. Del nga ligji i pagave; vlerën €659 e jep vetëm Qeveria.", [["Ligji nr. 08/L-196 për pagat", "https://mpb.rks-gov.net/Uploads/Documents/Pdf/AL/4949/LIGJI%20NR%200%20L%20196%20P%C3%8BR%20PAGAT%20N%C3%8B%20SEKTORIN%20PUBLIK.pdf"], L26, q(22)]),
 r("dual", "arsimi", ["mashti"], "🔧", "Nxënës që mësojnë zanat në punë", "107", 107, "2022", "mbi 2.500", 2500, "2026", "mire", "q", "Arsimi dual. Cilësia e mësimit nuk matet me këtë shifër.", [q(20)]),
 r("bursa", "arsimi", ["mashti"], "🎓", "Studentë me bursë", "", None, "", "mbi 18.000", None, "2021–2026", "pa", "q", "", [q(20)]),
 r("policia", "siguria", ["mpb"], "🚓", "Buxheti fillestar i Policisë", "€87 mln", 87.0, "2021", "€166 mln", 165.6, "2026", "mire", "sq", "Qeveria nis nga €91,5 mln. Buxheti tregon paratë, jo sa krime u zbuluan.", [L21, L26, q(35)]),
 r("mbrojtja", "siguria", ["mm"], "🪖", "Buxheti i mbrojtjes", "", None, "", "€208 mln", None, "2025", "pa", "sq", "Buxheti nuk është shpenzim. Sipas ASK-së u shpenzuan €60 mln në 2020 dhe €114 mln në 2024.", [["ASK, Vjetari 2025", VJ[1]], q(33)]),
 r("grupet", "siguria", ["mpb"], "🔗", "Grupe kriminale të shkatërruara", "", None, "", "167", None, "2021–2026", "pa", "q", "", [q(35)]),
 r("prodhimi", "energjia", ["me"], "🔌", "Kapacitet i ri për rrymë", "", None, "", "144 MW", None, "2021–2026", "pa", "q", "70 MW nga era në Zatriq, 39 MW nga vetëkonsumatorët, 35 MW nga rinovimi i një turbine me qymyr.", [q(13)]),
 r("uji", "energjia", ["mmphi"], "💧", "Uji i pafaturuar në Ferizaj me rrethinë, nga 100 litra", "64", 63.73, "2020", "45", 45.22, "2025", "mire", "sq", "Vlen vetëm për «Bifurkacionin»; rregullatori jep 46 për 2024. Në tërë vendin: 63 nga 100 litra.", [["ARRU, Raporti i performancës 2024", "https://arru-rks.org/wp-content/uploads/2026/01/251031_RAPORTI-VJETOR-I-PERFORMANCES_2024-final-ENG-1.pdf"], q(12)]),
 r("pagesat", "bujqesia", ["mbpzhr"], "🚜", "Pagesat direkte për fermerët", "€36,7 mln", 36.7, "2020", "€74,7 mln", 74.7, "2025", "mire", "sq", "Me ndihmën për pandeminë, në 2020 fermerët morën €69,5 mln.", [GJ, q(10)]),
 r("hektaret", "bujqesia", ["mbpzhr"], "🌾", "Toka e subvencionuar, hektarë", "97.259", 97259, "2020", "130.310", 130310, "2025", "mire", "sq", "Qeveria krahason me 2021, kur ishte më e ulëta: 66.294 hektarë.", [GJ, q(10)]),
 r("eksporti-b", "bujqesia", ["mbpzhr"], "🍅", "Eksporti i produkteve bujqësore", "€78 mln", 78.1, "2020", "€187 mln", 186.6, "2025", "mire", "sq", "Qeveria nis nga €73,9 mln; Raporti i Gjelbër jep €78,1 mln për vitin 2020.", [GJ, q(10)]),
 r("komunat", "komunat", ["mapl"], "🏘️", "Buxheti i komunave", "€547 mln", 546.8, "2021", "€868 mln", 867.6, "2026", "mire", "ok", "Sa prej tyre u bënë projekte të përfunduara, buxheti nuk e tregon.", [L21, L26, q(41)]),
 r("grant", "komunat", ["mapl"], "💼", "Granti i përgjithshëm për komunat", "€214 mln", 213.9, "2020", "€345 mln", 344.8, "2026", "mire", "sq", "Shifrat janë nga ligjet e buxhetit. Qeveria jep €196 mln dhe €339 mln.", [L22, L26, q(41)]),
 r("ekosova", "komunat", ["mpb"], "💻", "Shërbime në e-Kosova", "21", 21, "2021", "230", 230, "2025", "mire", "sq", "Vetëm 10% e shërbimeve publike janë në internet (Komisioni, 2025). Qeveria numëron 320 shërbime të reja deri në 2026.", [K23, K25, q(43)]),
 r("korrupsioni", "bota", ["md"], "⚖️", "Lufta ndaj korrupsionit, pikë nga 100", "36", 36, "2020", "43", 43, "2025", "mire", "ok", "Nga vendi 104 në vendin 76 në botë. Në 2024 ishte 44 pikë.", [["Transparency International, Kosova", "https://www.transparency.org/en/countries/kosovo"], ["Transparency International, 2020", "https://www.transparency.org/en/news/cpi-2020-eastern-europe-central-asia"]]),
 r("liria", "bota", ["zkm"], "🗳️", "Liria dhe demokracia, pikë nga 100", "54", 54, "2021", "61", 61, "2026", "mire", "ok", "", [["Freedom House 2026", "https://freedomhouse.org/country/kosovo/freedom-world/2026"], ["Freedom House 2021", "https://freedomhouse.org/country/kosovo/freedom-world/2021"]]),
 r("mediat", "bota", ["zkm"], "📰", "Liria e mediave, vendi në botë", "78.", 78, "2021", "84.", 84, "2026", "keq", "sq", "Në 2022, me metodë të re, ishte e 61-ta; në 2025 ra në vendin 99. Qeveria krahason vetëm me 2025.", [["Reporterët pa Kufij 2026", "https://rsf.org/en/region/europe-central-asia"], ["Reporterët pa Kufij 2021", "https://rsf.org/en/ranking/2021"], ["SafeJournalists, renditja 2022", "https://safejournalists.net/rsf-kosovo-made-progress-but-still-remains-among-the-problematic-countries-regarding-press-freedom/"], q(56)]),
 r("pasaporta", "bota", ["mpjd"], "🛂", "Pasaporta, vendi në botë", "108.", 108, "2021", "63.", 63, "pa vit", "mire", "q", "Dokumenti nuk e tregon burimin e renditjes.", [q(54)]),
 r("be", "bota", ["zkm"], "🇪🇺", "Fusha me progres drejt BE-së, nga 38", "35", 35, "raporti 2025", "27", 27, "raporti 2026", "keq", "sq", "Numërimi është yni, nga tekstet e raporteve. Përfshin edhe progresin e kufizuar.", [K26, K25]),
]
if __name__ == "__main__":
    d = {"id": "ndryshimet-qeverise", "kontrolluar": "2027-01-01", "rregulla": __doc__.split("\n", 1)[1].strip(), "kryesoret": ["paga", "cmimet", "papunesia", "rryma", "pensioni", "korrupsioni"], "temat": TEMAT, "rreshtat": RR}
    (R / "data" / "ndryshimet-qeverise.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print(len(RR), "rreshta")
