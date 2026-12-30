#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Fiches devoirs M10 (S33–35 : géométrie, solides, bilan).
Gabarit identique à build_ce2_devoirs_m9.py : TACHES + HW12 (12 calculs)
+ HW_PB (LES 10 PROBLÈMES MOTS, identiques au bloc H du livre élève).
Le □ est rendu en case vectorielle (_texte_avec_case). Asserts partout.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import carte_page_local, M_G, M_D, M_H, M_B, rep
from build_ce2_m10 import _chk
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

MODULE_TAG = "Module 10 · Géométrie et bilan (classe)"

TITRES = {
    33: ("Les figures", "Shapes and symmetry"),
    34: ("Les solides", "3-D shapes and data"),
    35: ("Bilan final", "Final review"),
}

TACHES = {
    33: ("1 · Trouve 3 figures dans ta maison.",
         "2 · Récite : carré 4 côtés ; triangle 3 ; cercle 0 sommet."),
    34: ("1 · Trouve 2 solides dans ta cuisine.",
         "2 · Récite : cube 6 faces, 12 arêtes, 8 sommets."),
    35: ("1 · Refais 2 items du bilan à la maison.",
         "2 · Prépare le bilan : tables, conversions, monnaie, temps."),
}

HW12 = {
    33: [("3+4", 7), ("4×3", 12), ("4+3", 7), ("2×3", 6),
         ("5+5", 10), ("3×5", 15), ("4×4", 16), ("12÷3", 4),
         ("6÷2", 3), ("5×2", 10), ("7+3", 10), ("4÷2", 2)],
    34: [("6+12", 18), ("12−8", 4), ("6×2", 12), ("3+5", 8),
         ("12÷6", 2), ("8+8", 16), ("6×3", 18), ("24÷8", 3),
         ("7×4", 28), ("9×6", 54), ("36÷6", 6), ("8×5", 40)],
    35: [("6×7", 42), ("48÷8", 6), ("2 m en cm", 200),
         ("1 kg en g", 1000), ("1 h en min", 60), ("500−350 F", 150),
         ("1/2 de 18", 9), ("72÷9", 8), ("8×7", 56), ("1 jour en h", 24),
         ("9×9", 81), ("63÷7", 9)],
}

HW_PB = {
    33: [
        ("Figures", "Un carré : côtés ? Et sommets ?",
         "A square: sides? And vertices ?", "", 4),
        ("Triangle", "3 sommets de triangle, plus 3 : total.",
         "3 triangle vertices, plus 3.", "total", 6),
        ("Cercle", "0 sommet pour le cercle, plus 4 du carré.",
         "0 for the circle plus 4 for the square.", "total", 4),
        ("Deux étapes", "2 carrés : côtés en tout.",
         "2 squares: sides in all.", "côtés", 8),
        ("Symétrie", "1 axe du losange, 1 du carré : axes.",
         "1 axis each: axes in all.", "axes", 2),
        ("Division", "12 côtés partagés en 3 figures égales.",
         "12 sides in 3 equal figures.", "côtés", 4),
        ("Facteur manquant", "□ × 3 = 15. Facteur ?",
         "□ × 3 = 15. Find the factor.", "facteur", 5),
        ("Multiplication", "5 triangles : côtés en tout.",
         "5 triangles: sides in all.", "côtés", 15),
        ("Classe", "4 angles droits sur 2 carrés ?",
         "Right angles on 2 squares?", "angles", 8),
        ("Symétrie", "Un carré plié en 2 : parts égales.",
         "A square folded in 2.", "parts", 2),
    ],
    34: [
        ("Données", "4 cubes et 2 cylindres : solides.",
         "4 cubes and 2 cylinders.", "solides", 6),
        ("Faces", "2 cubes : faces en tout.",
         "2 cubes: faces in all.", "faces", 12),
        ("Arêtes", "Le cube a 12 arêtes ; le pavé aussi : total.",
         "Cube and cuboid edges.", "arêtes", 24),
        ("Sommets", "2 cubes : sommets en tout.",
         "2 cubes: vertices in all.", "sommets", 16),
        ("Deux étapes", "5 sphères, 1 cassée : restantes.",
         "5 spheres, 1 broken: left.", "sphères", 4),
        ("Division", "12 arêtes partagées sur 2 cubes.",
         "12 edges on 2 cubes.", "arêtes", 6),
        ("Facteur manquant", "□ × 6 = 18. Facteur ?",
         "□ × 6 = 18. Find the factor.", "facteur", 3),
        ("Multiplication", "3 cylindres : faces plates en tout.",
         "3 cylinders: flat faces.", "faces", 6),
        ("Classe", "8 solides ; 3 sur la table : reste.",
         "8 solids; 3 on the table: left.", "solides", 5),
        ("Temps", "1/2 heure pour ranger, en min.",
         "Half an hour to tidy.", "min", 30),
    ],
    35: [
        ("Multiplication", "7 sacs de 6 oranges.",
         "7 bags of 6 oranges.", "oranges", 42),
        ("Mesures", "1/2 kg de farine, en g.",
         "Half a kg of flour.", "g", 500),
        ("Division", "54 oranges en 6 paniers.",
         "54 oranges in 6 baskets.", "oranges", 9),
        ("Monnaie", "Achat 300 F ; rendu de 500 F.",
         "You buy 300 F; change from 500 F.", "F", 200),
        ("Temps", "De 8 h à 8 h 30, en minutes.",
         "From 8:00 to 8:30.", "min", 30),
        ("Longueur", "Un carré de 6 cm : périmètre.",
         "A square with 6 cm sides.", "cm", 24),
        ("Facteur manquant", "□ × 8 = 64. Facteur ?",
         "□ × 8 = 64. Find the factor.", "facteur", 8),
        ("Masses", "2 kg de riz, en g.", "2 kg of rice.", "g", 2000),
        ("Fractions", "1/3 de 15 galettes.",
         "1/3 of 15 cakes.", "galettes", 5),
        ("Deux étapes", "150 F + 250 F ; tu donnes 1000 F.",
         "150 F plus 250 F; you give 1000 F.", "F", 600),
    ],
}

