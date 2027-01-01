#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fiches « À la maison » CM1 — S1 à S35. Contenu IDENTIQUE au bloc H du
livre (directive : fiche dédiée ET dans le livre) : 8 compte-et-écris
(grille 4×2, étiquettes op_affiche) + 1 problème mot. Données reprises
des SEANCES des builds leçons CM1 (m1m4 / m5m8 / m9m11) ; réponses
vérifiées par assertions arithmétiques inline. Réaligné sur la grille
réelle du livre : les anciennes fiches utilisaient les builders legacy
(grille 12 calculs + 10 problèmes).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_cm1_m1m4 as m14
import build_cm1_m5m8 as m58
import build_cm1_m9m11 as m911
import build_kg_m1m2 as g
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")
os.makedirs(OUT, exist_ok=True)
W, H = 210 * mm, 297 * mm
NIV = 6
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

SEANCES = {}
SEANCES.update(m14.SEANCES)
SEANCES.update(m58.SEANCES)
SEANCES.update(m911.SEANCES)
assert sorted(SEANCES) == list(range(1, 36))


def fmt(n):
    """Séparateur de milliers par espace simple pour l'affichage."""
    return str(n) if not isinstance(n, int) or n < 10000 else \
        f"{n:,}".replace(",", " ")


def rep(c, x, y, s, size=10, align="c"):
    """Réponse en rouge (mode corrigé uniquement)."""
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)


def lbl_hw(item):
    """Étiquette d'un item hw : (a, op, b) ou entier (dictée)."""
    if isinstance(item, tuple):
        a, op, b = item[1]
        return f"{a} {g.op_affiche(op)} {b}"
    return str(item)


def entete_fiche(c, sp):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold",
         13, BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    titre = f"À la maison — {sp['titre'][0]}"
    x1 = W - M_D
    label = "Fiche · Homework sheet"
    lw_ = tw(label, "Nunito-Bold", 9) + 8 * mm
    dispo = x1 - lw_ - 4 * mm - tx
    taille = 18
    while tw(titre, "Baloo2-ExtraBold", taille) > dispo and taille > 12:
        taille -= 0.5
    assert tw(titre, "Baloo2-ExtraBold", taille) <= dispo, titre
    text(c, tx, y - 7.2 * mm, titre, "Baloo2-ExtraBold", taille, INK)
    text(c, tx, y - 12.4 * mm, f"Homework — {sp['titre'][1]}",
         "Nunito-Bold", 11, OAK_DARK)
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, label, ACC_P,
              couleur_texte=OAK_DARK, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm


def pied_fiche(c):
    yb = M_B - 6 * mm
    line(c, M_G, yb + 6 * mm, W - M_D, yb + 6 * mm, LINE, 0.7)
    text(c, (M_G + W - M_D) / 2, yb,
         "Abacus · Livre de l'élève · CM1 — Fiche à la maison · AICB · "
         "Oak International School", "Nunito", 8.2, MUTED, align="c")


def page_fiche(c, sp, corrige=False):
    S = sp["S"]
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    y = entete_fiche(c, sp)
    y -= 1.5 * mm
    y = consigne(c, x0, y,
                 "Do this sheet with someone at home. Show each problem "
                 "on your abacus first.",
                 "Fais cette fiche avec quelqu'un à la maison. Montre "
                 "chaque problème au boulier d'abord.", largeur, taille=11)
    y -= 1.5 * mm
    y = bande_bloc(c, x0, y, largeur, "H", "Tâches maison",
                   "Homework tasks", OAK)
    y -= 2 * mm
    t1 = sp["t1"]
    t2 = "Fiche à la maison : 8 compte-et-écris, 1 problème."
    text(c, x0 + 1 * mm, y - 4.4 * mm, t1, "Nunito-Bold", 10.5, INK)
    cx = x0 + 1 * mm
    lab = "Coche chaque jour · Tick each day :"
    text(c, cx, y - 9.2 * mm, lab, "Nunito", 9, INK_SOFT)
    cx += tw(lab, "Nunito", 9) + 4 * mm
    for j in ("Lun", "Mar", "Mer", "Jeu"):
        case_cocher(c, cx, y - 10.0 * mm, 4.6 * mm)
        text(c, cx + 5.6 * mm, y - 9.2 * mm, j, "Nunito", 9, INK_SOFT)
        cx += 14 * mm
    text(c, x0 + 1 * mm, y - 14.0 * mm, t2, "Nunito-Bold", 10.5, INK)
    y -= 18.0 * mm
    text(c, x0, y, "Calculs · Calculations :", "Nunito-Bold", 10.5, INK)
    y -= 2.5 * mm
    col4 = largeur / 4
    for i, item in enumerate(sp["hw"]):
        lbl = lbl_hw(item)
        v = sp["hw_ans"][i]
        cxx = x0 + (i % 4) * col4
        yy = y - 8.2 * mm - (i // 4) * 9 * mm
        text(c, cxx, yy, lbl, "Nunito-Bold", 10, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 10, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10) + 4.0 * mm
        boite_reponse(c, bxr, yy - 1.0 * mm, 8 * mm, 7 * mm)
        assert bxr + 8 * mm <= cxx + col4 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, fmt(v), 10)
    y = y - 8.2 * mm - 2 * 9 * mm - 8 * mm
    y = bande_bloc(c, x0, y, largeur, "P", "Problème — 1 problème mot",
                   "Word problem — solve at home", ACC)
    y -= 2 * mm
    fr, en, unite, valeur = sp["hw_pb"]
    zone = largeur - 14 * mm
    lignes = wrap(fr, "Nunito-Bold", 11, zone)
    assert len(lignes) == 1, f"problème sur 2 lignes : {fr}"
    text(c, x0 + 9 * mm, y - 3.6 * mm, lignes[0], "Nunito-Bold", 11, INK)
    y_en = y - 3.6 * mm - 5.0 * mm
    text(c, x0 + 9 * mm, y_en, en, "Nunito", 9.5, OAK_DARK)
    boite_reponse(c, x1 - 13 * mm, y_en - 2.2 * mm, 13 * mm, 8 * mm)
    if corrige:
        rep(c, x1 - 6.5 * mm, y_en + 0.2 * mm, fmt(valeur), 10)
    text(c, x1 - 15.5 * mm, y_en - 0.2 * mm, unite, "Nunito", 9, MUTED,
         align="r")
    y = y_en - 6.0 * mm
    aide = sp["aides"][-1]
    la = wrap(aide, "Nunito-SemiBold", 9, largeur - 14 * mm)
    for i, ln in enumerate(la):
        text(c, x0 + 9 * mm, y - i * 4.4 * mm, ln, "Nunito-SemiBold", 9,
             OAK_DARK)
    assert y - (len(la) - 1) * 4.4 * mm > 16 * mm, \
        f"fiche S{S} : contenu trop bas ({y/mm:.1f} mm)"
    pied_fiche(c)


def generer(S):
    sp = SEANCES[S]
    assert len(sp["hw"]) == 8
    for corrige, suffix in [(False, "devoirs"), (True,
                                                 "devoirs_corrige")]:
        path = os.path.join(OUT, f"CM1_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CM1 · Séance {S} — Fiche à la maison "
                   f"({sp['titre'][0]})" + (" — corrigé" if corrige
                                            else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_fiche(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))


def main():
    for S in sorted(SEANCES):
        generer(S)


if __name__ == "__main__":
    main()
