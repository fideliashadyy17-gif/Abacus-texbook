#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Couverture CE2 — Collection AICB · Édition 2027-2028.
Recto, verso et couture (à plat, avec fonds perdus 3 mm et repères de coupe).
Tout est dessiné par code (vectoriel), logos utilisés tels quels.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "livraison", "CE2")
os.makedirs(OUT, exist_ok=True)

W, H = 216 * mm, 303 * mm          # A4 + 3 mm de fond perdu
TRAIN = 3 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
FR, MARQUE, EN = NIVEAU[NIV]
LOGO_AICB = os.path.join(LOGOS, "aicb_logo_high_resolution.png")
LOGO_OAK = os.path.join(LOGOS, "oak_logo_green.png")

# ---------------------------------------------------------------- scène
def scene(c, x0, y0, x1, y1, compact=False):
    """Illustration de couverture : soroban, enfants, vie au Bénin."""
    largeur = x1 - x0
    hauteur = y1 - y0
    # fond de scène : arche pâle entièrement contenue dans la zone de scène
    ellipse(c, x0 + largeur * 0.04, y0 + hauteur * 0.22,
            largeur * 0.92, hauteur * 0.70, fill=ACC_P)
    # soleil et nuages
    soleil(c, x0 + largeur * 0.14, y0 + hauteur * 0.78, hauteur * 0.065)
    nuage(c, x0 + largeur * 0.44, y0 + hauteur * 0.84, largeur * 0.14)
    nuage(c, x0 + largeur * 0.72, y0 + hauteur * 0.70, largeur * 0.11)
    oiseau(c, x0 + largeur * 0.60, y0 + hauteur * 0.86, hauteur * 0.022)
    oiseau(c, x0 + largeur * 0.67, y0 + hauteur * 0.81, hauteur * 0.018)
    # sol
    ellipse(c, x0 - largeur * 0.04, y0 - hauteur * 0.04,
            largeur * 1.08, hauteur * 0.28, fill=HexColor("#E9F0E2"))
    # arbre à mangue (gauche)
    arbre(c, x0 + largeur * 0.14, y0 + hauteur * 0.12, hauteur * 0.36)
    circle(c, x0 + largeur * 0.11, y0 + hauteur * 0.40, hauteur * 0.014,
           fill=HexColor("#E2725B"))
    circle(c, x0 + largeur * 0.18, y0 + hauteur * 0.36, hauteur * 0.012,
           fill=HexColor("#E2725B"))
    # école en arrière-plan, derrière le soroban
    batiment(c, x0 + largeur * 0.38, y0 + hauteur * 0.20, largeur * 0.24,
             hauteur * 0.15)
    # marché (droite)
    marche(c, x0 + largeur * 0.80, y0 + hauteur * 0.12, largeur * 0.17,
           hauteur * 0.16,
           [HexColor("#D24678"), HexColor("#F2B134"), HexColor("#008968"),
            HexColor("#3C82DC")])
    circle(c, x0 + largeur * 0.84, y0 + hauteur * 0.16, hauteur * 0.026,
           fill=HexColor("#E2725B"))
    circle(c, x0 + largeur * 0.91, y0 + hauteur * 0.16, hauteur * 0.026,
           fill=HexColor("#F2B134"))
    # grand soroban central, au-dessus des enfants
    sb_w = largeur * 0.40
    sb_h = hauteur * 0.42
    sb_x = x0 + (largeur - sb_w) / 2
    sb_y = y0 + hauteur * 0.36
    dessiner_soroban(c, sb_x, sb_y, sb_w, sb_h, 4, nombre=2027, fleches=True)
    # enfants au premier plan, entièrement visibles sous le soroban
    enfant(c, x0 + largeur * 0.24, y0 + hauteur * 0.08, hauteur * 0.27,
           peau=HexColor("#8D5A3B"), chemise=HexColor("#D24678"),
           pantalon=HexColor("#2B3A4A"), fille=True, pose="pointe")
    enfant(c, x0 + largeur * 0.68, y0 + hauteur * 0.08, hauteur * 0.25,
           peau=HexColor("#6B4226"), chemise=HexColor("#3C82DC"),
           pantalon=HexColor("#2B3A4A"), fille=False, pose="debout")

