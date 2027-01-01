#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Fiches devoirs M8 (S26–29 : mesures et monnaie).
Gabarit identique à build_ce2_devoirs_m7.py : TACHES + HW12 (12 calculs)
+ HW_PB (LES 10 PROBLÈMES MOTS, identiques au bloc H du livre élève).
Le □ est rendu en case vectorielle (_texte_avec_case). Asserts partout.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import carte_page_local, M_G, M_D, M_H, M_B, rep
from build_ce2_m8 import _chk
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

MODULE_TAG = "Module 8 · Mesures et monnaie (classe)"

TITRES = {
    26: ("Les longueurs", "Measuring length"),
    27: ("Masses et contenances", "Weigh it, pour it"),
    28: ("La monnaie FCFA", "Money — FCFA"),
    29: ("Le point — mesures", "Measures review"),
}

TACHES = {
    26: ("1 · Mesure 3 objets de ta maison en cm puis en mm.",
         "2 · Récite : 1 m = 100 cm ; 1 cm = 10 mm ; 1 km = 1000 m."),
    27: ("1 · Pèse 1 kg de riz et lis les étiquettes g / kg.",
         "2 · Récite : 1 kg = 1000 g ; 1 L = 1000 mL."),
    28: ("1 · Compte ta tirelire et écris le total en F.",
         "2 · Joue au marchand : rends la monnaie sur 500 F."),
    29: ("1 · Refais une conversion, une masse et un rendu.",
         "2 · Prépare l'évaluation : mesures, monnaie, tables ×2–9."),
}

HW12 = {
    26: [("2 m en cm", 200), ("7 cm en mm", 70), ("30 mm en cm", 3),
         ("5 km en m", 5000), ("300 cm en m", 3), ("6×4", 24),
         ("1 m en mm", 1000), ("40 mm en cm", 4), ("9×3", 27),
         ("8×4", 32), ("4 km en m", 4000), ("7×5", 35)],
    27: [("1 kg en g", 1000), ("3 kg en g", 3000), ("4 kg en g", 4000),
         ("1 L en mL", 1000), ("2 L en mL", 2000), ("3 L en mL", 3000),
         ("500 g × 2", 1000), ("250 g × 4", 1000), ("7×8", 56),
         ("500 g × 6", 3000), ("6×9", 54), ("8×4", 32)],
    28: [("250+100 F", 350), ("400+150 F", 550), ("500−350 F", 150),
         ("500−450 F", 50), ("150×2 F", 300), ("200×3 F", 600),
         ("1000−250 F", 750), ("100×5 F", 500), ("500−50 F", 450),
         ("750−500 F", 250), ("300+200 F", 500), ("6×7", 42)],
    29: [("2 m en cm", 200), ("1 kg en g", 1000), ("500−350 F", 150),
         ("7×8", 56), ("1 L en mL", 1000), ("40 mm en cm", 4),
         ("150×2 F", 300), ("42÷6", 7), ("5 km en m", 5000),
         ("6×9", 54), ("500−200 F", 300), ("18÷6", 3)],
}

