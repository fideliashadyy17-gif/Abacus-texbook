# Audit of the old AICB edition

**Project:** MERIDIAN Abacus mental Maths Collection — 2027–2028 edition  
**Client:** Abacus International Center of Benin (AICB), used by Oak International School, Cotonou  
**Audit date:** 2027-01-01  
**Scope:** Read-only review of the supplied old edition in `OAK File/` and `OAK File.zip`. No old PDF was edited, renamed, moved, or deleted.

## Method and evidence limits

- Inventoried all **48 PDFs** in the eight old-edition folders.
- Extracted the PDF text layer with PyMuPDF and inspected page markers, headings, session labels, answer-key references, French text, and repeated boilerplate.
- Rendered 16 PNGs representing eight cover/interior page pairs into `.audit/covers/` at 90 dpi. This agent cannot visually inspect those PNGs; cover appearance therefore remains subject to user visual review.
- Findings labelled **confirmed** are text-layer findings, not a substitute for visual or mathematical certification. **Sample-limited** means the check covered the named files, not every old file.

## 1. Inventory and format

The old edition contains 48 PDFs in these folders:

| Old folder | Contents |
|---|---|
| `KG TO G1 Six files` | KG files |
| `G2 TO G3` | G2/G3 files |
| `G4` | G4 files |
| `G5` | G5 files |
| `G6` | G6 files |
| `G 7` | G7 files (the space in the folder name is significant) |
| `G8` | G8 files |
| `G9` | G9 files |

Each folder generally contains separate English and French teacher manuals, student practice books, and assessment books. Representative page counts observed:

- KG teacher manual: 82 pages; KG student practice book: 87 pages.
- G2/G3 teacher manual: 44 pages; student practice book: 44 pages.
- G4 teacher manual: 81 pages; student practice book: 83 pages; assessment book: 26 pages.
- G5, G7, G8, and G9 teacher manuals: 55 pages each; their student practice books: 56 pages each.

**Audit implication:** the old package is not the required new package. The new specification requires exactly **20 integrated bilingual books** (10 levels × student book + teacher manual), with no separate assessment book. Assessments must be integrated into those books.

## 2. Structure and duration — confirmed old-edition variation

The old files do not use one consistent structure:

- The KG teacher manual uses **12 modules × 2 sessions = 24 lessons**, with **40-minute** session labels.
- The G4 teacher manual uses **3 modules × 12 sessions = 36 sessions**, with **90-minute** session labels.
- The G7 teacher manual also shows three modules of 12 sessions and **90-minute** labels.
- The G2/G3 teacher manual contains **75-minute** session labels.

These are old-edition facts, not recommendations. The new edition overrides them with **6 modules per level, 35 sessions per level, and exactly 45 minutes per session**. The front module passerelle and entry test are outside the 35 sessions.

## 3. Bilingual defects — confirmed in the extracted text

### 3.1 Separate language booklets and copied English content

The old package uses separate EN and FR booklets rather than one integrated English-first/French-directly-below format. French assessment material contains English instructions verbatim. Examples found in `G4__30B_AICB_C1_Core_Assessment_Book Fr.txt` include:

- `Start / estimate`
- `Start 4; move +5, then −4. Answer =`
- `Start 3; move +5, then −3. Answer =`

This confirms bilingual leakage in at least the sampled French assessment book. The new edition must generate both language versions from the same machine-readable source, with English first and French immediately below, and must pass automated language-leakage checks.

### 3.2 Incorrect French heading `DÉPÔT`

An exact Unicode search subsequently confirmed **174 occurrences of `DÉPÔT` across seven French student practice books**:

- G7: 24
- G2/G3 (`... Student_Practice_Book Fe.txt`): 18
- G4: 36
- G5: 24
- G6: 24
- G8: 24
- G9: 24

Example: `DÉPÔT Estimez, construisez/lisez la valeur de départ...`  
The intended French heading should be **`DÉPART`**, not `DÉPÔT`. This defect is therefore confirmed in the text layer; it is not merely a speculative concern.

### 3.3 Truncated French footer text

