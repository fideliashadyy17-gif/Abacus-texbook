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
MODULE_TAG = "Module 5 · Grands nombres"

TITRES = {
    17: ("Nombres jusqu'à 10 000", "Numbers up to 10 000"),
    18: ("Valeur et décomposition", "Place value and decomposition"),
    19: ("Je fais le point — grands nombres", "Review — big numbers"),
}
TACHES = {
    17: ("1 · Chaque jour, lis un nombre à 4 chiffres à voix haute.",
         "2 · Montre 3457 au boulier : milliers d'abord."),
    18: ("1 · Chaque jour, décompose un nombre en 4 places.",
         "2 · Montre 2605 au boulier : le 0 cache les dizaines !"),
    19: ("1 · Refais l'évaluation de la séance sans erreur.",
         "2 · Demande à un adulte de te dicter 4 grands nombres."),
}
HW12 = {
    17: [("1000+3", 1003), ("2000+40", 2040), ("3000+70", 3070),
         ("4000+5", 4005), ("5000+60", 5060), ("900+900", 1800),
         ("6000+20", 6020), ("2000+30", 2030), ("7000+8", 7008),
         ("3000+30", 3030), ("8000+40", 8040), ("9000+99", 9099)],
    18: [("1000+20", 1020), ("3000+40", 3040), ("5000+7", 5007),
         ("4000+30", 4030), ("2000+90", 2090), ("6000+8", 6008),
         ("7000+10", 7010), ("1000+50", 1050), ("8000+22", 8022),
         ("9000+9", 9009), ("2000+60", 2060), ("4000+4", 4004)],
    19: [("1000+1", 1001), ("2000+20", 2020), ("3000+33", 3033),
         ("5000+50", 5050), ("1000+10", 1010), ("7000+7", 7007),
         ("4000+40", 4040), ("2000+2", 2002), ("8000+80", 8080),
         ("6000+6", 6006), ("9000+90", 9090), ("3000+3", 3003)],
}
# 10 problèmes mots par séance
HW_PB = {
    17: [
        ("Groupes égaux", "1 plateau = 100 gâteaux. Combien sur 4 plateaux ?",
         "4 trays, 100 cookies each.", "gâteaux", 100 * 4),
        ("Lecture", "2 milliers, 5 centaines : quel nombre ?",
         "2 thousands, 5 hundreds.", "nombre", 2500),
        ("Monnaie", "4 billets de 1000 FCFA. Combien ?",
         "4 notes of 1000 FCFA.", "FCFA", 4 * 1000),
        ("Deux étapes", "3000 + 4000, puis 600 de plus.",
         "3000 + 4000, then 600 more.", "élèves", 3000 + 4000 + 600),
        ("Masses", "1 sac pèse 100 kg. Combien pèsent 5 sacs ?",
         "5 bags, 100 kg each.", "kg", 100 * 5),
        ("Périmètre", "Un carré a un côté de 100 cm. Périmètre ?",
         "Square, side 100 cm.", "cm", 4 * 100),
        ("Facteur manquant", "4000 en paquets de 1000 : 1000 × □ = 4000.",
         "4000 in packs of 1000. How many packs?", "paquets", 4000 // 1000),
        ("Animaux", "Une ferme a 10 enclos de 100 poules chacun.",
         "10 pens, 100 hens each.", "poules", 100 * 10),
        ("Classe", "L'école a 20 classes de 25 élèves.",
         "20 classes, 25 pupils each.", "élèves", 20 * 25),
        ("Contenants", "1 casier = 100 œufs. Combien dans 9 casiers ?",
         "9 crates, 100 eggs each.", "œufs", 100 * 9),
    ],
    18: [
        ("Valeur", "Dans 5620, que vaut le 6 ?",
         "In 5620, what is the 6 worth?", "valeur", 600),
        ("Décomposition", "3000 + 400 + 20 : quel nombre ?",
         "3000 + 400 + 20: which number?", "nombre", 3420),
        ("Échange", "70 centaines = combien de milliers ?",
         "70 hundreds = how many thousands?", "milliers", 7),
        ("Monnaie", "Un vélo coûte 45000 FCFA. Papa paie avec 50 billets "
                    "de 1000 FCFA.",
         "50 notes of 1000 FCFA.", "FCFA", 50 * 1000),
        ("Deux étapes", "2000 + 3000, puis 500 de plus.",
         "2000 + 3000, then 500 more.", "élèves", 2000 + 3000 + 500),
        ("Temps", "1 année = 1000 pages lues. Et 3 années ?",
         "3 years, 1000 pages each.", "pages", 3 * 1000),
        ("Facteur manquant", "8000 = 1000 × □. Combien de milliers ?",
         "8000 = 1000 × □. How many thousands?", "milliers", 8),
        ("Masses", "1 boîte pèse 1000 g. Combien pèsent 4 boîtes ?",
         "4 boxes, 1000 g each.", "g", 4 * 1000),
        ("Lecture", "9 milliers, 9 unités : quel nombre ?",
         "9 thousands, 9 ones.", "nombre", 9009),
        ("Classe", "12 cartons de 100 craies. Combien de craies ?",
         "12 boxes, 100 chalks each.", "craies", 12 * 100),
    ],
    19: [
        ("Lecture", "8 milliers, 8 centaines : quel nombre ?",
         "8 thousands, 8 hundreds.", "nombre", 8800),
        ("Décomposition", "6000 + 60 + 6 : quel nombre ?",
         "6000 + 60 + 6: which number?", "nombre", 6066),
        ("Valeur", "Dans 4732, que vaut le 7 ?",
         "In 4732, what is the 7 worth?", "valeur", 700),
        ("Échange", "90 centaines = combien de milliers ?",
         "90 hundreds = how many thousands?", "milliers", 9),
        ("Deux étapes", "1000 + 2000, puis 300 de plus.",
         "1000 + 2000, then 300 more.", "élèves", 1000 + 2000 + 300),
        ("Monnaie", "Un sac de riz coûte 12000 FCFA. Maman achète 2 sacs.",
         "2 bags at 12000 FCFA.", "FCFA", 2 * 12000),
        ("Facteur manquant", "25 centaines : combien de milliers ?",
         "25 hundreds: how many thousands?", "milliers", 2),
        ("Masses", "1 bœuf pèse 500 kg. Combien pèsent 6 bœufs ?",
         "6 oxen, 500 kg each.", "kg", 500 * 6),
        ("Animaux", "100 paniers de 4 mangues. Combien de mangues ?",
         "100 baskets, 4 mangoes each.", "mangues", 100 * 4),
        ("Classe", "L'école a 30 classes de 20 élèves.",
         "30 classes, 20 pupils each.", "élèves", 30 * 20),
    ],
}
import re as _re
for _s, _lst in HW12.items():
    assert len(_lst) == 12, _s
    for _lbl, _v in _lst:
        assert sum(int(t) for t in _lbl.replace("+", " ").split()) == _v
        assert len(_lbl) <= 7, (_s, _lbl)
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
    for S in (17, 18, 19):
        generer(S)

if __name__ == "__main__":
    main()
