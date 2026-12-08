# -*- coding: utf-8 -*-
"""
build_pdf.py — build the PDF edition of the Abacus First-Term M&E report.

The PDF is a true export of the final .pptx: `export_pdf.py` replays the slide
geometry through the same layout engine used for QA rendering and writes a
vector page for every slide, so slide order, content, tables and illustrations
match page for page (31 pages).

usage:  python build_pdf.py            # build the PDF from the saved .pptx
        python build_pptx.py && python build_pdf.py    # full rebuild
"""
import runpy
import sys
import os

if __name__ == "__main__":
    sys.argv = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "export_pdf.py")] + sys.argv[1:]
    runpy.run_path(sys.argv[0], run_name="__main__")