The extracted text contains truncated footer candidates such as `CAHIER D` and `CAHIER D’` in multiple French student books, while other headers contain the full `CAHIER DE L’ÉLÈVE` / `CAHIER D’EXERCICES DE L’ÉLÈVE`. The KG French student book shows all three forms on the same extracted page: a full header, a truncated `CAHIER D`, and a full footer.

**Audit implication:** new headers, footers, and running text must be checked by extraction and by visual review for truncation; a full header does not prove that the footer is complete.

## 4. Answer keys — confirmed in KG; sample-limited missing-key finding elsewhere

- The KG English assessment book contains a real key section: `PART XVI — ANSWER KEYS`, followed by `ANSWER KEYS 1/9`, `ANSWER KEYS 2/9`, and subsequent item/key tables.
- In the inspected English G4 and G7 teacher manuals and their English assessment books, the text refers to a **controlled Answer Key**, but no answer-key section was found in the extracted page content. The G4 student book likewise refers to answers in the controlled teacher answer key.
- This is a **sample-limited confirmed text-layer finding** for those named files. It is not a claim that every old PDF lacks a key. The new edition will not copy this arrangement: every student exercise and integrated assessment must have a generated, explicit answer key in the corresponding teacher manual, with page/session mirroring.

## 5. Repetition and reusable teaching patterns

The old teacher manuals contain substantial repeated boilerplate. For example, the G4 English teacher manual repeats a demonstration instruction 36 times and a transfer-task instruction 36 times; the G7 English teacher manual repeats them 24 times each. Repeated footers also occur dozens of times.

This supports avoiding copy-pasted session scripts in the new edition. At the same time, the old edition contains useful patterns worth reusing without copying defective content:

- KG’s labelled teaching acts: materials, abacus procedure, teacher demonstration, order of activities, exact listening script, common error/correction, evidence gate, and home/parent follow-up.
- The listening-script table with spoken item and answer.
- The G4 teaching routine: declare start, inspect availability/presence/place/zone, explain need, name finger/direction, move in order, freeze/read/estimate, record answer/error.
- SUPPORT / CORE / EXTENSION / CHALLENGE differentiation.
- Module maps, session IDs, and cross-references.

## 6. Method, currency, and attribution constraints

The old teacher manuals state that the soroban vector is independently authored and that inaccessible proprietary UCMAS books were not reviewed. The new edition must use the **UCMAS method exclusively** (soroban 1:4, complements to 5 as “small friends”, complements to 10 as “big friends”, mental visualization, and finger gestures), while observing all non-negotiables: no UCMAS branding, no copied UCMAS material, and no accreditation claim.

Old money examples exist, but new amounts must be credible F CFA amounts with correct units and English number notation (`1,000.50`, decimal point; thousands comma) in both languages. No old exercise, dictation, or answer will be reused without independent generation and verification.

## 7. Cover and visual review

Sixteen PNGs were rendered in `.audit/covers/`, covering front covers and selected interior pages for KG, G2/G3, G4, G5, G7, G9, and teacher-manual samples. Text extraction alone cannot establish:

- whether a cover title is readable;
- whether a cover abacus looks like a board game;
- whether the front/back covers look amateurish;
- whether contrast, bleed, image resolution, or font embedding is correct.

These visual checks remain **pending user review**. No old cover is approved by this audit.

## 8. Brand research — working green confirmed; final validation pending

- Oak site: `https://oisbenin.bj/`.
- The site’s WordPress media API identifies an asset titled **Green Logo**, media ID **13077**, with source URL  
  `https://oisbenin.bj/wp-content/uploads/2025/06/Green-Logo-scaled.png`  
  and dimensions **2560 × 1214 px**.
