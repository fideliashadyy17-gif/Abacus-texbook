# MERIDIAN 2027–2028 — common drafting area

## Current gate and approval scope

**Gate 2 structural draft, Gate 3 maquette/glossary, the disclosed school-designed mapping route, the narrow L05-S02 CE2/Gate 4 review-content approval, the historical pre-redesign L05-S02 rendered visual review approval, the original 2027-01-01 `approve_all_four` institutional-redesign visual decision (preserved as history), and the later `approve_visual_candidates` plus `promote` decisions are recorded.** The canonical machine-readable plan is `progression.json`; `progression.md` is its generated readable view. The approved structural plan contains 10 levels × 35 sessions = **350 planned sessions**, six modules per level, and 130 assessment placements (13 per level). The current promoted-candidate visual decision covers the exact student, teacher, maquette, and glossary review PDF hashes recorded in `../review/ce2-pilot-visual-review-approval.md`; final print review, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending.

The maquette is an approved Typst review draft with 20 book-cover designs and a locked 318-term glossary. It is not a certified curriculum alignment or a finished book. The separate Gate 4 approval covers only the L05-S02 review package: six core exercises, six dictation scripts, six separated home-practice items, intermediate soroban states, explicit answer keys/rubrics, and teacher scripts. The earlier rendered visual approval applies only to the two pre-redesign L05-S02 PDFs; the original `approve_all_four` decision applies to the four original PDFs and is preserved as history; the later `approve_visual_candidates` and `promote` decisions apply to the four exact promoted candidate PDFs. None of these decisions covers the other 34 CE2 sessions, final covers/books, audio, official curriculum certification, final print, or the maquette's own final print/PDF review. The promoted PDFs retain candidate/pending internal labels because the exact candidate bytes were approved; canonical metadata records the external decision, and any changed artifact requires revalidation and fresh visual approval.

## Files

- `progression_data.py` — original hand-authored draft data and source/evidence register.
- `build_progression.py` — deterministic generator for the JSON and Markdown views, including recorded approval metadata.
- `progression.json` — canonical machine-readable progression, source metadata, technique catalog, sessions, assessments, correspondence, uncertainties, page budgets, and approval scope.
- `progression.md` — readable generated view for review.
- `validate_progression.py` — independent structural validator; writes `progression-validation.json` and `.md`.
- `validate_books.py` — independent generated-PDF text, page, geometry, cover and approved-review-hash validator; it never rebuilds a PDF. See `book-qc.md` for the current candidate-review scope.
- `prepare_print_review.py` — creates non-destructive copies in `../books/print-review/` with explicit A4 trim/art boxes and 3 mm bleed; it never changes the visual-candidate PDFs.
- `validate_prepress.py` — independent page-box, font, raster-resolution, geometry and file-set validator for the print-review copies. See `prepress-review.md` and `prepress/`.
- `book-visual-approval.json` — hash-bound record of the user's visual-candidate approval for the print-review gate only; it does not approve final print or curriculum certification.
- `book-print-review-approval.json` — hash-bound record of approval to begin physical print/grayscale/crop/bleed review; physical print, imposition/binding, and final delivery remain pending.
- `review_design.py` — shared institutional Typst presentation primitives; no curriculum or approval data.
- `render_review_pngs.py` — renders the four current review PDFs to `../review/png/`; requires PyMuPDF.
- `../review/ce2-pilot-gate-4-review.md` — Gate 4 decision record and review-package index.
- `../review/ce2-pilot-visual-review-approval.md` — historical pre-redesign approval, the original `approve_all_four` decision and hashes preserved as history, and the later `approve_visual_candidates` plus `promote` decision for the four exact promoted PDFs; final print remains pending.
- `../review/history/pre-promotion/` — byte-for-byte backups of the four original review PDFs and `original-hashes.json`.
- `../review/candidates/candidate-review.json` / `.md` — candidate hashes, separate historical/current decisions, promotion status, post-promotion validation, and teacher-cover wording clarification.
- `pilot/soroban_simulator.py` — deterministic integer-scaled multiplication/repeated-addition simulator with rod states, column audits, and legal bead-action records.
- `pilot/build_ce2_pilot.py` — builds the original bilingual L05-S02 review content, Typst sources, vector state diagrams, and review PDFs.
- `pilot/validate_ce2_pilot.py` — independent arithmetic, prerequisite, bead-replay, dictation, SVG, notation, contrast, brand-hash, and PDF structural validator.
- `pilot/test_soroban_simulator.py` — five focused simulator regression tests, including zero-shift and unchanged-digit carry cases.
- `pilot/ce2-pilot.json` — generated content, simulations, answer keys/rubrics, teacher scripts, and approval scope.
- `pilot/ce2-pilot-validation.json` / `.md` — independent pilot evidence; the historical pre-redesign visual approval and original institutional decision are preserved separately, the promoted-candidate four-PDF visual approval is bound to the current hashes, and final print plus the maquette's own final print/PDF review remain pending.
- `../review/ce2-pilot-student-review.pdf` — 9-page student review without answer keys.
- `../review/ce2-pilot-teacher-review.pdf` — 11-page teacher review with scripts, states, and keys.
- `verify_brand_assets.py` — byte/hash and nominal print-resolution checks for the supplied logos.
- `brand-report.json` / `brand-report.md` — logo evidence, working green, hashes, and resolution limits.
- `assets/logos/` — unchanged copies of the two supplied PNGs.
- `charte.json` / `style-report.json` — review palette and measured contrast evidence.
- `glossary.json` — 318-term glossary, locked by user approval on 2027-01-01 for pilot preparation.
- `maquette/` — reproducible Typst sources, review PDFs, and build script; see `maquette/README.md`.
- `mascots/` and `soroban.svg` — original vector review assets.

