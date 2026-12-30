#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Modules M3 (S6–8 : sens de ÷, l'inverse de ×) et M4 (S9–11 :
tables de division 2–5 et 6–9).
MÉTHODE UCMAS (warizan) : on POSE le dividende à droite, le quotient se
construit À GAUCHE (1er chiffre ≥ diviseur → on saute une tige ; sinon
juste à gauche), puis on soustrait diviseur × chiffre du quotient.
S6 : partage équitable + warizan (quotient 1 chiffre, ÷2–5) ;
S7 : familles ×÷ + warizan à 2 chiffres au quotient (96 ÷ 8 = 12) ;
S8 : Je fais le point (éval /8, fin M3) ;
S9 : tables de ÷ 2–5 + warizan (32 ÷ 4 = 8) ;
S10 : tables de ÷ 6–9 + warizan 2 chiffres (78 ÷ 6 = 13) ;
S11 : Je fais le point (éval /8, fin M4).
Devoirs du livre : 12 calculs + LES 10 PROBLÈMES MOTS (fiche dédiée ET
livre). Chaque réponse est CALCULÉE puis vérifiée.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm1_m1m2 import rep, carte_page_local, M_G, M_D, M_H, M_B, fmt, \
    W, H, ACC, ACC_P
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 3 · Sens de ÷" if S <= 8
                 else "Module 4 · Tables de ÷")
    if S == 6:
        sp["titre"] = ("Le sens de ÷", "The meaning of ÷")
        sp["ligne"] = ("Dividende à droite, quotient à gauche ; la table "
                       "de × donne le chiffre ; soustrais.",
                       "Set the dividend right, build the quotient left; "
                       "the × table gives the digit; subtract.")
        sp["demo"] = (24, 4, 6)                 # 24 ÷ 4 = 6 car 4 × 6 = 24
        sp["b_fam"] = [(2, 6, 12), (4, 6, 24), (5, 4, 20), (3, 5, 15),
                       (2, 8, 16), (5, 5, 25)]
        sp["mental"] = ["12÷2", "20÷5", "18÷3", "16÷4", "25÷5", "24÷4"]
        sp["ans_c"] = [6, 4, 6, 4, 5, 6]
        sp["astuce"] = "24 ÷ 4 = 6 car 4 × 6 = 24"
        sp["dictee"] = [("24 ÷ 4", "Twenty-four divided by four", 6),
                        ("20 ÷ 5", "Twenty divided by five", 4),
                        ("15 ÷ 3", "Fifteen divided by three", 5),
                        ("16 ÷ 4", "Sixteen divided by four", 4)]
        sp["p1"] = dict(chip="Problème 1 · Partage équitable",
                        q_en="24 mangoes shared into 4 equal baskets. How "
                             "many in each? into 2 baskets?",
                        q_fr="24 mangues partagées en 4 paniers égaux. "
                             "Combien par panier ? en 2 paniers ?",
                        share=(24, 4), unite="paniers")
        assert 24 % 4 == 0 and 24 // 4 == 6 and 24 % 2 == 0 and 24 // 2 == 12
        sp["problemes"] = [
            ("Partage", "45 billes en 5 sacs égaux. Par sac ?",
             "45 marbles into 5 equal bags.", "billes", 9),
            ("Inverse", "4 × 6 = 24, donc 24 ÷ 4 = ?",
             "4 × 6 = 24, so 24 ÷ 4 = ?", "réponse", 6),
            ("Deux étapes", "20 cartes en 4 parts, puis 3 de plus.",
             "20 cards in 4 shares, then 3 more.", "cartes", 8),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 45 ; table de 5 donne 9 ; pose 9 à gauche, "
            "soustrais 45.",
            "Aide · Help : 24 ÷ 4 : 4 × 6 = 24 ; pose 6 à gauche, "
            "soustrais 24.",
            "Aide · Help : 20 ÷ 4 = 5 ; + 3 = 8 · partage, puis plus.",
        ]
        sp["defi"] = ("", "× 4", 24, 6)
        assert 6 * 4 == 24
        sp["h_t1"] = "1 · Partage 24 objets en 4 groupes égaux."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("8÷2", 4), ("10÷5", 2), ("12÷3", 4), ("14÷2", 7),
                    ("15÷3", 5), ("16÷4", 4), ("20÷4", 5), ("25÷5", 5),
                    ("24÷4", 6), ("27÷3", 9), ("21÷3", 7), ("35÷5", 7)]
        sp["h_pb"] = [
            ("Partage", "18 billes en 2 sacs égaux : par sac ?",
             "18 marbles into 2 equal bags.", "billes", 9),
            ("Partage", "20 craies en 4 boîtes égales : par boîte ?",
             "20 chalks into 4 equal boxes.", "craies", 5),
            ("Inverse", "4 × 6 = 24, donc 24 ÷ 4 = ?",
             "4 × 6 = 24, so 24 ÷ 4 = ?", "réponse", 6),
            ("Au boulier", "45 mangues en 5 paniers égaux : par panier ?",
             "45 mangoes into 5 equal baskets.", "mangues", 9),
            ("Deux étapes", "15 cartes en 3 parts, puis 2 de plus.",
             "15 cards in 3 shares, then 2 more.", "cartes", 7),
            ("Temps", "14 jours de travail en 2 semaines : par semaine ?",
             "14 working days in 2 weeks.", "jours", 7),
            ("Périmètre", "Un carré a un périmètre de 16 cm : côté ?",
             "Square, perimeter 16 cm.", "cm", 4),
            ("Facteur manquant", "□ × 3 = 15. Quel est le facteur ?",
             "□ × 3 = 15. Find the factor.", "facteur", 5),
            ("Masses", "25 kg de riz en 5 sacs égaux : par sac ?",
             "25 kg of rice into 5 bags.", "kg", 5),
            ("Classe", "20 élèves en 4 groupes : par groupe ?",
             "20 pupils into 4 groups.", "élèves", 5),
        ]
        assert 15 // 3 + 2 == 7 and 16 // 4 == 4 and 45 // 5 == 9
        sp["f"] = [("Je partage en groupes égaux.",
                    "I share into equal groups."),
                   ("Je pose le dividende à droite.",
                    "I set the dividend on the right."),
                   ("Je vérifie avec × : 4 × 6 = 24.",
                    "I check with ×: 4 × 6 = 24."),
                   ("Je trouve « combien dans chaque ».",
                    "I find « how many in each ».")]
    elif S == 7:
        sp["titre"] = ("÷ : l'inverse de ×", "Division: the inverse of ×")
        sp["ligne"] = ("96 ÷ 8 : 9 ≥ 8 : 1 (on saute une tige) ; puis "
                       "16 ≥ 16 : 2. Quotient 12.",
                       "96 ÷ 8: 9 ≥ 8 gives 1 (skip one rod); then 16 gives "
                       "2. Quotient 12.")
        sp["demo"] = (54, 9, 6)                 # 54 ÷ 9 = 6 car 9 × 6 = 54
        sp["demo2"] = (96, 8, 12)               # warizan : 2 chiffres au quotient
        sp["b_fam"] = [(9, 6, 54), (8, 6, 48), (7, 8, 56), (9, 5, 45)]
        sp["mental"] = ["54÷9", "48÷8", "56÷7", "45÷5", "63÷9", "72÷9"]
        sp["ans_c"] = [6, 6, 8, 9, 7, 8]
        sp["astuce"] = "54 ÷ 9 = 6 car 9 × 6 = 54"
        sp["dictee"] = [("54 ÷ 9", "Fifty-four divided by nine", 6),
                        ("48 ÷ 8", "Forty-eight divided by eight", 6),
                        ("56 ÷ 7", "Fifty-six divided by seven", 8),
                        ("72 ÷ 9", "Seventy-two divided by nine", 8)]
        sp["p1"] = dict(chip="Problème 1 · Paquets égaux",
                        q_en="54 cards shared into 9 equal packs. How many "
                             "in each? into 6 packs?",
                        q_fr="54 cartes partagées en 9 paquets égaux. "
                             "Combien par paquet ? en 6 paquets ?",
                        share=(54, 9), unite="paquets")
        assert 54 % 9 == 0 and 54 // 9 == 6 and 54 % 6 == 0 and 54 // 6 == 9
        sp["problemes"] = [
            ("Partage", "63 billes en 7 sacs égaux. Par sac ?",
             "63 marbles into 7 equal bags.", "billes", 9),
            ("Au boulier", "96 billes en 8 sacs égaux. Par sac ?",
             "96 marbles into 8 equal bags.", "billes", 12),
            ("Deux étapes", "56 oranges en 8 paniers, puis 2 mangées.",
             "56 oranges in 8 baskets, then 2 eaten.", "oranges", 5),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 63 ; table de 7 donne 9 ; pose 9 à gauche, "
            "soustrais 63.",
            "Aide · Help : 96 ÷ 8 : 9 ≥ 8 : 1 ; reste 16 : 2, soit 12 · "
            "saute une tige.",
            "Aide · Help : 56 ÷ 8 = 7 ; − 2 = 5 · partage, puis moins.",
        ]
        sp["defi"] = ("96 ÷ ", "", 12, 8)
        assert 96 // 8 == 12
        sp["h_t1"] = "1 · Récite une famille : 9 × 6 = 54, 54 ÷ 9, 54 ÷ 6."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("42÷6", 7), ("54÷9", 6), ("36÷9", 4), ("56÷7", 8),
                    ("63÷9", 7), ("48÷8", 6), ("54÷6", 9), ("72÷9", 8),
                    ("49÷7", 7), ("64÷8", 8), ("45÷9", 5), ("96÷8", 12)]
        sp["h_pb"] = [
            ("Partage", "42 billes en 6 sacs égaux : par sac ?",
             "42 marbles into 6 equal bags.", "billes", 7),
            ("Partage", "63 cartes en 9 paquets : par paquet ?",
             "63 cards into 9 packs.", "cartes", 7),
            ("Inverse", "8 × 6 = 48, donc 48 ÷ 8 = ?",
             "8 × 6 = 48, so 48 ÷ 8 = ?", "réponse", 6),
            ("Au boulier", "96 billes en 8 sacs égaux : par sac ?",
             "96 marbles into 8 equal bags.", "billes", 12),
            ("Deux étapes", "56 cartes en 8 parts, puis 1 de plus.",
             "56 cards in 8 shares, then 1 more.", "cartes", 8),
            ("Temps", "54 pages en 9 jours : par jour ?",
             "54 pages in 9 days.", "pages", 6),
            ("Périmètre", "Un carré a un périmètre de 36 cm : côté ?",
             "Square, perimeter 36 cm.", "cm", 9),
            ("Facteur manquant", "□ × 9 = 63. Quel est le facteur ?",
             "□ × 9 = 63. Find the factor.", "facteur", 7),
            ("Masses", "72 kg en 9 sacs égaux : par sac ?",
             "72 kg into 9 bags.", "kg", 8),
            ("Classe", "54 élèves en 9 groupes : par groupe ?",
             "54 pupils into 9 groups.", "élèves", 6),
        ]
        assert 56 // 8 + 1 == 8 and 96 // 8 == 12 and 54 // 6 == 9
        sp["f"] = [("Chaque × donne deux ÷.",
                    "Every × gives two ÷."),
                   ("Je construis le quotient à gauche.",
                    "I build the quotient on the left."),
                   ("Je fais 96 ÷ 8 au boulier : 12.",
                    "I do 96 ÷ 8 on the abacus: 12."),
                   ("Je vérifie avec × : 8 × 12 = 96.",
                    "I check with ×: 8 × 12 = 96.")]
    elif S == 8:
        sp["titre"] = ("Le point — sens de ÷", "Review — the meaning of ÷")
        sp["ligne"] = ("Avant le bilan : pose, table de ×, quotient à "
                       "gauche, soustrais.",
                       "Before the check-up: set, × table, quotient left, "
                       "subtract.")
        sp["demo"] = (36, 6, 6)
        sp["b_fam"] = [(6, 6, 36), (4, 8, 32), (5, 7, 35), (3, 8, 24)]
        sp["mental"] = ["24÷4", "45÷5", "36÷9", "28÷7", "96÷8", "56÷8"]
        sp["ans_c"] = [6, 9, 4, 4, 12, 7]
        sp["astuce"] = "Le ÷ vérifie le × !"
        sp["dictee"] = [("45 ÷ 5", "Forty-five divided by five", 9),
                        ("28 ÷ 7", "Twenty-eight divided by seven", 4),
                        ("63 ÷ 9", "Sixty-three divided by nine", 7),
                        ("42 ÷ 6", "Forty-two divided by six", 7)]
        sp["p1"] = dict(chip="Problème 1 · Paniers égaux",
                        q_en="36 mangoes shared into 6 equal baskets. How "
                             "many in each? into 9 baskets?",
                        q_fr="36 mangues partagées en 6 paniers égaux. "
                             "Combien par panier ? en 9 paniers ?",
                        share=(36, 6), unite="paniers")
        assert 36 // 6 == 6 and 36 // 9 == 4
        sp["problemes"] = [
            ("Partage", "24 mangues en 4 paniers. Par panier ?",
             "24 mangoes into 4 baskets.", "mangues", 6),
            ("Au boulier", "96 cartes en 8 paquets. Par paquet ?",
             "96 cards into 8 packs.", "cartes", 12),
            ("Deux étapes", "45 oranges en 5 paniers, puis 3 mangées.",
             "45 oranges in 5 baskets, then 3 eaten.", "oranges", 6),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 24 ; table de 4 donne 6 ; pose 6 à gauche, "
            "soustrais 24.",
            "Aide · Help : 96 ÷ 8 : 9 ≥ 8 : 1 ; reste 16 : 2 · quotient 12.",
            "Aide · Help : 45 ÷ 5 = 9 ; − 3 = 6 · partage, puis moins.",
        ]
        sp["defi"] = ("", "× 6", 42, 7)
        assert 7 * 6 == 42
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("12÷4", 3), ("15÷5", 3), ("24÷6", 4), ("28÷7", 4),
                    ("36÷6", 6), ("42÷7", 6), ("45÷9", 5), ("54÷6", 9),
                    ("56÷8", 7), ("63÷7", 9), ("72÷8", 9), ("96÷8", 12)]
        sp["h_pb"] = [
            ("Partage", "24 mangues en 4 paniers : par panier ?",
             "24 mangoes into 4 baskets.", "mangues", 6),
            ("Partage", "35 billes en 5 sacs : par sac ?",
             "35 marbles into 5 bags.", "billes", 7),
            ("Inverse", "7 × 8 = 56, donc 56 ÷ 7 = ?",
             "7 × 8 = 56, so 56 ÷ 7 = ?", "réponse", 8),
            ("Au boulier", "96 cartes en 8 paquets : par paquet ?",
             "96 cards into 8 packs.", "cartes", 12),
            ("Deux étapes", "45 oranges en 5 paniers, puis 3 mangées.",
             "45 oranges in 5 baskets, then 3 eaten.", "oranges", 6),
            ("Temps", "63 pages en 9 jours : par jour ?",
             "63 pages in 9 days.", "pages", 7),
            ("Périmètre", "Un carré a un périmètre de 28 cm : côté ?",
             "Square, perimeter 28 cm.", "cm", 7),
            ("Facteur manquant", "□ × 6 = 48. Quel est le facteur ?",
             "□ × 6 = 48. Find the factor.", "facteur", 8),
            ("Masses", "40 kg en 5 sacs égaux : par sac ?",
             "40 kg into 5 bags.", "kg", 8),
            ("Classe", "36 élèves en 4 groupes : par groupe ?",
             "36 pupils into 4 groups.", "élèves", 9),
        ]
        assert 45 // 5 - 3 == 6 and 28 // 4 == 7 and 96 // 8 == 12
        sp["f"] = None
        sp["f_tag"] = "Sens de ÷, tables 2–9 · 1 pt each"
        sp["eval"] = [("24÷4", 6), ("45÷5", 9), ("42÷6", 7), ("36÷9", 4),
                      ("96÷8", 12), ("28÷7", 4), ("63÷9", 7), ("32÷8", 4)]
    elif S == 9:
        sp["titre"] = ("Tables de division 2–5", "Division facts 2–5")
        sp["ligne"] = ("Table de × à l'envers : 32 ÷ 4, la table de 4 "
                       "donne 8.",
                       "The × table reversed: 32 ÷ 4, the 4-times table "
                       "gives 8.")
        sp["demo"] = (32, 4, 8)                 # 32 ÷ 4 = 8 car 4 × 8 = 32
        sp["b_fam"] = [(3, 6, 18), (4, 7, 28), (5, 6, 30), (2, 9, 18),
                       (4, 6, 24), (5, 9, 45)]
        sp["mental"] = ["18÷3", "28÷4", "30÷5", "36÷4", "21÷7", "16÷2"]
        sp["ans_c"] = [6, 7, 6, 9, 3, 8]
        sp["astuce"] = "32 ÷ 4 = 8 car 4 × 8 = 32"
        sp["dictee"] = [("18 ÷ 3", "Eighteen divided by three", 6),
                        ("30 ÷ 5", "Thirty divided by five", 6),
                        ("28 ÷ 4", "Twenty-eight divided by four", 7),
                        ("36 ÷ 4", "Thirty-six divided by four", 9)]
        sp["p1"] = dict(chip="Problème 1 · Sacs égaux",
                        q_en="35 beads shared into 5 equal bags. How many "
                             "in each? into 7 bags?",
                        q_fr="35 billes partagées en 5 sacs égaux. "
                             "Combien par sac ? en 7 sacs ?",
                        share=(35, 5), unite="sacs")
        assert 35 // 5 == 7 and 35 // 7 == 5
        sp["problemes"] = [
            ("Partage", "16 billes en 2 sacs égaux. Par sac ?",
             "16 marbles into 2 equal bags.", "billes", 8),
            ("Inverse", "9 × 3 = 27, donc 27 ÷ 9 = ?",
             "9 × 3 = 27, so 27 ÷ 9 = ?", "réponse", 3),
            ("Deux étapes", "32 cartes en 4 parts, puis 5 de plus.",
             "32 cards in 4 shares, then 5 more.", "cartes", 13),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 16 ; table de 2 donne 8 ; pose 8 à gauche, "
            "soustrais 16.",
            "Aide · Help : 27 ÷ 9 : 9 × 3 = 27 ; pose 3 à gauche, "
            "soustrais 27.",
            "Aide · Help : 32 ÷ 4 = 8 ; + 5 = 13 · partage, puis plus.",
        ]
        sp["defi"] = ("45 ÷ ", "", 9, 5)
        assert 45 // 5 == 9
        sp["h_t1"] = "1 · Récite les tables de ÷ de 2 à 5."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("6÷2", 3), ("9÷3", 3), ("12÷4", 3), ("15÷5", 3),
                    ("16÷2", 8), ("18÷3", 6), ("20÷5", 4), ("24÷3", 8),
                    ("28÷4", 7), ("30÷5", 6), ("36÷4", 9), ("45÷9", 5)]
        sp["h_pb"] = [
            ("Partage", "16 billes en 2 sacs égaux : par sac ?",
             "16 marbles into 2 equal bags.", "billes", 8),
            ("Partage", "30 crayons en 5 trousses : par trousse ?",
             "30 pencils into 5 cases.", "crayons", 6),
            ("Inverse", "9 × 3 = 27, donc 27 ÷ 9 = ?",
             "9 × 3 = 27, so 27 ÷ 9 = ?", "réponse", 3),
            ("Au boulier", "36 mangues en 4 paniers : par panier ?",
             "36 mangoes into 4 baskets.", "mangues", 9),
            ("Deux étapes", "21 cartes en 3 parts, puis 4 de plus.",
             "21 cards in 3 shares, then 4 more.", "cartes", 11),
            ("Temps", "28 pages en 4 jours : par jour ?",
             "28 pages in 4 days.", "pages", 7),
            ("Périmètre", "Un carré a un périmètre de 20 cm : côté ?",
             "Square, perimeter 20 cm.", "cm", 5),
            ("Facteur manquant", "□ × 4 = 32. Quel est le facteur ?",
             "□ × 4 = 32. Find the factor.", "facteur", 8),
            ("Masses", "30 kg en 5 sacs égaux : par sac ?",
             "30 kg into 5 bags.", "kg", 6),
            ("Classe", "25 élèves en 5 groupes : par groupe ?",
             "25 pupils into 5 groups.", "élèves", 5),
        ]
        assert 21 // 3 + 4 == 11 and 36 // 4 == 9 and 16 // 2 == 8
        sp["f"] = [("Je connais mes tables de ÷ de 2 à 5.",
                    "I know my division facts 2 to 5."),
                   ("Je lis la table de × à l'envers.",
                    "I read the × table backwards."),
                   ("Je fais 32 ÷ 4 au boulier : 8.",
                    "I do 32 ÷ 4 on the abacus: 8."),
                   ("Je vérifie avec × : 4 × 8 = 32.",
                    "I check with ×: 4 × 8 = 32.")]
    elif S == 10:
        sp["titre"] = ("Tables de division 6–9", "Division facts 6–9")
        sp["ligne"] = ("78 ÷ 6 : 7 ≥ 6 : 1 (on saute une tige) ; puis "
                       "18 ≥ 18 : 3. Quotient 13.",
                       "78 ÷ 6: 7 ≥ 6 gives 1 (skip one rod); then 18 gives "
                       "3. Quotient 13.")
        sp["demo"] = (63, 9, 7)                 # 63 ÷ 9 = 7 car 9 × 7 = 63
        sp["demo2"] = (78, 6, 13)               # warizan : 2 chiffres au quotient
        sp["b_fam"] = [(9, 8, 72), (8, 7, 56), (6, 9, 54), (9, 9, 81)]
        sp["mental"] = ["72÷8", "63÷7", "54÷9", "81÷9", "78÷6", "48÷6"]
        sp["ans_c"] = [9, 9, 6, 9, 13, 8]
        sp["astuce"] = "63 ÷ 9 = 7 car 9 × 7 = 63"
        sp["dictee"] = [("72 ÷ 8", "Seventy-two divided by eight", 9),
                        ("49 ÷ 7", "Forty-nine divided by seven", 7),
                        ("54 ÷ 6", "Fifty-four divided by six", 9),
                        ("81 ÷ 9", "Eighty-one divided by nine", 9)]
        sp["p1"] = dict(chip="Problème 1 · Casiers égaux",
                        q_en="72 eggs shared into 9 equal crates. How many "
                             "in each? into 8 crates?",
                        q_fr="72 œufs partagés en 9 casiers égaux. "
                             "Combien par casier ? en 8 casiers ?",
                        share=(72, 9), unite="casiers")
        assert 72 // 9 == 8 and 72 // 8 == 9
        sp["problemes"] = [
            ("Partage", "54 billes en 6 sacs égaux. Par sac ?",
             "54 marbles into 6 equal bags.", "billes", 9),
            ("Au boulier", "78 mangues en 6 paniers. Par panier ?",
             "78 mangoes into 6 baskets.", "mangues", 13),
            ("Deux étapes", "63 oranges en 9 paniers, puis 4 mangées.",
             "63 oranges in 9 baskets, then 4 eaten.", "oranges", 3),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 54 ; table de 6 donne 9 ; pose 9 à gauche, "
            "soustrais 54.",
            "Aide · Help : 78 ÷ 6 : 7 ≥ 6 : 1 ; reste 18 : 3 · quotient 13.",
            "Aide · Help : 63 ÷ 9 = 7 ; − 4 = 3 · partage, puis moins.",
        ]
        sp["defi"] = ("", "× 9", 72, 8)
        assert 8 * 9 == 72
        sp["h_t1"] = "1 · Récite les tables de ÷ de 6 à 9."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("42÷7", 6), ("48÷6", 8), ("54÷9", 6), ("56÷8", 7),
                    ("63÷9", 7), ("72÷8", 9), ("72÷9", 8), ("81÷9", 9),
                    ("64÷8", 8), ("45÷5", 9), ("54÷6", 9), ("78÷6", 13)]
        sp["h_pb"] = [
            ("Partage", "54 billes en 6 sacs égaux : par sac ?",
             "54 marbles into 6 equal bags.", "billes", 9),
            ("Partage", "72 cartes en 9 paquets : par paquet ?",
             "72 cards into 9 packs.", "cartes", 8),
            ("Inverse", "9 × 9 = 81, donc 81 ÷ 9 = ?",
             "9 × 9 = 81, so 81 ÷ 9 = ?", "réponse", 9),
            ("Au boulier", "78 mangues en 6 paniers : par panier ?",
             "78 mangoes into 6 baskets.", "mangues", 13),
            ("Deux étapes", "63 oranges en 9 paniers, puis 4 mangées.",
             "63 oranges in 9 baskets, then 4 eaten.", "oranges", 3),
            ("Temps", "64 pages en 8 jours : par jour ?",
             "64 pages in 8 days.", "pages", 8),
            ("Périmètre", "Un carré a un périmètre de 48 cm : côté ?",
             "Square, perimeter 48 cm.", "cm", 12),
            ("Facteur manquant", "□ × 7 = 56. Quel est le facteur ?",
             "□ × 7 = 56. Find the factor.", "facteur", 8),
            ("Masses", "81 kg en 9 sacs égaux : par sac ?",
             "81 kg into 9 bags.", "kg", 9),
            ("Classe", "48 élèves en 6 groupes : par groupe ?",
             "48 pupils into 6 groups.", "élèves", 8),
        ]
        assert 63 // 9 - 4 == 3 and 48 // 4 == 12 and 78 // 6 == 13
        sp["f"] = [("Je connais mes tables de ÷ de 6 à 9.",
                    "I know my division facts 6 to 9."),
                   ("Je fais 78 ÷ 6 = 13 au boulier.",
                    "I do 78 ÷ 6 = 13 on the abacus."),
                   ("Je saute une tige quand le chiffre est plus grand.",
                    "I skip a rod when the digit is bigger."),
                   ("Je vérifie avec × : 6 × 13 = 78.",
                    "I check with ×: 6 × 13 = 78.")]
    else:  # 11
        sp["titre"] = ("Le point — tables de ÷", "Review — division facts")
        sp["ligne"] = ("Toutes les tables de ÷ : la table de × donne la "
                       "réponse.",
                       "All the ÷ facts: the × table gives the answer.")
        sp["demo"] = (48, 8, 6)
        sp["b_fam"] = [(7, 7, 49), (8, 8, 64), (6, 8, 48), (9, 6, 54)]
        sp["mental"] = ["42÷6", "72÷9", "96÷8", "84÷7", "64÷8", "45÷9"]
        sp["ans_c"] = [7, 8, 12, 12, 8, 5]
        sp["astuce"] = "Le × donne le ÷ !"
        sp["dictee"] = [("96 ÷ 8", "Ninety-six divided by eight", 12),
                        ("84 ÷ 7", "Eighty-four divided by seven", 12),
                        ("72 ÷ 9", "Seventy-two divided by nine", 8),
                        ("45 ÷ 9", "Forty-five divided by nine", 5)]
        sp["p1"] = dict(chip="Problème 1 · Paquets égaux",
                        q_en="60 cards shared into 6 equal packs. How many "
                             "in each? into 10 packs?",
                        q_fr="60 cartes partagées en 6 paquets égaux. "
                             "Combien par paquet ? en 10 paquets ?",
                        share=(60, 6), unite="paquets")
        assert 60 // 6 == 10 and 60 // 10 == 6
        sp["problemes"] = [
            ("Partage", "36 billes en 4 sacs égaux. Par sac ?",
             "36 marbles into 4 equal bags.", "billes", 9),
            ("Au boulier", "84 billes en 7 sacs égaux. Par sac ?",
             "84 marbles into 7 equal bags.", "billes", 12),
            ("Deux étapes", "56 oranges en 7 paniers, puis 5 mangées.",
             "56 oranges in 7 baskets, then 5 eaten.", "oranges", 3),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 36 ; table de 4 donne 9 ; pose 9 à gauche, "
            "soustrais 36.",
            "Aide · Help : 84 ÷ 7 : 8 ≥ 7 : 1 ; reste 14 : 2 · quotient 12.",
            "Aide · Help : 56 ÷ 7 = 8 ; − 5 = 3 · partage, puis moins.",
        ]
        sp["defi"] = ("72 ÷ ", "", 9, 8)
        assert 72 // 8 == 9
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("24÷3", 8), ("32÷4", 8), ("40÷5", 8), ("42÷6", 7),
                    ("49÷7", 7), ("56÷7", 8), ("63÷9", 7), ("72÷9", 8),
                    ("81÷9", 9), ("96÷8", 12), ("84÷7", 12), ("90÷9", 10)]
        sp["h_pb"] = [
            ("Partage", "36 billes en 4 sacs égaux : par sac ?",
             "36 marbles into 4 equal bags.", "billes", 9),
            ("Partage", "81 cartes en 9 paquets : par paquet ?",
             "81 cards into 9 packs.", "cartes", 9),
            ("Inverse", "6 × 7 = 42, donc 42 ÷ 6 = ?",
             "6 × 7 = 42, so 42 ÷ 6 = ?", "réponse", 7),
            ("Au boulier", "84 billes en 7 sacs égaux : par sac ?",
             "84 marbles into 7 equal bags.", "billes", 12),
            ("Deux étapes", "56 oranges en 7 paniers, puis 5 mangées.",
             "56 oranges in 7 baskets, then 5 eaten.", "oranges", 3),
            ("Temps", "96 pages en 8 jours : par jour ?",
             "96 pages in 8 days.", "pages", 12),
            ("Périmètre", "Un carré a un périmètre de 44 cm : côté ?",
             "Square, perimeter 44 cm.", "cm", 11),
            ("Facteur manquant", "□ × 8 = 96. Quel est le facteur ?",
             "□ × 8 = 96. Find the factor.", "facteur", 12),
            ("Masses", "90 kg en 9 sacs égaux : par sac ?",
             "90 kg into 9 bags.", "kg", 10),
            ("Classe", "63 élèves en 9 groupes : par groupe ?",
             "63 pupils into 9 groups.", "élèves", 7),
        ]
        assert 56 // 7 - 5 == 3 and 44 // 4 == 11 and 84 // 7 == 12
        sp["f"] = None
        sp["f_tag"] = "Tables de division 2–9 · 1 pt each"
        sp["eval"] = [("56÷7", 8), ("54÷9", 6), ("48÷6", 8), ("45÷5", 9),
                      ("72÷8", 9), ("96÷8", 12), ("35÷7", 5), ("64÷8", 8)]
    # --- vérifications transversales
    for lbl, v in sp["hw"]:
        assert len(sp["hw"]) == 12
        a, b = [int(t) for t in lbl.split("÷")]
        assert a % b == 0 and a // b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        a, b = [int(t) for t in m.split("÷")]
        assert a % b == 0 and a // b == v, m
    for lbl, v in sp.get("eval", []):
        a, b = [int(t) for t in lbl.split("÷")]
        assert a % b == 0 and a // b == v, lbl
    for a, b, p in sp["b_fam"]:
        assert a * b == p and p // a == b and p // b == a
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10
    _t, _d, _q = sp["demo"]
    assert _t % _d == 0 and _t // _d == _q
    if "demo2" in sp:
        _t, _d, _q = sp["demo2"]
        assert _t % _d == 0 and _t // _d == _q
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
    """Mini-démo warizan UCMAS : [dividende] →(chip)→ [quotient à gauche]."""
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


