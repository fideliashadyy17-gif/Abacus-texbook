#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Modules M9 (S24–26 : problèmes multiplicatifs ×/÷, puis à 2
étapes) et M10 (S27–29 : fractions d'un tout d≤12, égalités de
fractions — LA fraction est un partage équitable UCMAS : 1/3 de 12 =
12 ÷ 3, warizan au boulier).
MÉTHODE : 1 Je lis · 2 Je schématise · 3 Je pose au boulier · 4
J'écris la phrase. Équivalences : je multiplie (ou divise) numérateur
ET dénominateur par le même nombre (1/2 = 2/4).
S26/S29 : Je fais le point + évaluation /8. Devoirs : 12 calculs +
10 problèmes. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm1_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    e_block as e_block_boxes, h_block as h_block_wide
from build_cm1_m3m4 import entete, c_block, f_block, d_block, defi_block, \
    e_block as e_block_share
from build_cm1_m7m8 import b_block_2x2
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 9 · Problèmes ×/÷" if S <= 26
                 else "Module 10 · Fractions")
    if S == 24:
        sp["titre"] = ("Problèmes multiplicatifs",
                       "Multiplicative problems")
        sp["d_consigne"] = (
            "I hear the calculation: I work it on the abacus, then write "
            "the answer.",
            "J'entends le calcul : je le fais au boulier, puis j'écris "
            "la réponse.")
        sp["e_consigne"] = (
            "I read, I sketch, I work on the abacus, I write the "
            "sentence.",
            "Je lis, je schématise, je pose au boulier, j'écris la "
            "phrase.")
        sp["demo_m9"] = ("3 pots de 125 crayons : combien ?",
                         "3 jars of 125 pencils.", 3, 125, "par pot",
                         "125 × 3 =", "375", "", "", 375,
                         "3 pots = 375 crayons")
        sp["ligne"] = ("Je lis, je schématise, je pose au boulier, "
                       "j'écris la phrase réponse.",
                       "I read, I sketch, I work on the abacus, I write "
                       "the sentence.")
        sp["b_rows"] = [
            ("6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "Multiplication", "bonbons", 150),
            ("45 élèves en 5 équipes : par équipe ?",
             "45 pupils into 5 teams.", "Division", "élèves", 9),
            ("3 boîtes de 125 crayons : combien ?",
             "3 boxes of 125 pencils.", "Multiplication", "crayons", 375),
            ("72 cartes en 8 paquets : par paquet ?",
             "72 cards into 8 packs.", "Division", "cartes", 9),
        ]
        assert 25 * 6 == 150 and 45 // 5 == 9 and 125 * 3 == 375 \
            and 72 // 8 == 9
        sp["mental"] = ["25×6", "125×3", "45÷5", "72÷8", "45×2", "90÷3"]
        sp["ans_c"] = [150, 375, 9, 9, 90, 30]
        sp["astuce"] = "Je lis, je schématise, je pose"
        sp["dictee"] = [("125 fois 3", "125 × 3", 375),
                        ("25 fois 6", "25 × 6", 150),
                        ("45 divisé par 5", "45 ÷ 5", 9),
                        ("72 divisé par 8", "72 ÷ 8", 9)]
        sp["p1"] = dict(chip="Problème 1 · Bonbons",
                        q_en="6 packs of 25 sweets. For 6? for 4?",
                        q_fr="6 paquets de 25 bonbons. Pour 6 ? pour 4 ?",
                        boxes=(25, 6, 4, "par paquet"), unite="bonbons")
        sp["p1"]["rows"] = [("25 × 6 =", 150), ("25 × 4 =", 100)]
        assert 25 * 6 == 150 and 25 * 4 == 100
        sp["aide234"] = [
            "Aide · Help : 25 × 7 = 175 · pose au boulier, ajoute.",
            "Aide · Help : la table de 9 donne 7 pour 63.",
            "Aide · Help : 125 × 2 = 250 ; + 10 = 260.",
        ]
        sp["problemes"] = [
            ("Monnaie", "7 paquets de 25 gommes : combien ?",
             "7 packs of 25 erasers.", "gommes", 175),
            ("École", "63 élèves en 9 équipes : par équipe ?",
             "63 pupils into 9 teams.", "élèves", 7),
            ("Deux étapes", "2 boîtes de 125 crayons, puis 10 en plus.",
             "2 boxes of 125, then 10 more.", "crayons", 260),
        ]
        assert 25 * 7 == 175 and 63 // 9 == 7 and 125 * 2 + 10 == 260
        sp["defi"] = ("", " × 125", "375", "3")
        assert 3 * 125 == 375
        sp["h_t1"] = "1 · Refais le problème modèle."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("25 × 6", 150), ("125 × 3", 375), ("45 ÷ 5", 9),
                    ("72 ÷ 8", 9), ("25 × 4", 100), ("45 × 2", 90),
                    ("90 ÷ 3", 30), ("63 ÷ 9", 7), ("310 × 4", 1240),
                    ("96 ÷ 8", 12), ("25 × 7", 175), ("81 ÷ 9", 9)]
        sp["h_pb"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Division", "45 élèves en 5 équipes : par équipe ?",
             "45 pupils into 5 teams.", "élèves", 9),
            ("Multiplication", "3 boîtes de 125 crayons : combien ?",
             "3 boxes of 125 pencils.", "crayons", 375),
            ("Division", "72 cartes en 8 paquets : par paquet ?",
             "72 cards into 8 packs.", "cartes", 9),
            ("Monnaie", "4 cahiers à 310 FCFA : total ?",
             "4 books at 310 FCFA.", "FCFA", 1240),
            ("Division", "96 billes en 8 sacs : par sac ?",
             "96 marbles into 8 bags.", "billes", 12),
            ("Deux étapes", "2 boîtes de 125 crayons, puis 10 en plus.",
             "2 boxes of 125, then 10 more.", "crayons", 260),
            ("Multiplication", "7 paquets de 25 gommes : combien ?",
             "7 packs of 25 erasers.", "gommes", 175),
            ("Division", "63 élèves en 9 équipes : par équipe ?",
             "63 pupils into 9 teams.", "élèves", 7),
            ("Inverse", "9 × 12 = 108, donc 108 ÷ 9 = ?",
             "9 × 12 = 108, so 108 ÷ 9 = ?", "réponse", 12),
        ]
        assert 310 * 4 == 1240 and 96 // 8 == 12 and 9 * 12 == 108
        sp["f"] = [
            ("Je lis le problème deux fois.",
             "I read the problem twice."),
            ("Je schématise avec des boîtes.",
             "I sketch with boxes."),
            ("Je pose au boulier.", "I work on the abacus."),
            ("J'écris la phrase réponse.", "I write the sentence."),
        ]
    if S == 25:
        sp["titre"] = ("Problèmes à 2 étapes", "Two-step problems")
        sp["d_consigne"] = (
            "I hear the calculation: I work it on the abacus, then write "
            "the answer.",
            "J'entends le calcul : je le fais au boulier, puis j'écris "
            "la réponse.")
        sp["e_consigne"] = (
            "One step at a time: first × or ÷, then + or -.",
            "Une étape à la fois : d'abord × ou ÷, puis + ou -.")
        sp["demo_m9"] = ("4 boîtes de 310 perles, puis 12 en plus.",
                         "4 boxes of 310 beads, then 12 more.", 4, 310,
                         "par boîte", "310 × 4 =", 1240,
                         "+ 12 =", 1252, 1252, "Total = 1 252 perles")
        sp["ligne"] = ("Étape 1 : je multiplie ou je partage. Étape 2 : "
                       "j'ajoute ou je retire.",
                       "Step 1: multiply or share. Step 2: add or take "
                       "away.")
        sp["b_rows"] = [
            ("96 billes en 8 sacs, puis 5 mangées.",
             "96 marbles into 8 bags, then 5 eaten.", "Deux étapes",
             "billes", 7),
            ("205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "Deux étapes",
             "cartes", 44),
            ("455 perles en 5 sacs, puis 4 perdues.",
             "455 beads into 5 bags, then 4 lost.", "Deux étapes",
             "perles", 87),
            ("2 pots de 125 crayons, puis 7 en plus.",
             "2 jars of 125, then 7 more.", "Deux étapes", "crayons", 257),
        ]
        assert 96 // 8 - 5 == 7 and 205 // 5 + 3 == 44 \
            and 455 // 5 - 4 == 87 and 125 * 2 + 7 == 257
        sp["mental"] = ["310×4", "96÷8", "1 240+12", "205÷5", "455÷5",
                        "125×2"]
        sp["ans_c"] = [1240, 12, 1252, 41, 91, 250]
        sp["astuce"] = "Une étape à la fois"
        sp["dictee"] = [("310 fois 4", "310 × 4", 1240),
                        ("96 divisé par 8", "96 ÷ 8", 12),
                        ("205 divisé par 5", "205 ÷ 5", 41),
                        ("125 fois 2", "125 × 2", 250)]
        sp["p1"] = dict(chip="Problème 1 · Perles",
                        q_en="4 boxes of 310 beads, then 12 more. Total?",
                        q_fr="4 boîtes de 310 perles, puis 12 en plus. "
                             "Total ?",
                        boxes=(310, 4, 1, "par boîte"), unite="perles")
        sp["p1"]["rows"] = [("310 × 4 =", 1240), ("1 240 + 12 =", 1252)]
        assert 310 * 4 == 1240 and 1240 + 12 == 1252
        sp["aide234"] = [
            "Aide · Help : 25 × 6 = 150 ; - 8 = 142.",
            "Aide · Help : 512 ÷ 8 = 64 ; - 9 = 55.",
            "Aide · Help : 310 × 5 = 1 550 ; - 200 = 1 350.",
        ]
        sp["problemes"] = [
            ("Deux étapes", "6 paquets de 25 gommes, puis 8 mangées.",
             "6 packs of 25, then 8 eaten.", "gommes", 142),
            ("Deux étapes", "512 cartes en 8 paquets, puis 9 perdues.",
             "512 cards into 8 packs, then 9 lost.", "cartes", 55),
            ("Monnaie", "5 cahiers à 310 FCFA, puis 200 FCFA rendus.",
             "5 books at 310, then 200 given back.", "FCFA", 1350),
        ]
        assert 25 * 6 - 8 == 142 and 512 // 8 - 9 == 55 \
            and 310 * 5 - 200 == 1350
        sp["defi"] = ("", " × 4 + 12", "1 252", "310")
        assert 310 * 4 + 12 == 1252
        sp["h_t1"] = "1 · Refais le problème modèle à 2 étapes."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("310 × 4", 1240), ("96 ÷ 8", 12), ("1 240 + 12", 1252),
                    ("205 ÷ 5", 41), ("455 ÷ 5", 91), ("125 × 2", 250),
                    ("250 + 12", 262), ("512 ÷ 8", 64), ("64 - 9", 55),
                    ("25 × 6", 150), ("150 - 8", 142), ("63 ÷ 9", 7)]
        sp["h_pb"] = [
            ("Deux étapes", "4 boîtes de 310 perles, puis 12 en plus.",
             "4 boxes of 310 beads, then 12 more.", "perles", 1252),
            ("Deux étapes", "96 billes en 8 sacs, puis 5 mangées.",
             "96 marbles into 8 bags, then 5 eaten.", "billes", 7),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
            ("Deux étapes", "455 perles en 5 sacs, puis 4 perdues.",
             "455 beads into 5 bags, then 4 lost.", "perles", 87),
            ("Deux étapes", "2 pots de 125 crayons, puis 7 en plus.",
             "2 jars of 125, then 7 more.", "crayons", 257),
            ("Deux étapes", "6 paquets de 25 gommes, puis 8 mangées.",
             "6 packs of 25, then 8 eaten.", "gommes", 142),
            ("Deux étapes", "512 cartes en 8 paquets, puis 9 perdues.",
             "512 cards into 8 packs, then 9 lost.", "cartes", 55),
            ("Monnaie", "5 cahiers à 310 FCFA, puis 200 FCFA rendus.",
             "5 books at 310, then 200 back.", "FCFA", 1350),
            ("Deux étapes", "72 cartes en 8 paquets, puis 4 données.",
             "72 cards into 8 packs, then 4 given.", "cartes", 5),
            ("Deux étapes", "45 élèves en 5 équipes, puis 3 arrivées.",
             "45 pupils into 5 teams, then 3 join.", "élèves", 12),
        ]
        assert 72 // 8 - 4 == 5 and 45 // 5 + 3 == 12
        sp["f"] = [
            ("Je fais une étape à la fois.",
             "I do one step at a time."),
            ("J'écris l'étape 1 au boulier.",
             "I write step 1 on the abacus."),
            ("Puis l'étape 2.", "Then step 2."),
            ("Je relis la question avant de répondre.",
             "I re-read the question before answering."),
        ]
    if S == 26:
        sp["titre"] = ("Le point — problèmes ×/÷",
                       "Review — ×/÷ problems")
        sp["d_consigne"] = (
            "I hear the calculation: I work it on the abacus, then write "
            "the answer.",
            "J'entends le calcul : je le fais au boulier, puis j'écris "
            "la réponse.")
        sp["e_consigne"] = (
            "I read, I sketch, I work on the abacus, I write the "
            "sentence.",
            "Je lis, je schématise, je pose au boulier, j'écris la "
            "phrase.")
        sp["demo_m9"] = ("2 sacs de 45 billes, puis 6 mangées.",
                         "2 bags of 45 marbles, then 6 eaten.", 2, 45,
                         "par sac", "45 × 2 =", 90,
                         "- 6 =", 84, 84, "Reste = 84 billes")
        sp["ligne"] = ("Une étape à la fois : × ou ÷ d'abord, puis + "
                       "ou -.",
                       "One step at a time: × or ÷ first, then + or -.")
        sp["b_rows"] = [
            ("6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "Multiplication", "bonbons", 150),
            ("45 élèves en 5 équipes : par équipe ?",
             "45 pupils into 5 teams.", "Division", "élèves", 9),
            ("3 boîtes de 125 crayons : combien ?",
             "3 boxes of 125 pencils.", "Multiplication", "crayons", 375),
            ("512 cartes en 8 paquets, puis 9 perdues.",
             "512 cards into 8 packs, then 9 lost.", "Deux étapes",
             "cartes", 55),
        ]
        assert 25 * 6 == 150 and 45 // 5 == 9 and 125 * 3 == 375 \
            and 512 // 8 - 9 == 55
        sp["mental"] = ["25×6", "310×4", "96÷8", "45÷5", "125×3", "72÷8"]
        sp["ans_c"] = [150, 1240, 12, 9, 375, 9]
        sp["astuce"] = "Je schématise d'abord"
        sp["dictee"] = [("25 fois 6", "25 × 6", 150),
                        ("310 fois 4", "310 × 4", 1240),
                        ("96 divisé par 8", "96 ÷ 8", 12),
                        ("455 divisé par 5", "455 ÷ 5", 91)]
        sp["p1"] = dict(chip="Problème 1 · Billes",
                        q_en="3 bags of 45 marbles, then 6 eaten. Left?",
                        q_fr="3 sacs de 45 billes, puis 6 mangées. "
                             "Reste ?",
                        boxes=(45, 3, 1, "par sac"), unite="billes")
        sp["p1"]["rows"] = [("45 × 3 =", 135), ("135 - 6 =", 129)]
        assert 45 * 3 == 135 and 135 - 6 == 129
        sp["aide234"] = [
            "Aide · Help : 25 × 8 = 200 · pose au boulier.",
            "Aide · Help : la table de 6 donne 63 pour 378.",
            "Aide · Help : 205 ÷ 5 = 41 ; + 3 = 44.",
        ]
        sp["problemes"] = [
            ("Multiplication", "8 paquets de 25 bonbons : combien ?",
             "8 packs of 25 sweets.", "bonbons", 200),
            ("Division", "378 billes en 6 sacs : par sac ?",
             "378 marbles into 6 bags.", "billes", 63),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
        ]
        assert 25 * 8 == 200 and 378 // 6 == 63
        sp["defi"] = ("", " × 25", "150", "6")
        assert 6 * 25 == 150
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("25 × 6", 150), ("45 × 2", 90), ("90 - 6", 84),
                    ("125 × 3", 375), ("45 ÷ 5", 9), ("72 ÷ 8", 9),
                    ("310 × 4", 1240), ("96 ÷ 8", 12), ("512 ÷ 8", 64),
                    ("205 ÷ 5", 41), ("378 ÷ 6", 63), ("45 × 3", 135)]
        sp["h_pb"] = [
            ("Multiplication", "6 paquets de 25 bonbons : combien ?",
             "6 packs of 25 sweets.", "bonbons", 150),
            ("Division", "45 élèves en 5 équipes : par équipe ?",
             "45 pupils into 5 teams.", "élèves", 9),
            ("Deux étapes", "96 billes en 8 sacs, puis 5 mangées.",
             "96 marbles into 8 bags, then 5 eaten.", "billes", 7),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
            ("Multiplication", "3 boîtes de 125 crayons : combien ?",
             "3 boxes of 125 pencils.", "crayons", 375),
            ("Division", "378 billes en 6 sacs : par sac ?",
             "378 marbles into 6 bags.", "billes", 63),
            ("Deux étapes", "455 perles en 5 sacs, puis 4 perdues.",
             "455 beads into 5 bags, then 4 lost.", "perles", 87),
            ("Multiplication", "8 paquets de 25 bonbons : combien ?",
             "8 packs of 25 sweets.", "bonbons", 200),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
            ("Deux étapes", "2 pots de 125 crayons, puis 7 en plus.",
             "2 jars of 125, then 7 more.", "crayons", 257),
        ]
        assert 378 // 6 == 63 and 512 // 8 == 64 and 125 * 2 + 7 == 257
        sp["f"] = None
        sp["f_tag"] = "Problèmes ×/÷ · 1 pt each"
        sp["eval"] = [("25×6", 150), ("45÷5", 9), ("125×3", 375),
                      ("72÷8", 9), ("310×4", 1240), ("96÷8", 12),
                      ("205÷5", 41), ("378÷6", 63)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    if S == 27:
        sp["titre"] = ("Les fractions : parts égales",
                       "Fractions: equal shares")
        sp["d_consigne"] = (
            "I hear the fraction: I divide on the abacus, then write "
            "the share.",
            "J'entends la fraction : je fais la division au boulier, "
            "puis j'écris la part.")
        sp["e_consigne"] = (
            "A fraction is an equal share: I divide on the abacus.",
            "Une fraction est un partage équitable : je divise au "
            "boulier.")
        sp["demo_m10"] = dict(kind="parts", total=12, groups=3,
                              cap="12 billes en 3 parts égales",
                              cap_en="12 marbles into 3 equal shares",
                              eq="1/3 de 12 = 12 ÷ 3 = 4",
                              ligne=("Je divise au boulier : la table de "
                                     "3 donne 4. Chaque part = 4.",
                                     "I divide on the abacus: the 3-table "
                                     "gives 4. Each share = 4."))
        sp["ligne"] = ("Une fraction est un partage équitable : 1/3 de "
                       "12 = 12 ÷ 3.",
                       "A fraction is an equal share: 1/3 of 12 = 12 ÷ 3.")
        sp["b"] = [("1/2 de 10 =", 5, "10 ÷ 2"),
                   ("1/3 de 9 =", 3, "9 ÷ 3"),
                   ("1/4 de 12 =", 3, "12 ÷ 4"),
                   ("1/6 de 18 =", 3, "18 ÷ 6")]
        for lbl, v, hint in sp["b"]:
            num, den = lbl.split(" de ")[0].split("/")
            tot = int(lbl.split("de ")[1].split(" =")[0])
            assert int(num) == 1 and tot // int(den) == v, lbl
        sp["mental"] = ["12÷3", "10÷2", "9÷3", "12÷4", "18÷6", "20÷4"]
        sp["ans_c"] = [4, 5, 3, 3, 3, 5]
        sp["astuce"] = "1/3 de 12 = 12 ÷ 3"
        sp["dictee"] = [("le demi de 10", "One half of 10", 5),
                        ("le tiers de 9", "One third of 9", 3),
                        ("le quart de 12", "One quarter of 12", 3),
                        ("le sixième de 18", "One sixth of 18", 3)]
        sp["p1"] = dict(chip="Problème 1 · Partage",
                        q_en="12 marbles into 3 equal shares: 1/3 of 12?",
                        q_fr="12 billes en 3 parts égales : 1/3 de 12 ?",
                        share=(12, 3), unite="billes")
        sp["aide234"] = [
            "Aide · Help : 1/2 de 20 = 20 ÷ 2 = 10.",
            "Aide · Help : 1/4 de 16 = 16 ÷ 4 = 4.",
            "Aide · Help : 1/3 de 24 = 24 ÷ 3 = 8.",
        ]
        sp["problemes"] = [
            ("Fractions", "1/2 de 20 bonbons : combien ?",
             "One half of 20 sweets.", "bonbons", 10),
            ("Fractions", "1/4 de 16 crayons : combien ?",
             "One quarter of 16 pencils.", "crayons", 4),
            ("Fractions", "1/3 de 24 FCFA : combien ?",
             "One third of 24 FCFA.", "FCFA", 8),
        ]
        assert 20 // 2 == 10 and 16 // 4 == 4 and 24 // 3 == 8
        sp["defi"] = ("", " est le quart de 12", "12", "3")
        assert 12 // 4 == 3
        sp["h_t1"] = "1 · Partage 12 billes en 3 parts égales."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("10 ÷ 2", 5), ("9 ÷ 3", 3), ("12 ÷ 4", 3),
                    ("18 ÷ 6", 3), ("20 ÷ 4", 5), ("16 ÷ 4", 4),
                    ("24 ÷ 3", 8), ("12 ÷ 3", 4), ("20 ÷ 2", 10),
                    ("24 ÷ 4", 6), ("15 ÷ 3", 5), ("8 ÷ 4", 2)]
        sp["h_pb"] = [
            ("Fractions", "1/2 de 20 bonbons : combien ?",
             "One half of 20 sweets.", "bonbons", 10),
            ("Fractions", "1/4 de 16 crayons : combien ?",
             "One quarter of 16 pencils.", "crayons", 4),
            ("Fractions", "1/3 de 24 FCFA : combien ?",
             "One third of 24 FCFA.", "FCFA", 8),
            ("Fractions", "1/6 de 18 billes : combien ?",
             "One sixth of 18 marbles.", "billes", 3),
            ("Fractions", "1/2 de 14 cartes : combien ?",
             "One half of 14 cards.", "cartes", 7),
            ("Fractions", "1/3 de 21 gommes : combien ?",
             "One third of 21 erasers.", "gommes", 7),
            ("Fractions", "1/4 de 20 FCFA : combien ?",
             "One quarter of 20 FCFA.", "FCFA", 5),
            ("Fractions", "1/2 de 26 élèves : combien ?",
             "One half of 26 pupils.", "élèves", 13),
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
        ]
        assert 14 // 2 == 7 and 21 // 3 == 7 and 26 // 2 == 13 \
            and 27 // 3 == 9 and 36 // 4 == 9
        sp["f"] = [
            ("Je partage en parts égales.",
             "I share into equal parts."),
            ("Je pose la division au boulier.",
             "I divide on the abacus."),
            ("Je vérifie : les parts sont égales.",
             "I check: the shares are equal."),
            ("1/3 de 12 = 12 ÷ 3.", "1/3 of 12 = 12 ÷ 3."),
        ]
    if S == 28:
        sp["titre"] = ("Égalités de fractions", "Equivalent fractions")
        sp["d_consigne"] = (
            "I hear the fraction: I divide on the abacus, then write "
            "the share.",
            "J'entends la fraction : je fais la division au boulier, "
            "puis j'écris la part.")
        sp["e_consigne"] = (
            "Same number on top and on bottom: 1/2 = 2/4.",
            "Le même nombre en haut et en bas : 1/2 = 2/4.")
        sp["demo_m10"] = dict(kind="bars",
                              eq="1/2 = 2/4",
                              ligne=("Je multiplie EN HAUT et EN BAS par "
                                     "le même nombre : × 2 donne 2/4.",
                                     "I multiply top AND bottom by the "
                                     "same number: × 2 gives 2/4."))
        sp["ligne"] = ("1/2 = 2/4 : je multiplie en haut et en bas par "
                       "le même nombre.",
                       "1/2 = 2/4: multiply top and bottom by the same "
                       "number.")
        sp["b"] = [("2/4 = 1/", 2, "÷ 2 en haut et en bas"),
                   ("3/6 = 1/", 2, "÷ 3 en haut et en bas"),
                   ("4/8 = 1/", 2, "÷ 4 en haut et en bas"),
                   ("2/6 = 1/", 3, "÷ 2 en haut et en bas")]
        for lbl, v, hint in sp["b"]:
            a, b = lbl.split(" = ")[0].split("/")
            assert int(b) % int(a) == 0 and int(b) // int(a) == v, lbl
        sp["mental"] = ["4÷2", "6÷3", "8÷4", "6÷2", "8÷2", "12÷6"]
        sp["ans_c"] = [2, 2, 2, 3, 4, 2]
        sp["astuce"] = "× 2 en haut, × 2 en bas"
        sp["dictee"] = [("la moitié de 8", "One half of 8", 4),
                        ("le tiers de 6", "One third of 6", 2),
                        ("le quart de 8", "One quarter of 8", 2),
                        ("le sixième de 12", "One sixth of 12", 2)]
        sp["p1"] = dict(chip="Problème 1 · Parts",
                        q_en="1/4 of 16 = 4. How much is 2/4? 3/4?",
                        q_fr="1/4 de 16 = 4. Combien vaut 2/4 ? 3/4 ?",
                        boxes=(4, 2, 3, "par part"), unite="billes")
        sp["p1"]["rows"] = [("4 × 2 =", 8), ("4 × 3 =", 12)]
        assert 4 * 2 == 8 and 4 * 3 == 12
        sp["aide234"] = [
            "Aide · Help : 2/4 de 20 = 2 × (20 ÷ 4) = 10.",
            "Aide · Help : 2/6 de 18 = 2 × (18 ÷ 6) = 6.",
            "Aide · Help : 1/4 de 24 = 24 ÷ 4 = 6.",
        ]
        sp["problemes"] = [
            ("Équivalences", "1/2 de 20 = 10. Et 2/4 de 20 ?",
             "1/2 of 20 = 10. And 2/4 of 20?", "bonbons", 10),
            ("Équivalences", "1/3 de 18 = 6. Et 2/6 de 18 ?",
             "1/3 of 18 = 6. And 2/6 of 18?", "gommes", 6),
            ("Fractions", "1/4 de 24 crayons : combien ?",
             "One quarter of 24 pencils.", "crayons", 6),
        ]
        assert 20 // 4 * 2 == 10 and 18 // 6 * 2 == 6 and 24 // 4 == 6
        sp["defi"] = ("2/4 = ", "/", "2", "1")
        assert 2 // 2 == 1
        sp["h_t1"] = "1 · Démontre 1/2 = 2/4 sur un dessin."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("4 ÷ 2", 2), ("6 ÷ 3", 2), ("8 ÷ 4", 2),
                    ("6 ÷ 2", 3), ("8 ÷ 2", 4), ("12 ÷ 6", 2),
                    ("16 ÷ 4", 4), ("4 × 2", 8), ("4 × 3", 12),
                    ("24 ÷ 4", 6), ("18 ÷ 6", 3), ("12 ÷ 4", 3)]
        sp["h_pb"] = [
            ("Équivalences", "1/2 de 20 = 10. Et 2/4 de 20 ?",
             "1/2 of 20 = 10. And 2/4 of 20?", "bonbons", 10),
            ("Équivalences", "1/3 de 18 = 6. Et 2/6 de 18 ?",
             "1/3 of 18 = 6. And 2/6 of 18?", "gommes", 6),
            ("Fractions", "1/4 de 24 crayons : combien ?",
             "One quarter of 24 pencils.", "crayons", 6),
            ("Fractions", "1/2 de 26 élèves : combien ?",
             "One half of 26 pupils.", "élèves", 13),
            ("Équivalences", "1/2 de 16 = 8. Et 4/8 de 16 ?",
             "1/2 of 16 = 8. And 4/8 of 16?", "billes", 8),
            ("Fractions", "1/6 de 30 FCFA : combien ?",
             "One sixth of 30 FCFA.", "FCFA", 5),
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Équivalences", "1/2 de 40 = 20. Et 2/4 de 40 ?",
             "1/2 of 40 = 20. And 2/4 of 40?", "cartes", 20),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Fractions", "1/2 de 14 cartes : combien ?",
             "One half of 14 cards.", "cartes", 7),
        ]
        assert 16 // 8 * 4 == 8 and 30 // 6 == 5 and 40 // 4 * 2 == 20
        sp["f"] = [
            ("Je multiplie en haut et en bas.",
             "I multiply top and bottom."),
            ("1/2 = 2/4 = 4/8.", "1/2 = 2/4 = 4/8."),
            ("Je simplifie par le même nombre.",
             "I divide top and bottom by the same number."),
            ("Je vérifie avec un dessin.", "I check with a drawing."),
        ]
    if S == 29:
        sp["titre"] = ("Le point — fractions", "Review — fractions")
        sp["d_consigne"] = (
            "I hear the fraction: I divide on the abacus, then write "
            "the share.",
            "J'entends la fraction : je fais la division au boulier, "
            "puis j'écris la part.")
        sp["e_consigne"] = (
            "A fraction is an equal share: I divide on the abacus.",
            "Une fraction est un partage équitable : je divise au "
            "boulier.")
        sp["demo_m10"] = dict(kind="recap",
                              l1="Fraction = partage équitable",
                              l1_en="A fraction is an equal share",
                              l2="1/3 de 12 = 12 ÷ 3 = 4 ; 1/2 = 2/4")
        sp["ligne"] = ("1/3 de 12 = 12 ÷ 3 ; 1/2 = 2/4 : même nombre en "
                       "haut et en bas.",
                       "1/3 of 12 = 12 ÷ 3; 1/2 = 2/4: same number on "
                       "top and bottom.")
        sp["b"] = [("1/2 de 16 =", 8, "16 ÷ 2"),
                   ("1/3 de 21 =", 7, "21 ÷ 3"),
                   ("1/4 de 20 =", 5, "20 ÷ 4"),
                   ("2/4 de 16 =", 8, "16 ÷ 4, puis × 2")]
        assert 16 // 2 == 8 and 21 // 3 == 7 and 20 // 4 == 5 \
            and 16 // 4 * 2 == 8
        sp["mental"] = ["16÷2", "21÷3", "20÷4", "24÷6", "27÷3", "36÷4"]
        sp["ans_c"] = [8, 7, 5, 4, 9, 9]
        sp["astuce"] = "1/2 = 2/4"
        sp["dictee"] = [("le demi de 16", "One half of 16", 8),
                        ("le tiers de 21", "One third of 21", 7),
                        ("le quart de 20", "One quarter of 20", 5),
                        ("le sixième de 24", "One sixth of 24", 4)]
        sp["p1"] = dict(chip="Problème 1 · Partage",
                        q_en="24 marbles into 6 equal shares: 1/6 of 24?",
                        q_fr="24 billes en 6 parts égales : 1/6 de 24 ?",
                        share=(24, 6), unite="billes")
        sp["aide234"] = [
            "Aide · Help : 1/3 de 27 = 27 ÷ 3 = 9.",
            "Aide · Help : 2/4 de 40 = 2 × (40 ÷ 4) = 20.",
            "Aide · Help : 1/4 de 36 = 36 ÷ 4 = 9.",
        ]
        sp["problemes"] = [
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Équivalences", "1/2 de 40 = 20. Et 2/4 de 40 ?",
             "1/2 of 40 = 20. And 2/4 of 40?", "cartes", 20),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
        ]
        assert 27 // 3 == 9 and 40 // 4 * 2 == 20 and 36 // 4 == 9
        sp["defi"] = ("", " est le tiers de 27", "27", "9")
        assert 27 // 3 == 9
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("16 ÷ 2", 8), ("21 ÷ 3", 7), ("20 ÷ 4", 5),
                    ("24 ÷ 6", 4), ("27 ÷ 3", 9), ("36 ÷ 4", 9),
                    ("40 ÷ 2", 20), ("18 ÷ 6", 3), ("30 ÷ 6", 5),
                    ("24 ÷ 3", 8), ("28 ÷ 4", 7), ("32 ÷ 4", 8)]
        sp["h_pb"] = [
            ("Fractions", "1/2 de 16 billes : combien ?",
             "One half of 16 marbles.", "billes", 8),
            ("Fractions", "1/3 de 21 gommes : combien ?",
             "One third of 21 erasers.", "gommes", 7),
            ("Fractions", "1/4 de 20 FCFA : combien ?",
             "One quarter of 20 FCFA.", "FCFA", 5),
            ("Fractions", "1/6 de 24 billes : combien ?",
             "One sixth of 24 marbles.", "billes", 4),
            ("Équivalences", "1/2 de 40 = 20. Et 2/4 de 40 ?",
             "1/2 of 40 = 20. And 2/4 of 40?", "cartes", 20),
            ("Fractions", "1/3 de 27 perles : combien ?",
             "One third of 27 beads.", "perles", 9),
            ("Fractions", "1/4 de 36 billes : combien ?",
             "One quarter of 36 marbles.", "billes", 9),
            ("Équivalences", "1/2 de 20 = 10. Et 2/4 de 20 ?",
             "1/2 of 20 = 10. And 2/4 of 20?", "bonbons", 10),
            ("Fractions", "1/2 de 26 élèves : combien ?",
             "One half of 26 pupils.", "élèves", 13),
            ("Équivalences", "1/2 de 16 = 8. Et 4/8 de 16 ?",
             "1/2 of 16 = 8. And 4/8 of 16?", "billes", 8),
        ]
        assert 24 // 6 == 4 and 20 // 4 * 2 == 10 and 16 // 8 * 4 == 8
        sp["f"] = None
        sp["f_tag"] = "Fractions · 1 pt each"
        sp["eval"] = [("16÷2", 8), ("21÷3", 7), ("20÷4", 5), ("24÷6", 4),
                      ("27÷3", 9), ("36÷4", 9), ("12÷3", 4), ("18÷6", 3)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        assert eval(lbl.replace(" ", "").replace("−", "-")
                    .replace("×", "*").replace("÷", "/")) == v, lbl
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert _fr and _en and _a is not None
    assert len(sp["dictee"]) == 4 and len(sp["mental"]) == 6
    assert len(sp["ans_c"]) == 6
    return sp


SEANCES = {S: make_spec(S) for S in (24, 25, 26, 27, 28, 29)}

# ------------------------------------------------------------------ bloc A M9
def a_block_m9(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    (prob_fr, prob_en, nbox, nb, cap, eq1, v1, eq2, v2, total,
     cap_sb) = sp["demo_m9"]
    y = consigne(c, x0, y,
                 "1 I read · 2 I sketch · 3 I pose · 4 I write.",
                 "1 Je lis · 2 Je schématise · 3 Je pose · 4 "
                 "J'écris.", largeur, taille=11)
    y -= 0.8 * mm
    ch1 = "Problème modèle · Model problem"
    cw1 = tw(ch1, "Nunito-Bold", 8.5) + 5 * mm
    rrect(c, x0, y - 6.6 * mm, cw1, 5 * mm, 2.5 * mm, fill=ACC_P)
    text(c, x0 + cw1 / 2, y - 5.1 * mm, ch1, "Nunito-Bold", 8.5, OAK_DARK,
         align="c")
    qx = x0 + cw1 + 3 * mm
    text(c, qx, y - 2.4 * mm, prob_en, "Nunito", 9, INK_SOFT)
    text(c, qx, y - 6.4 * mm, prob_fr, "Nunito-Bold", 9.5, INK)
    assert qx + tw(prob_en, "Nunito", 9) <= x1, "démo EN trop large"
    assert qx + tw(prob_fr, "Nunito-Bold", 9.5) <= x1, "démo FR trop large"
    y -= 8.6 * mm
    # schéma : nbox boîtes + soroban du résultat à droite
    zone_sb = 48 * mm
    sch_w = largeur - zone_sb - 6 * mm
    nbox_w = min(nbox, 4)
    gap = 5 * mm
    pw = (sch_w - (nbox_w - 1) * gap) / nbox_w
    ph = 8.4 * mm
    y_p = y - ph
    for i in range(nbox_w):
        px = x0 + i * (pw + gap)
        rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
              stroke=HexColor("#B97745"), lw=0.6)
        arc(c, px, y_p + ph * 0.45, pw, ph * 0.75, 0, 180,
            HexColor("#B97745"), 0.8)
        nb_s = fmt(nb)
        chw_ = tw(nb_s, "Nunito-ExtraBold", 9) + 3.6 * mm
        rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
              2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
        text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, nb_s,
             "Nunito-ExtraBold", 9, INK, align="c")
        text(c, px + pw / 2, y_p - 3.6 * mm, f"{nb_s} {cap}", "Nunito",
             8, MUTED, align="c")
    if nbox > nbox_w:
        text(c, x0 + sch_w + 1 * mm, y_p + ph / 2 - 1.4 * mm, "…",
             "Nunito-Bold", 11, MUTED)
    sw, sh = 44 * mm, 13 * mm
    sx = x1 - sw
    dessiner_soroban(c, sx, y_p + (ph * 0.72 - sh) / 2 + 2.5 * mm, sw, sh, 4,
                     nombre=total, fleches=True)
    text(c, sx + sw / 2, y_p - 5.6 * mm, cap_sb, "Nunito-Bold", 9,
         OAK_DARK, align="c")
    assert tw(cap_sb, "Nunito-Bold", 9) <= zone_sb + 4 * mm, \
        "caption soroban trop large"
    y = y_p - 10.4 * mm
    eq_x = x0 + 2 * mm
    text(c, eq_x, y, eq1, "Nunito-Bold", 12, INK)
    eq_x += tw(eq1, "Nunito-Bold", 12) + 1.8 * mm
    if v1 != "":
        v1s = fmt(v1) if isinstance(v1, int) else str(v1)
        text(c, eq_x, y, v1s, "Nunito-ExtraBold", 12.5, INK)
        eq_x += tw(v1s, "Nunito-ExtraBold", 12.5) + 5 * mm
    if eq2:
        text(c, eq_x, y, eq2, "Nunito-Bold", 12, INK)
        eq_x += tw(eq2, "Nunito-Bold", 12) + 3 * mm
        v2s = fmt(v2) if isinstance(v2, int) else str(v2)
        text(c, eq_x, y, v2s, "Nunito-ExtraBold", 12.5, INK)
        eq_x += tw(v2s, "Nunito-ExtraBold", 12.5) + 5 * mm
    assert eq_x <= x1 - 4 * mm, f"équations A trop larges S{sp['S']}"
    y -= 1.6 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc A M10