## Rebuild and validate

From the repository root:

```bash
python3 edition-2027-2028/commun/build_progression.py
python3 edition-2027-2028/commun/validate_progression.py
python3 edition-2027-2028/commun/pilot/build_ce2_pilot.py
python3 edition-2027-2028/commun/pilot/validate_ce2_pilot.py
python3 edition-2027-2028/commun/pilot/test_soroban_simulator.py
python3 edition-2027-2028/commun/maquette/build_maquette.py
python3 edition-2027-2028/commun/verify_brand_assets.py
python3 .audit/build_mapping_review.py
python3 edition-2027-2028/commun/render_review_pngs.py
```

For the generated ten-level book candidates, use the separate non-destructive prepress workflow (never `render_review_candidates.py` for the protected review PDFs):

```bash
/tmp/abacus-venv/bin/python edition-2027-2028/commun/validate_books.py
/tmp/abacus-venv/bin/python edition-2027-2028/commun/prepare_print_review.py
/tmp/abacus-venv/bin/python edition-2027-2028/commun/validate_books.py --books-dir books/print-review
/tmp/abacus-venv/bin/python edition-2027-2028/commun/validate_prepress.py
```

The progression generator rewrites `progression.json` and `progression.md`; do not hand-edit only one of them. The pilot generator reads the canonical progression and writes the pilot JSON, Typst sources, SVG states, and two review PDFs. The independent validators exit nonzero on failure. A structural or programmatic PASS does **not** approve curriculum content, final print quality, or print readiness. The historical pre-redesign pilot rendered visual approval, the original `approve_all_four` decision, and the later promoted-candidate decision remain separate. The current decision is bound to the four recorded PDF SHA-256 values; changed PDFs require revalidation and fresh visual approval rather than inheriting it. **Do not replace or rebuild those approved PDFs during a metadata-only update.** A full rebuild that replaces them is a new artifact for this approval binding, even if its rendered pages look identical; preserve the approved files or obtain fresh visual approval before validation. The promoted PDFs' candidate/pending internal status labels are intentionally retained in the exact approved bytes during metadata propagation. `render_review_pngs.py` regenerates only the four current review PDF folders under `../review/png/`; it does not touch old-edition PDFs.

To generate sources/reports without invoking Typst for the maquette, use `python3 edition-2027-2028/commun/maquette/build_maquette.py --skip-compile`. The pilot builder also supports `--skip-compile`, but the review PDFs must be compiled before PDF validation.

After a maquette provides final placed logo widths, run:

```bash
python3 edition-2027-2028/commun/verify_brand_assets.py --aicb-width-mm WIDTH_MM --oak-width-mm WIDTH_MM
```

## Structure encoded in the draft

- Levels: Maternelle 2/KG, CI/G1, CP/G2, CE1/G3, CE2/G4, CM1/G5, CM2/G6, 6e/G7, 5e/G8, 4e/G9.
- Module session counts: **6, 6, 6, 6, 6, 5 = 35** per level.
- Every session: 45 minutes, once weekly, one main objective, one double page in each book, bilingual labels, one abacus focus, bounded dictation parameters, linked mathematics, and separated home practice.
- Assessments per level: six module **Je fais le point** checks, six embedded mini-checks, and one final review. Module checks are at sessions 6, 12, 18, 24, 30, and 34; the final review is session 35. Mini-checks are embedded at module midpoint and do not add sessions.
- Bridge module and entry test: pages 5–8, outside the 35 sessions. Entry items and placement rubric are still to be generated.
- Page budgets are proposed per level and divisible by four. Session spreads account for 70 pages per book; front matter, bridge/test, module overviews, glossary, and supplement complete the budget. Covers are separate.
- Technique introductions and prerequisites are explicit. The method identifier means original content following the requested UCMAS method, with no UCMAS branding or accreditation claim.

## Evidence and approval limits

The source register distinguishes historical documents, official framework pages, search metadata, failed fetches, and unofficial aggregators. Current official Beninese year-by-year programmes, complete NCERT/CBSE/Oxford correspondence, and year-specific MYP content are **not certified**. The CM2/MYP 1 design treatment is approved for school design only: CM2 remains primary and MYP is optional challenge; official age/content equivalence remains uncertified.

The user approved audit item 1, confirmed the working Oak-green item 2 (`#008968`), approved the Gate 2 structural draft and Gate 3 maquette/glossary, selected the disclosed school-designed mapping route, gave `confirm_approve` for the L05-S02 Gate 4 review package, gave `approve_visual_review` for the two pre-redesign L05-S02 review PDFs on 2027-01-01, subsequently selected `approve_all_four` for the four original institutional-redesign review PDFs, and later selected `approve_visual_candidates` followed by `promote` for the four promoted candidate PDFs on 2027-01-01. The historical, original institutional, and current promoted-candidate visual decisions are separate and hash-bound. Both logo PNGs were supplied and copied unchanged. Final logo/placed-size approval, old-cover visual review, exact CSS/rendered-contrast certification, grayscale/crop/bleed certification, final print review, the maquette's own final print/PDF review, official curriculum certification, official CM2/MYP 1 equivalence, other CE2 sessions, final books/covers, audio, and print-ready PDFs remain pending or unauthorized as applicable. The raw `#008968` on paper is below 4.5:1, so the maquette uses it only as a decorative accent and uses `#006B50` for French body text.

The active working branch is `arena/c47d4276-abacus-texbook`.
