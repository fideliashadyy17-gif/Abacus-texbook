#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Couverture CE2 du MANUEL de l'enseignant — miroir de la couverture élève.
Recto, verso et couture à plat ; A4 + fonds perdus 3 mm + repères de coupe.
Réutilise la scène et les composants de build_ce2_cover.py sans les modifier.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ce2_cover as cov
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = cov.OUT
W, H, TRAIN = cov.W, cov.H, cov.TRAIN
ACC, ACC_P = cov.ACC, cov.ACC_P
LOGO_AICB, LOGO_OAK = cov.LOGO_AICB, cov.LOGO_OAK
MODULES = [
    ("M1", "Passerelle et révisions", "8–11"),
    ("M2", "Sens de la multiplication", "12–17"),
    ("M3", "Tables de 2 à 9", "18–33"),
    ("M4", "Multiplication posée", "34–39"),
    ("M5", "Grands nombres", "40–45"),
    ("M6", "Division (en classe)", "46–49"),
    ("M7", "Fractions", "50–57"),
    ("M8", "Mesures et monnaie", "58–65"),
    ("M9", "Temps", "66–71"),
    ("M10", "Géométrie, solides et bilan", "72–77"),
]

# ---------------------------------------------------------------- recto manuel
def _draw_recto(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 4 * mm, W, 4 * mm, fill=OAK)
    rect(c, 0, H - 5.6 * mm, W, 1.6 * mm, fill=ACC)
    cov.carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm, LOGO_AICB, pad=1.6)
    cov.carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm, 24 * mm,
                   LOGO_OAK, pad=1.6)
    text(c, W / 2, H - 39 * mm,
         "ABACUS INTERNATIONAL CENTER OF BENIN · OAK INTERNATIONAL SCHOOL",
         "Nunito-Bold", 8.2, OAK_DARK, align="c")
    text(c, W / 2, H - 61 * mm, "ABACUS", "Baloo2-ExtraBold", 52, INK, align="c")
    text(c, W / 2, H - 73 * mm, "Le boulier", "Nunito-ExtraBold", 25, OAK, align="c")
    bx, by, br = W - 34 * mm, H - 66 * mm, 15 * mm
    circle(c, bx, by, br, fill=ACC)
    circle(c, bx, by, br - 1.6 * mm, fill=None, stroke=BLANC, lw=1.2)
    text(c, bx, by - 5.2 * mm, "CE2", "Baloo2-ExtraBold", 19, BLANC, align="c")
    text(c, bx, by - 10.5 * mm, "GRADE 4", "Nunito-Bold", 6.5,
         HexColor("#FFE3EE"), align="c")
    text(c, W / 2 - 8 * mm, H - 83 * mm, "Teacher's Guide",
         "Nunito-Bold", 14.5, INK, align="c")
    text(c, W / 2 - 8 * mm, H - 89 * mm, "Manuel de l'enseignant",
         "Nunito-Bold", 14.5, OAK_DARK, align="c")
    # pastille « réponses incluses »
    pill = "Réponses incluses · Answer keys included"
    pw = tw(pill, "Nunito-Bold", 8.5) + 9 * mm
    rrect(c, W / 2 - 8 * mm - pw / 2, H - 97 * mm, pw, 5.5 * mm, 2.75 * mm,
          fill=OAK)
    text(c, W / 2 - 8 * mm, H - 95.4 * mm, pill, "Nunito-Bold", 8.5, BLANC,
         align="c")
    cov.scene(c, 6 * mm, 24 * mm, W - 6 * mm, H - 108 * mm)
    cov.ruban_bas(c, W, H)
    cov.credits(c, W)
    cov.reglets(c, W, H, TRAIN)

