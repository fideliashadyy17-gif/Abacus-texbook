# -*- coding: utf-8 -*-
"""
render_lib.py — faithful local renderer for the Oak Abacus PPTX.

There is no LibreOffice/PowerPoint in this environment, so this module
re-implements the small PowerPoint feature subset used by build_pptx.py
(solid rectangles / rounded rectangles / ovals, pictures, text frames with
wrapping + autosize 'shrink text on overflow', and tables) on top of PIL.

It is used for two purposes:
  * visual QA renders of every slide (render_qa.py)
  * geometry / overflow audits that report real measured text extents.

Fonts: Carlito (metric-compatible with Calibri) and Gelasio (metric-compatible
with Georgia) are metric stand-ins for the deck's font stack.
"""
import os
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
EMU = 914400.0
PX_PER_IN = 200  # render resolution

FAMILY_FILES = {
    "Carlito": {
        (False, False): "carlito-latin-400-normal.ttf",
        (True, False): "carlito-latin-700-normal.ttf",
        (False, True): "carlito-latin-400-italic.ttf",
        (True, True): "carlito-latin-700-italic.ttf",
    },
    "Gelasio": {
        (False, False): "gelasio-latin-400-normal.ttf",
        (True, False): "gelasio-latin-700-normal.ttf",
        (False, True): "gelasio-latin-400-italic.ttf",
        (True, True): "gelasio-latin-700-italic.ttf",
    },
}
# PowerPoint substitution-ish fallbacks
ALIASES = {
    "calibri": "Carlito", "carlito": "Carlito", "georgia": "Gelasio",
    "gelasio": "Gelasio", "arial": "Carlito", "helvetica": "Carlito",
    "segoe ui": "Carlito", "times new roman": "Gelasio", "cambria": "Gelasio",
}

_font_cache = {}
_metrics = {}
_cmaps = {}
_DEJAVU = os.path.join(FONT_DIR, "DejaVuSans{}.ttf")


def _cmap_of(fp):
    cm = _cmaps.get(fp)
    if cm is None:
        tt = TTFont(fp, fontNumber=0, lazy=True)
        cm = set()
        for table in tt["cmap"].tables:
            try:
                cm.update(table.cmap.keys())
            except Exception:
                pass
        tt.close()
        _cmaps[fp] = cm
    return cm


def _has_glyph(fp, ch):
    return ord(ch) in _cmap_of(fp)


def fallback_path(bold):
    return _DEJAVU.format("-Bold" if bold else "")


def segments(text, family, bold, italic):
    """Split text into (chunk, font_file) runs, substituting for missing glyphs."""
    primary = font_path(family, bold, italic)
    fb = fallback_path(bold)
    out = []
    cur = ""
    cur_fp = primary
    for ch in text:
        if ch in " \u00a0\t" or _has_glyph(primary, ch):
            fp = primary
        else:
            fp = fb
        if fp == cur_fp:
            cur += ch
        else:
            if cur:
                out.append((cur, cur_fp))
            cur = ch
            cur_fp = fp
    if cur:
        out.append((cur, cur_fp))
    return out


def _font_at(fp, size_px):
    key = (fp, max(1, int(round(size_px))))
    f = _font_cache.get(key)
    if f is None:
        f = ImageFont.truetype(fp, key[1])
        _font_cache[key] = f
    return f


def measure_width(text, family, bold, italic, size_px):
    w = 0.0
    for chunk, fp in segments(text, family, bold, italic):
        w += _font_at(fp, size_px).getlength(chunk)
    return w


def draw_run(dr, xy, text, family, bold, italic, size_px, color):
    x, y = xy
    pdf = getattr(dr, "pdf_text", None)
    for chunk, fp in segments(text, family, bold, italic):
        if pdf is not None:
            x += pdf(x, y, chunk, fp, size_px, color)
        else:
            f = _font_at(fp, size_px)
            dr.text((x, y), chunk, font=f, fill=color)
            x += f.getlength(chunk)
    return x


