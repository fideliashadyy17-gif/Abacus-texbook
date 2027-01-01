#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Couvertures PRINT à dos calibré : pour chaque niveau, 4 largeurs de dos
standard selon grammage (70 g = 6,5 mm · 80 g = 7,5 mm · 90 g = 8,5 mm ·
100 g = 9,5 mm). Recto + dos + verso à plat, fonds perdus 3 mm, repères
de coupe. Texte de dos uniquement si la largeur le permet (>= 9 mm :
titre ; >= 15 mm : sous-titre). Sortie :
livraison/COMMERCIAL/couvertures_dos/<NIVEAU>_couverture_dos<grammage>.pdf
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import pymupdf

EDITION = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(EDITION, "..", "livraison", "COMMERCIAL",
                   "couvertures_dos")
os.makedirs(OUT, exist_ok=True)

LEVELS = ["KG", "CI", "CP", "CE1", "CE2", "CM1", "CM2", "6e", "5e", "4e"]
DOS = [("70g", 6.5), ("80g", 7.5), ("90g", 8.5), ("100g", 9.5)]

for code in LEVELS:
    cov = importlib.import_module(f"build_{code.lower()}_cover")
    W, H = cov.W, cov.H
    for lab, wmm in DOS:
        largeur = wmm * mm
        path = os.path.join(OUT,
                            f"{code}_couverture_dos{lab}.pdf")
        c = canvas.Canvas(path, pagesize=(2 * W + largeur, H))
        c.setTitle(f"AICB · {code} · Couverture à plat — dos "
                   f"{str(wmm).replace('.', ',')} mm ({lab})")
        c.setAuthor("Abacus International Center of Benin")
        cov._draw_verso(c)                              # verso à gauche
        c.saveState()
        c.translate(W, 0)
        cov._draw_recto(c)                              # recto à droite
        c.restoreState()
        # ---- dos
        rect(c, W, 0, largeur, H, fill=OAK)
        rect(c, W, 0, 1.2 * mm, H, fill=OAK_DARK)
        rect(c, W + largeur - 1.2 * mm, 0, 1.2 * mm, H, fill=OAK_DARK)
        if wmm >= 9:
            c.saveState()
            c.translate(W + largeur / 2, H / 2)
            c.rotate(90)
            c.setFillColor(BLANC)
            c.setFont("Baloo2-Bold", 14)
            c.drawCentredString(0, -4.8, f"AICB · {code}")
            if wmm >= 15:
                c.setFont("Nunito-Bold", 9)
                c.drawCentredString(0, 5.5, "Student Practice Book · "
                                    "Livre de l'élève · 2027-2028")
            c.restoreState()
        c.showPage()
        c.save()
    print(f"-> {code} : 4 dos ({', '.join(l for l, _ in DOS)})")

# ---- contrôle dimensions
import glob
n = 0
for p in sorted(glob.glob(os.path.join(OUT, "*.pdf"))):
    d = pymupdf.open(p)
    w = d[0].rect.width / 72 * 25.4
    h = d[0].rect.height / 72 * 25.4
    assert abs(h - 303) < 1, (p, w, h)
    n += 1
    d.close()
print(f"{n} couvertures dos OK (largeur attendue = 432 mm + dos)")