# ---------------------------------------------------------------- verso manuel
def _draw_verso(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, 0, W, 4 * mm, fill=OAK)
    rect(c, 0, 4 * mm, W, 1.6 * mm, fill=ACC)
    cov.carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm, LOGO_AICB, pad=1.6)
    cov.carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm, 24 * mm,
                   LOGO_OAK, pad=1.6)
    text(c, 12 * mm, H - 42 * mm, "ABACUS", "Baloo2-ExtraBold", 26, INK)
    text(c, 12 * mm, H - 49 * mm, "Le boulier · CE2 · Manuel de l'enseignant",
         "Nunito-Bold", 13, OAK_DARK)
    line(c, 12 * mm, H - 54 * mm, W - 12 * mm, H - 54 * mm, ACC, 1.4)
    y = H - 62 * mm
    y = bilingue(
        c, 12 * mm, y,
        "This guide mirrors the pupil's book page by page: reduced pupil pages "
        "with answers in red, a 45-minute lesson plan, the abacus gesture, "
        "dictation scripts and common errors.",
        "Ce guide suit page à page le livre de l'élève : pages réduites avec "
        "réponses en rouge, déroulement de 45 minutes, geste du boulier, "
        "textes de dictée et erreurs fréquentes.",
        size_en=13.5, size_fr=13.5, maxw=W - 24 * mm, leading=1.32)
    y -= 5 * mm
    y = bilingue(
        c, 12 * mm, y,
        "Ten modules, 35 sessions of 45 minutes, one self-check page per "
        "module — everything needed to teach the 1:4 abacus with confidence.",
        "Dix modules, 35 séances de 45 minutes, une page d'auto-évaluation par "
        "module — tout pour enseigner le boulier 1:4 en confiance.",
        size_en=13.5, size_fr=13.5, maxw=W - 24 * mm, leading=1.32)
    boite_top = y - 8 * mm
    boite_h = 18 * mm + 4 * 14 * mm + 9 * mm
    boite_y0 = boite_top - boite_h
    rrect(c, 12 * mm, boite_y0, W - 24 * mm, boite_h, 3, fill=ACC_P)
    text(c, 16 * mm, boite_top - 10 * mm,
         "Dans ce livre · In this book", "Baloo2-Bold", 13, INK)
    col_w = (W - 32 * mm) / 2
    for i, (m, tit, pages) in enumerate(MODULES):
        cx = 16 * mm + (i % 2) * col_w
        cy = boite_top - 19 * mm - (i // 2) * 14 * mm
        circle(c, cx + 2.2 * mm, cy + 2.2 * mm, 2.2 * mm, fill=ACC)
        text(c, cx + 6 * mm, cy + 1.1 * mm, f"{m} · {tit}", "Nunito-Bold", 9.5, INK)
        text(c, cx + 6 * mm, cy - 3.2 * mm, f"pages {pages}", "Nunito", 8, MUTED)
    # rituel de la séance
    rituel_y = boite_y0 - 21 * mm
    text(c, 12 * mm, rituel_y + 15 * mm, "Le rituel de chaque séance · The session ritual",
         "Baloo2-Bold", 11.5, INK)
    etapes = [
        ("Découvre", "Discover"),
        ("Entraîne-toi", "Practise"),
        ("Calcule de tête", "Mental maths"),
        ("Écoute", "Listen"),
        ("Résous", "Solve"),
    ]
    zone = W - 24 * mm
    fleche_zone = 7 * mm
    chip_w = (zone - 4 * fleche_zone) / 5
    for i, (fr_lab, en_lab) in enumerate(etapes):
        px = 12 * mm + i * (chip_w + fleche_zone)
        rrect(c, px, rituel_y, chip_w, 13 * mm, 3, fill=BLANC, stroke=ACC, lw=0.8)
        text(c, px + chip_w / 2, rituel_y + 7.6 * mm, fr_lab, "Nunito-Bold", 9.5, INK,
             align="c")
        text(c, px + chip_w / 2, rituel_y + 3.2 * mm, en_lab, "Nunito", 8, MUTED,
             align="c")
        if i < 4:
            fleche_droite(c, px + chip_w + 1.2 * mm, rituel_y + 5 * mm,
                          fleche_zone - 2.4 * mm, 3 * mm, ACC, 1.1)
    cov.ruban_bas(c, W, H)
    cov.credits(c, W)
    cov.reglets(c, W, H, TRAIN)

# ---------------------------------------------------------------- assemblage
def recto(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CE2 · Teacher's Guide · Édition 2027-2028")
    c.setAuthor("Abacus International Center of Benin")
    _draw_recto(c)
    c.showPage()
    c.save()

def verso(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CE2 · Guide — quatrième de couverture")
    c.setAuthor("Abacus International Center of Benin")
    _draw_verso(c)
    c.showPage()
    c.save()

def couture(path, largeur=20 * mm):
    c = canvas.Canvas(path, pagesize=(2 * W + largeur, H))
    c.setTitle("AICB · CE2 · Guide — couverture à plat")
    _draw_verso(c)
    c.saveState(); c.translate(W, 0); _draw_recto(c); c.restoreState()
    x0 = W
    rect(c, x0, 0, largeur, H, fill=OAK)
    rect(c, x0, 0, 1.2 * mm, H, fill=OAK_DARK)
    rect(c, x0 + largeur - 1.2 * mm, 0, 1.2 * mm, H, fill=OAK_DARK)
    c.saveState()
    c.translate(x0 + largeur / 2, H / 2)
    c.rotate(90)
    c.setFont("Baloo2-Bold", 16)
    c.setFillColor(BLANC)
    c.drawCentredString(0, -5.5, "AICB · CE2 · Guide")
    c.setFont("Nunito-Bold", 10.5)
    c.drawCentredString(0, 5, "Teacher's Guide · Manuel de l'enseignant · 2027-2028")
    c.restoreState()
    c.showPage()
    c.save()

def main():
    recto(os.path.join(OUT, "CE2_manuel_couverture_recto.pdf"))
    verso(os.path.join(OUT, "CE2_manuel_couverture_verso.pdf"))
    couture(os.path.join(OUT, "CE2_manuel_couverture_complete.pdf"), 20 * mm)
    print("couverture manuel ->", OUT)

if __name__ == "__main__":
    main()