def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    total, groups, quot = sp["demo"]
    y = consigne(c, x0, y,
                 f"Share {total} into {groups} equal groups. Abacus: set "
                 f"{total}, ×{groups} table gives {quot}, subtract.",
                 f"Partager {total} en {groups} groupes égaux. Boulier : "
                 f"pose {total}, table de {groups} donne {quot}, soustrais.",
                 largeur, taille=11.5)
    y -= 1.0 * mm
    if S in (6, 9):
        # rangée : partage dessiné (gauche) + warizan au boulier (droite)
        gh = 12 * mm
        fw, fh = 26 * mm, 12 * mm
        chip_txt = f"÷ {groups} · − {groups * quot}"
        chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
        strip_w = 2 * fw + 10 * mm + chw
        label_w = 12 * mm
        gap_g = 4 * mm
        zone_b = largeur - strip_w - 7 * mm - label_w
        gw = (zone_b - (groups - 1) * gap_g) / groups
        assert gw >= 17 * mm, f"boîtes trop étroites : {gw / mm:.1f} mm"
        for g in range(groups):
            gx = x0 + label_w + g * (gw + gap_g)
            rrect(c, gx, y - gh, gw, gh, 1.8, fill=BLANC, stroke=ACC, lw=0.9)
            step = min(4.6 * mm, (gw - 6 * mm) / quot)
            x_dots = gx + (gw - (quot - 1) * step) / 2
            for d in range(quot):
                circle(c, x_dots + d * step, y - gh / 2, 1.5 * mm, fill=ACC)
            text(c, gx + gw / 2, y - gh - 3.6 * mm, f"{quot}",
                 "Nunito-Bold", 9.5, MUTED, align="c")
        text(c, x0 + 0.5 * mm, y - gh / 2 - 1.4 * mm, f"{total} ·",
             "Nunito-ExtraBold", 11, INK)
        assert strip_warizan(c, x1 - strip_w, y, total, 3, 100 * quot,
                             f"{total} : dividende", f"{quot} : quotient",
                             chip_txt, fw, fh) <= strip_w + 0.5
        y_eq = y - gh - 9.4 * mm
        t1 = f"{total} ÷ {groups} = {quot}"
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        t2 = f"car {groups} × {quot} = {total}"
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        y = y_eq - 6.4 * mm
    elif S in (7, 10):
        # deux mini-démos warizan : quotient 1 chiffre puis 2 chiffres
        fw, fh = 26 * mm, 12 * mm
        d_total, d_groups, d_quot = sp["demo"]
        t_total, t_div, t_quot = sp["demo2"]
        w1 = strip_warizan(c, x0, y, d_total, 3, 100 * d_quot,
                           f"{d_total} : dividende",
                           f"{d_quot} : quotient à gauche",
                           f"÷ {d_groups}", fw, fh)
        w2 = strip_warizan(c, x0 + w1 + 6 * mm, y, t_total, 4, t_quot * 100,
                           f"{t_total} : dividende",
                           f"{t_quot} : quotient (2 puis 1)",
                           f"÷ {t_div}", fw, fh)
        assert w1 + 6 * mm + w2 <= largeur, "démos warizan trop larges"
        y_eq = y - fh - 9.4 * mm
        t1 = f"{d_total} ÷ {d_groups} = {d_quot}"
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        t2 = f"car {d_groups} × {d_quot} = {d_total} · chaque × donne deux ÷"
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        assert x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm + \
            tw(t2, "Nunito-ExtraBold", 12.5) <= x1
        y = y_eq - 6.4 * mm
    else:
        # séance « point » : une démo warizan + équation
        fw, fh = 26 * mm, 12 * mm
        chip_txt = f"÷ {groups} · − {groups * quot}"
        chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
        strip_w = 2 * fw + 10 * mm + chw
        strip_warizan(c, x0 + (largeur - strip_w) / 2, y, total, 3,
                      100 * quot, f"{total} : dividende",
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
    if S in (6, 9):
        y = consigne(c, x0, y,
                     "Write the quotient. Check with × on the abacus.",
                     "Écris le quotient. Vérifie avec × au boulier.",
                     largeur, taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        for i, (a, b, prod) in enumerate(sp["b_fam"]):
            cx = x0 + (i % 3) * col3
            yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            lead = f"{prod} ÷ {a} ="
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 12, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, bx, yy - 1.9 * mm, 8 * mm, 6.6 * mm, fill=BLANC)
            if corrige:
                rep(c, bx + 4 * mm, yy + 0.6 * mm, str(b), 10.5)
            text(c, bx + 10 * mm, yy, f"car {a} × {b} = {prod}",
                 "Nunito", 8.5, MUTED)
            assert cx + 4 * mm + tw(lead, "Nunito-Bold", 12) + 1 * mm + \
                10 * mm + tw(f"car {a} × {b} = {prod}", "Nunito", 8.5) <= \
                cx + col3 - 1 * mm, f"B déborde S{S} : {prod}"
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    else:
        y = consigne(c, x0, y,
                     "Each product gives two divisions. Complete both.",
                     "Chaque produit donne deux divisions. Complète les "
                     "deux.", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (a, b, prod) in enumerate(sp["b_fam"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            lead = f"{a} × {b} = {prod}"
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11.5, INK)
            tx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11.5) + 2 * mm
            for a2, b2 in [(prod, a), (prod, b)]:
                lbl = f"{a2} ÷ {b2} ="
                text(c, tx, yy, lbl, "Nunito-Bold", 10.5, INK)
                tx += tw(lbl, "Nunito-Bold", 10.5) + 1 * mm
                boite_reponse(c, tx, yy - 1.9 * mm, 7 * mm, 6.2 * mm,
                              fill=BLANC)
                if corrige:
                    rep(c, tx + 3.5 * mm, yy + 0.6 * mm,
                        str(a2 // b2), 9.5)
                tx += 9 * mm
            assert tx <= cx + col2 - 6 * mm, f"déborde B : {prod}"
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

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.3 * mm
    e_en, e_fr = sp.get("e_consigne",
                        ("Do each division on your abacus first, then "
                         "write the answer.",
                         "Fais chaque division au boulier d'abord, puis "
                         "écris la réponse."))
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
    total, groups = p1["share"]
    quot = total // groups
    assert total % groups == 0
    lab_w = (16 if groups >= 5 else 10) * mm
    gap_g = (5 if groups <= 4 else 4) * mm
    pw = (largeur - lab_w - (groups - 1) * gap_g) / groups
    ph = 7.6 * mm
    y_p = y - ph
    text(c, x0 + 1 * mm, y_p + ph / 2 - 1.4 * mm, f"{total}",
         "Nunito-ExtraBold", 11, INK)
    for i in range(groups):
        px = x0 + lab_w + i * (pw + gap_g)
        rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
              stroke=HexColor("#B97745"), lw=0.6)
        arc(c, px, y_p + ph * 0.45, pw, ph * 0.75, 0, 180,
            HexColor("#B97745"), 0.8)
        chw_ = tw("?", "Nunito-ExtraBold", 9) + 3.6 * mm
        rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
              2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
        text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, "?",
             "Nunito-ExtraBold", 9, INK, align="c")
        if pw >= 24 * mm:
            text(c, px + pw / 2, y_p - 4.0 * mm, "égaux · equal", "Nunito",
                 8.5, MUTED, align="c")
    if pw < 24 * mm:
        y_p -= 4.6 * mm
        text(c, x0 + lab_w, y_p - 1.0 * mm,
             f"{groups} parts égales · {groups} equal shares",
             "Nunito", 8.5, MUTED)
        y = y_p - 6.0 * mm
    else:
        y = y_p - 10.0 * mm
    rows = [(f"{total} ÷ {groups} =", quot), (f"{total} ÷ {quot} =", groups)]
    assert quot * groups == total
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
        assert bx < x1, f"rows E trop larges S{sp['S']}"
    y = yy - 6.8 * mm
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
    for S in (6, 7, 8, 9, 10, 11):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
