# Gate 3 maquette — review sources

## Status

**GATE_3_ROUTE_AND_L05_S02_GATE_4_REVIEW_APPROVED_PROMOTED_CANDIDATE_VISUAL_APPROVED_FINAL_REVIEW_PENDING.** Gate 2 structural approval, Gate 3 maquette/glossary approval, the disclosed school-designed mapping route, the narrow L05-S02 CE2/Gate 4 review-content approval, the historical pre-redesign L05-S02 rendered visual review approval, the original 2027-01-01 `approve_all_four` decision (preserved as history), and the later `approve_visual_candidates` plus `promote` decisions were recorded. The glossary is locked for pilot preparation. The historical pilot visual approval applies only to its earlier pre-redesign PDFs; the current promoted-candidate visual decision applies only to the exact student, teacher, maquette, and glossary review PDF hashes recorded in `edition-2027-2028/review/ce2-pilot-visual-review-approval.md`. Final print, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending. This is not a certified curriculum, approval of other sessions, or a print-ready book. The promoted PDFs retain candidate/pending internal labels because the exact candidate bytes were approved; metadata propagation did not edit them, and changed versions require fresh visual approval.

## Review outputs

- `edition-2027-2028/review/maquette-review.pdf` — 44 pages: 40 front/back cover designs for the 10 student practice books and 10 teacher manuals, plus style, full contrast matrix, exact soroban reference, and mascot reference pages.
- `edition-2027-2028/review/glossary-review.pdf` — 20 pages covering all 318 review glossary terms.
- `edition-2027-2028/review/ce2-pilot-student-review.pdf` — 9-page L05-S02 student review without answer keys.
- `edition-2027-2028/review/ce2-pilot-teacher-review.pdf` — 11-page L05-S02 teacher review with scripts, states, and keys.
- `edition-2027-2028/review/ce2-pilot-visual-review-approval.md` — historical pre-redesign approval, the original `approve_all_four` decision preserved as history, and the later `approve_visual_candidates` plus `promote` decision for all four promoted PDFs, with page counts and SHA-256 values; final print remains pending.
- `edition-2027-2028/review/history/pre-promotion/` — original PDF bytes and hash manifest preserved before promotion.
- `edition-2027-2028/review/candidates/candidate-review.json` / `.md` — candidate history, current promotion, validation, and teacher-cover wording clarification.
- `../glossary.json` — machine-readable glossary and user-approved lock metadata.
- `../maquette-report.md` and `../maquette-report.json` — acceptance checklist and evidence.
- `../style-report.json` — measured text/background contrast pairs.
- `../soroban-validation.json` — independent SVG bead-count and state check.
- `../pilot/ce2-pilot-validation.json` / `.md` — independent L05-S02 content and simulator validation.

Review PDFs are written to the plain `edition-2027-2028/review/` folder so they can be opened by the user. The `.typ` sources and original SVG assets are the reproducible source chain; regenerate the review PDFs with the commands below.

## Rebuild

From the repository root:

```bash
python3 edition-2027-2028/commun/maquette/build_maquette.py
python3 edition-2027-2028/commun/pilot/build_ce2_pilot.py
python3 edition-2027-2028/commun/pilot/validate_ce2_pilot.py
```

To generate maquette sources and reports without invoking Typst:

```bash
python3 edition-2027-2028/commun/maquette/build_maquette.py --skip-compile
```

The maquette build reads `../progression.json` and `../charte.json`; it does not modify the progression or the old edition. Typst is invoked with the edition directory as its project root so the supplied logos and vector assets remain in their original locations. The pilot builder is separate and reads the same canonical progression. **The four visually approved, promoted PDFs are byte-bound approval artifacts:** do not replace them during a metadata-only update. A rebuild that replaces them requires revalidation and fresh visual approval before the approval can be carried forward. Their candidate/pending internal labels are retained in the exact approved bytes; the external promotion is recorded in the canonical metadata and review registers.

## Design decisions and remaining review gates

- Working Oak green is `#008968`. It measures **4.32:1** on the review paper and is therefore used only as a decorative accent, not for small text.
- French body text uses accessible dark green `#006B50`; white text on dark green `#00513E` is used for the dark band. The report lists every used pair and the raw-green diagnostic.
- Level accents are decorative. Level, class, language, and book type are always written in text.
- Logos are embedded by width only, preserving their source aspect ratios. Their source hashes are unchanged; the current review PDFs have visual approval, but final placed-logo crop, bleed, quality, and print certification remain separate pending gates.
- The soroban SVG has three rods, each with exactly one upper bead and four lower beads. Its example state is 530; arrows and finger labels are annotations, not exercises.
- The pilot state SVGs use the same exact 1:4 rule and include machine-readable rod/bead positions for independent validation.
- The mascot and school/market/home scenes are original SVG code. The same character definition is reused in every scene.
- The glossary is derived from every math notion and technique pair in the progression plus core routine/assessment terms. It was locked by user approval on 2027-01-01 for pilot preparation; terminology changes require a new review.

## Not generated or not approved

Only the L05-S02 review exercises, dictation scripts, simulator-verified answers/rubrics, intermediate states, and teacher scripts have been generated. No other CE2 session, assessment key, final cover, finished book, audio, or print-ready PDF has been generated. The school-designed mapping route and its CM2/MYP 1 design treatment are approved. The pilot's historical rendered visual approval applies only to its earlier pre-redesign PDFs; the original `approve_all_four` decision is preserved as history; the later `approve_visual_candidates` and `promote` decisions cover the four promoted candidate PDFs for their exact current hashes. Official curriculum certification/age equivalence, final print, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending. Any changed PDF requires revalidation and fresh visual approval.
