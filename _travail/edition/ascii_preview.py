#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aperçu ASCII d'un PDF (inspection de la composition sans vision)."""
import sys
import pymupdf
from PIL import Image

PALETTE = [
    ((255, 253, 249), " "),
    ((255, 255, 255), " "),
    ((0, 137, 104), "G"),
    ((0, 105, 79), "V"),
    ((210, 70, 120), "o"),
    ((251, 228, 236), ","),
    ((232, 169, 58), "*"),
    ((192, 57, 43), "R"),
    ((33, 43, 51), "#"),
    ((74, 85, 96), "+"),
    ((122, 130, 136), "-"),
    ((228, 222, 211), "."),
    ((216, 210, 198), ":"),
    ((60, 130, 220), "B"),
    ((78, 143, 90), "g"),
    ((180, 120, 70), "m"),
    ((240, 120, 60), "O"),
    ((130, 80, 190), "P"),
]

def nearest(rgb):
    r, g, b = rgb
    best, bd = " ", 1e9
    for (pr, pg, pb), ch in PALETTE:
        d = (r - pr) ** 2 + (g - pg) ** 2 + (b - pb) ** 2
        if d < bd:
            bd, best = d, ch
    return best

def preview(pdf_path, page=0, width=118, out=None):
    d = pymupdf.open(pdf_path)
    pix = d[page].get_pixmap(dpi=110)
    d.close()
    im = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    w, h = im.size
    height = max(1, int(width * h / w * 0.5))
    im = im.resize((width, height))
    lignes = []
    for y in range(height):
        row = []
        for x in range(width):
            row.append(nearest(im.getpixel((x, y))))
        lignes.append("".join(row))
    txt = "\n".join(lignes)
    if out:
        open(out, "w").write(txt)
    return txt

if __name__ == "__main__":
    path = sys.argv[1]
    page = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    width = int(sys.argv[3]) if len(sys.argv) > 3 else 118
    print(preview(path, page, width))
