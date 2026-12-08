# -*- coding: utf-8 -*-
"""
Oak International School — Abacus Programme
First Term Monitoring & Evaluation Report  (READABILITY EDITION)

Builds a fully editable 16:9 .pptx (39 slides) with the school's institutional
visual identity, sized for projection in a management meeting:

    main slide titles     30-34 pt
    cover title           46 pt
    divider headlines     40-44 pt
    section headings      21-24 pt
    body / bullets        17-20 pt
    tables                15.5-17 pt
    notes and footers     12.5-14 pt

Content that would have needed small type is spread over more slides instead
(class-by-class observations, the two-part implementation register, the action
plan and the school-wide dashboard each get their own slide).

Every text block is measured on the Calibri/Carlito + Georgia/Gelasio metric
pair, so nothing overflows its container in PowerPoint.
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
GREEN          = RGBColor(0x1B, 0x43, 0x32)
GREEN_DK       = RGBColor(0x12, 0x30, 0x24)
GREEN_MID      = RGBColor(0x2D, 0x6A, 0x4F)
ACCENT_GREEN   = RGBColor(0x52, 0xB7, 0x8A)
LIGHT_GREEN    = RGBColor(0x95, 0xD5, 0xB2)
GOLD           = RGBColor(0xC9, 0xA2, 0x27)
GOLD_SOFT      = RGBColor(0xE6, 0xD9, 0xA8)
GOLD_DARK      = RGBColor(0x6B, 0x53, 0x0F)
NEUTRAL        = RGBColor(0xF4, 0xF6, 0xF3)
CARD_WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK      = RGBColor(0x22, 0x2A, 0x25)
TEXT_MUTED     = RGBColor(0x53, 0x5C, 0x56)
WHITE          = RGBColor(0xFF, 0xFF, 0xFF)
LINE_SOFT      = RGBColor(0xDD, 0xE3, 0xDD)
AMBER          = RGBColor(0xC8, 0x7A, 0x13)
AMBER_BG       = RGBColor(0xFB, 0xEF, 0xD8)
AMBER_DEEP     = RGBColor(0xB0, 0x63, 0x0C)
AMBER_DEEP_BG  = RGBColor(0xF9, 0xE3, 0xC6)
RED_BG         = RGBColor(0xF7, 0xE4, 0xE1)
RED            = RGBColor(0xB4, 0x3A, 0x2E)
LIGHT_GREEN_BG = RGBColor(0xE3, 0xF3, 0xEA)
PALE_GREEN_BG  = RGBColor(0xDD, 0xEA, 0xE3)

HEAD_FONT = "Georgia"
BODY_FONT = "Calibri"

# ------------------------------------------------------------------ TYPE SCALE
T_COVER_TITLE   = 46
T_TITLE         = 30        # main slide titles (shrinks only if a title is long)
T_KICKER        = 12.5
T_SUBTITLE      = 15
T_SECTION       = 22        # card / panel headings
T_CARD_HEAD     = 17        # small caps panel kickers
T_BODY          = 19        # bullets and running text
T_BODY_SMALL    = 17.5
T_TABLE         = 16.5
T_TABLE_HEAD    = 16.5
T_NOTE          = 13.5
T_FOOTER        = 12.5

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
ML = 0.62
MR = 0.62
CW = 13.333 - ML - MR            # 12.093
TOP = 2.06                       # first content line under the header
BOT = 6.95                       # last usable content line
LOGO = os.path.join(HERE, "assets", "OIS_SHIELD.png")

TOTAL = 33

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]


# ------------------------------------------------------------------ MEASURE
def block_h(text, font, size, w_in, line_spacing=1.0, bold=False, italic=False):
    if not text:
        return 0.0
    lines = _wrap(text, font, bold, italic, size, max(0.2, w_in) * 72.0)
    return len(lines) * size * 1.2 * line_spacing / 72.0


def line_w(text, font, size, bold=False, italic=False):
    return _metrics(font, bold, italic, size, text)[0] / 72.0


def fit_single(text, font, size, w_in, bold=False, italic=False, min_size=10.0):
    s = size
    while s > min_size and line_w(text, font, s, bold, italic) > w_in:
        s -= 0.5
    return s


def fit(text, font, size, w_in, h_in, line_spacing=1.0, bold=False, italic=False,
        min_size=12.5):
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
        al = sp.makeelement(qn('a:alpha'), {'val': '30000'})
        cl.append(al); sh.append(cl); eff.append(sh); sp.append(eff)
    return shp


def card(slide, x, y, w, h, fill=CARD_WHITE, line=LINE_SOFT, shadow=True,
         line_w=1.25):
    return add_rect(slide, x, y, w, h, fill=fill, line=line, line_w=line_w,
                    shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=shadow)


def add_pic(slide, path, x, y, w=None, h=None):
    kw = {}
    if w is not None: kw['width'] = Inches(w)
    if h is not None: kw['height'] = Inches(h)
    return slide.shapes.add_picture(path, Inches(x), Inches(y), **kw)


def set_char_spacing(run, pts):
    rPr = run._r.get_or_add_rPr()
    el = rPr.find(qn('a:spc'))
    if el is not None:
        rPr.remove(el)
    spc = rPr.makeelement(qn('a:spc'), {})
    spcPts = spc.makeelement(qn('a:spcPts'), {'val': str(int(pts * 100))})
    spc.append(spcPts); rPr.append(spc)


def add_text(slide, x, y, w, h, text, size, color=TEXT_DARK, bold=False,
             italic=False, align=PP_ALIGN.LEFT, font=BODY_FONT,
             anchor=MSO_ANCHOR.TOP, line_spacing=1.0, spacing=None,
             autofit=True, min_size=12.5):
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
    add_text(slide, ML, 7.09, 9.6, 0.26,
             "Oak International School  ·  Abacus Programme — First Term M&E Report",
             size=T_FOOTER, color=c, font=BODY_FONT, autofit=False)
    add_text(slide, 13.333 - MR - 1.8, 7.09, 1.8, 0.26, f"{idx:02d} / {total:02d}",
             size=T_FOOTER, color=c, font=BODY_FONT, align=PP_ALIGN.RIGHT, autofit=False)


def content_header(slide, kicker, title, idx, subtitle=None, total=TOTAL):
    add_rect(slide, ML, 0.5, 0.1, 0.84, fill=GOLD)
    add_text(slide, ML + 0.28, 0.46, CW - 1.6, 0.3, kicker.upper(), size=T_KICKER,
             color=GOLD, bold=True, font=BODY_FONT, spacing=2, autofit=False)
    add_text(slide, ML + 0.27, 0.76, CW - 1.3, 0.58, title,
             size=fit_single(title, HEAD_FONT, T_TITLE, CW - 1.4, bold=True),
             color=GREEN, bold=True, font=HEAD_FONT, line_spacing=0.96)
    if subtitle:
        add_text(slide, ML + 0.28, 1.42, CW - 0.6, 0.34, subtitle, size=T_SUBTITLE,
                 color=TEXT_MUTED, italic=True, font=BODY_FONT)
    add_rect(slide, ML, 1.86, CW, 0.022, fill=GOLD_SOFT)
    footer(slide, idx, total)


def add_abacus(slide, l, t, w, h, frame_color, beam_color, bead_color):
    """Editable abacus built from native shapes; beads never leave the frame."""
    add_rect(slide, l, t, w, h, fill=NEUTRAL, line=frame_color, line_w=2.5,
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
    u_pad = (upper_zone - 2 * bead_h) / 2.0 * 0.55
    for k in range(2):
        by = beam_top - (k + 1) * bead_h - u_pad * (k + 1) * 0.5
        for rx in rod_x:
            add_rect(slide, rx - bead_w / 2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.75, shape=MSO_SHAPE.OVAL)
    l_pad = (lower_zone - 3 * bead_h) / 2.0 * 0.55
    for k in range(3):
        by = beam_bot + k * bead_h + l_pad * k * 0.5
        for rx in rod_x:
            add_rect(slide, rx - bead_w / 2, by, bead_w, bead_h, fill=bead_color,
                     line=frame_color, line_w=0.75, shape=MSO_SHAPE.OVAL)


def status_pill(slide, x, y, w, h, label, bg_color, text_color=WHITE, size=15):
    shp = add_rect(slide, x, y, w, h, fill=bg_color, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    tf = shp.text_frame; tf.word_wrap = True
    tf.margin_left = Pt(4); tf.margin_right = Pt(4)
    tf.margin_top = Pt(0); tf.margin_bottom = Pt(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label; f = r.font
    f.size = Pt(size); f.bold = True; f.name = BODY_FONT; f.color.rgb = text_color
    return shp


def icon_circle(slide, x, y, d, fill, symbol, sym_color=WHITE, sym_size=18):
    c = add_rect(slide, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL, shadow=False)
    tf = c.text_frame; tf.word_wrap = False
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = symbol; f = r.font
    f.size = Pt(sym_size); f.bold = True; f.name = BODY_FONT; f.color.rgb = sym_color
    return c


def check_icon(slide, x, y, d=0.4, color=ACCENT_GREEN):
    return icon_circle(slide, x, y, d, color, "✓", WHITE, 17)


def cross_icon(slide, x, y, d=0.4, color=RED):
    return icon_circle(slide, x, y, d, color, "✕", WHITE, 16)


def bullet_h(items, size, w, gap, font=BODY_FONT, bold=False):
    total = 0.0
    for it in items:
        text, lvl = it if isinstance(it, tuple) else (it, 0)
        ind = 0.34 if lvl == 0 else 0.62
        total += block_h(text, font, size - (1.5 if lvl else 0),
                         w - ind, 1.08, bold) + gap / 72.0
    return total


def fit_bullets(items, size, w, h, gap, font=BODY_FONT, min_size=12.5, grow=False):
    s = size
    if grow:
        s = size
        while s > min_size and bullet_h(items, s, w, gap, font) > h:
            s -= 0.25
        return s
    while s > min_size and bullet_h(items, s, w, gap, font) > h:
        s -= 0.25
    return s


def bullet_list(slide, x, y, w, h, items, size=T_BODY, color=TEXT_DARK, gap=9,
                bullet="▪", bcolor=ACCENT_GREEN, font=BODY_FONT, line_spacing=1.08,
                autofit=True, min_size=13.0, anchor=MSO_ANCHOR.TOP, grow=False):
    if autofit:
        size = fit_bullets(items, size, w, h, gap, font, min_size, grow)
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    first = True
    for it in items:
        text, lvl = it if isinstance(it, tuple) else (it, 0)
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(gap); p.line_spacing = line_spacing; p.level = lvl
        mar = 0.34 if lvl == 0 else 0.66
        hang = 0.34 if lvl == 0 else 0.32
        pPr = p._pPr if p._pPr is not None else p._p.get_or_add_pPr()
        pPr.set('marL', str(int(mar * 914400)))
        pPr.set('indent', str(int(-hang * 914400)))
        rb = p.add_run(); rb.text = bullet + '  '
        rb.font.size = Pt(size); rb.font.color.rgb = (bcolor if lvl == 0 else GOLD)
        rb.font.name = font; rb.font.bold = True
        rt = p.add_run(); rt.text = text
        rt.font.size = Pt(size - (1.5 if lvl else 0)); rt.font.color.rgb = color
        rt.font.name = font
    return tb


def progress_bar(slide, x, y, w, h, pct, track=LINE_SOFT, fill=ACCENT_GREEN):
    add_rect(slide, x, y, w, h, fill=track, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    if pct is not None:
        fw = max(w * pct / 100.0, 0.1)
        add_rect(slide, x, y, fw, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE)


def style_cell(cell, text, size=11, bold=False, color=TEXT_DARK, fill=None,
               align=PP_ALIGN.LEFT, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE):
    cell.vertical_anchor = anchor
    cell.margin_left = Pt(7); cell.margin_right = Pt(7)
    cell.margin_top = Pt(4); cell.margin_bottom = Pt(4)
    cell.fill.solid(); cell.fill.fore_color.rgb = (fill if fill else WHITE)
    tf = cell.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text; f = r.font
    f.size = Pt(size); f.bold = bold; f.color.rgb = color; f.name = font


def make_table(slide, x, y, w, rows, cols, data, col_widths=None,
               header_fill=GREEN, header_color=WHITE, body_size=T_TABLE,
               row_height=0.5, header_size=T_TABLE_HEAD, header_height=0.46,
               first_col_bold=False):
    h = header_height + row_height * (rows - 1)
    gtbl = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = gtbl.table
    if col_widths:
        total = sum(col_widths)
        for i, cwv in enumerate(col_widths):
            tbl.columns[i].width = Inches(w * cwv / total)
    for r in range(rows):
        tbl.rows[r].height = Inches(header_height if r == 0 else row_height)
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
    add_abacus(slide, 9.7, 4.05, 2.8, 2.55, GREEN_DK, GOLD, LIGHT_GREEN)
    add_text(slide, 9.95, 0.35, 2.7, 2.3, num, size=110, color=GREEN_MID, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT, autofit=False)
    add_text(slide, 0.92, 1.36, 8.0, 0.3, f"PART {num}", size=14, color=GOLD,
             bold=True, font=BODY_FONT, spacing=4, autofit=False)
    add_rect(slide, 0.94, 1.78, 1.6, 0.045, fill=GOLD)
    tsize = min(fit_single(ln, HEAD_FONT, 44, 8.1, bold=True)
                for ln in title_lines.split("\n"))
    add_text(slide, 0.9, 2.02, 8.2, 2.12, title_lines, size=tsize, color=WHITE, bold=True,
             font=HEAD_FONT, line_spacing=1.02)
    add_text(slide, 0.92, 4.26, 7.9, 1.15, subtitle, size=16.5, color=LIGHT_GREEN,
             font=BODY_FONT, line_spacing=1.2)
    add_rect(slide, 0.94, 5.72, 3.2, 0.045, fill=GOLD)
    footer(slide, idx, TOTAL, dark=True)


def panel_title(slide, x, y, text, color=GREEN, size=T_CARD_HEAD, spacing=1.6, w=None):
    w = w if w is not None else (13.333 - MR - x)
    add_text(slide, x, y, w, 0.32, text, size=size, color=color, bold=True,
             font=BODY_FONT, spacing=spacing, autofit=False)


def panel(slide, x, y, w, h, title, body, col=GOLD, body_color=TEXT_DARK,
          fill=CARD_WHITE, body_size=T_BODY, bold=False):
    """Card with a coloured spine, a small-caps title and a balanced body block."""
    card(slide, x, y, w, h, fill=fill, line=col)
    add_rect(slide, x, y + 0.14, 0.12, h - 0.28, fill=col)
    panel_title(slide, x + 0.36, y + 0.16, title, col, size=T_CARD_HEAD)
    top = y + 0.6
    add_text(slide, x + 0.36, top, w - 0.72, y + h - 0.2 - top, body,
             size=body_size, color=body_color, line_spacing=1.18, bold=bold,
             anchor=MSO_ANCHOR.MIDDLE)


def panel_bullets(slide, x, y, w, h, title, items, col=GOLD, body_size=T_BODY,
                  gap=8, bcolor=None, title_color=None):
    card(slide, x, y, w, h, line=col)
    add_rect(slide, x, y + 0.14, 0.12, h - 0.28, fill=col)
    panel_title(slide, x + 0.36, y + 0.16, title, title_color or col, size=T_CARD_HEAD)
    top = y + 0.58
    bullet_list(slide, x + 0.36, top, w - 0.72, y + h - 0.22 - top, items,
                size=body_size, bcolor=bcolor or col, gap=gap,
                anchor=MSO_ANCHOR.MIDDLE)


def note(slide, y, text, color=TEXT_MUTED, size=T_NOTE, italic=True, h=0.34):
    add_text(slide, ML, y, CW, h, text, size=size, color=color, italic=italic,
             font=BODY_FONT, line_spacing=1.12)


def stat_card(slide, x, y, w, h, label, value, desc, col, bgc):
    card(slide, x, y, w, h, fill=bgc, line=LINE_SOFT)
    add_rect(slide, x, y + 0.16, 0.1, h - 0.32, fill=col)
    add_text(slide, x + 0.28, y + 0.16, w - 0.46, 0.34, label, size=16, color=GREEN,
             bold=True, font=HEAD_FONT, autofit=False)
    add_text(slide, x + 0.28, y + 0.52, w - 0.46, 0.46, value,
             size=fit_single(value, HEAD_FONT, 26, w - 0.5, bold=True), color=col,
             bold=True, font=HEAD_FONT, autofit=False)
    add_text(slide, x + 0.28, y + 0.94, w - 0.46, h - 1.04, desc, size=13.5,
             color=TEXT_MUTED, font=BODY_FONT, line_spacing=1.1)


# ==================================================== 01 — COVER
s = new_slide()
bg(s, GREEN)
add_rect(s, 0.4, 0.4, 12.53, 6.7, fill=None, line=GOLD, line_w=1.0,
         shape=MSO_SHAPE.ROUNDED_RECTANGLE)

im = Image.open(LOGO); ar = im.width / im.height
lh = 1.16; lw = lh * ar
add_pic(s, LOGO, 0.92, 0.66, w=lw, h=lh)
add_text(s, 0.92 + lw + 0.3, 0.9, 6.8, 0.36, "OAK INTERNATIONAL SCHOOL", size=17,
         color=GOLD, bold=True, font=BODY_FONT, spacing=5, anchor=MSO_ANCHOR.MIDDLE,
         autofit=False)
add_text(s, 0.92 + lw + 0.3, 1.3, 6.8, 0.32, "Mathematics Programme · Institutional Reporting",
         size=13, color=LIGHT_GREEN, font=BODY_FONT, autofit=False)

LY = 2.16
TITLE_W = 7.7
tsize = min(fit_single("ABACUS", HEAD_FONT, T_COVER_TITLE, TITLE_W, bold=True),
            fit_single("PROGRAMME", HEAD_FONT, T_COVER_TITLE, TITLE_W, bold=True))
add_text(s, 0.9, LY, TITLE_W, 0.84, "ABACUS", size=tsize, color=WHITE, bold=True,
         font=HEAD_FONT, line_spacing=0.95, autofit=False)
add_text(s, 0.9, LY + 0.84, TITLE_W, 0.84, "PROGRAMME", size=tsize, color=WHITE, bold=True,
         font=HEAD_FONT, line_spacing=0.95, autofit=False)
add_rect(s, 0.92, 3.94, 2.6, 0.05, fill=GOLD)
add_text(s, 0.92, 4.1, TITLE_W, 0.44, "FIRST TERM MONITORING & EVALUATION REPORT",
         size=fit_single("FIRST TERM MONITORING & EVALUATION REPORT", HEAD_FONT, 21,
                         TITLE_W, bold=True),
         color=LIGHT_GREEN, font=HEAD_FONT, autofit=False)
add_text(s, 0.92, 4.64, 7.75, 0.4,
         "Student Progress  ·  Teacher Implementation  ·  Challenges  ·  Strategic Priorities for Term Two",
         size=13, color=GOLD_SOFT, italic=True, font=BODY_FONT, autofit=False)

add_rect(s, 0.92, 5.5, 4.3, 0.022, fill=RGBColor(0x3A, 0x6A, 0x55))
add_text(s, 0.92, 5.64, 3.2, 0.26, "PREPARED BY", size=12.5, color=GOLD, bold=True,
         font=BODY_FONT, spacing=2.5, autofit=False)
add_text(s, 0.92, 5.9, 6.4, 0.36, "Sadikou Moukodim", size=17, color=WHITE,
         bold=True, font=BODY_FONT, autofit=False)
add_text(s, 0.92, 6.32, 3.2, 0.26, "DATE", size=12.5, color=GOLD, bold=True,
         font=BODY_FONT, spacing=2.5, autofit=False)
add_text(s, 0.92, 6.56, 6.4, 0.3, "8 December 2026", size=14, color=WHITE,
         font=BODY_FONT, autofit=False)
add_text(s, 0.92 + 4.9, 6.56, 4.0, 0.3, "Confidential — Internal Management Report",
         size=12.5, color=LIGHT_GREEN, font=BODY_FONT, italic=True, autofit=False,
         align=PP_ALIGN.RIGHT)

add_abacus(s, 9.1, 2.15, 3.3, 3.95, GREEN_DK, GOLD, LIGHT_GREEN)


# ==================================================== 02 — PROGRAMME SNAPSHOT
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Executive Overview", "First-Term Programme Snapshot", 2,
               "A level-by-level view across the whole school, from Early Years to Secondary.")
add_text(s, ML, TOP - 0.02, CW, 0.66,
         "The first term established the Abacus Mathematics Programme across every educational level. "
         "All figures below are programme-implementation estimates, not student examination results.",
         size=T_BODY_SMALL, color=TEXT_DARK, line_spacing=1.18)
levels = [
    ("KG", "Effective", "Skills established", ACCENT_GREEN, LIGHT_GREEN_BG),
    ("CI", "≈ 30%", "Foundation forming", AMBER, AMBER_BG),
    ("CP", "≈ 30%", "Familiarity growing", AMBER, AMBER_BG),
    ("CE1 · Grade 3", "40–45%", "Both streams engaged", GREEN_MID, LIGHT_GREEN_BG),
    ("CE2 · Grade 4", "≈ 35%", "Encouraging progress", GREEN_MID, LIGHT_GREEN_BG),
    ("CM1", "≈ 40%", "Strongest in English", GREEN_MID, LIGHT_GREEN_BG),
    ("CM2", "≈ 45%", "Strongest in English", GREEN_MID, LIGHT_GREEN_BG),
    ("Secondary", "Operational", "Talent development", GREEN, PALE_GREEN_BG),
]
cw = (CW - 0.72) / 4; ch = 1.5
for i, (lv, stt, desc, col, bgc) in enumerate(levels):
    r = i // 4; c = i % 4
    x = ML + c * (cw + 0.24); y = 2.92 + r * (ch + 0.22)
    stat_card(s, x, y, cw, ch, lv, stt, desc, col, bgc)
add_rect(s, ML, 6.34, CW, 0.6, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.28, 6.34, CW - 0.56, 0.6,
         "Overall verdict:  encouraging foundations, but limited practice frequency and uneven teacher "
         "implementation must be addressed in Term Two.",
         size=15.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE,
         line_spacing=1.05)


# ==================================================== 03 — OBJECTIVES
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Scope & Method", "Programme Objectives & Evaluation Framework", 3,
               "Five dimensions assessed through classroom observation, teacher review and progress evidence.")
dims = [
    ("1", "Student Learning", "Acquisition and development of Abacus skills across levels.", ACCENT_GREEN),
    ("2", "Teacher Practice", "Understanding of methodology and classroom implementation.", GREEN_MID),
    ("3", "Curriculum Integration", "Embedding Abacus within regular mathematics lessons.", GOLD),
    ("4", "Operations & Organisation", "Scheduling, frequency and structural constraints.", AMBER),
    ("5", "Strategy & Priorities", "Recommendations and measurable Term-Two actions.", GREEN),
]
cw = (CW - 0.8) / 5; cy = TOP + 0.16; ch = 2.6
for i, (n, t, b, col) in enumerate(dims):
    x = ML + i * (cw + 0.2)
    card(s, x, cy, cw, ch)
    icon_circle(s, x + cw / 2 - 0.38, cy + 0.22, 0.76, col, n, WHITE, 22)
    add_text(s, x + 0.1, cy + 1.1, cw - 0.2, 0.78, t, size=17, color=GREEN, bold=True,
             font=HEAD_FONT, align=PP_ALIGN.CENTER, line_spacing=0.98)
    add_text(s, x + 0.14, cy + 1.84, cw - 0.28, 0.72, b, size=13.5, color=TEXT_DARK,
             align=PP_ALIGN.CENTER, line_spacing=1.12)
panel(s, ML, 5.24, CW, 1.62, "A KEY DISTINCTION",
      "Having Abacus books, or having attended training, does NOT demonstrate effective implementation. "
      "This evaluation separates availability, training, actual classroom practice and student outcomes.",
      col=GOLD, body_size=17)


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


def early_card(x, label, est, est_col, est_bg, skills, note_text):
    cw = 5.85; cy = TOP + 0.1; ch = 3.9
    card(s, x, cy, cw, ch)
    add_rect(s, x, cy, cw, 0.64, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x + 0.26, cy, cw - 0.5, 0.64, label, size=21, color=WHITE, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    status_pill(s, x + 0.26, cy + 0.78, 2.75, 0.42, est, est_bg,
                AMBER if est_col == AMBER else GREEN, 14)
    add_text(s, x + 0.26, cy + 1.32, cw - 0.5, 0.32, "Students can now:", size=16,
             color=GOLD, bold=True, font=BODY_FONT, autofit=False)
    bullet_list(s, x + 0.26, cy + 1.7, cw - 0.5, 1.44, skills, size=17, gap=7)
    add_rect(s, x + 0.26, cy + 3.24, cw - 0.52, 0.52, fill=est_bg,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x + 0.42, cy + 3.24, cw - 0.84, 0.52, note_text, size=13.5,
             color=AMBER if est_col == AMBER else GREEN, bold=True, font=BODY_FONT,
             anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)


early_card(ML, "KG Classes", "Effective implementation", GREEN, LIGHT_GREEN_BG,
           ["Count using the Abacus", "Identify and recognise the beads",
            "Manipulate the beads correctly", "Perform basic additions"],
           "Priority: consolidate skills and introduce mental Abacus.")
early_card(ML + 6.24, "CI Classes", "≈ 30% estimated", AMBER, AMBER_BG,
           ["Count confidently", "Identify the beads",
            "Manipulate the Abacus", "Perform basic additions"],
           "Priority: continue support to develop understanding & use.")
add_rect(s, ML, 6.32, CW, 0.6, fill=GREEN_MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.28, 6.32, CW - 0.56, 0.6,
         "KEY MESSAGE:  practical skills are developing, but students need more structured practice "
         "and progression towards mental calculation.",
         size=15, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.05)


# ==================================================== 06 — CM1/CM2 ENGLISH
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary School — English-Speaking", "CM1 & CM2 English: Positive Implementation", 6,
               "These classes demonstrate practices that can serve as examples for other teachers.")


def en_card(x, label, est, body):
    cw = 5.85; cy = TOP + 0.14; ch = 2.86
    card(s, x, cy, cw, ch, line=ACCENT_GREEN)
    add_rect(s, x, cy + 0.16, 0.12, ch - 0.32, fill=ACCENT_GREEN)
    check_icon(s, x + 0.32, cy + 0.26, 0.46, ACCENT_GREEN)
    add_text(s, x + 0.94, cy + 0.24, cw - 1.1, 0.5, label, size=21, color=GREEN,
             bold=True, font=HEAD_FONT, autofit=False)
    status_pill(s, x + 0.94, cy + 0.84, 1.5, 0.4, est, ACCENT_GREEN, WHITE, 14)
    add_text(s, x + 0.34, cy + 1.42, cw - 0.68, 1.32, body, size=16.5, color=TEXT_DARK,
             line_spacing=1.22)


en_card(ML, "CM1 English", "≈ 40%",
        "The teacher makes good use of the Abacus programme and integrates it into classroom activities. "
        "Students participate actively and are regularly exposed to Abacus learning.")
en_card(ML + 6.24, "CM2 English", "≈ 45%",
        "The teacher also demonstrates good programme implementation. The programme is actively used and "
        "students are involved in the learning process.")
panel(s, ML, 5.3, CW, 1.6, "WHY THIS MATTERS",
      "English-speaking CM1 and CM2 show what effective integration looks like: frequent, purposeful use "
      "within ordinary lessons. This practice should be documented and shared with teachers who are not "
      "yet implementing the programme consistently.",
      col=GOLD, body_size=15.5)


# ==================================================== 07 — CM1/CM2 FRENCH
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary School — French-Speaking", "CM1 & CM2 French: A Significant Gap", 7,
               "The programme is rarely used, a concern given that teachers have previously been trained.")


def fr_card(x, label, est, body):
    cw = 5.85; cy = TOP + 0.14; ch = 2.86
    card(s, x, cy, cw, ch, line=RED)
    add_rect(s, x, cy + 0.16, 0.12, ch - 0.32, fill=RED)
    cross_icon(s, x + 0.32, cy + 0.26, 0.46, RED)
    add_text(s, x + 0.94, cy + 0.24, cw - 1.1, 0.5, label, size=21, color=RED,
             bold=True, font=HEAD_FONT, autofit=False)
    status_pill(s, x + 0.94, cy + 0.84, 2.6, 0.4, est, RED, WHITE, 13)
    add_text(s, x + 0.34, cy + 1.42, cw - 0.68, 1.32, body, size=16.5, color=TEXT_DARK,
             line_spacing=1.22)


fr_card(ML, "CM1 French", "Significant concern",
        "The Abacus programme is rarely used. In practice, its implementation is almost non-existent, "
        "despite the availability of materials and prior training.")
fr_card(ML + 6.24, "CM2 French", "Significant concern",
        "The situation is similar: the teacher does not regularly use the programme. The gap raises "
        "questions about the transfer of training into classroom practice.")
panel(s, ML, 5.3, CW, 1.6, "CRITICAL EVALUATION",
      "The issue is not the availability of books or materials. The fundamental problem is the effective "
      "integration of Abacus into everyday mathematics teaching, and the translation of previous "
      "training into routine classroom practice.",
      col=RED, fill=RED_BG, body_size=15.5)


# ==================================================== 08 — EN vs FR
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Comparative Assessment", "Primary School — English vs French", 8,
               "A clear, evidence-based contrast in how the programme is used across language streams.")
cw = 5.95; cy = TOP + 0.14; ch = 3.3
card(s, ML, cy, cw, ch, line=ACCENT_GREEN)
add_rect(s, ML, cy, cw, 0.62, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.26, cy, cw - 0.5, 0.62, "English-Speaking · CM1 / CM2", size=18,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, ML + 0.26, cy + 0.8, 2.55, 0.42, "GOOD IMPLEMENTATION", ACCENT_GREEN, WHITE, 13.5)
bullet_list(s, ML + 0.26, cy + 1.38, cw - 0.52, 1.76,
            ["Programme actively used in lessons", "Integrated into classroom activities",
             "Students participate and are exposed regularly", "Practices worth replicating school-wide"],
            size=16.5, bcolor=ACCENT_GREEN, gap=8)
x2 = ML + 6.14
card(s, x2, cy, cw, ch, line=RED)
add_rect(s, x2, cy, cw, 0.62, fill=RED, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2 + 0.26, cy, cw - 0.5, 0.62, "French-Speaking · CM1 / CM2", size=18,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, x2 + 0.26, cy + 0.8, 3.15, 0.42, "VERY LIMITED IMPLEMENTATION", RED, WHITE, 12.5)
bullet_list(s, x2 + 0.26, cy + 1.38, cw - 0.52, 1.76,
            ["Programme rarely used in practice", "Implementation almost non-existent",
             "Prior training not translating to class", "Significant concern requiring follow-up"],
            size=16.5, bcolor=RED, gap=8)
add_rect(s, ML + 5.45, cy + 1.2, 0.86, 0.86, fill=GOLD, shape=MSO_SHAPE.OVAL)
add_text(s, ML + 5.45, cy + 1.2, 0.86, 0.86, "VS", size=17, color=WHITE, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
panel(s, ML, 5.52, CW, 1.36, "READING THIS COMPARISON",
      "No percentages are invented here. The contrast is qualitative and based on classroom observation: "
      "consistent integration in one stream, a pronounced gap in the other.",
      col=GOLD, body_size=14)


# ==================================================== 09 — ESTIMATES
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Measured Reality", "First-Term Implementation Estimates by Level", 9,
               "Estimated implementation by level — programme estimates, not student exam results.")
est = [
    ("KG", None, "Effective implementation", ACCENT_GREEN, LIGHT_GREEN_BG),
    ("CI", 30, "≈ 30%", AMBER, AMBER_BG),
    ("CP", 30, "≈ 30%", AMBER, AMBER_BG),
    ("CE1 (Grade 3)", 42.5, "40–45%", GREEN_MID, LIGHT_GREEN_BG),
    ("CE2 (Grade 4)", 35, "≈ 35%", GREEN_MID, LIGHT_GREEN_BG),
    ("CM1", 40, "≈ 40%", GREEN_MID, LIGHT_GREEN_BG),
    ("CM2", 45, "≈ 45%", GREEN_MID, LIGHT_GREEN_BG),
    ("Secondary", None, "Operational", GREEN, PALE_GREEN_BG),
]
card(s, ML, 2.08, CW, 4.16)
ry = 2.26; rh = 0.42; gap = 0.045
barx = ML + 2.55; barw = CW - 2.55 - 2.55; lblx = ML + CW - 2.4
for i, (lv, pct, lab, col, bgc) in enumerate(est):
    y = ry + i * (rh + gap)
    if i % 2 == 0:
        add_rect(s, ML + 0.16, y - 0.03, CW - 0.32, rh + 0.06, fill=RGBColor(0xF8, 0xFA, 0xF8))
    add_text(s, ML + 0.32, y, 2.15, rh, lv, size=15.5, color=GREEN, bold=True,
             font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    progress_bar(s, barx, y + 0.09, barw, 0.24, pct,
                 track=RGBColor(0xE8, 0xEC, 0xE8), fill=col)
    status_pill(s, lblx, y + 0.02, 2.2, 0.41, lab, col,
                GREEN_MID if col in (PALE_GREEN_BG, LIGHT_GREEN_BG) else WHITE, 14)
for tick in (0, 25, 50, 75, 100):
    tx = barx + barw * tick / 100.0
    add_text(s, tx - 0.45, 5.96, 0.9, 0.24, f"{tick}%", size=12.5, color=TEXT_MUTED,
             align=PP_ALIGN.CENTER, autofit=False)
add_rect(s, ML, 6.3, CW, 0.6, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.28, 6.3, CW - 0.56, 0.6,
         "KG is already effective and Secondary is operational. The CE1 range (40–45%) is preserved as "
         "supplied. None of these figures are examination scores.",
         size=13.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE,
         line_spacing=1.05)


# ==================================================== 10 — FOUNDATION
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Context", "First-Term Analysis: Foundation & Familiarisation", 10,
               "Term One served two purposes: introduce the programme and build genuine understanding.")
card(s, ML, TOP + 0.1, 5.85, 3.16)
add_rect(s, ML, TOP + 0.1, 5.85, 0.6, fill=GREEN)
add_text(s, ML + 0.26, TOP + 0.1, 5.4, 0.6, "What Term One achieved", size=19, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.3, TOP + 0.88, 5.25, 2.28,
            ["Introduction of Abacus across all educational levels",
             "Foundational understanding of the system and its tools",
             "Bead identification and manipulation in Early Years and Primary",
             "First use of the four operations with Abacus"],
            size=15.5, bcolor=ACCENT_GREEN, gap=7)
card(s, ML + 6.24, TOP + 0.1, 5.85, 3.16)
add_rect(s, ML + 6.24, TOP + 0.1, 5.85, 0.6, fill=AMBER)
add_text(s, ML + 6.5, TOP + 0.1, 5.4, 0.6, "What remains incomplete", size=19, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 6.54, TOP + 0.88, 5.25, 2.28,
            ["Familiarisation is not the same as implementation",
             "Practice frequency remains one session per week",
             "Weak integration into ordinary mathematics lessons",
             "Mental calculation still under development"],
            size=15.5, bcolor=AMBER, gap=7)
panel(s, ML, 5.52, CW, 1.38, "THE CENTRAL FINDING",
      "Students have been introduced to Abacus and in many classes understand how it works. What is not "
      "yet consistent is regular practice and the deliberate use of Abacus inside mathematics lessons.",
      col=GOLD, body_size=16)


# ==================================================== 11 — CE1
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary — Dedicated Analysis", "CE1 — Grade 3", 11,
               "Estimated implementation 40–45% · a promising and encouraging evolution.")
card(s, ML, TOP + 0.1, 6.5, 4.0, line=GREEN_MID)
add_rect(s, ML, TOP + 0.1, 6.5, 0.7, fill=GREEN_MID)
add_text(s, ML + 0.28, TOP + 0.1, 6.0, 0.7, "CE1 — Grade 3", size=21, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, ML + 0.28, TOP + 0.98, 1.95, 0.44, "40–45%", GREEN_MID, WHITE, 15)
add_text(s, ML + 2.4, TOP + 0.98, 3.9, 0.44, "Estimated implementation", size=13,
         color=TEXT_MUTED, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.28, TOP + 1.46, 5.96, 2.36,
            ["Both English- and French-speaking teachers use the programme",
             "The evolution is promising and student progress is encouraging",
             "New and returning students must understand how Abacus works",
             "Abacus must progressively be integrated into ordinary maths"],
            size=15.5, bcolor=ACCENT_GREEN, gap=7)
add_rect(s, ML + 6.75, TOP + 0.1, 5.34, 4.0, fill=LIGHT_GREEN_BG)
add_abacus(s, ML + 7.6, TOP + 0.34, 3.6, 2.72, GREEN_MID, GOLD, ACCENT_GREEN)
add_text(s, ML + 6.95, TOP + 3.2, 4.94, 0.7,
         "Positive indicator: both language streams are actively engaged — a strong base to build on.",
         size=15, color=GREEN, bold=True, font=BODY_FONT, align=PP_ALIGN.CENTER, line_spacing=1.12)


# ==================================================== 12 — CE2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Primary — Dedicated Analysis", "CE2 — Grade 4", 12,
               "Estimated implementation ≈ 35% · encouraging progression that must be consolidated.")
card(s, ML, TOP + 0.1, 6.5, 4.0, line=GREEN_MID)
add_rect(s, ML, TOP + 0.1, 6.5, 0.7, fill=GREEN_MID)
add_text(s, ML + 0.28, TOP + 0.1, 6.0, 0.7, "CE2 — Grade 4", size=21, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
status_pill(s, ML + 0.28, TOP + 0.98, 1.7, 0.44, "≈ 35%", GREEN_MID, WHITE, 15)
add_text(s, ML + 2.15, TOP + 0.98, 4.1, 0.44, "Estimated implementation", size=13,
         color=TEXT_MUTED, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.28, TOP + 1.46, 5.96, 2.36,
            ["Both English- and French-speaking teachers use the programme",
             "Student progression is encouraging",
             "Students must strengthen their understanding of Abacus",
             "Integration into regular mathematics must keep improving"],
            size=16.5, bcolor=ACCENT_GREEN, gap=16)
add_rect(s, ML + 6.75, TOP + 0.1, 5.34, 4.0, fill=LIGHT_GREEN_BG)
add_abacus(s, ML + 7.6, TOP + 0.34, 3.6, 2.72, GREEN_MID, GOLD, ACCENT_GREEN)
add_text(s, ML + 6.95, TOP + 3.2, 4.94, 0.7,
         "Priority: consolidate understanding and strengthen classroom integration.",
         size=15, color=GREEN, bold=True, font=BODY_FONT, align=PP_ALIGN.CENTER, line_spacing=1.12)


# ==================================================== 13 — DIVIDER 2
s = new_slide()
divider(s, "2", "Teacher Implementation\n& Operational Challenges",
        "Individual accountability, practice frequency and the secondary-school timetable — and the "
        "training that must follow.", 13)


# ==================================================== 14 — OBSERVATIONS 1/2
OBS = [
    ("KG", "Effective", "Counting, bead recognition, manipulation and basic addition in place.",
     "Introduce mental Abacus"),
    ("CI", "≈ 30%", "Practical skills forming; understanding still fragile.",
     "Structured weekly practice"),
    ("CP", "≈ 30%", "Basic familiarity; irregular use in lessons.",
     "Strengthen teacher use"),
    ("CE1 · Grade 3", "40–45%", "Both language streams engaged; promising progress.",
     "Integrate into maths lessons"),
    ("CE2 · Grade 4", "≈ 35%", "Encouraging; understanding still consolidating.",
     "Deepen understanding"),
]


def obs_table(rows, start_idx, title, idx, sub, note_text):
    s_ = new_slide()
    bg(s_, NEUTRAL)
    content_header(s_, "Class-by-Class Evidence", title, idx, sub)
    data = [[("Class / Level", {}), ("Estimated Implementation", {'align': PP_ALIGN.CENTER}),
             ("Observation", {}), ("Term-Two Priority", {})]]
    for cls, est_, obs, pri in rows:
        fill = LIGHT_GREEN_BG if "Effective" in est_ or "40" in est_ or "35" in est_ or "45" in est_ or "40" in est_ else AMBER_BG
        col = GREEN if fill == LIGHT_GREEN_BG else AMBER
        data.append([(cls, {'bold': True}),
                     (est_, {'fill': fill, 'color': col, 'bold': True, 'align': PP_ALIGN.CENTER}),
                     obs, pri])
    make_table(s_, ML, TOP + 0.02, CW, len(data), 4, data,
               col_widths=[1.85, 2.55, 5.0, 2.7], row_height=0.7,
               header_height=0.44, body_size=15.5, header_size=15.5, first_col_bold=True)
    note(s_, 6.34, note_text)
    return s_


obs_table(OBS, ML, "Class Observations — Early Years & Primary", 14,
          "Observation summary across all levels, part one: one line of evidence and one priority per class.",
          "Estimates describe programme implementation in each class; they are not student examination scores.")
obs_table([
    ("CM1 · English", "≈ 40%", "Teacher integrates Abacus into classroom activities regularly.",
     "Document as model practice"),
    ("CM1 · French", "Very limited", "Programme rarely used despite training and materials.",
     "Follow-up and refresher"),
    ("CM2 · English", "≈ 45%", "Active use of the programme with genuine involvement.",
     "Share practice school-wide"),
    ("CM2 · French", "Very limited", "Training has not translated into routine practice.",
     "Accountability and support"),
    ("Secondary", "Operational", "Four operations in use; differentiated support for new students.",
     "Resolve timetable constraint"),
], 2, "Class Observations — Upper Primary & Secondary", 15,
    "Part two of the observation summary across all levels: the English / French contrast continues.",
    "Observations summarise classroom evidence gathered during Term One.")


# ==================================================== 16 — REGISTER 1/2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Accountability", "Teacher Implementation Register — Part 1", 16,
               "Five named teachers, four distinct situations. The register records what is observed.")
rows1 = [
    [("Teacher", {}), ("Class", {}), ("Training", {}), ("Implementation Status", {}),
     ("Observation", {}), ("Monitoring Action (Term Two)", {})],
    [("Miss Esther", {'bold': True}), "TBC", "Trained",
     ("Good implementation", {'fill': LIGHT_GREEN_BG, 'color': GREEN_MID, 'bold': True}),
     "Uses Abacus regularly; students practise confidently.",
     "Model teacher; lead a demonstration."],
    [("Miss Ada", {'bold': True}), "TBC", "Trained",
     ("Understands but does not integrate Abacus into mathematics",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Sound understanding; Abacus taught separately from maths.",
     "Fortnightly observation; co-plan a lesson."],
    [("Miss Patience", {'bold': True}), "TBC", "Trained",
     ("Understands but does not integrate Abacus into mathematics",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Confident with the tool; maths continues without Abacus.",
     "Fortnightly observation; joint planning."],
    [("Miss Amanda", {'bold': True}), "TBC", "Trained",
     ("Inconsistent implementation",
      {'fill': AMBER_DEEP_BG, 'color': AMBER_DEEP, 'bold': True}),
     "Practice varies week to week; used only occasionally.",
     "Weekly practice log; minimum weekly routine."],
    [("Mr Edmond", {'bold': True}), "Grade 5 · French", "Trained",
     ("Practises Abacus but does not integrate it properly into mathematics",
      {'fill': GOLD_SOFT, 'color': GOLD_DARK, 'bold': True}),
     "Sessions take place; links to the syllabus remain weak.",
     "Guided planning; observe an integrated lesson."],
]
make_table(s, ML, TOP - 0.02, CW, len(rows1), 6, rows1,
           col_widths=[1.5, 1.25, 0.92, 3.2, 2.62, 2.58], row_height=0.8,
           header_height=0.58, body_size=14.5, header_size=14.5, first_col_bold=True)
note(s, 6.74, "Editable register: confirm each teacher's class and names for Teachers A–F, then update the "
              "monitoring actions as evidence is collected.")


# ==================================================== 17 — REGISTER 2/2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Accountability", "Individual Implementation Register — Part 2", 17,
               "French-speaking classes: the distinction between understanding, practising and implementing.")
rows2 = [
    [("Teacher", {}), ("Class / Stream", {}), ("Implementation Status", {}),
     ("Observation", {}), ("Monitoring Action (Term Two)", {})],
    [("Teacher A", {'color': TEXT_MUTED}), "Grade 5 · French",
     ("Understands Abacus but does not practise it",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Understanding confirmed; no regular practice observed.",
     "Weekly practice log; monthly observation."],
    [("Teacher B", {'color': TEXT_MUTED}), "Grade 5 · French",
     ("Shows little or no willingness to practise",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "Repeated follow-up has not produced practice.",
     "Coordinator meeting; written commitment."],
    [("Teacher C", {'color': TEXT_MUTED}), "Grade 6 · French",
     ("Understands Abacus but does not practise it",
      {'fill': AMBER_BG, 'color': AMBER, 'bold': True}),
     "Method understood; Abacus absent from maths lessons.",
     "Weekly practice log; peer observation."],
    [("Teacher D", {'color': TEXT_MUTED}), "Grade 6 · French",
     ("Little or no willingness to implement (particularly Grade 6)",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "Implementation absent; the Grade 6 gap is the most pronounced.",
     "Management review; refresher training."],
    [("Teacher E", {'color': TEXT_MUTED}), "CP · French",
     ("Does not implement Abacus",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "No Abacus activity observed; materials available but unused.",
     "Introductory refresher; fortnightly monitoring."],
    [("Teacher F", {'color': TEXT_MUTED}), "CP · French",
     ("Does not implement Abacus",
      {'fill': RED_BG, 'color': RED, 'bold': True}),
     "Class follows the standard mathematics scheme only.",
     "Introductory refresher; fortnightly monitoring."],
]
make_table(s, ML, TOP - 0.04, CW, len(rows2), 5, rows2,
           col_widths=[1.55, 1.4, 3.35, 2.8, 2.9], row_height=0.56,
           header_height=0.58, body_size=14.5, header_size=14.5, first_col_bold=True)
legend = [("Good implementation", LIGHT_GREEN_BG, GREEN_MID),
          ("Understands, not integrating", AMBER_BG, AMBER),
          ("Practises, not integrating", GOLD_SOFT, GOLD_DARK),
          ("Inconsistent", AMBER_DEEP_BG, AMBER_DEEP),
          ("No willingness / not implementing", RED_BG, RED)]
add_text(s, ML, 6.76, 0.9, 0.3, "LEGEND", size=12.5, color=TEXT_MUTED, bold=True,
         font=BODY_FONT, spacing=1.5, autofit=False)
lx = ML + 0.95
for label, bgc, fgc in legend:
    w = line_w(label, BODY_FONT, 12.5) + 0.56
    add_rect(s, lx, 6.81, 0.24, 0.24, fill=bgc, line=fgc, line_w=1.0,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, lx + 0.33, 6.72, w - 0.36, 0.36, label, size=12.5, color=TEXT_MUTED,
             font=BODY_FONT, autofit=False)
    lx += w + 0.1


# ==================================================== 18 — TRAINING
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Capacity Building", "Teacher Training & Accountability", 18,
               "Training has taken place; the task now is to convert it into routine classroom practice.")
panel_bullets(s, ML, TOP + 0.06, 4.5, 2.56, "WHY TRAINING IS NOT ENOUGH",
              ["Training is not implementation",
               "Previous training has not translated into routine practice",
               "Refresher training must be practical and classroom-based"],
              col=AMBER, body_size=14, gap=8)
card(s, ML + 4.72, TOP + 0.06, 7.37, 2.56)
add_rect(s, ML + 4.72, TOP + 0.06, 7.37, 0.58, fill=GREEN)
add_text(s, ML + 4.98, TOP + 0.06, 6.9, 0.58, "Accountability cycle, applied every month", size=17,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
cycle = [("1", "Observe", "Classroom observation against agreed indicators."),
         ("2", "Record", "Practice log and register updated with evidence."),
         ("3", "Support", "Coaching, model lessons and co-planning."),
         ("4", "Review", "Monthly review with management; actions escalate.")]
ccw = (7.37 - 0.5 - 0.45) / 4
for i, (n, t, b) in enumerate(cycle):
    x = ML + 4.98 + i * (ccw + 0.15)
    icon_circle(s, x, TOP + 0.82, 0.46, GREEN_MID, n, WHITE, 15)
    add_text(s, x + 0.56, TOP + 0.82, ccw - 0.5, 0.46, t, size=15, color=GREEN, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    add_text(s, x, TOP + 1.34, ccw, 1.18, b, size=12.5, color=TEXT_DARK, line_spacing=1.16)

panel_title(s, ML, 5.02, "REFRESHER TRAINING — TERM TWO DESIGN", GOLD, size=T_CARD_HEAD)
card(s, ML, 5.36, CW, 1.54)
tri = [("Trained & implementing", ACCENT_GREEN, LIGHT_GREEN_BG,
        "Consolidate; use as demonstration teachers and mentors."),
       ("Trained, not implementing", AMBER, AMBER_BG,
        "Priority group: practical refresher, co-planning, observed practice."),
       ("Not yet trained", TEXT_MUTED, RGBColor(0xEC, 0xEF, 0xEC),
        "Foundation training before any expectation of implementation.")]
tcw = (CW - 0.7) / 3
for i, (t, col, bgc, b) in enumerate(tri):
    x = ML + 0.2 + i * (tcw + 0.15)
    add_rect(s, x, 5.48, tcw - 0.15, 1.3, fill=bgc, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_rect(s, x, 5.48, 0.09, 1.3, fill=col)
    add_text(s, x + 0.24, 5.58, tcw - 0.5, 0.3, t.upper(), size=12.5, color=col, bold=True,
             font=BODY_FONT, spacing=1.2, autofit=False)
    add_text(s, x + 0.24, 5.9, tcw - 0.5, 0.8, b, size=13, color=TEXT_DARK, line_spacing=1.14)


# ==================================================== 19 — WEEKLY PERIODS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Programme Limitation", "Primary: Insufficient Weekly Periods", 19,
               "In primary school, Abacus is taught only once a week — insufficient for its objectives.")
card(s, ML, TOP + 0.08, 5.0, 3.98)
panel_title(s, ML + 0.34, TOP + 0.26, "CURRENT PRACTICE", AMBER, size=14)
add_text(s, ML + 0.3, TOP + 0.56, 4.4, 1.32, "1×", size=72, color=AMBER, bold=True, font=HEAD_FONT,
         align=PP_ALIGN.CENTER, autofit=False)
add_text(s, ML + 0.3, TOP + 1.76, 4.4, 0.44, "per week", size=22, color=GREEN, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, autofit=False)
add_text(s, ML + 0.4, TOP + 2.3, 4.2, 0.92,
         "A single weekly session does not provide enough exposure for continuous development and mastery.",
         size=14.5, color=TEXT_DARK, align=PP_ALIGN.CENTER, line_spacing=1.16)
dx = ML + 0.4; dw = 0.76; gp = 0.14
for i, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"]):
    x = dx + i * (dw + gp); active = (i == 2)
    add_rect(s, x, TOP + 3.24, dw, 0.46, fill=(ACCENT_GREEN if active else CARD_WHITE),
             line=(ACCENT_GREEN if active else LINE_SOFT), line_w=1.25,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, x, TOP + 3.24, dw, 0.46, d, size=12.5, color=(WHITE if active else TEXT_MUTED),
             bold=active, font=BODY_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
             autofit=False)
rx = ML + 5.35; rw = CW - 5.35
panel_title(s, rx, TOP + 0.1, "WHY FREQUENCY MATTERS", GREEN, size=14)
bullet_list(s, rx, TOP + 0.5, rw, 1.9,
            ["Students need more regular opportunities to practise",
             "Skills require frequent consolidation",
             "One session cannot ensure continuous development",
             "The programme must not remain an isolated weekly activity"],
            size=17, bcolor=AMBER, gap=15)
panel_bullets(s, rx, 4.62, rw, 2.22, "RECOMMENDATIONS",
              ["Increase the frequency of Abacus practice",
               "Integrate techniques into ordinary mathematics lessons",
               "Apply Abacus when teaching operations, and monitor it"],
              col=GOLD, body_size=16, gap=8, title_color=GOLD)


# ==================================================== 20 — SECONDARY
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary School", "Secondary Implementation & Progress", 20,
               "The programme is operational; students use Abacus for the four operations.")
card(s, ML, TOP + 0.1, 5.0, 3.95, line=GREEN_MID)
add_rect(s, ML, TOP + 0.1, 5.0, 0.64, fill=GREEN_MID)
add_text(s, ML + 0.24, TOP + 0.1, 4.5, 0.64, "Current Status: Operational", size=18,
         color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
check_icon(s, ML + 0.32, TOP + 0.94, 0.42, ACCENT_GREEN)
add_text(s, ML + 0.86, TOP + 0.94, 3.9, 0.42, "Programme actively running", size=15.5,
         font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
panel_title(s, ML + 0.32, TOP + 1.56, "ADVANCED OPERATIONS IN USE", GOLD, size=13.5)
bullet_list(s, ML + 0.32, TOP + 1.94, 4.3, 1.9,
            ["Large-number addition", "Subtraction", "Multiplication", "Division"],
            size=17, bcolor=ACCENT_GREEN, gap=11)
rx = ML + 5.3; rw = CW - 5.3
panel_title(s, rx, TOP + 0.1, "OBSERVATIONS", GREEN, size=14)
bullet_list(s, rx, TOP + 0.5, rw, 2.1,
            ["Students actively use Abacus techniques",
             "Teachers integrate them into regular mathematics",
             "This represents positive, measurable progress",
             "A strong area of implementation to build upon"],
            size=17, bcolor=ACCENT_GREEN, gap=10)
panel(s, rx, 4.92, rw, 1.92, "BALANCED VIEW",
      "Secondary implementation should not be portrayed as unsuccessful. Its achievements are real; the "
      "remaining limitation is organisational, not a lack of commitment.",
      col=GOLD, body_size=16)


# ==================================================== 21 — NEW & RETURNING
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Differentiated Support", "New & Returning Students", 21,
               "The secondary programme takes different student starting points into account.")
card(s, ML, TOP + 0.1, 5.85, 4.1, line=ACCENT_GREEN)
add_rect(s, ML, TOP + 0.1, 5.85, 0.66, fill=ACCENT_GREEN)
add_text(s, ML + 0.26, TOP + 0.1, 5.3, 0.66, "New Students", size=20, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, ML + 0.26, TOP + 0.9, 5.33, 0.72,
         "Separated from returning students for a one-month refresher and familiarisation period:",
         size=14.5, color=TEXT_DARK, bold=True, line_spacing=1.14)
bullet_list(s, ML + 0.26, TOP + 1.72, 5.33, 2.3,
            ["Introduced to the Abacus system", "Receive refresher instruction",
             "Mathematics exercises accompany the Abacus learning",
             "Understanding is strengthened before progressing further"],
            size=16, bcolor=ACCENT_GREEN, gap=9)
x2 = ML + 6.24
card(s, x2, TOP + 0.1, 5.85, 4.1, line=GREEN_MID)
add_rect(s, x2, TOP + 0.1, 5.85, 0.66, fill=GREEN_MID)
add_text(s, x2 + 0.26, TOP + 0.1, 5.3, 0.66, "Returning Students", size=20, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, x2 + 0.26, TOP + 0.9, 5.33, 0.72,
         "Organised separately and continue with the established programme:",
         size=14.5, color=TEXT_DARK, bold=True, line_spacing=1.14)
bullet_list(s, x2 + 0.26, TOP + 1.72, 5.33, 2.3,
            ["Continue with the established programme", "Progress through its implementation activities",
             "Build on prior Abacus experience", "Advance towards more complex calculations"],
            size=16, bcolor=GREEN_MID, gap=12)
note(s, 6.5, "This differentiation shows that the secondary programme adapts to varied student starting points.")


# ==================================================== 22 — TALENT
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Talent Development", "Developing Mathematical Talent", 22,
               "Abacus builds computational ability, with particular strength at Grade 7 and Grade 9.")


def talent_card(x, grade, body):
    cw = 5.85; cy = TOP + 0.1; ch = 2.7
    card(s, x, cy, cw, ch, line=GOLD)
    add_rect(s, x, cy + 0.16, 0.12, ch - 0.32, fill=GOLD)
    icon_circle(s, x + 0.32, cy + 0.28, 0.72, GOLD, grade.replace("Grade ", ""), WHITE, 22)
    add_text(s, x + 1.2, cy + 0.28, cw - 1.4, 0.72, grade, size=20, color=GREEN,
             bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    add_text(s, x + 0.34, cy + 1.2, cw - 0.68, 1.3, body, size=16, color=TEXT_DARK,
             line_spacing=1.22)


talent_card(ML, "Grade 7",
            "Students use Abacus techniques to perform increasingly complex calculations, strengthening "
            "numerical fluency and computational confidence at a pivotal stage.")
talent_card(ML + 6.24, "Grade 9",
            "Advanced application of Abacus supports higher-order mathematical reasoning, preparing students "
            "for demanding problem-solving and examination tasks.")
panel(s, ML, 5.28, CW, 1.6, "WHY IT MATTERS",
      "Abacus contributes to developing mathematical talent and computational ability. Students apply the "
      "methodology to progressively more complex calculations; Grade 7 and Grade 9 remain the strongest "
      "examples of advanced use.",
      col=ACCENT_GREEN, fill=LIGHT_GREEN_BG, body_size=16)


# ==================================================== 23 — EXAMINATIONS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Secondary — Assessment", "Examinations & Report-Sheet Integration", 23,
               "Assessments measure mathematical understanding using Abacus as the calculation methodology.")
card(s, ML, TOP + 0.1, 6.6, 4.0, line=GREEN_MID)
add_rect(s, ML, TOP + 0.1, 6.6, 0.62, fill=GREEN_MID)
add_text(s, ML + 0.26, TOP + 0.1, 6.1, 0.62, "Examination Arrangements", size=19, color=WHITE,
         bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
bullet_list(s, ML + 0.28, TOP + 0.92, 6.04, 3.0,
            ["Students sit examinations involving calculations performed with Abacus techniques",
             "Examinations are based on mathematics, using Abacus as the methodology",
             "Results are intended for inclusion in the academic report sheets",
             "Not a test of bead manipulation, but a measure of mathematical competence"],
            size=16, bcolor=ACCENT_GREEN, gap=14)
rx = ML + 6.85; rw = CW - 6.85
card(s, rx, TOP + 0.1, rw, 4.0, fill=LIGHT_GREEN_BG)
panel_title(s, rx + 0.3, TOP + 0.3, "WHAT THE ASSESSMENT MEASURES", GREEN, size=13.5)
bullet_list(s, rx + 0.3, TOP + 0.76, rw - 0.6, 3.0,
            ["Mathematical understanding", "Accuracy", "Calculation skills",
             "Application of Abacus techniques"],
            size=19, bcolor=GREEN_MID, gap=26)
note(s, 6.5, "The goal is to evaluate genuine mathematical ability supported by Abacus, not rote manipulation.")


# ==================================================== 24 — TIMETABLE
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Organisational Constraint", "Secondary Timetable Challenge", 24,
               "One teaching period is allocated to three classes on the same day.")
px = ML + 0.1; py = 3.16
add_rect(s, px, py, 2.4, 1.1, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_text(s, px, py, 2.4, 1.1, "1 Allocated\nAbacus Period", size=14, color=WHITE, bold=True,
         font=HEAD_FONT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.02,
         autofit=False)
add_rect(s, px + 2.4, py + 0.48, 0.62, 0.14, fill=GOLD)
classes = ["Class A", "Class B", "Class C"]
bx = px + 3.12; bw = 2.3; bh = 0.74; by0 = 2.42
for i, c in enumerate(classes):
    by = by0 + i * 0.94
    add_rect(s, bx, by, bw, bh, fill=CARD_WHITE, line=AMBER, line_w=1.75,
             shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s, bx, by, bw, bh, c, size=16, color=AMBER, bold=True, font=HEAD_FONT,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
    add_rect(s, px + 3.04, by + bh / 2 - 0.025, 0.18, 0.05, fill=GOLD)
rx = bx + bw + 0.45; rw = 13.333 - MR - rx
panel_title(s, rx, TOP + 0.1, "WHY THIS IS A PROBLEM", AMBER, size=14)
bullet_list(s, rx, TOP + 0.5, rw, 2.4,
            ["Insufficient attention to each class", "Limited meaningful practice time",
             "Difficulty supporting students individually", "Hard to maintain effective sessions",
             "Slow progression through the programme"],
            size=16.5, bcolor=AMBER, gap=8)
panel(s, ML, 5.6, CW, 1.32, "RECOMMENDATIONS FOR SECONDARY",
      "Review period allocation · provide more dedicated time per class · improve session organisation · "
      "continue integrating techniques. Implementation is effective; organisation must improve.",
      col=GREEN_MID, body_size=14)


# ==================================================== 25 — CHALLENGES
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Synthesis", "Key Implementation Challenges", 25,
               "Eight challenges, organised into three categories for clearer management action.")
cats = [
    ("PEDAGOGICAL", GREEN, ["Mental calculation still under development in KG and CI",
                            "Insufficient integration into regular mathematics lessons"]),
    ("TEACHER IMPLEMENTATION", AMBER, ["Inconsistent teacher engagement",
                                       "Limited use in French-speaking CM1 and CM2",
                                       "Training not consistently translated into practice"]),
    ("ORGANISATIONAL", GOLD, ["Only one weekly Abacus session",
                              "Secondary timetable constrains three classes",
                              "Need for systematic monitoring and accountability"]),
]
cw = (CW - 0.8) / 3; cy = TOP + 0.06; ch = 4.2
for i, (t, col, items) in enumerate(cats):
    x = ML + i * (cw + 0.4)
    card(s, x, cy, cw, ch, line=col)
    add_rect(s, x, cy, cw, 0.66, fill=col)
    add_text(s, x + 0.26, cy, cw - 0.5, 0.66, t, size=16.5, color=WHITE, bold=True,
             font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, spacing=1, autofit=False)
    bullet_list(s, x + 0.28, cy + 0.84, cw - 0.56, ch - 1.02, items, size=17,
                bcolor=col, gap=16, anchor=MSO_ANCHOR.MIDDLE)

note(s, 6.5, "These challenges are interconnected: organisational limits and teacher practice both shape "
             "what students ultimately learn.")


# ==================================================== 26 — REPORT CARDS
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Strategic Proposal", "Abacus Assessment on Report Cards", 26,
               "A Term-Two priority, subject to management approval: give Abacus formal weight.")
add_rect(s, ML, 2.02, CW, 0.72, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.28, 2.02, CW - 0.56, 0.72,
         "PROPOSAL:  formally assess Abacus and include it on students' academic report cards.",
         size=16, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE,
         line_spacing=1.04)


def benefit_col(x, title, items, col):
    cw = 5.85; cy = 2.9; ch = 1.94
    card(s, x, cy, cw, ch, line=col)
    add_rect(s, x, cy + 0.14, 0.12, ch - 0.28, fill=col)
    add_text(s, x + 0.34, cy + 0.2, cw - 0.56, 0.36, title, size=17, color=GREEN,
             bold=True, font=HEAD_FONT, autofit=False)
    bullet_list(s, x + 0.34, cy + 0.6, cw - 0.68, 1.26, items, size=15, bcolor=col, gap=5)


benefit_col(ML, "Benefits for Students",
            ["Greater seriousness and commitment", "Regular practice",
             "Recognition of progress", "Increased motivation"], ACCENT_GREEN)
benefit_col(ML + 6.24, "Benefits for Teachers",
            ["Greater responsibility", "More consistent implementation",
             "Better integration into ordinary maths", "Stronger accountability"], GREEN_MID)
panel(s, ML, 5.0, CW, 1.86, "PROPOSED ASSESSMENT CRITERIA  (adapted per level)",
      "Understanding of Abacus principles · bead identification and manipulation · accuracy in "
      "calculations · speed and fluency · mental calculation where appropriate · application of Abacus "
      "in mathematics. Criteria must reflect the skills actually taught at each level.",
      col=GOLD, body_size=15)


# ==================================================== 27 — DIVIDER 3
s = new_slide()
divider(s, "3", "Strategy &\nTerm-Two Roadmap",
        "From accountability to assessment — a measurable plan for stronger implementation in the "
        "second term.", 27)


# ==================================================== 28 — TERM TWO SHIFT
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Strategic Shift", "Term Two: From Foundation to Implementation", 28,
               "The second term must shift decisively from familiarisation to practical integration.")
cw = 5.85; cy = TOP + 0.1; ch = 3.2
card(s, ML, cy, cw, ch, line=AMBER)
add_rect(s, ML, cy, cw, 0.62, fill=AMBER, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.26, cy, cw - 0.5, 0.62, "FIRST TERM", size=18, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, ML + 0.26, cy + 0.72, cw - 0.5, 0.34, "Foundation & Familiarisation", size=15,
         color=AMBER, bold=True, font=BODY_FONT, autofit=False)
bullet_list(s, ML + 0.26, cy + 1.14, cw - 0.52, 1.86,
            ["Heavy focus on understanding the system",
             "Foundational learning and bead manipulation",
             "Introduction of the basic operations",
             "Full integration not yet achieved in all classes"],
            size=15, bcolor=AMBER, gap=7)
x2 = ML + 6.24
card(s, x2, cy, cw, ch, line=ACCENT_GREEN)
add_rect(s, x2, cy, cw, 0.62, fill=ACCENT_GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, x2 + 0.26, cy, cw - 0.5, 0.62, "SECOND TERM", size=18, color=WHITE, bold=True,
         font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, autofit=False)
add_text(s, x2 + 0.26, cy + 0.72, cw - 0.5, 0.34, "Implementation & Integration", size=15,
         color=ACCENT_GREEN, bold=True, font=BODY_FONT, autofit=False)
bullet_list(s, x2 + 0.26, cy + 1.14, cw - 0.52, 1.86,
            ["Abacus used within ordinary mathematics lessons",
             "Increased practice frequency",
             "Individual teacher accountability",
             "Formal assessment and report-card integration"],
            size=15, bcolor=ACCENT_GREEN, gap=7)
add_rect(s, ML, 5.66, CW, 1.02, fill=GREEN, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
add_text(s, ML + 0.32, 5.66, CW - 0.64, 1.02,
         "Term-Two priorities: strengthen implementation · integrate into mathematics · increase practice · "
         "improve accountability · organise refresher training · introduce assessment and report cards · "
         "improve the secondary timetable · monitor systematically.",
         size=14.5, color=WHITE, bold=True, font=BODY_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.14)


# ==================================================== 29 — ACTION PLAN
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Action Plan", "Term Two Action Plan", 29,
               "Each priority is linked to an action, an owner and an expected outcome.")
data = [
    ["Priority", "Recommended Action", "Owner", "Expected Outcome"],
    ["Teacher accountability", "Monitor individual implementation against the register", "Coordinator", "Greater responsibility"],
    ["Teacher development", "Targeted refresher training by implementation category", "Coordinator", "Improved competence"],
    ["Classroom integration", "Integrate Abacus into regular mathematics lessons", "Subject teachers", "Better integration"],
    ["Practice frequency", "Increase the number of weekly practice opportunities", "Timetabling", "Stronger mastery"],
    ["Formal assessment", "Introduce Abacus assessments at each level", "Coordinator", "Greater commitment"],
    ["Report cards", "Include Abacus assessment (subject to approval)", "Management", "Recognition of progress"],
    ["Secondary organisation", "Review the timetable allocation for the three classes", "Management", "More teaching time"],
    ["Monitoring", "Regular classroom observations and monthly review", "Coordinator", "Consistent implementation"],
]
make_table(s, ML, TOP - 0.04, CW, len(data), 4, data,
           col_widths=[2.35, 5.6, 1.9, 2.85], row_height=0.47,
           header_height=0.44, body_size=15.5, header_size=15.5, first_col_bold=True)
note(s, 6.66, "Every action is verifiable through the monitoring register and the monthly accountability review.")


# ==================================================== 30 — ROADMAP
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Roadmap", "Term Two Priority Roadmap", 30,
               "Seven sequenced priorities, from individual accountability to continuous monitoring.")
prios = [
    ("1", "Teacher Accountability", "Identify non-implementing teachers; establish individual follow-up."),
    ("2", "Refresher Training", "Practical refresher, especially for trained-but-inactive teachers."),
    ("3", "Classroom Integration", "Make Abacus part of regular mathematics teaching."),
    ("4", "Increased Practice", "Move beyond the limitation of one weekly session."),
    ("5", "Formal Assessment", "Introduce Abacus assessment and report-card integration."),
    ("6", "Secondary Timetable", "Review the teaching periods for the three classes."),
    ("7", "Continuous Monitoring", "Track implementation and student progress consistently."),
]
cw = (CW - 0.9) / 4; ch = 2.06
positions = [(ML + i * (cw + 0.3), TOP + 0.04) for i in range(4)] + \
            [(ML + 0.75 + i * (cw + 0.34), TOP + 0.04 + ch + 0.24) for i in range(3)]
for i, (n_, t_, b_) in enumerate(prios):
    x, y = positions[i]
    card(s, x, y, cw, ch)
    icon_circle(s, x + 0.2, y + 0.2, 0.58, GREEN, n_, WHITE, 19)
    add_text(s, x + 0.9, y + 0.18, cw - 1.05, 0.62, t_, size=15.5, color=GREEN, bold=True,
             font=HEAD_FONT, line_spacing=0.95)
    add_rect(s, x + 0.2, y + 0.9, cw - 0.4, 0.022, fill=GOLD_SOFT)
    add_text(s, x + 0.2, y + 0.98, cw - 0.4, 0.98, b_, size=13, color=TEXT_DARK,
             line_spacing=1.16)
note(s, 6.5, "Priorities are sequenced: accountability and training unlock integration, practice and assessment.")


# ==================================================== 31 — BOOK V2
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Long-Term Strategy", "Strategic Proposal: Abacus Book — Version 2", 31,
               "A future edition built on real classroom experience and teacher feedback (not yet started).")
add_text(s, ML, TOP, CW, 0.5,
         "At the end of the next academic year, develop an improved Abacus Book — Version 2 — informed by "
         "actual classroom experience and feedback collected from teachers.",
         size=16, color=TEXT_DARK, line_spacing=1.18)
phases = [
    ("1", "Feedback", "Collect suggestions from teachers through the year."),
    ("2", "Evaluation", "Analyse feedback; identify areas to improve."),
    ("3", "Content Revision", "Review explanations, examples, exercises."),
    ("4", "Version 2", "Develop the improved edition."),
    ("5", "Validation", "Review and validate before implementation."),
]
n = 5; cw = (CW - 1.55) / n; cy = 2.78; ch = 2.1
for i, (num, t, b) in enumerate(phases):
    x = ML + i * (cw + 0.39)
    card(s, x, cy, cw, ch)
    icon_circle(s, x + cw / 2 - 0.32, cy + 0.2, 0.64, GREEN_MID, num, WHITE, 19)
    add_text(s, x + 0.1, cy + 0.94, cw - 0.2, 0.42, t, size=14, color=GREEN, bold=True,
             font=HEAD_FONT, align=PP_ALIGN.CENTER, line_spacing=0.95)
    add_text(s, x + 0.16, cy + 1.32, cw - 0.32, 0.74, b, size=12.5, color=TEXT_DARK,
             align=PP_ALIGN.CENTER, line_spacing=1.1)
    if i < n - 1:
        add_text(s, x + cw + 0.01, cy + 0.26, 0.37, 0.4, "→", size=17, color=GOLD, bold=True,
                 font=BODY_FONT, align=PP_ALIGN.CENTER, autofit=False)
panel(s, ML, 5.14, CW, 1.64, "AREAS TO CONSIDER",
      "Teachers' suggestions and observations · difficulties with the current book · improved explanations · "
      "better exercises and activities · students' learning needs · integration into ordinary mathematics · "
      "suitability for the different educational levels.",
      col=ACCENT_GREEN, fill=LIGHT_GREEN_BG, body_size=15.5)


# ==================================================== 32 — DASHBOARD
s = new_slide()
bg(s, NEUTRAL)
content_header(s, "Executive Dashboard", "School-Wide Implementation Summary", 32,
               "A level-by-level view: implementation status and the main priority for each level.")
data = [
    ["Educational Level", "First-Term Implementation", "Status", "Main Priority"],
    ["KG", "Effective", ("Effective", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Consolidate, develop mental calculation"],
    ["CI", "Approximately 30%", ("≈ 30%", {'fill': AMBER_BG, 'color': AMBER, 'bold': True, 'align': PP_ALIGN.CENTER}), "Strengthen implementation"],
    ["CP", "Approximately 30%", ("≈ 30%", {'fill': AMBER_BG, 'color': AMBER, 'bold': True, 'align': PP_ALIGN.CENTER}), "Strengthen implementation"],
    ["CE1 · Grade 3", "Approximately 40–45%", ("40–45%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Consolidate promising progress"],
    ["CE2 · Grade 4", "Approximately 35%", ("≈ 35%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Improve integration"],
    ["CM1", "Approximately 40%", ("≈ 40%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Improve overall implementation"],
    ["CM2", "Approximately 45%", ("≈ 45%", {'fill': LIGHT_GREEN_BG, 'color': GREEN, 'bold': True, 'align': PP_ALIGN.CENTER}), "Improve overall implementation"],
    ["Secondary", "Operational", ("Operational", {'fill': PALE_GREEN_BG, 'color': GREEN_MID, 'bold': True, 'align': PP_ALIGN.CENTER}), "Talent development and timetable"],
]
make_table(s, ML, TOP + 0.02, CW, len(data), 4, data,
           col_widths=[2.45, 4.05, 1.95, 3.6], row_height=0.47,
           header_height=0.44, body_size=15.5, header_size=15.5, first_col_bold=True)
note(s, 6.6, "Indicators are qualitative implementation statuses; no statistical scores are invented.")


# ==================================================== 33 — CONCLUSION
s = new_slide()
bg(s, GREEN)
add_rect(s, ML, 0.62, 0.1, 0.86, fill=GOLD)
add_text(s, ML + 0.3, 0.56, CW, 0.32, "EXECUTIVE CONCLUSION", size=13, color=GOLD, bold=True,
         font=BODY_FONT, spacing=3, autofit=False)
add_text(s, ML + 0.28, 0.9, CW - 0.4, 0.6, "A Stronger Implementation Phase for Term Two",
         size=30, color=WHITE, bold=True, font=HEAD_FONT, line_spacing=1.0)
add_text(s, ML + 0.3, 1.66, CW - 0.7, 2.2,
         "The first term was an important foundation-building period for the Abacus programme at Oak "
         "International School. Implementation levels vary across classes, with promising developments in "
         "several areas and clear opportunities for improvement. The secondary programme has demonstrated "
         "strong operational progress, including differentiated support for new and returning students and "
         "the use of Abacus in more advanced calculations. The second term must focus more strongly on "
         "effective implementation, integration into ordinary mathematics lessons, teacher accountability, "
         "increased practice and formal student assessment. In the longer term, teachers' feedback will "
         "provide the foundation for Abacus Book Version 2.",
         size=15.5, color=LIGHT_GREEN, line_spacing=1.24)
add_rect(s, ML, 4.24, CW, 1.3, fill=GREEN_DK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, shadow=True)
add_rect(s, ML, 4.24, 0.14, 1.3, fill=GOLD)
add_text(s, ML + 0.9, 4.34, CW - 1.3, 1.1,
         "Abacus must move beyond a once-a-week activity and become an integral part of mathematics "
         "learning at Oak International School.",
         size=18, color=WHITE, bold=True, font=HEAD_FONT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.14)
add_text(s, ML + 0.3, 5.84, CW - 0.6, 0.62,
         "The success of the programme depends on the combined commitment of teachers, students and school "
         "management.", size=15, color=GOLD_SOFT, italic=True, font=BODY_FONT, line_spacing=1.16)
add_rect(s, ML, 6.62, CW, 0.022, fill=RGBColor(0x3A, 0x6A, 0x55))
footer(s, 33, TOTAL, dark=True)


# ------------------------------------------------------------------ SAVE
out = os.path.join(HERE, "Oak_Abacus_FirstTerm_Report.pptx")
prs.save(out)
print("Saved:", out, "slides:", len(prs.slides._sldIdLst))
