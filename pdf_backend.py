# -*- coding: utf-8 -*-
"""
pdf_backend.py — vector PDF export of the deck.

`PDFDraw` exposes the same tiny drawing surface that `render_lib` uses for
PIL (rectangle / rounded_rectangle / ellipse / draw_image / text), so the exact
same layout, wrapping and auto-fitting code produces either a PNG render or a
vector PDF page. The PDF therefore mirrors the .pptx page for page, and its text
stays selectable/searchable.
"""
import os
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as RLTTFont
from reportlab.lib.utils import ImageReader
from fontTools.ttLib import TTFont

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
_registered = {}


def _register(fp):
    name = _registered.get(fp)
    if name:
        return name
    name = "F" + str(abs(hash(fp)) % 10 ** 8) + os.path.basename(fp).replace(".ttf", "").replace("-", "")
    pdfmetrics.registerFont(RLTTFont(name, fp))
    _registered[fp] = name
    return name


_asc_cache = {}


def ascent_ratio(fp):
    a = _asc_cache.get(fp)
    if a is None:
        tt = TTFont(fp, fontNumber=0, lazy=True)
        a = tt["hhea"].ascent / tt["head"].unitsPerEm
        tt.close()
        _asc_cache[fp] = a
    return a


def _pt(v, scale):
    return v * 72.0 / scale


class PDFDraw:
    """PIL-ImageDraw-compatible facade writing into a ReportLab canvas."""

    def __init__(self, cv, scale, height_in):
        self.cv = cv
        self.scale = scale          # pixels per inch used by the layout engine
        self.H = height_in * 72.0   # page height in points

    # -- internal helpers
    def _y(self, y_px):
        return self.H - _pt(y_px, self.scale)

    def _fill(self, color):
        if color is None:
            return False
        self.cv.setFillColorRGB(color[0] / 255.0, color[1] / 255.0, color[2] / 255.0)
        return True

    def _stroke(self, color, width):
        if color is None:
            return False
        self.cv.setStrokeColorRGB(color[0] / 255.0, color[1] / 255.0, color[2] / 255.0)
        self.cv.setLineWidth(max(0.2, _pt(width, self.scale)))
        return True

    # -- shapes (same signatures as PIL)
    def rectangle(self, box, fill=None, outline=None, width=1):
        x0, y0, x1, y1 = box
        f = self._fill(fill)
        s = self._stroke(outline, width)
        if not f and not s:
            return
        X, Y = _pt(x0, self.scale), self._y(y1)
        W, H = _pt(x1 - x0, self.scale), _pt(y1 - y0, self.scale)
        self.cv.rect(X, Y, W, H, stroke=1 if s else 0, fill=1 if f else 0)

    def rounded_rectangle(self, box, radius=0, fill=None, outline=None, width=1):
        x0, y0, x1, y1 = box
        f = self._fill(fill)
        s = self._stroke(outline, width)
        if not f and not s:
            return
        X, Y = _pt(x0, self.scale), self._y(y1)
        W, H = _pt(x1 - x0, self.scale), _pt(y1 - y0, self.scale)
        r = max(0.0, _pt(radius, self.scale))
        self.cv.roundRect(X, Y, W, H, r, stroke=1 if s else 0, fill=1 if f else 0)

    def ellipse(self, box, fill=None, outline=None, width=1):
        x0, y0, x1, y1 = box
        f = self._fill(fill)
        s = self._stroke(outline, width)
        if not f and not s:
            return
        X, Y = _pt(x0, self.scale), self._y(y1)
        W, H = _pt(x1 - x0, self.scale), _pt(y1 - y0, self.scale)
        self.cv.ellipse(X, Y, X + W, Y + H, stroke=1 if s else 0, fill=1 if f else 0)

    def draw_image(self, pil_img, box):
        x0, y0, x1, y1 = box
        self.cv.drawImage(ImageReader(pil_img),
                          _pt(x0, self.scale), self._y(y1),
                          _pt(x1 - x0, self.scale), _pt(y1 - y0, self.scale),
                          mask='auto')

    # -- text
    def pdf_text(self, x_px, y_px, text, font_path, size_px, color):
        """Draw one text chunk whose top-left is (x_px, y_px). Returns width in px."""
        if not text:
            return 0.0
        name = _register(font_path)
        size_pt = _pt(size_px, self.scale)
        self.cv.setFont(name, size_pt)
        self._fill(color)
        baseline = y_px + ascent_ratio(font_path) * size_px
        self.cv.drawString(_pt(x_px, self.scale), self._y(baseline), text)
        return pdfmetrics.stringWidth(text, name, size_pt) * self.scale / 72.0
