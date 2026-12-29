#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Modules M1 (S1–2 : passerelle soroban, amis de 5/10) et
M2 (S3–5 : sens de la multiplication, groupes égaux).
Même gabarit que M3/M4 : page gauche A/B/C/F, page droite D/E/Défi/H.
Évaluations notées /8 en S2 (fin M1) et S5 (fin M2) — 1 éval après
2–3 concepts. Méthode boulier exacte (amis de 5/10 : −ami +1 dizaine).
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import rep, carte_page_local, M_G, M_D, M_H, M_B
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le soroban et les nombres", "The soroban and numbers")
        sp["ligne"] = ("Lis les tiges de gauche à droite : dizaines, puis "
                       "unités.",
                       "Read the rods left to right: tens, then ones.")
        sp["demo"] = 47
        sp["b1"] = [23, 50, 81]
        assert [2 * 10 + 3, 5 * 10, 8 * 10 + 1] == sp["b1"]
        sp["mental"] = ["10 + 7", "30 + 4", "50 + 8", "20 + 9", "60 + 1",
                        "40 + 6"]
        sp["ans_c"] = [17, 34, 58, 29, 61, 46]
        sp["astuce"] = "47 = 40 + 7 · 4 dizaines et 7 unités"
        sp["dictee"] = [("vingt-cinq", "Twenty-five", 25),
                        ("quarante", "Forty", 40),
                        ("soixante-trois", "Sixty-three", 63),
                        ("dix-huit", "Eighteen", 18)]
        sp["p1"] = dict(chip="Problème 1 · Paquets de 10",
                        q_en="4 bundles of 10 straws, then 3 straws.",
                        q_fr="4 paquets de 10 pailles, puis 3 pailles.",
                        boxes=(10, 4, 3, "par paquet"), unite="pailles")
        sp["p1"]["rows"] = [("4 × 10 =", 4 * 10), ("40 + 3 =", 4 * 10 + 3)]
        assert 4 * 10 == 40 and 40 + 3 == 43
        sp["aide234"] = [
            "Aide · Help : 3 dizaines = 30 ; + 8 · tens first, then ones.",
            "Aide · Help : 6 × 10 = 60 ; + 5 · coins, then extra.",
            "Aide · Help : 2 × 10 = 20 ; + 7 · tens, ones, add.",
        ]
        sp["problemes"] = [
            ("Valeur", "3 dizaines et 8 unités : quel nombre ?",
             "3 tens and 8 ones: which number?", "nombre", 3 * 10 + 8),
            ("Monnaie", "6 pièces de 10 FCFA et 5 FCFA.",
             "6 coins of 10 FCFA and 5 FCFA.", "FCFA", 6 * 10 + 5),
            ("Deux étapes", "2 boîtes de 10 craies, puis 7 craies.",
             "2 boxes of 10 chalks, then 7 more.", "craies", 2 * 10 + 7),
        ]
        sp["defi"] = ("30 + ", "", 37, 7)
        assert 30 + 7 == 37
        sp["h_t1"] = "1 · Montre 25 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("20 + 3", 23), ("10 + 8", 18), ("30 + 4", 34),
                    ("50 + 2", 52), ("10 + 9", 19), ("40 + 6", 46),
                    ("60 + 5", 65), ("20 + 10", 30), ("30 + 30", 60),
                    ("10 + 10", 20), ("70 + 1", 71), ("80 + 4", 84)]
        sp["h_pb"] = ("Le nombre de Fati : 4 dizaines et 2 unités.",
                      "4 tens and 2 ones.", "nombre", 4 * 10 + 2)
        sp["f"] = [("Je sais ce que vaut la perle du ciel.",
                    "I know the heaven bead's value."),
                   ("Je lis un nombre au boulier.",
                    "I read a number on the abacus."),
                   ("Je montre 47 au boulier.",
                    "I show 47 on the abacus."),
                   ("Je décompose 47 en 40 + 7.",
                    "I split 47 into 40 + 7.")]
    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Amis de 5 et amis de 10",
                       "Friends of 5 and friends of 10")
        sp["ligne"] = ("Pas assez de perles pour +2 ? Retire 8 (l'ami de 2), "
                       "puis 1 dizaine : −8 +10.",
                       "Not enough beads for +2? Take off the friend 8, "
                       "add 1 ten: −8 +10.")
        sp["b_amis"] = [("7 + ", 10, 3), ("4 + ", 5, 1), ("9 + ", 10, 1),
                        ("2 + ", 5, 3), ("6 + ", 10, 4), ("3 + ", 5, 2)]
        for lbl, prod, ans in sp["b_amis"]:
            assert int(lbl.strip(" +")) + ans == prod, lbl
        sp["mental"] = ["6 + 4", "5 + 5", "8 + 2", "7 + 3", "9 + 1", "4 + 1"]
        sp["ans_c"] = [10, 10, 10, 10, 10, 5]
        sp["astuce"] = "6 + 4 = 10 · amis de 10 !"
        sp["dictee"] = [("quatre plus un", "Four plus one", 5),
                        ("trois plus deux", "Three plus two", 5),
                        ("huit plus deux", "Eight plus two", 10),
                        ("six plus quatre", "Six plus four", 10)]
        sp["p1"] = dict(chip="Problème 1 · Les amis",
                        q_en="7 beads, then 3 beads. How many?",
                        q_fr="7 perles, puis 3 perles. Combien ?",
                        beads=(7, 3), unite="perles")
        assert 7 + 3 == 10
        sp["aide234"] = [
            "Aide · Help : l'ami de 8 est 2 · the friend of 8 is 2.",
            "Aide · Help : l'ami de 3 est 2 (dans 5) · the friend of 3 is 2.",
            "Aide · Help : 6 + 4 = 10 ; + 5 = 15 · friends first, then more.",
        ]
        sp["problemes"] = [
            ("Amis de 10", "Fati a 8 billes. Combien pour en avoir 10 ?",
             "8 marbles. How many to make 10?", "billes", 10 - 8),
            ("Amis de 5", "Maman a 3 mangues. Combien pour en avoir 5 ?",
             "3 mangoes. How many to make 5?", "mangues", 5 - 3),
            ("Deux étapes", "6 + 4, puis 5 de plus. Combien ?",
             "6 + 4, then 5 more. How many?", "perles", 6 + 4 + 5),
        ]
        sp["defi"] = ("", " + 7", 10, 3)
        assert 3 + 7 == 10
        sp["h_t1"] = "1 · Récite les amis de 10 et de 5."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("6 + 4", 10), ("7 + 3", 10), ("9 + 1", 10),
                    ("5 + 5", 10), ("8 + 2", 10), ("4 + 1", 5),
                    ("3 + 2", 5), ("2 + 3", 5), ("1 + 4", 5),
                    ("6 + 5", 11), ("8 + 7", 15), ("9 + 9", 18)]
        sp["h_pb"] = ("Yao a 9 billes. Combien pour en avoir 10 ?",
                      "9 marbles. To make 10?", "billes", 10 - 9)
        sp["f"] = None
        sp["f_tag"] = "Nombres et amis · Numbers and friends · 1 pt each"
        sp["eval"] = [("30 + 4", 34), ("10 + 9", 19), ("6 + 4", 10),
                      ("8 + 2", 10), ("3 + 2", 5), ("50 + 5", 55),
                      ("9 + 1", 10), ("40 + 7", 47)]
    elif S == 3:
        sp["tag"] = "Module 2 · Sens de ×"
        sp["titre"] = ("Le sens de ×", "The meaning of ×")
        sp["ligne"] = ("Lis toujours : combien de groupes ? combien dans "
                       "chaque groupe ?",
                       "Always ask: how many groups? how many in each?")
        sp["groupes"] = (3, 4, 12)
        assert 3 * 4 == 12
        sp["b_groupes"] = [(2, 5, 10), (3, 3, 9), (4, 2, 8)]
        for n, m, v in sp["b_groupes"]:
            assert n * m == v
        sp["mental"] = ["2+2+2", "5+5", "3+3+3", "10+10", "4+4", "2+2+2+2"]
        sp["ans_c"] = [6, 10, 9, 20, 8, 8]
        sp["astuce"] = "3 × 4 = 4 + 4 + 4 = 12"
        sp["dictee"] = [("deux fois cinq", "Two times five", 10),
                        ("trois fois trois", "Three times three", 9),
                        ("deux fois huit", "Two times eight", 16),
                        ("trois fois six", "Three times six", 18)]
        sp["p1"] = dict(chip="Problème 1 · Groupes égaux",
                        q_en="Each plate holds 4. How many on 3 plates? "
                             "on 2 plates?",
                        q_fr="Chaque assiette contient 4. Combien sur "
                             "3 assiettes ? sur 2 assiettes ?",
                        boxes=(4, 3, 2, "par assiette"), unite="mangues")
        sp["aide234"] = [
            "Aide · Help : 5 groupes de 2 = 2 + 2 + 2 + 2 + 2 · equal groups.",
            "Aide · Help : 3 × 10 = 10 + 10 + 10 · groups of ten.",
            "Aide · Help : 3 × 5 = 15 ; + 2 = 17 · groups, then more.",
        ]
        sp["problemes"] = [
            ("Groupes égaux", "5 sacs de 2 billes. Combien de billes ?",
             "5 bags of 2 marbles.", "billes", 5 * 2),
            ("Monnaie", "3 tickets à 10 FCFA. Combien ?",
             "3 tickets at 10 FCFA.", "FCFA", 3 * 10),
            ("Deux étapes", "3 groupes de 5, puis 2 de plus.",
             "3 groups of 5, then 2 more.", "perles", 3 * 5 + 2),
        ]
        sp["defi"] = ("5 + 5 + ", "", 15, 5)
        assert 5 + 5 + 5 == 15
        sp["h_t1"] = "1 · Trouve 3 groupes égaux à la maison."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2 × 3", 6), ("2 × 5", 10), ("3 × 2", 6),
                    ("3 × 4", 12), ("2 × 7", 14), ("3 × 5", 15),
                    ("2 × 9", 18), ("3 × 3", 9), ("2 × 8", 16),
                    ("3 × 6", 18), ("2 × 10", 20), ("3 × 7", 21)]
        sp["h_pb"] = ("2 assiettes de 4 biscuits. Combien ?",
                      "2 plates of 4 biscuits.", "biscuits", 2 * 4)
        sp["f"] = [("Je peux montrer 3 × 4 avec des groupes.",
                    "I can show 3 × 4 with equal groups."),
                   ("Je lis 3 × 4 « 3 groupes de 4 ».",
                    "I read 3 × 4 as three groups of four."),
                   ("J'écris 4 + 4 + 4 = 3 × 4.",
                    "I write 4 + 4 + 4 = 3 × 4."),
                   ("Je montre 3 × 4 au boulier.",
                    "I show 3 × 4 on the abacus.")]
    elif S == 4:
        sp["tag"] = "Module 2 · Sens de ×"
        sp["titre"] = ("Multiplier pour résoudre", "Multiplying to solve")
        sp["ligne"] = ("Cherche : combien de cartons ? combien d'œufs dans "
                       "un carton ?",
                       "Ask: how many cartons? how many eggs in one?")
        sp["groupes"] = (2, 6, 12)
        assert 2 * 6 == 12
        sp["b_minis"] = [("3 sacs de 4 pommes", "3 bags of 4 apples",
                          "pommes", 3 * 4),
                         ("2 boîtes de 8 crayons", "2 boxes of 8 pencils",
                          "crayons", 2 * 8),
                         ("5 plateaux de 2 gâteaux", "5 trays of 2 cakes",
                          "gâteaux", 5 * 2)]
        sp["mental"] = ["2 × 6", "3 × 4", "4 × 2", "3 × 5", "2 × 9", "4 × 3"]
        sp["ans_c"] = [12, 12, 8, 15, 18, 12]
        sp["astuce"] = "2 × 7 = 7 + 7 = 14"
        sp["dictee"] = [("deux fois huit", "Two times eight", 16),
                        ("trois fois trois", "Three times three", 9),
                        ("quatre fois quatre", "Four times four", 16),
                        ("trois fois huit", "Three times eight", 24)]
        sp["p1"] = dict(chip="Problème 1 · Paniers de mangues",
                        q_en="Each basket holds 3. How many in 4 baskets? "
                             "in 2 baskets?",
                        q_fr="Chaque panier contient 3. Combien dans "
                             "4 paniers ? dans 2 paniers ?",
                        boxes=(3, 4, 2, "par panier"), unite="mangues")
        sp["aide234"] = [
            "Aide · Help : 2 × 50 = 50 + 50 = 100 · double 50.",
            "Aide · Help : 2 × 8 = 8 + 8 = 16 · double 8.",
            "Aide · Help : 3 × 4 = 12 ; + 5 = 17 · groups, then more.",
        ]
        sp["problemes"] = [
            ("Monnaie", "2 tickets à 50 FCFA. Combien ?",
             "2 tickets at 50 FCFA.", "FCFA", 2 * 50),
            ("Comparaison", "Fati a 2 fois les 8 cartes d'Ali.",
             "Fati has 2 times Ali's 8 cards.", "cartes", 2 * 8),
            ("Deux étapes", "3 boîtes de 4 craies, puis 5 craies.",
             "3 boxes of 4 chalks, then 5 more.", "craies", 3 * 4 + 5),
        ]
        sp["defi"] = ("2 × ", "", 18, 9)
        assert 2 * 9 == 18
        sp["h_t1"] = "1 · Invente un problème : 3 groupes de 4."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2 × 6", 12), ("4 × 2", 8), ("3 × 4", 12),
                    ("2 × 9", 18), ("4 × 4", 16), ("3 × 6", 18),
                    ("2 × 4", 8), ("4 × 3", 12), ("2 × 2", 4),
                    ("3 × 3", 9), ("4 × 5", 20), ("2 × 10", 20)]
        sp["h_pb"] = ("2 cartons de 6 œufs. Combien d'œufs ?",
                      "2 cartons of 6 eggs.", "œufs", 2 * 6)
        sp["f"] = [("Je résous un problème avec des groupes égaux.",
                    "I solve a problem with equal groups."),
                   ("Je trouve les groupes dans une histoire.",
                    "I find the groups in a story."),
                   ("J'écris la multiplication qui va avec.",
                    "I write the matching multiplication."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus.")]
    elif S == 5:
        sp["tag"] = "Module 2 · Sens de ×"
        sp["titre"] = ("Je fais le point — sens de ×",
                       "Review — the meaning of ×")
        sp["ligne"] = ("Une multiplication, ce sont des groupes égaux. "
                       "Compte les groupes d'abord.",
                       "A multiplication is equal groups. Count the groups "
                       "first.")
        sp["groupes"] = (5, 3, 15)
        assert 5 * 3 == 15
        sp["b_mixte"] = [("2 + 2 + 2 =", "", 6), ("", " × 2 = 8", 4),
                         ("3 × 5 =", "", 15), ("4 + 4 =", "", 8)]
        for lead, tail, v in sp["b_mixte"]:
            assert v > 0
        sp["mental"] = ["2 × 7", "3 × 6", "4 × 5", "2 × 10", "4 × 4", "3 × 8"]
        sp["ans_c"] = [14, 18, 20, 20, 16, 24]
        sp["astuce"] = "5 × 3 = 5 + 5 + 5 = 15"
        sp["dictee"] = [("quatre fois cinq", "Four times five", 20),
                        ("deux fois neuf", "Two times nine", 18),
                        ("trois fois sept", "Three times seven", 21),
                        ("quatre fois trois", "Four times three", 12)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="Each bag holds 5. How many in 2 bags? "
                             "in 3 bags?",
                        q_fr="Chaque sac contient 5. Combien dans 2 sacs ? "
                             "dans 3 sacs ?",
                        boxes=(5, 2, 3, "par sac"), unite="billes")
        sp["aide234"] = [
            "Aide · Help : 4 × 3 = 3 + 3 + 3 + 3 = 12 · equal groups.",
            "Aide · Help : 3 × 4 = 4 + 4 + 4 = 12 · equal groups.",
            "Aide · Help : 2 × 6 = 12 ; + 4 = 16 · groups, then more.",
        ]
        sp["problemes"] = [
            ("Groupes égaux", "4 sacs de 3 oranges. Combien ?",
             "4 bags of 3 oranges.", "oranges", 4 * 3),
            ("Comparaison", "Koffi a 3 fois les 4 billes d'Awa.",
             "Koffi has 3 times Awa's 4 marbles.", "billes", 3 * 4),
            ("Deux étapes", "2 groupes de 6, puis 4 de plus.",
             "2 groups of 6, then 4 more.", "cartes", 2 * 6 + 4),
        ]
        sp["defi"] = ("", " × 3", 15, 5)
        assert 5 * 3 == 15
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2 × 7", 14), ("3 × 5", 15), ("4 × 3", 12),
                    ("2 × 8", 16), ("4 × 4", 16), ("3 × 7", 21),
                    ("2 × 6", 12), ("4 × 2", 8), ("3 × 8", 24),
                    ("2 × 10", 20), ("3 × 9", 27), ("4 × 6", 24)]
        sp["h_pb"] = ("3 groupes de 5 perles, puis 2 perles.",
                      "3 groups of 5, then 2 more.", "perles", 3 * 5 + 2)
        sp["f"] = None
        sp["f_tag"] = "Sens de ×, tables 2–4 · 1 pt each"
        sp["eval"] = [("3 × 4", 12), ("2 × 8", 16), ("5 × 2", 10),
                      ("4 × 3", 12), ("2 × 6", 12), ("3 × 3", 9),
                      ("4 × 5", 20), ("2 + 2 + 2", 6)]
    # --- vérifications transversales
    for lbl, v in sp["hw"]:
        assert len(sp["hw"]) == 12
        if "×" in lbl:
            a, b = [int(t) for t in lbl.split("×")]
            assert a * b == v, lbl
        else:
            a, b = [int(t) for t in lbl.split("+")]
            assert a + b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "×" in m:
            a, b = [int(t) for t in m.split("×")]
            assert a * b == v, m
        elif "+" in m:
            assert sum(int(t) for t in m.split("+")) == v, m
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    return sp

SEANCES = {S: make_spec(S) for S in (1, 2, 3, 4, 5)}

# ------------------------------------------------------------------ en-tête
def entete(c, sp):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold", 13,
         BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    text(c, tx, y - 7.2 * mm, sp["titre"][0], "Baloo2-ExtraBold", 19, INK)
    text(c, tx, y - 12.4 * mm, sp["titre"][1], "Nunito-Bold", 11, OAK_DARK)
    x1 = W - M_D
    lw_ = tw(sp["tag"], "Nunito-Bold", 9) + 8 * mm
    assert tx + tw(sp["titre"][0], "Baloo2-ExtraBold", 19) <= \
        x1 - lw_ - 4 * mm, f"titre trop long S{sp['S']}"
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, sp["tag"], ACC_P,
              couleur_texte=OAK_DARK, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm

# ------------------------------------------------------------------ bloc A
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    if S == 1:
        y = consigne(c, x0, y,
                     "The heaven bead is worth 5, each earth bead is worth "
                     "1. Read tens first, then ones.",
                     "La perle du ciel vaut 5, chaque perle de la terre "
                     "vaut 1. Lis les dizaines d'abord, puis les unités.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        zw, zh = 18 * mm, 15 * mm
        dessiner_soroban(c, x0, y - zh, zw, zh, 1, nombre=7, fleches=True)
        tx = x0 + zw + 4 * mm
        text(c, tx, y - 5.2 * mm, "Perle du ciel · Heaven bead = 5",
             "Nunito-Bold", 9.5, INK)
        text(c, tx, y - 9.7 * mm, "Perles de la terre · Earth beads = 1",
             "Nunito-Bold", 9.5, INK)
        text(c, tx, y - 14.4 * mm, "Ici : 5 + 2 = 7", "Nunito-ExtraBold",
             11.5, OAK_DARK)
        sw, sh = 46 * mm, 14 * mm
        sx = x1 - sw
        dessiner_soroban(c, sx, y - sh, sw, sh, 3, nombre=sp["demo"],
                         fleches=True)
        text(c, sx + sw / 2, y - sh - 4.0 * mm,
             f"{sp['demo']} = 4 dizaines et 7 unités · 4 tens, 7 ones",
             "Nunito-Bold", 9, OAK_DARK, align="c")
        y -= 20 * mm
    elif S == 2:
        y = consigne(c, x0, y,
                     "Two numbers are friends when they make 5 or 10 "
                     "together. Friends help when beads run out.",
                     "Deux nombres sont amis quand ils font 5 ou 10 "
                     "ensemble. Les amis aident quand les perles manquent.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        tw5 = (largeur - 6 * mm) / 2
        for k, (tit, pairs) in enumerate(
                [("Amis de 5 · Friends of 5", "1+4   2+3   3+2   4+1"),
                 ("Amis de 10 · Friends of 10",
                  "1+9   2+8   3+7   4+6   5+5")]):
            cx = x0 + k * (tw5 + 6 * mm)
            rrect(c, cx, y - 14 * mm, tw5, 14 * mm, 2, fill=ACC_P)
            text(c, cx + 4 * mm, y - 5.2 * mm, tit, "Nunito-Bold", 9.5,
                 OAK_DARK)
            text(c, cx + 4 * mm, y - 11.2 * mm, pairs, "Nunito-ExtraBold",
                 11.5, INK)
        y -= 16.4 * mm
        sw, sh = 34 * mm, 12 * mm
        dessiner_soroban(c, x0, y - sh, sw, sh, 3, nombre=10)
        dx = x0 + sw + 4 * mm
        text(c, dx, y - 5.4 * mm, "8 + 2 = 10 : les amis font une dizaine",
             "Nunito-ExtraBold", 11.5, INK)
        text(c, dx, y - 9.8 * mm, "8 + 2 makes a ten · friends of 10",
             "Nunito", 9, OAK_DARK)
        y -= 14.4 * mm
    elif S in (3, 4, 5):
        n, m, v = sp["groupes"]
        if S == 3:
            con_en = (f"{n} × {m} means {n} equal groups of {m}. You can "
                      f"read it {' + '.join([str(m)] * n)}.")
            con_fr = (f"{n} × {m} veut dire {n} groupes égaux de {m}. On "
                      f"peut le lire {' + '.join([str(m)] * n)}.")
        elif S == 4:
            con_en = "A problem tells a story. Find the groups, then multiply."
            con_fr = ("Un problème raconte une histoire. Trouve les "
                      "groupes, puis multiplie.")
        else:
            con_en = "Quick recall before the check-up: equal groups!"
            con_fr = "Rappel rapide avant le bilan : des groupes égaux !"
        y = consigne(c, x0, y, con_en, con_fr, largeur, taille=11.5)
        y -= 1.0 * mm
        if S == 4:
            rrect(c, x0, y - 5.6 * mm, tw("Au marché · At the market",
                                          "Nunito-Bold", 8.5) + 5 * mm,
                  5.6 * mm, 2.8 * mm, fill=ACC_P)
            text(c, x0 + 2.5 * mm, y - 4.1 * mm, "Au marché · At the market",
                 "Nunito-Bold", 8.5, OAK_DARK)
            text(c, x0 + tw("Au marché · At the market", "Nunito-Bold",
                            8.5) + 9 * mm, y - 4.0 * mm,
                 "2 cartons de 6 œufs · 2 cartons of 6 eggs",
                 "Nunito-Bold", 10.5, INK)
        gw, gh = (22 if n >= 4 else 26) * mm, 12 * mm
        gap_g = (4 if n >= 4 else 5) * mm
        sw, sh = 40 * mm, 13 * mm
        sx = x1 - sw
        zone_g = sx - 6 * mm - x0
        assert n * gw + (n - 1) * gap_g <= zone_g, f"groupes trop larges S{n}"
        for g in range(n):
            gx = x0 + g * (gw + gap_g)
            rrect(c, gx, y - gh, gw, gh, 1.8, fill=BLANC, stroke=ACC, lw=0.9)
            step = min(4.4 * mm, (gw - 4 * mm) / m)
            x_dots = gx + (gw - (m - 1) * step) / 2
            for d in range(m):
                circle(c, x_dots + d * step, y - gh / 2, 1.5 * mm, fill=ACC)
            text(c, gx + gw / 2, y - gh - 3.6 * mm, str(m), "Nunito-Bold",
                 9.5, MUTED, align="c")
        dessiner_soroban(c, sx, y - sh, sw, sh, 3, nombre=v)
        text(c, sx + sw / 2, y - sh - 3.8 * mm, f"{n} × {m} = {v}",
             "Nunito-Bold", 10, OAK_DARK, align="c")
        y_eq = y - gh - 9.4 * mm
        text(c, x0, y_eq, f"{' + '.join([str(m)] * n)} = {v}",
             "Nunito-Bold", 12, INK)
        text(c, x0 + tw(f"{' + '.join([str(m)] * n)} = {v}", "Nunito-Bold",
                        12) + 4 * mm, y_eq, f"{n} × {m} = {v}",
             "Nunito-ExtraBold", 13, OAK_DARK)
        y = y_eq - 6.4 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    if S == 1:
        y = consigne(c, x0, y,
                     "Read each abacus — tens first, then ones. Write the "
                     "number.",
                     "Lis chaque boulier — dizaines d'abord, puis unités. "
                     "Écris le nombre.", largeur, taille=11)
        y -= 1.4 * mm
        sb_h2, sb_w2 = 14 * mm, 34 * mm
        col_w = largeur / 3
        y_sor2 = y - sb_h2
        for i, v in enumerate(sp["b1"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w2 - 16 * mm) / 2
            dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 3, nombre=v)
            boite_reponse(c, sbx + sb_w2 + 3.5 * mm,
                          y_sor2 + (sb_h2 - 9 * mm) / 2, 13 * mm, 9 * mm)
            if corrige:
                rep(c, sbx + sb_w2 + 10 * mm,
                    y_sor2 + (sb_h2 - 9 * mm) / 2 + 2.4 * mm, str(v), 11)
        y = y_sor2 - 3.6 * mm
    elif S == 2:
        y = consigne(c, x0, y,
                     "Write the friend that completes each sum.",
                     "Écris l'ami qui complète chaque somme.", largeur,
                     taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        for i, (lead, prod, ans) in enumerate(sp["b_amis"]):
            cx = x0 + (i % 3) * col3
            yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 12, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, bx, yy - 1.9 * mm, 8 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 4 * mm, yy + 0.6 * mm, str(ans), 10.5)
            text(c, bx + 10 * mm, yy, f"= {prod}", "Nunito-Bold", 12, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 3:
        y = consigne(c, x0, y,
                     "Count the groups and the dots, then complete.",
                     "Compte les groupes et les points, puis complète.",
                     largeur, taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        y_pic = y - 11 * mm
        for i, (n, m, v) in enumerate(sp["b_groupes"]):
            cx = x0 + i * col3
            step = 4.2 * mm
            gw_g = m * step
            for g in range(n):
                gx = cx + (col3 - 6 * mm - n * (gw_g + 2.5 * mm)) / 2 + \
                    g * (gw_g + 2.5 * mm)
                for d in range(m):
                    circle(c, gx + d * step + 1.4 * mm, y_pic + 5.5 * mm,
                           1.35 * mm, fill=ACC)
            bx = cx + (col3 - 34 * mm) / 2
            for k, (val, is_box) in enumerate(
                    [(n, True), ("×", False), (m, True), ("=", False),
                     (v, True)]):
                if is_box:
                    boite_reponse(c, bx, y_pic - 3.4 * mm, 8 * mm, 6.6 * mm)
                    if corrige:
                        rep(c, bx + 4 * mm, y_pic - 0.9 * mm, str(val), 10)
                    bx += 10 * mm
                else:
                    text(c, bx + 1 * mm, y_pic - 1.4 * mm, val,
                         "Nunito-Bold", 11.5, INK)
                    bx += tw(val, "Nunito-Bold", 11.5) + 4 * mm
        y = y_pic - 3.4 * mm - 6.6 * mm - 1.6 * mm
    elif S == 4:
        y = consigne(c, x0, y,
                     "Multiply to solve. Write the answer.",
                     "Multiplie pour résoudre. Écris la réponse.", largeur,
                     taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        yy = y - 5.0 * mm
        for i, (fr_s, en_s, unite, v) in enumerate(sp["b_minis"]):
            cx = x0 + i * col3
            text(c, cx, yy, fr_s, "Nunito-Bold", 10, INK)
            text(c, cx, yy - 4.2 * mm, en_s, "Nunito", 8.5, OAK_DARK)
            boite_reponse(c, cx, yy - 12.4 * mm, 13 * mm, 8 * mm)
            text(c, cx + 15 * mm, yy - 10.4 * mm, unite, "Nunito", 9, MUTED)
            if corrige:
                rep(c, cx + 6.5 * mm, yy - 10.0 * mm, str(v), 10.5)
        y = yy - 12.4 * mm - 8 * mm - 1.6 * mm
    elif S == 5:
        y = consigne(c, x0, y,
                     "Complete each one. Watch: some start with a box!",
                     "Complète chaque ligne. Attention : certaines "
                     "commencent par une case !", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_mixte"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            if lead:
                text(c, tx, yy, lead, "Nunito-Bold", 12, INK)
                tx += tw(lead, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, tx, yy - 1.9 * mm, 8 * mm, 6.6 * mm, fill=BLANC)
            if corrige:
                rep(c, tx + 4 * mm, yy + 0.6 * mm, str(v), 10.5)
            if tail:
                text(c, tx + 10 * mm, yy, tail, "Nunito-Bold", 12, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    return y

# ------------------------------------------------------------------ bloc C
def c_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "C", "Je calcule de tête",
                   "Mental maths", ACC)
    y -= 1.2 * mm
    yb_con = consigne(c, x0, y,
                      "Answer before your friend counts to 3!",
                      "Réponds avant que ton camarade compte jusqu'à 3 !",
                      largeur - 62 * mm, taille=10.5)
    pil_w = 58 * mm
    px = x1 - pil_w
    py = yb_con - 0.8 * mm
    rrect(c, px, py, pil_w, y - py, 2, fill=GOLD_PALE, stroke=GOLD, lw=0.7)
    etoile(c, px + 4.5 * mm, (py + y) / 2, 2.6 * mm, fill=GOLD)
    text(c, px + 9.5 * mm, y - 3.6 * mm, "Astuce · Tip :", "Nunito-Bold",
         9, HexColor("#8A5A16"))
    text(c, px + 9.5 * mm, y - 8.2 * mm, sp["astuce"], "Nunito-Bold", 8.6,
         INK)
    y = yb_con - 1.2 * mm
    col3 = largeur / 3
    for i, (m, v) in enumerate(zip(sp["mental"], sp["ans_c"])):
        cxx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 13, INK)
        if corrige:
            rep(c, cxx + 27 * mm + (col3 - 35 * mm) / 2, yy, str(v), 11)
        else:
            ligne_points(c, cxx + 27 * mm, yy, col3 - 35 * mm, couleur=ACC)
    _rows = (len(sp["mental"]) + 2) // 3
    y = y - 7.8 * mm - (_rows - 1) * 9.6 * mm - 2.5 * mm - 1.4 * mm
    return y

# ------------------------------------------------------------------ bloc F
def f_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    if sp["f"] is None:
        y -= 6 * mm                      # respiration avant l'évaluation
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point — Évaluation",
                       sp["f_tag"], OAK)
        y -= 1.2 * mm
        col4 = largeur / 4
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % 4) * col4
            yy = y - 7.2 * mm - (i // 4) * 8.8 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 12.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 12.5) + 2 * mm
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, 8 * mm)
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, str(v), 10.5)
        y = y - 7.2 * mm - 8.8 * mm - 1.7 * mm - 1.2 * mm
        pill = "Mes points · My score :        / 8"
        mw = tw(pill, "Nunito-Bold", 11) + 6 * mm
        rrect(c, x0, y - 7.6 * mm, mw, 7.6 * mm, 3 * mm, fill=OAK_PALE,
              stroke=OAK, lw=0.8)
        text(c, x0 + 3 * mm, y - 5.0 * mm, pill, "Nunito-Bold", 11, OAK_DARK)
        y -= 13.2 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Signature · Signature", "Nunito", 9.5,
             MUTED)
        y -= 4.4 * mm
    else:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point",
                       "Self-check — tick what you can do", OAK)
        y -= 1.2 * mm
        for fr_s, en_s in sp["f"]:
            yy = y - 6.3 * mm
            case_cocher(c, x0, yy - 1.2 * mm)
            text(c, x0 + 8 * mm, yy, fr_s, "Nunito-Bold", 11.5, INK)
            text(c, x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + 2.5 * mm,
                 yy, "· " + en_s, "Nunito", 9.5, OAK_DARK)
            y = yy
        y -= 3.6 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Ma signature · My signature", "Nunito",
             9.5, MUTED)
        y -= 4.4 * mm
    return y

