# -*- coding: utf-8 -*-
"""audit_type.py — report the type sizes actually used across the deck."""
import sys, os
from collections import Counter
from pptx import Presentation

path = sys.argv[1] if len(sys.argv) > 1 else "Oak_Abacus_FirstTerm_Report.pptx"
prs = Presentation(path)
print(f"{path}: {len(prs.slides)} slides\n")
print(f"{'slide':>5} {'min':>6} {'median':>7} {'runs':>5}  smallest text")
for i, s in enumerate(prs.slides, 1):
    sizes, small = [], []
    for sh in s.shapes:
        frames = []
        if sh.has_text_frame:
            frames.append(sh.text_frame)
        if getattr(sh, "has_table", False) and sh.has_table:
            for row in sh.table.rows:
                for c in row.cells:
                    frames.append(c.text_frame)
        for tf in frames:
            for p in tf.paragraphs:
                for r in p.runs:
                    if r.font.size and r.text.strip():
                        sizes.append(r.font.size.pt)
                        small.append((r.font.size.pt, r.text.strip()[:44]))
    sizes.sort()
    med = sizes[len(sizes)//2] if sizes else 0
    small.sort(key=lambda t: t[0])
    tag = small[0] if small else ("-", "")
    print(f"{i:>5} {min(sizes) if sizes else 0:>6.1f} {med:>7.1f} {len(sizes):>5}  {tag[0]}pt  {tag[1]}")
