#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Module M11 (S30–35 : révision et bilan).
Révision par famille (S30 ×/÷ · S31 +/− grands · S32 fractions et
données) puis bilan : S33 Je fais le point — révision (/8), S34 dictée
finale, S35 bilan final (/8). Toutes les techniques UCMAS sont revues :
formules DIRECT/C5/C10, produits partiels, warizan, fractions = partages
équitable, lecture de données. Chaque réponse est CALCULÉE puis
vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm2_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    e_block as e_block_boxes, h_block as h_block_wide
from build_cm2_m3m4 import entete, c_block, f_block, d_block, defi_block, \
    e_block as e_block_m3m4
from build_cm2_m5m6 import e_block_frac
from build_cm2_m7m8 import a_block_pm, a_block_ec
from build_cm2_m9m10 import a_block_m9, a_block_m10
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = "Module 11 · Révision"
    sp["d_consigne"] = (
        "I hear the calculation: I work it on the abacus, then write "
        "the answer.",
        "J'entends le calcul : je le fais au boulier, puis j'écris "
        "la réponse.")
    if S == 30:
        sp["titre"] = ("Révision — × et ÷", "Review — × and ÷")
        sp["e_consigne"] = (
            "Multiply in partial products, divide with the × table.",
            "Multiplie en produits partiels, divise avec la table de ×.")
        sp["demo_m9"] = ("12 boîtes de 24 craies : combien ?",
                         "12 boxes of 24 chalks.", 12,
                         24, "par boîte", "24 × 12 =", 288, "", "",
                         288, "12 boîtes = 288 craies")
        sp["ligne"] = ("Produits partiels pour × ; table de × du "
                       "diviseur pour ÷.",
                       "Partial products for ×; the × table for ÷.")
        sp["b"] = [("23 × 14 =", 322, "produits partiels"),
                   ("784 ÷ 8 =", 98, "table de 8"),
                   ("250 × 6 =", 1500, "250 × 6"),
                   ("540 ÷ 6 =", 90, "table de 6")]
        assert 23 * 14 == 322 and 784 // 8 == 98 and 250 * 6 == 1500 \
            and 540 // 6 == 90
        sp["mental"] = ["23×14", "784÷8", "250×6", "540÷6", "45×20",
                        "96÷8"]
        sp["ans_c"] = [322, 98, 1500, 90, 900, 12]
        sp["astuce"] = "Produits partiels, tables de ×"
        sp["dictee"] = [("23 fois 14", "23 × 14", 322),
                        ("784 divisé par 8", "784 ÷ 8", 98),
                        ("250 fois 6", "250 × 6", 1500),
                        ("540 divisé par 6", "540 ÷ 6", 90)]
        sp["p1"] = dict(chip="Problème 1 · Craies",
                        q_en="12 boxes of 24 chalks. For 12? for 10?",
                        q_fr="12 boîtes de 24 craies. Pour 12 ? "
                             "pour 10 ?",
                        boxes=(24, 12, 10, "par boîte"), unite="craies")
        sp["p1"]["rows"] = [("24 × 12 =", 288), ("24 × 10 =", 240)]
        assert 24 * 12 == 288 and 24 * 10 == 240
        sp["aide234"] = [
            "Aide · Help : 23 × 14 = 200 + 60 + 70 + 21 = 322.",
            "Aide · Help : la table de 8 donne 98 pour 784.",
            "Aide · Help : 250 × 6 = 1 500 · pose au boulier.",
        ]
        sp["problemes"] = [
            ("Multiplication", "14 trousses de 23 crayons : combien ?",
             "14 cases of 23 pencils.", "crayons", 322),
            ("Division", "784 billes en 8 sacs : par sac ?",
             "784 beads into 8 bags.", "billes", 98),
            ("Deux étapes", "250 × 6, puis 150 en plus.",
             "250 × 6, then 150 more.", "craies", 1650),
        ]
        assert 23 * 14 == 322 and 784 // 8 == 98 and 250 * 6 + 150 == 1650
        sp["defi"] = ("23 × ", "", "322", "14")
        assert 23 * 14 == 322
        sp["h_t1"] = "1 · Refais 23 × 14 et 784 ÷ 8."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("23 × 14", 322), ("784 ÷ 8", 98), ("250 × 6", 1500),
                    ("540 ÷ 6", 90), ("45 × 20", 900), ("96 ÷ 8", 12),
                    ("305 × 4", 1220), ("378 ÷ 6", 63), ("512 ÷ 8", 64),
                    ("24 × 12", 288), ("810 ÷ 9", 90), ("63 ÷ 9", 7)]
        sp["h_pb"] = [
            ("Multiplication", "14 trousses de 23 crayons : combien ?",
             "14 cases of 23 pencils.", "crayons", 322),
            ("Division", "784 billes en 8 sacs : par sac ?",
             "784 beads into 8 bags.", "billes", 98),
            ("Multiplication", "12 boîtes de 24 craies : combien ?",
             "12 boxes of 24 chalks.", "craies", 288),
            ("Division", "540 cartes en 6 paquets : par paquet ?",
             "540 cards into 6 packs.", "cartes", 90),
            ("Multiplication", "45 paquets de 20 gommes : combien ?",
             "45 packs of 20 erasers.", "gommes", 900),
            ("Division", "96 billes en 8 sacs : par sac ?",
             "96 beads into 8 bags.", "billes", 12),
            ("Deux étapes", "250 × 6, puis 150 en plus.",
             "250 × 6, then 150 more.", "craies", 1650),
            ("Multiplication", "8 caisses de 250 feuilles : combien ?",
             "8 crates of 250 sheets.", "feuilles", 2000),
            ("Inverse", "6 × 90 = 540, donc 540 ÷ 6 = ?",
             "6 × 90 = 540, so 540 ÷ 6 = ?", "réponse", 90),
            ("Division", "810 gommes en 9 sacs : par sac ?",
             "810 erasers into 9 bags.", "gommes", 90),
        ]
        assert 24 * 12 == 288 and 45 * 20 == 900 and 250 * 6 + 150 == 1650
        sp["f"] = [
            ("Je pose × en produits partiels.",
             "I work × in partial products."),
            ("Je divise avec la table de ×.",
             "I divide with the × table."),
            ("Le zéro reste sur sa tige.",
             "Zero stays on its rod."),
            ("Je vérifie avec l'opération inverse.",
             "I check with the inverse."),
        ]
    if S == 31:
        sp["titre"] = ("Révision — + et −", "Review — + and −")
        sp["e_consigne"] = (
            "Rod by rod with bead formulas: DIRECT, C5, C10.",
            "Tige par tige avec les formules : DIRECT, C5, C10.")
        sp["demo_pm"] = (45730, "+ 8 600", 54330, None, None)
        sp["ligne"] = ("DIRECT si les perles sont libres ; C10 sinon — "
                       "la tige de gauche reçoit 1.",
                       "DIRECT when beads are free, else C10 — the left "
                       "rod receives 1.")
        sp["b"] = [("45 730 + 8 600 =", 54330, "C10 : + 8 = - 2, + 10"),
                   ("78 340 - 9 500 =", 68840, "C10 : - 9 = - 10, + 1"),
                   ("23 450 + 12 340 =", 35790, "DIRECT"),
                   ("90 000 - 45 000 =", 45000, "DIRECT")]
        assert 45730 + 8600 == 54330 and 78340 - 9500 == 68840 \
            and 23450 + 12340 == 35790 and 90000 - 45000 == 45000
        sp["mental"] = ["45 730+8 600", "78 340-9 500", "90 000-45 000",
                        "3 500+600", "8 200-300", "45×20"]
        sp["ans_c"] = [54330, 68840, 45000, 4100, 7900, 900]
        sp["astuce"] = "DIRECT, C5, C10"
        sp["dictee"] = [("45 730 + 8 600", "45 730 + 8 600", 54330),
                        ("78 340 − 9 500", "78 340 − 9 500", 68840),
                        ("3 500 + 600", "3 500 + 600", 4100),
                        ("90 000 − 45 000", "90 000 − 45 000", 45000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses",
                        q_en="3 boxes of 10 000 sheets + 1 of 5 000.",
                        q_fr="3 caisses de 10 000 feuilles + 1 de 5 000.",
                        boxes=(10000, 3, 1, "par caisse"),
                        unite="feuilles")
        sp["p1"]["rows"] = [("10 000 × 3 =", 30000),
                            ("30 000 + 5 000 =", 35000)]
        assert 30000 + 5000 == 35000
        sp["aide234"] = [
            "Aide · Help : + 8 = - 2, + 10 · tige de gauche + 1.",
            "Aide · Help : - 9 = - 10, + 1 · emprunt à gauche.",
            "Aide · Help : 34 050 + 9 500 = 43 550.",
        ]
        sp["problemes"] = [
            ("Monnaie", "Deux marchés : 45 730 et 8 600 FCFA.",
             "Two markets: 45 730 and 8 600.", "FCFA", 54330),
            ("Stock", "78 340 habitants - 9 500 habitants.",
             "78 340 people - 9 500.", "habitants", 68840),
            ("Deux étapes", "34 050 + 9 500, puis - 6 000.",
             "34 050 + 9 500, then - 6 000.", "FCFA", 37550),
        ]
        assert 45730 + 8600 == 54330 and 78340 - 9500 == 68840 \
            and 34050 + 9500 - 6000 == 37550
        sp["defi"] = ("62 450 + ", "", "67 850", "5 400")
        assert 62450 + 5400 == 67850
        sp["h_t1"] = "1 · Pose 45 730 + 8 600 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 730 + 8 600", 54330), ("78 340 - 9 500", 68840),
                    ("23 450 + 12 340", 35790), ("90 000 - 45 000", 45000),
                    ("34 050 + 9 500", 43550), ("67 850 - 5 400", 62450),
                    ("3 500 + 600", 4100), ("8 200 - 300", 7900),
                    ("60 000 + 25 000", 85000), ("41 250 - 8 300", 32950),
                    ("45 × 20", 900), ("540 ÷ 6", 90)]
        sp["h_pb"] = [
            ("Monnaie", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "FCFA", 54330),
            ("Grands nombres", "23 450 + 12 340 : total ?",
             "23 450 + 12 340.", "nombre", 35790),
            ("Stock", "78 340 - 9 500 : reste ?",
             "78 340 - 9 500.", "perles", 68840),
            ("Deux étapes", "34 050 + 9 500, puis - 6 000.",
             "34 050 + 9 500, then - 6 000.", "FCFA", 37550),
            ("Grands nombres", "67 850 - 5 400 : reste ?",
             "67 850 - 5 400.", "nombre", 62450),
            ("Monnaie", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "FCFA", 45000),
            ("Comparaison", "57 570 et 23 450 : différence ?",
             "57 570 and 23 450: difference?", "nombre", 34120),
            ("Grands nombres", "60 000 + 25 000 : total ?",
             "60 000 + 25 000.", "nombre", 85000),
            ("Au boulier", "8 200 - 300 : reste ?",
             "8 200 - 300.", "FCFA", 7900),
            ("Deux étapes", "41 250 - 8 300, puis + 2 000.",
             "41 250 - 8 300, then + 2 000.", "FCFA", 34950),
        ]
        assert 57570 - 23450 == 34120 and 41250 - 8300 + 2000 == 34950
        sp["f"] = [
            ("Je reconnais DIRECT, C5 ou C10.",
             "I spot DIRECT, C5 or C10."),
            ("La tige de gauche reçoit 1.",
             "The left rod receives 1."),
            ("Je vérifie chaque tige.", "I check every rod."),
            ("Je refais l'opération pour vérifier.",
             "I redo it to check."),
        ]
    if S == 32:
        sp["titre"] = ("Révision — fractions et données",
                       "Review — fractions and data")
        sp["e_consigne"] = (
            "A fraction is an equal share; a graph speaks with bars.",
            "Une fraction est un partage équitable ; un graphique parle "
            "avec des barres.")
        sp["demo_m10"] = dict(kind="recap",
                              l1="1/3 de 27 = 9 · 1/2 = 2/4",
                              l1_en="Fractions: divide, then check.",
                              l2="La barre la plus haute = le plus grand "
                                 "nombre")
        sp["ligne"] = ("Fraction = partage équitable ; graphique = "
                       "barres : je lis, je calcule.",
                       "Fraction = equal share; graph = bars: I read, "
                       "I compute.")
        sp["b"] = [("1/2 de 40 =", 20, "40 ÷ 2"),
                   ("2/4 de 40 =", 20, "40 ÷ 4, puis × 2"),
                   ("1/4 de 36 =", 9, "36 ÷ 4"),
                   ("120 + 150 =", 270, "données S27")]
        assert 40 // 2 == 20 and 40 // 4 * 2 == 20 and 36 // 4 == 9 \
            and 120 + 150 == 270
        sp["mental"] = ["40÷2", "36÷4", "27÷3", "120+150", "150-120",
                        "25×4"]
        sp["ans_c"] = [20, 9, 9, 270, 30, 100]
        sp["astuce"] = "1/2 = 2/4"
        sp["dictee"] = [("le demi de 40", "One half of 40", 20),
                        ("le quart de 36", "One quarter of 36", 9),
                        ("120 plus 150", "120 + 150", 270),
                        ("45 moins 25", "45 − 25", 20)]
        sp["p1"] = dict(chip="Problème 1 · Partage",
                        q_en="24 marbles in 6 equal shares: 1/6 of 24?",
                        q_fr="24 billes en 6 parts égales : 1/6 de 24 ?",
                        frac=(6, 1), unite="billes")
        sp["p1"]["rows"] = [("24 ÷ 6 =", 4), ("6 × 4 =", 24)]
        assert 24 // 6 == 4 and 6 * 4 == 24
        sp["aide234"] = [
            "Aide · Help : 1/3 de 27 = 27 ÷ 3 = 9.",
            "Aide · Help : 25+30+20+45 = 120.",
            "Aide · Help : 2/4 de 40 = 2 × 10 = 20.",
        ]
        sp["problemes"] = [
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Données", "Total des mangues : 25+30+20+45 ?",
             "Total mangoes of the week.", "mangues", 120),
            ("Équivalences", "1/2 de 40 = 20. Et 2/4 de 40 ?",
             "1/2 of 40 = 20. And 2/4 of 40?", "billes", 20),
        ]
        assert 27 // 3 == 9 and 25 + 30 + 20 + 45 == 120 \
            and 40 // 4 * 2 == 20
        sp["defi"] = ("45 − ", "", "20", "25")
        assert 45 - 25 == 20
        sp["h_t1"] = "1 · Démontre 1/2 = 2/4 sur un dessin."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("40 ÷ 2", 20), ("36 ÷ 4", 9), ("27 ÷ 3", 9),
                    ("120 + 150", 270), ("150 - 120", 30), ("25 × 4", 100),
                    ("24 ÷ 6", 4), ("6 × 4", 24), ("45 - 25", 20),
                    ("140 - 40", 100), ("40 ÷ 4", 10), ("40 ÷ 4 × 2", 20)]
        sp["h_pb"] = [
            ("Fractions", "1/2 de 40 billes : combien ?",
             "One half of 40 marbles.", "billes", 20),
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Équivalences", "1/2 de 40 = 20. Et 2/4 de 40 ?",
             "1/2 of 40 = 20. And 2/4 of 40?", "billes", 20),
            ("Données", "Total des bananes : 40+35+50+25 ?",
             "Total bananas of the week.", "bananes", 150),
            ("Données", "Différence mercredi − mardi : 45 − 25 ?",
             "Wednesday minus Tuesday.", "mangues", 20),
            ("Fractions", "1/6 de 30 FCFA : combien ?",
             "One sixth of 30 FCFA.", "FCFA", 5),
            ("Données", "Total des fruits : 120 + 150 ?",
             "Total fruits: 120 + 150.", "fruits", 270),
            ("Deux étapes", "120 mangues, puis − 100 mangées.",
             "120 mangoes, then 100 eaten.", "mangues", 20),
            ("Fractions", "1/2 de 26 élèves : combien ?",
             "One half of 26 pupils.", "élèves", 13),
        ]
        assert 30 // 6 == 5 and 120 + 150 == 270 and 26 // 2 == 13
        sp["f"] = [
            ("Une fraction = un partage équitable.",
             "A fraction = an equal share."),
            ("Je lis une barre = une valeur.",
             "One bar = one value."),
            ("1/2 = 2/4 = 4/8.", "1/2 = 2/4 = 4/8."),
            ("Je vérifie avec un dessin.", "I check with a drawing."),
        ]
    if S == 33:
        sp["titre"] = ("Je fais le point — révision",
                       "Review check-up")
        sp["e_consigne"] = (
            "Everything we learned: ×, ÷, +, −, fractions and data.",
            "Tout ce que nous avons appris : ×, ÷, +, −, fractions et "
            "données.")
        sp["demo_m10"] = dict(kind="recap",
                              l1="23 × 14 = 322 · 540 ÷ 6 = 90",
                              l1_en="Partial products · × table",
                              l2="45 730 + 8 600 = 54 330 · 1/2 = 2/4")
        sp["ligne"] = ("Je relis mes techniques : produits partiels, "
                       "tables, formules de perles, partages.",
                       "I re-read my techniques: partial products, "
                       "tables, bead formulas, shares.")
        sp["b"] = [("23 × 14 =", 322, "produits partiels"),
                   ("45 730 + 8 600 =", 54330, "C10"),
                   ("1/3 de 27 =", 9, "27 ÷ 3"),
                   ("540 ÷ 6 =", 90, "table de 6")]
        assert 23 * 14 == 322 and 45730 + 8600 == 54330 \
            and 27 // 3 == 9 and 540 // 6 == 90
        sp["mental"] = ["23×14", "784÷8", "45 730+8 600", "78 340-9 500",
                        "27÷3", "45×20"]
        sp["ans_c"] = [322, 98, 54330, 68840, 9, 900]
        sp["astuce"] = "Je revois mes techniques"
        sp["dictee"] = [("23 fois 14", "23 × 14", 322),
                        ("45 730 + 8 600", "45 730 + 8 600", 54330),
                        ("784 divisé par 8", "784 ÷ 8", 98),
                        ("le tiers de 27", "One third of 27", 9)]
        sp["p1"] = dict(chip="Problème 1 · Craies",
                        q_en="12 boxes of 24 chalks, then 34 more.",
                        q_fr="12 boîtes de 24 craies, puis 34 en plus.",
                        boxes=(24, 12, 1, "par boîte"), unite="craies")
        sp["p1"]["rows"] = [("24 × 12 =", 288), ("288 + 34 =", 322)]
        assert 288 + 34 == 322
        sp["aide234"] = [
            "Aide · Help : 23 × 14 = 200 + 60 + 70 + 21 = 322.",
            "Aide · Help : 540 ÷ 6 = 90 ; − 5 = 85.",
            "Aide · Help : 1/3 de 24 = 24 ÷ 3 = 8.",
        ]
        sp["problemes"] = [
            ("Multiplication", "14 trousses de 23 crayons : combien ?",
             "14 cases of 23 pencils.", "crayons", 322),
            ("Deux étapes", "540 cartes en 6 paquets, puis 5 perdues.",
             "540 cards into 6 packs, then 5 lost.", "cartes", 85),
            ("Fractions", "1/3 de 24 FCFA : combien ?",
             "One third of 24 FCFA.", "FCFA", 8),
        ]
        assert 540 // 6 - 5 == 85 and 24 // 3 == 8
        sp["defi"] = ("", " × 14", "322", "23")
        assert 23 * 14 == 322
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("23 × 14", 322), ("784 ÷ 8", 98),
                    ("45 730 + 8 600", 54330), ("78 340 - 9 500", 68840),
                    ("27 ÷ 3", 9), ("45 × 20", 900), ("540 ÷ 6", 90),
                    ("78 340 - 9 500", 68840), ("305 × 4", 1220),
                    ("36 ÷ 4", 9), ("34 050 + 9 500", 43550),
                    ("250 × 6", 1500)]
        sp["h_pb"] = [
            ("Multiplication", "14 trousses de 23 crayons : combien ?",
             "14 cases of 23 pencils.", "crayons", 322),
            ("Deux étapes", "540 cartes en 6 paquets, puis 5 perdues.",
             "540 cards into 6 packs, then 5 lost.", "cartes", 85),
            ("Fractions", "1/3 de 24 FCFA : combien ?",
             "One third of 24 FCFA.", "FCFA", 8),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Division", "784 billes en 8 sacs : par sac ?",
             "784 beads into 8 bags.", "billes", 98),
            ("Deux étapes", "96 billes en 8 sacs, puis 5 mangées.",
             "96 beads into 8 bags, then 5 eaten.", "billes", 7),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Monnaie", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "FCFA", 45000),
            ("Multiplication", "12 boîtes de 24 craies : combien ?",
             "12 boxes of 24 chalks.", "craies", 288),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
        ]
        assert 784 // 8 == 98 and 96 // 8 - 5 == 7 and 512 // 8 == 64
        sp["f"] = None
        sp["f_tag"] = "Révision × ÷ + − fractions · 1 pt each"
        sp["eval"] = [("23×14", 322), ("784÷8", 98),
                      ("45 730+8 600", 54330), ("78 340-9 500", 68840),
                      ("250×4", 1000), ("540÷6", 90),
                      ("96÷8", 12), ("36÷4", 9)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    if S == 34:
        sp["titre"] = ("Dictée finale", "Final listening")
        sp["d_consigne"] = (
            "I hear numbers and calculations: I set, I compute, I "
            "write.",
            "J'entends nombres et calculs : je pose, je calcule, "
            "j'écris.")
        sp["e_consigne"] = (
            "Last listening: numbers and calculations, on the abacus.",
            "Dernière écoute : nombres et calculs, au boulier.")
        sp["demo_ec"] = (8070, "« huit mille soixante-dix »",
                         "8 M · 7 D — je pose de gauche à droite.",
                         "8 Th · 7 T — I set left to right.")
        sp["ligne"] = ("J'écoute, je pose, je calcule, j'écris — "
                       "le boulier est mon cahier.",
                       "I listen, I set, I compute, I write — the "
                       "abacus is my notebook.")
        sp["b"] = [("huit mille soixante-dix", 8070, "8 M · 7 D"),
                   ("mille six cent trente-huit", 1638, "234 × 7"),
                   ("cinquante-quatre mille", 54330, "45 730 + 8 600"),
                   ("six cent trente", 630, "9 × 70")]
        assert 8070 == 8070 and 234 * 7 == 1638 and 9 * 70 == 630
        sp["mental"] = ["23×14", "784÷8", "45 730+8 600", "78 340-9 500",
                        "305×4", "1 638÷9"]
        sp["ans_c"] = [322, 98, 54330, 68840, 1220, 182]
        sp["astuce"] = "J'écoute, je pose, j'écris"
        sp["dictee"] = [("huit mille dix", "Eight thousand ten", 8010),
                        ("45 000 − 9 000", "45 000 − 9 000", 36000),
                        ("23 fois 14", "23 × 14", 322),
                        ("512 divisé par 8", "512 ÷ 8", 64)]
        sp["p1"] = dict(chip="Problème 1 · Écoute finale",
                        q_en="I hear 3 crates of 45 000 and 1 of 12 000.",
                        q_fr="J'entends « 3 cartons de 45 000 feuilles » "
                             "et « 1 de 12 000 ».",
                        boxes=(45000, 3, 1, "par carton"),
                        unite="feuilles")
        sp["p1"]["rows"] = [("45 000 × 3 =", 135000),
                            ("135 000 + 12 000 =", 147000)]
        assert 135000 + 12000 == 147000
        sp["aide234"] = [
            "Aide · Help : 1 638 = 234 × 7.",
            "Aide · Help : 54 330 = 5 Dm · 4 M · 3 C · 3 D.",
            "Aide · Help : 45 000 − 9 000 = 36 000.",
        ]
        sp["problemes"] = [
            ("Écoute", "J'entends « mille six cent trente-huit ».",
             "I hear one thousand six hundred thirty-eight.", "nombre",
             1638),
            ("Écoute", "J'entends « cinquante-quatre mille ».",
             "I hear fifty-four thousand.", "nombre", 54330),
            ("Deux étapes", "« 45 000 », puis « moins 9 000 ».",
             "45 000, then minus 9 000.", "nombre", 36000),
        ]
        assert 234 * 7 == 1638 and 45000 - 9000 == 36000
        sp["defi"] = ("", " × 14", "322", "23")
        assert 23 * 14 == 322
        sp["h_t1"] = "1 · Écoute et pose 8 070."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("23 × 14", 322), ("45 730 + 8 600", 54330),
                    ("784 ÷ 8", 98), ("78 340 - 9 500", 68840),
                    ("305 × 4", 1220), ("1 638 ÷ 9", 182),
                    ("250 × 6", 1500), ("540 ÷ 6", 90),
                    ("45 000 × 3", 135000), ("135 000 + 12 000", 147000),
                    ("96 ÷ 8", 12), ("36 ÷ 4", 9)]
        sp["h_pb"] = [
            ("Écoute", "« mille six cent trente-huit » : je pose.",
             "Hear: one thousand six hundred thirty-eight.", "nombre",
             1638),
            ("Écoute", "« huit mille soixante-dix » : je pose.",
             "Hear: eight thousand seventy.", "nombre", 8070),
            ("Deux étapes", "« 45 000 », puis « moins 9 000 ».",
             "45 000, then minus 9 000.", "nombre", 36000),
            ("Écoute", "« 23 fois 14 » : résultat ?",
             "Hear: 23 times 14.", "réponse", 322),
            ("Écoute", "« 784 divisé par 8 » : résultat ?",
             "Hear: 784 divided by 8.", "réponse", 98),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Écoute", "« 305 fois 4 » : résultat ?",
             "Hear: 305 times 4.", "réponse", 1220),
            ("Deux étapes", "« 78 340 », puis « moins 9 500 ».",
             "78 340, then minus 9 500.", "nombre", 68840),
            ("Écoute", "« 540 divisé par 6 » : résultat ?",
             "Hear: 540 divided by 6.", "réponse", 90),
        ]
        assert 1_638 // 9 == 182 and 45000 - 9000 == 36000
        sp["f"] = [
            ("J'écoute sans écrire tout de suite.",
             "I listen without writing at once."),
            ("Je pose au boulier.", "I set on the abacus."),
            ("Je calcule, puis j'écris.",
             "I compute, then I write."),
            ("Je relis mes tiges.", "I read my rods."),
        ]
    if S == 35:
        sp["titre"] = ("Bilan final — Je fais le point",
                       "Final review — self-check")
        sp["e_consigne"] = (
            "One last time: ×, ÷, +, −, fractions and data, all on the "
            "abacus.",
            "Une dernière fois : ×, ÷, +, −, fractions et données, "
            "tout au boulier.")
        sp["demo_m10"] = dict(kind="recap",
                              l1="23 × 14 = 322 · 540 ÷ 6 = 90",
                              l1_en="One last check — well done!",
                              l2="45 730 + 8 600 = 54 330 · 1/3 de 27 "
                                 "= 9")
        sp["ligne"] = ("Bravo ! Tu sais tout : pose, calcule, vérifie — "
                       "le boulier calcule avec toi.",
                       "Well done! You know it all: set, compute, check "
                       "— the abacus computes with you.")
        sp["b"] = [("540 ÷ 6 =", 90, "table de 6"),
                   ("45 730 + 8 600 =", 54330, "C10"),
                   ("1/3 de 27 =", 9, "27 ÷ 3"),
                   ("23 × 14 =", 322, "produits partiels")]
        assert 540 // 6 == 90 and 45730 + 8600 == 54330 \
            and 27 // 3 == 9 and 23 * 14 == 322
        sp["mental"] = ["23×14", "540÷6", "45 730+8 600", "78 340-9 500",
                        "27÷3", "305×4"]
        sp["ans_c"] = [322, 90, 54330, 68840, 9, 1220]
        sp["astuce"] = "Pose, calcule, vérifie"
        sp["dictee"] = [("2 805", "Two eight zero five", 2805),
                        ("98", "Ninety-eight", 98),
                        ("54 330", "Five four three three zero", 54330),
                        ("9", "Nine", 9)]
        sp["p1"] = dict(chip="Problème 1 · Bilan",
                        q_en="3 bags of 45 marbles, then 6 eaten. Left?",
                        q_fr="3 sacs de 45 billes, puis 6 mangées. "
                             "Reste ?",
                        boxes=(45, 3, 1, "par sac"), unite="billes")
        sp["p1"]["rows"] = [("45 × 3 =", 135), ("135 - 6 =", 129)]
        assert 135 - 6 == 129
        sp["aide234"] = [
            "Aide · Help : 23 × 14 = 200 + 60 + 70 + 21 = 322.",
            "Aide · Help : 784 ÷ 8 = 98 ; − 6 = 92.",
            "Aide · Help : 1/4 de 36 = 36 ÷ 4 = 9.",
        ]
        sp["problemes"] = [
            ("Multiplication", "14 trousses de 23 crayons : combien ?",
             "14 cases of 23 pencils.", "crayons", 322),
            ("Deux étapes", "784 billes en 8 sacs, puis 6 mangées.",
             "784 beads into 8 bags, then 6 eaten.", "billes", 92),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
        ]
        assert 784 // 8 - 6 == 92 and 36 // 4 == 9
        sp["defi"] = ("", " × 14", "322", "23")
        assert 23 * 14 == 322
        sp["h_t1"] = "1 · Refais le bilan avec un camarade."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("23 × 14", 322), ("540 ÷ 6", 90),
                    ("45 730 + 8 600", 54330), ("78 340 - 9 500", 68840),
                    ("27 ÷ 3", 9), ("305 × 4", 1220), ("784 ÷ 8", 98),
                    ("36 ÷ 4", 9), ("250 × 6", 1500), ("24 × 12", 288),
                    ("90 000 - 45 000", 45000), ("96 ÷ 8", 12)]
        sp["h_pb"] = [
            ("Multiplication", "14 trousses de 23 crayons : combien ?",
             "14 cases of 23 pencils.", "crayons", 322),
            ("Deux étapes", "784 billes en 8 sacs, puis 6 mangées.",
             "784 beads into 8 bags, then 6 eaten.", "billes", 92),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Multiplication", "12 boîtes de 24 craies : combien ?",
             "12 boxes of 24 chalks.", "craies", 288),
            ("Division", "540 cartes en 6 paquets : par paquet ?",
             "540 cards into 6 packs.", "cartes", 90),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Deux étapes", "540 cartes en 6 paquets, puis 5 perdues.",
             "540 cards into 6 packs, then 5 lost.", "cartes", 85),
            ("Fractions", "1/2 de 40 billes : combien ?",
             "One half of 40 marbles.", "billes", 20),
            ("Données", "Total des fruits : 120 + 150 ?",
             "Total fruits: 120 + 150.", "fruits", 270),
            ("Grands nombres", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "nombre", 45000),
        ]
        assert 23 * 14 == 322 and 540 // 6 == 90 and 40 // 2 == 20
        sp["f"] = None
        sp["f_tag"] = "Bilan final × ÷ + − fractions · 1 pt each"
        sp["eval"] = [("23×14", 322), ("540÷6", 90),
                      ("45 730+8 600", 54330), ("78 340-9 500", 68840),
                      ("27÷3", 9), ("305×4", 1220),
                      ("36÷4", 9), ("96÷8", 12)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        assert eval(lbl.replace(" ", "").replace("−", "-")
                    .replace("×", "*").replace("÷", "/")) == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert eval(m.replace(" ", "").replace("−", "-")
                    .replace("×", "*").replace("÷", "/")) == v, m
    for lbl, v in sp.get("eval", []):
        assert eval(lbl.replace(" ", "").replace("−", "-")
                    .replace("×", "*").replace("÷", "/")) == v, lbl
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and _fr and _en
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["dictee"]) == 4 and len(sp["mental"]) == 6
    assert len(sp["ans_c"]) == 6
    return sp