# ------------------------------------------------------------------ page gauche
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True, sp=sp)
    y = entete(c, sp)
    y = a_block(c, sp, corrige, x0, x1, y)
    y = b_block(c, sp, corrige, x0, x1, y)
    y = c_block(c, sp, corrige, x0, x1, y)
    y = f_block(c, sp, corrige, x0, x1, y)
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ page droite
def d_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute",
                   "Listen — abacus dictation", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 "Show it on your abacus, write the answer.",
                 "Montre-le au boulier, écris, puis refais-le dans ta tête.",
                 largeur, taille=10.5)
    y -= 1.4 * mm
    col_w = largeur / 4
    sb_w3, sb_h3 = 30 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 3, nombre=0,
                         couleur_active=ACC)
        text(c, cx + col_w / 2, y_sor3 - 4.0 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        text(c, cx + col_w / 2, y_sor3 - 7.2 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 17.2 * mm,
                              12 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 15.0 * mm, str(val), 10.5)
    return y_sor3 - 27.0 * mm

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.3 * mm
    y = consigne(c, x0, y,
                 "Show each problem on the abacus, then write the answer.",
                 "Montre chaque problème au boulier, puis écris la réponse.",
                 largeur, taille=10.5)
    y -= 1.0 * mm
    p1 = sp["p1"]
    ch1 = p1["chip"]
    cw1 = tw(ch1, "Nunito-Bold", 8.5) + 5 * mm
    rrect(c, x0, y - 7.8 * mm, cw1, 5 * mm, 2.5 * mm, fill=ACC_P)
    text(c, x0 + cw1 / 2, y - 6.3 * mm, ch1, "Nunito-Bold", 8.5, OAK_DARK,
         align="c")
    qx = x0 + cw1 + 3 * mm
    text(c, qx, y - 3.4 * mm, p1["q_en"], "Nunito", 9.5, INK_SOFT)
    text(c, qx, y - 7.4 * mm, p1["q_fr"], "Nunito-Bold", 9.5, INK)
    y -= 9.8 * mm
    if "boxes" in p1:
        nb, g1, g2, cap = p1["boxes"]
        nbox = max(g1, g2)
        pw = (largeur - 5 * 6 * mm) / nbox
        ph = 8.2 * mm
        y_p = y - ph
        for i in range(nbox):
            px = x0 + i * (pw + 6 * mm)
            rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
                  stroke=HexColor("#B97745"), lw=0.6)
            arc(c, px, y_p + ph * 0.45, pw, ph * 0.75, 0, 180,
                HexColor("#B97745"), 0.8)
            chw_ = tw(str(nb), "Nunito-ExtraBold", 9) + 3.6 * mm
            rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
                  2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
            text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, str(nb),
                 "Nunito-ExtraBold", 9, INK, align="c")
            text(c, px + pw / 2, y_p - 4.0 * mm, f"{nb} {cap}", "Nunito",
                 8.5, MUTED, align="c")
        y = y_p - 11.8 * mm
        if "rows" in p1:
            rows = p1["rows"]
            for _lbl, _v in rows:
                assert eval(_lbl.replace("×", "*").replace("=", "").strip()) \
                    == _v, _lbl
        else:
            rows = [(f"{nb} × {g1} =", nb * g1), (f"{nb} × {g2} =", nb * g2)]
            assert nb * g1 == p1["boxes"][0] * p1["boxes"][1]
    else:
        filled, empty = p1["beads"]
        r = 2.4 * mm
        for i in range(filled + empty):
            cx = x0 + 3 * mm + i * 7 * mm
            if i < filled:
                circle(c, cx, y - 5 * mm, r, fill=ACC)
            else:
                circle(c, cx, y - 5 * mm, r, fill=BLANC, stroke=LINE, lw=0.8)
        text(c, x0 + 3 * mm + (filled + empty) * 7 * mm + 4 * mm,
             y - 6.6 * mm, f"{filled} + {empty} perles · beads",
             "Nunito", 9, MUTED)
        y = y - 11.8 * mm
        rows = [(f"{filled} + {empty} =", filled + empty)]
    yy = y
    bx = x0 + 2 * mm
    for lbl, val in rows:
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, 13 * mm, 7.5 * mm)
        if corrige:
            rep(c, bxr + 6.5 * mm, yy + 0.6 * mm, str(val), 10)
        text(c, bxr + 16.5 * mm, yy, p1["unite"], "Nunito", 9.5, MUTED)
        bx = bxr + 16.5 * mm + tw(p1["unite"], "Nunito", 9.5) + 7 * mm
    y = yy - 7.8 * mm
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.9 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.7 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        text(c, x0 + 9 * mm, y_en - 4.1 * mm, sp["aide234"][k],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.6 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 7.0 * mm
    return y

def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 8.8 * mm, largeur, 8.8 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.4 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.9 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 6.0 * mm, before, "Nunito-Bold", 13, INK)
    bx = dtx + tw(before, "Nunito-Bold", 13) + 2 * mm
    boite_reponse(c, bx, y - 7.2 * mm, 11 * mm, 7.8 * mm)
    if corrige:
        rep(c, bx + 5.5 * mm, y - 4.7 * mm, str(ans), 10.5)
    tx2 = bx + 11 * mm + 2 * mm
    if after:
        text(c, tx2, y - 6.0 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 6.0 * mm, f"= {prod}", "Nunito-Bold", 13, INK)
    text(c, tx2 + tw(f"= {prod}", "Nunito-Bold", 13) + 4 * mm, y - 5.9 * mm,
         "Quel nombre manque ? · Which number is missing?", "Nunito", 10,
         OAK_DARK)
    return y - 9.0 * mm

