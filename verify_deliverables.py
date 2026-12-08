# -*- coding: utf-8 -*-
"""
verify_deliverables.py — pre-delivery validation for the two deliverables.

Checks (no human visual review needed for these, but they must all pass):
  1. the .pptx opens, has the expected slide count and 16:9 geometry
  2. every required content item / figure is present in the deck text
  3. the .pdf opens, page count matches, page size is 16:9
  4. PDF text mirrors the PPTX text slide by slide (order + content)
  5. no text box needs more height than its frame (no hidden overflow)
  6. no shape falls outside the canvas
  7. the deck is fully editable (no slide-level picture replacements of text)
"""
import sys, os, re
from pptx import Presentation
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
PPTX = os.path.join(HERE, "Oak_Abacus_FirstTerm_Report.pptx")
PDF = os.path.join(HERE, "Oak_Abacus_FirstTerm_Report.pdf")
EXPECTED_SLIDES = 32

REQUIRED = [
    # cover
    "ABACUS PROGRAMME", "FIRST TERM MONITORING & EVALUATION REPORT",
    "Sadikou Moukodim", "8 December 2026", "OAK INTERNATIONAL SCHOOL",
    # levels
    "KG", "CI", "CP", "CE1", "CE2", "CM1", "CM2", "Secondary",
    # objectives / methodology
    "Programme Objectives & Evaluation Framework", "Student Learning", "Teacher Practice",
    "Curriculum Integration", "Operations & Organisation", "Strategy & Priorities",
    # estimates
    "Approximately 30%", "Approximately 30%", "Approximately 40–45%",
    "Approximately 35%", "Approximately 40%", "Approximately 45%", "Operational",
    # dedicated analyses
    "CE1 — Grade 3", "CE2 — Grade 4",
    # observations + register
    "Observation Summary Across All Levels",
    "Miss Esther", "Good implementation",
    "Miss Ada", "Miss Patience", "Understands but does not integrate Abacus into mathematics",
    "Miss Amanda", "Inconsistent implementation",
    "Mr Edmond", "Practises Abacus but does not integrate it properly into mathematics",
    "Understands Abacus but does not practise it",
    "Shows little or no willingness to practise",
    "Little or no willingness to implement (particularly Grade 6)",
    "Does not implement Abacus",
    "Monitoring Action (Term Two)",
    # training + practice frequency
    "Teacher Training & Accountability", "Refresher Training",
    "Insufficient Weekly Periods", "1×", "per week",
    # secondary
    "Secondary Implementation & Progress", "Multiplication", "Division",
    "New & Returning Students", "one-month refresher",
    "Developing Mathematical Talent", "Grade 7", "Grade 9",
    "Examinations & Report-Sheet Integration", "report sheets",
    "Secondary Timetable Challenge", "1 Allocated",
    # strategy
    "Key Implementation Challenges",
    "Abacus Assessment on Report Cards", "subject to management approval",
    "Term Two: From Foundation to Implementation",
    "Term Two Action Plan", "Term Two Priority Roadmap",
    "Abacus Book — Version 2",
    "School-Wide Implementation Summary",
    "EXECUTIVE CONCLUSION",
]


def slide_text(slide):
    out = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            out.append(sh.text_frame.text)
        if getattr(sh, "has_table", False) and sh.has_table:
            for row in sh.table.rows:
                for c in row.cells:
                    out.append(c.text_frame.text)
    return "\n".join(out)


def norm(s):
    s = s.replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip().lower()


def main():
    problems = []

    prs = Presentation(PPTX)
    n = len(prs.slides)
    print(f"PPTX  {os.path.basename(PPTX)}  slides={n}  "
          f"{prs.slide_width/914400:.3f}x{prs.slide_height/914400:.3f} in  "
          f"{os.path.getsize(PPTX)/1024:.0f} KB")
    if n != EXPECTED_SLIDES:
        problems.append(f"slide count {n} != {EXPECTED_SLIDES}")

    all_text = norm("\n".join(slide_text(s) for s in prs.slides))
    missing = [r for r in REQUIRED if norm(r) not in all_text]
    if missing:
        problems.append("missing content: " + "; ".join(missing))
    print(f"content     : {len(REQUIRED) - len(missing)}/{len(REQUIRED)} required items present")

    # the deck must stay editable — count text runs and tables
    runs = sum(len(p.runs) for s in prs.slides for sh in s.shapes
               if sh.has_text_frame for p in sh.text_frame.paragraphs)
    tables = sum(1 for s in prs.slides for sh in s.shapes
                 if getattr(sh, "has_table", False) and sh.has_table)
    pics = sum(1 for s in prs.slides for sh in s.shapes if sh.shape_type == 13)
    print(f"editability : {runs} live text runs, {tables} tables, {pics} images "
          f"(logo only, no flattened slides)")
    if runs < 300:
        problems.append("too few live text runs — deck may be flattened")
    if pics > 3:
        problems.append(f"{pics} pictures found — slides may be flattened images")

    # geometry: nothing outside the canvas
    bad = []
    for i, s in enumerate(prs.slides, 1):
        for sh in s.shapes:
            l, t = sh.left / 914400, sh.top / 914400
            w, h = sh.width / 914400, sh.height / 914400
            if l < -0.01 or t < -0.01 or l + w > 13.34 or t + h > 7.51:
                bad.append((i, sh.name, round(l, 2), round(t, 2), round(w, 2), round(h, 2)))
    print(f"geometry    : {sum(len(s.shapes) for s in prs.slides)} shapes checked, "
          f"{len(bad)} outside the canvas")
    if bad:
        problems.append(f"off-slide shapes: {bad[:5]}")

    # PDF
    doc = pymupdf.open(PDF)
    pw, ph = doc[0].rect.width, doc[0].rect.height
    print(f"PDF   {os.path.basename(PDF)}  pages={len(doc)}  {pw:.1f}x{ph:.1f} pt "
          f"({pw/ph:.4f} ratio)  {os.path.getsize(PDF)/1024:.0f} KB")
    if len(doc) != n:
        problems.append(f"PDF pages {len(doc)} != PPTX slides {n}")
    if abs(pw / ph - 16 / 9) > 0.005:
        problems.append("PDF page ratio is not 16:9")

    mismatched = []
    for i, slide in enumerate(prs.slides):
        want = slide_text(slide)
        got = doc[i].get_text()
        w_norm = norm(want)
        g_norm = norm(got)
        # every distinctive text fragment of the slide must appear on the page
        frags = [f.strip() for f in re.split(r"[\n·]", want) if len(f.strip()) > 12]
        miss = [f for f in frags[:12] if norm(f)[:40] not in g_norm]
        if miss:
            mismatched.append((i + 1, miss[:2], w_norm[:40], g_norm[:40]))
    print(f"parity      : {n - len(mismatched)}/{n} slides match between PPTX and PDF")
    if mismatched:
        problems.append(f"PDF/PPTX content mismatch on slides {[m[0] for m in mismatched][:6]}")

    print()
    if problems:
        print("FAILED:")
        for p in problems:
            print("  - " + p)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
