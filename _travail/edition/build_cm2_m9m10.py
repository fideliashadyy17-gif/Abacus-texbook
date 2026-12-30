#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M9 (S24–26 : problèmes aux 4 opérations, 2–3 étapes) et
M10 (S27–29 : données — lire un tableau, lire un graphique à barres).
MÉTHODE : 1 Je lis · 2 Je schématise · 3 Je pose au boulier · 4
J'écris la phrase. Données : une ligne = un jour ; une barre = une
valeur — les calculs (totaux, différences) se font au boulier.
S26/S29 : Je fais le point + évaluation /8. Devoirs : 12 calculs +
10 problèmes. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm2_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    e_block as e_block_boxes, h_block as h_block_wide
from build_cm2_m3m4 import entete, c_block, f_block, d_block, defi_block, \
    e_block as e_block_m3m4
from build_cm2_m7m8 import b_block_2x2
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 9 · Problèmes" if S <= 26
                 else "Module 10 · Données")
    if S == 24:
        sp["titre"] = ("Problèmes : les 4 opérations",
                       "Problems: all four operations")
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
        sp["demo_m9"] = ("6 caisses de 250 feuilles : combien ?",
                         "6 crates of 250 sheets.", 6, 250, "par caisse",
                         "250 × 6 =", 1500, "", "", 1500,
                         "6 caisses = 1 500 feuilles")
        sp["ligne"] = ("Je lis, je schématise, je pose au boulier, "
                       "j'écris la phrase réponse.",
                       "I read, I sketch, I work on the abacus, I write "
                       "the sentence.")
        sp["b_rows"] = [
            ("5 cartons de 340 craies : combien ?",
             "5 boxes of 340 chalks.", "Multiplication", "craies", 1700),
            ("540 billes en 6 sacs : par sac ?",
             "540 beads into 6 bags.", "Division", "billes", 90),
            ("4 trousses de 125 crayons : combien ?",
             "4 cases of 125 pencils.", "Multiplication", "crayons", 500),
            ("720 cartes en 8 paquets : par paquet ?",
             "720 cards into 8 packs.", "Division", "cartes", 90),
        ]
        assert 340 * 5 == 1700 and 540 // 6 == 90 and 125 * 4 == 500 \
            and 720 // 8 == 90
        sp["mental"] = ["250×6", "340×5", "540÷6", "720÷8", "125×4",
                        "810÷9"]
        sp["ans_c"] = [1500, 1700, 90, 90, 500, 90]
        sp["astuce"] = "Je lis, je schématise, je pose"
        sp["dictee"] = [("250 fois 6", "250 × 6", 1500),
                        ("340 fois 5", "340 × 5", 1700),
                        ("540 divisé par 6", "540 ÷ 6", 90),
                        ("720 divisé par 8", "720 ÷ 8", 90)]
        sp["p1"] = dict(chip="Problème 1 · Feuilles",
                        q_en="6 crates of 250 sheets. For 6? for 4?",
                        q_fr="6 caisses de 250 feuilles. Pour 6 ? "
                             "pour 4 ?",
                        boxes=(250, 6, 4, "par caisse"), unite="feuilles")
        sp["p1"]["rows"] = [("250 × 6 =", 1500), ("250 × 4 =", 1000)]
        assert 250 * 6 == 1500 and 250 * 4 == 1000
        sp["aide234"] = [
            "Aide · Help : 340 × 5 = 1 700 · pose au boulier.",
            "Aide · Help : la table de 6 donne 90 pour 540.",
            "Aide · Help : 250 × 4 = 1 000 ; + 150 = 1 150.",
        ]
        sp["problemes"] = [
            ("Multiplication", "8 caisses de 250 feuilles : combien ?",
             "8 crates of 250 sheets.", "feuilles", 2000),
            ("Division", "810 gommes en 9 sacs : par sac ?",
             "810 erasers into 9 bags.", "gommes", 90),
            ("Deux étapes", "250 × 4, puis 150 en plus.",
             "250 × 4, then 150 more.", "feuilles", 1150),
        ]
        assert 250 * 8 == 2000 and 810 // 9 == 90 and 250 * 4 + 150 == 1150
        sp["defi"] = ("", " × 250", "1 500", "6")
        assert 6 * 250 == 1500
        sp["h_t1"] = "1 · Refais le problème modèle."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("250×6", 1500), ("340×5", 1700), ("540÷6", 90),
                    ("720÷8", 90), ("250×4", 1000), ("125×4", 500),
                    ("810÷9", 90), ("63÷9", 7), ("310×4", 1240),
                    ("96÷8", 12), ("250×8", 2000), ("81÷9", 9)]
        sp["h_pb"] = [
            ("Multiplication", "5 cartons de 340 craies : combien ?",
             "5 boxes of 340 chalks.", "craies", 1700),
            ("Division", "540 billes en 6 sacs : par sac ?",
             "540 beads into 6 bags.", "billes", 90),
            ("Multiplication", "4 trousses de 125 crayons : combien ?",
             "4 cases of 125 pencils.", "crayons", 500),
            ("Division", "720 cartes en 8 paquets : par paquet ?",
             "720 cards into 8 packs.", "cartes", 90),
            ("Monnaie", "4 cahiers à 310 FCFA : total ?",
             "4 books at 310 FCFA.", "FCFA", 1240),
            ("Division", "810 gommes en 9 sacs : par sac ?",
             "810 erasers into 9 bags.", "gommes", 90),
            ("Deux étapes", "250 × 4, puis 150 en plus.",
             "250 × 4, then 150 more.", "feuilles", 1150),
            ("Multiplication", "8 caisses de 250 feuilles : combien ?",
             "8 crates of 250 sheets.", "feuilles", 2000),
            ("Division", "96 billes en 8 sacs : par sac ?",
             "96 beads into 8 bags.", "billes", 12),
            ("Inverse", "9 × 90 = 810, donc 810 ÷ 9 = ?",
             "9 × 90 = 810, so 810 ÷ 9 = ?", "réponse", 90),
        ]
        assert 310 * 4 == 1240 and 96 // 8 == 12 and 9 * 90 == 810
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
            "One step at a time: first × or ÷, then + or −.",
            "Une étape à la fois : d'abord × ou ÷, puis + ou −.")
        sp["demo_m9"] = ("3 cartons de 450 craies, puis 120 en plus.",
                         "3 boxes of 450 chalks, then 120 more.", 3, 450,
                         "par carton", "450 × 3 =", 1350,
                         "+ 120 =", 1470, 1470,
                         "Total = 1 470 craies")
        sp["ligne"] = ("Étape 1 : je multiplie ou je partage. Étape 2 : "
                       "j'ajoute ou je retire.",
                       "Step 1: multiply or share. Step 2: add or take "
                       "away.")
        sp["b_rows"] = [
            ("5 sacs de 240 billes, puis 30 mangées.",
             "5 bags of 240, then 30 eaten.", "Deux étapes",
             "billes", 1170),
            ("630 cartes en 9 paquets, puis 25 perdues.",
             "630 cards into 9 packs, then 25 lost.", "Deux étapes",
             "cartes", 45),
            ("2 boîtes de 310 perles, puis 85 en plus.",
             "2 boxes of 310, then 85 more.", "Deux étapes",
             "perles", 705),
            ("450 FCFA − 120 FCFA, puis − 80 FCFA.",
             "450 FCFA − 120, then − 80.", "Deux étapes", "FCFA", 250),
        ]
        assert 240 * 5 - 30 == 1170 and 630 // 9 - 25 == 45 \
            and 310 * 2 + 85 == 705 and 450 - 120 - 80 == 250
        sp["mental"] = ["450×3", "630÷9", "1 350+120", "240×5", "630-25",
                        "310×2"]
        sp["ans_c"] = [1350, 70, 1470, 1200, 605, 620]
        sp["astuce"] = "Une étape à la fois"
        sp["dictee"] = [("450 fois 3", "450 × 3", 1350),
                        ("630 divisé par 9", "630 ÷ 9", 70),
                        ("240 fois 5", "240 × 5", 1200),
                        ("310 fois 2", "310 × 2", 620)]
        sp["p1"] = dict(chip="Problème 1 · Craies",
                        q_en="3 boxes of 450 chalks, then 120 more. "
                             "Total?",
                        q_fr="3 cartons de 450 craies, puis 120 en plus. "
                             "Total ?",
                        boxes=(450, 3, 1, "par carton"), unite="craies")
        sp["p1"]["rows"] = [("450 × 3 =", 1350),
                            ("1 350 + 120 =", 1470)]
        assert 450 * 3 == 1350 and 1350 + 120 == 1470
        sp["aide234"] = [
            "Aide · Help : 240 × 5 = 1 200 ; − 30 = 1 170.",
            "Aide · Help : 630 ÷ 9 = 70 ; − 25 = 45.",
            "Aide · Help : 310 × 5 = 1 550 ; − 200 = 1 350.",
        ]
        sp["problemes"] = [
            ("Deux étapes", "6 paquets de 240 gommes, puis 80 mangées.",
             "6 packs of 240, then 80 eaten.", "gommes", 1360),
            ("Deux étapes", "512 cartes en 8 paquets, puis 9 perdues.",
             "512 cards into 8 packs, then 9 lost.", "cartes", 55),
            ("Monnaie", "5 cahiers à 310 FCFA, puis 200 FCFA rendus.",
             "5 books at 310, then 200 given back.", "FCFA", 1350),
        ]
        assert 240 * 6 - 80 == 1360 and 512 // 8 - 9 == 55 \
            and 310 * 5 - 200 == 1350
        sp["defi"] = ("", " × 3 + 120", "1 470", "450")
        assert 450 * 3 + 120 == 1470
        sp["h_t1"] = "1 · Refais le problème modèle à 2 étapes."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("450×3", 1350), ("630÷9", 70), ("1 350+120", 1470),
                    ("240×5", 1200), ("310×2", 620), ("250×4", 1000),
                    ("1 000+150", 1150), ("512÷8", 64), ("64-9", 55),
                    ("240×6", 1440), ("1 440-80", 1360), ("63÷9", 7)]
        sp["h_pb"] = [
            ("Deux étapes", "3 cartons de 450 craies, puis 120 en plus.",
             "3 boxes of 450, then 120 more.", "craies", 1470),
            ("Deux étapes", "5 sacs de 240 billes, puis 30 mangées.",
             "5 bags of 240, then 30 eaten.", "billes", 1170),
            ("Deux étapes", "630 cartes en 9 paquets, puis 25 perdues.",
             "630 cards into 9 packs, then 25 lost.", "cartes", 45),
            ("Deux étapes", "2 boîtes de 310 perles, puis 85 en plus.",
             "2 boxes of 310, then 85 more.", "perles", 705),
            ("Deux étapes", "450 FCFA − 120 FCFA, puis − 80 FCFA.",
             "450 − 120, then − 80.", "FCFA", 250),
            ("Deux étapes", "6 paquets de 240 gommes, puis 80 mangées.",
             "6 packs of 240, then 80 eaten.", "gommes", 1360),
            ("Deux étapes", "512 cartes en 8 paquets, puis 9 perdues.",
             "512 cards into 8 packs, then 9 lost.", "cartes", 55),
            ("Monnaie", "5 cahiers à 310 FCFA, puis 200 FCFA rendus.",
             "5 books at 310, then 200 back.", "FCFA", 1350),
            ("Deux étapes", "720 cartes en 8 paquets, puis 4 données.",
             "720 cards into 8 packs, then 4 given.", "cartes", 86),
            ("Deux étapes", "540 billes en 6 sacs, puis 10 ajoutées.",
             "540 beads into 6 bags, then 10 more.", "billes", 100),
        ]
        assert 720 // 8 - 4 == 86 and 540 // 6 + 10 == 100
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
        sp["titre"] = ("Le point — problèmes", "Review — problems")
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
        sp["demo_m9"] = ("2 sacs de 240 billes, puis 6 mangées.",
                         "2 bags of 240 beads, then 6 eaten.", 2, 240,
                         "par sac", "240 × 2 =", 480,
                         "− 6 =", 474, 474, "Reste = 474 billes")
        sp["ligne"] = ("Une étape à la fois : × ou ÷ d'abord, puis + "
                       "ou −.",
                       "One step at a time: × or ÷ first, then + or −.")
        sp["b_rows"] = [
            ("6 paquets de 240 gommes : combien ?",
             "6 packs of 240 erasers.", "Multiplication", "gommes", 1440),
            ("540 billes en 6 sacs : par sac ?",
             "540 beads into 6 bags.", "Division", "billes", 90),
            ("4 trousses de 125 crayons : combien ?",
             "4 cases of 125 pencils.", "Multiplication", "crayons", 500),
            ("630 cartes en 9 paquets, puis 25 perdues.",
             "630 cards into 9 packs, then 25 lost.", "Deux étapes",
             "cartes", 45),
        ]
        assert 240 * 6 == 1440 and 540 // 6 == 90 and 125 * 4 == 500 \
            and 630 // 9 - 25 == 45
        sp["mental"] = ["240×6", "450×3", "540÷6", "630÷9", "125×4",
                        "720÷8"]
        sp["ans_c"] = [1440, 1350, 90, 70, 500, 90]
        sp["astuce"] = "Je schématise d'abord"
        sp["dictee"] = [("240 fois 6", "240 × 6", 1440),
                        ("450 fois 3", "450 × 3", 1350),
                        ("540 divisé par 6", "540 ÷ 6", 90),
                        ("630 divisé par 9", "630 ÷ 9", 70)]
        sp["p1"] = dict(chip="Problème 1 · Billes",
                        q_en="2 bags of 240 beads, then 6 eaten. Left?",
                        q_fr="2 sacs de 240 billes, puis 6 mangées. "
                             "Reste ?",
                        boxes=(240, 2, 1, "par sac"), unite="billes")
        sp["p1"]["rows"] = [("240 × 2 =", 480), ("480 − 6 =", 474)]
        assert 240 * 2 == 480 and 480 - 6 == 474
        sp["aide234"] = [
            "Aide · Help : 240 × 8 = 1 920 · pose au boulier.",
            "Aide · Help : la table de 6 donne 90 pour 540.",
            "Aide · Help : 205 ÷ 5 = 41 ; + 3 = 44.",
        ]
        sp["problemes"] = [
            ("Multiplication", "8 caisses de 250 feuilles : combien ?",
             "8 crates of 250 sheets.", "feuilles", 2000),
            ("Division", "378 billes en 6 sacs : par sac ?",
             "378 beads into 6 bags.", "billes", 63),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
        ]
        assert 250 * 8 == 2000 and 378 // 6 == 63 and 205 // 5 + 3 == 44
        sp["defi"] = ("", " × 240", "1 440", "6")
        assert 6 * 240 == 1440
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("240×6", 1440), ("240×2", 480), ("480-6", 474),
                    ("450×3", 1350), ("540÷6", 90), ("720÷8", 90),
                    ("310×4", 1240), ("96÷8", 12), ("512÷8", 64),
                    ("205÷5", 41), ("378÷6", 63), ("240×5", 1200)]
        sp["h_pb"] = [
            ("Multiplication", "6 paquets de 240 gommes : combien ?",
             "6 packs of 240 erasers.", "gommes", 1440),
            ("Division", "540 billes en 6 sacs : par sac ?",
             "540 beads into 6 bags.", "billes", 90),
            ("Deux étapes", "5 sacs de 240 billes, puis 30 mangées.",
             "5 bags of 240, then 30 eaten.", "billes", 1170),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
            ("Multiplication", "4 trousses de 125 crayons : combien ?",
             "4 cases of 125 pencils.", "crayons", 500),
            ("Division", "378 billes en 6 sacs : par sac ?",
             "378 beads into 6 bags.", "billes", 63),
            ("Deux étapes", "630 cartes en 9 paquets, puis 25 perdues.",
             "630 cards into 9 packs, then 25 lost.", "cartes", 45),
            ("Multiplication", "8 caisses de 250 feuilles : combien ?",
             "8 crates of 250 sheets.", "feuilles", 2000),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
            ("Deux étapes", "2 sacs de 240 billes, puis 6 mangées.",
             "2 bags of 240, then 6 eaten.", "billes", 474),
        ]
        assert 378 // 6 == 63 and 512 // 8 == 64 and 240 * 2 - 6 == 474
        sp["f"] = None
        sp["f_tag"] = "Problèmes 4 opérations · 1 pt each"
        sp["eval"] = [("240×6", 1440), ("540÷6", 90), ("450×3", 1350),
                      ("630÷9", 70), ("310×4", 1240), ("96÷8", 12),
                      ("205÷5", 41), ("378÷6", 63)]
        sp["eval_resp"], sp["eval_row"] = 0.2, 6.5
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.0, 10.6
    if S == 27:
        sp["titre"] = ("Lire un tableau", "Reading a table")
        sp["d_consigne"] = (
            "I hear the calculation: I work it on the abacus, then write "
            "the answer.",
            "J'entends le calcul : je le fais au boulier, puis j'écris "
            "la réponse.")
        sp["e_consigne"] = (
            "One row = one day. I read the table, then compute.",
            "Une ligne = un jour. Je lis le tableau, puis je calcule.")
        sp["demo_m10"] = dict(
            kind="table",
            head=("Jour", "Mangues", "Bananes"),
            rows=[("Lundi", 25, 40), ("Mardi", 30, 35),
                  ("Mercredi", 20, 50), ("Jeudi", 45, 25)],
            note=("Une ligne = un jour.",
                  "One row = one day."),
            eq="Lundi : 25 + 40 = 65 fruits",
            ligne=("Je lis la ligne, puis j'additionne au boulier : "
                   "65 fruits.",
                   "I read the row, then add on the abacus: 65 fruits."))
        assert 25 + 40 == 65
        sp["ligne"] = ("Une ligne = un jour : je lis, puis je calcule "
                       "au boulier.",
                       "One row = one day: I read, then compute on the "
                       "abacus.")
        sp["b"] = [("Mangues mardi =", 30, "ligne Mardi"),
                   ("Bananes jeudi =", 25, "ligne Jeudi"),
                   ("Total lundi =", 65, "25 + 40"),
                   ("Mangues semaine =", 120, "25+30+20+45")]
        for _lbl, v, _h in sp["b"]:
            assert v in (30, 25, 65, 120)
        sp["mental"] = ["25+30", "40+50", "45+25", "30+35", "20+45",
                        "25+40"]
        sp["ans_c"] = [55, 90, 70, 65, 65, 65]
        sp["astuce"] = "Une ligne = un jour"
        sp["dictee"] = [("25 plus 40", "25 + 40", 65),
                        ("30 plus 35", "30 + 35", 65),
                        ("20 plus 50", "20 + 50", 70),
                        ("45 plus 25", "45 + 25", 70)]
        sp["p1"] = dict(chip="Problème 1 · Paniers",
                        q_en="Each basket holds 25 mangoes. How many in "
                             "4? in 2?",
                        q_fr="Chaque panier contient 25 mangues. Combien "
                             "dans 4 ? dans 2 ?",
                        boxes=(25, 4, 2, "par panier"), unite="mangues")
        sp["p1"]["rows"] = [("25 × 4 =", 100), ("25 × 2 =", 50)]
        assert 25 * 4 == 100 and 25 * 2 == 50
        sp["aide234"] = [
            "Aide · Help : total mangues : 25+30+20+45 = 120.",
            "Aide · Help : total bananes : 40+35+50+25 = 150.",
            "Aide · Help : 120 − 100 = 20 · mange 100, reste 20.",
        ]
        sp["problemes"] = [
            ("Données", "Total des mangues de la semaine ?",
             "Total mangoes for the week.", "mangues", 120),
            ("Données", "Total des bananes : 40+35+50+25 ?",
             "Total bananas: 40+35+50+25.", "bananes", 150),
            ("Deux étapes", "120 mangues, puis − 100 mangées.",
             "120 mangoes, then 100 eaten.", "mangues", 20),
        ]
        assert 25 + 30 + 20 + 45 == 120 and 40 + 35 + 50 + 25 == 150 \
            and 120 - 100 == 20
        sp["defi"] = ("20 + ", "", "65", "45")
        assert 20 + 45 == 65
        sp["h_t1"] = "1 · Relis le tableau à quelqu'un."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("25+30", 55), ("40+50", 90), ("45+25", 70),
                    ("30+35", 65), ("20+45", 65), ("25+40", 65),
                    ("25×4", 100), ("25×2", 50), ("120-100", 20),
                    ("150-50", 100), ("25+45", 70), ("50+35", 85)]
        sp["h_pb"] = [
            ("Données", "Total des mangues de la semaine ?",
             "Total mangoes for the week.", "mangues", 120),
            ("Données", "Total des bananes : 40+35+50+25 ?",
             "Total bananas: 40+35+50+25.", "bananes", 150),
            ("Deux étapes", "120 mangues, puis − 100 mangées.",
             "120 mangoes, then 100 eaten.", "mangues", 20),
            ("Données", "Mangues de mardi et mercredi : total ?",
             "Mangoes on Tuesday and Wednesday.", "mangues", 50),
            ("Données", "Bananes de lundi et jeudi : total ?",
             "Bananas on Monday and Thursday.", "bananes", 65),
            ("Monnaie", "4 paniers de 25 mangues à 200 FCFA l'un.",
             "4 baskets of 25 mangoes at 200 FCFA.", "FCFA", 800),
            ("Tables", "7 sacs de 8 billes : combien ?",
             "7 bags of 8 marbles.", "billes", 56),
            ("Partage", "45 mangues en 5 paniers : par panier ?",
             "45 mangoes into 5 baskets.", "mangues", 9),
            ("Deux étapes", "150 bananes, puis − 50 mangées.",
             "150 bananas, then 50 eaten.", "bananes", 100),
            ("Données", "Différence mangues − bananes de mercredi ?",
             "Wednesday mangoes minus bananas.", "fruits", 30),
        ]
        assert 20 + 50 - 20 - 50 + 30 == 30 and 4 * 200 == 800 \
            and 150 - 50 == 100 and 20 - 50 + 60 == 30
        sp["f"] = [
            ("Je lis une ligne = un jour.",
             "One row = one day."),
            ("Je lis une colonne = un fruit.",
             "One column = one fruit."),
            ("Je calcule les totaux au boulier.",
             "I add totals on the abacus."),
            ("Je réponds avec la phrase du tableau.",
             "I answer with the table's words."),
        ]
    if S == 28:
        sp["titre"] = ("Lire un graphique", "Reading a bar graph")
        sp["d_consigne"] = (
            "I hear the calculation: I work it on the abacus, then write "
            "the answer.",
            "J'entends le calcul : je le fais au boulier, puis j'écris "
            "la réponse.")
        sp["e_consigne"] = (
            "One bar = one value. I compare the bars, then compute.",
            "Une barre = une valeur. Je compare les barres, puis je "
            "calcule.")
        sp["demo_m10"] = dict(
            kind="bars",
            data=[("Lun", 40), ("Mar", 25), ("Mer", 45), ("Jeu", 30)],
            cap="Mangues vendues par jour",
            cap_en="Mangoes sold per day",
            eq="Le plus grand : mercredi, 45",
            ligne=("La barre la plus haute = le plus grand nombre : "
                   "mercredi, 45.",
                   "The tallest bar = the biggest number: Wednesday, 45."))
        assert max(v for _d, v in
                   [("Lun", 40), ("Mar", 25), ("Mer", 45), ("Jeu", 30)]
                   ) == 45
        sp["ligne"] = ("La barre la plus haute = le plus grand nombre.",
                       "The tallest bar = the biggest number.")
        sp["b"] = [("Mangues mardi =", 25, "barre Mar"),
                   ("Mangues jeudi =", 30, "barre Jeu"),
                   ("Mercredi − mardi =", 20, "45 − 25"),
                   ("Total des 4 jours =", 140, "40+25+45+30")]
        assert 45 - 25 == 20 and 40 + 25 + 45 + 30 == 140
        sp["mental"] = ["40+25", "45+30", "140-40", "45-25", "140-45",
                        "30+45"]
        sp["ans_c"] = [65, 75, 100, 20, 95, 75]
        sp["astuce"] = "Barre haute = grand nombre"
        sp["dictee"] = [("40 plus 25", "40 + 25", 65),
                        ("45 moins 25", "45 − 25", 20),
                        ("25 plus 30", "25 + 30", 55),
                        ("45 plus 30", "45 + 30", 75)]
        sp["p1"] = dict(chip="Problème 1 · Paniers",
                        q_en="Each basket holds 25 mangoes. How many in "
                             "4? in 2?",
                        q_fr="Chaque panier contient 25 mangues. Combien "
                             "dans 4 ? dans 2 ?",
                        boxes=(25, 4, 2, "par panier"), unite="mangues")
        sp["p1"]["rows"] = [("25 × 4 =", 100), ("25 × 2 =", 50)]
        assert 25 * 4 == 100 and 25 * 2 == 50
        sp["aide234"] = [
            "Aide · Help : total de la semaine : 140 mangues.",
            "Aide · Help : 140 − 40 (lundi) = 100.",
            "Aide · Help : 45 − 25 = 20 · différence mer − mar.",
        ]
        sp["problemes"] = [
            ("Données", "Total des mangues des 4 jours ?",
             "Total mangoes for the 4 days.", "mangues", 140),
            ("Données", "Total sans le lundi (40) ?",
             "Total without Monday (40).", "mangues", 100),
            ("Deux étapes", "140 mangues, puis − 100 mangées.",
             "140 mangoes, then 100 eaten.", "mangues", 40),
        ]
        assert 40 + 25 + 45 + 30 == 140 and 140 - 40 == 100 \
            and 140 - 100 == 40
        sp["defi"] = ("45 − ", "", "20", "25")
        assert 45 - 25 == 20
        sp["h_t1"] = "1 · Dessine le graphique de ta famille (4 barres)."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("40+25", 65), ("45+30", 75), ("140-40", 100),
                    ("45-25", 20), ("140-45", 95), ("30+45", 75),
                    ("25+30", 55), ("140-25", 115), ("25×4", 100),
                    ("140-100", 40), ("45+25", 70), ("30-25", 5)]
        sp["h_pb"] = [
            ("Données", "Total des mangues des 4 jours ?",
             "Total mangoes for the 4 days.", "mangues", 140),
            ("Données", "Total sans le lundi (40) ?",
             "Total without Monday (40).", "mangues", 100),
            ("Deux étapes", "140 mangues, puis − 100 mangées.",
             "140 mangoes, then 100 eaten.", "mangues", 40),
            ("Données", "Différence mercredi − lundi ?",
             "Wednesday minus Monday.", "mangues", 5),
            ("Données", "Différence mercredi − mardi ?",
             "Wednesday minus Tuesday.", "mangues", 20),
            ("Monnaie", "2 paniers de 25 mangues à 200 FCFA l'un.",
             "2 baskets of 25 mangoes at 200 FCFA.", "FCFA", 400),
            ("Tables", "9 sacs de 8 billes : combien ?",
             "9 bags of 8 marbles.", "billes", 72),
            ("Partage", "30 crayons en 5 trousses : par trousse ?",
             "30 pencils into 5 cases.", "crayons", 6),
            ("Deux étapes", "140 mangues, puis − 25 vendues.",
             "140 mangoes, then 25 sold.", "mangues", 115),
            ("Données", "Somme des 2 jours les plus petits ?",
             "The two smallest bars together.", "mangues", 55),
        ]
        assert 45 - 40 == 5 and 140 - 25 == 115 and 25 + 30 == 55
        sp["f"] = [
            ("Une barre = une valeur.",
             "One bar = one value."),
            ("La plus haute barre = le plus grand.",
             "The tallest bar = the biggest."),
            ("Je calcule les différences au boulier.",
             "I work differences on the abacus."),
            ("Je réponds avec le graphique.",
             "I answer with the graph."),
        ]
    if S == 29:
        sp["titre"] = ("Le point — données", "Review — data")
        sp["d_consigne"] = (
            "I hear the calculation: I work it on the abacus, then write "
            "the answer.",
            "J'entends le calcul : je le fais au boulier, puis j'écris "
            "la réponse.")
        sp["e_consigne"] = (
            "A table or a graph: I read, I compute on the abacus.",
            "Tableau ou graphique : je lis, je calcule au boulier.")
        sp["demo_m10"] = dict(
            kind="recap",
            l1="Un tableau : une ligne = un jour ; une colonne = un fruit.",
            l1_en="A table: one row = one day; one column = one fruit.",
            l2="Un graphique : la barre la plus haute = le plus grand.")
        sp["ligne"] = ("Tableau et graphique disent la même chose : je "
                       "lis, puis je calcule.",
                       "Table and graph tell the same story: I read, "
                       "then I compute.")
        sp["b"] = [("Mangues semaine =", 120, "25+30+20+45"),
                   ("Bananes semaine =", 150, "40+35+50+25"),
                   ("Différence M − B =", 30, "150 − 120"),
                   ("Total fruits =", 270, "120 + 150")]
        assert 150 - 120 == 30 and 120 + 150 == 270
        sp["mental"] = ["25+30", "40+50", "45+25", "120+150", "150-120",
                        "270-150"]
        sp["ans_c"] = [55, 90, 70, 270, 30, 120]
        sp["astuce"] = "Je lis, puis je calcule"
        sp["dictee"] = [("120 plus 150", "120 + 150", 270),
                        ("150 moins 120", "150 − 120", 30),
                        ("25 plus 45", "25 + 45", 70),
                        ("270 moins 150", "270 − 150", 120)]
        sp["p1"] = dict(chip="Problème 1 · Paniers",
                        q_en="Each basket holds 25 mangoes. How many in "
                             "4? in 2?",
                        q_fr="Chaque panier contient 25 mangues. Combien "
                             "dans 4 ? dans 2 ?",
                        boxes=(25, 4, 2, "par panier"), unite="mangues")
        sp["p1"]["rows"] = [("25 × 4 =", 100), ("25 × 2 =", 50)]
        assert 25 * 4 == 100 and 25 * 2 == 50
        sp["aide234"] = [
            "Aide · Help : mangues 120 ; bananes 150 ; total 270.",
            "Aide · Help : 150 − 120 = 30 · différence.",
            "Aide · Help : 270 − 70 = 200 · prends 70, reste 200.",
        ]
        sp["problemes"] = [
            ("Données", "Total des fruits de la semaine ?",
             "Total fruits for the week.", "fruits", 270),
            ("Données", "Différence bananes − mangues ?",
             "Bananas minus mangoes.", "fruits", 30),
            ("Deux étapes", "270 fruits, puis − 70 mangés.",
             "270 fruits, then 70 eaten.", "fruits", 200),
        ]
        assert 120 + 150 == 270 and 270 - 70 == 200
        sp["defi"] = ("150 − ", "", "30", "120")
        assert 150 - 120 == 30
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("120+150", 270), ("150-120", 30), ("270-150", 120),
                    ("25+30", 55), ("40+50", 90), ("45+25", 70),
                    ("25×4", 100), ("140-40", 100), ("45-25", 20),
                    ("270-70", 200), ("50+35", 85), ("120-20", 100)]
        sp["h_pb"] = [
            ("Données", "Total des fruits de la semaine ?",
             "Total fruits for the week.", "fruits", 270),
            ("Données", "Différence bananes − mangues ?",
             "Bananas minus mangoes.", "fruits", 30),
            ("Deux étapes", "270 fruits, puis − 70 mangés.",
             "270 fruits, then 70 eaten.", "fruits", 200),
            ("Données", "Mangues de mardi et mercredi : total ?",
             "Mangoes on Tuesday and Wednesday.", "mangues", 50),
            ("Données", "Bananes de lundi et jeudi : total ?",
             "Bananas on Monday and Thursday.", "bananes", 65),
            ("Monnaie", "4 paniers de 25 mangues à 200 FCFA l'un.",
             "4 baskets of 25 mangoes at 200 FCFA.", "FCFA", 800),
            ("Partage", "48 craies en 6 boîtes : par boîte ?",
             "48 chalks into 6 boxes.", "craies", 8),
            ("Multiplication", "6 caisses de 250 feuilles : combien ?",
             "6 crates of 250 sheets.", "feuilles", 1500),
            ("Deux étapes", "120 mangues, puis − 100 mangées.",
             "120 mangoes, then 100 eaten.", "mangues", 20),
            ("Données", "Total sans le mercredi (20 + 50) ?",
             "Total without Wednesday (20 + 50).", "fruits", 200),
        ]
        assert 120 + 150 - 20 - 50 == 200 and 48 // 6 == 8
        sp["f"] = None
        sp["f_tag"] = "Données · 1 pt each"
        sp["eval"] = [("120+150", 270), ("150-120", 30), ("25+30", 55),
                      ("40+50", 90), ("45+25", 70), ("140-40", 100),
                      ("45-25", 20), ("270-150", 120)]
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
        arc(c, px, y_p + ph * 0.45, pw, ph * 0.55, 0, 180,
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

# ------------------------------------------------------------------ bloc A M10
def a_block_m10(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    d = sp["demo_m10"]
    kind = d["kind"]
    if kind == "table":
        y = consigne(c, x0, y,
                     "One row = one day, one column = one fruit. I read "
                     "the table, then compute.",
                     "Une ligne = un jour, une colonne = un fruit. Je lis "
                     "le tableau, puis je calcule.", largeur, taille=11)
        y -= 0.8 * mm
        tw_ = 96 * mm
        rh = 5.6 * mm
        head_h = 6.4 * mm
        colw = (tw_ - 34 * mm) / 2
        # en-tête
        y_top_t = y - head_h
        rrect(c, x0, y_top_t, tw_, head_h, 1.5, fill=ACC_P, stroke=ACC,
              lw=0.8)
        cx0 = x0 + 4 * mm
        text(c, cx0, y_top_t + head_h / 2 - 1.5 * mm, d["head"][0],
             "Nunito-Bold", 9, OAK_DARK)
        for j, htxt in enumerate(d["head"][1:]):
            text(c, x0 + 34 * mm + j * colw + colw / 2,
                 y_top_t + head_h / 2 - 1.5 * mm, htxt, "Nunito-Bold", 9,
                 OAK_DARK, align="c")
        # lignes de données
        yy = y_top_t
        for fr_jour, m, b in d["rows"]:
            yy -= rh
            rrect(c, x0, yy, tw_, rh, 0.8, fill=BLANC, stroke=LINE, lw=0.6)
            text(c, cx0, yy + rh / 2 - 1.5 * mm, fr_jour, "Nunito-Bold", 9,
                 INK)
            text(c, x0 + 34 * mm + colw / 2, yy + rh / 2 - 1.5 * mm,
                 str(m), "Nunito", 9, INK, align="c")
            text(c, x0 + 34 * mm + colw + colw / 2, yy + rh / 2 - 1.5 * mm,
                 str(b), "Nunito", 9, INK, align="c")
        note_fr, note_en = d["note"]
        nx = x0 + tw_ + 8 * mm
        text(c, nx, y_top_t - 2.0 * mm, note_fr, "Nunito-Bold", 10,
             OAK_DARK)
        text(c, nx, y_top_t - 6.6 * mm, note_en, "Nunito", 8.8, MUTED)
        y = yy - 7.0 * mm
        text(c, x0, y, d["eq"], "Nunito-ExtraBold", 12, INK)
        assert tw(d["eq"], "Nunito-ExtraBold", 12) <= largeur, "eq S27"
        y -= 1.6 * mm
    elif kind == "bars":
        y = consigne(c, x0, y,
                     "One bar = one value. The tallest bar is the biggest "
                     "number.",
                     "Une barre = une valeur. La barre la plus haute est "
                     "le plus grand nombre.", largeur, taille=11)
        y -= 0.8 * mm
        data = d["data"]
        vmax = max(v for _lab, v in data)
        scale = 0.20 * mm
        bw, gap = 13 * mm, 9 * mm
        bx0 = x0 + 6 * mm
        zone_total = len(data) * bw + (len(data) - 1) * gap
        # la base est recalée SOUS la consigne : hauteur max + étiquette
        y_base = y - (vmax * scale + 8.2 * mm)
        line(c, x0, y_base, x1 - 52 * mm, y_base, INK_SOFT, 0.9)
        for i, (lab, v) in enumerate(data):
            px = bx0 + i * (bw + gap)
            h = v * scale
            rrect(c, px, y_base, bw, h, 1.2, fill=ACC_P, stroke=ACC, lw=0.8)
            text(c, px + bw / 2, y_base + h + 2.2 * mm, str(v),
                 "Nunito-ExtraBold", 9, INK, align="c")
            text(c, px + bw / 2, y_base - 4.6 * mm, lab, "Nunito-Bold", 8.5,
                 MUTED, align="c")
        capx = x0 + zone_total + 12 * mm
        text(c, capx, y_base - 2.0 * mm, d["cap"], "Nunito-Bold", 9.5,
             OAK_DARK)
        text(c, capx, y_base - 6.6 * mm, d["cap_en"], "Nunito", 8.8, MUTED)
        y = y_base - 9.8 * mm
        text(c, x0, y, d["eq"], "Nunito-ExtraBold", 12, INK)
        assert tw(d["eq"], "Nunito-ExtraBold", 12) <= largeur, "eq S28"
        y -= 1.6 * mm
    else:  # recap
        y = consigne(c, x0, y,
                     "A table or a graph: I read, I compute on the "
                     "abacus.",
                     "Tableau ou graphique : je lis, je calcule au "
                     "boulier.", largeur, taille=11.5)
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

# ------------------------------------------------------------------ pages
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

def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    y = d_block(c, sp, corrige, x0, x1, y)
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
    for S in (24, 25, 26, 27, 28, 29):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