- A downloaded candidate is stored as `image-search/oak-international-school-cotonou-benin-l-5.png`. Pixel sampling found the solid colour **#008968 / rgb(0, 137, 104)**. The user confirmed item 2, so this is the working green; it is not a certified CSS declaration or final logo approval.
- The generic `school-district` theme stylesheet was reachable, but no exact Oak green declaration has been certified from it yet. The earlier theme slug and stylesheet URL were not a reliable source for the brand colour.
- The AICB logo was subsequently supplied as `AICB_logo_high_resolution.png` (4800 × 3300 RGB PNG, 230827 bytes, no embedded DPI metadata). The Oak candidate was also supplied as `Sans titre.png` (2560 × 1214 palette PNG, 35560 bytes, no embedded DPI metadata). Both were copied unchanged into `edition-2027-2028/commun/assets/logos/` and hash-checked; see the brand report. Supplying a PNG is not final logo approval or visual inspection.
- The user replied `1. approved 2 . confirmed` on 2027-01-01. This records approval of audit item 1 and confirmation of the Oak-green item 2 only. The working green remains **#008968 / rgb(0, 137, 104)**; no exact CSS declaration was certified, and this is not final logo approval or old-cover visual review.

## 9. Audit gate checklist

### Completed by this audit

- [x] Inventory all 48 old PDFs without modifying them.
- [x] Extract and inspect the old text layer.
- [x] Compare old module/session structures and durations with the new requirements.
- [x] Check separate EN/FR booklets and identify bilingual leakage.
- [x] Check `DÉPÔT`, truncated footer candidates, and answer-key sections/references.
- [x] Identify reusable teaching routines and repetition risks.
- [x] Record the toolchain and brand-research limitations.
- [x] Leave the old edition untouched; new work is confined to `.audit/` and the `edition-2027-2028/` draft/brand area.

### Gate decisions and remaining review

- [x] User approved audit item 1 on 2027-01-01 (`1. approved`); no agent visual inspection is claimed.
- [ ] User visually reviews the old cover samples (the agent cannot make that judgement from PNGs).
- [x] User supplied the AICB PNG (4800 × 3300; nominal full-A4-width resolution ≈580 dpi). Final placed-size and logo approval remain pending.
- [ ] User validates the retrieved Oak logo asset for final use. A candidate was supplied and is byte-identical to the downloaded green candidate, but final logo approval is pending.
- [x] User confirmed item 2, so **#008968** remains the working Oak green. The exact CSS declaration is still not certified.
- [x] User approved the Gate 2 structural progression draft on 2027-01-01 for Gate 3 development. This approval does not certify the per-level curriculum correspondence or final page budgets.
- [x] User approved the Gate 3 Typst maquette and glossary on 2027-01-01; the glossary is locked for pilot preparation. The maquette's own final visual/print review remains separate.
- [x] User selected the disclosed school-designed mapping route on 2027-01-01. This approves an original school-specific sequence using broad public-source notions only; it does not certify official curriculum alignment, copy protected material, or authorize generated content.
- [x] CM2/MYP 1 design treatment is resolved for school design: CM2 remains the primary Beninese class and MYP strands are optional challenge only. Official age/content equivalence remains uncertified.
- [ ] Current official curriculum certification and official CM2/MYP 1 age/content equivalence remain pending.
- [x] User approved the narrow L05-S02 CE2/Gate 4 review-content generation and simulator-verification scope on 2027-01-01 (`confirm_approve`). This does not authorize the other 34 CE2 sessions or final books/covers.
- [x] The L05-S02 student/teacher review package and independent simulator/PDF validation were generated.
- [x] User approved the rendered visual review of the two L05-S02 review PDFs on 2027-01-01 (`approve_visual_review`); this is limited to those PDFs. Final print review and the maquette's own visual/print review remain pending.
- [ ] Other CE2 sessions, final books/covers, audio, bridge/entry-test items, and print-ready PDFs remain unauthorized or not generated.

**Audit status:** internal audit complete; user approved audit item 1, confirmed the working Oak-green item 2, supplied both logo PNGs, approved the Gate 2 structural draft and Gate 3 maquette/glossary, selected the disclosed school-designed mapping route, approved the narrow L05-S02 Gate 4 review package, and approved the rendered visual review of its two review PDFs (`approve_visual_review`). Old-cover visual review, final logo/brand approval, exact CSS certification, official curriculum certification, official CM2/MYP 1 equivalence, other CE2 sessions, final books/covers, audio, print-ready deliverable PDFs, final print review, and the maquette's own visual/print review remain pending or unauthorized as applicable. A structural validator, an approved review Typst maquette with a locked glossary, and the L05-S02 review artifacts now exist; no final books or print-ready deliverable PDFs have been created.