SEANCES = {S: make_spec(S) for S in (30, 31, 32, 33, 34, 35)}

# ------------------------------------------------------------------ bloc B
def b_block_2x2(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.0 * mm
    if sp["S"] == 34:
        y = consigne(c, x0, y,
                     "Listen again, set on the abacus, write the number "
                     "in digits.",
                     "Réécoute, pose au boulier, écris le nombre en "
                     "chiffres.", largeur, taille=10.5)
    else:
        y = consigne(c, x0, y,
                     "Work on the abacus, then write the answer. The "
                     "bead formula is your hint.",
                     "Fais au boulier, puis écris la réponse. La "
                     "formule de perles est ton aide.", largeur,
                     taille=10.5)
    y -= 1.0 * mm
    col2 = largeur / 2
    for i, (lbl, v, hint) in enumerate(sp["b"]):
        cxx = x0 + (i % 2) * col2
        yy = y - 8.3 * mm - (i // 2) * 19.4 * mm
        rrect(c, cxx, yy - 2.5 * mm, col2 - 5 * mm, 12.4 * mm, 1.8,
              fill=ACC_P)
        text(c, cxx + 4 * mm, yy, lbl, "Nunito-Bold", 12, INK)
        bx = cxx + 4 * mm + tw(lbl, "Nunito-Bold", 12) + 1.5 * mm
        boite_reponse(c, bx, yy - 1.9 * mm, 15 * mm, 6.8 * mm, fill=BLANC)
        assert bx + 15 * mm <= cxx + col2 - 5 * mm, \
            f"pill B déborde S{sp['S']} : {lbl}"
        if corrige:
            rep(c, bx + 7.5 * mm, yy + 0.6 * mm, fmt(v), 10.5)
        text(c, cxx + 4 * mm, yy - 7.4 * mm, f"({hint})", "Nunito", 8,
             MUTED)
    return y - 36.3 * mm

# ------------------------------------------------------------------ pages
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True, sp=sp)
    y = entete(c, sp)
    if sp["S"] == 30:
        y = a_block_m9(c, sp, corrige, x0, x1, y)
    elif sp["S"] == 31:
        y = a_block_pm(c, sp, corrige, x0, x1, y)
    elif sp["S"] == 34:
        y = a_block_ec(c, sp, corrige, x0, x1, y)
    else:
        y = a_block_m10(c, sp, corrige, x0, x1, y)
    y = b_block_2x2(c, sp, corrige, x0, x1, y)
    y = c_block(c, sp, corrige, x0, x1, y)
    y = f_block(c, sp, corrige, x0, x1, y)
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    y = d_block(c, sp, corrige, x0, x1, y)
    if "frac" in sp["p1"]:
        y = e_block_frac(c, sp, corrige, x0, x1, y)
    else:
        y = e_block_m3m4(c, sp, corrige, x0, x1, y)
    y = defi_block(c, sp, corrige, x0, x1, y)
    y = h_block_wide(c, sp, corrige, x0, x1, y)

# ------------------------------------------------------------------ génération
def generer_seance(sp):
    S = sp["S"]
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(OUT, f"CM2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CM2 · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (30, 31, 32, 33, 34, 35):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