# ------------------------------------------------------------------ asserts
for _s, _lst in HW12.items():
    assert len(_lst) == 12, _s
    for _lbl, _v in _lst:
        _chk(_lbl, _v)
for _s, _lst in HW_PB.items():
    assert len(_lst) == 10, _s
    for _ty, _fr, _en, _u, _a in _lst:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10
# cohérence livre ↔ fiche
from build_ce2_m10 import SEANCES as SE_M10
for _s in (33, 34, 35):
    assert HW12[_s] == SE_M10[_s]["hw"], f"hw divergent S{_s}"
    assert HW_PB[_s] == SE_M10[_s]["h_pb"], f"h_pb divergent S{_s}"

# ------------------------------------------------------------------ outils
def _texte_avec_case(c, x, y, txt, font="Nunito-Bold", taille=10,
                     couleur=INK, case=6.0, case_h=None):
    """Dessine txt ; chaque □ devient une case vectorielle inline.
    Retourne la largeur totale utilisée."""
    parts = txt.split("□")
    cx = x
    ch = case_h if case_h else case
    for j, seg in enumerate(parts):
        if j:
            rrect(c, cx, y - ch / 3.0, case, ch, 1.0, fill=BLANC,
                  stroke=INK_SOFT, lw=0.7)
            cx += case + taille * 0.28 * mm
        if seg:
            text(c, cx, y, seg, font, taille, couleur)
            cx += tw(seg, font, taille)
    return cx - x


def entete(c, S):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{S}", "Baloo2-ExtraBold", 13,
         BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    text(c, tx, y - 7.2 * mm, f"À la maison — {TITRES[S][0]}",
         "Baloo2-ExtraBold", 17, INK)
    text(c, tx, y - 12.4 * mm, f"Homework — {TITRES[S][1]}",
         "Nunito-Bold", 10.5, OAK_DARK)
    x1 = W - M_D
    lab = "Fiche · Homework sheet"
    lw_ = tw(lab, "Nunito-Bold", 9) + 8 * mm
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, lab, ACC_P,
              couleur_texte=OAK_DARK, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 19.5 * mm


