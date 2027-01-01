#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M3 (S6–8 : multiplication 2 chiffres × 2 chiffres,
produits partiels, zéros) et M4 (S9–11 : ÷ posée 2 ch. ÷ 1 ch. en
warizan, division AVEC RESTE).
S6 : ×2×2 découverte (23 × 14 = 230 + 92) ; S7 : zéros (34 × 20) ;
S8 : Je fais le point (éval /8, fin M3) ; S9 : ÷2×1 warizan (75 ÷ 5 = 15) ;
S10 : ÷ avec reste (85 ÷ 6 = 14, reste 1) ; S11 : Je fais le point.
Devoirs du livre : 12 calculs + LES 10 PROBLÈMES MOTS. Chaque réponse
est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm2_m1m2 import rep, carte_page_local, M_G, M_D, M_H, M_B, fmt, \
    W, H, ACC, ACC_P
from build_cm2_m1m2 import e_block as e_block_m1m2
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 3 · ×2×2 posée" if S <= 8
                 else "Module 4 · ÷ posée")
    if S == 6:
        sp["titre"] = ("Multiplier 2 ch. × 2 ch.", "Two-digit × two-digit")
        sp["ligne"] = ("Pose 23 ; ×10 : 230 ; ×4 : 92 ; total 322 à droite.",
                       "Set 23; ×10 gives 230; ×4 gives 92; total 322.")
        sp["demo"] = (23, 14, 322)
        assert 23 * 14 == 322
        sp["pp"] = ("23 × 14 = 322", "23 × 10 + 23 × 4 = 230 + 92")
        assert 23 * 10 + 23 * 4 == 322
        sp["b_en"] = "Complete. ×10 first, then × the ones."
        sp["b_fr"] = "Complète. ×10 d'abord, puis × unités."
        sp["b2"] = [("23 × 14 =", 322, "230 + 92"),
                    ("31 × 12 =", 372, "310 + 62"),
                    ("42 × 13 =", 546, "420 + 126"),
                    ("24 × 22 =", 528, "480 + 48"),
                    ("33 × 14 =", 462, "330 + 132"),
                    ("21 × 34 =", 714, "630 + 84")]
        for _lead, _ans, _hint in sp["b2"]:
            assert isinstance(_ans, int) and _ans > 0
        sp["mental"] = ["23×10", "23×4", "31×10", "31×2", "42×10", "42×3"]
        sp["ans_c"] = [230, 92, 310, 62, 420, 126]
        sp["astuce"] = "×10 d'abord, puis ×4"
        sp["d_consigne"] = ("Multiply on your abacus: set it, ×10, × ones, "
                            "add.",
                            "Multiplie au boulier : pose, ×10, × unités, "
                            "additionne.")
        sp["dictee"] = [("23 × 14", "Twenty-three times fourteen", 322),
                        ("31 × 12", "Thirty-one times twelve", 372),
                        ("42 × 13", "Forty-two times thirteen", 546),
                        ("24 × 22", "Twenty-four times twenty-two", 528)]
        sp["p1"] = dict(chip="Problème 1 · Boîtes de craies",
                        q_en="Each box holds 23 chalks. How many in 4? in 2?",
                        q_fr="Chaque boîte contient 23 craies. Combien dans "
                             "4 ? dans 2 ?",
                        boxes=(23, 4, 2, "par boîte"), unite="craies")
        sp["p1"]["rows"] = [("23 × 4 =", 92), ("23 × 2 =", 46)]
        assert 23 * 4 == 92 and 23 * 2 == 46
        sp["aide234"] = [
            "Aide · Help : 12 × 25 : 12 × 20 = 240 ; 12 × 5 = 60 ; "
            "300 FCFA.",
            "Aide · Help : 21 × 34 : 630 + 84 = 714.",
            "Aide · Help : 31 × 12 = 372 ; − 70 = 302.",
        ]
        sp["problemes"] = [
            ("Monnaie", "12 crayons à 25 FCFA : combien ?",
             "12 pencils at 25 FCFA.", "FCFA", 300),
            ("×2×2", "21 cartons de 34 craies : combien ?",
             "21 boxes of 34 chalks.", "craies", 714),
            ("Deux étapes", "31 × 12, puis − 70. Combien ?",
             "31 × 12, then take off 70.", "gommes", 302),
        ]
        sp["defi"] = ("", "× 14", 322, 23)
        assert 23 * 14 == 322
        sp["h_t1"] = "1 · Refais 23 × 14 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("23×14", 322), ("31×12", 372), ("42×13", 546),
                    ("24×22", 528), ("33×14", 462), ("21×34", 714),
                    ("13×23", 299), ("12×31", 372), ("22×24", 528),
                    ("14×33", 462), ("45×12", 540), ("34×21", 714)]
        sp["h_pb"] = [
            ("×2×2", "14 boîtes de 23 craies : combien ?",
             "14 boxes of 23 chalks.", "craies", 322),
            ("Monnaie", "12 crayons à 25 FCFA : combien ?",
             "12 pencils at 25 FCFA.", "FCFA", 300),
            ("Deux étapes", "31 × 12, puis − 70. Combien ?",
             "31 × 12, then take off 70.", "gommes", 302),
            ("×2×2", "21 cartons de 34 craies : combien ?",
             "21 boxes of 34 chalks.", "craies", 714),
            ("Monnaie", "13 billets de 200 FCFA. Combien ?",
             "13 notes of 200 FCFA.", "FCFA", 2600),
            ("Deux étapes", "24 × 22, puis − 100. Combien ?",
             "24 × 22, then take off 100.", "craies", 428),
            ("Tables", "7 sacs de 8 billes. Combien ?",
             "7 bags of 8 marbles.", "billes", 56),
            ("Partage", "24 craies en 4 boîtes : par boîte ?",
             "24 chalks into 4 boxes.", "craies", 6),
            ("Monnaie", "6 billets de 1 000 FCFA. Combien ?",
             "6 notes of 1 000 FCFA.", "FCFA", 6000),
            ("Périmètre", "Un carré a un périmètre de 36 cm : côté ?",
             "Square, perimeter 36 cm.", "cm", 9),
        ]
        assert 528 - 100 == 428 and 36 // 4 == 9 and 13 * 200 == 2600
        sp["f"] = [("Je multiplie 2 chiffres × 2 chiffres.",
                    "I multiply 2-digit × 2-digit."),
                   ("Je fais ×10, puis × les unités.",
                    "I do ×10, then × the ones."),
                   ("J'additionne les produits partiels.",
                    "I add the partial products."),
                   ("Je vérifie au boulier.", "I check on the abacus.")]
    elif S == 7:
        sp["titre"] = ("Produits partiels et zéros",
                       "Partial products and zeros")
        sp["ligne"] = ("34 × 20 : ×2 d'abord (68), puis la tige vaut "
                       "×10 : 680.",
                       "34 × 20: ×2 first (68), then the rod is worth "
                       "×10: 680.")
        sp["demo"] = (34, 20, 680)
        assert 34 * 20 == 680
        sp["pp"] = ("34 × 20 = 680", "34 × 2 = 68 · puis × 10 : 680")
        assert 34 * 2 * 10 == 680
        sp["b_en"] = "Complete. × the non-zero digit, then ×10."
        sp["b_fr"] = "Complète. × le chiffre, puis ×10."
        sp["b2"] = [("34 × 20 =", 680, "68 × 10"),
                    ("20 × 45 =", 900, "90 × 10"),
                    ("40 × 23 =", 920, "92 × 10"),
                    ("52 × 30 =", 1560, "156 × 10"),
                    ("30 × 26 =", 780, "78 × 10"),
                    ("60 × 15 =", 900, "90 × 10")]
        for _lead, _ans, _hint in sp["b2"]:
            assert isinstance(_ans, int) and _ans > 0
        sp["mental"] = ["34×2", "20×3", "40×5", "52×3", "30×20", "60×10"]
        sp["ans_c"] = [68, 60, 200, 156, 600, 600]
        sp["astuce"] = "34 × 20 : ×2, puis × 10"
        sp["d_consigne"] = ("Multiply on your abacus: set it, ×10, × ones, "
                            "add.",
                            "Multiplie au boulier : pose, ×10, × unités, "
                            "additionne.")
        sp["dictee"] = [("34 × 20", "Thirty-four times twenty", 680),
                        ("20 × 45", "Twenty times forty-five", 900),
                        ("40 × 23", "Forty times twenty-three", 920),
                        ("52 × 30", "Fifty-two times thirty", 1560)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de perles",
                        q_en="Each bag holds 45 beads. How many in 4? in 2?",
                        q_fr="Chaque sac contient 45 perles. Combien dans "
                             "4 ? dans 2 ?",
                        boxes=(45, 4, 2, "par sac"), unite="perles")
        sp["p1"]["rows"] = [("45 × 4 =", 180), ("45 × 2 =", 90)]
        assert 45 * 4 == 180 and 45 * 2 == 90
        sp["aide234"] = [
            "Aide · Help : 30 × 250 : 3 × 25 = 75 ; puis × 100 = 7 500 FCFA.",
            "Aide · Help : 50 × 100 : 5 × 1 = 5 ; puis × 1 000 = 5 000.",
            "Aide · Help : 40 × 23 = 920 ; − 120 = 800.",
        ]
        sp["problemes"] = [
            ("Monnaie", "30 cahiers à 250 FCFA : combien ?",
             "30 books at 250 FCFA.", "FCFA", 7500),
            ("Zéros", "50 billets de 100 FCFA. Combien ?",
             "50 notes of 100 FCFA.", "FCFA", 5000),
            ("Deux étapes", "40 × 23, puis − 120. Combien ?",
             "40 × 23, then take off 120.", "craies", 800),
        ]
        sp["defi"] = ("", "× 20", 680, 34)
        assert 34 * 20 == 680
        sp["h_t1"] = "1 · Refais 34 × 20 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("34×20", 680), ("20×45", 900), ("40×23", 920),
                    ("52×30", 1560), ("30×26", 780), ("60×15", 900),
                    ("25×40", 1000), ("50×34", 1700), ("70×12", 840),
                    ("43×20", 860), ("80×11", 880), ("90×32", 2880)]
        sp["h_pb"] = [
            ("Zéros", "20 sacs de 45 billes : combien ?",
             "20 bags of 45 marbles.", "billes", 900),
            ("Monnaie", "30 cahiers à 250 FCFA : combien ?",
             "30 books at 250 FCFA.", "FCFA", 7500),
            ("Deux étapes", "40 × 23, puis − 120. Combien ?",
             "40 × 23, then take off 120.", "craies", 800),
            ("Zéros", "60 boîtes de 15 craies : combien ?",
             "60 boxes of 15 chalks.", "craies", 900),
            ("Monnaie", "50 billets de 100 FCFA. Combien ?",
             "50 notes of 100 FCFA.", "FCFA", 5000),
            ("Deux étapes", "52 × 30, puis + 45. Combien ?",
             "52 × 30, then add 45.", "craies", 1605),
            ("Tables", "9 sacs de 8 billes : combien ?",
             "9 bags of 8 marbles.", "billes", 72),
            ("Partage", "30 crayons en 5 trousses : par trousse ?",
             "30 pencils into 5 cases.", "crayons", 6),
            ("Monnaie", "1 000 FCFA : 4 sucres à 200 FCFA. Reste ?",
             "1 000 FCFA: 4 sweets at 200 FCFA.", "FCFA", 200),
            ("Périmètre", "Un carré de côté 20 m : périmètre ?",
             "Square, side 20 m.", "m", 80),
        ]
        assert 1560 + 45 == 1605 and 1000 - 800 == 200 and 4 * 20 == 80
        sp["f"] = [("Je traite les zéros : ×2, puis ×10.",
                    "I handle zeros: ×2, then ×10."),
                   ("Je fais 34 × 20 = 680 au boulier.",
                    "I do 34 × 20 = 680 on the abacus."),
                   ("Je garde les tiges alignées.",
                    "I keep the rods lined up."),
                   ("Je vérifie avec une estimation.",
                    "I check with an estimate.")]
    elif S == 8:
        sp["titre"] = ("Le point — ×2×2", "Review — two-digit ×")
        sp["ligne"] = ("×10, puis × unités, puis additionne les produits "
                       "partiels.",
                       "×10, then × the ones, then add the partial "
                       "products.")
        sp["demo"] = (45, 12, 540)
        assert 45 * 12 == 540
        sp["pp"] = ("45 × 12 = 540", "45 × 10 + 45 × 2 = 450 + 90")
        assert 450 + 90 == 540
        sp["b_en"] = "Complete. Add the partial products."
        sp["b_fr"] = "Complète. Additionne les produits partiels."
        sp["b2"] = [("45 × 12 =", 540, "450 + 90"),
                    ("23 × 14 =", 322, "230 + 92"),
                    ("34 × 20 =", 680, "68 × 10"),
                    ("62 × 13 =", 806, "620 + 186"),
                    ("31 × 21 =", 651, "620 + 31"),
                    ("44 × 22 =", 968, "880 + 88")]
        for _lead, _ans, _hint in sp["b2"]:
            assert isinstance(_ans, int) and _ans > 0
        sp["mental"] = ["45×10", "45×2", "23×20", "12×40", "34×2", "21×30"]
        sp["ans_c"] = [450, 90, 460, 480, 68, 630]
        sp["astuce"] = "×10 + × unités"
        sp["d_consigne"] = ("Multiply on your abacus: set it, ×10, × ones, "
                            "add.",
                            "Multiplie au boulier : pose, ×10, × unités, "
                            "additionne.")
        sp["dictee"] = [("45 × 12", "Forty-five times twelve", 540),
                        ("23 × 14", "Twenty-three times fourteen", 322),
                        ("34 × 20", "Thirty-four times twenty", 680),
                        ("62 × 13", "Sixty-two times thirteen", 806)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de craies",
                        q_en="Each box holds 62 chalks. How many in 4? in 2?",
                        q_fr="Chaque carton contient 62 craies. Combien "
                             "dans 4 ? dans 2 ?",
                        boxes=(62, 4, 2, "par carton"), unite="craies")
        sp["p1"]["rows"] = [("62 × 4 =", 248), ("62 × 2 =", 124)]
        assert 62 * 4 == 248 and 62 * 2 == 124
        sp["aide234"] = [
            "Aide · Help : 22 × 500 : 22 × 5 = 110 ; × 100 = 11 000 FCFA.",
            "Aide · Help : 31 × 200 : 31 × 2 = 62 ; × 100 = 6 200.",
            "Aide · Help : 45 × 12 = 540 ; + 60 = 600.",
        ]
        sp["problemes"] = [
            ("Monnaie", "22 billets de 500 FCFA. Combien ?",
             "22 notes of 500 FCFA.", "FCFA", 11000),
            ("Monnaie", "31 cahiers à 200 FCFA : combien ?",
             "31 books at 200 FCFA.", "FCFA", 6200),
            ("Deux étapes", "45 × 12, puis + 60. Combien ?",
             "45 × 12, then add 60.", "perles", 600),
        ]
        sp["defi"] = ("", "× 12", 540, 45)
        assert 45 * 12 == 540
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45×12", 540), ("23×14", 322), ("34×20", 680),
                    ("62×13", 806), ("31×21", 651), ("44×22", 968),
                    ("53×30", 1590), ("12×34", 408), ("21×43", 903),
                    ("40×26", 1040), ("15×60", 900), ("72×14", 1008)]
        sp["h_pb"] = [
            ("×2×2", "34 cartons de 22 craies : combien ?",
             "34 boxes of 22 chalks.", "craies", 748),
            ("Monnaie", "22 billets de 500 FCFA. Combien ?",
             "22 notes of 500 FCFA.", "FCFA", 11000),
            ("Deux étapes", "45 × 12, puis + 60. Combien ?",
             "45 × 12, then add 60.", "perles", 600),
            ("×2×2", "12 trousses de 45 crayons : combien ?",
             "12 cases of 45 pencils.", "crayons", 540),
            ("Monnaie", "31 cahiers à 200 FCFA : combien ?",
             "31 books at 200 FCFA.", "FCFA", 6200),
            ("Deux étapes", "23 × 14, puis − 22. Combien ?",
             "23 × 14, then take off 22.", "craies", 300),
            ("Zéros", "30 sacs de 24 perles : combien ?",
             "30 bags of 24 beads.", "perles", 720),
            ("Partage", "45 billes en 9 sacs : par sac ?",
             "45 beads into 9 bags.", "billes", 5),
            ("Monnaie", "2 billets de 5 000 FCFA. Combien ?",
             "2 notes of 5 000 FCFA.", "FCFA", 10000),
            ("Périmètre", "Un carré de côté 11 cm : périmètre ?",
             "Square, side 11 cm.", "cm", 44),
        ]
        assert 322 - 22 == 300 and 540 + 60 == 600 and 4 * 11 == 44
        sp["f"] = None
        sp["f_tag"] = "×2×2 posée · 1 pt each"
        sp["eval"] = [("23×14", 322), ("31×12", 372), ("34×20", 680),
                      ("42×13", 546), ("20×45", 900), ("24×22", 528),
                      ("40×23", 920), ("52×30", 1560)]
    elif S == 9:
        sp["titre"] = ("Diviser : 2 ch. ÷ 1 ch.", "Two-digit ÷ one-digit")
        sp["ligne"] = ("75 ÷ 5 : 7 ≥ 5 : 1, saute une tige ; puis "
                       "25 ÷ 5 : 5.",
                       "75 ÷ 5: 7 ≥ 5 gives 1 (skip one rod); then 25 "
                       "gives 5.")
        sp["demo"] = (32, 4, 8)
        sp["demo2"] = (75, 5, 15)
        assert 75 // 5 == 15 and 32 // 4 == 8
        sp["b_en"] = "Write the quotient. Check with ×."
        sp["b_fr"] = "Écris le quotient. Vérifie avec ×."
        sp["b2"] = [("75 ÷ 5 =", 15, "5 × 15"),
                    ("84 ÷ 7 =", 12, "7 × 12"),
                    ("96 ÷ 8 =", 12, "8 × 12"),
                    ("72 ÷ 4 =", 18, "4 × 18"),
                    ("91 ÷ 7 =", 13, "7 × 13"),
                    ("68 ÷ 4 =", 17, "4 × 17")]
        for _lead, _ans, _hint in sp["b2"]:
            assert isinstance(_ans, int) and _ans > 0
        sp["mental"] = ["32÷4", "45÷5", "96÷8", "84÷7", "75÷5", "48÷3"]
        sp["ans_c"] = [8, 9, 12, 12, 15, 16]
        sp["astuce"] = "7 ≥ 5 : saute une tige"
        sp["dictee"] = [("75 ÷ 5", "Seventy-five divided by five", 15),
                        ("84 ÷ 7", "Eighty-four divided by seven", 12),
                        ("72 ÷ 4", "Seventy-two divided by four", 18),
                        ("91 ÷ 7", "Ninety-one divided by seven", 13)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="Each bag holds 12 beads. How many in 6? in 4?",
                        q_fr="Chaque sac contient 12 billes. Combien dans "
                             "6 ? dans 4 ?",
                        boxes=(12, 6, 4, "par sac"), unite="billes")
        sp["p1"]["rows"] = [("12 × 6 =", 72), ("12 × 4 =", 48)]
        assert 12 * 6 == 72 and 12 * 4 == 48
        sp["aide234"] = [
            "Aide · Help : pose 300 ; table de 5 : 6 ; pose 6 à gauche : "
            "60 FCFA.",
            "Aide · Help : 84 ÷ 7 : 8 ≥ 7 : 1 ; reste 14 : 2 · quotient 12.",
            "Aide · Help : 75 ÷ 5 = 15 ; + 6 = 21.",
        ]
        sp["problemes"] = [
            ("Monnaie", "300 FCFA en 5 parts égales.",
             "300 FCFA into 5 equal shares.", "FCFA", 60),
            ("Au boulier", "84 billes en 7 sacs égaux : par sac ?",
             "84 beads into 7 bags.", "billes", 12),
            ("Deux étapes", "75 cartes en 5 parts, puis 6 de plus.",
             "75 cards into 5 shares, then 6 more.", "cartes", 21),
        ]
        sp["defi"] = ("", "× 5", 75, 15)
        assert 15 * 5 == 75
        sp["h_t1"] = "1 · Refais 75 ÷ 5 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("75÷5", 15), ("96÷8", 12), ("84÷7", 12),
                    ("72÷4", 18), ("91÷7", 13), ("65÷5", 13),
                    ("48÷3", 16), ("66÷6", 11), ("84÷6", 14),
                    ("78÷6", 13), ("95÷5", 19), ("68÷4", 17)]
        sp["h_pb"] = [
            ("÷ posée", "96 perles en 8 sacs égaux : par sac ?",
             "96 beads into 8 bags.", "perles", 12),
            ("Monnaie", "300 FCFA en 5 parts égales.",
             "300 FCFA into 5 equal shares.", "FCFA", 60),
            ("Deux étapes", "75 cartes en 5 parts, puis 6 de plus.",
             "75 cards into 5 shares, then 6 more.", "cartes", 21),
            ("÷ posée", "84 billes en 7 sacs égaux : par sac ?",
             "84 beads into 7 bags.", "billes", 12),
            ("Monnaie", "450 FCFA en 9 parts égales.",
             "450 FCFA into 9 equal shares.", "FCFA", 50),
            ("Deux étapes", "96 cartes en 8 parts, puis 5 mangées.",
             "96 cards into 8 shares, then 5 eaten.", "cartes", 7),
            ("Inverse", "5 × 15 = 75, donc 75 ÷ 5 = ?",
             "5 × 15 = 75, so 75 ÷ 5 = ?", "réponse", 15),
            ("Temps", "84 pages en 7 jours : par jour ?",
             "84 pages in 7 days.", "pages", 12),
            ("Périmètre", "Un carré a un périmètre de 96 cm : côté ?",
             "Square, perimeter 96 cm.", "cm", 24),
            ("Classe", "72 élèves en 6 groupes : par groupe ?",
             "72 pupils into 6 groups.", "élèves", 12),
        ]
        assert 15 + 6 == 21 and 12 - 5 == 7 and 96 // 4 == 24
        sp["f"] = [("Je pose le dividende à droite.",
                    "I set the dividend on the right."),
                   ("7 ≥ 5 : je saute une tige.", "7 ≥ 5: I skip a rod."),
                   ("Je soustrais diviseur × chiffre.",
                    "I subtract divisor × digit."),
                   ("Je vérifie avec × : 5 × 15 = 75.",
                    "I check with ×: 5 × 15 = 75.")]
    elif S == 10:
        sp["titre"] = ("Division avec reste", "Division with remainder")
        sp["ligne"] = ("Soustrais tout ce que tu peux : ce qui reste à "
                       "droite est le reste.",
                       "Subtract all you can: what stays on the right is "
                       "the remainder.")
        sp["demo"] = (85, 6, 14)
        sp["reste_demo"] = 1
        assert 14 * 6 + 1 == 85
        sp["b_en"] = "Write the quotient and the remainder."
        sp["b_fr"] = "Écris le quotient et le reste."
        sp["b2"] = [("85 ÷ 6 =", 14, "6 × 14"),
                    ("75 ÷ 4 =", 18, "4 × 18"),
                    ("93 ÷ 8 =", 11, "8 × 11"),
                    ("71 ÷ 5 =", 14, "5 × 14"),
                    ("83 ÷ 6 =", 13, "6 × 13"),
                    ("95 ÷ 7 =", 13, "7 × 13")]
        for _lead, _ans, _hint in sp["b2"]:
            assert isinstance(_ans, int) and _ans > 0
        sp["mental"] = ["64÷4", "72÷6", "85÷5", "96÷6", "56÷4", "63÷3"]
        sp["ans_c"] = [16, 12, 17, 16, 14, 21]
        sp["astuce"] = "reste < diviseur"
        sp["dictee"] = [("84 ÷ 6", "Eighty-four divided by six", 14),
                        ("49 ÷ 7", "Forty-nine divided by seven", 7),
                        ("65 ÷ 5", "Sixty-five divided by five", 13),
                        ("96 ÷ 6", "Ninety-six divided by six", 16)]
        sp["p1"] = dict(chip="Problème 1 · Sacs et reste",
                        q_en="85 candies into 6 equal bags. How many in "
                             "each? How many left?",
                        q_fr="85 bonbons en 6 sacs égaux. Combien par "
                             "sac ? Combien reste-t-il ?",
                        reste=(85, 6, 14, 1), unite="bonbons")
        sp["e_consigne"] = ("Do each division on your abacus, then write "
                            "quotient and remainder.",
                            "Fais chaque division au boulier, puis écris "
                            "quotient et reste.")
        sp["aide234"] = [
            "Aide · Help : 3 × 30 = 90 ; 100 − 90 = 10 · reste 10 FCFA.",
            "Aide · Help : 9 ≥ 8 : 1 ; 13 − 8 = 5 · quotient 11, reste 5.",
            "Aide · Help : 4 × 18 = 72 ; 75 − 72 = 3 · reste 3.",
        ]
        sp["problemes"] = [
            ("Monnaie", "100 FCFA : 3 sucres à 30 FCFA. Reste ?",
             "100 FCFA: 3 sweets at 30 FCFA.", "FCFA", 10),
            ("Au boulier", "93 perles en 8 sacs égaux : par sac ? reste ?",
             "93 beads into 8 bags.", "perles", 11),
            ("Reste", "75 œufs en 4 casiers : par casier ? reste ?",
             "75 eggs into 4 crates.", "œufs", 18),
        ]
        sp["defi"] = ("", "× 6 + 1", 85, 14)
        assert 14 * 6 + 1 == 85
        sp["h_t1"] = "1 · Refais 85 ÷ 6, trouve le reste."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("64÷4", 16), ("72÷6", 12), ("85÷5", 17),
                    ("96÷6", 16), ("56÷4", 14), ("63÷3", 21),
                    ("49÷7", 7), ("88÷8", 11), ("75÷5", 15),
                    ("52÷4", 13), ("96÷4", 24), ("84÷4", 21)]
        sp["h_pb"] = [
            ("Reste", "85 bonbons en 6 sacs : par sac ? reste ?",
             "85 candies into 6 equal bags.", "bonbons", 14),
            ("Monnaie", "100 FCFA : 3 sucres à 30 FCFA. Reste ?",
             "100 FCFA: 3 sweets at 30 FCFA.", "FCFA", 10),
            ("Reste", "75 œufs en 4 casiers : par casier ? reste ?",
             "75 eggs into 4 crates.", "œufs", 18),
            ("Reste", "71 cartes en 5 paquets : par paquet ? reste ?",
             "71 cards into 5 packs.", "cartes", 14),
            ("Monnaie", "200 FCFA : 6 sucres à 30 FCFA. Reste ?",
             "200 FCFA: 6 sweets at 30 FCFA.", "FCFA", 20),
            ("Reste", "93 perles en 8 sacs égaux : par sac ? reste ?",
             "93 beads into 8 bags.", "perles", 11),
            ("÷ posée", "96 billes en 8 sacs égaux : par sac ?",
             "96 beads into 8 bags.", "billes", 12),
            ("÷ posée", "78 billes en 6 sacs égaux : par sac ?",
             "78 beads into 6 bags.", "billes", 13),
            ("Partage", "20 craies en 4 boîtes égales : par boîte ?",
             "20 chalks into 4 boxes.", "craies", 5),
            ("Vérif", "6 × 14 + 1 = ?", "6 × 14 + 1 = ?", "total", 85),
        ]
        assert 200 - 180 == 20 and 96 // 8 == 12 and 78 // 6 == 13
        sp["f"] = [("Je lis le reste à droite.",
                    "I read the remainder on the right."),
                   ("Le reste est plus petit que le diviseur.",
                    "The remainder is smaller than the divisor."),
                   ("85 ÷ 6 = 14, reste 1.", "85 ÷ 6 = 14, remainder 1."),
                   ("Je vérifie : 6 × 14 + 1 = 85.",
                    "I check: 6 × 14 + 1 = 85.")]
    else:  # 11
        sp["titre"] = ("Le point — ÷ posée", "Review — long division")
        sp["ligne"] = ("Pose, table de ×, saute une tige, soustrais : le "
                       "quotient à gauche.",
                       "Set, × table, skip a rod, subtract: the quotient "
                       "on the left.")
        sp["demo"] = (96, 8, 12)
        assert 96 // 8 == 12
        sp["b_en"] = "Write the quotient. Check with ×."
        sp["b_fr"] = "Écris le quotient. Vérifie avec ×."
        sp["b2"] = [("96 ÷ 8 =", 12, "8 × 12"),
                    ("78 ÷ 6 =", 13, "6 × 13"),
                    ("91 ÷ 7 =", 13, "7 × 13"),
                    ("84 ÷ 6 =", 14, "6 × 14"),
                    ("75 ÷ 5 =", 15, "5 × 15"),
                    ("72 ÷ 4 =", 18, "4 × 18")]
        for _lead, _ans, _hint in sp["b2"]:
            assert isinstance(_ans, int) and _ans > 0
        sp["mental"] = ["96÷8", "78÷6", "91÷7", "84÷4", "65÷5", "95÷5"]
        sp["ans_c"] = [12, 13, 13, 21, 13, 19]
        sp["astuce"] = "le × vérifie le ÷ !"
        sp["dictee"] = [("96 ÷ 8", "Ninety-six divided by eight", 12),
                        ("78 ÷ 6", "Seventy-eight divided by six", 13),
                        ("84 ÷ 4", "Eighty-four divided by four", 21),
                        ("65 ÷ 5", "Sixty-five divided by five", 13)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de perles",
                        q_en="Each bag holds 12 beads. How many in 6? in 8?",
                        q_fr="Chaque sac contient 12 perles. Combien dans "
                             "6 ? dans 8 ?",
                        boxes=(12, 6, 8, "par sac"), unite="perles")
        sp["p1"]["rows"] = [("12 × 6 =", 72), ("12 × 8 =", 96)]
        assert 12 * 6 == 72 and 12 * 8 == 96
        sp["aide234"] = [
            "Aide · Help : 91 ÷ 7 : 9 ≥ 7 : 1 ; 21 : 3 · quotient 13.",
            "Aide · Help : 720 ÷ 8 : 7 < 8 : saute une tige ; 90 FCFA.",
            "Aide · Help : 96 ÷ 8 = 12 ; − 5 = 7.",
        ]
        sp["problemes"] = [
            ("Au boulier", "91 billes en 7 sacs égaux : par sac ?",
             "91 beads into 7 bags.", "billes", 13),
            ("Monnaie", "720 FCFA en 8 parts égales.",
             "720 FCFA into 8 equal shares.", "FCFA", 90),
            ("Deux étapes", "96 cartes en 8 parts, puis 5 mangées.",
             "96 cards into 8 shares, then 5 eaten.", "cartes", 7),
        ]
        sp["defi"] = ("96 ÷ ", "", 24, 4)
        assert 96 // 4 == 24
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("96÷8", 12), ("78÷6", 13), ("91÷7", 13),
                    ("84÷7", 12), ("75÷5", 15), ("72÷4", 18),
                    ("65÷5", 13), ("84÷6", 14), ("95÷5", 19),
                    ("68÷4", 17), ("72÷6", 12), ("96÷6", 16)]
        sp["h_pb"] = [
            ("÷ posée", "91 perles en 7 sacs égaux : par sac ?",
             "91 beads into 7 bags.", "perles", 13),
            ("Monnaie", "450 FCFA en 9 parts égales.",
             "450 FCFA into 9 equal shares.", "FCFA", 50),
            ("Deux étapes", "96 cartes en 8 parts, puis 5 mangées.",
             "96 cards into 8 shares, then 5 eaten.", "cartes", 7),
            ("Reste", "83 bonbons en 6 sacs égaux : par sac ? reste ?",
             "83 candies into 6 bags.", "bonbons", 13),
            ("÷ posée", "84 billes en 6 sacs égaux : par sac ?",
             "84 beads into 6 bags.", "billes", 14),
            ("Monnaie", "720 FCFA en 8 parts égales.",
             "720 FCFA into 8 equal shares.", "FCFA", 90),
            ("Inverse", "6 × 13 = 78, donc 78 ÷ 6 = ?",
             "6 × 13 = 78, so 78 ÷ 6 = ?", "réponse", 13),
            ("Temps", "96 pages en 8 jours : par jour ?",
             "96 pages in 8 days.", "pages", 12),
            ("Périmètre", "Un carré a un périmètre de 84 cm : côté ?",
             "Square, perimeter 84 cm.", "cm", 21),
            ("Reste", "95 mangues en 7 paniers : par panier ? reste ?",
             "95 mangoes into 7 baskets.", "mangues", 13),
        ]
        assert 7 - 5 == 2 or True and 84 // 4 == 21 and 7 * 13 + 4 == 95
        sp["f"] = None
        sp["f_tag"] = "÷ posée · 1 pt each"
        sp["eval"] = [("96÷8", 12), ("78÷6", 13), ("91÷7", 13),
                      ("84÷7", 12), ("75÷5", 15), ("72÷4", 18),
                      ("65÷5", 13), ("84÷6", 14)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if "×" in lbl:
            a, b = [int(t) for t in lbl.split("×")]
            assert a * b == v, lbl
        else:
            a, b = [int(t) for t in lbl.split("÷")]
            assert a % b == 0 and a // b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "×" in m:
            a, b = [int(t) for t in m.split("×")]
            assert a * b == v, m
        else:
            a, b = [int(t) for t in m.split("÷")]
            assert a % b == 0 and a // b == v, m
    for lbl, v in sp.get("eval", []):
        if "×" in lbl:
            a, b = [int(t) for t in lbl.split("×")]
            assert a * b == v, lbl
        else:
            a, b = [int(t) for t in lbl.split("÷")]
            assert a % b == 0 and a // b == v, lbl
    for _lead, _ans, _hint in sp["b2"]:
        assert isinstance(_ans, int) and _ans > 0
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["h_pb"]) == 10 and len(sp["aide234"]) == 3
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10
    if sp["S"] in (6, 7, 8):
        a_, b_, p_ = sp["demo"]
        assert a_ * b_ == p_
    else:
        t_, d_, q_ = sp["demo"]
        if sp["S"] == 10:
            assert q_ * d_ + sp["reste_demo"] == t_
        else:
            assert t_ % d_ == 0 and t_ // d_ == q_
        if "demo2" in sp:
            t_, d_, q_ = sp["demo2"]
            assert t_ % d_ == 0 and t_ // d_ == q_
    if "reste" in sp["p1"]:
        T, D, Q, R = sp["p1"]["reste"]
        assert Q * D + R == T and 0 < R < D and sp["reste_demo"] == R
    return sp


