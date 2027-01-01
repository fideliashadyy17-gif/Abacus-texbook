#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Fiches devoirs M9 (S30–32 : le temps).
Gabarit identique à build_ce2_devoirs_m8.py : TACHES + HW12 (12 calculs)
+ HW_PB (LES 10 PROBLÈMES MOTS, identiques au bloc H du livre élève).
Le □ est rendu en case vectorielle (_texte_avec_case). Asserts partout.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import carte_page_local, M_G, M_D, M_H, M_B, rep
from build_ce2_m9 import _chk
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

MODULE_TAG = "Module 9 · Le temps (classe)"

TITRES = {
    30: ("L'heure", "Telling time"),
    31: ("Les durées", "Elapsed time"),
    32: ("Le point — temps", "Time review"),
}

TACHES = {
    30: ("1 · Lis l'heure sur 3 horloges de la maison.",
         "2 · Récite : 1 h = 60 min ; 1/2 h = 30 min."),
    31: ("1 · Note l'heure de 3 moments de ta journée.",
         "2 · Récite : 1 jour = 24 h ; 1 semaine = 7 jours."),
    32: ("1 · Refais une conversion et une durée.",
         "2 · Prépare l'évaluation : temps, tables ×2–9."),
}

HW12 = {
    30: [("1 h en min", 60), ("2 h en min", 120), ("60 min en h", 1),
         ("120 min en h", 2), ("180 min en h", 3), ("30+30", 60),
         ("60−15", 45), ("45+15", 60), ("6×5", 30), ("7×4", 28),
         ("9×4", 36), ("8×6", 48)],
    31: [("1 jour en h", 24), ("2 jours en h", 48), ("48 h en jours", 2),
         ("1 sem en j", 7), ("2 sem en j", 14), ("24−12", 12),
         ("7×3", 21), ("48÷24", 2), ("30+30", 60), ("6×9", 54),
         ("42÷6", 7), ("14−7", 7)],
    32: [("1 h en min", 60), ("120 min en h", 2), ("2 h en min", 120),
         ("1 jour en h", 24), ("180 min en h", 3), ("48 h en jours", 2),
         ("60−45", 15), ("90+30", 120), ("7×8", 56), ("56÷8", 7),
         ("8×9", 72), ("63÷9", 7)],
}

HW_PB = {
    30: [
        ("Heures", "60 min de lecture, en heures.",
         "60 min of reading, in hours.", "h", 1),
        ("Minutes", "3 quarts d'heure, en minutes.",
         "3 quarter hours.", "min", 45),
        ("Durée", "De 9 h à 11 h : combien d'heures ?",
         "From 9:00 to 11:00.", "h", 2),
        ("Minutes", "1/2 heure, en minutes.", "Half an hour.", "min", 30),
        ("Deux étapes", "45 min de maths, puis 45 min de lecture.",
         "45 min maths, then 45 min reading.", "min", 90),
        ("Division", "60 min partagées en 4 exercices égaux.",
         "60 min in 4 equal exercises.", "min", 15),
        ("Facteur manquant", "□ × 60 = 180. Quel est le facteur ?",
         "□ × 60 = 180. Find the factor.", "facteur", 3),
        ("Horloge", "Il est 3 h ; dans 1 h, quelle heure ?",
         "It is 3 h; in 1 h, what time ?", "h", 4),
        ("Jours", "2 jours, en heures.", "2 days, in hours.", "h", 48),
        ("Temps", "1/4 heure en minutes.", "A quarter hour.", "min", 15),
    ],
    31: [
        ("Jours", "48 h de route, en jours.",
         "48 h of travel, in days.", "jours", 2),
        ("Heures", "1 jour et demi, en heures.", "A day and a half.",
         "h", 36),
        ("Durée", "De 8 h 30 à 9 h, en minutes.",
         "From 8:30 to 9:00.", "min", 30),
        ("Division", "24 h partagés en 6 parts égales.",
         "24 h in 6 equal parts.", "h", 4),
        ("Deux étapes", "48 h de voyage ; 12 h faites, reste en h.",
         "48 h trip; 12 h done: hours left ?", "h", 36),
        ("Semaines", "14 jours, en semaines.", "14 days, in weeks.",
         "sem", 2),
        ("Facteur manquant", "□ × 24 = 48. Facteur ?",
         "□ × 24 = 48. Find the factor.", "facteur", 2),
        ("Durée", "De 10 h à 10 h 45, en minutes.",
         "From 10:00 to 10:45.", "min", 45),
        ("Multiplication", "3 séances de 2 h, en minutes.",
         "3 sessions of 2 h.", "min", 360),
        ("Temps", "1/2 jour, en heures.", "Half a day.", "h", 12),
    ],
    32: [
        ("Heures", "180 min de classe, en heures.",
         "180 min of class, in hours.", "h", 3),
        ("Minutes", "1/4 h de sport, en minutes.",
         "A quarter hour of sport.", "min", 15),
        ("Durée", "De 8 h à 8 h 50, en minutes.",
         "From 8:00 to 8:50.", "min", 50),
        ("Jours", "72 h, en jours.", "72 h, in days.", "jours", 3),
        ("Deux étapes", "1 h de jeu ; 20 min faites, reste en min.",
         "1 h of play; 20 min used: minutes left ?", "min", 40),
        ("Facteur manquant", "□ × 60 = 240. Facteur ?",
         "□ × 60 = 240. Find the factor.", "facteur", 4),
        ("Multiplication", "4 quarts d'heure, en minutes.",
         "4 quarter hours.", "min", 60),
        ("Division", "120 min partagées en 3 parts égales.",
         "120 min in 3 equal parts.", "min", 40),
        ("Horloge", "9 h + 2 h : quelle heure ?",
         "9 h plus 2 h: what time ?", "h", 11),
        ("Temps", "1/4 jour, en heures.", "A quarter of a day.",
         "h", 6),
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
from build_ce2_m9 import SEANCES as SE_M9
for _s in (30, 31, 32):
    assert HW12[_s] == SE_M9[_s]["hw"], f"hw divergent S{_s}"
    assert HW_PB[_s] == SE_M9[_s]["h_pb"], f"h_pb divergent S{_s}"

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
    if S in (30, 31):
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
    for S in (30, 31, 32):
        generer(S)


if __name__ == "__main__":
    main()