def family_for(name):
    if not name:
        return "Carlito"
    return ALIASES.get(name.strip().lower(), "Carlito")


def font_path(family, bold, italic):
    fam = family_for(family)
    table = FAMILY_FILES[fam]
    return os.path.join(FONT_DIR, table[(bold, italic)])


def get_font(family, bold, italic, size_px):
    key = (family_for(family), bold, italic, max(1, int(round(size_px))))
    f = _font_cache.get(key)
    if f is None:
        f = ImageFont.truetype(font_path(family, bold, italic), key[3])
        _font_cache[key] = f
    return f


def text_metrics(family, bold, italic, size_px, text):
    """Return (width_px, ascent, descent) measured on the font at the given size."""
    fp = font_path(family, bold, italic)
    size_px = max(1, int(round(size_px)))
    key = (fp, size_px)
    m = _metrics.get(key)
    if m is None:
        tt = TTFont(fp, fontNumber=0, lazy=True)
        upem = tt["head"].unitsPerEm
        hhea = tt["hhea"]
        m = (hhea.ascent / upem, hhea.descent / upem)
        tt.close()
        _metrics[key] = m
    asc, desc = m
    w = measure_width(text, family, bold, italic, size_px) if text else 0
    return w, asc * size_px, desc * size_px


def wrap_lines(text, family, bold, italic, size_px, max_w, first_indent=0.0):
    """Greedy word wrap mirroring PowerPoint behaviour (breaks on spaces)."""
    lines = []
    for chunk in text.split("\n"):
        if chunk == "":
            lines.append("")
            continue
        words = chunk.split(" ")
        cur = ""
        limit = max_w - first_indent
        for w in words:
            trial = w if cur == "" else cur + " " + w
            tw = text_metrics(family, bold, italic, size_px, trial)[0]
            if tw <= limit or cur == "":
                if tw > limit and cur == "":
                    # single word longer than the line: hard-break it
                    piece = ""
                    for ch in w:
                        if text_metrics(family, bold, italic, size_px, piece + ch)[0] > limit and piece:
                            lines.append(piece)
                            piece = ch
                        else:
                            piece += ch
                    cur = piece
                    continue
                cur = trial
            else:
                lines.append(cur)
                cur = w
                limit = max_w
        lines.append(cur)
    return lines


# --------------------------------------------------------------- shape geometry
def prst_kind(shape):
    try:
        el = shape._element
        sp = el.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}prstGeom')
        if sp is not None:
            return sp.get("prst")
    except Exception:
        pass
    return "rect"


def box_of(shape):
    return (shape.left / EMU, shape.top / EMU, shape.width / EMU, shape.height / EMU)


def rgb_of(color_format, default=(0, 0, 0)):
    try:
        rgb = color_format.rgb
        return (rgb[0], rgb[1], rgb[2])
    except Exception:
        return default


def _solid(shape):
    try:
        fill = shape.fill
        if fill.type is None:
            return None
        if fill.type == 1:  # MSO_FILL.SOLID
            return rgb_of(fill.fore_color)
    except Exception:
        return None
    return None


def _line(shape):
    try:
        ln = shape.line
        try:
            if ln.fill.type is None or ln.fill.type == 5:
                return None, 0
        except Exception:
            pass
        col = rgb_of(ln.color, None)
        if col is None:
            return None, 0
        w = (ln.width or 0) / EMU
        return col, max(w, 0.007)
    except Exception:
        return None, 0


def iterate_slide(slide, canvas_draw, scale, measure_only, report):
    """Draw one slide onto an ImageDraw-like target (PIL or PDFDraw)."""
    for shape in slide.shapes:
        try:
            _draw_shape(shape, canvas_draw, getattr(canvas_draw, "image", None),
                        scale, measure_only, report)
        except Exception as exc:  # diagnostics only
            report.append({"shape": getattr(shape, "name", "?"), "error": repr(exc)})


