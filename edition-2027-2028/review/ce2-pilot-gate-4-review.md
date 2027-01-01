# CE2 / G4 pilot — Gate 4 decision and review record

**Status:** `GATE_4_PILOT_REVIEW_GENERATED_PROMOTED_CANDIDATE_REVIEW_APPROVED_PRINT_PENDING` — 2027-01-01  
**Content decision:** `confirm_approve`  
**Historical rendered visual decision:** `approve_visual_review` (pre-redesign PDFs only)  
**Current promoted-candidate visual decision:** `approve_visual_review` — `approve_visual_candidates`, then `promote` (four promoted review PDFs; exact hashes recorded separately)  
**Original institutional decision:** `approve_visual_review` — `approve_all_four` (preserved history; superseded by promoted-candidate approval)  
**Scope:** original bilingual EN/FR review content and simulator verification for **session L05-S02 only**; visual approval is a separate, review-only decision.

## Decision recorded

The user approved CE2/Gate 4 content generation and simulator verification on 2027-01-01. This approval authorizes the representative L05-S02 review package: exercises, intermediate soroban states, dictation terms/scripts, explicit answer keys/rubrics, and teacher scripts. It does **not** approve the whole 35-session CE2 pilot, final covers, final books, audio, print-ready PDFs, official curriculum certification, or final print approval.

A separate explicit `approve_visual_review` decision on 2027-01-01 approved only the historical, pre-redesign rendered visual review of the two earlier L05-S02 PDFs. A later `approve_all_four` selection approved the four original institutional-redesign PDFs; that decision and its hashes are preserved as previous history. The subsequent `approve_visual_candidates` and `promote` selections approved and promoted the four status-label candidate PDFs listed in `ce2-pilot-visual-review-approval.md`, bound to their current recorded SHA-256 values. None of these visual decisions approves final print, the maquette's own final print/PDF review, final covers/books, audio, other sessions, or official curriculum equivalence. The promoted PDFs retain their candidate/pending internal wording because the exact candidate bytes were approved and promoted; canonical metadata records the external approval and promotion. Any replacement requires revalidation and fresh visual approval for the changed artifact.

The disclosed school-designed mapping route remains approved as a school design only. It does not certify official Beninese, NCERT/CBSE, Oxford, or year-specific MYP correspondence. CM2 remains the primary Beninese anchor; MYP strands are optional challenge/enrichment; entry testing and teacher review govern placement.

**Teacher-cover wording:** the cover phrase `GATE 4 APPROVED 2027-01-01 — REVIEW ONLY` refers only to this narrow L05-S02 review-content decision, not final print, final books/covers, other sessions, or official curriculum certification. The candidate/fresh-review sentence remains in the exact promoted PDF as historical internal wording; the current external approval and promotion are recorded in `ce2-pilot-visual-review-approval.md`. No PDF wording was changed after approval; correcting that internal label requires a new candidate, revalidation, and fresh visual approval.

## Generated review package

| Item | Generated review content |
|---|---|
| Session | L05-S02 — G4 / CE2 / Grade 4, module 1 session 2 |
| Objective | Decimal multiplication; multi-digit multiplication review |
| Core exercises | 6: E01–E06 |
| Dictation | 6 original EN/FR spoken scripts; 12 seconds per term; 72 seconds planned speech; no audio generated |
| Home practice | 6 separated items; 15 minutes; outside the 45-minute session |
| Teacher sequence | 45 minutes including installation and pack-up |
| Soroban | Exact 1:4: one upper bead and four lower beads per rod; original vector states |
| Answer evidence | Explicit keys, working, and rubrics; simulator-verified review keys, not externally certified answers |
| Student review | `review/ce2-pilot-student-review.pdf` — 9 pages, no answer keys |
| Teacher review | `review/ce2-pilot-teacher-review.pdf` — 11 pages, scripts, states, and keys |
| Machine-readable content | `commun/pilot/ce2-pilot.json` |
| Independent validation | `commun/pilot/ce2-pilot-validation.json` and `.md` |

