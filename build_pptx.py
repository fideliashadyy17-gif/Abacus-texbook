# -*- coding: utf-8 -*-
"""
Premium PowerPoint generator for Oak International School
Abacus Programme — First Term Implementation, Monitoring & Evaluation Report
Builds a fully editable, widescreen 16:9 .pptx with a custom visual identity.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ----------------------------------------------------------------------------
# PALETTE  (deep institutional green / white / neutral / gold + light green)
# ----------------------------------------------------------------------------
GREEN        = RGBColor(0x1B, 0x43, 0x32)   # deep institutional green
GREEN_DK     = RGBColor(0x12, 0x30, 0x24)
GREEN_MID    = RGBColor(0x2D, 0x6A, 0x4F)
ACCENT_GREEN = RGBColor(0x52, 0xB7, 0x8A)   # light green accent
LIGHT_GREEN  = RGBColor(0x95, 0xD5, 0xB2)
GOLD         = RGBColor(0xC9, 0xA2, 0x27)   # gold accent
GOLD_SOFT    = RGBColor(0xE6, 0xD9, 0xA8)
NEUTRAL      = RGBColor(0xF4, 0xF6, 0xF3)   # soft neutral background
CARD_WHITE   = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK    = RGBColor(0x22, 0x2A, 0x25)
TEXT_MUTED   = RGBColor(0x5C, 0x66, 0x60)
WHITE        = RGBColor(0xFF, 0xFF, 0xFF)
LINE_SOFT    = RGBColor(0xDD, 0xE3, 0xDD)
AMBER        = RGBColor(0xC8, 0x7A, 0x13)   # for "limited" status
AMBER_BG     = RGBColor(0xFB, 0xEF, 0xD8)
RED_BG       = RGBColor(0xF7, 0xE4, 0xE1)
RED          = RGBColor(0xB4, 0x3A, 0x2E)

HEAD_FONT = "Georgia"
BODY_FONT = "Calibri"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
ML = 0.7          # left margin (inches)
MR = 0.7
CW = 13.333 - ML - MR   # content width

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]

# ----------------------------------------------------------------------------
# LOW-LEVEL HELPERS
# ----------------------------------------------------------------------------

def new_slide():
    return prs.slides.add_slide(BLANK)

def _I(v):
    return Inches(v)

def send_to_back(slide, shape):
    sp = shape._element
    sp.getparent().remove(sp)
    slide.shapes._spTree.insert(2, sp)

def add_rect(slide, x, y, w, h, fill=None, line=None, line_w=1.0,
             shape=MSO_SHAPE.RECTANGLE, transparency=None, shadow=False):
    shp = slide.shapes.add_shape(shape, _I(x), _I(y), _I(w), _I(h))
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line; shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    if transparency is not None:
        # set fill alpha
        spPr = shp._element.spPr
        srgb = spPr.find(qn('a:solidFill') + '/' + qn('a:srgbClr'))
        if srgb is None:
            sf = spPr.find(qn('a:solidFill'))
            srgb = sf.find(qn('a:srgbClr'))
        if srgb is not None:
            a = srgb.makeelement(qn('a:alpha'), {'val': str(int(transparency*1000))})
            srgb.append(a)
    if shadow:
        add_soft_shadow(shp)
    return shp

def add_soft_shadow(shape):
    spPr = shape._element.spPr
    effLst = spPr.makeelement(qn('a:effectLst'), {})
    shdw = spPr.makeelement(qn('a:outerShdw'),
            {'blurRad':'52000','dist':'22000','dir':'5400000','rotWithShape':'0'})
    clr = spPr.makeelement(qn('a:srgbClr'), {'val':'AAB4AD'})
    alpha = spPr.makeelement(qn('a:alpha'), {'val':'38000'})
    clr.append(alpha); shdw.append(clr); effLst.append(shdw); spPr.append(effLst)

def set_char_spacing(run, pts):
    rPr = run._r.get_or_add_rPr()
    for tag in ('a:spc',):
        el = rPr.find(qn(tag))
        if el is not None:
            rPr.remove(el)
    spc = rPr.makeelement(qn('a:spc'), {})
    spcPts = spc.makeelement(qn('a:spcPts'), {'val': str(int(pts*100))})
    spc.append(spcPts)
    rPr.append(spc)

def add_text(slide, x, y, w, h, text, size, color=TEXT_DARK, bold=False,
             italic=False, align=PP_ALIGN.LEFT, font=BODY_FONT, anchor=MSO_ANCHOR.TOP,
             line_spacing=1.0, spacing_after=0, spacing=None):
    tb = slide.shapes.add_textbox(_I(x), _I(y), _I(w), _I(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    p.space_after = Pt(spacing_after)
    run = p.add_run(); run.text = text
    f = run.font
    f.size = Pt(size); f.bold = bold; f.italic = italic; f.name = font; f.color.rgb = color
    if spacing is not None:
        set_char_spacing(run, spacing)
    return tb

def add_rich(slide, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
             line_spacing=1.0, spacing_after=0):
    """runs = list of (text, dict-of-font-opts) for a single paragraph."""
    tb = slide.shapes.add_textbox(_I(x), _I(y), _I(w), _I(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = align; p.line_spacing = line_spacing; p.space_after = Pt(spacing_after)
    for text, opts in runs:
        r = p.add_run(); r.text = text
        f = r.font
        f.size = Pt(opts.get('size', 14))
        f.bold = opts.get('bold', False)
        f.italic = opts.get('italic', False)
        f.name = opts.get('font', BODY_FONT)
        f.color.rgb = opts.get('color', TEXT_DARK)
        if 'spacing' in opts:
            set_char_spacing(r, opts['spacing'])
    return tb

def bg(slide, color):
    s = add_rect(slide, 0, 0, 13.333, 7.5, fill=color)
    send_to_back(slide, s)
    return s

def footer(slide, idx, total, dark=False):
    c = WHITE if dark else TEXT_MUTED
    add_text(slide, ML, 7.06, 8.5, 0.3,
             "Oak International School  ·  Abacus Programme — First Term M&E Report",
             size=8, color=c, font=BODY_FONT)
    add_text(slide, 13.333-MR-1.4, 7.06, 1.4, 0.3, f"{idx:02d} / {total:02d}",
             size=8, color=c, font=BODY_FONT, align=PP_ALIGN.RIGHT)

def content_header(slide, kicker, title, idx, total, subtitle=None):
    # left accent bar
    add_rect(slide, ML, 0.62, 0.10, 0.92, fill=GOLD)
    add_text(slide, ML+0.28, 0.55, CW-1, 0.3, kicker.upper(),
             size=11, color=GOLD, bold=True, font=BODY_FONT, spacing=2)
    add_text(slide, ML+0.26, 0.82, CW-1, 0.7, title,
             size=29, color=GREEN, bold=True, font=HEAD_FONT)
    if subtitle:
        add_text(slide, ML+0.28, 1.52, CW-1, 0.4, subtitle,
                 size=12.5, color=TEXT_MUTED, italic=True, font=BODY_FONT)
    # gold rule
    add_rect(slide, ML, 1.46 if not subtitle else 1.92, CW, 0.022, fill=GOLD_SOFT)
    footer(slide, idx, total)

def divider(slide, num, title, subtitle):
    bg(slide, GREEN)
    # faint large number, kept in the upper-right so it never meets the text
    add_text(slide, 9.0, 0.4, 3.9, 3.0, num, size=190, color=GREEN_MID,
             bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE,
             align=PP_ALIGN.RIGHT)
    # decorative abacus, lower-right corner
    add_abacus(slide, 9.1, 4.15, 3.2, 2.7, GREEN_DK, GOLD, LIGHT_GREEN)
    add_text(slide, 0.95, 1.35, 9.0, 0.4, f"PART {num}", size=13, color=GOLD,
             bold=True, font=BODY_FONT, spacing=4)
    add_text(slide, 0.9, 1.85, 8.2, 1.6, title, size=44, color=WHITE, bold=True,
             font=HEAD_FONT, line_spacing=1.02)
    add_text(slide, 0.95, 3.55, 7.8, 1.2, subtitle, size=15, color=LIGHT_GREEN,
             font=BODY_FONT, line_spacing=1.18)
    # bottom rule
    add_rect(slide, 0.95, 5.45, 3.2, 0.045, fill=GOLD)

# ----------------------------------------------------------------------------
# INFOGRAPHIC COMPONENTS
# ----------------------------------------------------------------------------

def add_abacus(slide, l, t, w, h, frame_color, beam_color, bead_color):
    """Stylised, fully-editable abacus illustration (soroban style)."""
    # outer frame
    frame = add_rect(slide, l, t, w, h, fill=NEUTRAL, line=frame_color,
                     line_w=2.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    # inner panel
    ix, iy, iw, ih = l+0.12*w, t+0.12*h, w-0.24*w, h-0.24*h
    add_rect(slide, ix, iy, iw, ih, fill=WHITE, line=frame_color, line_w=1.0,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    # beam (horizontal divider)
    beam_h = 0.07*h
    add_rect(slide, ix, iy+ih/2-beam_h/2, iw, beam_h, fill=beam_color)
    # rods + beads
    n = 5
    rod_x = [ix + iw*( (j+0.5)/n ) for j in range(n)]
    rod_w = 0.012*w
    add_rect(slide, ix+0.02*w, iy, 0.006*w, ih, fill=frame_color)
    for rx in rod_x:
        add_rect(slide, rx-rod_w/2, iy, rod_w, ih, fill=frame_color)
    bead_w = iw/n*0.62
    bead_h = bead_w*0.9
    # 2 beads above beam, 3 below (soroban)
    above = [1, 1]      # positions (top->down) for upper deck
    below = [1, 1, 0]   # gaps in lower deck
    top_y = iy + 0.05*ih
    bot_y = iy + ih/2 + beam_h/2 + 0.04*ih
    lower_zone = (iy+ih) - bot_y - 0.04*ih
    bstep = lower_zone/3.0
    for rx in rod_x:
        # upper deck: 2 beads
        for k in range(2):
            by = top_y + k*(bead_h+0.03*ih)
            add_rect(slide, rx-bead_w/2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.5, shape=MSO_SHAPE.OVAL)
        # lower deck: 3 beads with a gap after 2 (classic look)
        positions = [0, 1, 2]
        gap_after = 1  # leave a gap after the 2nd bead
        cnt = 0
        for k in positions:
            by = bot_y + (k)*(bead_h+0.03*ih)
            if k == gap_after+1:
                by += bead_h*0.5
            add_rect(slide, rx-bead_w/2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.5, shape=MSO_SHAPE.OVAL)
    return frame

def status_pill(slide, x, y, w, h, label, bg_color, text_color=WHITE, size=10.5):
    shp = add_rect(slide, x, y, w, h, fill=bg_color, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    tf = shp.text_frame; tf.word_wrap=True
    tf.margin_left=Pt(4); tf.margin_right=Pt(4); tf.margin_top=Pt(1); tf.margin_bottom=Pt(1)
    tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=label; f=r.font
    f.size=Pt(size); f.bold=True; f.name=BODY_FONT; f.color.rgb=text_color
    return shp

def card(slide, x, y, w, h, fill=CARD_WHITE, line=LINE_SOFT, shadow=True):
    shp = add_rect(slide, x, y, w, h, fill=fill, line=line, line_w=1.0,
                   shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=shadow)
    return shp

def icon_circle(slide, x, y, d, fill, symbol, sym_color=WHITE, sym_size=14):
    c = add_rect(slide, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL, shadow=False)
    tf=c.text_frame; tf.word_wrap=False
    tf.margin_left=0;tf.margin_right=0;tf.margin_top=0;tf.margin_bottom=0
    tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER
    r=p.add_run(); r.text=symbol; f=r.font
    f.size=Pt(sym_size); f.bold=True; f.name=BODY_FONT; f.color.rgb=sym_color
    return c

def check_icon(slide, x, y, d=0.30, color=ACCENT_GREEN):
    return icon_circle(slide, x, y, d, color, "✓", WHITE, 13)

def cross_icon(slide, x, y, d=0.30, color=RED):
    return icon_circle(slide, x, y, d, color, "✕", WHITE, 12)

def bullet_list(slide, x, y, w, h, items, size=13.5, color=TEXT_DARK,
                gap=7, bullet="▪", bcolor=ACCENT_GREEN, font=BODY_FONT,
                line_spacing=1.06):
    tb = slide.shapes.add_textbox(_I(x), _I(y), _I(w), _I(h))
    tf = tb.text_frame; tf.word_wrap=True
    tf.margin_left=0; tf.margin_right=0; tf.margin_top=0; tf.margin_bottom=0
    first=True
    for it in items:
        if isinstance(it, tuple):
            text, lvl = it
        else:
            text, lvl = it, 0
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first=False
        p.space_after = Pt(gap); p.line_spacing=line_spacing; p.level = lvl
        rb = p.add_run(); rb.text = ('      ' if lvl else '') + bullet + '  '
        rb.font.size=Pt(size); rb.font.color.rgb = (bcolor if lvl==0 else GOLD)
        rb.font.name=font; rb.font.bold=True
        rt = p.add_run(); rt.text = text
        rt.font.size=Pt(size - (1 if lvl else 0)); rt.font.color.rgb=color; rt.font.name=font
    return tb

def style_cell(cell, text, size=11, bold=False, color=TEXT_DARK, fill=None,
               align=PP_ALIGN.LEFT, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE):
    cell.vertical_anchor = anchor
    cell.margin_left = Pt(6); cell.margin_right = Pt(6)
    cell.margin_top = Pt(3); cell.margin_bottom = Pt(3)
    if fill is not None:
        cell.fill.solid(); cell.fill.fore_color.rgb = fill
    else:
        cell.fill.solid(); cell.fill.fore_color.rgb = WHITE
    tf = cell.text_frame; tf.word_wrap=True
    tf.margin_left=Pt(6); tf.margin_right=Pt(6)
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text; f = r.font
    f.size=Pt(size); f.bold=bold; f.color.rgb=color; f.name=font

def make_table(slide, x, y, w, h, rows, cols, data, col_widths=None,
               header_fill=GREEN, header_color=WHITE, body_size=11,
               row_height=None, header_size=11.5):
    gtbl = slide.shapes.add_table(rows, cols, _I(x), _I(y), _I(w), _I(h))
    tbl = gtbl.table
    # remove default style banding by setting first_row etc off via style? keep default but style manually
    if col_widths:
        total = sum(col_widths)
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = _I(w * cw / total)
    if row_height:
        for r in range(rows):
            tbl.rows[r].height = _I(row_height)
    for r in range(rows):
        for c in range(cols):
            cell = tbl.cell(r, c)
            val = data[r][c]
            if isinstance(val, tuple):
                txt, opts = val
            else:
                txt, opts = val, {}
            if r == 0:
                style_cell(cell, txt, size=opts.get('size', header_size), bold=True,
                           color=header_color, fill=header_fill,
                           align=opts.get('align', PP_ALIGN.LEFT),
                           anchor=MSO_ANCHOR.MIDDLE)
            else:
                style_cell(cell, txt, size=opts.get('size', body_size),
                           bold=opts.get('bold', False),
                           color=opts.get('color', TEXT_DARK),
                           fill=opts.get('fill', WHITE),
                           align=opts.get('align', PP_ALIGN.LEFT),
                           anchor=opts.get('anchor', MSO_ANCHOR.MIDDLE))
    return tbl

# ============================================================================
# BUILD SLIDES
# ============================================================================
slides = []

# ---- SLIDE 1 : COVER -------------------------------------------------------
s = new_slide(); slides.append(s)
bg(s, GREEN)
# faint abacus motif on right
add_abacus(s, 9.2, 0.9, 3.4, 5.6, GREEN_DK, GOLD, LIGHT_GREEN)
# thin gold inner frame
add_rect(s, 0.45, 0.45, 12.43, 6.6, fill=None, line=GOLD, line_w=1.0,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE)
# kicker
add_text(s, 0.95, 1.15, 10.0, 0.4, "OAK INTERNATIONAL SCHOOL", size=15,
         color=GOLD, bold=True, font=BODY_FONT, spacing=5)
add_rect(s, 0.97, 1.62, 1.7, 0.045, fill=GOLD)
# title
add_text(s, 0.9, 1.95, 8.6, 1.9, "ABACUS\nPROGRAMME", size=58, color=WHITE,
         bold=True, font=HEAD_FONT, line_spacing=0.98)
add_text(s, 0.95, 3.75, 8.4, 0.9,
         "First Term Implementation, Monitoring & Evaluation Report",
         size=20, color=LIGHT_GREEN, font=HEAD_FONT, line_spacing=1.05)
# subtitle
add_text(s, 0.97, 4.7, 8.2, 0.8,
         "Student Progress · Teacher Implementation · Challenges · Strategic Priorities for Term Two",
         size=12.5, color=GOLD_SOFT, italic=True, font=BODY_FONT, line_spacing=1.1)
# prepared by editable
add_text(s, 0.97, 5.75, 8.2, 0.4, "Prepared by:  [Abacus Programme Coordinator]",
         size=12.5, color=WHITE, font=BODY_FONT)
add_text(s, 0.97, 6.12, 8.2, 0.4, "Date:  [Insert presentation date]",
         size=12.5, color=WHITE, font=BODY_FONT)
add_text(s, 0.97, 6.62, 8.2, 0.4, "Confidential — Internal Management Report",
         size=9.5, color=LIGHT_GREEN, font=BODY_FONT, italic=True)

# ---- SLIDE 2 : EXECUTIVE OVERVIEW -----------------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Executive Overview", "First-Term Programme Snapshot", 2, 20,
               "A factual, qualitative assessment of Abacus implementation across all school levels.")
# intro paragraph
add_text(s, ML, 2.15, CW, 0.9,
         "The first term established the Abacus Mathematics Programme across Early Years, Primary and "
         "Secondary. This report evaluates what is genuinely happening in classrooms — separating the "
         "availability of books and training from effective, consistent implementation and student learning.",
         size=13, color=TEXT_DARK, line_spacing=1.18)
# three KPI cards
cards = [
    ("EARLY YEARS  ·  KG & CI", "Foundational skills developing",
     "Counting, bead recognition, manipulation and basic addition are taking root. Mental calculation remains nascent.",
     ACCENT_GREEN),
    ("PRIMARY  ·  CM1 / CM2", "Clear implementation divide",
     "English-speaking classes show good integration; French-speaking classes show very limited use — despite prior training.",
     AMBER),
    ("SECONDARY", "Operational & integrated",
     "Students use Abacus for the four operations; teachers integrate it into maths. Timetable constraints limit depth.",
     GREEN_MID),
]
cx = ML; cw = (CW-0.6)/3; cy=3.25; ch=2.55
for i,(k,t,b,col) in enumerate(cards):
    x = cx + i*(cw+0.3)
    card(s, x, cy, cw, ch)
    add_rect(s, x, cy, cw, 0.10, fill=col)
    add_text(s, x+0.22, cy+0.22, cw-0.44, 0.3, k, size=10.5, color=col,
             bold=True, font=BODY_FONT, spacing=1.5)
    add_text(s, x+0.22, cy+0.58, cw-0.44, 0.7, t, size=16, color=GREEN,
             bold=True, font=HEAD_FONT, line_spacing=1.0)
    add_text(s, x+0.22, cy+1.32, cw-0.44, 1.0, b, size=11.5, color=TEXT_DARK,
             line_spacing=1.14)
# bottom verdict strip
add_rect(s, ML, 6.05, CW, 0.7, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 6.05, CW-0.5, 0.7,
         "Overall verdict:  Encouraging foundations, but limited practice frequency and uneven teacher "
         "implementation must be addressed in Term Two.",
         size=12.5, color=WHITE, bold=True, font=BODY_FONT,
         anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)

# ---- SLIDE 3 : OBJECTIVES & EVALUATION FRAMEWORK --------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Scope & Method", "Programme Objectives & Evaluation Framework", 3, 20,
               "Five dimensions were assessed using classroom observation, teacher review and student progress evidence.")
dims = [
    ("1", "Student Learning", "Acquisition and development of Abacus skills across levels.", ACCENT_GREEN),
    ("2", "Teacher Practice", "Understanding of methodology and classroom implementation.", GREEN_MID),
    ("3", "Curriculum Integration", "Embedding Abacus within regular mathematics lessons.", GOLD),
    ("4", "Operations & Organisation", "Scheduling, frequency and structural constraints.", AMBER),
    ("5", "Strategy & Priorities", "Recommendations and measurable Term-Two actions.", GREEN),
]
# 5 cards across top
cw = (CW-0.8)/5; cy=2.35; ch=2.5
for i,(n,t,b,col) in enumerate(dims):
    x = ML + i*(cw+0.2)
    card(s, x, cy, cw, ch)
    icon_circle(s, x+cw/2-0.32, cy+0.25, 0.64, col, n, WHITE, 20)
    add_text(s, x+0.12, cy+1.05, cw-0.24, 0.7, t, size=13.5, color=GREEN,
             bold=True, font=HEAD_FONT, align=PP_ALIGN.CENTER, line_spacing=1.0)
    add_text(s, x+0.14, cy+1.72, cw-0.28, 0.7, b, size=10.5, color=TEXT_DARK,
             align=PP_ALIGN.CENTER, line_spacing=1.1)
# critical distinction band
add_rect(s, ML, 5.2, CW, 1.45, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.45, fill=GOLD)
add_text(s, ML+0.34, 5.34, CW-0.7, 0.4, "A KEY DISTINCTION", size=11, color=GOLD,
         bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.66, CW-0.7, 0.9,
         "Having Abacus books or having attended training does NOT automatically demonstrate effective "
         "programme implementation. This evaluation distinguishes availability, training, actual classroom "
         "practice, and student learning outcomes — and reports on what is genuinely observed.",
         size=12.5, color=TEXT_DARK, line_spacing=1.16)

# ---- SLIDE 4 : DIVIDER — STUDENT PROGRESS ---------------------------------
s = new_slide(); slides.append(s)
divider(s, "1", "Programme Implementation\n& Student Progress",
        "From Early Years foundations to Primary and Secondary classroom practice.")

# ---- SLIDE 5 : KG & CI STUDENT PROGRESS -----------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Early Years", "KG & CI — Foundational Progress", 5, 20,
               "Students are acquiring practical Abacus skills; mental calculation needs further development.")
# two columns KG / CI
def early_card(x, label, skills, note):
    cw=5.7; cy=2.35; ch=3.55
    card(s, x, cy, cw, ch)
    add_rect(s, x, cy, cw, 0.62, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x+0.25, cy, cw-0.5, 0.62, label, size=17, color=WHITE, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, x+0.25, cy+0.78, cw-0.5, 0.4, "Students can now:", size=12,
             color=GOLD, bold=True, font=BODY_FONT)
    bullet_list(s, x+0.25, cy+1.18, cw-0.5, 1.7, skills, size=12.5, gap=6)
    add_rect(s, x+0.25, cy+2.95, cw-0.5, 0.5, fill=AMBER_BG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x+0.4, cy+2.95, cw-0.8, 0.5, note, size=10.8, color=AMBER, bold=True,
             font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

kg_skills = ["Count using the Abacus", "Identify and recognise the beads",
             "Manipulate the beads correctly", "Perform basic additions"]
ci_skills = ["Count confidently", "Identify the beads",
             "Manipulate the Abacus", "Perform basic additions"]
early_card(ML, "KG Classes", kg_skills,
           "Priority: consolidate practical skills and progressively introduce mental Abacus.")
early_card(ML+5.85, "CI Classes", ci_skills,
           "Similar trajectory — progressively familiar; mental calculation still developing.")
# bottom key message
add_rect(s, ML, 6.15, CW, 0.62, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 6.15, CW-0.5, 0.62,
         "KEY MESSAGE:  Foundational practical skills are developing, but students need more structured "
         "practice and progression towards mental calculation.",
         size=12, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)

# ---- SLIDE 6 : CM1/CM2 ENGLISH --------------------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Primary School — English-Speaking", "CM1 & CM2 English: Positive Implementation", 6, 20,
               "These classes demonstrate practices that can serve as examples for other teachers.")
def en_card(x, label, body):
    cw=5.7; cy=2.4; ch=2.5
    card(s, x, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
    add_rect(s, x, cy, 0.12, ch, fill=ACCENT_GREEN)
    check_icon(s, x+0.28, cy+0.28, 0.42, ACCENT_GREEN)
    add_text(s, x+0.85, cy+0.24, cw-1.0, 0.5, label, size=17, color=GREEN,
             bold=True, font=HEAD_FONT)
    add_text(s, x+0.3, cy+0.95, cw-0.6, 1.4, body, size=12.5, color=TEXT_DARK,
             line_spacing=1.2)
en_card(ML, "CM1 English",
        "The teacher makes good use of the Abacus programme and integrates it into classroom activities. "
        "Students participate actively and are regularly exposed to Abacus learning.")
en_card(ML+5.85, "CM2 English",
        "The teacher also demonstrates good programme implementation. The programme is actively used and "
        "students are involved in the learning process.")
# exemplar strip
add_rect(s, ML, 5.2, CW, 1.3, fill=CARD_WHITE, line=LINE_SOFT, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.3, fill=GOLD)
add_text(s, ML+0.34, 5.34, CW-0.7, 0.35, "WHY THIS MATTERS", size=11, color=GOLD,
         bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.66, CW-0.7, 0.8,
         "English-speaking CM1 and CM2 show what effective integration looks like in practice. Their "
         "approach — frequent, purposeful use within ordinary lessons — should be documented and shared "
         "with teachers who are not yet implementing the programme consistently.",
         size=12.5, color=TEXT_DARK, line_spacing=1.15)

# ---- SLIDE 7 : CM1/CM2 FRENCH ---------------------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Primary School — French-Speaking", "CM1 & CM2 French: A Significant Gap", 7, 20,
               "The programme is rarely used — a concern given that teachers have previously received training.")
def fr_card(x, label, body):
    cw=5.7; cy=2.4; ch=2.5
    card(s, x, cy, cw, ch, line=RED, shadow=True)
    add_rect(s, x, cy, 0.12, ch, fill=RED)
    cross_icon(s, x+0.28, cy+0.28, 0.42, RED)
    add_text(s, x+0.85, cy+0.24, cw-1.0, 0.5, label, size=17, color=RED,
             bold=True, font=HEAD_FONT)
    add_text(s, x+0.3, cy+0.95, cw-0.6, 1.4, body, size=12.5, color=TEXT_DARK,
             line_spacing=1.2)
fr_card(ML, "CM1 French",
        "The Abacus programme is rarely used. In practice, its implementation is almost non-existent, "
        "despite the availability of materials and prior training.")
fr_card(ML+5.85, "CM2 French",
        "The situation is similar. The teacher does not regularly use the programme. The gap raises "
        "questions about the transfer of training into actual classroom practice.")
add_rect(s, ML, 5.2, CW, 1.3, fill=RED_BG, line=RED, line_w=1.25, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.3, fill=RED)
add_text(s, ML+0.34, 5.34, CW-0.7, 0.35, "CRITICAL EVALUATION", size=11, color=RED,
         bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.66, CW-0.7, 0.8,
         "The issue is not simply the availability of books or materials. The fundamental problem is the "
         "effective integration of Abacus into everyday mathematics teaching — and the translation of "
         "previous training into routine classroom practice.",
         size=12.5, color=TEXT_DARK, line_spacing=1.15)

# ---- SLIDE 8 : COMPARATIVE PRIMARY ASSESSMENT -----------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Comparative Assessment", "Primary School — English vs French", 8, 20,
               "A clear, evidence-based contrast in how the programme is used across language streams.")
# EN good column
cw=5.85; cy=2.3; ch=3.0
card(s, ML, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
add_rect(s, ML, cy, cw, 0.6, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, cy, cw-0.5, 0.6, "English-Speaking  (CM1 / CM2)", size=15,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
status_pill(s, ML+0.25, cy+0.78, 2.2, 0.4, "GOOD IMPLEMENTATION", ACCENT_GREEN, WHITE, 10)
bullet_list(s, ML+0.25, cy+1.3, cw-0.5, 1.5, [
    "Programme actively used in lessons",
    "Integrated into classroom activities",
    "Students participate and are exposed regularly",
    "Practices worth replicating school-wide",
], size=12, bcolor=ACCENT_GREEN, gap=7)
# FR limited column
x2 = ML+6.0
card(s, x2, cy, cw, ch, line=RED, shadow=True)
add_rect(s, x2, cy, cw, 0.6, fill=RED, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2+0.25, cy, cw-0.5, 0.6, "French-Speaking  (CM1 / CM2)", size=15,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
status_pill(s, x2+0.25, cy+0.78, 2.7, 0.4, "VERY LIMITED IMPLEMENTATION", RED, WHITE, 10)
bullet_list(s, x2+0.25, cy+1.3, cw-0.5, 1.5, [
    "Programme rarely used in practice",
    "Implementation almost non-existent",
    "Prior training not translating to class",
    "Significant concern requiring follow-up",
], size=12, bcolor=RED, gap=7)
# vs divider badge
add_rect(s, ML+5.4, cy+1.1, 0.9, 0.9, fill=GOLD, shape=MSO_SHAPE.OVAL)
add_text(s, ML+5.4, cy+1.1, 0.9, 0.9, "VS", size=18, color=WHITE, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
# bottom note
add_rect(s, ML, 5.55, CW, 1.1, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, ML, 5.55, 0.12, 1.1, fill=GOLD)
add_text(s, ML+0.34, 5.68, CW-0.7, 0.35, "READING THIS COMPARISON", size=11, color=GOLD,
         bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.98, CW-0.7, 0.6,
         "No percentages are invented here. The contrast is qualitative and based on classroom observation: "
         "strong, consistent integration in one stream and a pronounced gap in the other. Not all teachers "
         "have failed — the task is to understand and close the gap.",
         size=12, color=TEXT_DARK, line_spacing=1.12)

# ---- SLIDE 9 : DIVIDER — TEACHER IMPLEMENTATION ---------------------------
s = new_slide(); slides.append(s)
divider(s, "2", "Teacher Implementation\n& Operational Challenges",
        "Individual accountability, practice frequency, and the secondary-school timetable.")

# ---- SLIDE 10 : TEACHER IMPLEMENTATION REGISTER ---------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Accountability", "Individual Teacher Implementation Register", 10, 20,
               "Editable monitoring table — identify support needs and establish clear individual accountability.")
# explanatory note
add_text(s, ML, 2.05, CW, 0.4,
         "Situations must not be treated as identical. Use this register to record each teacher's actual "
         "implementation status. Insert real names — none are invented here.",
         size=11.5, color=TEXT_MUTED, italic=True, line_spacing=1.1)
# table
data = [
    ["Teacher's Name", "Class", "Training Status", "Implementation Status", "Observations"],
    ["[Insert name]", "[Class]", "Trained", "Not implementing", "[Insert observations]"],
    ["[Insert name]", "[Class]", "Trained", "Understands but does not integrate Abacus into regular mathematics", "[Insert observations]"],
    ["[Insert name]", "[Class]", "Trained", "Inconsistent implementation", "[Insert observations]"],
    ["[Insert name]", "[Class]", "Trained", "Good implementation", "[Insert observations]"],
    ["[Insert name]", "[Class]", "[Trained / Not trained]", "[Insert status]", "[Insert observations]"],
    ["[Insert name]", "[Class]", "[Trained / Not trained]", "[Insert status]", "[Insert observations]"],
    ["[Insert name]", "[Class]", "[Trained / Not trained]", "[Insert status]", "[Insert observations]"],
    ["[Insert name]", "[Class]", "[Trained / Not trained]", "[Insert status]", "[Insert observations]"],
]
# colour implementation status cells
impl_colors = {1:RED_BG, 2:AMBER_BG, 3:AMBER_BG, 4:ACCENT_GREEN and RGBColor(0xE3,0xF3,0xEA)}
rows=len(data); cols=5
tbl = make_table(s, ML, 2.5, CW, 3.9, rows, cols, data,
                 col_widths=[1.7, 1.1, 1.5, 4.2, 3.4],
                 row_height=0.42, body_size=10.5, header_size=11.5)
# apply fills to implementation-status column (index 3)
for r in range(1, rows):
    cell = tbl.cell(r, 3)
    key = r
    fillmap = {1:RED_BG,2:AMBER_BG,3:AMBER_BG,4:RGBColor(0xE3,0xF3,0xEA)}
    if key in fillmap:
        cell.fill.solid(); cell.fill.fore_color.rgb = fillmap[key]
        if key==4:
            for p in cell.text_frame.paragraphs:
                for rr in p.runs: rr.font.color.rgb = GREEN
        else:
            for p in cell.text_frame.paragraphs:
                for rr in p.runs: rr.font.color.rgb = (RED if key==1 else AMBER)
                rr.font.bold = True
# caption
add_text(s, ML, 6.5, CW, 0.4,
         "Categories reflect actual classroom practice, not assumptions. The four example rows model the "
         "range of observed situations; complete the remaining rows with verified data.",
         size=10, color=TEXT_MUTED, italic=True, line_spacing=1.05)

# ---- SLIDE 11 : WEEKLY FREQUENCY ------------------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Programme Limitation", "Weekly Frequency & Practice Limitations", 11, 20,
               "The programme is currently conducted only once a week — insufficient for its learning objectives.")
# left: big "1× per week" visual
card(s, ML, 2.35, 4.6, 3.6)
add_text(s, ML+0.3, 2.55, 4.0, 0.4, "CURRENT PRACTICE", size=11, color=AMBER,
         bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.3, 2.95, 4.0, 1.2, "1×", size=70, color=AMBER, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER)
add_text(s, ML+0.3, 4.05, 4.0, 0.5, "per week", size=20, color=GREEN, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER)
add_text(s, ML+0.3, 4.65, 4.0, 0.9,
         "A single weekly session does not provide enough exposure for continuous development and mastery.",
         size=12, color=TEXT_DARK, align=PP_ALIGN.CENTER, line_spacing=1.15)
# weekly strip showing 1 active day
days = ["Mon","Tue","Wed","Thu","Fri"]
dx = ML+0.3; dw=0.66; gap=0.12
for i,d in enumerate(days):
    x = dx + i*(dw+gap)
    active = (i==2)
    col = ACCENT_GREEN if active else LINE_SOFT
    add_rect(s, x, 5.4, dw, 0.5, fill=(ACCENT_GREEN if active else CARD_WHITE), line=col, line_w=1.0,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x, 5.4, dw, 0.5, d, size=10.5, color=(WHITE if active else TEXT_MUTED),
             bold=active, font=BODY_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, ML+0.3, 6.0, 4.0, 0.4, "Only one scheduled Abacus day each week.", size=10.5,
         color=TEXT_MUTED, italic=True)
# right: why it matters + recommendations
rx = ML+5.0; rw=CW-5.0
add_text(s, rx, 2.35, rw, 0.4, "WHY FREQUENCY MATTERS", size=12, color=GREEN,
         bold=True, font=BODY_FONT, spacing=1.5)
bullet_list(s, rx, 2.78, rw, 1.5, [
    "Students need regular practice and repetition",
    "Skills require frequent opportunities to consolidate",
    "One session cannot ensure continuous development",
    "Mastery depends on spaced, consistent exposure",
], size=12.5, bcolor=AMBER, gap=7)
add_rect(s, rx, 4.45, rw, 1.5, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, rx, 4.45, 0.12, 1.5, fill=GOLD)
add_text(s, rx+0.32, 4.58, rw-0.6, 0.35, "RECOMMENDATIONS", size=11, color=GOLD,
         bold=True, font=BODY_FONT, spacing=2)
bullet_list(s, rx+0.32, 4.95, rw-0.6, 1.0, [
    "Increase the frequency of Abacus practice",
    "Integrate techniques into ordinary maths lessons",
    "Use Abacus as a complementary methodology",
    "Ensure regular — not isolated — practice",
], size=11, bcolor=GOLD, gap=5)

# ---- SLIDE 12 : SECONDARY IMPLEMENTATION ----------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Secondary School", "Secondary Implementation & Progress", 12, 20,
               "The programme is operational; students use Abacus for the four operations and teachers integrate it.")
# left status card
card(s, ML, 2.35, 4.6, 3.7, line=GREEN_MID)
add_rect(s, ML, 2.35, 4.6, 0.6, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.35, 4.1, 0.6, "Current Status: Operational", size=15, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE)
check_icon(s, ML+0.3, 3.15, 0.4, ACCENT_GREEN)
add_text(s, ML+0.8, 3.12, 3.6, 0.5, "Programme actively running", size=12.5,
         color=TEXT_DARK, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, ML+0.3, 3.75, 4.0, 0.4, "Advanced operations in use:", size=12, color=GOLD,
         bold=True, font=BODY_FONT)
bullet_list(s, ML+0.3, 4.15, 4.0, 1.6, [
    "Large-number addition", "Subtraction", "Multiplication", "Division",
], size=12.5, bcolor=ACCENT_GREEN, gap=6)
# right observations
rx = ML+5.0; rw=CW-5.0
add_text(s, rx, 2.35, rw, 0.4, "OBSERVATIONS", size=12, color=GREEN, bold=True,
         font=BODY_FONT, spacing=1.5)
bullet_list(s, rx, 2.78, rw, 1.6, [
    "Students actively use Abacus techniques",
    "Teachers integrate them into regular mathematics",
    "This represents positive, measurable progress",
    "Implementation is not yet optimal — see timetable challenge",
], size=12.5, bcolor=ACCENT_GREEN, gap=8)
add_rect(s, rx, 4.7, rw, 1.3, fill=CARD_WHITE, line=LINE_SOFT, shadow=True)
add_rect(s, rx, 4.7, 0.12, 1.3, fill=GOLD)
add_text(s, rx+0.32, 4.82, rw-0.6, 0.35, "BALANCED VIEW", size=11, color=GOLD,
         bold=True, font=BODY_FONT, spacing=2)
add_text(s, rx+0.32, 5.12, rw-0.6, 0.85,
         "Secondary implementation should not be portrayed as unsuccessful. Its achievements are real; the "
         "remaining limitation is organisational, not a lack of commitment.",
         size=12, color=TEXT_DARK, line_spacing=1.15)

# ---- SLIDE 13 : SECONDARY TIMETABLE CHALLENGE -----------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Organisational Constraint", "Secondary Timetable Challenge", 13, 20,
               "One teaching period is allocated to three classes on the same day — limiting attention and practice.")
# diagram: 1 period -> 3 classes
px = ML+0.2; py = 2.7
add_rect(s, px, py, 2.5, 1.0, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_text(s, px, py, 2.5, 1.0, "1 Allocated\nAbacus Period", size=14, color=WHITE,
         bold=True, font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
# arrow
add_rect(s, px+2.5, py+0.42, 0.7, 0.16, fill=GOLD)
# three class boxes
classes = ["Class A", "Class B", "Class C"]
bx = px+3.4; bw=2.5; bh=0.85; by0=py-0.15
for i,c in enumerate(classes):
    by = by0 + i*1.05
    add_rect(s, bx, by, bw, bh, fill=CARD_WHITE, line=AMBER, line_w=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, bx, by, bw, bh, c, size=14, color=AMBER, bold=True, font=HEAD_FONT,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    # connector from period
    add_rect(s, px+3.2, by+bh/2-0.02, 0.2, 0.04, fill=GOLD)
# right explanatory
rx = bx+bw+0.5; rw = 13.333-MR-rx
add_text(s, rx, 2.5, rw, 0.4, "WHY THIS IS A PROBLEM", size=12, color=AMBER, bold=True,
         font=BODY_FONT, spacing=1.5)
bullet_list(s, rx, 2.92, rw, 2.0, [
    "Insufficient attention to each class",
    "Limited meaningful practice time",
    "Difficulty supporting students individually",
    "Hard to maintain effective sessions",
    "Slow progression through the programme",
], size=12, bcolor=AMBER, gap=7)
# recommendations strip
add_rect(s, ML, 5.55, CW, 1.1, fill=CARD_WHITE, line=GREEN_MID, line_w=1.25, shadow=True)
add_rect(s, ML, 5.55, 0.12, 1.1, fill=GREEN_MID)
add_text(s, ML+0.34, 5.67, CW-0.7, 0.35, "RECOMMENDATIONS FOR SECONDARY", size=11, color=GREEN_MID,
         bold=True, font=BODY_FONT, spacing=2)
add_text(s, ML+0.34, 5.97, CW-0.7, 0.65,
         "Review period allocation · provide more dedicated time per class · improve session organisation · "
         "continue integrating techniques · monitor progress in the four operations.",
         size=12, color=TEXT_DARK, line_spacing=1.15)

# ---- SLIDE 14 : KEY CHALLENGES --------------------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Synthesis", "Key Implementation Challenges", 14, 20,
               "Eight challenges, organised into three categories for clearer management action.")
cats = [
    ("PEDAGOGICAL", GREEN, [
        "Mental calculation still under development in KG and CI",
        "Insufficient integration into regular mathematics lessons",
    ]),
    ("TEACHER IMPLEMENTATION", AMBER, [
        "Inconsistent teacher engagement",
        "Limited use in French-speaking CM1 and CM2",
        "Training not consistently translated into practice",
    ]),
    ("ORGANISATIONAL", GOLD, [
        "Only one weekly Abacus session",
        "Secondary timetable constrains three classes",
        "Need for systematic monitoring & accountability",
    ]),
]
cw=(CW-0.8)/3; cy=2.35; ch=3.7
for i,(t,col,items) in enumerate(cats):
    x=ML+i*(cw+0.4)
    card(s, x, cy, cw, ch, line=col, shadow=True)
    add_rect(s, x, cy, cw, 0.62, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x+0.22, cy, cw-0.44, 0.62, t, size=13.5, color=WHITE, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, spacing=1)
    bullet_list(s, x+0.25, cy+0.85, cw-0.5, ch-1.0, items, size=12, bcolor=col, gap=10)
add_text(s, ML, 6.2, CW, 0.4,
         "These challenges are interconnected: organisational limits and teacher practice both shape what "
         "students ultimately learn.", size=11, color=TEXT_MUTED, italic=True)

# ---- SLIDE 15 : PROPOSAL — REPORT CARD ASSESSMENT -------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Strategic Proposal", "Abacus Assessment on Report Cards", 15, 20,
               "A proposal requiring management approval — give Abacus formal academic weight from Term Two.")
# proposal banner
add_rect(s, ML, 2.1, CW, 0.75, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML+0.25, 2.1, CW-0.5, 0.75,
         "PROPOSAL:  Formally assess Abacus and include it on students' academic report cards, starting Term Two.",
         size=13, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)
# two benefit columns
def benefit_col(x, title, items, col):
    cw=5.85; cy=3.05; ch=1.95
    card(s, x, cy, cw, ch, line=col, shadow=True)
    add_rect(s, x, cy, 0.12, ch, fill=col)
    add_text(s, x+0.3, cy+0.18, cw-0.5, 0.4, title, size=14, color=GREEN, bold=True,
             font=HEAD_FONT)
    bullet_list(s, x+0.3, cy+0.65, cw-0.55, 1.2, items, size=11.5, bcolor=col, gap=5)
benefit_col(ML, "Benefits for Students", [
    "Greater commitment to Abacus learning",
    "Increased participation and regular practice",
    "Recognition of progress · stronger motivation",
], ACCENT_GREEN)
benefit_col(ML+6.0, "Benefits for Teachers", [
    "Greater responsibility for implementation",
    "More consistent classroom use",
    "Stronger integration · greater accountability",
], GREEN_MID)
# assessment criteria strip
add_rect(s, ML, 5.2, CW, 1.45, fill=CARD_WHITE, line=GOLD, line_w=1.25, shadow=True)
add_rect(s, ML, 5.2, 0.12, 1.45, fill=GOLD)
add_text(s, ML+0.34, 5.32, CW-0.7, 0.35, "PROPOSED ASSESSMENT CRITERIA  (adapted per level)", size=11,
         color=GOLD, bold=True, font=BODY_FONT, spacing=1.5)
add_text(s, ML+0.34, 5.64, CW-0.7, 0.95,
         "Understanding of Abacus principles · bead identification & manipulation · accuracy in calculations · "
         "speed and fluency · development of mental Abacus (by level) · participation and regular practice. "
         "Criteria must reflect skills actually taught — not identical across KG, CI, Primary and Secondary.",
         size=11.5, color=TEXT_DARK, line_spacing=1.14)

# ---- SLIDE 16 : DIVIDER — STRATEGY & ROADMAP ------------------------------
s = new_slide(); slides.append(s)
divider(s, "3", "Strategy &\nTerm-Two Roadmap",
        "From accountability to assessment — a measurable plan for stronger implementation.")

# ---- SLIDE 17 : STRATEGIC RECOMMENDATIONS ---------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Action Plan", "Strategic Recommendations for Term Two", 17, 20,
               "A structured plan linking each priority to an action and an expected outcome.")
data = [
    ["Strategic Priority", "Recommended Action", "Expected Outcome"],
    ["Teacher development", "Organise targeted refresher training", "Improved teacher competence"],
    ["Teacher accountability", "Identify & monitor individual implementation", "Greater responsibility"],
    ["Classroom integration", "Incorporate Abacus into ordinary maths lessons", "Better programme integration"],
    ["Practice frequency", "Increase opportunities for regular practice", "Improved student mastery"],
    ["Formal assessment", "Introduce Abacus on report cards", "Greater commitment"],
    ["Early Years progression", "Develop mental Abacus gradually", "Stronger calculation skills"],
    ["Secondary timetable", "Review period allocation", "More effective teaching time"],
    ["Monitoring", "Conduct regular classroom observations", "Consistent implementation"],
]
rows=len(data); cols=3
make_table(s, ML, 2.1, CW, 3.62, rows, cols, data,
           col_widths=[2.6, 5.6, 3.5], row_height=0.40, body_size=10.6, header_size=11.5)
# detail blocks: Teacher Development & Monitoring
dy=5.85; dh=1.12; dw=(CW-0.4)/2
# Teacher Development
card(s, ML, dy, dw, dh, line=ACCENT_GREEN, shadow=True)
add_rect(s, ML, dy, 0.12, dh, fill=ACCENT_GREEN)
add_text(s, ML+0.3, dy+0.1, dw-0.5, 0.35, "TEACHER DEVELOPMENT", size=11.5,
         color=GREEN, bold=True, font=BODY_FONT, spacing=1.5)
bullet_list(s, ML+0.3, dy+0.46, dw-0.55, 0.6, [
    "Targeted refresher training for trained-but-inactive teachers",
    "Cover principles, demos, classroom use, integration, strategies",
    "Encourage strong teachers to share practice",
], size=9.8, bcolor=ACCENT_GREEN, gap=3)
# Monitoring
x2=ML+dw+0.4
card(s, x2, dy, dw, dh, line=GOLD, shadow=True)
add_rect(s, x2, dy, 0.12, dh, fill=GOLD)
add_text(s, x2+0.3, dy+0.1, dw-0.5, 0.35, "MONITORING", size=11.5,
         color=GREEN, bold=True, font=BODY_FONT, spacing=1.5)
bullet_list(s, x2+0.3, dy+0.46, dw-0.55, 0.6, [
    "Introduce regular classroom observations",
    "Track frequency, participation, quality, engagement",
    "Monitor integration into maths & student progression",
], size=9.8, bcolor=GOLD, gap=3)

# ---- SLIDE 18 : TERM TWO PRIORITY ROADMAP ---------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Roadmap", "Term Two Priority Roadmap", 18, 20,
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
# 4 + 3 grid
cw=(CW-0.9)/4; ch=2.1
positions = [(ML+i*(cw+0.3), 2.4) for i in range(4)] + \
            [(ML+0.9+i*(cw+0.3), 2.4+ch+0.35) for i in range(3)]
for i,(n,t,b) in enumerate(prios):
    x,y = positions[i]
    card(s, x, y, cw, ch, shadow=True)
    # number circle
    icon_circle(s, x+0.22, y+0.22, 0.6, GREEN, n, WHITE, 20)
    add_text(s, x+0.95, y+0.2, cw-1.1, 0.65, t, size=13.5, color=GREEN, bold=True,
             font=HEAD_FONT, line_spacing=0.95)
    add_rect(s, x+0.22, y+0.95, cw-0.44, 0.02, fill=GOLD_SOFT)
    add_text(s, x+0.22, y+1.05, cw-0.44, 0.95, b, size=10.8, color=TEXT_DARK,
             line_spacing=1.12)

# ---- SLIDE 19 : SCHOOL-WIDE DASHBOARD -------------------------------------
s = new_slide(); slides.append(s)
bg(s, NEUTRAL)
content_header(s, "Executive Dashboard", "School-Wide Implementation Summary", 19, 20,
               "A level-by-level qualitative view — implementation status and the main priority for each.")
data = [
    ["Educational Level", "Current Situation", "Status", "Main Priority"],
    ["KG", "Encouraging foundational progress", ("Encouraging", {'fill':RGBColor(0xE3,0xF3,0xEA),'color':GREEN,'bold':True}), "Develop mental calculation"],
    ["CI", "Encouraging foundational progress", ("Encouraging", {'fill':RGBColor(0xE3,0xF3,0xEA),'color':GREEN,'bold':True}), "Develop mental calculation"],
    ["CM1 English", "Good implementation", ("Good", {'fill':ACCENT_GREEN,'color':WHITE,'bold':True}), "Consolidate progress"],
    ["CM2 English", "Good implementation", ("Good", {'fill':ACCENT_GREEN,'color':WHITE,'bold':True}), "Consolidate progress"],
    ["CM1 French", "Very limited implementation", ("Limited", {'fill':RED_BG,'color':RED,'bold':True}), "Improve teacher engagement"],
    ["CM2 French", "Very limited implementation", ("Limited", {'fill':RED_BG,'color':RED,'bold':True}), "Improve teacher engagement"],
    ["Secondary", "Operational & integrated into mathematics", ("Operational", {'fill':GREEN_MID,'color':WHITE,'bold':True}), "Improve teaching time & timetable"],
]
rows=len(data); cols=4
make_table(s, ML, 2.2, CW, 4.2, rows, cols, data,
           col_widths=[2.4, 5.2, 1.9, 2.8], row_height=0.5, body_size=11, header_size=11.5)
add_text(s, ML, 6.55, CW, 0.4,
         "Indicators are qualitative implementation statuses — no statistical scores are invented. Each level "
         "carries a distinct, appropriate priority.",
         size=10.5, color=TEXT_MUTED, italic=True, line_spacing=1.05)

# ---- SLIDE 20 : EXECUTIVE CONCLUSION --------------------------------------
s = new_slide(); slides.append(s)
bg(s, GREEN)
add_rect(s, ML, 0.7, 0.10, 0.9, fill=GOLD)
add_text(s, ML+0.28, 0.62, CW, 0.3, "EXECUTIVE CONCLUSION", size=12, color=GOLD,
         bold=True, font=BODY_FONT, spacing=3)
add_text(s, ML+0.26, 0.95, CW, 0.8, "A Stronger Implementation Phase for Term Two", size=30,
         color=WHITE, bold=True, font=HEAD_FONT)
add_text(s, ML+0.28, 1.85, CW-0.5, 2.4,
         "The first term demonstrated encouraging progress. KG and CI are acquiring foundational skills; "
         "English-speaking Primary classes model effective integration, while French-speaking classes need "
         "urgent improvement. Secondary is operational, with advanced operations in use. Overall effectiveness, "
         "however, is limited by inconsistent teacher implementation, insufficient practice, and organisational "
         "constraints. Term Two must mark a stronger phase — built on accountability, refresher training, "
         "curriculum integration, increased practice, formal assessment and improved monitoring.",
         size=13, color=LIGHT_GREEN, line_spacing=1.22)
# highlighted final message
add_rect(s, ML, 4.5, CW, 1.25, fill=GREEN_DK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_rect(s, ML, 4.5, 0.14, 1.25, fill=GOLD)
add_text(s, ML+0.4, 4.62, 0.9, 1.0, "“", size=64, color=GOLD, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.TOP)
add_text(s, ML+1.3, 4.66, CW-1.7, 1.1,
         "Abacus must move beyond a once-a-week activity and become an integral part of mathematics "
         "learning at Oak International School.",
         size=16, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
add_text(s, ML+0.28, 6.0, CW-0.5, 0.7,
         "The success of the programme depends on the combined commitment of teachers, students and school "
         "management.", size=12.5, color=GOLD_SOFT, italic=True, font=BODY_FONT, line_spacing=1.15)
footer(s, 20, 20, dark=True)

# ----------------------------------------------------------------------------
# SAVE
# ----------------------------------------------------------------------------
out = "/home/user/Abacus-texbook/Oak_Abacus_FirstTerm_Report.pptx"
prs.save(out)
print("Saved:", out, "slides:", len(prs.slides._sldIdLst))
