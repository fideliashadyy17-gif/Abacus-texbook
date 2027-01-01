# MERIDIAN 2027–2028 — book candidate QC

**Status: visual candidates and print-review copies approved for their respective review gates on 2027-01-01; programmatic QC and prepress checks PASS; physical print review and delivery remain pending.**

This report does not approve the books as final print products, certify official curriculum alignment, authorize audio, or approve grayscale/crop/bleed. The 40 PDFs in `books/` are the visually approved candidates; the 40 copies in `books/print-review/` are prepress review copies, not a final delivery.

## Rebuilt scope

- All ten levels (`KG`, `G1`–`G9`) were rebuilt after the latest layout/guide edits.
- Each level has **128 student pages** and **164 teacher pages** in the derived layout.
- Each of the 20 cover PDFs has three pages: front, spine, back. The spine text is rotated and the measured page geometry is within bounds.
- The canonical proposed budgets remain `proposed_not_validated`; they are not represented as approved budgets.

## Automated checks

- Generated content validation: **7,588/7,588 PASS**.
- Independent book validator: **254/254 PASS** on both the visual candidates and the print-review copies (25 checks per level plus four approved-review hashes).
- Independent prepress validator: **40 PDFs / 2,980 pages PASS**; A4 TrimBox/ArtBox, 3 mm BleedBox, embedded fonts, page geometry, and file set checked.
- Progression validator: **8/8 PASS**; 10 levels, 350 sessions, 130 assessments.
- CE2 pilot validator: **11/11 PASS**.
- Soroban simulator: **5/5 tests PASS**.
- Brand asset check: PASS; final placed-size/visual approval remains pending.
- The four approved review PDF SHA-256 values still match; `render_review_candidates.py` was not run.

The reproducible validator is `commun/validate_books.py`. Run it with the PyMuPDF environment used for this build:

```bash
/tmp/abacus-venv/bin/python edition-2027-2028/commun/validate_books.py \
  --json /tmp/book-validation.json --markdown /tmp/book-validation.md
```

## Visual review performed

- Contact-sheet inspection of student glossary pages 113/120/128 and teacher glossary pages 149/156/164 for every level.
- Contact-sheet inspection of teacher common-error/help pages 141/144/148 for every level.
- Higher-resolution inspection of dense glossary and correction pages, including G1 teacher p148 and G9 teacher pp141/164.
- Front, back, and spine inspection of all 20 covers, with higher-resolution spine checks.

No obvious clipping or overflow was seen in these inspected views. The user explicitly approved these visual candidates for the next print-review gate on 2027-01-01; this is not final print approval.

Grayscale contact sheets for all levels' glossary/common-error pages and all covers/spines are saved in `commun/prepress/` and were inspected without an obvious readability or clipping defect. See `commun/prepress-review.md` for the prepress evidence.

## Pending gates

1. Physical final print review, including grayscale/crop/bleed and cover imposition/binding; the print-review copies have been approved to begin this gate.
2. Audio generation and review (not generated).
3. Official curriculum alignment/certification (all ten remain `not_certified`).
4. Final delivery approval after those gates.

The protected `edition-2027-2028/review/`, `OAK File/`, and `OAK File.zip` materials were not modified by this QC pass.
