#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fiches « À la maison » CE2 — Modules M1 (S1–2) et M2 (S3–5).
Même gabarit que les fiches M3/M4 : tâches maison, 12 calculs, 10
PROBLÈMES MOTS adaptés au niveau (nombres à 2 chiffres ; amis de 5/10 ;
sens de × avec groupes égaux 2–4). Réponses vérifiées par assertions.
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
MODULE_TAG = "Modules 1–2 · Passerelle & sens de ×"

# ------------------------------------------------------------------ données
TITRES = {
    1: ("Le soroban et les nombres", "The soroban and numbers"),
    2: ("Amis de 5 et amis de 10", "Friends of 5 and friends of 10"),
    3: ("Le sens de ×", "The meaning of ×"),
    4: ("Multiplier pour résoudre", "Multiplying to solve"),
    5: ("Je fais le point — sens de ×", "Review — the meaning of ×"),
}
TACHES = {
    1: ("1 · Chaque jour, montre un nombre au boulier : dizaines, puis "
        "unités.",
        "2 · Écris 47 en dizaines et unités : 40 + 7."),
    2: ("1 · Chaque jour, récite les amis de 10, puis ceux de 5.",
        "2 · Montre 8 + 2 au boulier : les amis font une dizaine."),
    3: ("1 · Chaque jour, montre 3 × 4 avec des groupes égaux.",
        "2 · Écris 2 × 5 comme une somme : 5 + 5 = 10."),
    4: ("1 · Chaque jour, invente un problème : 3 groupes de 4.",
        "2 · Résous-le au boulier, puis écris la multiplication."),
    5: ("1 · Refais l'évaluation de la séance sans erreur.",
        "2 · Demande à un adulte de te tester sur 2, 3 et 4."),
}
HW12 = {
    1: [("20+3", 20+3), ("10+8", 10+8), ("30+4", 30+4), ("50+2", 50+2),
        ("10+9", 10+9), ("40+6", 40+6), ("60+5", 60+5), ("20+10", 20+10),
        ("30+30", 30+30), ("10+10", 10+10), ("70+1", 70+1), ("80+4", 80+4)],
    2: [("6+4", 6+4), ("7+3", 7+3), ("9+1", 9+1), ("5+5", 5+5),
        ("8+2", 8+2), ("4+1", 4+1), ("3+2", 3+2), ("2+3", 2+3),
        ("1+4", 1+4), ("6+5", 6+5), ("8+7", 8+7), ("9+9", 9+9)],
    3: [("2×3", 2*3), ("2×5", 2*5), ("3×2", 3*2), ("3×4", 3*4),
        ("2×7", 2*7), ("3×5", 3*5), ("2×9", 2*9), ("3×3", 3*3),
        ("2×8", 2*8), ("3×6", 3*6), ("2×10", 2*10), ("3×7", 3*7)],
    4: [("2×6", 2*6), ("4×2", 4*2), ("3×4", 3*4), ("2×9", 2*9),
        ("4×4", 4*4), ("3×6", 3*6), ("2×4", 2*4), ("4×3", 4*3),
        ("2×2", 2*2), ("3×3", 3*3), ("4×5", 4*5), ("2×10", 2*10)],
    5: [("2×7", 2*7), ("3×5", 3*5), ("4×3", 4*3), ("2×8", 2*8),
        ("4×4", 4*4), ("3×7", 3*7), ("2×6", 2*6), ("4×2", 4*2),
        ("3×8", 3*8), ("2×10", 2*10), ("3×9", 3*9), ("4×6", 4*6)],
}
# 10 problèmes mots par séance : (type, FR, EN, unité, valeur)
HW_PB = {
    1: [
        ("Groupes égaux", "1 paquet = 10 pailles. Combien dans 4 paquets ?",
         "4 bundles, 10 straws each.", "pailles", 10 * 4),
        ("Valeur", "2 dizaines et 5 unités : quel nombre ?",
         "2 tens, 5 ones.", "nombre", 25),
        ("Monnaie", "5 pièces de 10 FCFA. Combien ?",
         "5 coins of 10 FCFA.", "FCFA", 10 * 5),
        ("Deux étapes", "3 boîtes de 10 craies, puis 4 craies.",
         "3 boxes of 10, then 4 more.", "craies", 3 * 10 + 4),
        ("Masses", "1 sac pèse 10 kg. Combien pèsent 3 sacs ?",
         "3 bags, 10 kg each.", "kg", 10 * 3),
        ("Périmètre", "Un carré a un côté de 10 cm. Périmètre ?",
         "Square, side 10 cm.", "cm", 4 * 10),
        ("Facteur manquant", "50 en paquets de 10 : 10 × □ = 50.",
         "50 in packs of 10. How many packs?", "paquets", 50 // 10),
        ("Animaux", "1 vache a 4 pattes. Combien sur 10 vaches ?",
         "10 cows, 4 legs each.", "pattes", 4 * 10),
        ("Classe", "2 rangées de 10 tables. Combien de tables ?",
         "2 rows of 10 desks.", "tables", 2 * 10),
        ("Contenants", "1 casier = 10 œufs. Combien dans 8 casiers ?",
         "8 crates, 10 eggs each.", "œufs", 10 * 8),
    ],
    2: [
        ("Amis de 10", "Fati a 7 billes. Combien pour en avoir 10 ?",
         "7 marbles. How many to make 10?", "billes", 10 - 7),
        ("Amis de 10", "Yao a 6 perles. Combien pour en avoir 10 ?",
         "6 beads. How many to make 10?", "perles", 10 - 6),
        ("Amis de 5", "3 mangues. Combien pour en avoir 5 ?",
         "3 mangoes. How many to make 5?", "mangues", 5 - 3),
        ("Deux étapes", "8 billes, puis l'ami de 8, puis 5 de plus.",
         "8 beads, the friend of 8, then 5 more.", "billes", 8 + 2 + 5),
        ("Monnaie", "Une gomme à 6 FCFA et un crayon à 4 FCFA.",
         "6 FCFA eraser, 4 FCFA pencil.", "FCFA", 6 + 4),
        ("Amis de 10", "9 cailloux, puis 1 caillou. Combien ?",
         "9 stones, then 1 more.", "cailloux", 9 + 1),
        ("Comparaison", "Ali a 5 billes, Fati en a 5 de plus.",
         "Ali has 5, Fati 5 more.", "billes", 5 + 5),
        ("Amis de 10", "4 billes, puis l'ami de 4. Total ?",
         "4 beads, then the friend of 4.", "billes", 4 + 6),
        ("Classe", "6 filles et 4 garçons. Combien d'enfants ?",
         "6 girls, 4 boys.", "enfants", 6 + 4),
        ("Deux étapes", "7 + 3 (amis de 10), puis 10 de plus.",
         "7 + 3 (friends of 10), then 10 more.", "billes", 7 + 3 + 10),
    ],
    3: [
        ("Groupes égaux", "1 vélo a 2 roues. Combien sur 5 vélos ?",
         "5 bikes, 2 wheels each.", "roues", 2 * 5),
        ("Animaux", "1 chèvre a 4 pattes. Combien sur 2 chèvres ?",
         "2 goats, 4 legs each.", "pattes", 4 * 2),
        ("Monnaie", "3 billets de 10 FCFA. Combien ?",
         "3 notes of 10 FCFA.", "FCFA", 3 * 10),
        ("Comparaison", "Fati a 2 fois les 6 cartes d'Ali.",
         "2 times Ali's 6 cards.", "cartes", 6 * 2),
        ("Deux étapes", "3 sacs de 4 billes, puis 2 billes.",
         "3 bags of 4, then 2 more.", "billes", 3 * 4 + 2),
        ("Temps", "Chaque jour, Fati arrose 2 fleurs. Et 3 jours ?",
         "2 flowers a day, 3 days.", "fleurs", 2 * 3),
        ("Périmètre", "Un triangle a des côtés de 3 cm. Périmètre ?",
         "Triangle, sides 3 cm.", "cm", 3 * 3),
        ("Facteur manquant", "2 × □ = 18. Quel est le facteur ?",
         "2 × □ = 18. Find the factor.", "facteur", 18 // 2),
        ("Masses", "2 sacs de 5 kg. Combien de kilos ?",
         "2 bags, 5 kg each.", "kg", 5 * 2),
        ("Classe", "3 rangées de 5 chaises. Combien de chaises ?",
         "3 rows of 5 chairs.", "chaises", 5 * 3),
    ],
    4: [
        ("Groupes égaux", "1 voiture a 4 roues. Combien sur 2 voitures ?",
         "2 cars, 4 wheels each.", "roues", 4 * 2),
        ("Monnaie", "4 billets de 5 FCFA. Combien ?",
         "4 notes of 5 FCFA.", "FCFA", 5 * 4),
        ("Comparaison", "Koffi a 4 fois les 5 billes d'Awa.",
         "4 times Awa's 5 marbles.", "billes", 5 * 4),
        ("Deux étapes", "4 paquets de 3 biscuits, puis 3 biscuits.",
         "4 packs of 3, then 3 more.", "biscuits", 4 * 3 + 3),
        ("Temps", "Chaque jour, 4 pages de lecture. Et 3 jours ?",
         "4 pages a day, 3 days.", "pages", 4 * 3),
        ("Périmètre", "Un carré a un côté de 4 cm. Périmètre ?",
         "Square, side 4 cm.", "cm", 4 * 4),
        ("Facteur manquant", "3 × □ = 12. Quel est le facteur ?",
         "3 × □ = 12. Find the factor.", "facteur", 12 // 3),
        ("Masses", "3 sacs de 4 kg. Combien de kilos ?",
         "3 bags, 4 kg each.", "kg", 4 * 3),
        ("Animaux", "1 poule a 2 pattes. Combien sur 4 poules ?",
         "4 hens, 2 legs each.", "pattes", 2 * 4),
        ("Classe", "4 rangées de 6 tables. Combien de tables ?",
         "4 rows of 6 desks.", "tables", 6 * 4),
    ],
    5: [
        ("Groupes égaux", "3 groupes de 4 oranges. Combien ?",
         "3 groups of 4 oranges.", "oranges", 4 * 3),
        ("Comparaison", "Fati a 2 fois les 9 billes de Yao.",
         "2 times Yao's 9 marbles.", "billes", 9 * 2),
        ("Monnaie", "2 tickets à 50 FCFA. Combien ?",
         "2 tickets at 50 FCFA.", "FCFA", 50 * 2),
        ("Deux étapes", "4 sacs de 3 mangues, puis 5 mangues.",
         "4 bags of 3, then 5 more.", "mangues", 4 * 3 + 5),
        ("Temps", "1 semaine = 7 jours. Et 3 semaines ?",
         "3 weeks, 7 days each.", "jours", 7 * 3),
        ("Périmètre", "Un carré a un côté de 2 cm. Périmètre ?",
         "Square, side 2 cm.", "cm", 4 * 2),
        ("Facteur manquant", "4 × □ = 16. Quel est le facteur ?",
         "4 × □ = 16. Find the factor.", "facteur", 16 // 4),
        ("Masses", "3 boîtes de 8 kg. Combien de kilos ?",
         "3 boxes, 8 kg each.", "kg", 8 * 3),
        ("Contenants", "1 plaque = 10 glaçons. Combien dans 2 plaques ?",
         "2 trays, 10 cubes each.", "glaçons", 10 * 2),
        ("Classe", "3 rangées de 8 chaises. Combien de chaises ?",
         "3 rows of 8 chairs.", "chaises", 8 * 3),
    ],
}
# --- vérifications globales
import re as _re
for _s, _lst in HW12.items():
    assert len(_lst) == 12, _s
    for _lbl, _v in _lst:
        if "×" in _lbl:
            _a, _b = [int(t) for t in _lbl.split("×")]
            assert _a * _b == _v, _lbl
        else:
            _a, _b = [int(t) for t in _lbl.split("+")]
            assert _a + _b == _v, _lbl
for _s, _lst in HW_PB.items():
    assert len(_lst) == 10, _s
    for _ty, _fr, _en, _u, _a in _lst:
        assert isinstance(_a, int) and _a > 0
        assert _a >= 1, (_s, _ty, _a)
        assert _re.search(r"\d", _fr), _fr

# ------------------------------------------------------------------ page fiche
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
        lbl = lbl.replace("×", " × ").replace("+", " + ")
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

# ------------------------------------------------------------------ génération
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
    for S in (1, 2, 3, 4, 5):
        generer(S)

if __name__ == "__main__":
    main()