def render_slide(slide, width_in, height_in, scale=PX_PER_IN, measure_only=False):
    W = int(round(width_in * scale))
    H = int(round(height_in * scale))
    img = Image.new("RGB", (W, H), (255, 255, 255)) if not measure_only else None
    dr = ImageDraw.Draw(img) if img is not None else None
    if dr is not None:
        dr.image = img  # handle used by _draw_shape to paste pictures in order
    report = []
    iterate_slide(slide, dr, scale, measure_only, report)
    return img, report


def _draw_shape(shape, dr, img, scale, measure_only, report):
    kind = prst_kind(shape)
    l, t, w, h = box_of(shape)
    x0, y0 = l * scale, t * scale
    x1, y1 = (l + w) * scale, (t + h) * scale
    st = shape.shape_type

    # --- picture
    if shape.shape_type == 13 or hasattr(shape, "image"):
        try:
            blob = shape.image.blob
            import io
            pic = Image.open(io.BytesIO(blob)).convert("RGBA")
            pic = pic.resize((max(1, int(x1 - x0)), max(1, int(y1 - y0))))
            draw_image = getattr(dr, "draw_image", None)
            target = getattr(dr, "image", None)
            if draw_image is not None:
                draw_image(pic, (x0, y0, x1, y1))
            if target is not None:
                target.paste(pic, (int(x0), int(y0)), pic)
            report.append({"shape": shape.name, "pic": (l, t, w, h)})
            return
        except Exception:
            return

    # --- table
    if getattr(shape, "has_table", False) and shape.has_table:
        _draw_table(shape, dr, img, scale, measure_only, report)
        return

    fill = _solid(shape)
    line_col, line_w = _line(shape)
    if not measure_only and (fill or line_col):
        lw = max(1, int(round(line_w * scale))) if line_col else 0
        if kind in ("roundRect",):
            r = min(x1 - x0, y1 - y0) * 0.16
            dr.rounded_rectangle([x0, y0, x1, y1], radius=max(2, r),
                                 fill=fill, outline=line_col, width=lw or 1)
        elif kind in ("ellipse", "oval"):
            dr.ellipse([x0, y0, x1, y1], fill=fill, outline=line_col, width=lw or 1)
        else:
            dr.rectangle([x0, y0, x1, y1], fill=fill, outline=line_col, width=lw or 1)

    if shape.has_text_frame and shape.text_frame.text.strip():
        _draw_text_frame(shape, dr, img, scale, measure_only, report)


def _para_runs(p):
    runs = []
    for r in p.runs:
        f = r.font
        size = f.size.pt if f.size else 18.0
        fam = f.name or "Calibri"
        runs.append({
            "text": r.text,
            "size": size,
            "bold": bool(f.bold),
            "italic": bool(f.italic),
            "color": rgb_of(f.color, (0, 0, 0)) if f.color and f.color.type is not None else (0, 0, 0),
            "font": fam,
        })
    return runs


def _emphasize(p, default):
    try:
        return p.alignment if p.alignment is not None else default
    except Exception:
        return default


