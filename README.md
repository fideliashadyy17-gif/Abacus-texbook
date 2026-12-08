# Oak International School — Abacus Programme
## First Term Monitoring & Evaluation Report

Institutional report delivered in two synchronised formats: a fully editable
PowerPoint deck and a matching PDF export.

| Deliverable | File |
|---|---|
| Editable presentation (33 slides, 16:9) | `Oak_Abacus_FirstTerm_Report.pptx` |
| Matching PDF export (33 pages, vector text) | `Oak_Abacus_FirstTerm_Report.pdf` |

---

## 1. Rebuild

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

python build_pptx.py        # regenerates Oak_Abacus_FirstTerm_Report.pptx
python build_pdf.py         # regenerates Oak_Abacus_FirstTerm_Report.pdf from the .pptx
python render_qa.py         # renders every slide to /tmp/qa + reports layout risks
python verify_deliverables.py   # pre-delivery validation (content, parity, geometry)
```

`build_pdf.py` must run **after** `build_pptx.py`: the PDF is a true export of
the finished deck, so it can never drift from the PowerPoint.

## 2. How the PDF is produced

There is no LibreOffice/PowerPoint in the build environment, so the PDF is not
a screenshot export. Instead:

* `render_lib.py` — a small, faithful re-implementation of the PowerPoint
  feature subset the deck uses (solid/rounded/oval shapes, pictures, text frames
  with word-wrap and `spAutoFit` growth, tables with row growth, per-paragraph
  `marL`/`indent`), measured against **metric-compatible fonts**
  (Carlito ≈ Calibri, Gelasio ≈ Georgia) so line breaks match PowerPoint.
* `pdf_backend.py` — a ReportLab canvas that exposes the same drawing surface,
  writing vector pages with selectable text.
* `export_pdf.py` / `build_pdf.py` — replays the slide geometry through that
  engine, producing one PDF page per slide.

The same engine drives `render_qa.py`, which is how the layout was visually
audited (cover, dividers, tables, dashboards) before delivery.

## 3. Deck structure (33 slides)

1. Cover — Oak logo, title, prepared-by, date
2. First-Term Programme Snapshot (all levels)
3. Programme Objectives & Evaluation Framework (five dimensions)
4. **Part 1** divider — Programme Implementation & Student Progress
5. KG & CI — foundational progress
6. CM1 & CM2 English — positive implementation
7. CM1 & CM2 French — significant gap
8. Primary — English vs French comparison
9. First-Term Implementation Estimates by Level (KG effective; CI 30 %; CP 30 %;
   CE1 40–45 %; CE2 35 %; CM1 40 %; CM2 45 %; Secondary operational)
10. Foundation & Familiarisation — the central finding
11. CE1 — Grade 3 (dedicated analysis)
12. CE2 — Grade 4 (dedicated analysis)
13. **Part 2** divider — Teacher Implementation & Operational Challenges
14. Class Observations — Early Years & Primary (observation summary, part one)
15. Class Observations — Upper Primary & Secondary (observation summary, part two)
16. Teacher Implementation Register — **Part 1** (named teachers)
17. Individual Implementation Register — **Part 2** (French-speaking categories)
18. Teacher Training & Accountability
19. Primary: Insufficient Weekly Periods (once weekly)
20. Secondary Implementation & Progress
21. New & Returning Students
22. Developing Mathematical Talent (Grade 7 & Grade 9)
23. Examinations & Report-Sheet Integration
24. Secondary Timetable Challenge
25. Key Implementation Challenges
26. Abacus Assessment on Report Cards (subject to management approval)
27. **Part 3** divider — Strategy & Term-Two Roadmap
28. Term Two: From Foundation to Implementation
29. Term Two Action Plan
30. Term Two Priority Roadmap
31. Strategic Proposal: Abacus Book — Version 2
32. School-Wide Implementation Summary (dashboard)
33. Executive Conclusion

### Readability revision

The deck was revised for readability: no text anywhere is smaller than
12.5 pt, body copy sits at 15–19 pt, tables at 14.5–16.5 pt, section headings
at 22–30 pt and slide titles at 30–46 pt. Where the larger type needed room,
content was re-laid out and the two dense tables (class observations, teacher
register) were split across two slides each rather than shrunk — no report
information was dropped. `audit_type.py` reports per-slide minimum and median
font sizes for regression checking.

### Individual Implementation Register
Split over slides 16–17 so that every classification keeps readable type sizes.
Part 1 records the named teachers exactly as reported (Miss Esther — good
implementation; Miss Ada and Miss Patience — understands but does not integrate
Abacus into mathematics; Miss Amanda — inconsistent implementation; Mr Edmond,
Grade 5 French — practises Abacus but does not integrate it properly into
mathematics). Part 2 distinguishes the French-speaking situations by category
without inventing names: Grade 5 understands-but-does-not-practise, Grade 5
little/no willingness, Grade 6 understands-but-does-not-practise, Grade 6
little/no willingness (particularly Grade 6), and CP does not implement.
Both parts keep the category colour-coding, the observation column and the
**Monitoring Action (Term Two)** column, with a colour legend on Part 2.

## 4. Notes

* All figures are **programme-implementation estimates**, not student
  examination scores; this is stated in the deck wherever figures appear.
* Class assignments marked *TBC* are deliberately left for the coordinator to
  confirm — no teacher/class pairing has been invented.
* Fonts shipped in `fonts/` (Carlito, Gelasio, DejaVu) are only used by the
  build/QA pipeline; the deck itself uses Calibri and Georgia, so it stays
  fully editable on any machine with standard Office fonts.
* `legacy/build_pptx_v1_29slides.py` is the previous 29-slide generator, kept
  for reference only — it is not used by the build.
