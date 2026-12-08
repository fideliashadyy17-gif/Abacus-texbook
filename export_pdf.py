# -*- coding: utf-8 -*-
"""
export_pdf.py — vector PDF export of Oak_Abacus_FirstTerm_Report.pptx.

Runs the same layout engine used for QA rendering (render_lib) against a
ReportLab canvas, so the PDF is a faithful, page-for-page mirror of the
PowerPoint: identical geometry, colours, illustrations, tables and typography
metrics (Carlito ≈ Calibri, Gelasio ≈ Georgia). Text remains selectable.

usage:  python export_pdf.py [deck.pptx] [out.pdf]
"""
import os
import sys
from pptx import Presentation
from reportlab.pdfgen import canvas as rl_canvas

from render_lib import iterate_slide
from pdf_backend import PDFDraw

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "Oak_Abacus_FirstTerm_Report.pptx")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "Oak_Abacus_FirstTerm_Report.pdf")
SCALE = 100.0  # layout units per inch (px)


def main():
    prs = Presentation(SRC)
    W = prs.slide_width / 914400.0
    H = prs.slide_height / 914400.0
    cv = rl_canvas.Canvas(OUT, pagesize=(W * 72.0, H * 72.0))
    cv.setTitle("Oak International School — Abacus Programme — First Term Monitoring & Evaluation Report")
    cv.setAuthor("Sadikou Moukodim · Oak International School")
    cv.setSubject("Abacus Programme — First Term M&E Report")
    cv.setCreator("Oak International School institutional report generator")

    total_shapes = 0
    issues = []
    for i, slide in enumerate(prs.slides, 1):
        # page background
        cv.setFillColorRGB(1, 1, 1)
        cv.rect(0, 0, W * 72.0, H * 72.0, stroke=0, fill=1)

        dr = PDFDraw(cv, SCALE, H)
        report = []
        iterate_slide(slide, dr, SCALE, False, report)
        total_shapes += len(report)
        for r in report:
            if r.get("error"):
                issues.append((i, r["shape"], r["error"]))

        cv.showPage()

    cv.save()
    size_kb = os.path.getsize(OUT) / 1024.0
    print(f"Saved: {OUT}")
    print(f"pages: {len(prs.slides)}  size: {size_kb:.1f} KB  shapes drawn: {total_shapes}")
    if issues:
        print("render errors:")
        for it in issues:
            print("   slide %s [%s] %s" % it)


if __name__ == "__main__":
    main()