def _draw_text_frame(shape, dr, img, scale, measure_only, report):
    tf = shape.text_frame
    l, t, w, h = box_of(shape)
    ml = (tf.margin_left or 0) / EMU
    mr = (tf.margin_right or 0) / EMU
    mt = (tf.margin_top or 0) / EMU
    mb = (tf.margin_bottom or 0) / EMU
    # PowerPoint default insets are 0.1" when margins are unspecified
    if tf.margin_left is None: ml = 0.1
    if tf.margin_right is None: mr = 0.1
    if tf.margin_top is None: mt = 0.05
    if tf.margin_bottom is None: mb = 0.05
    inner_w_in = max(0.05, w - ml - mr)
    inner_w = inner_w_in * scale

    paras = []
    for p in tf.paragraphs:
        runs = _para_runs(p)
        if not runs:
            paras.append({"runs": [], "size": 12.0, "space_after": 0.0,
                          "line_spacing": 1.0, "align": _emphasize(p, None),
                          "level": p.level, "marL": 0.0, "indent": 0.0})
            continue
        base = max(r["size"] for r in runs)
        ls = p.line_spacing if isinstance(p.line_spacing, float) else 1.0
        sa = p.space_after.pt if p.space_after is not None else 0.0
        marL = 0.0
        indent = 0.0
        try:
            pPr = p._p.find('{http://schemas.openxmlformats.org/drawingml/2006/main}pPr')
            if pPr is not None:
                if pPr.get('marL'):
                    marL = int(pPr.get('marL')) / EMU
                if pPr.get('indent'):
                    indent = int(pPr.get('indent')) / EMU
        except Exception:
            pass
        if marL == 0.0 and p.level:
            marL = 0.3 * p.level
            indent = -0.28
        paras.append({"runs": runs, "size": base, "space_after": sa,
                      "line_spacing": ls, "align": _emphasize(p, None),
                      "level": p.level, "marL": marL, "indent": indent})

    # layout: wrap each paragraph, compute height
    layout = []
    total_h = 0.0
    for p in paras:
        if not p["runs"]:
            total_h += p["size"] * 1.2 * p["line_spacing"]
            layout.append((p, [], 0))
            continue
        # Simplification: wrap using the first run's face but per-run widths.
        words_seq = []
        for r in p["runs"]:
            words_seq.append(r)
        lines = []
        cur_line = []          # list of (text, run)
        cur_w = 0.0
        max_size = p["size"]
        space_w = {}
        p_marL = p.get("marL", 0.0) * scale
        p_indent = p.get("indent", 0.0) * scale
        line_inner_w = inner_w - p_marL
        for r in words_seq:
            sz = r["size"] * scale / 72.0
            limit = inner_w + 0.5
            bold, ital, fam = r["bold"], r["italic"], r["font"]
            chunks = r["text"].split("\n")
            for ci2, chunk_txt in enumerate(chunks):
                if ci2 > 0:
                    lines.append((cur_line, max_size)); cur_line = []; cur_w = 0.0
                parts = chunk_txt.split(" ")
                for i, word in enumerate(parts):
                    if i > 0:
                        sw = text_metrics(fam, bold, ital, sz, " ")[0]
                        cur_line.append((" ", r)); cur_w += sw
                    if word == "":
                        continue
                    ww = text_metrics(fam, bold, ital, sz, word)[0]
                    lim = line_inner_w + (p_indent if not lines and not cur_line else 0.0)
                    if cur_w + ww > lim and cur_line:
                        lines.append((cur_line, max_size))
                        cur_line = []; cur_w = 0.0
                    # hard break very long words
                    if ww > inner_w:
                        piece = ""
                        for ch in word:
                            cw = text_metrics(fam, bold, ital, sz, piece + ch)[0]
                            if cw > inner_w and piece:
                                lines.append(([(piece, r)], max_size))
                                piece = ch
                            else:
                                piece += ch
                        cur_line.append((piece, r)); cur_w = text_metrics(fam, bold, ital, sz, piece)[0]
                    else:
                        cur_line.append((word, r)); cur_w += ww
        if cur_line:
            lines.append((cur_line, max_size))
        line_h = 0.0
        for ln, _ in lines:
            if ln:
                biggest = max(r["size"] for _, r in ln) * scale / 72.0
            else:
                biggest = p["size"] * scale / 72.0
            line_h += biggest * 1.2 * p["line_spacing"]
        total_h += line_h + p["space_after"] * scale / 72.0
        layout.append((p, lines, line_h))

    needed_in = (total_h / scale) + mt + mb
    af = _autofit_mode(tf)
    # spAutoFit => PowerPoint GROWS the box (can cover neighbours);
    # normAutofit => PowerPoint shrinks the text (safe but reduces size).
    overflow = needed_in > h + 0.02 and af != 'shrink'
    grow = needed_in > h + 0.02 and af == 'grow'
    report.append({
        "shape": shape.name, "text": tf.text[:70], "grow": bool(grow), "autofit": af,
        "box": (round(l, 3), round(t, 3), round(w, 3), round(h, 3)),
        "needed_h": round(needed_in, 3), "avail_h": round(h, 3),
        "overflow": bool(overflow),
        "off_slide": (l < -0.01 or t < -0.01 or l + w > 13.34 or t + h > 7.51),
        "size": max((p["size"] for p in paras), default=0),
    })
    if measure_only:
        return

    scale_fix = 1.0
    if overflow:
        scale_fix = max(0.45, (h - mt - mb) / max(0.001, total_h / scale))
    anchor = tf.vertical_anchor
    y = (t + mt) * scale
    if anchor is not None and int(anchor) == 3:  # MIDDLE
        y = (t + (h - (total_h / scale)) / 2.0) * scale
        y = max((t + mt) * scale, y)
    elif anchor is not None and int(anchor) == 4:  # BOTTOM
        y = (t + h - mb) * scale - total_h

    for p, lines, line_h in layout:
        if not lines:
            y += p["size"] * 1.2 * p["line_spacing"] * scale_fix * scale / 72.0
            continue
        first_line_of_para = True
        for ln, _ in lines:
            if not ln:
                y += p["size"] * 1.2 * p["line_spacing"] * scale_fix * scale / 72.0
                continue
            biggest = max(r["size"] for _, r in ln)
            lh = biggest * 1.2 * p["line_spacing"] * scale_fix * scale / 72.0
            seg_w = sum(text_metrics(r["font"], r["bold"], r["italic"],
                                     r["size"] * scale_fix * scale / 72.0, txt)[0]
                        for txt, r in ln)
            align = p["align"]
            if align is not None and int(align) == 2:      # center
                x = (l + ml) * scale + (inner_w - seg_w) / 2.0
            elif align is not None and int(align) == 3:    # right
                x = (l + ml) * scale + inner_w - seg_w
            else:
                x = (l + ml + p.get("marL", 0.0)) * scale
                if first_line_of_para:
                    x += p.get("indent", 0.0) * scale
            first_line_of_para = False
            baseline_y = y + (lh - biggest * scale_fix * scale / 72.0) / 2.0
            for txt, r in ln:
                sz = r["size"] * scale_fix * scale / 72.0
                x = draw_run(dr, (x, baseline_y), txt, r["font"], r["bold"],
                             r["italic"], sz, r["color"])
            y += lh
        y += p["space_after"] / 72.0 * scale


