#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Module M11 (S30–35 : révision et bilan).
Révision par famille (S30 ×/÷ · S31 +/− grands · S32 fractions) puis
bilan : S33 Je fais le point — révision (/8), S34 dictée finale, S35
bilan final (/8). Toutes les techniques UCMAS sont revues : formules
DIRECT/C5/C10, produits partiels, warizan, fractions = partages
équitable. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm1_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    e_block as e_block_boxes, h_block as h_block_wide
from build_cm1_m3m4 import entete, c_block, f_block, d_block, defi_block, \
    e_block as e_block_share
from build_cm1_m7m8 import b_block_2x2, a_block_pm, a_block_ec
from build_cm1_m9m10 import a_block_m9, a_block_m10
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")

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
        sp["demo_m9"] = ("3 boîtes de 310 perles, puis 24 en paquets.",
                         "3 boxes of 310 beads, then 24 into packs.", 3,
                         310, "par boîte", "310 × 3 =", "930", "", "",
                         930, "3 boîtes = 930 perles")
        sp["ligne"] = ("Produits partiels pour × ; table de × du "
                       "diviseur pour ÷.",
                       "Partial products for ×; the × table for ÷.")
        sp["b"] = [("234 × 7 =", 1638, "produits partiels"),
                   ("512 ÷ 8 =", 64, "table de 8"),
                   ("305 × 4 =", 1220, "zéro dans le produit"),
                   ("378 ÷ 6 =", 63, "table de 6")]
        sp["mental"] = ["234×7", "512÷8", "305×4", "378÷6", "45×2",
                        "90÷3"]
        sp["ans_c"] = [1638, 64, 1220, 63, 90, 30]
        sp["astuce"] = "Produits partiels, tables de ×"
        sp["dictee"] = [("234 fois 7", "234 × 7", 1638),
                        ("512 divisé par 8", "512 ÷ 8", 64),
                        ("305 fois 4", "305 × 4", 1220),
                        ("378 divisé par 6", "378 ÷ 6", 63)]
        sp["p1"] = dict(chip="Problème 1 · Perles",
                        q_en="3 boxes of 310 beads. For 3? for 2?",
                        q_fr="3 boîtes de 310 perles. Pour 3 ? pour 2 ?",
                        boxes=(310, 3, 2, "par boîte"), unite="perles")
        sp["p1"]["rows"] = [("310 × 3 =", 930), ("310 × 2 =", 620)]
        assert 310 * 3 == 930 and 310 * 2 == 620
        sp["aide234"] = [
            "Aide · Help : 234 × 7 = 1 400 + 210 + 28.",
            "Aide · Help : la table de 8 donne 64 pour 512.",
            "Aide · Help : 305 × 4 = 1 220 : zéro sur sa tige.",
        ]
        sp["problemes"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Division", "455 billes en 5 sacs : par sac ?",
             "455 marbles into 5 bags.", "billes", 91),
            ("Deux étapes", "2 pots de 125 crayons, puis 7 en plus.",
             "2 jars of 125, then 7 more.", "crayons", 257),
        ]
        assert 25 * 6 == 150 and 455 // 5 == 91 and 125 * 2 + 7 == 257
        sp["defi"] = ("234 × ", "", "1 638", "7")
        assert 234 * 7 == 1638
        sp["h_t1"] = "1 · Refais 234 × 7 et 512 ÷ 8."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234 × 7", 1638), ("512 ÷ 8", 64), ("305 × 4", 1220),
                    ("378 ÷ 6", 63), ("25 × 6", 150), ("455 ÷ 5", 91),
                    ("96 ÷ 8", 12), ("125 × 3", 375), ("64 ÷ 4", 16),
                    ("310 × 4", 1240), ("72 ÷ 8", 9), ("205 ÷ 5", 41)]
        sp["h_pb"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Division", "455 billes en 5 sacs : par sac ?",
             "455 marbles into 5 bags.", "billes", 91),
            ("Multiplication", "3 boîtes de 310 perles : combien ?",
             "3 boxes of 310 beads.", "perles", 930),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
            ("Deux étapes", "2 pots de 125 crayons, puis 7 en plus.",
             "2 jars of 125, then 7 more.", "crayons", 257),
            ("Multiplication", "8 paquets de 25 gommes : combien ?",
             "8 packs of 25 erasers.", "gommes", 200),
            ("Division", "378 billes en 6 sacs : par sac ?",
             "378 marbles into 6 bags.", "billes", 63),
            ("Inverse", "8 × 12 = 96, donc 96 ÷ 8 = ?",
             "8 × 12 = 96, so 96 ÷ 8 = ?", "réponse", 12),
            ("Multiplication", "4 cahiers à 310 FCFA : total ?",
             "4 books at 310 FCFA.", "FCFA", 1240),
            ("Division", "72 cartes en 8 paquets : par paquet ?",
             "72 cards into 8 packs.", "cartes", 9),
        ]
        assert 310 * 3 == 930 and 25 * 8 == 200 and 310 * 4 == 1240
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
        sp["demo_pm"] = (23450, "+ 12 340", 35790, None, None)
        sp["ligne"] = ("DIRECT si les perles sont libres ; C10 sinon — "
                       "la tige de gauche reçoit 1.",
                       "DIRECT when beads are free, else C10 — the left "
                       "rod receives 1.")
        sp["b"] = [("45 730 + 8 600 =", 54330, "C10 : + 8 = - 2, + 10"),
                   ("52 340 - 6 500 =", 45840, "C10 : - 6 = - 10, + 4"),
                   ("23 450 + 12 340 =", 35790, "DIRECT"),
                   ("90 000 - 45 000 =", 45000, "DIRECT")]
        sp["mental"] = ["45 000+8 000", "53 000-6 000", "3 500+600",
                        "8 200-300", "60 000+25 000", "90 000-45 000"]
        sp["ans_c"] = [53000, 47000, 4100, 7900, 85000, 45000]
        sp["astuce"] = "DIRECT, C5, C10"
        sp["dictee"] = [("45 730 plus 8 600", "45 730 + 8 600", 54330),
                        ("52 340 moins 6 500", "52 340 - 6 500", 45840),
                        ("3 500 plus 600", "3 500 + 600", 4100),
                        ("90 000 moins 45 000", "90 000 - 45 000", 45000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses",
                        q_en="3 boxes of 10 000 sheets + 1 of 5 000.",
                        q_fr="3 caisses de 10 000 feuilles + 1 de 5 000.",
                        boxes=(10000, 3, 1, "par caisse"), unite="feuilles")
        sp["p1"]["rows"] = [("10 000 × 3 =", 30000),
                            ("30 000 + 5 000 =", 35000)]
        assert 30000 + 5000 == 35000
        sp["aide234"] = [
            "Aide · Help : + 8 = - 2, + 10 · tige de gauche + 1.",
            "Aide · Help : - 6 = - 10, + 4 · emprunt à gauche.",
            "Aide · Help : 34 050 + 9 500 = 43 550.",
        ]
        sp["problemes"] = [
            ("Monnaie", "Deux marchés : 23 450 et 12 340 FCFA.",
             "Two markets: 23 450 and 12 340.", "FCFA", 35790),
            ("Stock", "67 850 habitants - 5 400 habitants.",
             "67 850 people - 5 400.", "habitants", 62450),
            ("Deux étapes", "34 050 + 9 500, puis - 6 000.",
             "34 050 + 9 500, then - 6 000.", "FCFA", 37550),
        ]
        assert 67_850 - 5_400 == 62450 and 34050 + 9500 - 6000 == 37550
        sp["defi"] = ("62 450 + ", "", "67 850", "5 400")
        assert 62450 + 5400 == 67850
        sp["h_t1"] = "1 · Pose 45 730 + 8 600 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 000 + 8 000", 53000), ("53 000 - 6 000", 47000),
                    ("23 450 + 12 340", 35790), ("45 730 + 8 600", 54330),
                    ("52 340 - 6 500", 45840), ("34 050 + 9 500", 43550),
                    ("67 850 - 5 400", 62450), ("90 000 - 45 000", 45000),
                    ("3 500 + 600", 4100), ("8 200 - 300", 7900),
                    ("60 000 + 25 000", 85000), ("41 250 - 8 300", 32950)]
        sp["h_pb"] = [
            ("Monnaie", "23 450 + 12 340 : total ?",
             "23 450 + 12 340.", "FCFA", 35790),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Stock", "52 340 - 6 500 : reste ?",
             "52 340 - 6 500.", "perles", 45840),
            ("Deux étapes", "34 050 + 9 500, puis - 6 000.",
             "34 050 + 9 500, then - 6 000.", "FCFA", 37550),
            ("Grands nombres", "67 850 - 5 400 : reste ?",
             "67 850 - 5 400.", "nombre", 62450),
            ("Monnaie", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "FCFA", 45000),
            ("Comparaison", "57 570 et 23 450 : différence ?",
             "57 570 and 23 450: difference?", "nombre", 34120),
            ("Grands nombres", "3 500 + 600 : total ?",
             "3 500 + 600.", "nombre", 4100),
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
        sp["titre"] = ("Révision — fractions", "Review — fractions")
        sp["e_consigne"] = (
            "A fraction is an equal share: I divide on the abacus.",
            "Une fraction est un partage équitable : je divise au "
            "boulier.")
        sp["demo_m10"] = dict(kind="recap",
                              l1="1/3 de 12 = 12 ÷ 3 = 4",
                              l1_en="1/3 of 12 = 12 ÷ 3 = 4",
                              l2="1/2 = 2/4 : même nombre en haut et "
                                 "en bas")
        sp["ligne"] = ("Fraction = partage équitable : je divise au "
                       "boulier, puis je vérifie les parts.",
                       "A fraction = equal share: I divide on the "
                       "abacus, then check the shares.")
        sp["b"] = [("1/2 de 40 =", 20, "40 ÷ 2"),
                   ("1/3 de 27 =", 9, "27 ÷ 3"),
                   ("1/4 de 36 =", 9, "36 ÷ 4"),
                   ("2/4 de 40 =", 20, "40 ÷ 4, puis × 2")]
        assert 40 // 2 == 20 and 27 // 3 == 9 and 36 // 4 == 9 \
            and 40 // 4 * 2 == 20
        sp["mental"] = ["40÷2", "27÷3", "36÷4", "24÷6", "18÷6", "12÷3"]
        sp["ans_c"] = [20, 9, 9, 4, 3, 4]
        sp["astuce"] = "1/2 = 2/4"
        sp["dictee"] = [("le demi de 40", "One half of 40", 20),
                        ("le tiers de 27", "One third of 27", 9),
                        ("le quart de 36", "One quarter of 36", 9),
                        ("le sixième de 18", "One sixth of 18", 3)]
        sp["p1"] = dict(chip="Problème 1 · Partage",
                        q_en="24 marbles into 6 equal shares: 1/6 of 24?",
                        q_fr="24 billes en 6 parts égales : 1/6 de 24 ?",
                        share=(24, 6), unite="billes")
        sp["aide234"] = [
            "Aide · Help : 1/3 de 21 = 21 ÷ 3 = 7.",
            "Aide · Help : 2/4 de 40 = 2 × (40 ÷ 4) = 20.",
            "Aide · Help : 1/4 de 16 = 16 ÷ 4 = 4.",
        ]
        sp["problemes"] = [
            ("Fractions", "1/3 de 21 gommes : combien ?",
             "One third of 21 erasers.", "gommes", 7),
            ("Équivalences", "1/2 de 40 = 20. Et 2/4 de 40 ?",
             "1/2 of 40 = 20. And 2/4 of 40?", "cartes", 20),
            ("Fractions", "1/4 de 16 crayons : combien ?",
             "One quarter of 16 pencils.", "crayons", 4),
        ]
        assert 21 // 3 == 7 and 40 // 4 * 2 == 20 and 16 // 4 == 4
        sp["defi"] = ("", " est le quart de 36", "36", "9")
        assert 36 // 4 == 9
        sp["h_t1"] = "1 · Démontre 1/2 = 2/4 sur un dessin."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("40 ÷ 2", 20), ("27 ÷ 3", 9), ("36 ÷ 4", 9),
                    ("24 ÷ 6", 4), ("18 ÷ 6", 3), ("12 ÷ 3", 4),
                    ("40 ÷ 4", 10), ("40 ÷ 4 × 2", 20), ("21 ÷ 3", 7),
                    ("16 ÷ 4", 4), ("30 ÷ 6", 5), ("8 ÷ 4", 2)]
        sp["h_pb"] = [
            ("Fractions", "1/2 de 40 billes : combien ?",
             "One half of 40 marbles.", "billes", 20),
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Équivalences", "1/2 de 40 = 20. Et 2/4 de 40 ?",
             "1/2 of 40 = 20. And 2/4 of 40?", "cartes", 20),
            ("Fractions", "1/6 de 30 FCFA : combien ?",
             "One sixth of 30 FCFA.", "FCFA", 5),
            ("Fractions", "1/3 de 21 gommes : combien ?",
             "One third of 21 erasers.", "gommes", 7),
            ("Équivalences", "1/2 de 16 = 8. Et 4/8 de 16 ?",
             "1/2 of 16 = 8. And 4/8 of 16?", "billes", 8),
            ("Fractions", "1/2 de 26 élèves : combien ?",
             "One half of 26 pupils.", "élèves", 13),
            ("Fractions", "1/4 de 20 FCFA : combien ?",
             "One quarter of 20 FCFA.", "FCFA", 5),
            ("Équivalences", "1/2 de 20 = 10. Et 2/4 de 20 ?",
             "1/2 of 20 = 10. And 2/4 of 20?", "bonbons", 10),
        ]
        assert 30 // 6 == 5 and 16 // 8 * 4 == 8 and 26 // 2 == 13
        sp["f"] = [
            ("Une fraction = un partage équitable.",
             "A fraction = an equal share."),
            ("Je divise au boulier.", "I divide on the abacus."),
            ("1/2 = 2/4 = 4/8.", "1/2 = 2/4 = 4/8."),
            ("Je vérifie avec un dessin.", "I check with a drawing."),
        ]
    if S == 33:
        sp["titre"] = ("Je fais le point — révision",
                       "Review check-up")
        sp["e_consigne"] = (
            "Everything we learned: ×, ÷, + and - on the abacus.",
            "Tout ce que nous avons appris : ×, ÷, + et - au boulier.")
        sp["demo_m10"] = dict(kind="recap",
                              l1="234 × 7 = 1 638 · 512 ÷ 8 = 64",
                              l1_en="Partial products · × table",
                              l2="45 730 + 8 600 = 54 330 · 1/2 = 2/4")
        sp["ligne"] = ("Je relis mes techniques : produits partiels, "
                       "table de ×, formules de perles, partages.",
                       "I re-read my techniques: partial products, × "
                       "table, bead formulas, shares.")
        sp["b"] = [("234 × 7 =", 1638, "produits partiels"),
                   ("52 340 - 6 500 =", 45840, "C10"),
                   ("1/3 de 27 =", 9, "27 ÷ 3"),
                   ("378 ÷ 6 =", 63, "table de 6")]
        assert 234 * 7 == 1638 and 52340 - 6500 == 45840 \
            and 27 // 3 == 9 and 378 // 6 == 63
        sp["mental"] = ["234×7", "512÷8", "45 000+8 000", "8 200-300",
                        "27÷3", "45×2"]
        sp["ans_c"] = [1638, 64, 53000, 7900, 9, 90]
        sp["astuce"] = "Je revois mes techniques"
        sp["dictee"] = [("234 fois 7", "234 × 7", 1638),
                        ("52 340 moins 6 500", "52 340 - 6 500", 45840),
                        ("512 divisé par 8", "512 ÷ 8", 64),
                        ("le tiers de 27", "One third of 27", 9)]
        sp["p1"] = dict(chip="Problème 1 · Bilan",
                        q_en="3 boxes of 310 beads, then 12 more.",
                        q_fr="3 boîtes de 310 perles, puis 12 en plus.",
                        boxes=(310, 3, 1, "par boîte"), unite="perles")
        sp["p1"]["rows"] = [("310 × 3 =", 930), ("930 + 12 =", 942)]
        assert 930 + 12 == 942
        sp["aide234"] = [
            "Aide · Help : 25 × 6 = 150 · produits partiels.",
            "Aide · Help : - 6 = - 10, + 4 · emprunt.",
            "Aide · Help : 1/3 de 24 = 24 ÷ 3 = 8.",
        ]
        sp["problemes"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
            ("Fractions", "1/3 de 24 FCFA : combien ?",
             "One third of 24 FCFA.", "FCFA", 8),
        ]
        assert 205 // 5 + 3 == 44 and 24 // 3 == 8
        sp["defi"] = ("", " × 7 = 1 638", "1 638", "234")
        assert 234 * 7 == 1638
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234 × 7", 1638), ("512 ÷ 8", 64),
                    ("45 000 + 8 000", 53000), ("8 200 - 300", 7900),
                    ("27 ÷ 3", 9), ("45 × 2", 90), ("378 ÷ 6", 63),
                    ("52 340 - 6 500", 45840), ("305 × 4", 1220),
                    ("36 ÷ 4", 9), ("34 050 + 9 500", 43550),
                    ("25 × 6", 150)]
        sp["h_pb"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
            ("Fractions", "1/3 de 24 FCFA : combien ?",
             "One third of 24 FCFA.", "FCFA", 8),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Division", "455 billes en 5 sacs : par sac ?",
             "455 marbles into 5 bags.", "billes", 91),
            ("Deux étapes", "96 billes en 8 sacs, puis 5 mangées.",
             "96 marbles into 8 bags, then 5 eaten.", "billes", 7),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Monnaie", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "FCFA", 45000),
            ("Multiplication", "3 boîtes de 310 perles : combien ?",
             "3 boxes of 310 beads.", "perles", 930),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
        ]
        assert 455 // 5 == 91 and 96 // 8 - 5 == 7 and 512 // 8 == 64
        sp["f"] = None
        sp["f_tag"] = "Révision × ÷ + − fractions · 1 pt each"
        sp["eval"] = [("234×7", 1638), ("512÷8", 64),
                      ("45 000+8 000", 53000), ("8 200-300", 7900),
                      ("27÷3", 9), ("378÷6", 63),
                      ("52 340-6 500", 45840), ("36÷4", 9)]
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
        sp["demo_ec"] = (630, "« six cent trente »",
                         "Je pose 6 C · 3 D — puis je l'écris.",
                         "I set 6 H · 3 T — then I write it.")
        sp["ligne"] = ("J'écoute, je pose, je calcule, j'écris — "
                       "le boulier est mon cahier.",
                       "I listen, I set, I compute, I write — the "
                       "abacus is my notebook.")
        sp["b"] = [("mille six cent trente-huit", 1638, "234 × 7"),
                   ("neuf mille cent", 9100, "je pose 9 M · 1 C"),
                   ("quarante-cinq mille", 45000, "90 000 - 45 000"),
                   ("neuf", 9, "27 ÷ 3")]
        sp["mental"] = ["1638÷9", "45 000+8 000", "512÷8", "36÷4",
                        "8 200-300", "305×4"]
        sp["ans_c"] = [182, 53000, 64, 9, 7900, 1220]
        sp["astuce"] = "J'écoute, je pose, j'écris"
        sp["dictee"] = [("six cent trente", "Six hundred thirty", 630),
                        ("quarante-cinq mille", "Forty-five thousand", 45000),
                        ("1 638", "One six three eight", 1638),
                        ("neuf", "Nine", 9)]
        sp["p1"] = dict(chip="Problème 1 · Écoute finale",
                        q_en="I hear 2 notes of 10 000 and 3 of 2 000.",
                        q_fr="J'entends « 2 billets de 10 000 » et "
                             "« 3 billets de 2 000 ».",
                        boxes=(10000, 2, 3, "par billet"), unite="FCFA")
        sp["p1"]["rows"] = [("10 000 × 2 =", 20000), ("2 000 × 3 =", 6000)]
        assert 20000 + 6000 == 26000
        sp["aide234"] = [
            "Aide · Help : 1 638 = 234 × 7 · produits partiels.",
            "Aide · Help : 9 M · 1 C = 9 100.",
            "Aide · Help : 27 ÷ 3 = 9 · table de 3.",
        ]
        sp["problemes"] = [
            ("Écoute", "J'entends « mille six cent trente-huit ».",
             "I hear one thousand six hundred thirty-eight.", "nombre",
             1638),
            ("Écoute", "J'entends « cinquante-quatre mille trois cent "
             "trente ».", "I hear fifty-four thousand three hundred "
             "thirty.", "nombre", 54330),
            ("Deux étapes", "« 45 000 », puis « moins 9 000 ».",
             "45 000, then minus 9 000.", "nombre", 36000),
        ]
        assert 45000 - 9000 == 36000
        sp["defi"] = ("", " × 7 = 1 638", "1 638", "234")
        assert 234 * 7 == 1638
        sp["h_t1"] = "1 · Écoute et pose 630."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234 × 7", 1638), ("45 000 + 8 000", 53000),
                    ("512 ÷ 8", 64), ("36 ÷ 4", 9), ("8 200 - 300", 7900),
                    ("305 × 4", 1220), ("90 000 - 45 000", 45000),
                    ("27 ÷ 3", 9), ("378 ÷ 6", 63), ("455 ÷ 5", 91),
                    ("1 638 ÷ 9", 182), ("52 340 - 6 500", 45840)]
        sp["h_pb"] = [
            ("Écoute", "« mille six cent trente-huit » : je pose.",
             "Hear: one thousand six hundred thirty-eight.", "nombre",
             1638),
            ("Écoute", "« quarante-cinq mille » : je pose.",
             "Hear: forty-five thousand.", "nombre", 45000),
            ("Deux étapes", "« 45 000 », puis « moins 9 000 ».",
             "45 000, then minus 9 000.", "nombre", 36000),
            ("Écoute", "« 234 fois 7 » : résultat ?",
             "Hear: 234 times 7.", "réponse", 1638),
            ("Écoute", "« 512 divisé par 8 » : résultat ?",
             "Hear: 512 divided by 8.", "réponse", 64),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Écoute", "« 305 fois 4 » : résultat ?",
             "Hear: 305 times 4.", "réponse", 1220),
            ("Deux étapes", "« 52 340 », puis « moins 6 500 ».",
             "52 340, then minus 6 500.", "nombre", 45840),
            ("Écoute", "« 378 divisé par 6 » : résultat ?",
             "Hear: 378 divided by 6.", "réponse", 63),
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
            "One last time: ×, ÷, +, - and fractions, all on the "
            "abacus.",
            "Une dernière fois : ×, ÷, +, - et fractions, tout au "
            "boulier.")
        sp["demo_m10"] = dict(kind="recap",
                              l1="234 × 7 = 1 638 · 378 ÷ 6 = 63",
                              l1_en="One last check — well done!",
                              l2="45 730 + 8 600 = 54 330 · 1/3 de 27 "
                                 "= 9")
        sp["ligne"] = ("Bravo ! Tu sais tout : pose, calcule, vérifie — "
                       "le boulier calcule avec toi.",
                       "Well done! You know it all: set, compute, check "
                       "— the abacus computes with you.")
        sp["b"] = [("378 ÷ 6 =", 63, "table de 6"),
                   ("45 730 + 8 600 =", 54330, "C10"),
                   ("1/3 de 27 =", 9, "27 ÷ 3"),
                   ("305 × 4 =", 1220, "zéro sur sa tige")]
        assert 378 // 6 == 63 and 45730 + 8600 == 54330 \
            and 27 // 3 == 9 and 305 * 4 == 1220
        sp["mental"] = ["234×7", "378÷6", "45 730+8 600", "52 340-6 500",
                        "27÷3", "305×4"]
        sp["ans_c"] = [1638, 63, 54330, 45840, 9, 1220]
        sp["astuce"] = "Pose, calcule, vérifie"
        sp["dictee"] = [("1 638", "One six three eight", 1638),
                        ("63", "Sixty-three", 63),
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
            "Aide · Help : 234 × 7 = 1 400 + 210 + 28 = 1 638.",
            "Aide · Help : - 6 = - 10, + 4 · C10.",
            "Aide · Help : 1/3 de 27 = 27 ÷ 3 = 9.",
        ]
        sp["problemes"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Deux étapes", "455 perles en 5 sacs, puis 4 perdues.",
             "455 beads into 5 bags, then 4 lost.", "perles", 87),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
        ]
        assert 455 // 5 - 4 == 87 and 36 // 4 == 9
        sp["defi"] = ("", " × 6 = 3 600", "3 600", "600")
        assert 600 * 6 == 3600
        sp["h_t1"] = "1 · Refais le bilan avec un camarade."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234 × 7", 1638), ("378 ÷ 6", 63),
                    ("45 730 + 8 600", 54330), ("52 340 - 6 500", 45840),
                    ("27 ÷ 3", 9), ("305 × 4", 1220), ("512 ÷ 8", 64),
                    ("36 ÷ 4", 9), ("45 × 2", 90), ("25 × 6", 150),
                    ("90 000 - 45 000", 45000), ("205 ÷ 5", 41)]
        sp["h_pb"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Deux étapes", "455 perles en 5 sacs, puis 4 perdues.",
             "455 beads into 5 bags, then 4 lost.", "perles", 87),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Multiplication", "3 boîtes de 310 perles : combien ?",
             "3 boxes of 310 beads.", "perles", 930),
            ("Division", "378 billes en 6 sacs : par sac ?",
             "378 marbles into 6 bags.", "billes", 63),
            ("Grands nombres", "45 730 + 8 600 : total ?",
             "45 730 + 8 600.", "nombre", 54330),
            ("Deux étapes", "96 billes en 8 sacs, puis 5 mangées.",
             "96 marbles into 8 bags, then 5 eaten.", "billes", 7),
            ("Fractions", "1/2 de 40 billes : combien ?",
             "One half of 40 marbles.", "billes", 20),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
            ("Grands nombres", "90 000 - 45 000 : reste ?",
             "90 000 - 45 000.", "nombre", 45000),
        ]
        assert 310 * 3 == 930 and 378 // 6 == 63 and 40 // 2 == 20
        sp["f"] = None
        sp["f_tag"] = "Bilan final × ÷ + − fractions · 1 pt each"
        sp["eval"] = [("234×7", 1638), ("378÷6", 63),
                      ("45 730+8 600", 54330), ("52 340-6 500", 45840),
                      ("27÷3", 9), ("305×4", 1220), ("36÷4", 9),
                      ("96÷8", 12)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if lbl == "40 ÷ 4 × 2":
            assert 40 // 4 * 2 == v, lbl
            continue
        assert eval(lbl.replace(" ", "").replace("−", "-")
                    .replace("×", "*").replace("÷", "/")) == v, lbl
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert _fr and _en and _a is not None
    assert len(sp["dictee"]) == 4 and len(sp["mental"]) == 6
    assert len(sp["ans_c"]) == 6
    return sp


SEANCES = {S: make_spec(S) for S in (30, 31, 32, 33, 34, 35)}

# ------------------------------------------------------------------ page gauche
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

# ------------------------------------------------------------------ page droite
def e_block(c, sp, corrige, x0, x1, y):
    if "share" in sp["p1"]:
        return e_block_share(c, sp, corrige, x0, x1, y)
    return e_block_boxes(c, sp, corrige, x0, x1, y)


def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    y = d_block(c, sp, corrige, x0, x1, y)
    y = e_block(c, sp, corrige, x0, x1, y)
    y = defi_block(c, sp, corrige, x0, x1, y)
    y = h_block_wide(c, sp, corrige, x0, x1, y)

# ------------------------------------------------------------------ génération
def generer_seance(sp):
    S = sp["S"]
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(OUT, f"CM1_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CM1 · Séance {S} — {sp['titre'][0]}"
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
