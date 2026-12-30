#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fiches « À la maison » CM2 — S1 à S35 (modules M1 à M11).
Contenu IDENTIQUE au bloc H du livre (directive : fiche dédiée ET dans
le livre) : 2 tâches, 12 calculs (grille 4×3, étiquettes de grands
nombres), 10 problèmes mots. Données reprises des SEANCES des builds
leçons ; réponses vérifiées par assertions arithmétiques inline.
"""
import os
import re as _re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_cm2_m1m2 as m12
import build_cm2_m3m4 as m34
import build_cm2_m5m6 as m56
import build_cm2_m7m8 as m78
import build_cm2_m9m10 as m9m10
import build_cm2_m11 as m11
from build_cm2_m1m2 import rep, fmt, W, H, ACC, ACC_P
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = m12.OUT
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

SEANCES = {}
SEANCES.update(m12.SEANCES)
SEANCES.update(m34.SEANCES)
SEANCES.update(m56.SEANCES)
SEANCES.update(m78.SEANCES)
SEANCES.update(m9m10.SEANCES)
SEANCES.update(m11.SEANCES)
assert sorted(SEANCES) == list(range(1, 36))


def _texte_avec_case(c, x, y, fr, taille, maxw, cw=6.5,
                     chh=4.6, font="Nunito-Bold", couleur=INK):
    gauche, droite = fr.split("□")
    wg = tw(gauche, font, taille)
    wd = tw(droite, font, taille)
    wcase = cw * mm
    total = wg + wcase + wd
    assert total <= maxw, f"ligne facteur manquant trop longue : {fr}"
    text(c, x, y, gauche, font, taille, couleur)
    rrect(c, x + wg + 0.8 * mm, y - chh * 0.25 * mm, wcase, chh * mm, 1.2,
          fill=BLANC, stroke=ACC, lw=0.9)
    text(c, x + wg + wcase + 1.6 * mm, y, droite, font, taille, couleur)
    return total


def entete_fiche(c, sp):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold", 13,
         BLANC, align="c")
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
         "Abacus · Livre de l'élève · CM2 — Fiche à la maison · AICB · "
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
                 "Do this sheet with someone at home. Show each problem on "
                 "your abacus first.",
                 "Fais cette fiche avec quelqu'un à la maison. Montre chaque "
                 "problème au boulier d'abord.", largeur, taille=11)
    y -= 1.5 * mm
    y = bande_bloc(c, x0, y, largeur, "H", "Tâches maison",
                   "Homework tasks", OAK)
    y -= 2 * mm
    t1, t2 = sp["h_t1"], sp["h_t2"]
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
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 4) * col4
        yy = y - 8.2 * mm - (i // 4) * 9 * mm
        text(c, cxx, yy, lbl, "Nunito-Bold", 10, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 10, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10) + 4.0 * mm
        boite_reponse(c, bxr, yy - 1.0 * mm, 8 * mm, 7 * mm)
        assert bxr + 8 * mm <= cxx + col4 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            vs = fmt(v) if isinstance(v, int) else str(v)
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, vs, 10)
    y = y - 8.2 * mm - 2 * 9 * mm - 8 * mm
    y = bande_bloc(c, x0, y, largeur, "P", "Problèmes — 10 problèmes mots",
                   "Word problems — solve at home", ACC)
    y -= 2 * mm
    probs = sp["h_pb"]
    assert len(probs) == 10
    for k, (ty, fr, en, unite, valeur) in enumerate(probs):
        num_item(c, x0, y - 4.6 * mm, str(k + 1), ACC, r=2.7 * mm)
        chw = tw(ty, "Nunito-Bold", 7.5) + 4.5 * mm
        chx = x1 - 30 * mm - chw
        rrect(c, chx, y - 5.8 * mm, chw, 4.6 * mm, 2.3 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y - 4.5 * mm, ty, "Nunito-Bold", 7.5,
             OAK_DARK, align="c")
        zone = (chx - x0) - 10 * mm
        y_fr0 = y - 3.6 * mm
        if "□" in fr:
            _texte_avec_case(c, x0 + 9 * mm, y_fr0, fr, 10.5, zone)
        else:
            lignes = wrap(fr, "Nunito-Bold", 10.5, zone)
            assert len(lignes) == 1, f"problème sur 2 lignes : {fr}"
            text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.5 * mm
        if "□" in en:
            _texte_avec_case(c, x0 + 9 * mm, y_en, en, 9, zone,
                             cw=4.6, chh=3.4, font="Nunito",
                             couleur=OAK_DARK)
        else:
            text(c, x0 + 9 * mm, y_en, en, "Nunito", 9, OAK_DARK)
        boite_reponse(c, x1 - 13 * mm, y_en - 2.2 * mm, 13 * mm, 8 * mm)
        if corrige:
            vs = fmt(valeur) if isinstance(valeur, int) else str(valeur)
            rep(c, x1 - 6.5 * mm, y_en + 0.2 * mm, vs, 10)
        text(c, x1 - 15.5 * mm, y_en - 0.2 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        assert y_en > 13 * mm
        y = y_en - 5.6 * mm
    assert y > 16 * mm, f"fiche S{S} : contenu trop bas ({y/mm:.1f} mm)"
    pied_fiche(c)


def generer(S):
    sp = SEANCES[S]
    assert len(sp["hw"]) == 12 and len(sp["h_pb"]) == 10
    for corrige, suffix in [(False, "devoirs"), (True, "devoirs_corrige")]:
        path = os.path.join(OUT, f"CM2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CM2 · Séance {S} — Fiche à la maison "
                   f"({sp['titre'][0]})" + (" — corrigé" if corrige else ""))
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