HW_PB = {
    26: [
        ("Longueur", "1/2 m de ficelle, en cm.", "1/2 m of string.",
         "cm", 50),
        ("Longueur", "Un crayon de 9 cm, en mm.", "A 9 cm pencil.",
         "mm", 90),
        ("Périmètre", "Un carré de 4 cm de côté : périmètre ?",
         "A square with 4 cm sides: perimeter ?", "cm", 16),
        ("Conversion", "3 km à pied, en m.", "3 km on foot.", "m", 3000),
        ("Deux étapes", "1 m de ruban ; 30 cm, puis 45 cm utilisés.",
         "1 m of ribbon; 30 cm then 45 cm used.", "cm", 25),
        ("Périmètre", "Un rectangle 8 cm × 2 cm : périmètre ?",
         "An 8 cm by 2 cm rectangle.", "cm", 20),
        ("Facteur manquant", "□ × 100 = 700. Quel est le facteur ?",
         "□ × 100 = 700. Find the factor.", "facteur", 7),
        ("Masses", "1 kg de farine, en g.", "1 kg of flour.", "g", 1000),
        ("Division", "50 cm partagés en 5 parts égales.",
         "50 cm in 5 equal parts.", "cm", 10),
        ("Classe", "Une table de 1 m 20 cm, en cm.",
         "A 1 m 20 cm table.", "cm", 120),
    ],
    27: [
        ("Masses", "1/2 kg de sucre, en g.", "1/2 kg of sugar.",
         "g", 500),
        ("Contenances", "1/2 L de jus, en mL.", "1/2 L of juice.",
         "mL", 500),
        ("Masses", "3 paquets de 500 g : total ?",
         "3 bags of 500 g.", "g", 1500),
        ("Contenances", "2 L répartis en 4 bouteilles égales.",
         "2 L into 4 equal bottles.", "mL", 500),
        ("Deux étapes", "1 kg 500 g ; 500 g utilisés, en g.",
         "1 kg 500 g; 500 g used.", "g", 1000),
        ("Division", "1000 g de riz en 4 sacs égaux.",
         "1000 g of rice in 4 equal bags.", "g", 250),
        ("Facteur manquant", "□ × 1000 = 5000. Facteur ?",
         "□ × 1000 = 5000. Find the factor.", "facteur", 5),
        ("Temps", "1/4 heure en minutes.", "1/4 hour in minutes.",
         "min", 15),
        ("Classe", "2 bouteilles de 1/2 L : total en mL.",
         "2 bottles of 1/2 L.", "mL", 1000),
        ("Contenants", "1 L = 4 verres ; 2 verres bus, en mL.",
         "1 L = 4 glasses; 2 drunk.", "mL", 500),
    ],
    28: [
        ("Achat", "3 stylos à 50 F : total ?", "3 pens at 50 F.",
         "F", 150),
        ("Rendu", "Achat 200 F ; tu donnes 500 F.",
         "You buy 200 F; you give 500 F.", "F", 300),
        ("Achat", "2 cahiers à 250 F : total ?",
         "2 notebooks at 250 F.", "F", 500),
        ("Rendu", "Achat 750 F ; tu donnes 1000 F.",
         "You buy 750 F; you give 1000 F.", "F", 250),
        ("Deux étapes", "120 F + 180 F ; tu donnes 500 F.",
         "120 F plus 180 F; you give 500 F.", "F", 200),
        ("Masses", "1 kg de riz à 400 F ; tu donnes 500 F.",
         "1 kg of rice at 400 F; you give 500 F.", "F", 100),
        ("Facteur manquant", "□ × 50 F = 300 F. Facteur ?",
         "□ × 50 F = 300 F. Find the factor.", "facteur", 6),
        ("Division", "600 F partagés en 3 parts égales.",
         "600 F in 3 equal parts.", "F", 200),
        ("Classe", "5 élèves donnent 100 F chacun.",
         "5 pupils give 100 F each.", "F", 500),
        ("Deux étapes", "Rendu de 500 F ; tu gardes 100 F de plus.",
         "Change from 500 F; keep 100 more.", "F", 300),
    ],
    29: [
        ("Longueur", "1/4 m de ruban, en cm.", "1/4 m of ribbon.",
         "cm", 25),
        ("Masses", "1/2 kg de farine, en g.", "1/2 kg of flour.",
         "g", 500),
        ("Monnaie", "2 cahiers à 175 F : total ?",
         "2 notebooks at 175 F.", "F", 350),
        ("Contenances", "3 bouteilles de 1/2 L : total en mL.",
         "3 bottles of 1/2 L.", "mL", 1500),
        ("Périmètre", "Un carré de 25 cm de côté : périmètre ?",
         "A square with 25 cm sides.", "cm", 100),
        ("Deux étapes", "1 L de jus ; 250 mL bus, en mL.",
         "1 L of juice; 250 mL drunk.", "mL", 750),
        ("Facteur manquant", "□ × 100 = 300. Facteur ?",
         "□ × 100 = 300. Find the factor.", "facteur", 3),
        ("Division", "1000 g de sucre en 4 pots égaux.",
         "1000 g of sugar in 4 pots.", "g", 250),
        ("Rendu", "Achat 475 F ; tu donnes 1000 F.",
         "You buy 475 F; you give 1000 F.", "F", 525),
        ("Temps", "1/2 heure en minutes.", "Half an hour.", "min", 30),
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
from build_ce2_m8 import SEANCES as SE_M8
for _s in (26, 27, 28, 29):
    assert HW12[_s] == SE_M8[_s]["hw"], f"hw divergent S{_s}"
    assert HW_PB[_s] == SE_M8[_s]["h_pb"], f"h_pb divergent S{_s}"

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
    if S in (22, 24, 26):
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
    for S in (26, 27, 28, 29):
        generer(S)


if __name__ == "__main__":
    main()