### Verified core answer key

| Exercise | Operation | Verified review answer |
|---|---|---:|
| L05-S02-E01 | 12 × 2 | 24 |
| L05-S02-E02 | 1.2 × 2 | 2.4 |
| L05-S02-E03 | 2.5 × 3 | 7.5 |
| L05-S02-E04 | 1.25 × 4 | 5.00 |
| L05-S02-E05 | 0.6 × 5 | 3.0 |
| L05-S02-E06 | 1.2 × 0.5 | 0.60 |

Trailing zeroes are retained where they show the scaled decimal placement. English number notation uses a decimal point and thousands comma in both languages. The pilot contains no monetary exercise; no unsupported F CFA amount or unit claim is made.

## Verification evidence

- Structural progression validator: **8/8 PASS**, 10 levels, 350 planned sessions, and 130 assessment placements.
- Independent pilot validator: **11/11 PASS**.
- Arithmetic, operand bounds, decimal placement, and prerequisites recomputed independently from the progression.
- **184 bead actions** replayed with legal 1:4 transitions and contiguous column/action ranges; five focused simulator regression tests also pass (`commun/pilot/test_soroban_simulator.py`).
- **276 recorded states** checked, including intermediate addition and column states.
- **38 SVG states** checked for exact rod/bead counts, positions, digits, and decimal markers.
- Dictation targets and bilingual number words checked against the corresponding exercise keys.
- Typst compilation: **PASS** for both review PDFs; A4 bounds, 3 mm text safe area, text-block overlap, vector bounds, and embedded-font checks passed programmatically.
- Student/teacher answer separation checked; the student PDF contains no teacher key or dictation target words.
- Pilot text contrast on paper: ink **16.111:1**, French green **6.418:1**, dark green **9.195:1**; both supplied logo hashes and nominal resolution bounds rechecked. Final placed-logo and print certification remain pending; the historical pre-redesign visual review is recorded separately below.
- Locked glossary: 318 terms, unchanged term hash, `LOCKED_BY_USER_2027-01-01`.
- The user explicitly approved the historical pre-redesign rendered visual review of the two earlier L05-S02 PDFs on 2027-01-01 (`approve_visual_review`).
- The user selected `approve_all_four` on 2027-01-01 for the original student, teacher, maquette, and glossary review PDFs; that decision and the original hashes are preserved as previous history.
- The user subsequently selected `approve_visual_candidates` and `promote` on 2027-01-01 for the four status-label candidates. The current student (9 pages), teacher (11 pages), maquette (44 pages), and glossary (20 pages) review PDFs are the exact promoted bytes. Their current SHA-256 values are recorded in `ce2-pilot-visual-review-approval.md` and canonical metadata. Final print, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending.

## Remaining gates

1. **[x] Historical pre-redesign rendered visual review:** approved by the user on 2027-01-01 for the earlier L05-S02 PDFs only (`approve_visual_review`).
2. **[x] Original institutional redesign visual review:** `approve_all_four` approved the original four review PDFs on 2027-01-01 for the exact original hashes preserved in `previous_visual_review`; this decision is superseded by the promoted-candidate approval.
3. **[x] Current promoted-candidate visual review and promotion:** `approve_visual_candidates`, then `promote`, approved the four promoted review PDFs on 2027-01-01 for the exact current hashes. This is visual approval only; the promoted PDFs retain candidate/pending internal wording because the exact candidate bytes were approved.
4. **[ ] Changed-artifact review:** any edit or regeneration that replaces a listed PDF requires revalidation and fresh visual approval for the changed version, even if it looks identical.
5. **[ ] Final print/PDF review:** remains pending, including grayscale, crop/bleed, and final placed-logo certification. The maquette's own final print/PDF review also remains separate and pending.
6. Keep final covers, final books, audio, other CE2 sessions, bridge/entry-test items, and print-ready PDFs unauthorized until separately approved.
7. Official curriculum equivalence/certification remains pending and is not implied by this pilot.
8. Do not present a book as finished while any non-negotiable check or final print verification remains undone.