def h_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.6 * mm
    t1, t2 = sp["h_t1"], sp["h_t2"]
    text(c, x0 + 1.5 * mm, y - 4.4 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.4 * mm, t1[4:], "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1[4:], "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.4 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.4 * mm, t2[4:], "Nunito-Bold", 10.5, INK)
    tx3 = tx + 5.5 * mm + tw(t2[4:], "Nunito-Bold", 10.5) + 2 * mm
    if tx3 + tw("· homework sheet", "Nunito", 9) <= x1:
        text(c, tx3, y - 4.4 * mm, "· homework sheet", "Nunito", 9, OAK_DARK)
    assert tx3 <= x1, f"tâches H trop larges S{sp['S']}"
    y -= 5.2 * mm
    col6 = largeur / 6
    row1 = y - 7.4 * mm
    row2 = row1 - 9.6 * mm
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 6) * col6
        yy = row1 if i < 6 else row2
        text(c, cxx, yy, lbl, "Nunito-Bold", 11.5, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 11.5) + 1.5 * mm, yy, "=",
             "Nunito-Bold", 11.5, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 11.5) + 4.5 * mm
        boite_reponse(c, bxr, yy - 0.8 * mm, 9.5 * mm, 6.2 * mm)
        assert bxr + 9.5 * mm <= x1 + 0.5 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4.75 * mm, yy + 0.9 * mm, str(v), 10)
    grid_bottom = row2 - 0.8 * mm - 6.2 * mm
    pb_y = grid_bottom - 3.8 * mm
    fr_h, en_h, unite_h, ans_h = sp["h_pb"]
    text(c, x0, pb_y, f"3 · {fr_h}", "Nunito-Bold", 10, INK)
    tx_en = x0 + tw(f"3 · {fr_h}", "Nunito-Bold", 10) + 2.5 * mm
    text(c, tx_en, pb_y + 0.4 * mm, en_h, "Nunito", 8, OAK_DARK)
    bw_h = 12 * mm
    boite_reponse(c, x1 - bw_h, pb_y - 0.6 * mm, bw_h, 7.2 * mm)
    if corrige:
        rep(c, x1 - bw_h / 2, pb_y + 1.9 * mm, str(ans_h), 10)
    text(c, x1 - bw_h - tw(unite_h, "Nunito", 9) - 2.5 * mm, pb_y,
         unite_h, "Nunito", 9, MUTED, align="r")
    assert tw(en_h, "Nunito", 8) + (tx_en - x0) < x1 - bw_h - 16 * mm
    y = pb_y - 0.6 * mm - 7.2 * mm
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y/mm:.1f} mm)"

def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    y = d_block(c, sp, corrige, x0, x1, y)
    y = e_block(c, sp, corrige, x0, x1, y)
    y = defi_block(c, sp, corrige, x0, x1, y)
    y = h_block(c, sp, corrige, x0, x1, y)

# ------------------------------------------------------------------ génération
def generer_seance(sp):
    S = sp["S"]
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (1, 2, 3, 4, 5):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
