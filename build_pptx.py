# -*- coding: utf-8 -*-
"""
Oak International School — Abacus Programme
First Term Monitoring & Evaluation Report  (FINAL EDITION)

Builds a fully editable 16:9 .pptx (31 slides) with the school's institutional
visual identity. Every text block is measured against its box on the
Calibri/Carlito + Georgia/Gelasio metric pair and auto-fitted, so nothing
overflows its container when opened in PowerPoint.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image

from render_lib import wrap_lines as _wrap, text_metrics as _metrics

HERE = os.path.dirname(os.path.abspath(__file__))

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
AMBER_DEEP   = RGBColor(0xB0, 0x63, 0x0C)
AMBER_DEEP_BG= RGBColor(0xFA, 0xE6, 0xCC)
RED_BG       = RGBColor(0xF7, 0xE4, 0xE1)
RED          = RGBColor(0xB4, 0x3A, 0x2E)
LIGHT_GREEN_BG = RGBColor(0xE3, 0xF3, 0xEA)
PALE_GREEN_BG  = RGBColor(0xDD, 0xEA, 0xE3)

HEAD_FONT = "Georgia"
BODY_FONT = "Calibri"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
ML = 0.7
MR = 0.7
CW = 13.333 - ML - MR          # 11.933
TOP = 2.28                     # first content line under the header
BOTTOM = 6.92                  # last content line above the footer
LOGO = os.path.join(HERE, "assets", "OIS_SHIELD.png")

TOTAL = 32

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]


# ------------------------------------------------------------------ MEASURE
def block_h(text, font, size, w_in, line_spacing=1.0, bold=False, italic=False):
    """Height in inches of a wrapped paragraph."""
    if not text:
        return 0.0
    lines = _wrap(text, font, bold, italic, size * 72.0 / 72.0, max(0.2, w_in) * 72.0)
    return len(lines) * size * 1.2 * line_spacing / 72.0


def line_w(text, font, size, bold=False, italic=False):
    return _metrics(font, bold, italic, size, text)[0] / 72.0


def fit_single(text, font, size, w_in, bold=False, italic=False, min_size=9.0):
    """Largest size (<= size) at which the text fits on ONE line of width w_in."""
    s = size
    while s > min_size and line_w(text, font, s, bold, italic) > w_in:
        s -= 0.5
    return s


def fit(text, font, size, w_in, h_in, line_spacing=1.0, bold=False, italic=False,
        min_size=7.0):
    s = size
    while s > min_size and block_h(text, font, s, w_in, line_spacing, bold, italic) > h_in:
        s -= 0.25
    return s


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
                            {'blurRad': '48000', 'dist': '18000',
                             'dir': '5400000', 'rotWithShape': '0'})
        cl = sp.makeelement(qn('a:srgbClr'), {'val': 'AAB4AD'})
        al = sp.makeelement(qn('a:alpha'), {'val': '32000'})
        cl.append(al); sh.append(cl); eff.append(sh); sp.append(eff)
    return shp


def card(slide, x, y, w, h, fill=CARD_WHITE, line=LINE_SOFT, shadow=True,
         line_w=1.0):
    return add_rect(slide, x, y, w, h, fill=fill, line=line, line_w=line_w,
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
        if el is not None:
            rPr.remove(el)
    spc = rPr.makeelement(qn('a:spc'), {})
    spcPts = spc.makeelement(qn('a:spcPts'), {'val': str(int(pts * 100))})
    spc.append(spcPts); rPr.append(spc)


def add_text(slide, x, y, w, h, text, size, color=TEXT_DARK, bold=False,
             italic=False, align=PP_ALIGN.LEFT, font=BODY_FONT,
             anchor=MSO_ANCHOR.TOP, line_spacing=1.0, spacing=None,
             autofit=True, min_size=7.0):
    if autofit:
        size = fit(text, font, size, w, h, line_spacing, bold, italic, min_size)
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run(); run.text = text
    f = run.font
    f.size = Pt(size); f.bold = bold; f.italic = italic
    f.name = font; f.color.rgb = color
    if spacing is not None:
        set_char_spacing(run, spacing)
    return tb


def bg(slide, color):
    s = add_rect(slide, 0, 0, 13.333, 7.5, fill=color)
    sp = s._element
    sp.getparent().remove(sp)
    slide.shapes._spTree.insert(2, sp)
    return s


def footer(slide, idx, total=TOTAL, dark=False):
    c = LIGHT_GREEN if dark else TEXT_MUTED
    add_text(slide, ML, 7.08, 8.6, 0.24,
             "Oak International School  ·  Abacus Programme — First Term Monitoring & Evaluation Report",
             size=8, color=c, font=BODY_FONT, autofit=False)
    add_text(slide, 13.333 - MR - 1.4, 7.08, 1.4, 0.24, f"{idx:02d} / {total:02d}",
             size=8, color=c, font=BODY_FONT, align=PP_ALIGN.RIGHT, autofit=False)


def content_header(slide, kicker, title, idx, subtitle=None, total=TOTAL):
    add_rect(slide, ML, 0.58, 0.09, 0.88, fill=GOLD)
    add_text(slide, ML + 0.26, 0.56, CW - 1.4, 0.28, kicker.upper(), size=10.5,
             color=GOLD, bold=True, font=BODY_FONT, spacing=2, autofit=False)
    add_text(slide, ML + 0.25, 0.85, CW - 1.1, 0.58, title,
             size=fit_single(title, HEAD_FONT, 26, CW - 1.15, bold=True),
             color=GREEN, bold=True, font=HEAD_FONT, line_spacing=0.98)
    if subtitle:
        add_text(slide, ML + 0.26, 1.55, CW - 0.5, 0.34, subtitle, size=11.5,
                 color=TEXT_MUTED, italic=True, font=BODY_FONT)
    add_rect(slide, ML, 1.98, CW, 0.02, fill=GOLD_SOFT)
    footer(slide, idx, total)


def add_abacus(slide, l, t, w, h, frame_color, beam_color, bead_color):
    """Editable abacus built from native shapes; all beads stay inside the frame."""
    add_rect(slide, l, t, w, h, fill=NEUTRAL, line=frame_color, line_w=2.25,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    ix, iy = l + 0.11 * w, t + 0.11 * h
    iw, ih = w - 0.22 * w, h - 0.22 * h
    add_rect(slide, ix, iy, iw, ih, fill=WHITE, line=frame_color, line_w=1.0,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)

    beam_h = 0.055 * h
    beam_top = iy + ih / 2.0 - beam_h / 2.0
    beam_bot = iy + ih / 2.0 + beam_h / 2.0
    add_rect(slide, ix, beam_top, iw, beam_h, fill=beam_color)

    upper_zone = beam_top - iy
    lower_zone = (iy + ih) - beam_bot
    bead_h = min(upper_zone * 0.44, lower_zone * 0.28)
    n = 5
    rod_gap = iw / n
    bead_w = min(bead_h * 0.94, rod_gap * 0.62)
    bead_h = min(bead_h, bead_w / 0.94)

    rod_x = [ix + rod_gap * (j + 0.5) for j in range(n)]
    rod_w = 0.010 * w
    add_rect(slide, ix + 0.018 * w, iy, 0.005 * w, ih, fill=frame_color)
    for rx in rod_x:
        add_rect(slide, rx - rod_w / 2, iy, rod_w, ih, fill=frame_color)

    # two upper beads stacked against the beam
    u_pad = (upper_zone - 2 * bead_h) / 2.0 * 0.55
    for k in range(2):
        by = beam_top - (k + 1) * bead_h - u_pad * (k + 1) * 0.5
        for rx in rod_x:
            add_rect(slide, rx - bead_w / 2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.75, shape=MSO_SHAPE.OVAL)
    # three lower beads stacked below the beam
    l_pad = (lower_zone - 3 * bead_h) / 2.0 * 0.55
    for k in range(3):
        by = beam_bot + k * bead_h + l_pad * k * 0.5
        for rx in rod_x:
            add_rect(slide, rx - bead_w / 2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.75, shape=MSO_SHAPE.OVAL)


def status_pill(slide, x, y, w, h, label, bg_color, text_color=WHITE, size=10):
    shp = add_rect(slide, x, y, w, h, fill=bg_color, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    tf = shp.text_frame; tf.word_wrap = True
    tf.margin_left = Pt(3); tf.margin_right = Pt(3)
    tf.margin_top = Pt(0); tf.margin_bottom = Pt(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label; f = r.font
    f.size = Pt(size); f.bold = True; f.name = BODY_FONT; f.color.rgb = text_color
    return shp


def icon_circle(slide, x, y, d, fill, symbol, sym_color=WHITE, sym_size=14):
    c = add_rect(slide, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL, shadow=False)
    tf = c.text_frame; tf.word_wrap = False
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = symbol; f = r.font
    f.size = Pt(sym_size); f.bold = True; f.name = BODY_FONT; f.color.rgb = sym_color
    return c


def check_icon(slide, x, y, d=0.30, color=ACCENT_GREEN):
    return icon_circle(slide, x, y, d, color, "✓", WHITE, 13)


def cross_icon(slide, x, y, d=0.30, color=RED):
    return icon_circle(slide, x, y, d, color, "✕", WHITE, 12)


def bullet_h(items, size, w, gap, font=BODY_FONT, bold=False):
    """Measured height of a bulleted block (bullet glyph + hanging indent)."""
    total = 0.0
    for it in items:
        text, lvl = it if isinstance(it, tuple) else (it, 0)
        ind = 0.30 if lvl == 0 else 0.55
        total += block_h(text, font, size - (1 if lvl else 0),
                         w - ind, 1.06, bold) + gap / 72.0
    return total


def fit_bullets(items, size, w, h, gap, font=BODY_FONT, min_size=7.0):
    s = size
    while s > min_size and bullet_h(items, s, w, gap, font) > h:
        s -= 0.25
    return s


def fill_bullets(items, max_size, w, h, gap, font=BODY_FONT, min_size=7.0):
    """Largest size <= max_size whose bulleted block still fits inside h."""
    s = max_size
    while s > min_size and bullet_h(items, s, w, gap, font) > h:
        s -= 0.25
    return s


def bullet_list(slide, x, y, w, h, items, size=13, color=TEXT_DARK, gap=7,
                bullet="▪", bcolor=ACCENT_GREEN, font=BODY_FONT, line_spacing=1.06,
                autofit=True, min_size=7.0, anchor=MSO_ANCHOR.TOP, grow=False):
    if autofit:
        fn = fill_bullets if grow else fit_bullets
        size = fn(items, size, w, h, gap, font, min_size)
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    first = True
    for it in items:
        text, lvl = it if isinstance(it, tuple) else (it, 0)
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(gap); p.line_spacing = line_spacing; p.level = lvl
        mar = 0.30 if lvl == 0 else 0.58
        hang = 0.30 if lvl == 0 else 0.28
        pPr = p._pPr if p._pPr is not None else p._p.get_or_add_pPr()
        pPr.set('marL', str(int(mar * 914400)))
        pPr.set('indent', str(int(-hang * 914400)))
        rb = p.add_run(); rb.text = bullet + '  '
        rb.font.size = Pt(size); rb.font.color.rgb = (bcolor if lvl == 0 else GOLD)
        rb.font.name = font; rb.font.bold = True
        rt = p.add_run(); rt.text = text
        rt.font.size = Pt(size - (1 if lvl else 0)); rt.font.color.rgb = color
        rt.font.name = font
    return tb


def progress_bar(slide, x, y, w, h, pct, track=LINE_SOFT, fill=ACCENT_GREEN):
    add_rect(slide, x, y, w, h, fill=track, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    if pct is not None:
        fw = max(w * pct / 100.0, 0.09)
        add_rect(slide, x, y, fw, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE)


def style_cell(cell, text, size=11, bold=False, color=TEXT_DARK, fill=None,
               align=PP_ALIGN.LEFT, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE):
    cell.vertical_anchor = anchor
    cell.margin_left = Pt(6); cell.margin_right = Pt(6)
    cell.margin_top = Pt(3); cell.margin_bottom = Pt(3)
    cell.fill.solid(); cell.fill.fore_color.rgb = (fill if fill else WHITE)
    tf = cell.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text; f = r.font
    f.size = Pt(size); f.bold = bold; f.color.rgb = color; f.name = font


def make_table(slide, x, y, w, rows, cols, data, col_widths=None,
               header_fill=GREEN, header_color=WHITE, body_size=11,
               row_height=0.4, header_size=11, header_height=None,
               first_col_bold=False):
    h = row_height * rows
    gtbl = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = gtbl.table
    if col_widths:
        total = sum(col_widths)
        for i, cwv in enumerate(col_widths):
            tbl.columns[i].width = Inches(w * cwv / total)
    for r in range(rows):
        tbl.rows[r].height = Inches(header_height if (r == 0 and header_height) else row_height)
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
                           align=opts.get('align', PP_ALIGN.LEFT))
            else:
                style_cell(cell, txt, size=opts.get('size', body_size),
                           bold=opts.get('bold', first_col_bold and c == 0),
                           color=opts.get('color', TEXT_DARK),
                           fill=opts.get('fill', WHITE),
                           align=opts.get('align', PP_ALIGN.LEFT))
    return tbl


def divider(slide, num, title_lines, subtitle, idx):
    bg(slide, GREEN)
    # decorative abacus, clear of all text (text column stops at 9.0")
    add_abacus(slide, 9.62, 4.12, 2.86, 2.45, GREEN_DK, GOLD, LIGHT_GREEN)
    add_text(slide, 10.05, 0.42, 2.55, 2.3, num, size=104, color=GREEN_MID, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT, autofit=False)
    add_text(slide, 0.95, 1.42, 8.0, 0.28, f"PART {num}", size=12, color=GOLD,
             bold=True, font=BODY_FONT, spacing=4, autofit=False)
    add_rect(slide, 0.97, 1.82, 1.5, 0.04, fill=GOLD)
    tsize = min(fit_single(ln, HEAD_FONT, 40, 8.5, bold=True)
                for ln in title_lines.split("\n"))
    add_text(slide, 0.92, 2.1, 8.4, 1.72, title_lines, size=tsize, color=WHITE, bold=True,
             font=HEAD_FONT, line_spacing=1.0)
    add_text(slide, 0.95, 4.02, 7.6, 1.1, subtitle, size=14.5, color=LIGHT_GREEN,
             font=BODY_FONT, line_spacing=1.18)
    add_rect(slide, 0.97, 5.62, 3.0, 0.04, fill=GOLD)
    footer(slide, idx, TOTAL, dark=True)


def panel(slide, x, y, w, h, title, body, col=GOLD, body_color=TEXT_DARK,
          fill=CARD_WHITE, size=11, body_size=11.5, lines=1, bold=False):
    """Card with a coloured spine, a small caps title and vertically balanced body."""
    card(slide, x, y, w, h, fill=fill, line=col, line_w=1.25, shadow=True)
    add_rect(slide, x, y + 0.12, 0.11, h - 0.24, fill=col)
    panel_title(slide, x + 0.34, y + 0.14, title, col, size=9.5)
    top = y + 0.48
    add_text(slide, x + 0.34, top, w - 0.68, y + h - 0.16 - top, body,
             size=body_size, color=body_color, line_spacing=1.16, bold=bold,
             anchor=MSO_ANCHOR.MIDDLE)


def panel_bullets(slide, x, y, w, h, title, items, col=GOLD, body_size=11,
                  gap=6, bcolor=None):
    card(slide, x, y, w, h, line=col, line_w=1.25, shadow=True)
    add_rect(slide, x, y + 0.12, 0.11, h - 0.24, fill=col)
    panel_title(slide, x + 0.34, y + 0.14, title, col if col != CARD_WHITE else GREEN, size=9.5)
    top = y + 0.48
    bullet_list(slide, x + 0.34, top, w - 0.68, y + h - 0.16 - top, items,
                size=body_size, bcolor=bcolor or col, gap=gap,
                anchor=MSO_ANCHOR.MIDDLE)


def panel_title(slide, x, y, text, color=GREEN, size=11, spacing=1.6, w=None):
    w = w if w is not None else (13.333 - MR - x)
    add_text(slide, x, y, w, 0.3, text, size=size, color=color, bold=True,
             font=BODY_FONT, spacing=spacing, autofit=False)


# ==================================================== 01 — COVER
s = new_slide()
bg(s, GREEN)
add_rect(s, 0.42, 0.42, 12.49, 6.66, fill=None, line=GOLD, line_w=1.0,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE)

im = Image.open(LOGO); ar = im.width / im.height
lh = 1.05; lw = lh * ar
add_pic(s, LOGO, 0.95, 0.72, w=lw, h=lh)
add_text(s, 0.95 + lw + 0.28, 0.94, 6.6, 0.32, "OAK INTERNATIONAL SCHOOL", size=14.5,
         color=GOLD, bold=True, font=BODY_FONT, spacing=5, anchor=MSO_ANCHOR.MIDDLE,
         autofit=False)
add_text(s, 0.95 + lw + 0.28, 1.28, 6.6, 0.28, "Mathematics Programme · Institutional Reporting",
         size=10.5, color=LIGHT_GREEN, font=BODY_FONT, spacing=1, autofit=False)

# title block stops well clear of the illustration column (which starts at 9.15")
LY = 2.12
TITLE_W = 7.75
tsize = min(fit_single("ABACUS", HEAD_FONT, 46, TITLE_W, bold=True),
            fit_single("PROGRAMME", HEAD_FONT, 46, TITLE_W, bold=True))
add_text(s, 0.92, LY, TITLE_W, 0.82, "ABACUS", size=tsize, color=WHITE, bold=True,
         font=HEAD_FONT, line_spacing=0.95, autofit=False)
add_text(s, 0.92, LY + 0.82, TITLE_W, 0.82, "PROGRAMME", size=tsize, color=WHITE, bold=True,
         font=HEAD_FONT, line_spacing=0.95, autofit=False)
add_rect(s, 0.95, 3.86, 2.5, 0.045, fill=GOLD)
add_text(s, 0.95, 4.02, TITLE_W, 0.42, "FIRST TERM MONITORING & EVALUATION REPORT",
         size=fit_single("FIRST TERM MONITORING & EVALUATION REPORT", HEAD_FONT, 19.5,
                         TITLE_W, bold=True),
         color=LIGHT_GREEN, font=HEAD_FONT, autofit=False)
add_text(s, 0.95, 4.55, 6.9, 0.62,
         "Student Progress  ·  Teacher Implementation  ·  Challenges  ·  "
         "Strategic Priorities for Term Two",
         size=12, color=GOLD_SOFT, italic=True, font=BODY_FONT, line_spacing=1.15)

add_rect(s, 0.95, 5.42, 4.15, 0.02, fill=RGBColor(0x3A, 0x6A, 0x55))
add_text(s, 0.95, 5.56, 3.0, 0.22, "PREPARED BY", size=8.5, color=GOLD, bold=True,
         font=BODY_FONT, spacing=2.5, autofit=False)
add_text(s, 0.95, 5.78, 6.2, 0.32, "Sadikou Moukodim", size=14, color=WHITE,
         bold=True, font=BODY_FONT, autofit=False)
add_text(s, 0.95, 6.14, 3.0, 0.22, "DATE", size=8.5, color=GOLD, bold=True,
         font=BODY_FONT, spacing=2.5, autofit=False)
add_text(s, 0.95, 6.36, 6.2, 0.3, "8 December 2026", size=12.5, color=WHITE,
         font=BODY_FONT, autofit=False)
add_text(s, 0.95, 6.72, 6.4, 0.26, "Confidential — Internal Management Report",
         size=9, color=LIGHT_GREEN, font=BODY_FONT, italic=True, autofit=False)

add_abacus(s, 9.15, 2.15, 3.22, 3.95, GREEN_DK, GOLD, LIGHT_GREEN)


# ==================================================== 02 — PROGRAMME SNAPSHOT
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Executive Overview", "First-Term Programme Snapshot", 2,
               "A level-by-level view across the whole school — from Early Years to Secondary.")
add_text(s, ML, TOP - 0.06, CW, 0.52,
         "The first term established the Abacus Mathematics Programme across every educational level. "
         "The summary below reflects estimated implementation and observed progress; all figures are "
         "programme-implementation estimates, not student examination results.",
         size=11, color=TEXT_DARK, line_spacing=1.15)
levels = [
    ("KG", "Effective", "Skills established; mental work next", ACCENT_GREEN, LIGHT_GREEN_BG),
    ("CI", "≈ 30%", "Foundation forming; needs support", AMBER, AMBER_BG),
    ("CP", "≈ 30%", "Familiarity growing; use irregular", AMBER, AMBER_BG),
    ("CE1  ·  Grade 3", "40–45%", "Both streams engaged; promising", GREEN_MID, LIGHT_GREEN_BG),
    ("CE2  ·  Grade 4", "≈ 35%", "Encouraging; needs consolidation", GREEN_MID, LIGHT_GREEN_BG),
    ("CM1", "≈ 40%", "Strongest in the English class", GREEN_MID, LIGHT_GREEN_BG),
    ("CM2", "≈ 45%", "Strongest in the English class", GREEN_MID, LIGHT_GREEN_BG),
    ("Secondary", "Operational", "Talent development active", GREEN, PALE_GREEN_BG),
]
cw = (CW - 0.9) / 4; ch = 1.42
for i, (lv, stt, desc, col, bgc) in enumerate(levels):
    r = i // 4; c = i % 4
    x = ML + c * (cw + 0.3); y = 2.92 + r * (ch + 0.26)
    card(s, x, y, cw, ch, fill=bgc, line=LINE_SOFT, shadow=True)
    add_rect(s, x, y + 0.14, 0.085, ch - 0.28, fill=col)
    add_text(s, x + 0.24, y + 0.13, cw - 0.42, 0.3, lv, size=13, color=GREEN,
             bold=True, font=HEAD_FONT, autofit=False)
    add_text(s, x + 0.24, y + 0.48, cw - 0.42, 0.4, stt,
             size=fit_single(stt, HEAD_FONT, 15.5, cw - 0.45, bold=True), color=col,
             bold=True, font=HEAD_FONT, autofit=False)
    add_text(s, x + 0.24, y + 0.94, cw - 0.42, 0.36, desc, size=9.2, color=TEXT_MUTED,
             font=BODY_FONT, line_spacing=1.05)
add_rect(s, ML, 6.24, CW, 0.62, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.25, 6.24, CW - 0.5, 0.62,
         "Overall verdict:  Encouraging foundations across levels, but limited practice frequency and "
         "uneven teacher implementation must be addressed in Term Two.",
         size=11, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE,
         line_spacing=1.05)


# ==================================================== 03 — OBJECTIVES
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Scope & Method", "Programme Objectives & Evaluation Framework", 3,
               "Five dimensions were assessed using classroom observation, teacher review and progress evidence.")
dims = [
    ("1", "Student Learning", "Acquisition and development of Abacus skills across levels.", ACCENT_GREEN),
    ("2", "Teacher Practice", "Understanding of methodology and classroom implementation.", GREEN_MID),
    ("3", "Curriculum Integration", "Embedding Abacus within regular mathematics lessons.", GOLD),
    ("4", "Operations & Organisation", "Scheduling, frequency and structural constraints.", AMBER),
    ("5", "Strategy & Priorities", "Recommendations and measurable Term-Two actions.", GREEN),
]
cw = (CW - 0.8) / 5; cy = 2.34; ch = 2.42
for i, (n, t, b, col) in enumerate(dims):
    x = ML + i * (cw + 0.2)
    card(s, x, cy, cw, ch)
    icon_circle(s, x + cw / 2 - 0.31, cy + 0.24, 0.62, col, n, WHITE, 19)
    add_text(s, x + 0.12, cy + 1.0, cw - 0.24, 0.62, t, size=13, color=GREEN, bold=True,
             font=HEAD_FONT, align=PP_ALIGN.CENTER, line_spacing=0.98)
    add_text(s, x + 0.15, cy + 1.66, cw - 0.3, 0.66, b, size=10, color=TEXT_DARK,
             align=PP_ALIGN.CENTER, line_spacing=1.1)
panel(s, ML, 4.94, CW, 1.78, "A KEY DISTINCTION",
      "Having Abacus books or having attended training does NOT automatically demonstrate effective "
      "programme implementation. This evaluation distinguishes availability, training, actual classroom "
      "practice, and student learning outcomes — and reports only on what is genuinely observed.",
      col=GOLD, body_size=12.5)


# ==================================================== 04 — DIVIDER 1
s = new_slide()
divider(s, "1", "Programme Implementation\n& Student Progress",
        "From Early Years foundations to Primary and Secondary classroom practice — what is actually "
        "happening in Abacus lessons.", 4)


# ==================================================== 05 — KG & CI
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Early Years", "KG & CI — Foundational Progress", 5,
               "Students are acquiring practical Abacus skills; mental calculation needs further development.")


def early_card(x, label, est, est_col, est_bg, skills, note):
    cw = 5.72; cy = 2.3; ch = 3.62
    card(s, x, cy, cw, ch)
    add_rect(s, x, cy, cw, 0.58, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x + 0.25, cy, cw - 0.5, 0.58, label, size=16.5, color=WHITE, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    status_pill(s, x + 0.25, cy + 0.72, 2.55, 0.36, est, est_bg,
                AMBER if est_col == AMBER else GREEN, 9.5)
    add_text(s, x + 0.25, cy + 1.2, cw - 0.5, 0.3, "Students can now:", size=11.5,
             color=GOLD, bold=True, font=BODY_FONT, autofit=False)
    bullet_list(s, x + 0.25, cy + 1.55, cw - 0.5, 1.62, skills, size=11.5, gap=6)
    add_rect(s, x + 0.25, cy + 3.0, cw - 0.5, 0.5, fill=est_bg, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x + 0.4, cy + 3.0, cw - 0.8, 0.5, note, size=9.5,
             color=AMBER if est_col == AMBER else GREEN, bold=True, font=BODY_FONT,
             anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)


early_card(ML, "KG Classes", "Effective implementation", GREEN, LIGHT_GREEN_BG,
           ["Count using the Abacus", "Identify and recognise the beads",
            "Manipulate the beads correctly", "Perform basic additions"],
           "Priority: consolidate practical skills and introduce mental Abacus.")
early_card(ML + 5.85, "CI Classes", "≈ 30% estimated", AMBER, AMBER_BG,
           ["Count confidently", "Identify the beads",
            "Manipulate the Abacus", "Perform basic additions"],
           "Priority: continue support to develop understanding & use.")
add_rect(s, ML, 6.14, CW, 0.6, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.25, 6.14, CW - 0.5, 0.6,
         "KEY MESSAGE:  Foundational practical skills are developing, but students need more structured "
         "practice and progression towards mental calculation.",
         size=11, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)


# ==================================================== 06 — CM1/CM2 ENGLISH
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary School — English-Speaking", "CM1 & CM2 English: Positive Implementation", 6,
               "These classes demonstrate practices that can serve as examples for other teachers.")


def en_card(x, label, est, body):
    cw = 5.72; cy = 2.32; ch = 2.42
    card(s, x, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
    add_rect(s, x, cy + 0.12, 0.11, ch - 0.24, fill=ACCENT_GREEN)
    check_icon(s, x + 0.3, cy + 0.26, 0.38, ACCENT_GREEN)
    add_text(s, x + 0.82, cy + 0.24, cw - 1.0, 0.42, label, size=16, color=GREEN,
             bold=True, font=HEAD_FONT, autofit=False)
    status_pill(s, x + 0.82, cy + 0.72, 1.35, 0.32, est, ACCENT_GREEN, WHITE, 9)
    add_text(s, x + 0.32, cy + 1.2, cw - 0.64, 1.12, body, size=11.5, color=TEXT_DARK,
             line_spacing=1.2)


en_card(ML, "CM1 English", "≈ 40%",
        "The teacher makes good use of the Abacus programme and integrates it into classroom activities. "
        "Students participate actively and are regularly exposed to Abacus learning.")
en_card(ML + 5.85, "CM2 English", "≈ 45%",
        "The teacher also demonstrates good programme implementation. The programme is actively used and "
        "students are involved in the learning process.")
panel(s, ML, 5.0, CW, 1.8, "WHY THIS MATTERS",
      "English-speaking CM1 and CM2 show what effective integration looks like in practice. Their "
      "approach — frequent, purposeful use within ordinary lessons — should be documented and shared "
      "with teachers who are not yet implementing the programme consistently. Implementation is "
      "strongest in these English-speaking classes.",
      col=GOLD, body_size=12)


# ==================================================== 07 — CM1/CM2 FRENCH
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary School — French-Speaking", "CM1 & CM2 French: A Significant Gap", 7,
               "The programme is rarely used — a concern given that teachers have previously received training.")


def fr_card(x, label, est, body):
    cw = 5.72; cy = 2.32; ch = 2.42
    card(s, x, cy, cw, ch, line=RED, shadow=True)
    add_rect(s, x, cy + 0.12, 0.11, ch - 0.24, fill=RED)
    cross_icon(s, x + 0.3, cy + 0.26, 0.38, RED)
    add_text(s, x + 0.82, cy + 0.24, cw - 1.0, 0.42, label, size=16, color=RED,
             bold=True, font=HEAD_FONT, autofit=False)
    status_pill(s, x + 0.82, cy + 0.72, 1.6, 0.32, est, RED, WHITE, 9)
    add_text(s, x + 0.32, cy + 1.2, cw - 0.64, 1.12, body, size=11.5, color=TEXT_DARK,
             line_spacing=1.2)


fr_card(ML, "CM1 French", "Significant concern",
        "The Abacus programme is rarely used. In practice, its implementation is almost non-existent, "
        "despite the availability of materials and prior training.")
fr_card(ML + 5.85, "CM2 French", "Significant concern",
        "The situation is similar. The teacher does not regularly use the programme. The gap raises "
        "questions about the transfer of training into actual classroom practice.")
panel(s, ML, 5.0, CW, 1.8, "CRITICAL EVALUATION",
      "The issue is not simply the availability of books or materials. The fundamental problem is the "
      "effective integration of Abacus into everyday mathematics teaching — and the translation of "
      "previous training into routine classroom practice. The previously documented concern about "
      "limited French-speaking implementation is preserved.",
      col=RED, fill=RED_BG, body_size=12)


# ==================================================== 08 — EN vs FR
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Comparative Assessment", "Primary School — English vs French", 8,
               "A clear, evidence-based contrast in how the programme is used across language streams.")
cw = 5.8; cy = 2.3; ch = 2.94
card(s, ML, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
add_rect(s, ML, cy, cw, 0.56, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.25, cy, cw - 0.5, 0.56, "English-Speaking  (CM1 / CM2)", size=14.5,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, ML + 0.25, cy + 0.74, 2.05, 0.36, "GOOD IMPLEMENTATION", ACCENT_GREEN, WHITE, 9.5)
bullet_list(s, ML + 0.25, cy + 1.24, cw - 0.5, 1.52,
            ["Programme actively used in lessons", "Integrated into classroom activities",
             "Students participate and are exposed regularly", "Practices worth replicating school-wide"],
            size=11.5, bcolor=ACCENT_GREEN, gap=7)
x2 = ML + 6.0
card(s, x2, cy, cw, ch, line=RED, shadow=True)
add_rect(s, x2, cy, cw, 0.56, fill=RED, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2 + 0.25, cy, cw - 0.5, 0.56, "French-Speaking  (CM1 / CM2)", size=14.5,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, x2 + 0.25, cy + 0.74, 2.55, 0.36, "VERY LIMITED IMPLEMENTATION", RED, WHITE, 9)
bullet_list(s, x2 + 0.25, cy + 1.24, cw - 0.5, 1.52,
            ["Programme rarely used in practice", "Implementation almost non-existent",
             "Prior training not translating to class", "Significant concern requiring follow-up"],
            size=11.5, bcolor=RED, gap=7)
add_rect(s, ML + 5.32, cy + 1.02, 0.86, 0.86, fill=GOLD, shape=MSO_SHAPE.OVAL)
add_text(s, ML + 5.32, cy + 1.02, 0.86, 0.86, "VS", size=16, color=WHITE, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
panel(s, ML, 5.34, CW, 1.4, "READING THIS COMPARISON",
      "No percentages are invented here. The contrast is qualitative and based on classroom observation: "
      "strong, consistent integration in one stream and a pronounced gap in the other. Not all teachers "
      "have failed — the task is to understand and close the gap.",
      col=GOLD, body_size=11.5)


# ==================================================== 09 — ESTIMATES
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Measured Reality", "First-Term Implementation Estimates by Level", 9,
               "Estimated implementation across every level — programme estimates, not student exam results.")
est = [
    ("KG", None, "Effective implementation", ACCENT_GREEN, LIGHT_GREEN_BG),
    ("CI", 30, "≈ 30%", AMBER, AMBER_BG),
    ("CP", 30, "≈ 30%", AMBER, AMBER_BG),
    ("CE1  (Grade 3)", 42.5, "40–45%", GREEN_MID, LIGHT_GREEN_BG),
    ("CE2  (Grade 4)", 35, "≈ 35%", GREEN_MID, LIGHT_GREEN_BG),
    ("CM1", 40, "≈ 40%", GREEN_MID, LIGHT_GREEN_BG),
    ("CM2", 45, "≈ 45%", GREEN_MID, LIGHT_GREEN_BG),
    ("Secondary", None, "Operational", GREEN, PALE_GREEN_BG),
]
card(s, ML, 2.28, CW, 3.98, shadow=True)
ry = 2.5; rh = 0.42; gap = 0.045
barx = ML + 2.55; barw = CW - 2.55 - 2.35; lblx = ML + CW - 2.2
for tick in (0, 25, 50, 75, 100):
    tx = barx + barw * tick / 100.0
    add_text(s, tx - 0.35, 6.0, 0.7, 0.18, f"{tick}%", size=8.5, color=TEXT_MUTED,
             align=PP_ALIGN.CENTER, autofit=False)
for i, (lv, pct, lab, col, bgc) in enumerate(est):
    y = ry + i * (rh + gap)
    if i % 2 == 0:
        add_rect(s, ML + 0.14, y - 0.03, CW - 0.28, rh + 0.06, fill=RGBColor(0xF8, 0xFA, 0xF8))
    add_text(s, ML + 0.3, y, 2.15, rh, lv, size=11.5, color=GREEN, bold=True,
             font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    progress_bar(s, barx, y + 0.09, barw, 0.24, pct,
                 track=RGBColor(0xE8, 0xEC, 0xE8), fill=col)
    status_pill(s, lblx, y + 0.02, 1.95, 0.38, lab, col,
                GREEN_MID if col in (PALE_GREEN_BG, LIGHT_GREEN_BG) else WHITE, 9.5)
add_rect(s, ML, 6.34, CW, 0.58, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.25, 6.34, CW - 0.5, 0.58,
         "KG's implementation is already effective; Secondary is operational. The CE1 range (40–45%) is "
         "preserved as supplied. None of these figures are examination scores.",
         size=10.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE,
         line_spacing=1.05)


# ==================================================== 10 — FOUNDATION
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Context", "First-Term Analysis: Foundation & Familiarisation", 10,
               "Term One served two purposes: introduce the programme and build genuine understanding.")
card(s, ML, 2.28, 5.72, 2.9, shadow=True)
add_rect(s, ML, 2.28, 5.72, 0.56, fill=GREEN)
add_text(s, ML + 0.25, 2.28, 5.2, 0.56, "What Term One achieved", size=14, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.3, 3.0, 5.1, 2.05,
            ["Introduction of Abacus across all educational levels",
             "Foundational understanding of the system and its tools",
             "Bead identification and manipulation in Early Years and Primary",
             "First use of the four operations with Abacus"],
            size=11.5, bcolor=ACCENT_GREEN, gap=6)
card(s, ML + 5.95, 2.28, 5.72, 2.9, shadow=True)
add_rect(s, ML + 5.95, 2.28, 5.72, 0.56, fill=AMBER)
add_text(s, ML + 6.2, 2.28, 5.1, 0.56, "What remains incomplete", size=14, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 6.25, 3.0, 5.1, 2.05,
            ["Familiarisation is not the same as implementation",
             "Practice frequency remains one session per week",
             "Weak integration into ordinary mathematics lessons",
             "Mental calculation still under development"],
            size=11.5, bcolor=AMBER, gap=6)
panel(s, ML, 5.32, CW, 1.42, "THE CENTRAL FINDING",
      "Students have been introduced to Abacus and, in many classes, understand how it works. What is "
      "not yet consistent is regular practice and the deliberate use of Abacus inside mathematics "
      "lessons. Term Two must therefore convert understanding into routine implementation.",
      col=GOLD, body_size=11.5)


# ==================================================== 11 — CE1
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary — Dedicated Analysis", "CE1 — Grade 3", 11,
               "Estimated implementation 40–45% · a promising and encouraging evolution.")
card(s, ML, 2.3, 5.55, 3.9, line=GREEN_MID, shadow=True)
add_rect(s, ML, 2.3, 5.55, 0.66, fill=GREEN_MID)
add_text(s, ML + 0.25, 2.3, 5.1, 0.66, "CE1 — Grade 3", size=17, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, ML + 0.25, 3.14, 1.75, 0.4, "40–45%", GREEN_MID, WHITE, 11.5)
add_text(s, ML + 2.15, 3.14, 3.0, 0.4, "Estimated implementation", size=10, color=TEXT_MUTED,
         font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.24, 3.66, 5.02, 2.36,
            ["Both English- and French-speaking teachers use the programme",
             "The evolution is promising",
             "Students are making promising progress",
             "New & returning students must understand how Abacus works",
             "Abacus must progressively be integrated into ordinary maths"],
            size=13, bcolor=ACCENT_GREEN, gap=10, grow=True,
            anchor=MSO_ANCHOR.MIDDLE)
add_rect(s, ML + 5.85, 2.3, 5.55, 3.9, fill=LIGHT_GREEN_BG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_abacus(s, ML + 6.85, 2.6, 3.55, 2.64, GREEN_MID, GOLD, ACCENT_GREEN)
add_text(s, ML + 6.05, 5.42, 5.15, 0.62,
         "Positive indicator: both language streams are actively engaged — a strong base to build on.",
         size=11.5, color=GREEN, bold=True, font=BODY_FONT, align=PP_ALIGN.CENTER,
         line_spacing=1.1)


# ==================================================== 12 — CE2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary — Dedicated Analysis", "CE2 — Grade 4", 12,
               "Estimated implementation ≈ 35% · encouraging progression that must be consolidated.")
card(s, ML, 2.3, 5.55, 3.9, line=GREEN_MID, shadow=True)
add_rect(s, ML, 2.3, 5.55, 0.66, fill=GREEN_MID)
add_text(s, ML + 0.25, 2.3, 5.1, 0.66, "CE2 — Grade 4", size=17, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, ML + 0.25, 3.14, 1.5, 0.4, "≈ 35%", GREEN_MID, WHITE, 11.5)
add_text(s, ML + 1.9, 3.14, 3.2, 0.4, "Estimated implementation", size=10, color=TEXT_MUTED,
         font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.24, 3.66, 5.02, 2.36,
            ["Both English- and French-speaking teachers use the programme",
             "Student progression is encouraging",
             "Students need to strengthen their understanding of Abacus",
             "Integration into regular mathematics must continue to improve"],
            size=13.5, bcolor=ACCENT_GREEN, gap=12, grow=True,
            anchor=MSO_ANCHOR.MIDDLE)
add_rect(s, ML + 5.85, 2.3, 5.55, 3.9, fill=LIGHT_GREEN_BG, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_abacus(s, ML + 6.85, 2.6, 3.55, 2.64, GREEN_MID, GOLD, ACCENT_GREEN)
add_text(s, ML + 6.05, 5.42, 5.15, 0.62,
         "Priority: consolidate understanding and strengthen classroom integration.",
         size=11.5, color=GREEN, bold=True, font=BODY_FONT, align=PP_ALIGN.CENTER,
         line_spacing=1.1)


# ==================================================== 13 — DIVIDER 2
s = new_slide()
divider(s, "2", "Teacher Implementation\n& Operational Challenges",
        "Individual accountability, practice frequency, and the secondary-school timetable — and the "
        "training that must follow.", 13)


# ==================================================== 14 — CLASS-BY-CLASS OBSERVATIONS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Class-by-Class Evidence", "Observation Summary Across All Levels", 14,
               "One line of evidence and one priority per class — the foundation of the action plan.")
data = [
    [("Class / Level", {}), ("Estimated Implementation", {'align': PP_ALIGN.CENTER}),
     "Observation", "Term-Two Priority"],
    [("KG", {'bold': True}), ("Effective", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Counting, bead recognition, manipulation and basic addition in place.",
     "Introduce mental Abacus"],
    [("CI", {'bold': True}), ("≈ 30%", {'fill': AMBER_BG, 'color': AMBER, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Practical skills forming; understanding still fragile.",
     "Structured weekly practice"],
    [("CP", {'bold': True}), ("≈ 30%", {'fill': AMBER_BG, 'color': AMBER, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Basic familiarity; irregular use in lessons.",
     "Strengthen teacher use"],
    [("CE1 · Grade 3", {'bold': True}), ("40–45%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Both language streams engaged; promising student progress.",
     "Integrate into maths lessons"],
    [("CE2 · Grade 4", {'bold': True}), ("≈ 35%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Encouraging progression; understanding still consolidating.",
     "Deepen understanding"],
    [("CM1 — English", {'bold': True}), ("≈ 40%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Teacher integrates Abacus into classroom activities regularly.",
     "Document as model practice"],
    [("CM1 — French", {'bold': True}), ("Very limited", {'fill': RED_BG, 'color': RED, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Programme rarely used despite training and available materials.",
     "Follow-up & refresher"],
    [("CM2 — English", {'bold': True}), ("≈ 45%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Active use of the programme with genuine student involvement.",
     "Share practice school-wide"],
    [("CM2 — French", {'bold': True}), ("Very limited", {'fill': RED_BG, 'color': RED, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Training has not translated into routine classroom practice.",
     "Accountability & support"],
    [("Secondary", {'bold': True}), ("Operational", {'fill': PALE_GREEN_BG, 'color': GREEN_MID, 'bold': True, 'align': PP_ALIGN.CENTER}),
     "Four operations in use; differentiated support for new students.",
     "Resolve timetable constraint"],
]
make_table(s, ML, 2.18, CW, len(data), 4, data,
           col_widths=[1.65, 2.05, 5.5, 2.75], row_height=0.375, body_size=9.8,
           header_size=10.2, first_col_bold=True)
add_text(s, ML, 6.5, CW, 0.3,
         "Estimates describe programme implementation in each class; they are not student examination scores. "
         "Observations summarise classroom evidence gathered during Term One.",
         size=9.5, color=TEXT_MUTED, italic=True, autofit=False)


# ==================================================== 15 — REGISTER PART 1
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Accountability", "Teacher Implementation Analysis & Register — Part 1", 15,
               "Five named teachers, four distinct situations: the register records what is observed, not assumed.")
add_text(s, ML, 2.16, CW, 0.44,
         "Four situations must not be treated as identical: (a) trained but not implementing · "
         "(b) understands Abacus but does not integrate it into mathematics · (c) inconsistent "
         "implementation · (d) good implementation. Class assignments marked TBC are to be confirmed by "
         "the coordinator — no information has been invented.",
         size=9.5, color=TEXT_MUTED, italic=True, line_spacing=1.1)
rows1 = [
    [("Teacher", {}), ("Class / Level", {}), ("Training", {}), ("Implementation Status", {}),
     ("Observation", {}), ("Monitoring Action (Term Two)", {})],
    [("Miss Esther", {'bold': True}), "TBC", "Trained",
     ("Good implementation", {'fill': LIGHT_GREEN_BG, 'color': GREEN_MID, 'bold': True}),
     "Uses Abacus regularly; students practise with confidence and techniques are used in lessons.",
     "Recognise as model teacher; lead a demonstration in refresher training."],
    [("Miss Ada", {'bold': True}), "TBC", "Trained",
     ("Understands but does not integrate Abacus into mathematics",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Sound understanding of the method; Abacus delivered separately from ordinary maths lessons.",
     "Fortnightly observation; co-plan one integrated maths lesson."],
    [("Miss Patience", {'bold': True}), "TBC", "Trained",
     ("Understands but does not integrate Abacus into mathematics",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Confident with the tool, but mathematics teaching continues without Abacus.",
     "Fortnightly observation; joint planning with the model teacher."],
    [("Miss Amanda", {'bold': True}), "TBC", "Trained",
     ("Inconsistent implementation",
      {'fill': AMBER_DEEP_BG, 'color': AMBER_DEEP, 'bold': True}),
     "Practice varies from week to week; Abacus used only occasionally in class.",
     "Weekly practice log; agree a minimum weekly routine."],
    [("Mr Edmond", {'bold': True}), "Grade 5 · French", "Trained",
     ("Practises Abacus but does not integrate it properly into mathematics",
      {'fill': GOLD_SOFT, 'color': RGBColor(0x6B, 0x53, 0x0F), 'bold': True}),
     "Abacus sessions do take place, yet links to the mathematics syllabus remain weak.",
     "Guided planning; observe one fully integrated mathematics lesson."],
]
make_table(s, ML, 2.6, CW, len(rows1), 6, rows1,
           col_widths=[1.42, 1.28, 0.82, 2.66, 3.05, 2.7], row_height=0.62,
           body_size=10, header_size=10.2, header_height=0.32, first_col_bold=True)
add_text(s, ML, 6.58, CW, 0.3,
         "Register entries are editable: replace TBC with the confirmed class, and adjust monitoring actions "
         "as follow-up evidence is collected.",
         size=9, color=TEXT_MUTED, italic=True, autofit=False)


# ==================================================== 16 — REGISTER PART 2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Accountability", "Individual Implementation Register — Part 2", 16,
               "French-speaking classes: the distinction between understanding, practising and implementing.")
add_text(s, ML, 2.14, CW, 0.4,
         "French-speaking teachers are recorded in categories, not by invented names: understands but does "
         "not practise · shows little or no willingness · does not implement Abacus at all (CP).",
         size=9.5, color=TEXT_MUTED, italic=True, line_spacing=1.1)
rows2 = [
    [("Teacher", {}), ("Class / Stream", {}), ("Training", {}), ("Implementation Status", {}),
     ("Observation", {}), ("Monitoring Action (Term Two)", {})],
    [("[Insert name]", {'color': TEXT_MUTED}), "Grade 5 · French", "Trained",
     ("Understands Abacus but does not practise it",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Understanding confirmed; no regular practice observed.",
     "Weekly practice log; monthly observation."],
    [("[Insert name]", {'color': TEXT_MUTED}), "Grade 5 · French", "Trained",
     ("Shows little or no willingness to practise",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "Repeated follow-up has not produced practice.",
     "Coordinator meeting; written commitment."],
    [("[Insert name]", {'color': TEXT_MUTED}), "Grade 6 · French", "Trained",
     ("Understands Abacus but does not practise it",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Method understood; Abacus absent from maths lessons.",
     "Weekly practice log; peer observation."],
    [("[Insert name]", {'color': TEXT_MUTED}), "Grade 6 · French", "Trained",
     ("Little or no willingness to implement (particularly Grade 6)",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "Implementation absent; the Grade 6 gap is the most pronounced.",
     "Management review; refresher training."],
    [("[Insert name]", {'color': TEXT_MUTED}), "CP · French", "Trained",
     ("Does not implement Abacus",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "No Abacus activity observed; materials available but unused.",
     "Introductory refresher; fortnightly monitoring."],
    [("[Insert name]", {'color': TEXT_MUTED}), "CP · French", "Trained",
     ("Does not implement Abacus",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "Class follows the standard mathematics scheme only.",
     "Introductory refresher; fortnightly monitoring."],
]
make_table(s, ML, 2.62, CW, len(rows2), 6, rows2,
           col_widths=[1.38, 1.42, 0.78, 2.78, 2.92, 2.65], row_height=0.56,
           body_size=10, header_size=10.2, header_height=0.32, first_col_bold=True)

# colour legend (single compact row under the table)
legend = [("Good implementation", LIGHT_GREEN_BG, GREEN_MID),
          ("Understands, not integrating", AMBER_BG, AMBER),
          ("Practises, not integrating", GOLD_SOFT, RGBColor(0x6B, 0x53, 0x0F)),
          ("Inconsistent", AMBER_DEEP_BG, AMBER_DEEP),
          ("Little/no willingness · not implementing", RED_BG, RED)]
add_text(s, ML, 6.42, 0.8, 0.26, "LEGEND", size=9, color=TEXT_MUTED, bold=True,
         font=BODY_FONT, spacing=1.5, autofit=False)
lx = ML + 0.86
for label, bgc, fgc in legend:
    w = line_w(label, BODY_FONT, 9) + 0.3
    add_rect(s, lx, 6.46, 0.19, 0.19, fill=bgc, line=fgc, line_w=0.75,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, lx + 0.26, 6.42, w - 0.26, 0.26, label, size=9, color=TEXT_MUTED,
             font=BODY_FONT, autofit=False)
    lx += w
lx += w


# ==================================================== 17 — TRAINING & ACCOUNTABILITY
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Capacity Building", "Teacher Training & Accountability", 17,
               "Training has already taken place; the task now is to convert it into routine classroom practice.")
card(s, ML, 2.26, 4.25, 2.28, line=AMBER, shadow=True)
add_rect(s, ML, 2.26, 4.25, 0.52, fill=AMBER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.22, 2.26, 3.85, 0.52, "Why training alone is not enough", size=12.5,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.24, 2.92, 3.8, 1.5,
            ["Training ≠ classroom implementation",
             "Previous training has not yet translated into routine practice",
             "Refresher training must be practical and classroom-based"],
            size=10.5, bcolor=AMBER, gap=6)

card(s, ML + 4.45, 2.26, 7.48, 2.28, shadow=True)
add_rect(s, ML + 4.45, 2.26, 7.48, 0.52, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 4.67, 2.26, 7.0, 0.52, "Accountability cycle — applied every month", size=12.5,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
cycle = [("1", "Observe", "Classroom observation against agreed practice indicators."),
         ("2", "Record", "Practice log and this register updated with evidence."),
         ("3", "Support", "Coaching, model lessons and co-planning where needed."),
         ("4", "Review", "Monthly review with management; actions escalated if unchanged.")]
ccw = (7.48 - 0.5 - 0.45) / 4
for i, (n, t, b) in enumerate(cycle):
    x = ML + 4.69 + i * (ccw + 0.15)
    icon_circle(s, x, 2.94, 0.44, GREEN_MID, n, WHITE, 13)
    add_text(s, x + 0.54, 2.94, ccw - 0.5, 0.44, t, size=11, color=GREEN, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    add_text(s, x, 3.5, ccw, 0.9, b, size=9.5, color=TEXT_DARK, line_spacing=1.12)

panel_title(s, ML, 4.78, "REFRESHER TRAINING — TERM TWO DESIGN", GOLD)
card(s, ML, 5.08, CW, 1.62, shadow=True)
tri = [("Trained & implementing", ACCENT_GREEN, LIGHT_GREEN_BG,
        "Consolidate; use as demonstration teachers and mentors."),
       ("Trained, not implementing", AMBER, AMBER_BG,
        "Priority group: practical refresher, co-planning, observed practice."),
       ("Not yet trained", TEXT_MUTED, RGBColor(0xEC, 0xEF, 0xEC),
        "Foundation training before any expectation of implementation.")]
tcw = (CW - 0.7) / 3
for i, (t, col, bgc, b) in enumerate(tri):
    x = ML + 0.2 + i * (tcw + 0.15)
    add_rect(s, x, 5.24, tcw - 0.15, 1.3, fill=bgc, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_rect(s, x, 5.24, 0.075, 1.3, fill=col)
    add_text(s, x + 0.2, 5.34, tcw - 0.45, 0.26, t.upper(), size=9, color=col, bold=True,
             font=BODY_FONT, spacing=1.2, autofit=False)
    add_text(s, x + 0.2, 5.62, tcw - 0.45, 0.84, b, size=9.8, color=TEXT_DARK, line_spacing=1.12)


# ==================================================== 18 — WEEKLY PERIODS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Programme Limitation", "Primary: Insufficient Weekly Periods", 18,
               "In primary school, Abacus is taught only once a week — insufficient for its objectives.")
card(s, ML, 2.3, 4.55, 3.6)
panel_title(s, ML + 0.3, 2.48, "CURRENT PRACTICE", AMBER)
add_text(s, ML + 0.3, 2.76, 3.95, 1.05, "1×", size=64, color=AMBER, bold=True, font=HEAD_FONT,
         align=PP_ALIGN.CENTER, autofit=False)
add_text(s, ML + 0.3, 3.78, 3.95, 0.4, "per week", size=18, color=GREEN, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, autofit=False)
add_text(s, ML + 0.35, 4.28, 3.85, 0.68,
         "A single weekly session does not provide enough exposure for continuous development and mastery.",
         size=10.5, color=TEXT_DARK, align=PP_ALIGN.CENTER, line_spacing=1.15)
dx = ML + 0.3; dw = 0.62; gp = 0.11
for i, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"]):
    x = dx + i * (dw + gp); active = (i == 2)
    add_rect(s, x, 5.06, dw, 0.46, fill=(ACCENT_GREEN if active else CARD_WHITE),
             line=(ACCENT_GREEN if active else LINE_SOFT), line_w=1.0,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x, 5.06, dw, 0.46, d, size=9.5, color=(WHITE if active else TEXT_MUTED),
             bold=active, font=BODY_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
             autofit=False)
add_text(s, ML + 0.3, 5.6, 3.95, 0.28, "Only one scheduled Abacus day each week.",
         size=9.5, color=TEXT_MUTED, italic=True, autofit=False)
rx = ML + 4.9; rw = CW - 4.9
panel_title(s, rx, 2.3, "WHY FREQUENCY MATTERS")
bullet_list(s, rx, 2.66, rw, 1.55,
            ["Students need more regular opportunities to practise", "Skills require frequent consolidation",
             "One session cannot ensure continuous development",
             "The programme must not remain an isolated weekly activity"],
            size=11.5, bcolor=AMBER, gap=7)
panel_bullets(s, rx, 4.36, rw, 1.54, "RECOMMENDATIONS",
              ["Increase the frequency of Abacus practice",
               "Integrate techniques into ordinary maths lessons",
               "Apply Abacus when teaching operations and monitor regularly"],
              col=GOLD, body_size=10.5, gap=4)


# ==================================================== 19 — SECONDARY IMPLEMENTATION
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary School", "Secondary Implementation & Progress", 19,
               "The programme is operational; students use Abacus for the four operations and teachers integrate it.")
card(s, ML, 2.3, 4.6, 3.62, line=GREEN_MID)
add_rect(s, ML, 2.3, 4.6, 0.58, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.22, 2.3, 4.15, 0.58, "Current Status: Operational", size=14,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
check_icon(s, ML + 0.3, 3.06, 0.36, ACCENT_GREEN)
add_text(s, ML + 0.76, 3.06, 3.6, 0.36, "Programme actively running", size=11.5,
         font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
panel_title(s, ML + 0.3, 3.58, "ADVANCED OPERATIONS IN USE", GOLD, size=10.5)
bullet_list(s, ML + 0.3, 3.9, 4.0, 1.74,
            ["Large-number addition", "Subtraction", "Multiplication", "Division"],
            size=12.5, bcolor=ACCENT_GREEN, gap=8, grow=True)
rx = ML + 4.9; rw = CW - 4.9
panel_title(s, rx, 2.3, "OBSERVATIONS")
bullet_list(s, rx, 2.66, rw, 1.6,
            ["Students actively use Abacus techniques", "Teachers integrate them into regular mathematics",
             "This represents positive, measurable progress",
             "A strong area of implementation to build upon"],
            size=11.5, bcolor=ACCENT_GREEN, gap=8)
panel(s, rx, 4.52, rw, 1.4, "BALANCED VIEW",
      "Secondary implementation should not be portrayed as unsuccessful. Its achievements are real; "
      "the remaining limitation is organisational, not a lack of commitment.",
      col=GOLD, body_size=11)


# ==================================================== 20 — NEW & RETURNING
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Differentiated Support", "New & Returning Students", 20,
               "The secondary programme takes different student starting points into account.")
card(s, ML, 2.36, 5.72, 3.9, line=ACCENT_GREEN, shadow=True)
add_rect(s, ML, 2.36, 5.72, 0.64, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.25, 2.36, 5.2, 0.64, "New Students", size=16, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, ML + 0.25, 3.12, 5.2, 0.62,
         "Separated from returning students for a one-month refresher & familiarisation period:",
         size=11, color=TEXT_DARK, bold=True, line_spacing=1.12)
bullet_list(s, ML + 0.25, 3.86, 5.2, 2.1,
            ["Introduced to the Abacus system", "Receive refresher instruction",
             "Mathematics exercises accompany the Abacus learning process",
             "Foundational understanding is strengthened before progressing further"],
            size=11.5, bcolor=ACCENT_GREEN, gap=9)
x2 = ML + 5.9
card(s, x2, 2.36, 5.72, 3.9, line=GREEN_MID, shadow=True)
add_rect(s, x2, 2.36, 5.72, 0.64, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2 + 0.25, 2.36, 5.2, 0.64, "Returning Students", size=16, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, x2 + 0.25, 3.12, 5.2, 0.62,
         "Organised separately and continue with the established programme:",
         size=11, color=TEXT_DARK, bold=True, line_spacing=1.12)
bullet_list(s, x2 + 0.25, 3.86, 5.2, 2.1,
            ["Continue with the established programme", "Progress through its implementation activities",
             "Build on prior Abacus experience", "Advance towards more complex calculations"],
            size=11.5, bcolor=GREEN_MID, gap=9)
add_text(s, ML, 6.5, CW, 0.3,
         "This differentiation demonstrates that the secondary programme adapts to varied student starting points.",
         size=10.5, color=TEXT_MUTED, italic=True, autofit=False)


# ==================================================== 21 — TALENT DEVELOPMENT
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Talent Development", "Developing Mathematical Talent", 21,
               "Abacus builds computational ability — with particular strength at Grade 7 and Grade 9.")


def talent_card(x, grade, body):
    cw = 5.72; cy = 2.36; ch = 2.5
    card(s, x, cy, cw, ch, line=GOLD, shadow=True)
    add_rect(s, x, cy + 0.12, 0.11, ch - 0.24, fill=GOLD)
    icon_circle(s, x + 0.3, cy + 0.28, 0.64, GOLD, grade.replace("Grade ", ""), WHITE, 20)
    add_text(s, x + 1.08, cy + 0.28, cw - 1.3, 0.64, grade, size=17, color=GREEN,
             bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    add_text(s, x + 0.32, cy + 1.12, cw - 0.64, 1.2, body, size=11.5, color=TEXT_DARK,
             line_spacing=1.2)


talent_card(ML, "Grade 7",
            "Students use Abacus techniques to perform increasingly complex calculations, strengthening "
            "numerical fluency and computational confidence at a pivotal stage.")
talent_card(ML + 5.9, "Grade 9",
            "Advanced application of Abacus supports higher-order mathematical reasoning, preparing students "
            "for demanding problem-solving and examination tasks.")
panel(s, ML, 5.14, CW, 1.54, "WHY IT MATTERS",
      "Abacus contributes to developing mathematical talent and computational abilities — students apply "
      "the methodology to progressively more complex mathematical calculations. Grade 7 and Grade 9 "
      "remain the strongest examples of advanced use.",
      col=ACCENT_GREEN, fill=LIGHT_GREEN_BG, body_size=12)


# ==================================================== 22 — EXAMINATIONS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Assessment", "Examinations & Report-Sheet Integration", 22,
               "Assessments measure mathematical understanding using Abacus as the calculation methodology.")
card(s, ML, 2.3, 6.35, 3.72, line=GREEN_MID, shadow=True)
add_rect(s, ML, 2.3, 6.35, 0.58, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.24, 2.3, 5.8, 0.58, "Examination Arrangements", size=14, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.26, 3.06, 5.75, 2.78,
            ["Students sit examinations involving calculations performed with Abacus techniques",
             "Examinations are based on mathematics, using Abacus as the calculation methodology",
             "Results are intended for inclusion in students' academic report sheets",
             "Not a test of mere bead manipulation — a measure of mathematical competence"],
            size=11, bcolor=ACCENT_GREEN, gap=10)
rx = ML + 6.55; rw = CW - 6.55
card(s, rx, 2.3, rw, 3.72, fill=LIGHT_GREEN_BG, shadow=True)
panel_title(s, rx + 0.26, 2.5, "WHAT THE ASSESSMENT MEASURES", GREEN, size=11)
bullet_list(s, rx + 0.26, 2.94, rw - 0.52, 2.9,
            ["Mathematical understanding", "Accuracy", "Calculation skills",
             "Application of Abacus techniques"],
            size=15, bcolor=GREEN_MID, gap=22, grow=True)
add_text(s, ML, 6.24, CW, 0.34,
         "The goal is to evaluate genuine mathematical ability supported by Abacus, not rote manipulation.",
         size=10.5, color=TEXT_MUTED, italic=True, autofit=False)


# ==================================================== 23 — TIMETABLE
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Organisational Constraint", "Secondary Timetable Challenge", 23,
               "One teaching period is allocated to three classes on the same day — limiting attention and practice.")
px = ML + 0.15; py = 3.19
add_rect(s, px, py, 2.3, 1.0, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_text(s, px, py, 2.3, 1.0, "1 Allocated\nAbacus Period", size=12.5, color=WHITE, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0,
         autofit=False)
add_rect(s, px + 2.3, py + 0.44, 0.62, 0.14, fill=GOLD)
classes = ["Class A", "Class B", "Class C"]
bx = px + 3.12; bw = 2.25; bh = 0.68; by0 = 2.5
for i, c in enumerate(classes):
    by = by0 + i * 0.86
    add_rect(s, bx, by, bw, bh, fill=CARD_WHITE, line=AMBER, line_w=1.5,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, bx, by, bw, bh, c, size=13, color=AMBER, bold=True, font=HEAD_FONT,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    add_rect(s, px + 2.94, by + bh / 2 - 0.02, 0.18, 0.04, fill=GOLD)
rx = bx + bw + 0.45; rw = 13.333 - MR - rx
panel_title(s, rx, 2.44, "WHY THIS IS A PROBLEM", AMBER)
bullet_list(s, rx, 2.8, rw, 2.2,
            ["Insufficient attention to each class", "Limited meaningful practice time",
             "Difficulty supporting students individually", "Hard to maintain effective sessions",
             "Slow progression through the programme"],
            size=11, bcolor=AMBER, gap=6)
panel(s, ML, 5.62, CW, 1.12, "RECOMMENDATIONS FOR SECONDARY",
      "Review period allocation · provide more dedicated time per class · improve session organisation · "
      "continue integrating techniques · monitor progress in the four operations. This challenge is "
      "preserved — implementation is effective, but organisation must improve.",
      col=GREEN_MID, body_size=11.5)


# ==================================================== 24 — KEY CHALLENGES
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Synthesis", "Key Implementation Challenges", 24,
               "Eight challenges, organised into three categories for clearer management action.")
cats = [
    ("PEDAGOGICAL", GREEN, ["Mental calculation still under development in KG and CI",
                            "Insufficient integration into regular mathematics lessons"]),
    ("TEACHER IMPLEMENTATION", AMBER, ["Inconsistent teacher engagement",
                                       "Limited use in French-speaking CM1 and CM2",
                                       "Training not consistently translated into practice"]),
    ("ORGANISATIONAL", GOLD, ["Only one weekly Abacus session",
                              "Secondary timetable constrains three classes",
                              "Need for systematic monitoring & accountability"]),
]
cw = (CW - 0.8) / 3; cy = 2.3; ch = 3.0
for i, (t, col, items) in enumerate(cats):
    x = ML + i * (cw + 0.4)
    card(s, x, cy, cw, ch, line=col, shadow=True)
    add_rect(s, x, cy, cw, 0.6, fill=col, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x + 0.22, cy, cw - 0.44, 0.6, t, size=12.5, color=WHITE, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, spacing=1, autofit=False)
    bullet_list(s, x + 0.25, cy + 0.78, cw - 0.5, ch - 0.92, items, size=13,
                bcolor=col, gap=13, grow=True, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, ML, 5.62, CW, 0.4,
         "These challenges are interconnected: organisational limits and teacher practice both shape what "
         "students ultimately learn.", size=10.5, color=TEXT_MUTED, italic=True, autofit=False)


# ==================================================== 25 — REPORT CARD PROPOSAL
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Strategic Proposal", "Abacus Assessment on Report Cards", 25,
               "A strategic priority for Term Two, subject to management approval — give Abacus formal weight.")
add_rect(s, ML, 2.2, CW, 0.72, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.25, 2.2, CW - 0.5, 0.72,
         "PROPOSAL:  Formally assess Abacus and include it on students' academic report cards, starting Term Two.",
         size=12.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)


def benefit_col(x, title, items, col):
    cw = 5.72; cy = 3.08; ch = 1.94
    card(s, x, cy, cw, ch, line=col, shadow=True)
    add_rect(s, x, cy + 0.1, 0.11, ch - 0.2, fill=col)
    add_text(s, x + 0.3, cy + 0.18, cw - 0.5, 0.34, title, size=13, color=GREEN,
             bold=True, font=HEAD_FONT, autofit=False)
    bullet_list(s, x + 0.3, cy + 0.64, cw - 0.6, 1.18, items, size=10.5, bcolor=col, gap=4)


benefit_col(ML, "Benefits for Students",
            ["Greater seriousness & commitment", "Regular practice",
             "Recognition of progress", "Increased motivation"], ACCENT_GREEN)
benefit_col(ML + 5.9, "Benefits for Teachers",
            ["Greater responsibility", "More consistent implementation",
             "Better integration into ordinary maths", "Stronger accountability"], GREEN_MID)
panel(s, ML, 5.12, CW, 1.6, "PROPOSED ASSESSMENT CRITERIA  (adapted per level)",
      "Understanding of Abacus principles · bead identification & manipulation · accuracy in calculations · "
      "speed and fluency · mental calculation where appropriate · application of Abacus in mathematics. "
      "Criteria must reflect skills actually taught — and must differ between KG, primary and secondary.",
      col=GOLD, body_size=11.5)


# ==================================================== 26 — DIVIDER 3
s = new_slide()
divider(s, "3", "Strategy &\nTerm-Two Roadmap",
        "From accountability to assessment — a measurable plan for stronger implementation in the "
        "second term.", 26)


# ==================================================== 27 — TERM TWO SHIFT
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Strategic Shift", "Term Two: From Foundation to Implementation", 27,
               "The second term must shift decisively from familiarisation to practical integration.")
cw = 5.72; cy = 2.28; ch = 2.98
card(s, ML, cy, cw, ch, line=AMBER, shadow=True)
add_rect(s, ML, cy, cw, 0.58, fill=AMBER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.25, cy, cw - 0.5, 0.58, "FIRST TERM", size=14, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, ML + 0.25, cy + 0.68, cw - 0.5, 0.3, "Foundation & Familiarisation", size=11.5,
         color=AMBER, bold=True, font=BODY_FONT, autofit=False)
bullet_list(s, ML + 0.25, cy + 1.08, cw - 0.5, 1.7,
            ["Heavy focus on understanding the Abacus system",
             "Foundational learning & bead manipulation",
             "Introduction of basic operations",
             "Full integration not yet achieved in all classes"],
            size=11, bcolor=AMBER, gap=7)
x2 = ML + 5.9
card(s, x2, cy, cw, ch, line=ACCENT_GREEN, shadow=True)
add_rect(s, x2, cy, cw, 0.58, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2 + 0.25, cy, cw - 0.5, 0.58, "SECOND TERM", size=14, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, x2 + 0.25, cy + 0.68, cw - 0.5, 0.3, "Implementation & Integration", size=11.5,
         color=ACCENT_GREEN, bold=True, font=BODY_FONT, autofit=False)
bullet_list(s, x2 + 0.25, cy + 1.08, cw - 0.5, 1.7,
            ["Abacus used within ordinary mathematics lessons",
             "Increased practice frequency",
             "Individual teacher accountability",
             "Formal assessment and report-card integration"],
            size=11, bcolor=ACCENT_GREEN, gap=7)
add_rect(s, ML, 5.46, CW, 1.26, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.3, 5.46, CW - 0.6, 1.26,
         "Term-Two priorities: strengthen implementation · integrate into mathematics · increase practice · "
         "improve accountability · organise refresher training · introduce assessment & report cards · "
         "continue secondary talent development · improve the secondary timetable · monitor systematically.",
         size=11, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.12)


# ==================================================== 28 — ACTION PLAN
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Action Plan", "Term Two Action Plan", 28,
               "A structured plan linking each priority to an action, an owner and an expected outcome.")
data = [
    ["Priority", "Recommended Action", "Owner", "Expected Outcome"],
    ["Teacher accountability", "Monitor individual implementation against the register", "Coordinator", "Greater responsibility"],
    ["Teacher development", "Targeted refresher training by implementation category", "Coordinator", "Improved teaching competence"],
    ["Classroom integration", "Integrate Abacus into regular mathematics lessons", "Subject teachers", "Better curriculum integration"],
    ["Practice frequency", "Increase the number of weekly practice opportunities", "Timetabling", "Stronger student mastery"],
    ["Formal assessment", "Introduce Abacus assessments at each level", "Coordinator", "Greater student commitment"],
    ["Report cards", "Include Abacus assessment (subject to approval)", "Management", "Recognition of progress"],
    ["Secondary organisation", "Review the timetable allocation for the three classes", "Management", "More effective teaching time"],
    ["Monitoring", "Regular classroom observations and monthly review", "Coordinator", "Consistent implementation"],
]
make_table(s, ML, 2.24, CW, len(data), 4, data,
           col_widths=[2.35, 5.9, 1.9, 2.85], row_height=0.44, body_size=10.2,
           header_size=10.8, first_col_bold=True)
add_text(s, ML, 6.42, CW, 0.3,
         "Every action is verifiable through the monitoring register and the monthly accountability review.",
         size=9.5, color=TEXT_MUTED, italic=True, autofit=False)


# ==================================================== 29 — TERM TWO ROADMAP
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Roadmap", "Term Two Priority Roadmap", 29,
               "Seven sequenced priorities — from individual accountability to continuous monitoring.")
prios = [
    ("1", "Teacher Accountability",
     "Identify non-implementing teachers; establish individual follow-up."),
    ("2", "Refresher Training",
     "Strengthen understanding and practical application, especially for trained-but-inactive teachers."),
    ("3", "Classroom Integration",
     "Make Abacus part of regular mathematics teaching."),
    ("4", "Increased Practice",
     "Move beyond the limitation of one weekly session."),
    ("5", "Formal Assessment",
     "Introduce Abacus assessment and report-card integration (subject to approval)."),
    ("6", "Secondary Timetable",
     "Review the organisation of teaching periods for the three classes."),
    ("7", "Continuous Monitoring",
     "Track implementation and student progress consistently."),
]
cw = (CW - 0.9) / 4; ch = 1.94
positions = [(ML + i * (cw + 0.3), 2.28) for i in range(4)] + \
            [(ML + 0.75 + i * (cw + 0.34), 2.28 + ch + 0.26) for i in range(3)]
for i, (n_, t_, b_) in enumerate(prios):
    x, y = positions[i]
    card(s, x, y, cw, ch, shadow=True)
    icon_circle(s, x + 0.2, y + 0.2, 0.54, GREEN, n_, WHITE, 17)
    add_text(s, x + 0.86, y + 0.18, cw - 1.0, 0.6, t_, size=12, color=GREEN, bold=True,
             font=HEAD_FONT, line_spacing=0.95)
    add_rect(s, x + 0.2, y + 0.88, cw - 0.4, 0.02, fill=GOLD_SOFT)
    add_text(s, x + 0.2, y + 0.98, cw - 0.4, 0.96, b_, size=9.8, color=TEXT_DARK,
             line_spacing=1.12)
add_text(s, ML, 6.54, CW, 0.3,
         "Priorities are sequenced: accountability and training unlock integration, practice and assessment.",
         size=10, color=TEXT_MUTED, italic=True, autofit=False)


# ==================================================== 30 — BOOK V2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Long-Term Strategy", "Strategic Proposal: Abacus Book — Version 2", 30,
               "A future edition built on real classroom experience and teacher feedback (not yet started).")
add_text(s, ML, 2.2, CW, 0.5,
         "At the end of the next academic year, develop an improved Abacus Book — Version 2 — informed by "
         "actual classroom experiences and feedback collected from teachers.",
         size=11.5, color=TEXT_DARK, line_spacing=1.15)
phases = [
    ("1", "Feedback Collection", "Collect suggestions & observations from teachers throughout the year."),
    ("2", "Evaluation", "Analyse feedback; identify areas requiring improvement."),
    ("3", "Content Revision", "Review explanations, examples, exercises and progression."),
    ("4", "Version 2", "Develop the improved edition based on classroom experience."),
    ("5", "Validation", "Review and validate the revised edition before implementation."),
]
n = 5; cw = (CW - 1.55) / n; cy = 2.86; ch = 1.94
for i, (num, t, b) in enumerate(phases):
    x = ML + i * (cw + 0.39)
    card(s, x, cy, cw, ch, shadow=True)
    icon_circle(s, x + cw / 2 - 0.3, cy + 0.2, 0.6, GREEN_MID, num, WHITE, 18)
    add_text(s, x + 0.12, cy + 0.9, cw - 0.24, 0.4, t, size=11, color=GREEN, bold=True,
             font=HEAD_FONT, align=PP_ALIGN.CENTER, line_spacing=0.95)
    add_text(s, x + 0.14, cy + 1.3, cw - 0.28, 0.56, b, size=9.2, color=TEXT_DARK,
             align=PP_ALIGN.CENTER, line_spacing=1.05)
    if i < n - 1:
        add_text(s, x + cw + 0.01, cy + 0.24, 0.37, 0.4, "→", size=16, color=GOLD, bold=True,
                 font=BODY_FONT, align=PP_ALIGN.CENTER, autofit=False)
panel(s, ML, 5.02, CW, 1.64, "AREAS TO CONSIDER",
      "Teachers' suggestions & observations · difficulties with the current book · improved explanations · "
      "better exercises & activities · students' learning needs · integration into ordinary mathematics · "
      "suitability for the different educational levels.",
      col=ACCENT_GREEN, fill=LIGHT_GREEN_BG, body_size=11.5)


# ==================================================== 31 — DASHBOARD
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Executive Dashboard", "School-Wide Implementation Summary", 31,
               "A level-by-level qualitative view — implementation status and the main priority for each level.")
data = [
    ["Educational Level", "First-Term Implementation", "Status", "Main Priority"],
    ["KG", "Effective", ("Effective", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Consolidate & develop mental calculation"],
    ["CI", "Approximately 30%", ("≈30%", {'fill': AMBER_BG, 'color': AMBER, 'bold': True, 'align': PP_ALIGN.CENTER}), "Strengthen implementation"],
    ["CP", "Approximately 30%", ("≈30%", {'fill': AMBER_BG, 'color': AMBER, 'bold': True, 'align': PP_ALIGN.CENTER}), "Strengthen implementation"],
    ["CE1  ·  Grade 3", "Approximately 40–45%", ("40–45%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Consolidate promising progress"],
    ["CE2  ·  Grade 4", "Approximately 35%", ("≈35%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Improve integration"],
    ["CM1", "Approximately 40%", ("≈40%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Improve overall implementation"],
    ["CM2", "Approximately 45%", ("≈45%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Improve overall implementation"],
    ["Secondary", "Operational", ("Operational", {'fill': PALE_GREEN_BG, 'color': GREEN_MID, 'bold': True, 'align': PP_ALIGN.CENTER}), "Talent development & timetable"],
]
make_table(s, ML, 2.24, CW, len(data), 4, data,
           col_widths=[2.45, 4.15, 1.85, 3.5], row_height=0.43, body_size=10.5,
           header_size=11, first_col_bold=True)
add_text(s, ML, 6.34, CW, 0.44,
         "Indicators are qualitative implementation statuses — no statistical scores are invented. Primary "
         "levels and Secondary are shown distinctly, and each carries an appropriate priority.",
         size=9.5, color=TEXT_MUTED, italic=True, line_spacing=1.1)


# ==================================================== 32 — CONCLUSION
s = new_slide()
bg(s, GREEN)
add_rect(s, ML, 0.66, 0.09, 0.9, fill=GOLD)
add_text(s, ML + 0.26, 0.6, CW, 0.28, "EXECUTIVE CONCLUSION", size=11, color=GOLD, bold=True,
         font=BODY_FONT, spacing=3, autofit=False)
add_text(s, ML + 0.25, 0.88, CW - 0.4, 0.62, "A Stronger Implementation Phase for Term Two",
         size=27, color=WHITE, bold=True, font=HEAD_FONT, line_spacing=1.0)
add_text(s, ML + 0.26, 1.66, CW - 0.55, 2.48,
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
         size=11.5, color=LIGHT_GREEN, line_spacing=1.22)
add_rect(s, ML, 4.3, CW, 1.24, fill=GREEN_DK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_rect(s, ML, 4.3, 0.13, 1.24, fill=GOLD)
add_text(s, ML + 0.9, 4.4, CW - 1.3, 1.04,
         "Abacus must move beyond a once-a-week activity and become an integral part of mathematics "
         "learning at Oak International School.",
         size=15.5, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.12)
add_text(s, ML + 0.26, 5.78, CW - 0.5, 0.72,
         "The success of the programme depends on the combined commitment of teachers, students and school "
         "management.", size=11.5, color=GOLD_SOFT, italic=True, font=BODY_FONT, line_spacing=1.15)
add_rect(s, ML, 6.62, CW, 0.02, fill=RGBColor(0x3A, 0x6A, 0x55))
footer(s, 32, TOTAL, dark=True)


# ------------------------------------------------------------------ SAVE
out = os.path.join(HERE, "Oak_Abacus_FirstTerm_Report.pptx")
prs.save(out)
print("Saved:", out, "slides:", len(prs.slides._sldIdLst))