def carte_logo(c, x, y, w, h, path, pad=2.0):
    """Carte blanche avec logo centré, sans étirement (ratio conservé)."""
    from reportlab.lib.utils import ImageReader
    rrect(c, x, y, w, h, 2.5, fill=BLANC, stroke=LINE, lw=0.6)
    ir = ImageReader(path)
    iw, ih = ir.getSize()
    dispo_w, dispo_h = w - 2 * pad, h - 2 * pad
    echelle = min(dispo_w / iw, dispo_h / ih)
    dw, dh = iw * echelle, ih * echelle
    dx = x + (w - dw) / 2
    dy = y + (h - dh) / 2
    c.drawImage(ir, dx, dy, dw, dh, mask=None)
    return dw, dh

def ruban_bas(c, w, h):
    rect(c, 0, 0, w, 12 * mm, fill=OAK)
    rect(c, 0, 12 * mm, w, 1.6 * mm, fill=ACC)

def credits(c, w):
    text(c, w / 2, 7.6 * mm, "Édition 2027-2028 · Edition 2027-2028",
         "Nunito-Bold", 9.5, BLANC, align="c")
    text(c, w / 2, 3.0 * mm, "Concepteur / Created by : M. Sadikou Moukoddim · "
                      "Tous droits réservés / All rights reserved",
         "Nunito", 8, BLANC, align="c")

# ---------------------------------------------------------------- recto / verso
def recto(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CE2 · Student Practice Book · Édition 2027-2028")
    c.setAuthor("Abacus International Center of Benin")
    _draw_recto(c)
    c.showPage()
    c.save()

def verso(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CE2 · Quatrième de couverture")
    c.setAuthor("Abacus International Center of Benin")
    _draw_verso(c)
    c.showPage()
    c.save()

# ---------------------------------------------------------------- couture
def couture(path, largeur=20 * mm):
    c = canvas.Canvas(path, pagesize=(2 * W + largeur, H))
    c.setTitle("AICB · CE2 · Couverture à plat")
    _draw_verso(c)                                   # verso à gauche
    c.saveState(); c.translate(W, 0); _draw_recto(c); c.restoreState()  # recto à droite
    x0 = W
    rect(c, x0, 0, largeur, H, fill=OAK)
    rect(c, x0, 0, 1.2 * mm, H, fill=OAK_DARK)
    rect(c, x0 + largeur - 1.2 * mm, 0, 1.2 * mm, H, fill=OAK_DARK)
    c.saveState()
    c.translate(x0 + largeur / 2, H / 2)
    c.rotate(90)
    c.setFont("Baloo2-Bold", 16)
    c.setFillColor(BLANC)
    c.drawCentredString(0, -5.5, "AICB · CE2")
    c.setFont("Nunito-Bold", 10.5)
    c.drawCentredString(0, 5, "Student Practice Book · Livre de l'élève · 2027-2028")
    c.restoreState()
    c.showPage()
    c.save()

def _recto_decal(c, dx, dy):
    """Dessine le recto dans un repère décalé (utilise une sauvegarde d'état)."""
    c.saveState()
    c.translate(dx, dy)
    # on refait le contenu du recto via une fonction paramétrable
    _draw_recto(c)
    c.restoreState()

def _verso_decal(c, dx, dy):
    c.saveState()
    c.translate(dx, dy)
    _draw_verso(c)
    c.restoreState()

def reglets(c, w, h, t):
    """Repères de coupe à 4 coins (traits fins hors zone)."""
    c.saveState()
    c.setStrokeColor(HexColor("#9AA0A6"))
    c.setLineWidth(0.4)
    L = 5 * mm
    for cx, cy, sx, sy in [(t, t, -1, -1), (w - t, t, 1, -1),
                           (t, h - t, -1, 1), (w - t, h - t, 1, 1)]:
        c.line(cx, cy, cx + sx * L, cy)
        c.line(cx, cy, cx, cy + sy * L)
    c.restoreState()

# ---------------------------------------------------------------- fonctions décalables
def _draw_recto(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 4 * mm, W, 4 * mm, fill=OAK)
    rect(c, 0, H - 5.6 * mm, W, 1.6 * mm, fill=ACC)
    carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm, LOGO_AICB, pad=1.6)
    carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm, 24 * mm, LOGO_OAK, pad=1.6)
    text(c, W / 2, H - 39 * mm,
         "ABACUS INTERNATIONAL CENTER OF BENIN · OAK INTERNATIONAL SCHOOL",
         "Nunito-Bold", 8.2, OAK_DARK, align="c")
    text(c, W / 2, H - 61 * mm, "ABACUS", "Baloo2-ExtraBold", 52, INK, align="c")
    text(c, W / 2, H - 73 * mm, "Le boulier", "Nunito-ExtraBold", 25, OAK, align="c")
    bx, by, br = W - 34 * mm, H - 66 * mm, 15 * mm
    circle(c, bx, by, br, fill=ACC)
    circle(c, bx, by, br - 1.6 * mm, fill=None, stroke=BLANC, lw=1.2)
    text(c, bx, by - 5.2 * mm, "CE2", "Baloo2-ExtraBold", 19, BLANC, align="c")
    text(c, bx, by - 10.5 * mm, "GRADE 4", "Nunito-Bold", 6.5, HexColor("#FFE3EE"), align="c")
    text(c, W / 2 - 8 * mm, H - 83 * mm, "Student Practice Book",
         "Nunito-Bold", 14.5, INK, align="c")
    text(c, W / 2 - 8 * mm, H - 89 * mm, "Livre de l'élève",
         "Nunito-Bold", 14.5, OAK_DARK, align="c")
    scene(c, 6 * mm, 24 * mm, W - 6 * mm, H - 98 * mm)
    ruban_bas(c, W, H)
    credits(c, W)
    reglets(c, W, H, TRAIN)

