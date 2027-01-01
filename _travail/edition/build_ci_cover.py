#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Couverture CI — Collection AICB · Édition 2027-2028.
Adaptée de build_4e_cover.py : niveau 2 (bleu CI), badge CI /
GRADE 1, boîte des 11 modules, textes verso CI (passerelle soroban,
jusqu'à 100, sans retenue ni emprunt, formes, monnaie FCFA). Recto,
verso et couture (fonds perdus 3 mm, repères de coupe). Tout est
dessiné par code (vectoriel), logos utilisés tels quels.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CI")
os.makedirs(OUT, exist_ok=True)

W, H = 216 * mm, 303 * mm          # A4 + 3 mm de fond perdu
TRAIN = 3 * mm
NIV = 2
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
    # grand soroban central (2 tiges : jusqu'à 99), au-dessus des enfants
    sb_w = largeur * 0.40
    sb_h = hauteur * 0.42
    sb_x = x0 + (largeur - sb_w) / 2
    sb_y = y0 + hauteur * 0.36
    dessiner_soroban(c, sb_x, sb_y, sb_w, sb_h, 2, nombre=45,
                     fleches=True)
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
    text(c, w / 2, 7.6 * mm,
         "Édition 2027-2028 · Edition 2027-2028", "Nunito-Bold", 9.5,
         BLANC, align="c")
    text(c, w / 2, 3.0 * mm,
         "Concepteur / Created by : M. Sadikou Moukoddim · "
         "Tous droits réservés / All rights reserved", "Nunito", 8,
         BLANC, align="c")

# ---------------------------------------------------------------- recto / verso
def recto(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CI · Student Practice Book · Édition 2027-2028")
    c.setAuthor("Abacus International Center of Benin")
    _draw_recto(c)
    c.showPage()
    c.save()

def verso(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CI · Quatrième de couverture")
    c.setAuthor("Abacus International Center of Benin")
    _draw_verso(c)
    c.showPage()
    c.save()

# ---------------------------------------------------------------- couture
def couture(path, largeur=20 * mm):
    c = canvas.Canvas(path, pagesize=(2 * W + largeur, H))
    c.setTitle("AICB · CI · Couverture à plat")
    _draw_verso(c)                                   # verso à gauche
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
    c.drawCentredString(0, -5.5, "AICB · CI")
    c.setFont("Nunito-Bold", 10.5)
    c.drawCentredString(0, 5,
                        "Student Practice Book · Livre de l'élève · "
                        "2027-2028")
    c.restoreState()
    c.showPage()
    c.save()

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
    carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm, LOGO_AICB,
               pad=1.6)
    carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm, 24 * mm,
               LOGO_OAK, pad=1.6)
    text(c, W / 2, H - 39 * mm,
         "ABACUS INTERNATIONAL CENTER OF BENIN · OAK INTERNATIONAL SCHOOL",
         "Nunito-Bold", 8.2, OAK_DARK, align="c")
    text(c, W / 2, H - 61 * mm, "ABACUS", "Baloo2-ExtraBold", 52, INK,
         align="c")
    text(c, W / 2, H - 73 * mm, "Le boulier", "Nunito-ExtraBold", 25,
         OAK, align="c")
    bx, by, br = W - 34 * mm, H - 66 * mm, 15 * mm
    circle(c, bx, by, br, fill=ACC)
    circle(c, bx, by, br - 1.6 * mm, fill=None, stroke=BLANC, lw=1.2)
    text(c, bx, by - 5.2 * mm, "CI", "Baloo2-ExtraBold", 19, BLANC,
         align="c")
    text(c, bx, by - 10.5 * mm, "GRADE 1", "Nunito-Bold", 6.5,
         HexColor("#E2ECFB"), align="c")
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
    carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm, LOGO_AICB,
               pad=1.6)
    carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm, 24 * mm,
               LOGO_OAK, pad=1.6)
    text(c, 12 * mm, H - 42 * mm, "ABACUS", "Baloo2-ExtraBold", 26, INK)
    text(c, 12 * mm, H - 49 * mm,
         "Le boulier · CI · Livre de l'élève", "Nunito-Bold", 13,
         OAK_DARK)
    line(c, 12 * mm, H - 54 * mm, W - 12 * mm, H - 54 * mm, ACC, 1.4)
    y = H - 62 * mm
    y = bilingue(
        c, 12 * mm, y,
        "A complete, bilingual practice book for the 1:4 abacus: 35 "
        "sessions of 25-30 minutes, from the soroban bridge to 100 - "
        "adding and subtracting without carry, place value, shapes "
        "and FCFA money.",
        "Un livre de l'élève complet et bilingue pour le boulier 1:4 : "
        "35 séances de 25 à 30 minutes, de la passerelle soroban "
        "jusqu'à 100 — addition et soustraction sans retenue, valeur "
        "des chiffres, formes et monnaie FCFA.",
        size_en=12.5, size_fr=12.5, maxw=W - 24 * mm, leading=1.3)
    y -= 4 * mm
    y = bilingue(
        c, 12 * mm, y,
        "Each session: discover the gesture, practise on the abacus, "
        "calculate mentally, listen, solve.",
        "Chaque séance : découvrir le geste, s'entraîner au boulier, "
        "calculer de tête, écouter, résoudre.",
        size_en=12.5, size_fr=12.5, maxw=W - 24 * mm, leading=1.3)
    y -= 4 * mm
    y = bilingue(
        c, 12 * mm, y,
        "Twelve scored « Je fais le point » pages help pupils measure "
        "their progress, up to the two final check-ups.",
        "Douze pages « Je fais le point » notées sur 8 aident l'élève "
        "à mesurer ses progrès, jusqu'aux deux bilans finaux.",
        size_en=12.5, size_fr=12.5, maxw=W - 24 * mm, leading=1.3)
    # encadré modules (ancré sous le texte)
    boite_top = y - 8 * mm
    boite_h = 17 * mm + 5 * 12.8 * mm + 8 * mm
    boite_y0 = boite_top - boite_h
    rrect(c, 12 * mm, boite_y0, W - 24 * mm, boite_h, 3, fill=ACC_P)
    text(c, 16 * mm, boite_top - 10 * mm,
         "Dans ce livre · In this book", "Baloo2-Bold", 13, INK)
    modules = [
        ("M1", "Passerelle soroban", "8–11"),
        ("M2", "De 11 à 20", "12–17"),
        ("M3", "Jusqu'à 100", "18–23"),
        ("M4", "Addition sans retenue", "24–29"),
        ("M5", "Soustraction sans emprunt", "30–35"),
        ("M6", "Valeur des chiffres", "36–41"),
        ("M7", "Comparaison / ordres", "42–47"),
        ("M8", "Écoute 0-100", "48–53"),
        ("M9", "Formes et symétrie", "54–59"),
        ("M10", "Applications et monnaie", "60–65"),
        ("M11", "Révision et bilan", "66–77"),
    ]
    col_w = (W - 32 * mm) / 2
    for i, (m, tit, pages) in enumerate(modules):
        cx = 16 * mm + (i % 2) * col_w
        cy = boite_top - 17 * mm - (i // 2) * 12.8 * mm
        circle(c, cx + 2.2 * mm, cy + 2.2 * mm, 2.2 * mm, fill=ACC)
        text(c, cx + 6 * mm, cy + 1.1 * mm, f"{m} · {tit}",
             "Nunito-Bold", 9.5, INK)
        text(c, cx + 6 * mm, cy - 3.2 * mm, f"pages {pages}",
             "Nunito", 8, MUTED)
    # rituel de la séance (bande de 5 étapes)
    rituel_y = boite_y0 - 21 * mm
    text(c, 12 * mm, rituel_y + 15 * mm,
         "Le rituel de chaque séance · The session ritual",
         "Baloo2-Bold", 11.5, INK)
    etapes = [
        ("Découvre", "Discover"),
        ("Entraîne-toi", "Practise"),
        ("Compte de tête", "Mental maths"),
        ("Écoute", "Listen"),
        ("Résous", "Solve"),
    ]
    zone = W - 24 * mm
    fleche_zone = 7 * mm
    chip_w = (zone - 4 * fleche_zone) / 5
    for i, (fr_lab, en_lab) in enumerate(etapes):
        px = 12 * mm + i * (chip_w + fleche_zone)
        rrect(c, px, rituel_y, chip_w, 13 * mm, 3, fill=BLANC, stroke=ACC,
              lw=0.8)
        text(c, px + chip_w / 2, rituel_y + 7.6 * mm, fr_lab,
             "Nunito-Bold", 9.5, INK, align="c")
        text(c, px + chip_w / 2, rituel_y + 3.2 * mm, en_lab, "Nunito",
             8, MUTED, align="c")
        if i < 4:
            fleche_droite(c, px + chip_w + 1.2 * mm, rituel_y + 5 * mm,
                          fleche_zone - 2.4 * mm, 3 * mm, ACC, 1.1)
    assert rituel_y > 16 * mm, f"verso : rituel trop bas ({rituel_y/mm:.1f})"
    ruban_bas(c, W, H)
    credits(c, W)
    reglets(c, W, H, TRAIN)

def main():
    recto(os.path.join(OUT, "CI_couverture_recto.pdf"))
    verso(os.path.join(OUT, "CI_couverture_verso.pdf"))
    couture(os.path.join(OUT, "CI_couverture_complete.pdf"), 20 * mm)
    print("couverture ->", OUT)

if __name__ == "__main__":
    main()
