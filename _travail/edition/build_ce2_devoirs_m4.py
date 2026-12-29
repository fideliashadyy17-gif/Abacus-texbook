#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fiches « À la maison » CE2 — Module M4 (× posée 2×1), séances 14–16.
Même gabarit que les fiches M3 : tâches maison (boulier + cahier), 12
calculs posés, et 10 PROBLÈMES MOTS variés. S14 : sans retenue ;
S15 : retenue + zéros ; S16 : révision. Réponses vérifiées par
assertions arithmétiques inline ; corrigés en rouge.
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
MODULE_TAG = "Module 4 · Multiplication posée"

# ------------------------------------------------------------------ données
# 12 calculs par séance (lbl, valeur) ; la valeur est un produit littéral.
HW12 = {
    14: [("12×3", 12*3), ("21×4", 21*4), ("32×2", 32*2), ("13×3", 13*3),
         ("20×4", 20*4), ("10×7", 10*7), ("22×3", 22*3), ("31×2", 31*2),
         ("12×2", 12*2), ("23×3", 23*3), ("11×5", 11*5), ("20×9", 20*9)],
    15: [("23×4", 23*4), ("14×6", 14*6), ("20×5", 20*5), ("16×3", 16*3),
         ("15×6", 15*6), ("24×4", 24*4), ("13×8", 13*8), ("20×7", 20*7),
         ("18×5", 18*5), ("25×4", 25*4), ("17×3", 17*3), ("26×2", 26*2)],
    16: [("24×2", 24*2), ("15×4", 15*4), ("20×6", 20*6), ("33×3", 33*3),
         ("21×4", 21*4), ("32×3", 32*3), ("14×7", 14*7), ("22×4", 22*4),
         ("30×9", 30*9), ("16×5", 16*5), ("13×6", 13*6), ("25×3", 25*3)],
}
# Tâches maison (2 lignes)
TACHES = {
    14: ("1 · Chaque jour, montre une posée au boulier : pose les dizaines, "
         "ajoute les unités.",
         "2 · Pose 12 × 3 sur ton cahier : 10 × 3, puis 2 × 3."),
    15: ("1 · Chaque jour, montre une posée avec retenue : ajoute chaque "
         "produit à sa place.",
         "2 · Pose 23 × 4 : 80 puis 12 (8 unités + 1 dizaine : direct)."),
    16: ("1 · Chaque jour, refais une multiplication de l'évaluation, "
         "sans erreur.",
         "2 · Demande à un adulte de te tester sur les tables de 2 à 9."),
}
# 10 problèmes mots par séance : (type, FR, EN, unité, valeur-expression)
HW_PB = {
    14: [
        ("Groupes égaux",
         "Une boîte contient 12 crayons. Combien dans 3 boîtes ?",
         "3 boxes, 12 pencils each.", "crayons", 12 * 3),
        ("Comparaison",
         "Koffi a 21 billes. Fati en a 3 fois plus.",
         "Koffi has 21 marbles, Fati 3 times more.", "billes", 21 * 3),
        ("Monnaie",
         "Un livre coûte 250 FCFA. Papa en achète 2.",
         "One book costs 250 FCFA; he buys 2.", "FCFA", 250 * 2),
        ("Deux étapes",
         "13 paniers de 4 mangues, puis 6 mangues du marché.",
         "13 baskets of 4 mangoes, then 6 more.", "mangues", 13 * 4 + 6),
        ("Temps",
         "1 heure = 60 minutes. Combien de minutes dans 2 heures ?",
         "2 hours, 60 minutes each.", "minutes", 60 * 2),
        ("Périmètre",
         "Un carré a un côté de 12 cm. Quel est son périmètre ?",
         "Square, side 12 cm. Perimeter?", "cm", 4 * 12),
        ("Facteur manquant",
         "24 crayons en boîtes de 12 : 12 × □ = 24. Combien de boîtes ?",
         "24 pencils in boxes of 12. How many boxes?", "boîtes", 24 // 12),
        ("Masses",
         "1 sac de riz pèse 10 kg. Combien pèsent 9 sacs ?",
         "9 bags of rice, 10 kg each.", "kg", 10 * 9),
        ("Animaux",
         "Une vache a 4 pattes. Combien de pattes sur 13 vaches ?",
         "13 cows, 4 legs each.", "pattes", 13 * 4),
        ("Classe",
         "La classe a 13 rangées de 2 chaises.",
         "13 rows of 2 chairs.", "chaises", 13 * 2),
    ],
    15: [
        ("Groupes égaux",
         "Une boîte contient 24 craies. Combien dans 2 boîtes ?",
         "2 boxes, 24 chalks each.", "craies", 24 * 2),
        ("Comparaison",
         "Fati a 4 fois les 15 cartes d'Ali.",
         "Fati has 4 times Ali's 15 cards.", "cartes", 15 * 4),
        ("Monnaie",
         "Un jouet coûte 150 FCFA. Yao en achète 4.",
         "One toy costs 150 FCFA; he buys 4.", "FCFA", 150 * 4),
        ("Deux étapes",
         "16 sacs de 5 mangues, puis 8 mangues du marché.",
         "16 bags of 5 mangoes, then 8 more.", "mangues", 16 * 5 + 8),
        ("Temps",
         "1 jour = 24 heures. Combien d'heures dans 2 jours ?",
         "2 days, 24 hours each.", "heures", 24 * 2),
        ("Périmètre",
         "Un carré a un côté de 15 cm. Quel est son périmètre ?",
         "Square, side 15 cm. Perimeter?", "cm", 4 * 15),
        ("Facteur manquant",
         "100 FCFA en pièces de 20 : 20 × □ = 100. Combien de pièces ?",
         "100 FCFA in coins of 20. How many coins?", "pièces", 100 // 20),
        ("Masses",
         "1 boîte pèse 13 kg. Combien pèsent 6 boîtes ?",
         "6 boxes, 13 kg each.", "kg", 13 * 6),
        ("Contenants",
         "1 plaque = 18 glaçons. Combien dans 5 plaques ?",
         "5 trays, 18 cubes each.", "glaçons", 18 * 5),
        ("Classe",
         "La classe a 2 rangées de 24 chaises.",
         "2 rows of 24 chairs.", "chaises", 24 * 2),
    ],
    16: [
        ("Groupes égaux",
         "Une caisse contient 21 bouteilles. Combien dans 3 caisses ?",
         "3 crates, 21 bottles each.", "bouteilles", 21 * 3),
        ("Comparaison",
         "Fati a 3 fois les 12 chèvres d'Ali.",
         "Fati has 3 times Ali's 12 goats.", "chèvres", 12 * 3),
        ("Monnaie",
         "Un livret coûte 120 FCFA. Yao en achète 3.",
         "One booklet costs 120 FCFA; he buys 3.", "FCFA", 120 * 3),
        ("Deux étapes",
         "22 cartes par joueur, 4 joueurs, puis 6 au talon.",
         "22 cards per player, 4 players, then 6 more.", "cartes",
         22 * 4 + 6),
        ("Temps",
         "1 semaine = 7 jours. Combien de jours dans 13 semaines ?",
         "13 weeks, 7 days each.", "jours", 13 * 7),
        ("Périmètre",
         "Un carré a un côté de 24 cm. Quel est son périmètre ?",
         "Square, side 24 cm. Perimeter?", "cm", 4 * 24),
        ("Facteur manquant",
         "88 cartes en paquets de 22 : 22 × □ = 88. Combien de paquets ?",
         "88 cards in packs of 22. How many packs?", "paquets", 88 // 22),
        ("Masses",
         "1 sac pèse 25 kg. Combien pèsent 3 sacs ?",
         "3 bags, 25 kg each.", "kg", 25 * 3),
        ("Contenants",
         "1 casier = 30 œufs. Combien dans 2 casiers ?",
         "2 crates, 30 eggs each.", "œufs", 30 * 2),
        ("Classe",
         "La classe a 3 rangées de 15 chaises.",
         "3 rows of 15 chairs.", "chaises", 15 * 3),
    ],
}
# --- vérifications globales
for _s, _lst in HW12.items():
    assert len(_lst) == 12, _s
    for _lbl, _v in _lst:
        _a, _b = _lbl.split("×")
        assert int(_a) * int(_b) == _v, _lbl
        if _s == 14:                       # S14 : sans retenue
            assert int(_a) % 10 * int(_b) < 10, _lbl
for _s, _lst in HW_PB.items():
    assert len(_lst) == 10, _s
    for _ty, _fr, _en, _u, _a in _lst:
        assert isinstance(_a, int) and _a > 0
        assert "□" in _fr or any(int(n) >= 10
                                 for n in __import__("re").findall(r"\d+", _fr))

# ------------------------------------------------------------------ page fiche
def _texte_avec_case(c, x, y, fr, taille, maxw):
    """Énoncé contenant « □ » : segments + case vectorielle. Retourne la
    largeur totale."""
    gauche, droite = fr.split("□")
    wg = tw(gauche, "Nunito-Bold", taille)
    wd = tw(droite, "Nunito-Bold", taille)
    wcase = 6.5 * mm
    total = wg + wcase + wd
    assert total <= maxw, f"ligne facteur manquant trop longue : {fr}"
    text(c, x, y, gauche, "Nunito-Bold", taille, INK)
    rrect(c, x + wg + 0.8 * mm, y - 1.4 * mm, wcase, 5.6 * mm, 1.2,
          fill=BLANC, stroke=ACC, lw=0.9)
    text(c, x + wg + wcase + 1.6 * mm, y, droite, "Nunito-Bold", taille, INK)
    return total

def entete_fiche(c, sp):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold", 13,
         BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    text(c, tx, y - 7.2 * mm, f"À la maison — {sp['titre'][0]}",
         "Baloo2-ExtraBold", 18, INK)
    text(c, tx, y - 12.4 * mm, f"Homework — {sp['titre'][1]}",
         "Nunito-Bold", 11, OAK_DARK)
    x1 = W - M_D
    label = "Fiche · Homework sheet"
    lw_ = tw(label, "Nunito-Bold", 9) + 8 * mm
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

    # ---------------- tâches maison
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

    # ---------------- 12 calculs
    text(c, x0, y, "Calculs · Calculations :", "Nunito-Bold", 10.5, INK)
    y -= 2.5 * mm
    col6 = largeur / 6
    for i, (lbl, v) in enumerate(HW12[S]):
        cxx = x0 + (i % 6) * col6
        yy = y - 8.2 * mm - (i // 6) * 9 * mm
        lbl = lbl.replace("×", " × ")
        text(c, cxx, yy, lbl, "Nunito-Bold", 11.5, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 11.5) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 11.5, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 11.5) + 4.5 * mm
        boite_reponse(c, bxr, yy - 1.0 * mm, 9.5 * mm, 7 * mm)
        assert bxr + 9.5 * mm <= cxx + col6 + 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4.75 * mm, yy + 0.9 * mm, str(v), 10)
    y = y - 8.2 * mm - 9 * mm - 8 * mm

    # ---------------- 10 problèmes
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
        text(c, x0 + 9 * mm, y_en, en, "Nunito", 9, OAK_DARK)
        boite_reponse(c, x1 - 13 * mm, y_en - 2.2 * mm, 13 * mm, 8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, y_en + 0.2 * mm, str(valeur), 10)
        text(c, x1 - 15.5 * mm, y_en - 0.2 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        assert y_en > y_bot_guard()
        y = y_en - 5.6 * mm
    assert y > 16 * mm, f"fiche S{S} : contenu trop bas ({y/mm:.1f} mm)"
    pied_fiche(c)

def y_bot_guard():
    return 13 * mm

# ------------------------------------------------------------------ génération
def generer(sp):
    S = sp["S"]
    assert len(HW12[S]) == 12 and len(HW_PB[S]) == 10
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
    for S in (14, 15, 16):
        generer({"S": S, "titre": TITRES[S]})

TITRES = {
    14: ("La multiplication posée", "Written multiplication"),
    15: ("Posée : retenue et zéros", "Carrying and zeros"),
    16: ("Je fais le point — × posée", "Review — written ×"),
}

if __name__ == "__main__":
    main()