def a_block_m10(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    d = sp["demo_m10"]
    kind = d["kind"]
    if kind == "parts":
        total, groups = d["total"], d["groups"]
        per = total // groups
        y = consigne(c, x0, y,
                     "A fraction is an equal share: 1/3 of 12 = 12 ÷ 3.",
                     "Une fraction est un partage équitable : 1/3 de 12 "
                     "= 12 ÷ 3.", largeur, taille=11.5)
        y -= 0.8 * mm
        # caption PUIS groupes (consigne retourne ~3 mm sous sa baseline)
        zone_sb = 46 * mm
        sch_w = largeur - zone_sb - 6 * mm
        gap = 8 * mm
        gw = (sch_w - (groups - 1) * gap) / groups
        gh = 13 * mm
        text(c, x0, y - 3.4 * mm, d["cap"], "Nunito-Bold", 9, INK)
        assert tw(d["cap"], "Nunito-Bold", 9) <= sch_w, \
            "cap parts trop large"
        y_g = y - 3.4 * mm - 2.4 * mm - gh
        for g in range(groups):
            gx = x0 + g * (gw + gap)
            rrect(c, gx, y_g, gw, gh, 1.8, fill=ACC_P, stroke=ACC, lw=0.7)
            dr = 1.9 * mm
            step = min(2.2 * dr, (gw - 4 * mm) / per)
            x0d = gx + (gw - (per - 1) * step) / 2
            for k in range(per):
                circle(c, x0d + k * step, y_g + gh / 2, dr, fill=HexColor(
                    "#B97745"))
            text(c, gx + gw / 2, y_g - 4.0 * mm, f"part {g + 1} = {per}",
                 "Nunito", 8.5, MUTED, align="c")
        sw, sh = 44 * mm, 13 * mm
        sx = x1 - sw
        dessiner_soroban(c, sx, y_g + (gh - sh) / 2, sw, sh, 4,
                         nombre=per, fleches=True)
        text(c, sx + sw / 2, y_g - 3.8 * mm, f"{total} ÷ {groups} = {per}",
             "Nunito-Bold", 9, OAK_DARK, align="c")
        y = y_g - 9.8 * mm
        text(c, x0, y, d["eq"], "Nunito-ExtraBold", 12.5, INK)
        assert tw(d["eq"], "Nunito-ExtraBold", 12.5) <= largeur, "eq S27"
        y -= 1.6 * mm
    elif kind == "bars":
        y = consigne(c, x0, y,
                     "Same number on top and bottom: 1/2 = 2/4.",
                     "Le même nombre en haut et en bas : 1/2 = 2/4.",
                     largeur, taille=11)
        y -= 0.6 * mm
        # barres compactes, étiquettes à droite (jamais sous la barre)
        bw, bh = 118 * mm, 6.4 * mm
        bx = x0 + 2 * mm
        lab_x = bx + bw + 3 * mm
        exp_x = bx + bw + 22 * mm
        y1 = y - bh
        for i in range(2):
            seg = bw / 2
            rrect(c, bx + i * seg, y1, seg, bh, 1.2,
                  fill=ACC_P if i == 0 else BLANC, stroke=ACC, lw=0.8)
        text(c, lab_x, y1 + bh / 2 - 1.5 * mm, "1/2", "Nunito-ExtraBold",
             11, INK)
        text(c, exp_x, y1 + bh - 1.8 * mm, d["eq"], "Nunito-ExtraBold",
             14, INK)
        assert exp_x + tw(d["eq"], "Nunito-ExtraBold", 14) <= x1, "eq S28"
        y2 = y1 - bh - 2.6 * mm
        for i in range(4):
            seg = bw / 4
            rrect(c, bx + i * seg, y2, seg, bh, 1.2,
                  fill=ACC_P if i < 2 else BLANC, stroke=ACC, lw=0.8)
        text(c, lab_x, y2 + bh / 2 - 1.5 * mm, "2/4", "Nunito-ExtraBold",
             11, INK)
        text(c, exp_x, y2 + bh - 1.8 * mm, "même longueur ombrée",
             "Nunito", 8.8, MUTED)
        text(c, exp_x, y2 + bh - 5.8 * mm, "same shaded length",
             "Nunito", 8.8, MUTED)
        y = y2 - 1.0 * mm
    else:  # recap
        y = consigne(c, x0, y,
                     "1/3 of 12 = 12 ÷ 3; 1/2 = 2/4: same number on top "
                     "and bottom.",
                     "1/3 de 12 = 12 ÷ 3 ; 1/2 = 2/4 : le même nombre "
                     "en haut et en bas.", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 16.5 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        text(c, x0 + 5 * mm, y - 6.0 * mm, d["l1"], "Nunito-Bold", 10,
             OAK_DARK)
        text(c, x0 + 5 * mm, y - 6.0 * mm - 4.4 * mm, d["l1_en"], "Nunito",
             8.8, MUTED)
        text(c, x0 + 5 * mm, y - 14.0 * mm, d["l2"], "Nunito-ExtraBold",
             12.5, INK)
        assert tw(d["l2"], "Nunito-ExtraBold", 12.5) <= largeur - 10 * mm, \
            "l2 S29 trop large"
        y -= hc + 1.2 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B M9
def b_block_rows(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.0 * mm
    if sp["S"] == 24:
        y = consigne(c, x0, y,
                     "Read, sketch, work on the abacus, then answer.",
                     "Lis, schématise, pose au boulier, puis réponds.",
                     largeur, taille=10.5)
    else:
        y = consigne(c, x0, y,
                     "One step at a time, on the abacus.",
                     "Une étape à la fois, au boulier.", largeur,
                     taille=10.5)
    y -= 1.0 * mm
    for k, (fr_p, en_p, chip, unite, valeur) in enumerate(sp["b_rows"]):
        y_fr0 = y - 3.2 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 1), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, fr_p, "Nunito-Bold", 10.5, INK)
        assert x0 + 9 * mm + tw(fr_p, "Nunito-Bold", 10.5) <= x1 - 20 * mm, \
            f"B trop large S{sp['S']} : {fr_p}"
        y_en = y_fr0 - 4.0 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5.2 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        boite_reponse(c, x1 - 13 * mm, y_fr0 - 3.2 * mm, 13 * mm, 7.6 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, y_fr0 - 3.2 * mm + 1.9 * mm,
                fmt(valeur), 9.5)
        text(c, x1 - 15.5 * mm, y_fr0 - 0.2 * mm, unite, "Nunito", 9,
             MUTED, align="r")
        y = y_en - 4.0 * mm
    return y

# ------------------------------------------------------------------ page gauche
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True, sp=sp)
    y = entete(c, sp)
    if sp["S"] <= 26:
        y = a_block_m9(c, sp, corrige, x0, x1, y)
        y = b_block_rows(c, sp, corrige, x0, x1, y)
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
    for S in (24, 25, 26, 27, 28, 29):
        generer_seance(SEANCES[S])


if __name__ == "__main__":
    main()
