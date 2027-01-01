#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fiches « À la maison » CE2 — Module M5 (grands nombres, S17–19).
Même gabarit : tâches maison, 12 calculs, 10 PROBLÈMES MOTS.
Réponses vérifiées par assertions arithmétiques inline.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ce2_seance as eleve
from build_ce2_seance import rep
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = eleve.OUT
W, H = eleve.W, eleve.H
NIV = eleve.NIV
ACC, ACC_P = eleve.ACC, eleve.ACC_P
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
MODULE_TAG = "Module 6 · Division (classe)"

TITRES = {
    20: ("Le sens de ÷", "The meaning of ÷"),
    21: ("÷ : l'inverse de ×", "Division: the inverse of ×"),
}
TACHES = {
    20: ("1 · Chaque jour, partage 12 objets en groupes égaux.",
         "2 · Vérifie au boulier : 3 × 4 = 12 (l'inverse)."),
    21: ("1 · Récite une famille : 6 × 7 = 42, 42 ÷ 6 = 7, 42 ÷ 7 = 6.",
         "2 · Demande à un adulte de te dicter des divisions."),
}
HW12 = {
    20: [("6÷2", 3), ("8÷4", 2), ("10÷5", 2), ("12÷3", 4),
         ("9÷3", 3), ("14÷2", 7), ("15÷3", 5), ("16÷4", 4),
         ("18÷6", 3), ("12÷4", 3), ("20÷5", 4), ("25÷5", 5)],
    21: [("42÷6", 7), ("48÷8", 6), ("36÷9", 4), ("56÷7", 8),
         ("54÷9", 6), ("63÷9", 7), ("49÷7", 7), ("64÷8", 8),
         ("35÷5", 7), ("72÷9", 8), ("54÷6", 9), ("48÷6", 8)],
}
HW_PB = {
    20: [
        ("Partage", "12 bonbons en 3 sacs égaux : par sac ?",
         "12 sweets into 3 equal bags.", "bonbons", 4),
        ("Partage", "10 billes en 5 sacs égaux : par sac ?",
         "10 marbles into 5 equal bags.", "billes", 2),
        ("Inverse", "5 × 3 = 15, donc 15 ÷ 5 = ?",
         "5 × 3 = 15, so 15 ÷ 5 = ?", "réponse", 3),
        ("Deux étapes", "18 cartes en 3 parts, puis 1 de plus.",
         "18 cards in 3 shares, then 1 more.", "cartes", 7),
        ("Temps", "14 jours de repassage en 2 semaines : par semaine ?",
         "14 ironing days in 2 weeks.", "jours", 7),
        ("Périmètre", "Un carré a un périmètre de 20 cm : côté ?",
         "Square, perimeter 20 cm.", "cm", 5),
        ("Facteur manquant", "□ × 4 = 16. Quel est le facteur ?",
         "□ × 4 = 16. Find the factor.", "facteur", 4),
        ("Masses", "15 kg de riz en 3 sacs égaux : par sac ?",
         "15 kg of rice into 3 bags.", "kg", 5),
        ("Classe", "24 élèves en 4 groupes : par groupe ?",
         "24 pupils into 4 groups.", "élèves", 6),
        ("Contenants", "30 œufs en 6 casiers égaux : par casier ?",
         "30 eggs into 6 crates.", "œufs", 5),
    ],
    21: [
        ("Partage", "42 billes en 6 sacs égaux : par sac ?",
         "42 marbles into 6 equal bags.", "billes", 7),
        ("Partage", "63 cartes en 9 paquets : par paquet ?",
         "63 cards into 9 packs.", "cartes", 7),
        ("Inverse", "8 × 6 = 48, donc 48 ÷ 8 = ?",
         "8 × 6 = 48, so 48 ÷ 8 = ?", "réponse", 6),
        ("Au boulier", "84 billes en 4 sacs égaux : par sac ?",
         "84 marbles into 4 equal bags.", "billes", 21),
        ("Temps", "72 pages en 8 jours : par jour ?",
         "72 pages in 8 days.", "pages", 9),
        ("Périmètre", "Un carré a un périmètre de 36 cm : côté ?",
         "Square, perimeter 36 cm.", "cm", 9),
        ("Facteur manquant", "□ × 8 = 56. Quel est le facteur ?",
         "□ × 8 = 56. Find the factor.", "facteur", 7),
        ("Masses", "48 kg en 8 sacs égaux : par sac ?",
         "48 kg into 8 bags.", "kg", 6),
        ("Classe", "45 élèves en 9 groupes égaux : par groupe ?",
         "45 pupils into 9 groups.", "élèves", 5),
        ("Contenants", "64 œufs en 8 casiers égaux : par casier ?",
         "64 eggs into 8 crates.", "œufs", 8),
    ],
}
import re as _re
for _s, _lst in HW12.items():
    assert len(_lst) == 12, _s
    for _lbl, _v in _lst:
        _a, _b = [int(t) for t in _lbl.split("÷")]
        assert _a % _b == 0 and _a // _b == _v, _lbl
for _s, _lst in HW_PB.items():
    assert len(_lst) == 10, _s
    for _ty, _fr, _en, _u, _a in _lst:
        assert isinstance(_a, int) and _a > 0
        assert _re.search(r"\d", _fr), _fr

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
         "Abacus · Livre de l'élève · CE2 — Fiche à la maison · AICB · "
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
    t1, t2 = TACHES[S]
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
    col6 = largeur / 6
    for i, (lbl, v) in enumerate(HW12[S]):
        cxx = x0 + (i % 6) * col6
        yy = y - 8.2 * mm - (i // 6) * 9 * mm
        text(c, cxx, yy, lbl, "Nunito-Bold", 10, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 10, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10) + 4.0 * mm
        boite_reponse(c, bxr, yy - 1.0 * mm, 8 * mm, 7 * mm)
        assert bxr + 8 * mm <= cxx + col6 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, str(v), 10)
    y = y - 8.2 * mm - 9 * mm - 8 * mm
    y = bande_bloc(c, x0, y, largeur, "P", "Problèmes — 10 problèmes mots",
                   "Word problems — solve at home", ACC)
    y -= 2 * mm
    probs = HW_PB[S]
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
            rep(c, x1 - 6.5 * mm, y_en + 0.2 * mm, str(valeur), 10)
        text(c, x1 - 15.5 * mm, y_en - 0.2 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        assert y_en > 13 * mm
        y = y_en - 5.6 * mm
    assert y > 16 * mm, f"fiche S{S} : contenu trop bas ({y/mm:.1f} mm)"
    pied_fiche(c)

def generer(S):
    assert len(HW12[S]) == 12 and len(HW_PB[S]) == 10
    sp = {"S": S, "titre": TITRES[S]}
    for corrige, suffix in [(False, "devoirs"), (True, "devoirs_corrige")]:
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — Fiche à la maison "
                   f"({sp['titre'][0]})" + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_fiche(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (20, 21):
        generer(S)

if __name__ == "__main__":
    main()
