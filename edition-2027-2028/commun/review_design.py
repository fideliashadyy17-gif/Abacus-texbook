"""Shared Typst primitives for the institutional review layout.

This module only describes presentation. It does not change curriculum content,
answer keys, glossary terms, approval metadata, or print readiness.
"""
from __future__ import annotations

import json

PAPER = "FFFDF8"
INK = "10231F"
GREEN = "006B50"
DARK = "00513E"
WHITE = "FFFFFF"
GOLD = "A66A00"  # decorative rules and accents only
LIGHT = "F2F5F0"
LINE = "D8E2DC"
MUTED = "52645F"


def color(value: str) -> str:
    return f'rgb("{value.lstrip("#")}")'


def string(value) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def text(value, size: float = 10, fill: str = INK, weight: str | None = None, font: str = "DejaVu Sans") -> str:
    options = [f"size: {size:g}pt", f"fill: {color(fill)}", f'font: "{font}"']
    if weight:
        options.append(f'weight: "{weight}"')
    options.append(string(value))
    return "#text(" + ", ".join(options) + ")"


def linebreak() -> str:
    return "#linebreak()"


def parbreak() -> str:
    return "#parbreak()"


def paragraph(value, size: float = 10, fill: str = INK, weight: str | None = None, font: str = "DejaVu Sans") -> str:
    return text(value, size, fill, weight, font) + parbreak()


def card(body: str, width: str = "100%", fill: str = LIGHT, stroke: str = LINE, radius: float = 2, inset: float = 4) -> str:
    options = [f"width: {width}", f"fill: {color(fill)}", f"stroke: 0.6pt + {color(stroke)}", f"radius: {radius:g}mm", f"inset: {inset:g}mm"]
    return f"#block({', '.join(options)})[{body}]"


def placed_block(x: float, y: float, width: float, body: str, fill: str | None = None, inset: float = 0, radius: float | None = None, stroke: str | None = None) -> str:
    options = [f"width: {width:g}mm"]
    if fill:
        options.append(f"fill: {color(fill)}")
    if stroke:
        options.append(f"stroke: 0.6pt + {color(stroke)}")
    if inset:
        options.append(f"inset: {inset:g}mm")
    if radius is not None:
        options.append(f"radius: {radius:g}mm")
    return f"#place(top + left, dx: {x:g}mm, dy: {y:g}mm, block({', '.join(options)})[{body}])"


def placed_image(x: float, y: float, width: float, path: str) -> str:
    return f'#place(top + left, dx: {x:g}mm, dy: {y:g}mm, image("{path}", width: {width:g}mm))'


def rule(width: str = "100%", color_value: str = LINE, thickness: float = 0.6) -> str:
    return f"#line(length: {width}, stroke: {thickness:g}pt + {color(color_value)})"