def page_fiche(c, S, corrige):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True,
                                            sp={"S": S,
                                                "pages": (2 * S + 6,
                                                          2 * S + 7)})
    largeur = x1 - x0
    y = entete(c, S)
    y = consigne(c, x0, y,
                 "Do this sheet with someone at home. Write the units "
                 "first.",
                 "Fais cette fiche avec quelqu'un à la maison. Écris les "
                 "unités d'abord.",
                 largeur, taille=11)
    y -= 2.5 * mm
    # ---------------- H · Tâches maison
    y = bande_bloc(c, x0, y, largeur, "H", "Tâches maison",
                   "Homework tasks", OAK)
    y -= 1.6 * mm
    t1, t2 = TACHES[S]
    yy = y - 4.6 * mm
    _texte_avec_case(c, x0 + 2 * mm, yy, t1[4:], "Nunito-Bold", 10.5)
    yy -= 6.2 * mm
    text(c, x0 + 2 * mm, yy, t2[4:], "Nunito-Bold", 10.5, INK)
    if S in (33, 34):
        yy -= 7.0 * mm
        text(c, x0 + 2 * mm, yy, "Coche chaque jour · Tick each day :",
             "Nunito", 9.5, MUTED)
        jx = x0 + 58 * mm
        for j in ("Lun", "Mar", "Mer", "Jeu"):
            case_cocher(c, jx, yy - 1.2 * mm)
            text(c, jx + 5.5 * mm, yy, j, "Nunito", 9.5, INK)
            jx += 15 * mm
        y = yy - 3.4 * mm
    else:
        y = yy - 3.4 * mm
    # ---------------- Calculs
    text(c, x0, y - 1.2 * mm, "Calculs · Calculations :",
         "Nunito-Bold", 10.5, INK)
    y -= 4.2 * mm
    col6 = largeur / 3
    for i, (lbl, v) in enumerate(HW12[S]):
        cxx = x0 + (i % 3) * col6
        yy = y - 7.2 * mm - (i // 3) * 9.8 * mm
        parts = lbl.split("□")
        txx = cxx
        for j, seg in enumerate(parts):
            if j:
                rrect(c, txx, yy - 0.8 * mm, 3.0 * mm, 2.7 * mm, 0.8,
                      fill=BLANC, stroke=INK_SOFT, lw=0.6)
                txx += 3.7 * mm
            if seg:
                text(c, txx, yy, seg, "Nunito-Bold", 9.5, INK)
                txx += tw(seg, "Nunito-Bold", 9.5)
        text(c, txx + 1.0 * mm, yy, "=", "Nunito-Bold", 9.5, INK)
        bxr = txx + 4.2 * mm
        boite_reponse(c, bxr, yy - 0.8 * mm, 8 * mm, 6 * mm)
        assert bxr + 8 * mm <= cxx + col6 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, str(v), 9.5)
    y = y - 7.2 * mm - 3 * 9.8 * mm - 1.0 * mm
    # ---------------- Problèmes
    yb = y - 2.0 * mm
    y = bande_bloc(c, x0, yb, largeur, "P", "Problèmes — 10 problèmes mots",
                   "Word problems — solve at home", ACC)
    y -= 1.3 * mm
    pitch = 12.6 * mm
    for i, (ty, fr, en, unite, val) in enumerate(HW_PB[S]):
        yy = y - 3.9 * mm
        num_item(c, x0, yy + 0.5 * mm, str(i + 1), ACC, r=2.7 * mm)
        txu = _texte_avec_case(c, x0 + 9 * mm, yy, fr, "Nunito-Bold",
                               10.5, case_h=4.6)
        _texte_avec_case(c, x0 + 9 * mm, yy - 4.5 * mm, en, "Nunito", 9,
                         OAK_DARK, case=3.2, case_h=3.0)
        chw = tw(ty, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en, "Nunito", 9) + 3 * mm
        if chx + chw > x1 - 34 * mm:
            chx = x0 + 9 * mm
            text(c, chx, yy - 8.8 * mm, ty, "Nunito-Bold", 8.5, OAK_DARK)
        else:
            rrect(c, chx, yy - 6.2 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
            text(c, chx + chw / 2, yy - 4.7 * mm, ty, "Nunito-Bold", 8.5,
                 OAK_DARK, align="c")
        bw = 13 * mm
        boite_reponse(c, x1 - bw, yy - 3.0 * mm, bw, 8 * mm)
        if corrige:
            rep(c, x1 - bw / 2, yy - 0.7 * mm, str(val), 9.5)
        text(c, x1 - bw - tw(unite, "Nunito", 9) - 2.5 * mm, yy - 1.6 * mm,
             unite, "Nunito", 9, MUTED, align="r")
        assert txu < x1 - bw - 20 * mm, fr
        y -= pitch
    assert y > y_bot + 2 * mm, f"S{S} : fiche trop pleine ({y / mm:.1f} mm)"


def generer(S):
    for corrige, suffix in [(False, "devoirs"), (True, "devoirs_corrige")]:
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — fiche à la maison"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_fiche(c, S, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))


def main():
    for S in (33, 34, 35):
        generer(S)


if __name__ == "__main__":
    main()
