#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Fiches devoirs M7 (S22–25 : fractions).
Gabarit identique à build_ce2_devoirs_m6.py : TACHES + HW12 (12 calculs)
+ HW_PB (LES 10 PROBLÈMES MOTS, identiques au bloc H du livre élève).
Le □ est rendu en case vectorielle (_texte_avec_case). Asserts partout.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import carte_page_local, M_G, M_D, M_H, M_B, rep
from build_ce2_m7 import _chk
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

MODULE_TAG = "Module 7 · Fractions (classe)"

TITRES = {
    22: ("Fractions d'un tout", "Fractions of a whole"),
    23: ("Fractions et longueurs", "Fractions on a length"),
    24: ("+ et − des fractions", "Add and subtract fractions"),
    25: ("Le point — fractions", "Fractions review"),
}

TACHES = {
    22: ("1 · Plie une feuille en 2 puis en 4 parts égales, colorie 1/4.",
         "2 · Demande à un adulte de te dicter des fractions."),
    23: ("1 · Montre 1/2 m et 1/4 m avec tes mains, puis mesure.",
         "2 · Récite : 1/2 = 2/4 = 4/8."),
    24: ("1 · Dessine une addition et une soustraction de fractions.",
         "2 · Récite : même dénominateur, seuls les hauts changent."),
    25: ("1 · Explique 1/2 = 2/4 avec une feuille pliée.",
         "2 · Prépare l'évaluation : fractions et tables ×2–9."),
}

HW12 = {
    22: [("1/2 de 8", 4), ("1/2 de 10", 5), ("1/3 de 9", 3),
         ("1/4 de 12", 3), ("1/2 de 16", 8), ("1/3 de 12", 4),
         ("1/4 de 8", 2), ("1/2 de 14", 7), ("1/3 de 15", 5),
         ("1/4 de 16", 4), ("1/2 de 20", 10), ("1/3 de 18", 6)],
    23: [("1/2 de 10", 5), ("1/4 de 20", 5), ("3/4 de 12", 9),
         ("2/3 de 9", 6), ("1/2 de 22", 11), ("1/4 de 24", 6),
         ("3/4 de 8", 6), ("2/4 de 12", 6), ("1/3 de 15", 5),
         ("3/4 de 20", 15), ("1/2 de 30", 15), ("2/3 de 12", 8)],
    24: [("1/4+2/4", "3/4"), ("3/8+2/8", "5/8"), ("2/5+1/5", "3/5"),
         ("4/6+1/6", "5/6"), ("2/7+3/7", "5/7"), ("1/3+1/3", "2/3"),
         ("3/4−1/4", "2/4"), ("5/8−2/8", "3/8"), ("4/5−1/5", "3/5"),
         ("6/9−2/9", "4/9"), ("5/6−3/6", "2/6"), ("7/8−3/8", "4/8")],
    25: [("1/2 de 12", 6), ("1/3 de 15", 5), ("1/4 de 20", 5),
         ("3/4 de 12", 9), ("2/3 de 12", 8), ("1/3 de 9", 3),
         ("42÷6", 7), ("18÷6", 3), ("7×8", 56),
         ("1/4+2/4", "3/4"), ("6/8−2/8", "4/8"), ("5/8−3/8", "2/8")],
}

