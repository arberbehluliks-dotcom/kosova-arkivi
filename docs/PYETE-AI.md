# «Pyete Kosovën» me AI mbi dokumentet (plan dhe gjendja)

**Vendimi i pronarit (18.12.2026):** «Pyete Kosovën» kalon në kërkim me AI mbi dokumentet. Zgjedhja e supozuar nga Claude (pronari nuk e zgjodhi mënyrën): **hibrid me citim**, ofrues **Claude API (Anthropic)**.

## Si funksionon
1. Qytetari pyet. Motori ekzistues (rregulla + teste, `motor/test_pyete.py`) përgjigjet i pari kur ka të dhëna specifike.
2. Kur motori thotë «Nuk kam të dhëna…», faqja thërret funksionin `pyete-ai` (Supabase Edge Function).
3. Funksioni kërkon në indeksin e pasazheve (36 mijë pasazhe nga 246 dokumente të arkivuara; me faqe dhe lidhje origjinale), merr 6 më të afërtit dhe i jep Claude-it me rregull të ngurtë: përgjigju vetëm nga pasazhet, çdo fakt me citim [n], përndryshe `NUK_GJENDET`.
4. Pas modelit kontrollohet citimi: pa citim të vlefshëm nuk ka përgjigje. Faqja shfaq përgjigjen me burimet (dokumenti + faqja) dhe thotë qartë «Përgjigje e gjeneruar nga AI nga dokumentet; kontrollo burimin».

## Skedarët
- `motor/ndertimi_indeksit.py` — nxjerr pasazhet nga arkivi (`--statistika`, `--dalja`, `--ngarko`).
- `supabase/pyete-ai.sql` — tabelat `pasazhet`, `ai_perdorimi` (RLS pa politika), funksionet `kerko_pasazhe`, `rrit_perdorimin`.
- `supabase/functions/pyete-ai/index.ts` — funksioni. **Nuk është ekzekutuar ende** (nuk ka Deno/rrjet në mjedisin e punës).

## Çfarë duhet nga pronari (Claude nuk fut çelësa)
1. Çelës API nga console.anthropic.com me kufi shpenzimi mujor; ruaje te Supabase si secret `ANTHROPIC_API_KEY`.
2. Ekzekuto `supabase/pyete-ai.sql` te Supabase (SQL Editor).
3. Ngarko indeksin: `SUPABASE_URL=… SUPABASE_SERVICE_KEY=… python3 motor/ndertimi_indeksit.py --ngarko` (çelësi i shërbimit nuk futet kurrë në depo). Hapësira: rreth 40 MB tekst, brenda 500 MB të planit falas.
4. Deploy i funksionit `pyete-ai` dhe provë me 20 pyetje të arta.

## Para aktivizimit në faqe (e detyrueshme)
- `site/privatesia.html` dhe seksioni Privatësia në `site/index.html`: pyetjet e shkruara dërgohen te Anthropic për përgjigje; nuk regjistrohen te ne; mos shkruaj të dhëna personale.
- Testet e reja te `motor/pyete_pritjet.json`: pyetje që duhet të kthejnë përgjigje me citim dhe pyetje që duhet të kthejnë «nuk gjendet» (p.sh. për një temë pa dokument).
- Vlerësim si veçori vendase (DYQANET pika 3) dhe kontroll i Google Play/App Store për përmbajtje të gjeneruar nga AI (etiketë qartë, mënyrë raportimi).
- Kufiri ditor `AI_KUFI_DITOR` (parazgjedhje 300 pyetje) mbron koston; kur arrihet, faqja kthehet te motori pa AI.

## Rreziqe të njohura
- Dokumentet OCR kanë gabime leximi: pasazhi mund të ketë shifër të prishur. Përgjigjet e AI nuk futen kurrë te treguesit e faqes.
- Kërkimi me fjalë kyçe (pa vektorë) humb sinonimet; hapi i dytë është kërkimi me embeddings.
- Pasazhet duhet rindërtuar pas çdo arkivimi të ri.