def _draw_verso(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, 0, W, 4 * mm, fill=OAK)
    rect(c, 0, 4 * mm, W, 1.6 * mm, fill=ACC)
    carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm, LOGO_AICB, pad=1.6)
    carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm, 24 * mm, LOGO_OAK, pad=1.6)
    text(c, 12 * mm, H - 42 * mm, "ABACUS", "Baloo2-ExtraBold", 26, INK)
    text(c, 12 * mm, H - 49 * mm, "Le boulier · CE2 · Livre de l'élève",
         "Nunito-Bold", 13, OAK_DARK)
    line(c, 12 * mm, H - 54 * mm, W - 12 * mm, H - 54 * mm, ACC, 1.4)
    y = H - 62 * mm
    y = bilingue(
        c, 12 * mm, y,
        "A complete, bilingual practice book for the 1:4 abacus: 35 sessions "
        "of 45 minutes, from the first gestures to multiplying on the abacus.",
        "Un livre de l'élève complet et bilingue pour le boulier 1:4 : 35 séances "
        "de 45 minutes, des premiers gestes à la multiplication au boulier.",
        size_en=13.5, size_fr=13.5, maxw=W - 24 * mm, leading=1.32)
    y -= 5 * mm
    y = bilingue(
        c, 12 * mm, y,
        "Each session follows the same path: discover the gesture, practise on the "
        "abacus, calculate mentally, listen, then use the numbers in real situations.",
        "Chaque séance suit le même chemin : découvrir le geste, s'entraîner au boulier, "
        "calculer de tête, écouter, puis utiliser les nombres dans des situations concrètes.",
        size_en=13.5, size_fr=13.5, maxw=W - 24 * mm, leading=1.32)
    y -= 5 * mm
    y = bilingue(
        c, 12 * mm, y,
        "Ten self-check pages, one for each module, help pupils measure their progress.",
        "Dix pages « Je fais le point », une par module, aident l'élève à mesurer ses progrès.",
        size_en=13.5, size_fr=13.5, maxw=W - 24 * mm, leading=1.32)
    # encadré modules (ancré sous le texte)
    boite_top = y - 8 * mm
    boite_h = 18 * mm + 4 * 14 * mm + 9 * mm
    boite_y0 = boite_top - boite_h
    rrect(c, 12 * mm, boite_y0, W - 24 * mm, boite_h, 3, fill=ACC_P)
    text(c, 16 * mm, boite_top - 10 * mm,
         "Dans ce livre · In this book", "Baloo2-Bold", 13, INK)
    modules = [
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
    col_w = (W - 32 * mm) / 2
    for i, (m, tit, pages) in enumerate(modules):
        cx = 16 * mm + (i % 2) * col_w
        cy = boite_top - 19 * mm - (i // 2) * 14 * mm
        circle(c, cx + 2.2 * mm, cy + 2.2 * mm, 2.2 * mm, fill=ACC)
        text(c, cx + 6 * mm, cy + 1.1 * mm, f"{m} · {tit}", "Nunito-Bold", 9.5, INK)
        text(c, cx + 6 * mm, cy - 3.2 * mm, f"pages {pages}", "Nunito", 8, MUTED)
    # rituel de la séance (bande de 5 étapes)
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
    ruban_bas(c, W, H)
    credits(c, W)
    reglets(c, W, H, TRAIN)

def main():
    recto(os.path.join(OUT, "CE2_couverture_recto.pdf"))
    verso(os.path.join(OUT, "CE2_couverture_verso.pdf"))
    couture(os.path.join(OUT, "CE2_couverture_complete.pdf"), 20 * mm)
    print("couverture ->", OUT)

if __name__ == "__main__":
    main()
