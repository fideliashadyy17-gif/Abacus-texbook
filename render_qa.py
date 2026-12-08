# -*- coding: utf-8 -*-
"""render_qa.py — render every slide of a .pptx to PNG and report measured layout risks.

Reports:
  * text-grow : a fixed/shrink box whose text needs more height than the box has
  * off-slide : a shape whose frame falls outside the 13.333 x 7.5 canvas
"""
import sys, os
from pptx import Presentation
from render_lib import render_slide

path = sys.argv[1] if len(sys.argv) > 1 else "Oak_Abacus_FirstTerm_Report.pptx"
outdir = sys.argv[2] if len(sys.argv) > 2 else "/tmp/qa"
os.makedirs(outdir, exist_ok=True)

prs = Presentation(path)
W = prs.slide_width / 914400.0
H = prs.slide_height / 914400.0
print(f"{path}: {len(prs.slides)} slides, {W:.3f}x{H:.3f} in")

issues = []
for i, slide in enumerate(prs.slides, 1):
    img, report = render_slide(slide, W, H)
    img.save(os.path.join(outdir, f"slide{i:02d}.png"))
    for r in report:
        if r.get("error"):
            issues.append((i, "error", r["shape"], r["error"]))
        if r.get("grow"):
            issues.append((i, "text-grow", r["shape"],
                           f"needs {r['needed_h']}\" in {r['avail_h']}\" :: {r['text']}"))
        if r.get("table_overflow"):
            issues.append((i, "table-overflow", r["shape"],
                           f"rows need {r['rendered_h']}\" but frame is {r['box'][3]}\" / top {r['box'][1]}\" => bottom {round(r['box'][1]+r['rendered_h'],2)}"))
        if r.get("off_slide"):
            issues.append((i, "off-slide", r["shape"], str(r.get("box"))))

print(f"\n{len(issues)} measured issue(s):")
for it in issues:
    print("  slide %2d [%s] %s: %s" % (it[0], it[1], it[2], it[3]))
