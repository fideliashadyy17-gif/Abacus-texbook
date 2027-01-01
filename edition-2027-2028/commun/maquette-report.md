# Gate 3 maquette — review draft

**Status:** `GATE_3_ROUTE_AND_L05_S02_GATE_4_REVIEW_APPROVED_PROMOTED_CANDIDATE_VISUAL_APPROVED_FINAL_REVIEW_PENDING`

Gate 2 structural approval, Gate 3 maquette/glossary approval, the disclosed school-designed mapping route, and the narrow L05-S02 CE2/Gate 4 review-content approval were recorded on 2027-01-01. The historical pre-redesign approval and original approve_all_four decision are preserved separately; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs for their current hashes. The promoted PDFs retain candidate/pending internal labels; any further replacement requires revalidation and fresh visual approval. The glossary is locked for pilot preparation. Final print, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending. This is not a certified curriculum, approval of other sessions, or a print-ready book.

## Review files

- `review/maquette-review.pdf` — 40 front/back cover designs for 10 student books and 10 teacher manuals, plus style, contrast, soroban, and mascot references.
- `review/glossary-review.pdf` — full review glossary derived from the progression.
- `commun/glossary.json` — machine-readable glossary; locked by user approval on 2027-01-01 for pilot preparation.
- `commun/style-report.json` — measured colour pairs and the raw-green diagnostic.
- `commun/soroban-validation.json` — independent SVG bead-count/state check.
- `review/ce2-pilot-student-review.pdf` and `review/ce2-pilot-teacher-review.pdf` — L05-S02 review artifacts only; see `commun/pilot/ce2-pilot-validation.json`.
- `review/ce2-pilot-visual-review-approval.md` — historical pre-redesign approval, the original approve_all_four decision preserved as history, and the later approve_visual_candidates decision plus the promote selection for all four promoted candidate PDFs; final print remains pending.

## Important accessibility finding

The working Oak green **#008968** on paper measures **4.32:1**, below 4.5:1. It is retained only as a decorative accent. French body text uses **#006B50**, and white text on dark green **#00513E** is used where needed.

## Acceptance checklist

- [x] **Working Oak green confirmed by user item 2** — `PASS_WITH_SCOPE`. #008968; exact CSS declaration remains uncertified
- [x] **Used text/background colour pairs meet 4.5:1** — `PASS`. style-report.json; institutional redesign visual review approved; rendered grayscale/final print review pending
- [x] **Raw #008968 on white is not used for small text** — `PASS`. diagnostic ratio 4.32:1; accessible French text is #006B50
- [x] **Titles use dark ink on light paper for grayscale legibility** — `PASS_PROGRAMMATIC`. style-report.json; institutional redesign visual review approved; grayscale/final print review pending
- [x] **Ten levels have student and teacher front/back cover designs** — `GENERATED`. 40 review pages; not final covers
- [x] **PDF text stays inside the page and bleed-safe area without text-block overlaps** — `PASS`. maquette-report.json pdf_page_bounds; programmatic check, not visual approval
- [x] **Review PDFs embed their fonts** — `PASS`. maquette-report.json pdf_page_bounds fonts; final print/PDF/X review still pending
- [x] **Soroban is exactly 1:4 on every rod** — `PASS`. soroban-validation.json
- [x] **Mascot is original vector code and reused across scenes** — `GENERATED`. commun/mascots/*.svg; institutional redesign visual review approved; final print review pending
- [x] **Glossary covers all progression math and technique pairs** — `PASS`. glossary.json and glossary-validation result in this report
- [x] **English decimal-point and thousands-comma notation is used in both languages** — `PASS`. maquette-report.json number_notation; generated Typst, glossary, and SVG text scanned
- [x] **Logos copied unchanged and placed by width only** — `PASS_SOURCE_HASHES`. brand-report.json; institutional redesign visual review approved; final placed-logo/print certification pending
- [x] **Collection name and bilingual designer credit present** — `PASS_SOURCE_CHECK`. maquette.typ; institutional redesign visual review approved; final print review pending
- [x] **Glossary locked** — `LOCKED_BY_USER`. glossary.json lock.status
- [x] **User maquette approval** — `APPROVED_2027-01-01`. Gate 3 user decision; institutional redesign visual review approved separately; final print/PDF review remains separate
- [x] **L05-S02 pre-redesign two-PDF rendered visual review** — `APPROVED_HISTORICAL_PRE_REDESIGN_2027-01-01`. Historical pilot-only decision; by itself it does not approve the institutional redesign, maquette, or final print; the separate four-PDF decision is recorded below
- [x] **Institutional redesign visual review of all four promoted candidate PDFs** — `APPROVED_VISUAL_ONLY_2027-01-01`. User decision approve_visual_candidates for the promoted student, teacher, maquette, and glossary PDFs; previous approve_all_four original decision preserved in metadata; not final print or books
- [ ] **Final grayscale, crop/bleed, and print/PDF review of every maquette page** — `PENDING_FINAL_PRINT_PDF_REVIEW`. Four promoted candidate PDFs visually approved and promoted; grayscale, crop/bleed, and final print certification remain pending
- [x] **Disclosed school-designed mapping route, including CM2 primary and MYP optional challenge** — `APPROVED_2027-01-01`. progression.json subsequent_approvals.curriculum_mapping_school_designed_route; not official certification
- [ ] **Current official curriculum certification and official CM2/MYP 1 age/content equivalence** — `PENDING`. progression.json mapping_gaps; public sources remain limited
- [x] **CE2/Gate 4 pilot review approval and generated content** — `APPROVED_L05_S02_REVIEW_ONLY_2027-01-01`. L05-S02 only; see pilot/ce2-pilot-validation.json; other sessions and final deliverables remain separate

## Explicitly not done

Only the L05-S02 review exercises, dictation scripts, simulator-verified answers/rubrics, intermediate states, and teacher scripts have been generated. No other CE2 session, assessment key, final cover, finished book, audio, or print-ready PDF has been generated. The historical pre-redesign approval and original approve_all_four decision are preserved separately; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs for their current hashes. The promoted PDFs retain candidate/pending internal labels; any further replacement requires revalidation and fresh visual approval. Official curriculum certification/age equivalence, final print, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending.