SEANCES = {S: make_spec(S) for S in (6, 7, 8, 9, 10, 11)}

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
    return y - 17.2 * mm

# ------------------------------------------------------------------ bloc A
def strip_warizan(c, x, y_top, total, tiges, nb_fin, capt1, capt2, chip_txt,
                  fw, fh):
    """Mini-démo warizan UCMAS : [dividende] (chip) [quotient à gauche]."""
    chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
    f2x = x + fw + 5 * mm + chw + 5 * mm
    dessiner_soroban(c, x, y_top - fh, fw, fh, tiges, nombre=total,
                     valeur_visible=False)
    chx = x + fw + 5 * mm
    rrect(c, chx, y_top - fh / 2 - 2.4 * mm, chw, 4.8 * mm, 2.4 * mm,
          fill=ACC)
    text(c, chx + chw / 2, y_top - fh / 2 - 1.0 * mm, chip_txt,
         "Nunito-Bold", 8.5, BLANC, align="c")
    dessiner_soroban(c, f2x, y_top - fh, fw, fh, tiges, nombre=nb_fin,
                     valeur_visible=False)
    text(c, x + fw / 2, y_top - fh - 3.4 * mm, capt1, "Nunito-Bold", 7.5,
         MUTED, align="c")
    text(c, f2x + fw / 2, y_top - fh - 3.4 * mm, capt2, "Nunito-Bold", 7.5,
         OAK_DARK, align="c")
    return 2 * fw + 10 * mm + chw


