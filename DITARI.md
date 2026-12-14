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

1. **Lansimi publik, 15.12.2026** — lista e plotë te `docs/AFATET.md`:
   - [ ] Hiq `noindex` (index.html, site/index.html, site/bilanci.html, site/arritjet.html; admin.html mbetet).
   - [ ] `robots.txt`: lë vetëm rregullat e komentit në krye.
   - [ ] Pas publikimit: kontrollo faqen live, pamjen e lidhjes së ndarë dhe të dhënat e strukturuara.
2. **BPV TM3-2026 (ASK, 14.12.2026)** — lexo publikimin dhe përditëso rritjen ekonomike tremujore.
3. **Seritë e rishikuara të BPV-së (ASK, 18.12.2026)** — përditëso PBB, PBB/frymë, rritjen, borxhin/PBB, remitencat/PBB, deficitin/PBB dhe çdo përqindje ndaj PBB-së.
4. **Anketa e Fuqisë Punëtore TM3-2026 (ASK, 23.12.2026)** — përditëso punësimin, papunësinë, pjesëmarrjen.
5. **Testi në telefon (400 px), shpejtësia, PWA** — para dorëzimit në dyqane.
6. **PKZH: 7 shuma të fshehura** (MAPL 1.2.1, MMPHI 2.2.1, MASHTI 1.11.4, MPB 4.3.4, MAPL 3.2.1, ZKM 3.3.3, MPJD 2.4.1) — lexim manual i PDF-së.
7. **Shifrat nga OCR** (Kaçanik, Viti, Vushtrri, Skenderaj) — krahasim me PDF-në origjinale, pastaj publikim (`data/ocr-pa-verifikuar.md`).
8. **Komunat pa raport vjetor** dhe investimet kapitale 2025 në Word/docx — shih `data/punet-e-hapura.md`.
9. **PKZH, dallimet në numërim** te objektivat 6, 8 dhe 11 — kontrollo faqet e PDF-së.
10. **Rishikimi afatmesëm i SKZH 2030** — kur Qeveria ta miratojë, zëvendëso treguesit dhe caqet.

## Presin vendimin e pronarit

- Adresa e emailit për kontakt dhe korrigjime (e detyrueshme për App Store dhe Google Play; `kontrollo_dyqanet.py` e paralajmëron).
- Domeni (nëse ndryshon adresa, shih `docs/AFATET.md`).
- Google Search Console dhe Bing Webmaster Tools (me llogarinë e pronarit).
- Testi me 2 persona dhe testi i statistikave nga telefoni.
- Autori / «Rreth nesh».

## Regjistri i seancave

### 14.12.2026
- U krijua ky ditar dhe aftësia `pasqyra-e-kosoves`; u shkrua manuali i punës me Claude.
- Gjendja: të gjithë workflow-t `success` (Publiko, Përditëso të dhënat, Arkivo dokumentet); `kontrollo_dyqanet.py` kalon, me paralajmërimin për emailin e kontaktit.
- Puna e fundit para kësaj seance: moduli «Shqetësimet e qytetarit» në faqen e parë (14.12, 16:38).
- Mbetet: prioritetet 1–10 më lart.
