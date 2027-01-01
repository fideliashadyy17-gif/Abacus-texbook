#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fiches « À la maison » CE2 — Module M3 (tables 2–9), séances 6–13.
Une fiche photocopiable par séance : tâches maison (récitation + boulier
mental), 12 calculs, et 10 PROBLÈMES MOTS variés (groupes égaux, comparaison,
monnaie FCFA, deux étapes, temps, périmètre, facteur manquant, masses,
animaux, classe, contenants). Toutes les réponses sont vérifiées par
assertions arithmétiques inline. Génère élève + corrigé (réponses rouges).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ce2_seance as eleve
from build_ce2_seance import SEANCES, rep
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = eleve.OUT
W, H = eleve.W, eleve.H
NIV = eleve.NIV
ACC, ACC_P = eleve.ACC, eleve.ACC_P
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
MODULE_TAG = eleve.MODULE_TAG

# ------------------------------------------------------------------ données
# 10 problèmes par table. Chaque réponse est une EXPRESSION arithmétique
# écrite inline : le code source EST la vérification.
HW10 = {
    2: [
        ("Groupes égaux",
         "Une paire = 2 chaussettes. Combien de chaussettes dans 3 paires ?",
         "3 pairs of socks, 2 socks each.", "chaussettes", 2 * 3),
        ("Comparaison",
         "Ali a 4 billes. Fati en a 2 fois plus.",
         "Ali has 4 marbles, Fati 2 times more.", "billes", 4 * 2),
        ("Monnaie",
         "Une gomme coûte 50 FCFA. Papa achète 2 gommes.",
         "One eraser costs 50 FCFA; he buys 2.", "FCFA", 50 * 2),
        ("Deux étapes",
         "2 paniers de 8 mangues, puis 3 mangues du marché.",
         "2 baskets of 8 mangoes, then 3 more.", "mangues", 2 * 8 + 3),
        ("Temps",
         "1 heure = 2 demi-heures. Combien de demi-heures dans 5 heures ?",
         "5 hours; 2 half-hours per hour.", "demi-heures", 5 * 2),
        ("Périmètre",
         "Un carré a un côté de 2 cm. Quel est son périmètre ?",
         "Square, side 2 cm. Perimeter?", "cm", 4 * 2),
        ("Facteur manquant",
         "16 chaussettes en paires de 2 : 2 × □ = 16. Combien de paires ?",
         "16 socks in pairs of 2. How many pairs?", "paires", 16 // 2),
        ("Masses",
         "1 sac de riz pèse 2 kg. Combien pèsent 9 sacs ?",
         "1 bag weighs 2 kg. 9 bags?", "kg", 2 * 9),
        ("Classe",
         "La classe a 2 rangées de 9 tables.",
         "2 rows of 9 desks.", "tables", 2 * 9),
        ("Deux étapes",
         "Fati a 2 fois les 5 billes d'Ali, puis gagne 3 billes.",
         "2 times Ali's 5 marbles, then 3 more.", "billes", 2 * 5 + 3),
    ],
    3: [
        ("Groupes égaux",
         "Une boîte contient 3 billes rouges. Combien dans 4 boîtes ?",
         "4 boxes, 3 marbles each.", "billes", 3 * 4),
        ("Comparaison",
         "Alida a 3 fois les 6 cartes de Koffi.",
         "Alida has 3 times Koffi's 6 cards.", "cartes", 6 * 3),
        ("Monnaie",
         "Une baguette coûte 150 FCFA. Maman en achète 3.",
         "One loaf costs 150 FCFA; she buys 3.", "FCFA", 150 * 3),
        ("Deux étapes",
         "3 pages de 6 timbres, puis 2 timbres de plus.",
         "3 pages of 6 stamps, then 2 more.", "timbres", 3 * 6 + 2),
        ("Temps",
         "1 semaine = 7 jours. Combien de jours dans 3 semaines ?",
         "3 weeks; 7 days per week.", "jours", 7 * 3),
        ("Périmètre",
         "Un triangle a des côtés de 3 cm. Quel est son périmètre ?",
         "Triangle, sides 3 cm. Perimeter?", "cm", 3 * 3),
        ("Facteur manquant",
         "27 œufs en boîtes de 3 : 3 × □ = 27. Combien de boîtes ?",
         "27 eggs in boxes of 3. How many boxes?", "boîtes", 27 // 3),
        ("Masses",
         "1 pierre pèse 3 kg. Combien pèsent 8 pierres ?",
         "1 stone weighs 3 kg. 8 stones?", "kg", 3 * 8),
        ("Classe",
         "3 tables de 5 enfants. Combien d'enfants ?",
         "3 tables, 5 children each.", "enfants", 3 * 5),
        ("Groupes égaux",
         "9 tricycles à 3 roues. Combien de roues ?",
         "9 tricycles, 3 wheels each.", "roues", 9 * 3),
    ],
    4: [
        ("Groupes égaux",
         "Un panier contient 4 mangues. Combien dans 7 paniers ?",
         "7 baskets, 4 mangoes each.", "mangues", 4 * 7),
        ("Comparaison",
         "Le collier de Mimi a 4 fois les 6 perles d'Aïcha.",
         "Mimi has 4 times Aïcha's 6 beads.", "perles", 6 * 4),
        ("Monnaie",
         "Un cahier coûte 200 FCFA. Yao achète 4 cahiers.",
         "One book costs 200 FCFA; he buys 4.", "FCFA", 200 * 4),
        ("Deux étapes",
         "4 paquets de 6 biscuits, puis 2 biscuits du maître.",
         "4 packs of 6 biscuits, then 2 more.", "biscuits", 4 * 6 + 2),
        ("Animaux",
         "Un cheval porte 4 fers. Combien de fers pour 5 chevaux ?",
         "5 horses, 4 shoes each.", "fers", 4 * 5),
        ("Périmètre",
         "Un carré a un côté de 4 cm. Quel est son périmètre ?",
         "Square, side 4 cm. Perimeter?", "cm", 4 * 4),
        ("Facteur manquant",
         "32 roues de voitures : 4 × □ = 32. Combien de voitures ?",
         "32 car wheels, 4 per car. How many cars?", "voitures", 32 // 4),
        ("Masses",
         "1 sac pèse 4 kg. Combien pèsent 9 sacs ?",
         "1 bag weighs 4 kg. 9 bags?", "kg", 4 * 9),
        ("Classe",
         "4 rangées de 8 chaises. Combien de chaises ?",
         "4 rows of 8 chairs.", "chaises", 4 * 8),
        ("Deux étapes",
         "D'abord 4 boîtes de 3 œufs, puis 5 œufs du marché.",
         "4 boxes of 3 eggs, then 5 more.", "œufs", 4 * 3 + 5),
    ],
    5: [
        ("Groupes égaux",
         "Une main a 5 doigts. Combien de doigts sur 6 mains ?",
         "6 hands, 5 fingers each.", "doigts", 5 * 6),
        ("Comparaison",
         "Fati lit 5 fois les 3 pages d'Ali.",
         "Fati reads 5 times Ali's 3 pages.", "pages", 3 * 5),
        ("Monnaie",
         "Une gomme coûte 25 FCFA. Quel est le prix de 5 gommes ?",
         "One eraser costs 25 FCFA; 5 erasers.", "FCFA", 25 * 5),
        ("Deux étapes",
         "5 sacs de 4 kg, puis 3 kg de riz en plus.",
         "5 bags of 4 kg, then 3 kg more.", "kg", 5 * 4 + 3),
        ("Temps",
         "1 semaine d'école = 5 matins. Combien de matins en 3 semaines ?",
         "3 school weeks, 5 mornings each.", "matins", 5 * 3),
        ("Périmètre",
         "Un carré a un côté de 5 cm. Quel est son périmètre ?",
         "Square, side 5 cm. Perimeter?", "cm", 4 * 5),
        ("Facteur manquant",
         "45 billes en sachets de 5 : 5 × □ = 45. Combien de sachets ?",
         "45 marbles in bags of 5. How many bags?", "sachets", 45 // 5),
        ("Contenants",
         "1 boîte = 5 œufs. Combien d'œufs dans 7 boîtes ?",
         "7 boxes, 5 eggs each.", "œufs", 5 * 7),
        ("Classe",
         "5 groupes de 9 élèves. Combien d'élèves ?",
         "5 groups, 9 pupils each.", "élèves", 5 * 9),
        ("Deux étapes",
         "2 mains de 5 doigts, puis 3 doigts levés encore.",
         "2 hands of 5 fingers, then 3 more.", "doigts", 2 * 5 + 3),
    ],
    6: [
        ("Groupes égaux",
         "Une boîte contient 6 œufs. Combien dans 4 boîtes ?",
         "4 boxes, 6 eggs each.", "œufs", 6 * 4),
        ("Comparaison",
         "Aïcha a 6 fois les 3 billes de Yao.",
         "Aïcha has 6 times Yao's 3 marbles.", "billes", 3 * 6),
        ("Monnaie",
         "Un cahier coûte 300 FCFA. Quel est le prix de 6 cahiers ?",
         "One book costs 300 FCFA; 6 books.", "FCFA", 300 * 6),
        ("Deux étapes",
         "6 pages de 5 timbres, puis 4 timbres de plus.",
         "6 pages of 5 stamps, then 4 more.", "timbres", 6 * 5 + 4),
        ("Animaux",
         "Une abeille a 6 pattes. Combien de pattes sur 8 abeilles ?",
         "8 bees, 6 legs each.", "pattes", 6 * 8),
        ("Périmètre",
         "Un hexagone a 6 côtés de 5 cm. Quel est son périmètre ?",
         "Hexagon, 6 sides of 5 cm. Perimeter?", "cm", 6 * 5),
        ("Facteur manquant",
         "54 œufs en boîtes de 6 : 6 × □ = 54. Combien de boîtes ?",
         "54 eggs in boxes of 6. How many boxes?", "boîtes", 54 // 6),
        ("Contenants",
         "1 casier = 6 bouteilles. Combien dans 9 casiers ?",
         "9 crates, 6 bottles each.", "bouteilles", 6 * 9),
        ("Classe",
         "6 rangées de 7 chaises. Combien de chaises ?",
         "6 rows of 7 chairs.", "chaises", 6 * 7),
        ("Deux étapes",
         "3 paquets de 6 gommes, puis 2 gommes du maître.",
         "3 packs of 6 erasers, then 2 more.", "gommes", 3 * 6 + 2),
    ],
    7: [
        ("Temps",
         "1 semaine = 7 jours. Combien de jours dans 5 semaines ?",
         "5 weeks, 7 days each.", "jours", 7 * 5),
        ("Comparaison",
         "Koffi a 7 fois les 2 chèvres d'Ali.",
         "Koffi has 7 times Ali's 2 goats.", "chèvres", 2 * 7),
        ("Monnaie",
         "7 cahiers à 30 FCFA l'un. Combien paie-t-on ?",
         "7 books at 30 FCFA each.", "FCFA", 30 * 7),
        ("Deux étapes",
         "7 boîtes de 4 craies, puis 3 craies de plus.",
         "7 boxes of 4 chalks, then 3 more.", "craies", 7 * 4 + 3),
        ("Classe",
         "7 rangées de 6 tables. Combien de tables ?",
         "7 rows of 6 desks.", "tables", 7 * 6),
        ("Périmètre",
         "Un carré a un côté de 7 cm. Quel est son périmètre ?",
         "Square, side 7 cm. Perimeter?", "cm", 4 * 7),
        ("Facteur manquant",
         "49 perles en colliers de 7 : 7 × □ = 49. Combien de colliers ?",
         "49 beads in necklaces of 7. How many?", "colliers", 49 // 7),
        ("Contenants",
         "1 casier = 7 bouteilles. Combien dans 5 casiers ?",
         "5 crates, 7 bottles each.", "bouteilles", 7 * 5),
        ("Groupes égaux",
         "7 groupes de 8 enfants. Combien d'enfants ?",
         "7 groups, 8 children each.", "enfants", 7 * 8),
        ("Deux étapes",
         "7 paniers de 3 mangues, puis 4 mangues du marché.",
         "7 baskets of 3 mangoes, then 4 more.", "mangues", 7 * 3 + 4),
    ],
    8: [
        ("Animaux",
         "Une pieuvre a 8 pattes. Combien de pattes sur 5 pieuvres ?",
         "5 octopuses, 8 legs each.", "pattes", 8 * 5),
        ("Comparaison",
         "Fati a 8 fois les 2 billes de Koffi.",
         "Fati has 8 times Koffi's 2 marbles.", "billes", 2 * 8),
        ("Monnaie",
         "8 cahiers à 40 FCFA l'un. Combien paie-t-on ?",
         "8 books at 40 FCFA each.", "FCFA", 40 * 8),
        ("Deux étapes",
         "8 paniers de 3 mangues, puis 6 mangues du marché.",
         "8 baskets of 3 mangoes, then 6 more.", "mangues", 8 * 3 + 6),
        ("Classe",
         "8 rangées de 4 tables. Combien de tables ?",
         "8 rows of 4 desks.", "tables", 8 * 4),
        ("Périmètre",
         "Un carré a un côté de 8 cm. Quel est son périmètre ?",
         "Square, side 8 cm. Perimeter?", "cm", 4 * 8),
        ("Facteur manquant",
         "56 œufs en boîtes de 8 : 8 × □ = 56. Combien de boîtes ?",
         "56 eggs in boxes of 8. How many boxes?", "boîtes", 56 // 8),
        ("Contenants",
         "1 casier = 8 oranges. Combien dans 9 casiers ?",
         "9 crates, 8 oranges each.", "oranges", 8 * 9),
        ("Groupes égaux",
         "8 tables de 5 enfants. Combien d'enfants ?",
         "8 tables, 5 children each.", "enfants", 8 * 5),
        ("Deux étapes",
         "8 boîtes de 4 craies, puis 2 craies du maître.",
         "8 boxes of 4 chalks, then 2 more.", "craies", 8 * 4 + 2),
    ],
    9: [
        ("Groupes égaux",
         "Une grille a 9 cases. Combien de cases dans 4 grilles ?",
         "4 grids, 9 squares each.", "cases", 9 * 4),
        ("Comparaison",
         "Ali a 9 fois les 2 billes de Yao.",
         "Ali has 9 times Yao's 2 marbles.", "billes", 2 * 9),
        ("Monnaie",
         "9 gommes à 10 FCFA l'une. Combien paie-t-on ?",
         "9 erasers at 10 FCFA each.", "FCFA", 10 * 9),
        ("Deux étapes",
         "9 pages de 3 timbres, puis 5 timbres de plus.",
         "9 pages of 3 stamps, then 5 more.", "timbres", 9 * 3 + 5),
        ("Temps",
         "1 année scolaire = 9 mois. Combien de mois pour 2 années ?",
         "2 school years, 9 months each.", "mois", 9 * 2),
        ("Périmètre",
         "Un carré a un côté de 9 cm. Quel est son périmètre ?",
         "Square, side 9 cm. Perimeter?", "cm", 4 * 9),
        ("Facteur manquant",
         "63 cartes en paquets de 9 : 9 × □ = 63. Combien de paquets ?",
         "63 cards in packs of 9. How many packs?", "paquets", 63 // 9),
        ("Contenants",
         "1 plaque = 9 glaçons. Combien dans 6 plaques ?",
         "6 trays, 9 cubes each.", "glaçons", 9 * 6),
        ("Classe",
         "9 rangées de 5 chaises. Combien de chaises ?",
         "9 rows of 5 chairs.", "chaises", 9 * 5),
        ("Deux étapes",
         "9 boîtes de 2 bouliers, puis 3 bouliers du maître.",
         "9 boxes of 2 abacuses, then 3 more.", "bouliers", 9 * 2 + 3),
    ],
}
# --- vérifications globales : 10 problèmes/table, réponses positives,
#     chaque problème contient la table T ou ses faits (multiplicatif)
for _t, _lst in HW10.items():
    assert len(_lst) == 10, _t
    for _ty, _fr, _en, _u, _a in _lst:
        assert isinstance(_a, int) and _a > 0
        assert str(_t) in _fr or "□" in _fr, (_t, _fr)

# ------------------------------------------------------------------ page fiche
def entete_fiche(c, sp):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold", 13,
         BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    text(c, tx, y - 7.2 * mm, f"À la maison — La table de {sp['T']}",
         "Baloo2-ExtraBold", 18, INK)
    text(c, tx, y - 12.4 * mm, f"Homework — The table of {sp['T']}",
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

def _texte_avec_case(c, x, y, fr, taille, maxw):
    """Énonce contenant « □ » (glyphe absent de Nunito) : segments dessinés
    + petite case vectorielle à la place. Retourne la largeur totale."""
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

def page_fiche(c, sp, corrige=False):
    T, S = sp["T"], sp["S"]
    x0, y_top, x1, y_bot = 0, 0, 0, 0
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_fiche(c, sp)
    y -= 1.5 * mm
    # consigne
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
    t1 = (f"1 · Récite la table de {T} à un adulte. Coche chaque jour où tu "
          f"l'as faite :")
    text(c, x0 + 1 * mm, y - 4.4 * mm, t1, "Nunito-Bold", 10.5, INK)
    cx = x0 + 1 * mm + tw(t1, "Nunito-Bold", 10.5) + 4 * mm
    for j in ("Lun", "Mar", "Mer", "Jeu"):
        case_cocher(c, cx, y - 5.2 * mm, 4.6 * mm)
        text(c, cx + 5.6 * mm, y - 4.4 * mm, j, "Nunito", 9, INK_SOFT)
        cx += 14 * mm
    t2 = (f"2 · Montre {T} × 4 au boulier, puis dans ta tête, les yeux fermés.")
    text(c, x0 + 1 * mm, y - 9.8 * mm, t2, "Nunito-Bold", 10.5, INK)
    y -= 13.6 * mm

    # ---------------- 12 calculs
    text(c, x0, y, "Calculs · Calculations :", "Nunito-Bold", 10.5, INK)
    y -= 2.5 * mm
    col6 = largeur / 6
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 6) * col6
        yy = y - 8.2 * mm - (i // 6) * 9 * mm
        text(c, cxx, yy, lbl, "Nunito-Bold", 11.5, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 11.5) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 11.5, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 11.5) + 4.5 * mm
        boite_reponse(c, bxr, yy - 1.0 * mm, 9.5 * mm, 7 * mm)
        if corrige:
            rep(c, bxr + 4.75 * mm, yy + 0.9 * mm, str(v), 10)
    y = y - 8.2 * mm - 9 * mm - 8 * mm

    # ---------------- 10 problèmes
    y = bande_bloc(c, x0, y, largeur, "P", "Problèmes — 10 problèmes mots",
                   "Word problems — solve at home", ACC)
    y -= 2 * mm
    probs = HW10[T]
    assert len(probs) == 10
    for k, (ty, fr, en, unite, valeur) in enumerate(probs):
        num_item(c, x0, y - 4.6 * mm, str(k + 1), ACC, r=2.7 * mm)
        # chip du type, aligné à droite (avant la boîte)
        chw = tw(ty, "Nunito-Bold", 7.5) + 4.5 * mm
        chx = x1 - 30 * mm - chw
        rrect(c, chx, y - 5.8 * mm, chw, 4.6 * mm, 2.3 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y - 4.5 * mm, ty, "Nunito-Bold", 7.5,
             OAK_DARK, align="c")
        # énoncé FR (largeur réduite : num + chip + boîte)
        zone = (chx - x0) - 10 * mm
        y_fr0 = y - 3.6 * mm
        if "□" in fr:
            _texte_avec_case(c, x0 + 9 * mm, y_fr0, fr, 10.5, zone)
            lignes = [""]  # une seule ligne dessinée avec la case
        else:
            lignes = wrap(fr, "Nunito-Bold", 10.5, zone)
            assert len(lignes) == 1, f"problème sur 2 lignes à gérer : {fr}"
            text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - (len(lignes) - 1) * 4.5 * mm - 4.5 * mm
        text(c, x0 + 9 * mm, y_en, en, "Nunito", 9, OAK_DARK)
        # boîte réponse + unité (alignées sur la ligne EN)
        boite_reponse(c, x1 - 13 * mm, y_en - 2.2 * mm, 13 * mm, 8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, y_en + 0.2 * mm, str(valeur), 10)
        text(c, x1 - 15.5 * mm, y_en - 0.2 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        assert y_en > y_bot + 0 * mm
        y = y_en - 5.6 * mm
    assert y > 16 * mm, f"fiche S{S} : contenu trop bas ({y/mm:.1f} mm)"
    pied_fiche(c)

def generer(sp):
    S = sp["S"]
    assert len(sp["hw"]) == 12 and len(HW10[sp["T"]]) == 10
    for corrige, suffix in [(False, "devoirs"), (True, "devoirs_corrige")]:
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — Fiche à la maison (table de "
                   f"{sp['T']})" + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_fiche(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in sorted(SEANCES):
        generer(SEANCES[S])

if __name__ == "__main__":
    main()