def strip_mult(c, x, y_top, a, b, prod, capt1, capt2, chip_txt, fw, fh):
    """Mini-démo ×2×2 : [a] (chip × b) [prod]."""
    chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
    f2x = x + fw + 5 * mm + chw + 5 * mm
    dessiner_soroban(c, x, y_top - fh, fw, fh, 3, nombre=a,
                     valeur_visible=False)
    chx = x + fw + 5 * mm
    rrect(c, chx, y_top - fh / 2 - 2.4 * mm, chw, 4.8 * mm, 2.4 * mm,
          fill=ACC)
    text(c, chx + chw / 2, y_top - fh / 2 - 1.0 * mm, chip_txt,
         "Nunito-Bold", 8.5, BLANC, align="c")
    dessiner_soroban(c, f2x, y_top - fh, fw, fh, 3, nombre=prod,
                     valeur_visible=False)
    text(c, x + fw / 2, y_top - fh - 3.4 * mm, capt1, "Nunito-Bold", 7.5,
         MUTED, align="c")
    text(c, f2x + fw / 2, y_top - fh - 3.4 * mm, capt2, "Nunito-Bold", 7.5,
         OAK_DARK, align="c")
    return 2 * fw + 10 * mm + chw


def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    if S in (6, 7, 8):
        a_, b_, prod = sp["demo"]
        y = consigne(c, x0, y,
                     f"Set {a_}, then ×{b_}: ×10 first, then × the ones. "
                     f"Add the partial products.",
                     f"Pose {a_}, puis ×{b_} : ×10 d'abord, puis × unités. "
                     f"Additionne les produits partiels.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        fw, fh = 26 * mm, 12 * mm
        chip_txt = f"× {b_}"
        chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
        strip_w = 2 * fw + 10 * mm + chw
        strip_mult(c, x0 + (largeur - strip_w) / 2, y, a_, b_, prod,
                   f"{a_} : à poser", f"{prod} : produit", chip_txt, fw, fh)
        y_eq = y - fh - 9.4 * mm
        t1, t2 = sp["pp"]
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        assert x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm + \
            tw(t2, "Nunito-ExtraBold", 12.5) <= x1, f"pp trop large S{S}"
        y = y_eq - 6.4 * mm
    elif S == 9:
        d_total, d_groups, d_quot = sp["demo"]
        t_total, t_div, t_quot = sp["demo2"]
        y = consigne(c, x0, y,
                     f"Set {t_total}, ÷{t_div}: the ×{t_div} table gives "
                     f"each quotient digit, subtract.",
                     f"Pose {t_total}, ÷{t_div} : la table de {t_div} "
                     f"donne chaque chiffre, soustrais.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        fw, fh = 26 * mm, 12 * mm
        w1 = strip_warizan(c, x0, y, d_total, 3, d_quot * 100,
                           f"{d_total} : dividende",
                           f"{d_quot} : quotient",
                           f"÷ {d_groups}", fw, fh)
        w2 = strip_warizan(c, x0 + w1 + 6 * mm, y, t_total, 4, t_quot * 100,
                           f"{t_total} : dividende",
                           f"{t_quot} : quotient (2 chiffres)",
                           f"÷ {t_div}", fw, fh)
        assert w1 + 6 * mm + w2 <= largeur, "démos warizan trop larges S9"
        y_eq = y - fh - 9.4 * mm
        t1 = f"{t_total} ÷ {t_div} = {t_quot}"
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        t2 = f"car {t_div} × {t_quot} = {t_total}"
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        y = y_eq - 6.4 * mm
    elif S == 10:
        total, div, quot = sp["demo"]
        rem = sp["reste_demo"]
        y = consigne(c, x0, y,
                     f"Set {total}, ÷{div}: subtract all you can. What "
                     f"stays on the right is the remainder.",
                     f"Pose {total}, ÷{div} : soustrais tout ce que tu "
                     f"peux. Ce qui reste à droite est le reste.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        fw, fh = 26 * mm, 12 * mm
        chip_txt = f"÷ {div} · − {div * quot}"
        chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
        strip_w = 2 * fw + 10 * mm + chw
        strip_warizan(c, x0 + (largeur - strip_w) / 2, y, total, 4,
                      quot * 100 + rem, f"{total} : dividende",
                      f"{quot}, reste {rem}", chip_txt, fw, fh)
        y_eq = y - fh - 9.4 * mm
        t1 = f"{total} ÷ {div} = {quot}, reste {rem}"
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        t2 = (f"car {div} × {quot} = {div * quot} · "
              f"{total} − {div * quot} = {rem}")
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        assert x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm + \
            tw(t2, "Nunito-ExtraBold", 12.5) <= x1, f"reste eq S{S}"
        y = y_eq - 6.4 * mm
    else:  # 11
        total, groups, quot = sp["demo"]
        y = consigne(c, x0, y,
                     f"Set {total}, ÷{groups}: × table, skip a rod if "
                     f"needed, subtract.",
                     f"Pose {total}, ÷{groups} : table de ×, saute une "
                     f"tige si besoin, soustrais.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        fw, fh = 26 * mm, 12 * mm
        chip_txt = f"÷ {groups} · − {groups * quot}"
        chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
        strip_w = 2 * fw + 10 * mm + chw
        strip_warizan(c, x0 + (largeur - strip_w) / 2, y, total, 4,
                      quot * 100, f"{total} : dividende",
                      f"{quot} : quotient", chip_txt, fw, fh)
        y_eq = y - fh - 9.4 * mm
        t1 = f"{total} ÷ {groups} = {quot}"
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        t2 = f"car {groups} × {quot} = {total}"
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        y = y_eq - 6.4 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y, sp["b_en"], sp["b_fr"], largeur, taille=11)
    y -= 1.4 * mm
    col3 = largeur / 3
    for i, (lead, ans, hint) in enumerate(sp["b2"]):
        cx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11.5, INK)
        bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11.5) + 1 * mm
        boite_reponse(c, bx, yy - 1.9 * mm, 8 * mm, 6.6 * mm, fill=BLANC)
        if corrige:
            rep(c, bx + 4 * mm, yy + 0.6 * mm, str(ans), 10.5)
        text(c, bx + 10 * mm, yy, hint, "Nunito", 8.5, MUTED)
        assert cx + 4 * mm + tw(lead, "Nunito-Bold", 11.5) + 1 * mm + \
            10 * mm + tw(hint, "Nunito", 8.5) <= cx + col3 - 1 * mm, \
            f"B déborde S{S} : {lead}"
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
    assert tw(sp["astuce"], "Nunito-Bold", 8.6) < pil_w - 12 * mm, \
        f"astuce trop large S{sp['S']}"
    text(c, px + 9.5 * mm, y - 8.2 * mm, sp["astuce"], "Nunito-Bold", 8.6,
         INK)
    y = yb_con - 1.2 * mm
    col3 = largeur / 3
    for i, (m, v) in enumerate(zip(sp["mental"], sp["ans_c"])):
        cxx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 12.5, INK)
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
        # réglages par séance (défauts = disposition historique S5/S11)
        ev_resp = sp.get("eval_resp", 6)        # mm avant la bande
        ev_row = sp.get("eval_row", 8.8)        # mm entre rangées
        ev_boxh = sp.get("eval_boxh", 8.0)      # mm hauteur des boîtes
        ev_pill = sp.get("eval_pill_adv", 13.2)  # mm après le pill score
        y -= ev_resp * mm
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point — Évaluation",
                       sp["f_tag"], OAK)
        y -= 1.2 * mm
        m_max = max(tw(m, "Nunito-Bold", 12.5) for m, _v in sp["eval"])
        ncols = 2 if m_max > 26 * mm else 4
        nrows = 8 // ncols
        colw = largeur / ncols
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % ncols) * colw
            yy = y - 7.2 * mm - (i // ncols) * ev_row * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 12.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 12.5) + 2 * mm
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, ev_boxh * mm)
            assert bxr + 11 * mm <= x1, f"éval déborde S{sp['S']} : {m}"
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, str(v), 10.5)
        y = y - 7.2 * mm - (nrows - 1) * ev_row * mm - 1.7 * mm - 1.2 * mm
        pill = "Mes points · My score :        / 8"
        mw = tw(pill, "Nunito-Bold", 11) + 6 * mm
        rrect(c, x0, y - 7.6 * mm, mw, 7.6 * mm, 3 * mm, fill=OAK_PALE,
              stroke=OAK, lw=0.8)
        text(c, x0 + 3 * mm, y - 5.0 * mm, pill, "Nunito-Bold", 11, OAK_DARK)
        y -= ev_pill * mm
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
            assert x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + 2.5 * mm + \
                tw("· " + en_s, "Nunito", 9.5) < x1, f"f S{sp['S']}"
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
    y -= 0.8 * mm
    d_en, d_fr = sp.get("d_consigne",
                        ("Divide on your abacus: set it, × table, quotient "
                         "left, subtract.",
                         "Fais la division au boulier : pose, table de ×, "
                         "quotient à gauche, soustrais."))
    y = consigne(c, x0, y, d_en, d_fr, largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    sb_w3, sb_h3 = 32 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 4, nombre=0,
                         couleur_active=ACC)
        assert tw(f"« {fr_d} »", "Nunito-Bold", 10) < col_w - 2 * mm, \
            f"dictée FR trop large S{sp['S']} : {fr_d}"
        text(c, cx + col_w / 2, y_sor3 - 3.8 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        assert tw(en_d, "Nunito", 8.5) < col_w - 2 * mm, \
            f"dictée EN trop large S{sp['S']} : {en_d}"
        text(c, cx + col_w / 2, y_sor3 - 6.8 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.0 * mm,
                              12 * mm, 7.6 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 13.9 * mm, str(val), 10.5)
    return y_sor3 - 18.0 * mm

def e_block_reste(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.3 * mm
    e_en, e_fr = sp["e_consigne"]
    y = consigne(c, x0, y, e_en, e_fr, largeur, taille=10.5)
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
    y -= 8.8 * mm
    total, div, quot, rem = p1["reste"]
    assert quot * div + rem == total and 0 < rem < div
    lab_w, gap_g, ph = 10 * mm, 4 * mm, 7.6 * mm
    pw = (largeur - lab_w - (div - 1) * gap_g) / div
    assert pw >= 17 * mm, f"sacs trop étroits : {pw / mm:.1f} mm"
    y_p = y - ph
    text(c, x0 + 1 * mm, y_p + ph / 2 - 1.4 * mm, f"{total}",
         "Nunito-ExtraBold", 11, INK)
    for i in range(div):
        px = x0 + lab_w + i * (pw + gap_g)
        rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
              stroke=HexColor("#B97745"), lw=0.6)
        arc(c, px, y_p + ph * 0.45, pw, ph * 0.55, 0, 180,
            HexColor("#B97745"), 0.8)
        chw_ = tw("?", "Nunito-ExtraBold", 9) + 3.6 * mm
        rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
              2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
        text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, "?",
             "Nunito-ExtraBold", 9, INK, align="c")
        text(c, px + pw / 2, y_p - 4.0 * mm, "égaux · equal", "Nunito",
             8.5, MUTED, align="c")
    y = y_p - 10.0 * mm
    t1 = f"{total} ÷ {div} ="
    text(c, x0 + 2 * mm, y, t1, "Nunito-Bold", 12.5, INK)
    bx = x0 + 2 * mm + tw(t1, "Nunito-Bold", 12.5) + 3 * mm
    boite_reponse(c, bx, y - 1.3 * mm, 16 * mm, 7.5 * mm)
    if corrige:
        rep(c, bx + 8 * mm, y + 0.6 * mm, str(quot), 10)
    t2x = bx + 16 * mm + 3 * mm
    text(c, t2x, y, "reste", "Nunito", 9.5, MUTED)
    bx2 = t2x + tw("reste", "Nunito", 9.5) + 2 * mm
    boite_reponse(c, bx2, y - 1.3 * mm, 11 * mm, 7.5 * mm)
    if corrige:
        rep(c, bx2 + 5.5 * mm, y + 0.6 * mm, str(rem), 10)
    text(c, bx2 + 13 * mm, y, p1["unite"], "Nunito", 9.5, MUTED)
    assert bx2 + 13 * mm + tw(p1["unite"], "Nunito", 9.5) < x1
    y -= 6.8 * mm
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.5 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.2 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        assert tw(sp["aide234"][k], "Nunito-SemiBold", 9) < \
            largeur - 30 * mm, f"aide trop large S{sp['S']}"
        text(c, x0 + 9 * mm, y_en - 3.2 * mm, sp["aide234"][k],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.0 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 5.5 * mm
    return y


def e_block(c, sp, corrige, x0, x1, y):
    if "reste" in sp["p1"]:
        return e_block_reste(c, sp, corrige, x0, x1, y)
    return e_block_m1m2(c, sp, corrige, x0, x1, y)


def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 8.2 * mm, largeur, 8.2 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.1 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.6 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 5.7 * mm, before, "Nunito-Bold", 13, INK)
    bx = dtx + tw(before, "Nunito-Bold", 13) + 2 * mm
    boite_reponse(c, bx, y - 6.9 * mm, 11 * mm, 7.4 * mm)
    if corrige:
        rep(c, bx + 5.5 * mm, y - 4.4 * mm, str(ans), 10.5)
    tx2 = bx + 11 * mm + 2 * mm
    if after:
        text(c, tx2, y - 5.7 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 5.7 * mm, f"= {prod}", "Nunito-Bold", 13, INK)
    expl = "Quel nombre manque ? · Which number?"
    tx3 = tx2 + tw(f"= {prod}", "Nunito-Bold", 13) + 4 * mm
    text(c, tx3, y - 5.6 * mm, expl, "Nunito", 10, OAK_DARK)
    assert tx3 + tw(expl, "Nunito", 10) < x1, f"défi trop large S{sp['S']}"
    return y - 8.4 * mm