HW_PB = {
    22: [
        ("Partage", "Une pomme en 2 parts égales : une part ?",
         "An apple in 2 equal shares.", "part", "1/2"),
        ("Partage", "Un pain en 3 parts égales : une part ?",
         "A bread in 3 equal shares.", "part", "1/3"),
        ("Division", "1/4 des 20 billes du sac.",
         "1/4 of the bag's 20 marbles.", "billes", 5),
        ("Deux étapes", "1/2 de 10 crayons, puis 3 de plus.",
         "1/2 of 10 pencils, then 3 more.", "crayons", 8),
        ("Temps", "1/2 heure en minutes ?", "Half an hour in minutes.",
         "min", 30),
        ("Longueur", "1/4 m en cm ?", "1/4 of a metre in cm.", "cm", 25),
        ("Facteur manquant", "□ × 2 = 14. Quel est le facteur ?",
         "□ × 2 = 14. Find the factor.", "facteur", 7),
        ("Masses", "1/2 kg en grammes ?", "Half a kilogram in grams.",
         "g", 500),
        ("Classe", "1/3 des 24 élèves lisent.",
         "1/3 of the 24 pupils read.", "élèves", 8),
        ("Contenants", "1/4 des 8 verres sont pleins.",
         "1/4 of the 8 glasses are full.", "verres", 2),
    ],
    23: [
        ("Longueur", "1/2 m de ficelle, en cm.", "1/2 m of string.",
         "cm", 50),
        ("Longueur", "1/4 m de ruban, en cm.", "1/4 m of ribbon.",
         "cm", 25),
        ("Équivalence", "4/8 du mur peint = fraction simple ?",
         "4/8 of the wall = simple fraction ?", "du mur", "1/2"),
        ("Équivalence", "2/6 du chemin = fraction simple ?",
         "2/6 of the path = simple fraction ?", "du chemin", "1/3"),
        ("Division", "1/3 des 15 cartes.", "1/3 of the 15 cards.",
         "cartes", 5),
        ("Deux étapes", "3/4 de 12 billes, puis 2 perdues.",
         "3/4 of 12 marbles, then 2 lost.", "billes", 7),
        ("Facteur manquant", "□ × 3 = 15. Quel est le facteur ?",
         "□ × 3 = 15. Find the factor.", "facteur", 5),
        ("Masses", "1/4 kg en grammes.", "1/4 kg in grams.", "g", 250),
        ("Temps", "1/4 heure en minutes.", "1/4 hour in minutes.",
         "min", 15),
        ("Classe", "1/2 des 28 élèves sont filles.",
         "1/2 of the 28 pupils are girls.", "élèves", 14),
    ],
    24: [
        ("Addition", "1/6 L + 2/6 L d'eau.", "1/6 L plus 2/6 L of water.",
         "L", "3/6"),
        ("Addition", "2/8 + 3/8 du sable.", "2/8 plus 3/8 of the sand.",
         "du sable", "5/8"),
        ("Soustraction", "Un pot plein (5/5) ; 2/5 bus.",
         "A full pot (5/5); 2/5 drunk.", "reste", "3/5"),
        ("Soustraction", "4/4 du gâteau ; 1/4 mangé.",
         "4/4 of the cake; 1/4 eaten.", "reste", "3/4"),
        ("Deux étapes", "Tu bois 1/4 puis 1/4 de lait.",
         "You drink 1/4 then 1/4 of milk.", "du lait", "2/4"),
        ("Temps", "1/4 h de lecture + 2/4 h.",
         "1/4 h plus 2/4 h of reading.", "h", "3/4"),
        ("Longueur", "1 m de fil = 4/4 ; 3/4 utilisés.",
         "1 m of thread = 4/4; 3/4 used.", "reste", "1/4"),
        ("Facteur manquant", "3/8 + □/8 = 7/8. Numérateur ?",
         "3/8 + □/8 = 7/8. Find the numerator.", "numérateur", 4),
        ("Masses", "1/2 kg + 1/2 kg de riz.",
         "1/2 kg plus 1/2 kg of rice.", "kg", "1"),
        ("Classe", "2/7 des livres + 3/7 des livres.",
         "2/7 plus 3/7 of the books.", "des livres", "5/7"),
    ],
    25: [
        ("Fraction d'un tout", "Une crêpe en 4 parts : une part ?",
         "A pancake in 4 equal parts.", "part", "1/4"),
        ("Division", "1/2 des 16 billes.", "1/2 of the 16 marbles.",
         "billes", 8),
        ("Équivalence", "2/8 du mur = fraction simple ?",
         "2/8 of the wall = simple fraction ?", "du mur", "1/4"),
        ("Addition", "2/9 + 3/9 du sachet.",
         "2/9 plus 3/9 of the bag.", "du sachet", "5/9"),
        ("Soustraction", "7/10 du gâteau ; 3/10 mangés.",
         "7/10 of the cake; 3/10 eaten.", "reste", "4/10"),
        ("Deux étapes", "1/2 de 14 carrés, puis 2 cassés.",
         "1/2 of 14 squares, then 2 broken.", "carrés", 5),
        ("Temps", "1/4 h + 1/4 h de jeu.", "1/4 h plus 1/4 h of play.",
         "h", "2/4"),
        ("Longueur", "3/4 m de ruban, en cm.", "3/4 m of ribbon.",
         "cm", 75),
        ("Facteur manquant", "□ × 6 = 42. Quel est le facteur ?",
         "□ × 6 = 42. Find the factor.", "facteur", 7),
        ("Masses", "1/4 kg de farine, en g.", "1/4 kg of flour.",
         "g", 250),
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
        assert isinstance(_a, (int, str)) and len(_fr) > 10
# cohérence livre ↔ fiche
from build_ce2_m7 import SEANCES as SE_M7
for _s in (22, 23, 24, 25):
    assert HW12[_s] == SE_M7[_s]["hw"], f"hw divergent S{_s}"
    assert HW_PB[_s] == SE_M7[_s]["h_pb"], f"h_pb divergent S{_s}"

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
                 "Do this sheet with someone at home. Show each problem "
                 "on paper first.",
                 "Fais cette fiche avec quelqu'un à la maison. Dessine "
                 "chaque problème d'abord.",
                 largeur, taille=11)
    y -= 2.5 * mm
    # ---------------- H · Tâches maison
    y = bande_bloc(c, x0, y, largeur, "H", "Tâches maison",
                   "Homework tasks", OAK)
    y -= 1.6 * mm
    t1, t2 = TACHES[S]
    yy = y - 4.6 * mm
    w1 = _texte_avec_case(c, x0 + 2 * mm, yy, t1[4:], "Nunito-Bold", 10.5)
    yy -= 6.2 * mm
    text(c, x0 + 2 * mm, yy, t2[4:], "Nunito-Bold", 10.5, INK)
    if S in (22, 24):
        yy -= 7.0 * mm
        text(c, x0 + 2 * mm, yy, "Coche chaque jour · Tick each day :",
             "Nunito", 9.5, MUTED)
        jx = x0 + 52 * mm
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
    col6 = largeur / 6
    for i, (lbl, v) in enumerate(HW12[S]):
        cxx = x0 + (i % 6) * col6
        yy = y - 7.2 * mm - (i // 6) * 9.8 * mm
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
    y = y - 7.2 * mm - 9.8 * mm - 1.0 * mm
    # ---------------- Problèmes
    yb = y - 2.0 * mm
    y = bande_bloc(c, x0, yb, largeur, "P", "Problèmes — 10 problèmes mots",
                   "Word problems — solve at home", ACC)
    y -= 1.3 * mm
    pitch = 14.6 * mm
    for i, (ty, fr, en, unite, val) in enumerate(HW_PB[S]):
        yy = y - 3.9 * mm
        num_item(c, x0, yy + 0.5 * mm, str(i + 1), ACC, r=2.7 * mm)
        txu = _texte_avec_case(c, x0 + 9 * mm, yy, fr, "Nunito-Bold",
                               10.5, case_h=4.6)
        if "□" in en:
            _texte_avec_case(c, x0 + 9 * mm, yy - 4.7 * mm, en, "Nunito",
                             9, OAK_DARK, case=4.6, case_h=3.4)
        else:
            text(c, x0 + 9 * mm, yy - 4.7 * mm, en, "Nunito", 9, OAK_DARK)
        chw = tw(ty, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en, "Nunito", 9) + 3 * mm
        if chx + chw > x1 - 34 * mm:
            chx = x0 + 9 * mm
            text(c, chx, yy - 9.2 * mm, ty, "Nunito-Bold", 8.5, OAK_DARK)
        else:
            rrect(c, chx, yy - 6.6 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
            text(c, chx + chw / 2, yy - 5.1 * mm, ty, "Nunito-Bold", 8.5,
                 OAK_DARK, align="c")
        bw = 13 * mm
        boite_reponse(c, x1 - bw, yy - 3.2 * mm, bw, 8 * mm)
        if corrige:
            rep(c, x1 - bw / 2, yy - 0.9 * mm, str(val), 9.5)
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
    for S in (22, 23, 24, 25):
        generer(S)


if __name__ == "__main__":
    main()
