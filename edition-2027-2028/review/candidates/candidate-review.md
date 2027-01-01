# Status-label candidates — approved and promoted

**Status:** `APPROVED_AND_PROMOTED_FINAL_PRINT_PENDING`  
**Candidate generation status:** `PENDING_FRESH_VISUAL_REVIEW` (historical pre-decision state)  
**Date:** 2027-01-01

The four separate status-label candidates were visually reviewed by the user through the explicit `approve_visual_candidates` selection and then promoted through `promote`. The current files in `review/` are the exact promoted candidate bytes. This record preserves both the earlier `approve_all_four` decision for the original PDFs and the later candidate approval/promotion.

## Current promoted candidate bytes

| Candidate | Promoted path | Pages | SHA-256 | Structural validation |
|---|---|---:|---|---|
| `review/candidates/ce2-pilot-student-review.pdf` | `review/ce2-pilot-student-review.pdf` | 9 | `b08776b648951d58a1558cc54df6c973a807aba5236b7848841fe01c1e4ba8a9` | PASS |
| `review/candidates/ce2-pilot-teacher-review.pdf` | `review/ce2-pilot-teacher-review.pdf` | 11 | `4f59362d9e6a2a8c7928674dac3175c1e2b22d974e97e38d3fc094d29b33b6d0` | PASS |
| `review/candidates/maquette-review.pdf` | `review/maquette-review.pdf` | 44 | `7ac8b9d2041f0042abf19290c5f6ef1e498a24b54e5f645d01431dc1a6019a64` | PASS |
| `review/candidates/glossary-review.pdf` | `review/glossary-review.pdf` | 20 | `0c2b26d0ad2a84872a412312a74035adef3323f5d85403c01bf45cbdc82b19f9` | PASS |

The original PDFs are preserved in `../history/pre-promotion/`, and their hashes are preserved in `../history/pre-promotion/original-hashes.json` and in the `original_visual_approval` object in `candidate-review.json`. The original `approve_all_four` decision is superseded history; it is not conflated with the current candidate decision.

## Decision history

1. Historical pre-redesign `approve_visual_review`: the two earlier L05-S02 pilot PDFs only.
2. Original institutional `approve_visual_review` / `approve_all_four`: the four original institutional-redesign PDFs, with the original hashes preserved in the pre-promotion manifest and `candidate-review.json`.
3. Current `approve_visual_review` / `approve_visual_candidates`, followed by `promote`: the four promoted status-label candidate PDFs, with the current hashes in the table above.

## Validation after promotion

- Progression structural validation: **8/8 PASS**.
- Independent pilot validation: **11/11 PASS**.
- Soroban simulator regression tests: **5/5 PASS**.
- Candidate structural checks: **PASS**; page counts remain **9/11/44/20**.
- Maquette compile/PDF bounds/soroban/glossary/number notation: **PASS**; used text/background contrast pairs: **PASS**.
- The four approved PDF byte streams were rechecked after metadata propagation and remain unchanged.

## Teacher-cover wording clarification

The teacher cover says `GATE 4 APPROVED 2027-01-01 — REVIEW ONLY`. That phrase refers to the narrow **L05-S02 Gate 4 review-content decision** (`confirm_approve`), not final print approval, final books/covers, other sessions, or official curriculum certification. The cover's candidate/fresh-review sentence is retained as historical wording inside the exact approved PDF bytes; the current external approval and promotion are recorded in `promoted_candidate_approval` above. No PDF wording was changed after approval. Correcting that internal label would create a new PDF and requires revalidation plus fresh visual approval.

Final print, grayscale, crop/bleed, final placed-logo certification, final books/covers, audio, other sessions, print-ready PDFs, and official curriculum certification remain separate pending or unauthorized gates. Any further PDF replacement requires revalidation and fresh visual approval.