def _autofit_mode(tf):
    """'shrink' (normAutofit), 'grow' (spAutoFit), 'none' or 'fixed'."""
    try:
        bodyPr = tf._txBody.bodyPr
        ns = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
        if bodyPr.find(ns + 'normAutofit') is not None:
            return 'shrink'
        if bodyPr.find(ns + 'spAutoFit') is not None:
            return 'grow'
        if bodyPr.find(ns + 'noAutofit') is not None:
            return 'fixed'
        return 'none'
    except Exception:
        return 'none'


def _draw_table(shape, dr, img, scale, measure_only, report):
    tbl = shape.table
    l, t, w, h = box_of(shape)
    col_w = [c.width / EMU for c in tbl.columns]
    row_h = [r.height / EMU for r in tbl.rows]
    total = sum(col_w) or 1
    col_w = [c * w / total for c in col_w]

    # required heights first (PowerPoint grows rows to fit their text)
    need = []
    for ri, row in enumerate(tbl.rows):
        nh = row_h[ri]
        for ci, cell in enumerate(row.cells):
            nh = max(nh, _cell_height(cell, col_w[ci], scale))
        need.append(nh)
    rendered = sum(need)
    report.append({
        "shape": shape.name, "table": True,
        "box": (round(l, 3), round(t, 3), round(w, 3), round(h, 3)),
        "rendered_h": round(rendered, 3),
        "table_overflow": rendered > h + 0.02,
        "off_slide": (l < -0.01 or t < -0.01 or l + w > 13.34 or t + rendered > 7.51),
    })

    y = t
    for ri, row in enumerate(tbl.rows):
        rh = need[ri]
        x = l
        for ci, cell in enumerate(row.cells):
            try:
                fill = rgb_of(cell.fill.fore_color) if cell.fill.type == 1 else None
            except Exception:
                fill = None
            if not measure_only:
                dr.rectangle([x * scale, y * scale, (x + col_w[ci]) * scale, (y + rh) * scale],
                             fill=fill, outline=(0xDD, 0xE3, 0xDD), width=1)
            x += col_w[ci]
        x = l
        for ci, cell in enumerate(row.cells):
            tf = cell.text_frame
            inner_w = max(0.2, (col_w[ci] - 0.166)) * scale
            # collect all lines of all paragraphs first (for vertical centring)
            blocks = []
            for p in tf.paragraphs:
                runs = _para_runs(p)
                if not runs:
                    continue
                base = max(r["size"] for r in runs)
                words = []
                for r in runs:
                    for i, word in enumerate(r["text"].split("\n")):
                        if i:
                            words.append(("\n", r))
                        for j, w2 in enumerate(word.split(" ")):
                            if j:
                                words.append((" ", r))
                            if w2:
                                words.append((w2, r))
                lines, cur, curw = [], [], 0.0
                for word, r in words:
                    if word == "\n":
                        lines.append(cur); cur, curw = [], 0.0
                        continue
                    sz = r["size"] * scale / 72.0
                    ww = text_metrics(r["font"], r["bold"], r["italic"], sz, word)[0]
                    if curw + ww > inner_w and cur and word != " ":
                        lines.append(cur); cur, curw = [], 0.0
                    cur.append((word, r)); curw += ww
                if cur:
                    lines.append(cur)
                blocks.append((lines, base, p.alignment))
            tot = sum(len(bl) * base * 1.2 / 72.0 * scale for bl, base, _ in blocks)
            ty = y * scale + max(1.0, (rh * scale - tot) / 2.0)
            for lines, base, align in blocks:
                lh = base * 1.2 / 72.0 * scale
                for ln in lines:
                    seg = sum(text_metrics(r["font"], r["bold"], r["italic"],
                                           r["size"] * scale / 72.0, txt)[0] for txt, r in ln)
                    if align is not None and int(align) == 2:
                        tx = (x + 0.083) * scale + (inner_w - seg) / 2.0
                    elif align is not None and int(align) == 3:
                        tx = (x + 0.083) * scale + inner_w - seg
                    else:
                        tx = (x + 0.083) * scale
                    if not measure_only:
                        for txt, r in ln:
                            sz = r["size"] * scale / 72.0
                            tx = draw_run(dr, (tx, ty), txt, r["font"], r["bold"],
                                          r["italic"], sz, r["color"])
                    ty += lh
            x += col_w[ci]
        y += rh


def _cell_height(cell, w_in, scale):
    tf = cell.text_frame
    inner_w = max(0.2, (w_in - 0.166)) * scale
    total = 0.0
    for p in tf.paragraphs:
        runs = _para_runs(p)
        if not runs:
            total += 12 * 1.2 / 72.0 * scale
            continue
        base = max(r["size"] for r in runs)
        words = []
        for r in runs:
            for i, word in enumerate(r["text"].split(" ")):
                if i:
                    words.append((" ", r))
                if word:
                    words.append((word, r))
        curw, n = 0.0, 1
        for word, r in words:
            sz = r["size"] * scale / 72.0
            ww = text_metrics(r["font"], r["bold"], r["italic"], sz, word)[0]
            if curw + ww > inner_w and word != " ":
                n += 1; curw = ww
            else:
                curw += ww
        total += n * base * 1.2 / 72.0 * scale
    return total / scale + 0.083
