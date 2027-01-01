# L05-S02 rendered visual review — user decisions

## Historical pre-redesign decision

**Decision:** `approve_visual_review`  
**Date:** 2027-01-01  
**Status:** `APPROVED_HISTORICAL_PRE_REDESIGN_RENDERED_VISUAL_REVIEW`

The user explicitly approved the rendered visual review of two **pre-redesign** L05-S02 review PDFs: a 9-page student review without answer keys and an 11-page teacher review with scripts, intermediate soroban states, and answer keys. This historical decision does not approve the institutional redesign or final print.

## Original institutional-redesign decision — preserved history

**Decision:** `approve_visual_review`  
**Selection:** `approve_all_four`  
**Date:** 2027-01-01  
**Status:** `SUPERSEDED_BY_PROMOTED_CANDIDATE_APPROVAL`

The user approved the rendered visual review of the original four institutional-redesign PDFs. Their exact SHA-256 values are preserved in `previous_visual_review` in the canonical metadata:

| Original artifact | Pages | SHA-256 |
|---|---:|---|
| `review/ce2-pilot-student-review.pdf` | 9 | `30a3ae571ff826be754097f7d29e6ec3be69874a2f7090d23a01acbbb6f84308` |
| `review/ce2-pilot-teacher-review.pdf` | 11 | `3f636250e68ee02b5f7fad11dd1571c97b813e2a1b7552175cdb98e87aa15442` |
| `review/maquette-review.pdf` | 44 | `3bf100837610e223697d05de83e76e04e25a8f334aefd8cc6fedbced6bf58ce9` |
| `review/glossary-review.pdf` | 20 | `0b7cb07fa26f5a9650433e768dfbd550bb87cbcceacf2ac2dab506a0caa26811` |

This decision is preserved as history; it is superseded by the promoted-candidate decision below.

## Current promoted-candidate decision

**Decision:** `approve_visual_review`  
**Selection:** `approve_visual_candidates`  
**Promotion decision:** `promote`  
**Date:** 2027-01-01  
**Status:** `APPROVED_PROMOTED_CANDIDATE_VISUAL_REVIEW_FINAL_PRINT_PENDING`

The user reviewed and approved the four status-label candidates visually, then explicitly approved their promotion to the review PDF paths. The current review PDFs are the exact promoted candidate bytes listed below:

| Current artifact | Pages | SHA-256 of the approved promoted PDF |
|---|---:|---|
| `review/ce2-pilot-student-review.pdf` | 9 | `b08776b648951d58a1558cc54df6c973a807aba5236b7848841fe01c1e4ba8a9` |
| `review/ce2-pilot-teacher-review.pdf` | 11 | `4f59362d9e6a2a8c7928674dac3175c1e2b22d974e97e38d3fc094d29b33b6d0` |
| `review/maquette-review.pdf` | 44 | `7ac8b9d2041f0042abf19290c5f6ef1e498a24b54e5f645d01431dc1a6019a64` |
| `review/glossary-review.pdf` | 20 | `0c2b26d0ad2a84872a412312a74035adef3323f5d85403c01bf45cbdc82b19f9` |

This decision is limited to the rendered visual appearance of the exact four promoted PDFs listed above. The 318-term glossary lock and simulator-verified answers remain unchanged.

The original PDF bytes and their hash manifest are preserved in `review/history/pre-promotion/`; the candidate copies remain in `review/candidates/`.

The promoted PDFs retain their internal candidate/pending wording because the exact candidate bytes were reviewed and approved; the canonical metadata and this record document the user's external approval and promotion. In particular, the teacher cover's `GATE 4 APPROVED 2027-01-01 — REVIEW ONLY` phrase refers only to the narrow L05-S02 Gate 4 review-content decision (`confirm_approve`), not final print or complete-curriculum approval. Its candidate/fresh-review sentence is historical wording retained inside the approved bytes; the current external decision is recorded above. No PDF wording was changed after approval. Any further label edit or PDF replacement requires revalidation and **fresh visual approval for the changed version**, even if a rebuild looks identical.

This decision does **not** approve final print, print-ready PDFs, final covers, finished books, audio, other CE2 sessions, bridge/entry-test items, final placed logos, grayscale/crop/bleed certification, the maquette's own final print/PDF review, or official curriculum equivalence/certification. Those gates remain pending or unauthorized as applicable.

See `ce2-pilot-gate-4-review.md`, `commun/progression.json`, `commun/pilot/ce2-pilot-validation.json`, and `commun/maquette-report.json` for the canonical records and verification evidence.