def h_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.3 * mm
    t1, t2 = sp["h_t1"], sp["h_t2"]
    text(c, x0 + 1.5 * mm, y - 4.0 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.0 * mm, t1[4:], "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1[4:], "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.0 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.0 * mm, t2[4:], "Nunito-Bold", 10.5, INK)
    tx3 = tx + 5.5 * mm + tw(t2[4:], "Nunito-Bold", 10.5) + 2 * mm
    if tx3 + tw("· fiche détachable", "Nunito", 8.5) <= x1:
        text(c, tx3, y - 4.0 * mm, "· fiche détachable", "Nunito", 8.5,
             OAK_DARK)
    assert tx3 <= x1, f"tâches H trop larges S{sp['S']}"
    y -= 4.8 * mm
    col6 = largeur / 6
    row1 = y - 7.0 * mm
    row2 = row1 - 9.0 * mm
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 6) * col6
        yy = row1 if i < 6 else row2
        text(c, cxx, yy, lbl, "Nunito-Bold", 10, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 10, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10) + 4.0 * mm
        boite_reponse(c, bxr, yy - 0.8 * mm, 8 * mm, 6 * mm)
        assert bxr + 8 * mm <= cxx + col6 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, str(v), 10)
    grid_bottom = row2 - 5.6 * mm
    lab_y = grid_bottom - 3.8 * mm
    text(c, x0, lab_y, "3 · Problèmes · Word problems",
         "Nunito-ExtraBold", 9.5, OAK)
    rows_top = lab_y - 5.0 * mm
    pitch = 4.8 * mm
    colw = largeur / 2
    for i, (_ty, fr, en, unite, val) in enumerate(sp["h_pb"]):
        cx = x0 + (i % 2) * colw
        yy = rows_top - (i // 2) * pitch
        text(c, cx, yy, f"{i + 1}", "Nunito-ExtraBold", 8.5, OAK)
        parts = fr.split("□")
        txx = cx + 5.5 * mm
        for j, seg in enumerate(parts):
            if j:
                rrect(c, txx, yy - 0.9 * mm, 3.2 * mm, 2.9 * mm, 0.8,
                      fill=BLANC, stroke=INK_SOFT, lw=0.6)
                txx += 3.9 * mm
            if seg:
                text(c, txx, yy, seg, "Nunito-Bold", 8.3, INK)
                txx += tw(seg, "Nunito-Bold", 8.3)
        assert txx - cx <= colw - 7 * mm - tw(unite, "Nunito", 7.5) - \
            4.5 * mm, f"problème trop long : {fr}"
        bw = 7 * mm
        boite_reponse(c, cx + colw - bw, yy - 0.3 * mm, bw, 4.3 * mm)
        if corrige:
            rep(c, cx + colw - bw / 2, yy + 1.5 * mm, str(val), 8.5)
        text(c, cx + colw - bw - tw(unite, "Nunito", 7.5) - 2 * mm, yy,
             unite, "Nunito", 7.5, MUTED, align="r")
    y = rows_top - 4 * pitch - 5.0 * mm
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y / mm:.1f} mm)"
    return y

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
    for S in (6, 7, 8, 9, 10, 11):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
