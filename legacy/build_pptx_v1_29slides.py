# -*- coding: utf-8 -*-
"""
Oak International School — Abacus Programme
First Term Monitoring & Evaluation Report  (REVISED EDITION)
Generates a fully editable 16:9 .pptx with a custom institutional visual identity.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image

# ------------------------------------------------------------------ PALETTE
GREEN        = RGBColor(0x1B, 0x43, 0x32)
GREEN_DK     = RGBColor(0x12, 0x30, 0x24)
GREEN_MID    = RGBColor(0x2D, 0x6A, 0x4F)
ACCENT_GREEN = RGBColor(0x52, 0xB7, 0x8A)
LIGHT_GREEN  = RGBColor(0x95, 0xD5, 0xB2)
GOLD         = RGBColor(0xC9, 0xA2, 0x27)
GOLD_SOFT    = RGBColor(0xE6, 0xD9, 0xA8)
NEUTRAL      = RGBColor(0xF4, 0xF6, 0xF3)
CARD_WHITE   = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK    = RGBColor(0x22, 0x2A, 0x25)
TEXT_MUTED   = RGBColor(0x5C, 0x66, 0x60)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
LINE_SOFT    = RGBColor(0xDD, 0xE3, 0xDD)
AMBER        = RGBColor(0xC8, 0x7A, 0x13)
AMBER_BG     = RGBColor(0xFB, 0xEF, 0xD8)
RED_BG       = RGBColor(0xF7, 0xE4, 0xE1)
RED          = RGBColor(0xB4, 0x3A, 0x2E)
LIGHT_GREEN_BG = RGBColor(0xE3, 0xF3, 0xEA)

HEAD_FONT = "Georgia"
BODY_FONT = "Calibri"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
ML = 0.7
MR = 0.7
CW = 13.333 - ML - MR
LOGO = "assets/OIS_SHIELD.png"

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]

# ------------------------------------------------------------------ HELPERS
def new_slide():
    return prs.slides.add_slide(BLANK)

def add_rect(slide, x, y, w, h, fill=None, line=None, line_w=1.0,
             shape=MSO_SHAPE.RECTANGLE, shadow=False):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line; shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    if shadow:
        sp = shp._element.spPr
        eff = sp.makeelement(qn('a:effectLst'), {})
        sh = sp.makeelement(qn('a:outerShdw'),
            {'blurRad':'52000','dist':'22000','dir':'5400000','rotWithShape':'0'})
        cl = sp.makeelement(qn('a:srgbClr'), {'val':'AAB4AD'})
        al = sp.makeelement(qn('a:alpha'), {'val':'38000'})
        cl.append(al); sh.append(cl); eff.append(sh); sp.append(eff)
    return shp

def card(slide, x, y, w, h, fill=CARD_WHITE, line=LINE_SOFT, shadow=True):
    return add_rect(slide, x, y, w, h, fill=fill, line=line, line_w=1.0,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=shadow)

def add_pic(slide, path, x, y, w=None, h=None):
    kw = {}
    if w is not None: kw['width'] = Inches(w)
    if h is not None: kw['height'] = Inches(h)
    return slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)

def set_char_spacing(run, pts):
    rPr = run._r.get_or_add_rPr()
    for tag in ('a:spc',):
        el = rPr.find(qn(tag))
        if el is not None: rPr.remove(el)
    spc = rPr.makeelement(qn('a:spc'), {})
    spcPts = spc.makeelement(qn('a:spcPts'), {'val': str(int(pts*100))})
    spc.append(spcPts); rPr.append(spc)

def add_text(slide, x, y, w, h, text, size, color=TEXT_DARK, bold=False,
             italic=False, align=PP_ALIGN.LEFT, font=BODY_FONT, anchor=MSO_ANCHOR.TOP,
             line_spacing=1.0, spacing_after=0, spacing=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
    p = tf.paragraphs[0]; p.alignment = align
    p.line_spacing = line_spacing; p.space_after = Pt(spacing_after)
    run = p.add_run(); run.text = text
    f = run.font
    f.size = Pt(size); f.bold = bold; f.italic = italic; f.name = font; f.color.rgb = color
    if spacing is not None: set_char_spacing(run, spacing)
    return tb

def bg(slide, color):
    s = add_rect(slide, 0, 0, 13.333, 7.5, fill=color)
    sp = s._element; sp.getparent().remove(sp); slide.shapes._spTree.insert(2, sp)
    return s

def footer(slide, idx, total, dark=False):
    c = WHITE if dark else TEXT_MUTED
    add_text(slide, ML, 7.06, 9.0, 0.3,
             "Oak International School  ·  Abacus Programme — First Term M&E Report",
             size=8, color=c, font=BODY_FONT)
    add_text(slide, 13.333-MR-1.4, 7.06, 1.4, 0.3, f"{idx:02d} / {total:02d}",
             size=8, color=c, font=BODY_FONT, align=PP_ALIGN.RIGHT)

def content_header(slide, kicker, title, idx, total, subtitle=None):
    add_rect(slide, ML, 0.62, 0.10, 0.92, fill=GOLD)
    add_text(slide, ML+0.28, 0.55, CW-1, 0.3, kicker.upper(), size=11, color=GOLD,
             bold=True, font=BODY_FONT, spacing=2)
    add_text(slide, ML+0.26, 0.82, CW-1, 0.7, title, size=27, color=GREEN,
             bold=True, font=HEAD_FONT)
    if subtitle:
        add_text(slide, ML+0.28, 1.5, CW-1, 0.4, subtitle, size=12, color=TEXT_MUTED,
                 italic=True, font=BODY_FONT)
    add_rect(slide, ML, 1.46 if not subtitle else 1.9, CW, 0.022, fill=GOLD_SOFT)
    footer(slide, idx, total)

def divider(slide, num, title, subtitle):
    bg(slide, GREEN)
    # faint part number, top-right corner only (kept clear of text & abacus)
    add_text(slide, 10.3, 0.5, 2.6, 2.4, num, size=120, color=GREEN_MID, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
    # decorative abacus, lower-right
    add_abacus(slide, 9.2, 4.1, 3.1, 2.7, GREEN_DK, GOLD, LIGHT_GREEN)
    add_text(slide, 0.95, 1.5, 9.0, 0.4, f"PART {num}", size=13, color=GOLD,
             bold=True, font=BODY_FONT, spacing=4)
    add_text(slide, 0.9, 2.0, 8.2, 1.7, title, size=42, color=WHITE, bold=True,
             font=HEAD_FONT, line_spacing=1.03)
    add_text(slide, 0.95, 3.7, 7.8, 1.2, subtitle, size=15, color=LIGHT_GREEN,
             font=BODY_FONT, line_spacing=1.18)
    add_rect(slide, 0.95, 5.5, 3.2, 0.045, fill=GOLD)

def add_abacus(slide, l, t, w, h, frame_color, beam_color, bead_color):
    add_rect(slide, l, t, w, h, fill=NEUTRAL, line=frame_color, line_w=2.25,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    ix, iy, iw, ih = l+0.12*w, t+0.12*h, w-0.24*w, h-0.24*h
    add_rect(slide, ix, iy, iw, ih, fill=WHITE, line=frame_color, line_w=1.0,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    beam_h = 0.07*h
    add_rect(slide, ix, iy+ih/2-beam_h/2, iw, beam_h, fill=beam_color)
    n = 5
    rod_x = [ix + iw*((j+0.5)/n) for j in range(n)]
    rod_w = 0.012*w
    add_rect(slide, ix+0.02*w, iy, 0.006*w, ih, fill=frame_color)
    for rx in rod_x:
        add_rect(slide, rx-rod_w/2, iy, rod_w, ih, fill=frame_color)
    bead_w = iw/n*0.62; bead_h = bead_w*0.9
    bot_y = iy + ih/2 + beam_h/2 + 0.04*ih
    lower_zone = (iy+ih) - bot_y - 0.04*ih
    for rx in rod_x:
        for k in range(2):
            by = iy + 0.05*ih + k*(bead_h+0.03*ih)
            add_rect(slide, rx-bead_w/2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.5, shape=MSO_SHAPE.OVAL)
        for k in range(3):
            by = bot_y + k*(bead_h+0.03*ih) + (bead_h*0.5 if k == 2 else 0)
            add_rect(slide, rx-bead_w/2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.5, shape=MSO_SHAPE.OVAL)

def status_pill(slide, x, y, w, h, label, bg_color, text_color=WHITE, size=10):
    shp = add_rect(slide, x, y, w, h, fill=bg_color, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    tf = shp.text_frame; tf.word_wrap=True
    tf.margin_left=Pt(4); tf.margin_right=Pt(4); tf.margin_top=Pt(1); tf.margin_bottom=Pt(1)
    tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=label; f=r.font
    f.size=Pt(size); f.bold=True; f.name=BODY_FONT; f.color.rgb=text_color
    return shp

def icon_circle(slide, x, y, d, fill, symbol, sym_color=WHITE, sym_size=14):
    c = add_rect(slide, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL, shadow=False)
    tf=c.text_frame; tf.word_wrap=False
    tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
    tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=symbol; f=r.font
    f.size=Pt(sym_size); f.bold=True; f.name=BODY_FONT; f.color.rgb=sym_color
    return c

def check_icon(slide, x, y, d=0.30, color=ACCENT_GREEN):
    return icon_circle(slide, x, y, d, color, "✓", WHITE, 13)

def cross_icon(slide, x, y, d=0.30, color=RED):
    return icon_circle(slide, x, y, d, color, "✕", WHITE, 12)

def bullet_list(slide, x, y, w, h, items, size=13, color=TEXT_DARK, gap=7,
                bullet="▪", bcolor=ACCENT_GREEN, font=BODY_FONT, line_spacing=1.06):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap=True
    tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
    first=True
    for it in items:
        if isinstance(it, tuple): text, lvl = it
        else: text, lvl = it, 0
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first=False
        p.space_after = Pt(gap); p.line_spacing=line_spacing; p.level = lvl
        rb = p.add_run(); rb.text = ('      ' if lvl else '') + bullet + '  '
        rb.font.size=Pt(size); rb.font.color.rgb=(bcolor if lvl==0 else GOLD)
        rb.font.name=font; rb.font.bold=True
        rt = p.add_run(); rt.text = text
        rt.font.size=Pt(size-(1 if lvl else 0)); rt.font.color.rgb=color; rt.font.name=font
    return tb

def progress_bar(slide, x, y, w, h, pct, track=LINE_SOFT, fill=ACCENT_GREEN):
    add_rect(slide, x, y, w, h, fill=track, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    if pct is not None:
        fw = max(w*pct/100.0, 0.08)
        add_rect(slide, x, y, fw, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE)

def style_cell(cell, text, size=11, bold=False, color=TEXT_DARK, fill=None,
               align=PP_ALIGN.LEFT, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE):
    cell.vertical_anchor = anchor
    cell.margin_left=Pt(6); cell.margin_right=Pt(6)
    cell.margin_top=Pt(3); cell.margin_bottom=Pt(3)
    cell.fill.solid(); cell.fill.fore_color.rgb = (fill if fill else WHITE)
    tf = cell.text_frame; tf.word_wrap=True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text; f = r.font
    f.size=Pt(size); f.bold=bold; f.color.rgb=color; f.name=font

def make_table(slide, x, y, w, h, rows, cols, data, col_widths=None,
               header_fill=GREEN, header_color=WHITE, body_size=11,
               row_height=None, header_size=11.5):
    gtbl = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = gtbl.table
    if col_widths:
        total = sum(col_widths)
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(w * cw / total)
    if row_height:
        for r in range(rows):
            tbl.rows[r].height = Inches(row_height)
    for r in range(rows):
        for c in range(cols):
            cell = tbl.cell(r, c); val = data[r][c]
            if isinstance(val, tuple): txt, opts = val
            else: txt, opts = val, {}
            if r == 0:
                style_cell(cell, txt, size=opts.get('size', header_size), bold=True,
                           color=header_color, fill=header_fill,
                           align=opts.get('align', PP_ALIGN.LEFT))
            else:
                style_cell(cell, txt, size=opts.get('size', body_size),
                           bold=opts.get('bold', False), color=opts.get('color', TEXT_DARK),
                           fill=opts.get('fill', WHITE), align=opts.get('align', PP_ALIGN.LEFT))
    return tbl

TOTAL = 29

# ============================================================ SLIDE 1 — COVER
s = new_slide()
bg(s, GREEN)
add_rect(s, 0.45, 0.45, 12.43, 6.6, fill=None, line=GOLD, line_w=1.0,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE)
# logo (top-left)
im = Image.open(LOGO); ar = im.width/im.height
lh = 1.18; lw = lh*ar
add_pic(s, LOGO, 0.95, 0.72, w=lw, h=lh)
add_text(s, 0.95+lw+0.25, 1.0, 9.0, 0.5, "OAK INTERNATIONAL SCHOOL", size=15,
         color=GOLD, bold=True, font=BODY_FONT, spacing=5, anchor=MSO_ANCHOR.MIDDLE)
add_rect(s, 0.97, 1.55, 1.7, 0.045, fill=GOLD)
add_text(s, 0.9, 2.05, 11.0, 1.9, "ABACUS PROGRAMME", size=56, color=WHITE,
         bold=True, font=HEAD_FONT, line_spacing=0.98)
add_text(s, 0.95, 3.7, 11.0, 0.9,
         "FIRST TERM MONITORING & EVALUATION REPORT", size=21, color=LIGHT_GREEN,
         font=HEAD_FONT, line_spacing=1.05)
add_text(s, 0.97, 4.7, 8.2, 0.8,
         "Student Progress · Teacher Implementation · Challenges · Strategic Priorities for Term Two",
         size=12.5, color=GOLD_SOFT, italic=True, font=BODY_FONT, line_spacing=1.1)
add_text(s, 0.97, 5.7, 8.2, 0.4, "Prepared by:  Sadikou Moukodim", size=12.5,
         color=WHITE, font=BODY_FONT)
add_text(s, 0.97, 6.08, 8.2, 0.4, "Date:  8 December 2026", size=12.5,
         color=WHITE, font=BODY_FONT)
add_text(s, 0.97, 6.6, 8.2, 0.4, "Confidential — Internal Management Report",
         size=9.5, color=LIGHT_GREEN, font=BODY_FONT, italic=True)
add_abacus(s, 9.3, 2.55, 3.2, 3.9, GREEN_DK, GOLD, LIGHT_GREEN)

# ============================ SLIDE 2 — PROGRAMME SNAPSHOT (all levels)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Executive Overview", "First-Term Programme Snapshot", 2, TOTAL,
               "A level-by-level view across the whole school — from Early Years to Secondary.")
add_text(s, ML, 2.05, CW, 0.6,
         "The first term established the Abacus Mathematics Programme across every educational level. "
         "The summary below reflects estimated implementation and observed progress; figures are "
         "programme-implementation estimates, not student examination results.",
         size=11.5, color=TEXT_DARK, line_spacing=1.15)
levels = [
    ("KG", "Effective implementation", "Foundational skills developing", ACCENT_GREEN, LIGHT_GREEN_BG),
    ("CI", "≈ 30%", "Needs continued support", AMBER, AMBER_BG),
    ("CP", "≈ 30%", "Strengthen familiarity", AMBER, AMBER_BG),
    ("CE1  ·  Grade 3", "40–45%", "Promising progress", GREEN_MID, LIGHT_GREEN_BG),
    ("CE2  ·  Grade 4", "≈ 35%", "Encouraging; consolidate", GREEN_MID, LIGHT_GREEN_BG),
    ("CM1", "≈ 40%", "Strongest in EN class", GREEN_MID, LIGHT_GREEN_BG),
    ("CM2", "≈ 45%", "Strongest in EN class", GREEN_MID, LIGHT_GREEN_BG),
    ("Secondary", "Operational", "Talent development active", GREEN, RGBColor(0xDD,0xEA,0xE3)),
]
cw=(CW-0.9)/4; ch=1.5
for i,(lv,st,desc,col,bgc) in enumerate(levels):
    r=i//4; c=i%4
    x=ML+c*(cw+0.3); y=2.75+r*(ch+0.3)
    card(s, x, y, cw, ch, fill=bgc, line=LINE_SOFT, shadow=True)
    add_rect(s, x, y, 0.10, ch, fill=col)
    add_text(s, x+0.25, y+0.16, cw-0.4, 0.4, lv, size=14, color=GREEN, bold=True, font=HEAD_FONT)
    add_text(s, x+0.25, y+0.58, cw-0.4, 0.4, st, size=15, color=col, bold=True, font=HEAD_FONT)
    add_text(s, x+0.25, y+1.02, cw-0.4, 0.4, desc, size=10, color=TEXT_MUTED, font=BODY_FONT)
add_rect(s, ML, 6.25, CW, 0.62, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 6.25, CW-0.5, 0.62,
         "Overall verdict:  Encouraging foundations across levels, but limited practice frequency and "
         "uneven teacher implementation must be addressed in Term Two.",
         size=11.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

# ============================ SLIDE 3 — OBJECTIVES (preserved)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Scope & Method", "Programme Objectives & Evaluation Framework", 3, TOTAL,
               "Five dimensions were assessed using classroom observation, teacher review and progress evidence.")
dims = [
    ("1","Student Learning","Acquisition and development of Abacus skills across levels.", ACCENT_GREEN),
    ("2","Teacher Practice","Understanding of methodology and classroom implementation.", GREEN_MID),
    ("3","Curriculum Integration","Embedding Abacus within regular mathematics lessons.", GOLD),
    ("4","Operations & Organisation","Scheduling, frequency and structural constraints.", AMBER),
    ("5","Strategy & Priorities","Recommendations and measurable Term-Two actions.", GREEN),
]
cw=(CW-0.8)/5; cy=2.35; ch=2.5
for i,(n,t,b,col) in enumerate(dims):
    x=ML+i*(cw+0.2)
    card(s, x, cy, cw, ch)
    icon_circle(s, x+cw/2-0.32, cy+0.25, 0.64, col, n, WHITE, 20)
    add_text(s, x+0.12, cy+1.05, cw-0.24, 0.7, t, size=13.5, color=GREEN, bold=True,
             font=HEAD_FONT, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, x+0.14, cy+1.72, cw-0.28, 0.7, b, size=10.5, color=TEXT_DARK,
             align=PP_ALIGN.CENTER, line_spacing=1.1)
add_rect(s, ML, 5.2, CW, 1.45, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.45, fill=GOLD)
add_text(s, ML+0.34, 5.34, CW-0.7, 0.4, "A KEY DISTINCTION", size=11, color=GOLD, bold=True,
         font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.66, CW-0.7, 0.9,
         "Having Abacus books or having attended training does NOT automatically demonstrate effective "
         "programme implementation. This evaluation distinguishes availability, training, actual classroom "
         "practice, and student learning outcomes — and reports on what is genuinely observed.",
         size=12.5, color=TEXT_DARK, line_spacing=1.16)

# ============================ SLIDE 4 — DIVIDER PART 1
s = new_slide()
divider(s, "1", "Programme Implementation\n& Student Progress",
        "From Early Years foundations to Primary and Secondary classroom practice.")

# ============================ SLIDE 5 — KG & CI (with estimates)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Early Years", "KG & CI — Foundational Progress", 5, TOTAL,
               "Students are acquiring practical Abacus skills; mental calculation needs further development.")
def early_card(x, label, est, est_col, est_bg, skills, note):
    cw=5.7; cy=2.35; ch=3.55
    card(s, x, cy, cw, ch)
    add_rect(s, x, cy, cw, 0.62, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x+0.25, cy, cw-0.5, 0.62, label, size=17, color=WHITE, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
    status_pill(s, x+0.25, cy+0.74, 2.4, 0.38, est, est_bg, WHITE if est_col!=AMBER else AMBER, 10)
    add_text(s, x+0.25, cy+1.22, cw-0.5, 0.35, "Students can now:", size=12, color=GOLD,
             bold=True, font=BODY_FONT)
    bullet_list(s, x+0.25, cy+1.6, cw-0.5, 1.7, skills, size=12, gap=6)
    add_rect(s, x+0.25, cy+2.95, cw-0.5, 0.5, fill=est_bg, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x+0.4, cy+2.95, cw-0.8, 0.5, note, size=10, color=GREEN if est_col!=AMBER else AMBER,
             bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
early_card(ML, "KG Classes", "Effective implementation", GREEN, LIGHT_GREEN_BG,
           ["Count using the Abacus","Identify and recognise the beads",
            "Manipulate the beads correctly","Perform basic additions"],
           "Priority: consolidate practical skills and introduce mental Abacus.")
early_card(ML+5.85, "CI Classes", "≈ 30% estimated", AMBER, AMBER_BG,
           ["Count confidently","Identify the beads","Manipulate the Abacus","Perform basic additions"],
           "Priority: continue support to develop understanding & use.")
add_rect(s, ML, 6.15, CW, 0.62, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 6.15, CW-0.5, 0.62,
         "KEY MESSAGE:  Foundational practical skills are developing, but students need more structured "
         "practice and progression towards mental calculation.",
         size=11.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

# ============================ SLIDE 6 — CM1/CM2 ENGLISH
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary School — English-Speaking", "CM1 & CM2 English: Positive Implementation", 6, TOTAL,
               "These classes demonstrate practices that can serve as examples for other teachers.")
def en_card(x, label, est, body):
    cw=5.7; cy=2.4; ch=2.5
    card(s, x, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
    add_rect(s, x, cy, 0.12, ch, fill=ACCENT_GREEN)
    check_icon(s, x+0.28, cy+0.28, 0.42, ACCENT_GREEN)
    add_text(s, x+0.85, cy+0.24, cw-1.0, 0.5, label, size=17, color=GREEN, bold=True, font=HEAD_FONT)
    status_pill(s, x+0.85, cy+0.74, 1.5, 0.34, est, ACCENT_GREEN, WHITE, 9.5)
    add_text(s, x+0.3, cy+1.25, cw-0.6, 1.1, body, size=12, color=TEXT_DARK, line_spacing=1.2)
en_card(ML, "CM1 English", "≈ 40%",
        "The teacher makes good use of the Abacus programme and integrates it into classroom activities. "
        "Students participate actively and are regularly exposed to Abacus learning.")
en_card(ML+5.85, "CM2 English", "≈ 45%",
        "The teacher also demonstrates good programme implementation. The programme is actively used and "
        "students are involved in the learning process.")
add_rect(s, ML, 5.2, CW, 1.3, fill=CARD_WHITE, line=LINE_SOFT, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.3, fill=GOLD)
add_text(s, ML+0.34, 5.34, CW-0.7, 0.35, "WHY THIS MATTERS", size=11, color=GOLD, bold=True,
         font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.66, CW-0.7, 0.8,
         "English-speaking CM1 and CM2 show what effective integration looks like in practice. Their "
         "approach — frequent, purposeful use within ordinary lessons — should be documented and shared "
         "with teachers who are not yet implementing the programme consistently. Implementation is strongest "
         "in these English-speaking classes.",
         size=12, color=TEXT_DARK, line_spacing=1.15)

# ============================ SLIDE 7 — CM1/CM2 FRENCH
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary School — French-Speaking", "CM1 & CM2 French: A Significant Gap", 7, TOTAL,
               "The programme is rarely used — a concern given that teachers have previously received training.")
def fr_card(x, label, est, body):
    cw=5.7; cy=2.4; ch=2.5
    card(s, x, cy, cw, ch, line=RED, shadow=True)
    add_rect(s, x, cy, 0.12, ch, fill=RED)
    cross_icon(s, x+0.28, cy+0.28, 0.42, RED)
    add_text(s, x+0.85, cy+0.24, cw-1.0, 0.5, label, size=17, color=RED, bold=True, font=HEAD_FONT)
    status_pill(s, x+0.85, cy+0.74, 1.9, 0.34, est, RED, WHITE, 9.5)
    add_text(s, x+0.3, cy+1.25, cw-0.6, 1.1, body, size=12, color=TEXT_DARK, line_spacing=1.2)
fr_card(ML, "CM1 French", "Concern",
        "The Abacus programme is rarely used. In practice, its implementation is almost non-existent, "
        "despite the availability of materials and prior training.")
fr_card(ML+5.85, "CM2 French", "Concern",
        "The situation is similar. The teacher does not regularly use the programme. The gap raises "
        "questions about the transfer of training into actual classroom practice.")
add_rect(s, ML, 5.2, CW, 1.3, fill=RED_BG, line=RED, line_w=1.25, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.3, fill=RED)
add_text(s, ML+0.34, 5.34, CW-0.7, 0.35, "CRITICAL EVALUATION", size=11, color=RED, bold=True,
         font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.66, CW-0.7, 0.8,
         "The issue is not simply the availability of books or materials. The fundamental problem is the "
         "effective integration of Abacus into everyday mathematics teaching — and the translation of "
         "previous training into routine classroom practice. The previously documented concern about "
         "limited French-speaking implementation is preserved.",
         size=11.5, color=TEXT_DARK, line_spacing=1.12)

# ============================ SLIDE 8 — COMPARATIVE PRIMARY (preserved)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Comparative Assessment", "Primary School — English vs French", 8, TOTAL,
               "A clear, evidence-based contrast in how the programme is used across language streams.")
cw=5.85; cy=2.3; ch=3.0
card(s, ML, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
add_rect(s, ML, cy, cw, 0.6, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, cy, cw-0.5, 0.6, "English-Speaking  (CM1 / CM2)", size=15, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
status_pill(s, ML+0.25, cy+0.78, 2.2, 0.4, "GOOD IMPLEMENTATION", ACCENT_GREEN, WHITE, 10)
bullet_list(s, ML+0.25, cy+1.3, cw-0.5, 1.5,
    ["Programme actively used in lessons","Integrated into classroom activities",
     "Students participate and are exposed regularly","Practices worth replicating school-wide"],
    size=12, bcolor=ACCENT_GREEN, gap=7)
x2=ML+6.0
card(s, x2, cy, cw, ch, line=RED, shadow=True)
add_rect(s, x2, cy, cw, 0.6, fill=RED, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2+0.25, cy, cw-0.5, 0.6, "French-Speaking  (CM1 / CM2)", size=15, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
status_pill(s, x2+0.25, cy+0.78, 2.7, 0.4, "VERY LIMITED IMPLEMENTATION", RED, WHITE, 10)
bullet_list(s, x2+0.25, cy+1.3, cw-0.5, 1.5,
    ["Programme rarely used in practice","Implementation almost non-existent",
     "Prior training not translating to class","Significant concern requiring follow-up"],
    size=12, bcolor=RED, gap=7)
add_rect(s, ML+5.4, cy+1.1, 0.9, 0.9, fill=GOLD, shape=MSO_SHAPE.OVAL)
add_text(s, ML+5.4, cy+1.1, 0.9, 0.9, "VS", size=18, color=WHITE, bold=True, font=HEAD_FONT,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
add_rect(s, ML, 5.55, CW, 1.1, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, ML, 5.55, 0.12, 1.1, fill=GOLD)
add_text(s, ML+0.34, 5.68, CW-0.7, 0.35, "READING THIS COMPARISON", size=11, color=GOLD, bold=True,
         font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.98, CW-0.7, 0.6,
         "No percentages are invented here. The contrast is qualitative and based on classroom observation: "
         "strong, consistent integration in one stream and a pronounced gap in the other. Not all teachers "
         "have failed — the task is to understand and close the gap.",
         size=11.5, color=TEXT_DARK, line_spacing=1.12)

# ================== SLIDE 9 — PRIMARY IMPLEMENTATION ESTIMATES (progress bars)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Measured Reality", "Primary School Implementation Estimates", 9, TOTAL,
               "Estimated first-term implementation levels across primary classes (not student exam results).")
est = [
    ("KG", None, "Effective implementation", ACCENT_GREEN, LIGHT_GREEN_BG),
    ("CI", 30, "≈ 30%", AMBER, AMBER_BG),
    ("CP", 30, "≈ 30%", AMBER, AMBER_BG),
    ("CE1  (Grade 3)", 42.5, "40–45%", GREEN_MID, LIGHT_GREEN_BG),
    ("CE2  (Grade 4)", 35, "≈ 35%", GREEN_MID, LIGHT_GREEN_BG),
    ("CM1", 40, "≈ 40%", GREEN_MID, LIGHT_GREEN_BG),
    ("CM2", 45, "≈ 45%", GREEN_MID, LIGHT_GREEN_BG),
]
card(s, ML, 2.15, CW, 4.05, shadow=True)
ry=2.42; rh=0.46; barx=ML+2.6; barw=CW-2.6-2.0; lblx=ML+CW-1.9
for i,(lv,pct,lab,col,bgc) in enumerate(est):
    y=ry+i*(rh+0.07)
    add_text(s, ML+0.3, y-0.02, 2.2, rh, lv, size=12.5, color=GREEN, bold=True, font=BODY_FONT,
             anchor=MSO_ANCHOR.MIDDLE)
    progress_bar(s, barx, y+0.10, barw, 0.26, pct, track=LINE_SOFT, fill=col)
    status_pill(s, lblx, y+0.02, 1.7, 0.38, lab, col, WHITE if col!=AMBER else AMBER, 9.5)
add_rect(s, ML, 6.35, CW, 0.62, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 6.35, CW-0.5, 0.62,
         "These figures are estimated first-term implementation levels. KG's implementation is already "
         "effective; the CE1 range (40–45%) is preserved as supplied. None are examination scores.",
         size=11, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

# ================== SLIDE 10 — FIRST TERM ANALYSIS (foundation phase)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Context", "First-Term Analysis: Foundation & Familiarisation", 10, TOTAL,
               "Understanding why current implementation levels look the way they do.")
add_text(s, ML, 2.1, CW, 0.8,
         "The first term was largely characterised by foundational learning and familiarisation. Teachers "
         "concentrated considerably on preparing students before full integration into ordinary mathematics:",
         size=12.5, color=TEXT_DARK, line_spacing=1.18)
bullet_list(s, ML, 3.0, CW, 2.0, [
    "Helping students understand the Abacus system",
    "Teaching students how the Abacus works",
    "Developing bead recognition and manipulation",
    "Introducing basic operations",
    "Helping students acquire the necessary skills before integration",
], size=13, bcolor=GOLD, gap=9)
add_rect(s, ML, 5.35, CW, 1.15, fill=LIGHT_GREEN_BG, line=ACCENT_GREEN, line_w=1.25, shadow=True)
add_rect(s, ML, 5.35, 0.12, 1.15, fill=ACCENT_GREEN)
add_text(s, ML+0.34, 5.5, CW-0.7, 0.35, "KEY MESSAGE", size=11, color=GREEN, bold=True,
         font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.82, CW-0.7, 0.6,
         "The first term was primarily a foundation-building and familiarisation phase. The second term must "
         "focus more strongly on practical implementation and integration into ordinary mathematics lessons.",
         size=12.5, color=TEXT_DARK, bold=True, font=BODY_FONT, line_spacing=1.15)

# ================== SLIDE 11 — CE1 (Grade 3)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary — Dedicated Analysis", "CE1 — Grade 3", 11, TOTAL,
               "Estimated implementation 40–45% · a promising and encouraging evolution.")
card(s, ML, 2.35, 5.4, 3.9, line=GREEN_MID, shadow=True)
add_rect(s, ML, 2.35, 5.4, 0.7, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.35, 5.0, 0.7, "CE1 — Grade 3", size=18, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
status_pill(s, ML+0.25, 3.2, 1.9, 0.42, "40–45%", GREEN_MID, WHITE, 12)
add_text(s, ML+0.25, 3.75, 5.0, 0.35, "Estimated implementation", size=10.5, color=TEXT_MUTED, font=BODY_FONT)
bullet_list(s, ML+0.25, 4.2, 5.0, 1.9, [
    "Both English- and French-speaking teachers use the programme",
    "The evolution is promising",
    "Students are making promising progress",
    "New & returning students must understand how Abacus works",
    "Abacus must progressively be integrated into ordinary maths",
], size=11.5, bcolor=ACCENT_GREEN, gap=8)
# right positive visual
add_rect(s, ML+5.7, 2.35, 6.0, 3.9, fill=LIGHT_GREEN_BG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_abacus(s, ML+6.6, 2.9, 4.2, 2.8, GREEN_MID, GOLD, GREEN_MID)
add_text(s, ML+5.9, 5.55, 5.6, 0.6,
         "Positive indicator: both language streams are actively engaged — a strong base to build on.",
         size=12, color=GREEN, bold=True, font=BODY_FONT, align=PP_ALIGN.CENTER, line_spacing=1.1)

# ================== SLIDE 12 — CE2 (Grade 4)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary — Dedicated Analysis", "CE2 — Grade 4", 12, TOTAL,
               "Estimated implementation ≈ 35% · encouraging progression to consolidate.")
card(s, ML, 2.35, 5.4, 3.9, line=GREEN_MID, shadow=True)
add_rect(s, ML, 2.35, 5.4, 0.7, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.35, 5.0, 0.7, "CE2 — Grade 4", size=18, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
status_pill(s, ML+0.25, 3.2, 1.6, 0.42, "≈ 35%", GREEN_MID, WHITE, 12)
add_text(s, ML+0.25, 3.75, 5.0, 0.35, "Estimated implementation", size=10.5, color=TEXT_MUTED, font=BODY_FONT)
bullet_list(s, ML+0.25, 4.2, 5.0, 1.9, [
    "Both English- and French-speaking teachers use the programme",
    "Student progression is encouraging",
    "Students need to strengthen their understanding of Abacus",
    "Integration into regular mathematics must continue to improve",
], size=11.5, bcolor=ACCENT_GREEN, gap=9)
add_rect(s, ML+5.7, 2.35, 6.0, 3.9, fill=LIGHT_GREEN_BG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_abacus(s, ML+6.6, 2.9, 4.2, 2.8, GREEN_MID, GOLD, GREEN_MID)
add_text(s, ML+5.9, 5.55, 5.6, 0.6,
         "Priority: consolidate understanding and strengthen classroom integration.",
         size=12, color=GREEN, bold=True, font=BODY_FONT, align=PP_ALIGN.CENTER, line_spacing=1.1)

# ================== SLIDE 13 — DIVIDER PART 2
s = new_slide()
divider(s, "2", "Teacher Implementation\n& Operational Challenges",
        "Individual accountability, practice frequency, and the secondary-school timetable.")

# ================== SLIDE 14 — TEACHER REGISTER (restructured)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Accountability", "Individual Teacher Implementation Register", 14, TOTAL,
               "Editable monitoring table — distinguish each teacher's actual implementation status.")
add_text(s, ML, 2.0, CW, 0.45,
         "Four situations must not be treated as identical: (a) trained but not implementing · "
         "(b) understands but does not integrate into mathematics · (c) inconsistent implementation · "
         "(d) good implementation. Insert real names — none are invented here.",
         size=10.5, color=TEXT_MUTED, italic=True, line_spacing=1.1)
data = [
    ["Teacher's Name","Class","Training Status","Implementation Status","Observations"],
    ["[Insert name]","[Class]","Trained","Good implementation","[Observations]"],
    ["[Insert name]","[Class]","Trained","Not implementing","[Observations]"],
    ["[Insert name]","[Class]","Trained","Understands but does not integrate Abacus into mathematics","[Observations]"],
    ["[Insert name]","[Class]","Trained","Inconsistent implementation","[Observations]"],
    ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"],
    ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"],
    ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"],
    ["[Insert name]","[Class]","[Trained / Not trained]","[Insert status]","[Observations]"],
]
rows=len(data); cols=5
tbl = make_table(s, ML, 2.55, CW, 3.9, rows, cols, data,
                 col_widths=[1.7,1.1,1.5,4.4,3.3], row_height=0.39, body_size=10, header_size=11)
fillmap = {1:LIGHT_GREEN_BG,2:RED_BG,3:AMBER_BG,4:LIGHT_GREEN_BG}
for r in range(1,rows):
    cell=tbl.cell(r,3)
    if r in fillmap:
        cell.fill.solid(); cell.fill.fore_color.rgb=fillmap[r]
        for p in cell.text_frame.paragraphs:
            for rr in p.runs:
                rr.font.color.rgb = (GREEN if r in (1,4) else (RED if r==2 else AMBER))
                rr.font.bold=True
add_text(s, ML, 6.55, CW, 0.4,
         "Categories reflect actual classroom practice, not assumptions. Complete the remaining rows with "
         "verified data — never assign a status to a named teacher without confirmation.",
         size=9.5, color=TEXT_MUTED, italic=True)

# ================== SLIDE 15 — INSUFFICIENT WEEKLY PERIODS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Programme Limitation", "Primary: Insufficient Weekly Periods", 15, TOTAL,
               "In primary school, Abacus is taught only once a week — insufficient for its objectives.")
card(s, ML, 2.35, 4.6, 3.6)
add_text(s, ML+0.3, 2.55, 4.0, 0.4, "CURRENT PRACTICE", size=11, color=AMBER, bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.3, 2.95, 4.0, 1.2, "1×", size=70, color=AMBER, bold=True, font=HEAD_FONT, align=PP_ALIGN.CENTER)
add_text(s, ML+0.3, 4.05, 4.0, 0.5, "per week", size=20, color=GREEN, bold=True, font=HEAD_FONT, align=PP_ALIGN.CENTER)
add_text(s, ML+0.3, 4.65, 4.0, 0.9,
         "A single weekly session does not provide enough exposure for continuous development and mastery.",
         size=12, color=TEXT_DARK, align=PP_ALIGN.CENTER, line_spacing=1.15)
dx=ML+0.3; dw=0.66; gap=0.12
for i,d in enumerate(["Mon","Tue","Wed","Thu","Fri"]):
    x=dx+i*(dw+gap); active=(i==2)
    add_rect(s, x, 5.4, dw, 0.5, fill=(ACCENT_GREEN if active else CARD_WHITE), line=(ACCENT_GREEN if active else LINE_SOFT),
             line_w=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x, 5.4, dw, 0.5, d, size=10.5, color=(WHITE if active else TEXT_MUTED), bold=active,
             font=BODY_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, ML+0.3, 6.0, 4.0, 0.4, "Only one scheduled Abacus day each week.", size=10.5, color=TEXT_MUTED, italic=True)
rx=ML+5.0; rw=CW-5.0
add_text(s, rx, 2.35, rw, 0.4, "WHY FREQUENCY MATTERS", size=12, color=GREEN, bold=True, font=BODY_FONT, spacing=1.5)
bullet_list(s, rx, 2.78, rw, 1.5,
    ["Students need more regular opportunities to practise","Skills require frequent consolidation",
     "One session cannot ensure continuous development","The programme must not remain an isolated weekly activity"],
    size=12.5, bcolor=AMBER, gap=7)
add_rect(s, rx, 4.45, rw, 1.5, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, rx, 4.45, 0.12, 1.5, fill=GOLD)
add_text(s, rx+0.32, 4.58, rw-0.6, 0.35, "RECOMMENDATIONS", size=11, color=GOLD, bold=True, font=BODY_FONT, spacing=2)
bullet_list(s, rx+0.32, 4.95, rw-0.6, 1.0,
    ["Increase the frequency of Abacus practice","Integrate techniques into ordinary maths lessons",
     "Apply Abacus when teaching operations","Monitor regular classroom implementation","Provide more practice opportunities"],
    size=10.5, bcolor=GOLD, gap=4)

# ================== SLIDE 16 — SECONDARY IMPLEMENTATION
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary School", "Secondary Implementation & Progress", 16, TOTAL,
               "The programme is operational; students use Abacus for the four operations and teachers integrate it.")
card(s, ML, 2.35, 4.6, 3.7, line=GREEN_MID)
add_rect(s, ML, 2.35, 4.6, 0.6, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.35, 4.1, 0.6, "Current Status: Operational", size=15, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
check_icon(s, ML+0.3, 3.15, 0.4, ACCENT_GREEN)
add_text(s, ML+0.8, 3.12, 3.6, 0.5, "Programme actively running", size=12.5, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, ML+0.3, 3.75, 4.0, 0.4, "Advanced operations in use:", size=12, color=GOLD, bold=True, font=BODY_FONT)
bullet_list(s, ML+0.3, 4.15, 4.0, 1.6, ["Large-number addition","Subtraction","Multiplication","Division"],
            size=12.5, bcolor=ACCENT_GREEN, gap=6)
rx=ML+5.0; rw=CW-5.0
add_text(s, rx, 2.35, rw, 0.4, "OBSERVATIONS", size=12, color=GREEN, bold=True, font=BODY_FONT, spacing=1.5)
bullet_list(s, rx, 2.78, rw, 1.6,
    ["Students actively use Abacus techniques","Teachers integrate them into regular mathematics",
     "This represents positive, measurable progress","A strong area of implementation to build upon"],
    size=12.5, bcolor=ACCENT_GREEN, gap=8)
add_rect(s, rx, 4.7, rw, 1.3, fill=CARD_WHITE, line=LINE_SOFT, shadow=True)
add_rect(s, rx, 4.7, 0.12, 1.3, fill=GOLD)
add_text(s, rx+0.32, 4.82, rw-0.6, 0.35, "BALANCED VIEW", size=11, color=GOLD, bold=True, font=BODY_FONT, spacing=2)
add_text(s, rx+0.32, 5.12, rw-0.6, 0.85,
         "Secondary implementation should not be portrayed as unsuccessful. Its achievements are real; the "
         "remaining limitation is organisational, not a lack of commitment.",
         size=12, color=TEXT_DARK, line_spacing=1.15)

# ================== SLIDE 17 — NEW & RETURNING STUDENTS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Differentiated Support", "New & Returning Students", 17, TOTAL,
               "The secondary programme takes different student starting points into account.")
# New students
card(s, ML, 2.4, 5.85, 4.0, line=ACCENT_GREEN, shadow=True)
add_rect(s, ML, 2.4, 5.85, 0.7, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.4, 5.4, 0.7, "New Students", size=17, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, ML+0.25, 3.2, 5.4, 0.5,
         "Separated from returning students for a one-month refresher & familiarisation period:",
         size=11.5, color=TEXT_DARK, bold=True, line_spacing=1.1)
bullet_list(s, ML+0.25, 3.85, 5.4, 2.3, [
    "Introduced to the Abacus system",
    "Receive refresher instruction",
    "Mathematics exercises accompany the Abacus learning process",
    "Foundational understanding is strengthened before progressing further",
], size=12, bcolor=ACCENT_GREEN, gap=9)
# Returning students
x2=ML+6.0
card(s, x2, 2.4, 5.85, 4.0, line=GREEN_MID, shadow=True)
add_rect(s, x2, 2.4, 5.85, 0.7, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2+0.25, 2.4, 5.4, 0.7, "Returning Students", size=17, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, x2+0.25, 3.2, 5.4, 0.5, "Organised separately and continue with the established programme:",
         size=11.5, color=TEXT_DARK, bold=True, line_spacing=1.1)
bullet_list(s, x2+0.25, 3.85, 5.4, 2.3, [
    "Continue with the established programme",
    "Progress through its implementation activities",
    "Build on prior Abacus experience",
    "Advance towards more complex calculations",
], size=12, bcolor=GREEN_MID, gap=9)
add_text(s, ML, 6.55, CW, 0.4,
         "This differentiation demonstrates that the secondary programme adapts to varied student starting points.",
         size=11, color=TEXT_MUTED, italic=True)

# ================== SLIDE 18 — TALENT DEVELOPMENT (G7 & G9)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Talent Development", "Developing Mathematical Talent", 18, TOTAL,
               "Abacus builds computational ability — with particular strength at Grade 7 and Grade 9.")
def talent_card(x, grade, body):
    cw=5.85; cy=2.4; ch=2.6
    card(s, x, cy, cw, ch, line=GOLD, shadow=True)
    add_rect(s, x, cy, 0.12, ch, fill=GOLD)
    icon_circle(s, x+0.3, cy+0.3, 0.7, GOLD, grade[0], WHITE, 22)
    add_text(s, x+1.1, cy+0.32, cw-1.3, 0.6, grade, size=18, color=GREEN, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, x+0.32, cy+1.15, cw-0.6, 1.3, body, size=12, color=TEXT_DARK, line_spacing=1.2)
talent_card(ML, "Grade 7",
    "Students use Abacus techniques to perform increasingly complex calculations, strengthening numerical "
    "fluency and computational confidence at a pivotal stage.")
talent_card(ML+6.0, "Grade 9",
    "Advanced application of Abacus supports higher-order mathematical reasoning, preparing students for "
    "demanding problem-solving and examination tasks.")
add_rect(s, ML, 5.35, CW, 1.15, fill=LIGHT_GREEN_BG, line=ACCENT_GREEN, line_w=1.25, shadow=True)
add_rect(s, ML, 5.35, 0.12, 1.15, fill=ACCENT_GREEN)
add_text(s, ML+0.34, 5.5, CW-0.7, 0.35, "WHY IT MATTERS", size=11, color=GREEN, bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.82, CW-0.7, 0.6,
         "Abacus contributes to developing mathematical talent and computational abilities — students apply "
         "the methodology to progressively more complex mathematical calculations.",
         size=12, color=TEXT_DARK, bold=True, font=BODY_FONT, line_spacing=1.15)

# ================== SLIDE 19 — EXAMINATIONS & REPORT SHEET
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Assessment", "Examinations & Report-Sheet Integration", 19, TOTAL,
               "Assessments measure mathematical understanding using Abacus as the calculation methodology.")
card(s, ML, 2.35, 5.4, 3.7, line=GREEN_MID, shadow=True)
add_rect(s, ML, 2.35, 5.4, 0.62, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.35, 5.0, 0.62, "Examination Arrangements", size=15, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
bullet_list(s, ML+0.25, 3.15, 5.0, 2.6, [
    "Students sit examinations involving calculations performed with Abacus techniques",
    "Examinations are based on mathematics, using Abacus as the calculation methodology",
    "Results are intended for inclusion in students' academic report sheets",
    "Not a test of mere bead manipulation — a measure of mathematical competence",
], size=11.5, bcolor=ACCENT_GREEN, gap=9)
rx=ML+5.7; rw=CW-5.7
card(s, rx, 2.35, rw, 3.7, fill=LIGHT_GREEN_BG, shadow=True)
add_text(s, rx+0.25, 2.55, rw-0.5, 0.4, "WHAT THE ASSESSMENT MEASURES", size=12, color=GREEN, bold=True, font=BODY_FONT, spacing=1.5)
bullet_list(s, rx+0.25, 3.0, rw-0.5, 2.8, [
    "Mathematical understanding",
    "Accuracy",
    "Calculation skills",
    "Application of Abacus techniques",
], size=13, bcolor=GREEN_MID, gap=12)
add_text(s, ML, 6.25, CW, 0.4,
         "The goal is to evaluate genuine mathematical ability supported by Abacus, not rote manipulation.",
         size=11, color=TEXT_MUTED, italic=True)

# ================== SLIDE 20 — SECONDARY TIMETABLE CHALLENGE (preserved)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Organisational Constraint", "Secondary Timetable Challenge", 20, TOTAL,
               "One teaching period is allocated to three classes on the same day — limiting attention and practice.")
px=ML+0.2; py=2.7
add_rect(s, px, py, 2.5, 1.0, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_text(s, px, py, 2.5, 1.0, "1 Allocated\nAbacus Period", size=14, color=WHITE, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
add_rect(s, px+2.5, py+0.42, 0.7, 0.16, fill=GOLD)
classes=["Class A","Class B","Class C"]
bx=px+3.4; bw=2.5; bh=0.85; by0=py-0.15
for i,c in enumerate(classes):
    by=by0+i*1.05
    add_rect(s, bx, by, bw, bh, fill=CARD_WHITE, line=AMBER, line_w=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, bx, by, bw, bh, c, size=14, color=AMBER, bold=True, font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_rect(s, px+3.2, by+bh/2-0.02, 0.2, 0.04, fill=GOLD)
rx=bx+bw+0.5; rw=13.333-MR-rx
add_text(s, rx, 2.5, rw, 0.4, "WHY THIS IS A PROBLEM", size=12, color=AMBER, bold=True, font=BODY_FONT, spacing=1.5)
bullet_list(s, rx, 2.92, rw, 2.0,
    ["Insufficient attention to each class","Limited meaningful practice time",
     "Difficulty supporting students individually","Hard to maintain effective sessions",
     "Slow progression through the programme"],
    size=12, bcolor=AMBER, gap=7)
add_rect(s, ML, 5.55, CW, 1.1, fill=CARD_WHITE, line=GREEN_MID, line_w=1.25, shadow=True)
add_rect(s, ML, 5.55, 0.12, 1.1, fill=GREEN_MID)
add_text(s, ML+0.34, 5.67, CW-0.7, 0.35, "RECOMMENDATIONS FOR SECONDARY", size=11, color=GREEN_MID, bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.97, CW-0.7, 0.65,
         "Review period allocation · provide more dedicated time per class · improve session organisation · "
         "continue integrating techniques · monitor progress in the four operations. This challenge is "
         "preserved — implementation is effective, but organisation must improve.",
         size=11.5, color=TEXT_DARK, line_spacing=1.15)

# ================== SLIDE 21 — KEY CHALLENGES (preserved)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Synthesis", "Key Implementation Challenges", 21, TOTAL,
               "Eight challenges, organised into three categories for clearer management action.")
cats = [
    ("PEDAGOGICAL", GREEN, ["Mental calculation still under development in KG and CI",
        "Insufficient integration into regular mathematics lessons"]),
    ("TEACHER IMPLEMENTATION", AMBER, ["Inconsistent teacher engagement",
        "Limited use in French-speaking CM1 and CM2","Training not consistently translated into practice"]),
    ("ORGANISATIONAL", GOLD, ["Only one weekly Abacus session",
        "Secondary timetable constrains three classes","Need for systematic monitoring & accountability"]),
]
cw=(CW-0.8)/3; cy=2.35; ch=3.7
for i,(t,col,items) in enumerate(cats):
    x=ML+i*(cw+0.4)
    card(s, x, cy, cw, ch, line=col, shadow=True)
    add_rect(s, x, cy, cw, 0.62, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x+0.22, cy, cw-0.44, 0.62, t, size=13.5, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, spacing=1)
    bullet_list(s, x+0.25, cy+0.85, cw-0.5, ch-1.0, items, size=12, bcolor=col, gap=10)
add_text(s, ML, 6.2, CW, 0.4,
         "These challenges are interconnected: organisational limits and teacher practice both shape what "
         "students ultimately learn.", size=11, color=TEXT_MUTED, italic=True)

# ================== SLIDE 22 — REPORT CARD PROPOSAL (preserved + emphasise)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Strategic Proposal", "Abacus Assessment on Report Cards", 22, TOTAL,
               "A strategic priority for Term Two, subject to management approval — give Abacus formal weight.")
add_rect(s, ML, 2.1, CW, 0.75, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.1, CW-0.5, 0.75,
         "PROPOSAL:  Formally assess Abacus and include it on students' academic report cards, starting Term Two.",
         size=13, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)
def benefit_col(x, title, items, col):
    cw=5.85; cy=3.05; ch=1.95
    card(s, x, cy, cw, ch, line=col, shadow=True)
    add_rect(s, x, cy, 0.12, ch, fill=col)
    add_text(s, x+0.3, cy+0.18, cw-0.5, 0.4, title, size=14, color=GREEN, bold=True, font=HEAD_FONT)
    bullet_list(s, x+0.3, cy+0.65, cw-0.55, 1.2, items, size=11.5, bcolor=col, gap=5)
benefit_col(ML, "Benefits for Students", ["Greater seriousness & commitment","Regular practice",
    "Recognition of progress","Increased motivation"], ACCENT_GREEN)
benefit_col(ML+6.0, "Benefits for Teachers", ["Greater responsibility","More consistent implementation",
    "Better integration into ordinary maths","Stronger accountability"], GREEN_MID)
add_rect(s, ML, 5.2, CW, 1.45, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.45, fill=GOLD)
add_text(s, ML+0.34, 5.32, CW-0.7, 0.35, "PROPOSED ASSESSMENT CRITERIA  (adapted per level)", size=11, color=GOLD, bold=True, font=BODY_FONT, spacing=1.5)
add_text(s, ML+0.34, 5.64, CW-0.7, 0.95,
         "Understanding of Abacus principles · bead identification & manipulation · accuracy in calculations · "
         "speed and fluency · mental calculation where appropriate · application of Abacus in mathematics. "
         "Criteria must reflect skills actually taught — not identical across KG, primary and secondary.",
         size=11.5, color=TEXT_DARK, line_spacing=1.14)

# ================== SLIDE 23 — DIVIDER PART 3
s = new_slide()
divider(s, "3", "Strategy &\nTerm-Two Roadmap",
        "From accountability to assessment — a measurable plan for stronger implementation.")

# ================== SLIDE 24 — TERM TWO: FOUNDATION -> IMPLEMENTATION
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Strategic Shift", "Term Two: From Foundation to Implementation", 24, TOTAL,
               "The second term must shift decisively from familiarisation to practical integration.")
# two big comparison cards
cw=5.85; cy=2.3; ch=3.0
card(s, ML, cy, cw, ch, line=AMBER, shadow=True)
add_rect(s, ML, cy, cw, 0.62, fill=AMBER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, cy, cw-0.5, 0.62, "FIRST TERM", size=15, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, ML+0.25, cy+0.7, cw-0.5, 0.35, "Foundation & Familiarisation", size=12.5, color=AMBER, bold=True, font=BODY_FONT)
bullet_list(s, ML+0.25, cy+1.15, cw-0.5, 1.7,
    ["Heavy focus on understanding the Abacus system","Foundational learning & bead manipulation",
     "Introduction of basic operations","Full integration not yet achieved in all classes"],
    size=11.5, bcolor=AMBER, gap=7)
x2=ML+6.0
card(s, x2, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
add_rect(s, x2, cy, cw, 0.62, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2+0.25, cy, cw-0.5, 0.62, "SECOND TERM", size=15, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, x2+0.25, cy+0.7, cw-0.5, 0.35, "Implementation & Integration", size=12.5, color=GREEN_MID, bold=True, font=BODY_FONT)
bullet_list(s, x2+0.25, cy+1.15, cw-0.5, 1.7,
    ["Strengthen implementation in all primary classes","Integrate Abacus into ordinary maths lessons",
     "Increase practice beyond one weekly session","Improve teacher accountability & refresher training",
     "Introduce assessments & report-card integration"],
    size=11.5, bcolor=ACCENT_GREEN, gap=6)
add_rect(s, ML, 5.55, CW, 1.1, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 5.55, CW-0.5, 1.1,
         "Term-Two priorities: strengthen implementation · integrate into maths · increase practice · improve "
         "accountability · organise refresher training · introduce assessment & report cards · continue "
         "secondary talent development · improve secondary timetable · monitor systematically.",
         size=11.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.12)

# ================== SLIDE 25 — TERM TWO ACTION PLAN TABLE
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Action Plan", "Term Two Action Plan", 25, TOTAL,
               "A structured plan linking each priority to an action and an expected outcome.")
data = [
    ["Priority","Recommended Action","Expected Outcome"],
    ["Teacher accountability","Monitor individual implementation","Greater responsibility"],
    ["Teacher development","Targeted refresher training","Improved teaching competence"],
    ["Classroom integration","Integrate Abacus into regular mathematics","Better curriculum integration"],
    ["Practice frequency","Increase practice opportunities","Stronger student mastery"],
    ["Formal assessment","Introduce Abacus assessments","Greater student commitment"],
    ["Report cards","Include Abacus assessment","Recognition of progress"],
    ["Secondary organisation","Review timetable allocation","More effective teaching time"],
    ["Monitoring","Regular classroom observations","Consistent implementation"],
]
rows=len(data); cols=3
make_table(s, ML, 2.1, CW, 4.55, rows, cols, data,
           col_widths=[2.6,5.8,3.3], row_height=0.46, body_size=10.8, header_size=11.5)

# ================== SLIDE 26 — TERM TWO ROADMAP (preserved)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Roadmap", "Term Two Priority Roadmap", 26, TOTAL,
               "Seven sequenced priorities — from individual accountability to continuous monitoring.")
prios = [
    ("1","Teacher Accountability","Identify non-implementing teachers; establish individual follow-up."),
    ("2","Refresher Training","Strengthen understanding and practical application, especially for trained-but-inactive teachers."),
    ("3","Classroom Integration","Make Abacus part of regular mathematics teaching."),
    ("4","Increased Practice","Move beyond the limitation of one weekly session."),
    ("5","Formal Assessment","Introduce Abacus assessment & report-card integration (subject to approval)."),
    ("6","Secondary Timetable","Review the organisation of teaching periods for the three classes."),
    ("7","Continuous Monitoring","Track implementation and student progress consistently."),
]
cw=(CW-0.9)/4; ch=2.1
positions=[(ML+i*(cw+0.3), 2.4) for i in range(4)] + [(ML+0.9+i*(cw+0.3), 2.4+ch+0.35) for i in range(3)]
for i,(n,t,b) in enumerate(prios):
    x,y=positions[i]
    card(s, x, y, cw, ch, shadow=True)
    icon_circle(s, x+0.22, y+0.22, 0.6, GREEN, n, WHITE, 20)
    add_text(s, x+0.95, y+0.2, cw-1.1, 0.65, t, size=13.5, color=GREEN, bold=True, font=HEAD_FONT, line_spacing=0.95)
    add_rect(s, x+0.22, y+0.95, cw-0.44, 0.02, fill=GOLD_SOFT)
    add_text(s, x+0.22, y+1.05, cw-0.44, 0.95, b, size=10.8, color=TEXT_DARK, line_spacing=1.12)

# ================== SLIDE 27 — ABACUS BOOK VERSION 2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Long-Term Strategy", "Strategic Proposal: Abacus Book — Version 2", 27, TOTAL,
               "A future edition built on real classroom experience and teacher feedback (not yet started).")
add_text(s, ML, 2.05, CW, 0.5,
         "At the end of the next academic year, develop an improved Abacus Book — Version 2 — informed by "
         "actual classroom experiences and feedback collected from teachers.",
         size=12, color=TEXT_DARK, line_spacing=1.15)
phases=[
    ("1","Feedback Collection","Collect suggestions & observations from teachers throughout the year."),
    ("2","Evaluation","Analyse feedback; identify areas requiring improvement."),
    ("3","Content Revision","Review explanations, examples, exercises, progression & activities."),
    ("4","Version 2 Development","Develop an improved edition based on classroom experience."),
    ("5","Validation","Review and validate the revised edition before future implementation."),
]
# 5-step horizontal roadmap
n=5; cw=(CW-1.6)/n; cy=2.75; ch=2.0
for i,(num,t,b) in enumerate(phases):
    x=ML+i*(cw+0.4)
    card(s, x, cy, cw, ch, shadow=True)
    icon_circle(s, x+cw/2-0.32, cy+0.22, 0.64, GREEN_MID, num, WHITE, 20)
    add_text(s, x+0.1, cy+0.95, cw-0.2, 0.4, t, size=11.5, color=GREEN, bold=True, font=HEAD_FONT, align=PP_ALIGN.CENTER, line_spacing=0.95)
    add_text(s, x+0.12, cy+1.4, cw-0.24, 0.55, b, size=9.8, color=TEXT_DARK, align=PP_ALIGN.CENTER, line_spacing=1.05)
    if i<n-1:
        add_text(s, x+cw+0.02, cy+0.3, 0.4, 0.4, "→", size=18, color=GOLD, bold=True, font=BODY_FONT, align=PP_ALIGN.CENTER)
add_rect(s, ML, 5.1, CW, 1.5, fill=LIGHT_GREEN_BG, line=ACCENT_GREEN, line_w=1.25, shadow=True)
add_rect(s, ML, 5.1, 0.12, 1.5, fill=ACCENT_GREEN)
add_text(s, ML+0.34, 5.24, CW-0.7, 0.35, "AREAS TO CONSIDER", size=11, color=GREEN, bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.56, CW-0.7, 0.95,
         "Teachers' suggestions & observations · difficulties with the current book · improved explanations · "
         "better exercises & activities · students' learning needs · integration into ordinary mathematics · "
         "suitability for the different educational levels.",
         size=11.5, color=TEXT_DARK, line_spacing=1.15)

# ================== SLIDE 28 — SCHOOL-WIDE DASHBOARD (all levels)
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Executive Dashboard", "School-Wide Implementation Summary", 28, TOTAL,
               "A level-by-level qualitative view — implementation status and the main priority for each.")
data = [
    ["Educational Level","First Term Status","Status","Main Priority"],
    ["KG","Effective implementation",("Effective",{'fill':LIGHT_GREEN_BG,'color':GREEN,'bold':True}),"Consolidate & develop mental calculation"],
    ["CI","Approximately 30%",("≈30%",{'fill':AMBER_BG,'color':AMBER,'bold':True}),"Strengthen implementation"],
    ["CP","Approximately 30%",("≈30%",{'fill':AMBER_BG,'color':AMBER,'bold':True}),"Strengthen implementation"],
    ["CE1  ·  Grade 3","Approximately 40–45%",("40–45%",{'fill':LIGHT_GREEN_BG,'color':GREEN,'bold':True}),"Consolidate promising progress"],
    ["CE2  ·  Grade 4","Approximately 35%",("≈35%",{'fill':LIGHT_GREEN_BG,'color':GREEN,'bold':True}),"Improve integration"],
    ["CM1","Approximately 40%",("≈40%",{'fill':LIGHT_GREEN_BG,'color':GREEN,'bold':True}),"Improve overall implementation"],
    ["CM2","Approximately 45%",("≈45%",{'fill':LIGHT_GREEN_BG,'color':GREEN,'bold':True}),"Improve overall implementation"],
    ["Secondary","Operational",("Operational",{'fill':RGBColor(0xDD,0xEA,0xE3),'color':GREEN_MID,'bold':True}),"Talent development & timetable improvement"],
]
rows=len(data); cols=4
make_table(s, ML, 2.2, CW, 4.2, rows, cols, data,
           col_widths=[2.4,5.0,1.9,2.8], row_height=0.43, body_size=10.8, header_size=11.5)
add_text(s, ML, 6.55, CW, 0.4,
         "Indicators are qualitative implementation statuses — no statistical scores are invented. Primary "
         "levels and Secondary are shown distinctly; each carries an appropriate priority.",
         size=10, color=TEXT_MUTED, italic=True)

# ================== SLIDE 29 — EXECUTIVE CONCLUSION
s = new_slide()
bg(s, GREEN)
add_rect(s, ML, 0.7, 0.10, 0.9, fill=GOLD)
add_text(s, ML+0.28, 0.62, CW, 0.3, "EXECUTIVE CONCLUSION", size=12, color=GOLD, bold=True, font=BODY_FONT, spacing=3)
add_text(s, ML+0.26, 0.95, CW, 0.8, "A Stronger Implementation Phase for Term Two", size=29, color=WHITE, bold=True, font=HEAD_FONT)
add_text(s, ML+0.28, 1.8, CW-0.4, 2.5,
         "The first term was an important foundation-building period for the Abacus programme at Oak "
         "International School. Across primary school, considerable effort was devoted to familiarising "
         "students with Abacus and helping them understand its practical use. Implementation levels vary "
         "across classes, with promising developments in several areas and clear opportunities for improvement. "
         "The secondary programme has demonstrated strong operational progress — including differentiated "
         "support for new and returning students and the use of Abacus in more advanced calculations. The "
         "second term must focus more strongly on effective implementation, integration into ordinary "
         "mathematics lessons, teacher accountability, increased practice and formal student assessment. In "
         "the longer term, teachers' feedback and classroom experiences will provide the foundation for "
         "developing Abacus Book Version 2.",
         size=12.5, color=LIGHT_GREEN, line_spacing=1.2)
add_rect(s, ML, 4.55, CW, 1.25, fill=GREEN_DK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_rect(s, ML, 4.55, 0.14, 1.25, fill=GOLD)
add_text(s, ML+1.3, 4.66, CW-1.7, 1.1,
         "Abacus must move beyond a once-a-week activity and become an integral part of mathematics "
         "learning at Oak International School.",
         size=16, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
add_text(s, ML+0.28, 6.05, CW-0.5, 0.7,
         "The success of the programme depends on the combined commitment of teachers, students and school "
         "management.", size=12, color=GOLD_SOFT, italic=True, font=BODY_FONT, line_spacing=1.15)
footer(s, 29, TOTAL, dark=True)

# ------------------------------------------------------------------ SAVE
out = "/home/user/Abacus-texbook/Oak_Abacus_FirstTerm_Report.pptx"
prs.save(out)
print("Saved:", out, "slides:", len(prs.slides._sldIdLst))
