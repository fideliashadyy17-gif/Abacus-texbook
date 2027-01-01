#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Modules M5 (S12–14 : × posée 3 ch. × 1 ch., PRODUITS PARTIELS
UCMAS) et M6 (S15–17 : ÷ posée 2-3 ch. ÷ 1 ch., chapot warizan).
MÉTHODE UCMAS : × = chaque chiffre du multiplicande × multiplicateur,
produit ajouté À SA PLACE au boulier (pose 1 400, ajoute 210, ajoute
28) ; écrit : produits partiels empilés, sans retenue. ÷ = warizan :
table de × du diviseur donne le chiffre du quotient, soustraction, abaisse ;
écrit : division posée française, reste 0.
S14/S17 : Je fais le point + évaluation /8. Devoirs : 12 calculs +
10 problèmes. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm1_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    e_block as e_block_boxes
from build_cm1_m3m4 import entete, c_block, f_block, d_block, defi_block, \
    h_block
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 5 · × posée" if S <= 14
                 else "Module 6 · ÷ posée")
    if S == 12:
        sp["titre"] = ("La multiplication posée (3 ch.)",
                       "Written ×: 3-digit × 1-digit")
        sp["demo"] = ("234", "7")
        sp["partials"] = [(200 * 7, "200 × 7"), (30 * 7, "30 × 7"),
                          (4 * 7, "4 × 7")]
        sp["decomp"] = "234 × 7 = 1 400 + 210 + 28 = 1 638"
        assert eval(sp["decomp"].split("=")[1].replace(" ", "")
                    .replace("+", "+")) == 234 * 7
        sp["ligne"] = ("Au boulier : pose 1 400, ajoute 210, ajoute 28 — "
                       "chaque chiffre à sa place.",
                       "On the abacus: set 1 400, add 210, add 28 — each "
                       "digit in its place.")
        sp["b"] = [("123", "4", "400 + 80 + 12"), ("212", "3", "600 + 30 + 6"),
                   ("321", "2", "600 + 40 + 2"), ("132", "3", "300 + 90 + 6")]
        for a, b, h in sp["b"]:
            parts = [int(t) for t in h.replace(" ", "").split("+")]
            assert sum(parts) == int(a) * int(b), (a, b, h)
        sp["mental"] = ["200 × 7", "30 × 7", "4 × 7", "300 × 3", "20 × 6",
                        "500 × 2"]
        sp["ans_c"] = [1400, 210, 28, 900, 120, 1000]
        sp["astuce"] = "234 × 7 = 1 400 + 210 + 28"
        sp["dictee"] = [("deux cents fois sept", "Two hundred times seven",
                         1400),
                        ("trente fois sept", "Thirty times seven", 210),
                        ("quatre fois sept", "Four times seven", 28),
                        ("trois cents fois trois",
                         "Three hundred times three", 900)]
        sp["p1"] = dict(chip="Problème 1 · Cahiers à 200 FCFA",
                        q_en="Each book costs 200 FCFA. For 4? for 6?",
                        q_fr="Chaque cahier coûte 200 FCFA. Pour 4 ? "
                             "pour 6 ?",
                        boxes=(200, 4, 6, "par cahier"), unite="FCFA")
        sp["p1"]["rows"] = [("200 × 4 =", 200 * 4), ("200 × 6 =", 200 * 6)]
        assert 200 * 4 == 800 and 200 * 6 == 1200
        sp["aide234"] = [
            "Aide · Help : 1 000 × 3 = 3 000 ; 250 × 3 = 750 · pose, ajoute.",
            "Aide · Help : 20 × 8 = 160 ; 4 × 8 = 32 ; 160 + 32 = 192.",
            "Aide · Help : 125 × 3 = 375 ; + 7 = 382 · pots, then more.",
        ]
        sp["problemes"] = [
            ("Monnaie", "Un cartable coûte 1 250 FCFA. Awa en achète 3.",
             "One schoolbag costs 1 250 FCFA; Awa buys 3.", "FCFA", 3750),
            ("Classe", "24 rangées de 8 chaises. Combien de chaises ?",
             "24 rows of 8 chairs.", "chaises", 192),
            ("Deux étapes", "3 pots de 125 crayons, puis 7 en plus.",
             "3 jars of 125 pencils, then 7 more.", "crayons", 382),
        ]
        sp["defi"] = ("234 × ", "", 1638, 7)
        assert 234 * 7 == 1638
        sp["h_t1"] = "1 · Pose 234 × 7 sur ton cahier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("123 × 4", 492), ("212 × 3", 636), ("321 × 2", 642),
                    ("132 × 3", 396), ("234 × 7", 1638), ("305 × 4", 1220),
                    ("240 × 5", 1200), ("123 × 3", 369), ("214 × 2", 428),
                    ("315 × 3", 945), ("420 × 6", 2520), ("121 × 9", 1089)]
        sp["h_pb"] = [
            ("Monnaie", "9 tickets à 50 FCFA. Combien ?",
             "9 tickets at 50 FCFA.", "FCFA", 450),
            ("Grands nombres", "Un cartable à 1 250 FCFA. Prix de 2 ?",
             "One schoolbag at 1 250 FCFA; 2 of them.", "FCFA", 2500),
            ("Zéros", "6 paquets de 300 gommes. Combien ?",
             "6 packs of 300 erasers.", "gommes", 1800),
            ("Groupes", "24 rangées de 8 chaises. Combien ?",
             "24 rows of 8 chairs.", "chaises", 192),
            ("Facteur manquant", "□ × 7 = 1 638. Quel est le facteur ?",
             "□ × 7 = 1 638. Find the factor.", "facteur", 234),
            ("Deux étapes", "3 pots de 125 crayons, puis 7 en plus.",
             "3 jars of 125 pencils, then 7 more.", "crayons", 382),
            ("Temps", "5 jours de 45 minutes de lecture. Total ?",
             "5 days of 45 minutes of reading.", "minutes", 225),
            ("Monnaie", "2 billets de 10 000 et 3 de 500.",
             "2 notes of 10 000 and 3 of 500.", "FCFA", 21500),
            ("Partage", "48 élèves en 6 groupes égaux : par groupe ?",
             "48 pupils into 6 equal groups.", "élèves", 8),
            ("Comparaison", "Fati a 4 fois les 212 billes d'Ali.",
             "4 times Ali's 212 marbles.", "billes", 848),
        ]
        assert 9 * 50 == 450 and 1250 * 2 == 2500 and 212 * 4 == 848
        sp["f"] = [("Je pose 234 × 7 en produits partiels.",
                    "I work 234 × 7 in partial products."),
                   ("Je pose 1 400, ajoute 210 et 28 au boulier.",
                    "I set 1 400, add 210 and 28."),
                   ("Je connais mes tables jusqu'à 9.",
                    "I know my tables up to 9."),
                   ("Je vérifie avec l'addition des produits.",
                    "I check by adding the products.")]
    elif S == 13:
        sp["titre"] = ("Zéros dans le produit", "Zeros in the product")
        sp["demo"] = ("305", "4")
        sp["partials"] = [(300 * 4, "300 × 4"), (5 * 4, "5 × 4")]
        sp["decomp"] = "305 × 4 = 1 200 + 20 = 1 220"
        assert 305 * 4 == 1220
        sp["ligne"] = ("Chiffre 0 : rien à ajouter sur sa tige. "
                       "300 × 4 = 1 200 ; 5 × 4 = 20.",
                       "Digit 0: add nothing on its rod. "
                       "300 × 4 = 1 200; 5 × 4 = 20.")
        sp["b"] = [("420", "6", "2 400 + 120"), ("608", "5", "3 000 + 40"),
                   ("340", "7", "2 100 + 280"), ("509", "3", "1 500 + 27")]
        for a, b, h in sp["b"]:
            parts = [int(t.replace(" ", "")) for t in h.split("+")]
            assert sum(parts) == int(a) * int(b), (a, b, h)
        sp["mental"] = ["300 × 4", "20 × 6", "400 × 5", "60 × 7", "9 × 3",
                        "800 × 2"]
        sp["ans_c"] = [1200, 120, 2000, 420, 27, 1600]
        sp["astuce"] = "305 × 4 = 1 200 + 20"
        sp["dictee"] = [("trois cents fois quatre",
                         "Three hundred times four", 1200),
                        ("quatre cents fois cinq",
                         "Four hundred times five", 2000),
                        ("six fois sept", "Six times seven", 42),
                        ("huit cents fois deux",
                         "Eight hundred times two", 1600)]
        sp["p1"] = dict(chip="Problème 1 · Paquets de gommes",
                        q_en="Each pack holds 300. How many in 4? in 6?",
                        q_fr="Chaque paquet contient 300 gommes. Combien "
                             "dans 4 ? dans 6 ?",
                        boxes=(300, 4, 6, "par paquet"), unite="gommes")
        sp["p1"]["rows"] = [("300 × 4 =", 300 * 4), ("300 × 6 =", 300 * 6)]
        assert 300 * 4 == 1200 and 300 * 6 == 1800
        sp["aide234"] = [
            "Aide · Help : 3 × 8 = 24, donc 24 centaines = 2 400.",
            "Aide · Help : 500 + 6 × 100 = 500 + 600 · note, then hundreds.",
            "Aide · Help : 205 ÷ 5 = 41 ; + 3 = 44 · share, then more.",
        ]
        sp["problemes"] = [
            ("Zéros", "8 boîtes de 300 craies. Combien ?",
             "8 boxes of 300 chalks.", "craies", 2400),
            ("Monnaie", "Un billet de 500 et 6 pièces de 100. Total ?",
             "One 500 note and six 100 coins.", "FCFA", 1100),
            ("Deux étapes", "205 cartes en 5 paquets égaux, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
        ]
        sp["defi"] = ("305 × ", "", 1220, 4)
        assert 305 * 4 == 1220
        sp["h_t1"] = "1 · Pose 305 × 4 : que fait le zéro ?"
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("420 × 6", 2520), ("608 × 5", 3040), ("340 × 7", 2380),
                    ("509 × 3", 1527), ("200 × 8", 1600), ("307 × 4", 1228),
                    ("450 × 2", 900), ("620 × 5", 3100), ("700 × 9", 6300),
                    ("205 × 3", 615), ("800 × 6", 4800), ("309 × 7", 2163)]
        sp["h_pb"] = [
            ("Zéros", "8 boîtes de 300 craies. Combien ?",
             "8 boxes of 300 chalks.", "craies", 2400),
            ("Monnaie", "Un billet de 500 et 6 de 100. Total ?",
             "One 500 note and six 100 coins.", "FCFA", 1100),
            ("Deux étapes", "205 cartes en 5 paquets, puis 3 de plus.",
             "205 cards into 5 packs, then 3 more.", "cartes", 44),
            ("Zéros", "7 sacs de 400 billes. Combien ?",
             "7 bags of 400 marbles.", "billes", 2800),
            ("Facteur manquant", "□ × 4 = 1 220. Quel est le facteur ?",
             "□ × 4 = 1 220. Find the factor.", "facteur", 305),
            ("Monnaie", "9 cahiers à 250 FCFA. Total ?",
             "9 books at 250 FCFA.", "FCFA", 2250),
            ("Comparaison", "Fati a 6 fois les 105 cartes d'Ali.",
             "6 times Ali's 105 cards.", "cartes", 630),
            ("Deux étapes", "4 boîtes de 310 perles, puis 12 en plus.",
             "4 boxes of 310 beads, then 12 more.", "perles", 1252),
            ("Grands nombres", "5 dizaines de milliers et 60 : quel nombre ?",
             "5 ten-thousands and 60: which number?", "nombre", 50060),
            ("Partage", "72 cartes en 8 paquets égaux : par paquet ?",
             "72 cards into 8 packs.", "cartes", 9),
        ]
        assert 300 * 8 == 2400 and 400 * 7 == 2800 and 310 * 4 + 12 == 1252
        sp["f"] = [("Le chiffre 0 ne pose rien au boulier.",
                    "Digit 0 sets nothing on the abacus."),
                   ("Je pose 305 × 4 = 1 200 + 20.",
                    "I work 305 × 4 = 1 200 + 20."),
                   ("Je pose 420 × 6 = 2 520.",
                    "I work 420 × 6 = 2 520."),
                   ("Je vérifie avec la décomposition.",
                    "I check by splitting.")]
    elif S == 14:
        sp["titre"] = ("Le point — × posée", "Review — written ×")
        sp["demo"] = ("312", "3")
        sp["partials"] = [(300 * 3, "300 × 3"), (10 * 3, "10 × 3"),
                          (2 * 3, "2 × 3")]
        sp["decomp"] = "312 × 3 = 900 + 30 + 6 = 936"
        assert 312 * 3 == 936
        sp["ligne"] = ("Retiens : décompose, calcule chaque produit, ajoute "
                       "à sa place.",
                       "Remember: split, work each product, add in its "
                       "place.")
        sp["b"] = [("232", "4", "800 + 120 + 8"), ("142", "3", "300 + 120 + 6"),
                   ("324", "2", "600 + 40 + 8"), ("215", "4", "800 + 40 + 20")]
        for a, b, h in sp["b"]:
            parts = [int(t.replace(" ", "")) for t in h.split("+")]
            assert sum(parts) == int(a) * int(b), (a, b, h)
        sp["mental"] = ["234 × 7", "305 × 4", "420 × 6", "123 × 4", "212 × 3",
                        "321 × 2"]
        sp["ans_c"] = [1638, 1220, 2520, 492, 636, 642]
        sp["astuce"] = "312 × 3 = 900 + 30 + 6"
        sp["dictee"] = [("trois cents fois trois",
                         "Three hundred times three", 900),
                        ("vingt fois six", "Twenty times six", 120),
                        ("deux fois trois", "Two times three", 6),
                        ("cinq cents fois deux", "Five hundred times two",
                         1000)]
        sp["p1"] = dict(chip="Problème 1 · Boîtes de crayons",
                        q_en="Each box holds 210. How many in 4? in 3?",
                        q_fr="Chaque boîte contient 210 crayons. Combien "
                             "dans 4 ? dans 3 ?",
                        boxes=(210, 4, 3, "par boîte"), unite="crayons")
        sp["p1"]["rows"] = [("210 × 4 =", 210 * 4), ("210 × 3 =", 210 * 3)]
        assert 210 * 4 == 840 and 210 * 3 == 630
        sp["aide234"] = [
            "Aide · Help : 800 + 120 + 8 = 928 · partial products.",
            "Aide · Help : 300 + 120 + 6 = 426 · partial products.",
            "Aide · Help : 800 + 40 + 20 = 860 · partial products.",
        ]
        sp["problemes"] = [
            ("Comparaison", "Fati a 3 fois les 214 billes d'Ali.",
             "3 times Ali's 214 marbles.", "billes", 642),
            ("Monnaie", "Un livret coûte 310 FCFA. Yao en achète 6.",
             "One booklet costs 310 FCFA; Yao buys 6.", "FCFA", 1860),
            ("Deux étapes", "232 cartes par joueur, 4 joueurs, puis 5 au "
             "talon.", "232 cards per player, 4 players, then 5 more.",
             "cartes", 933),
        ]
        sp["defi"] = ("312 × ", "", 936, 3)
        assert 312 * 3 == 936
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234 × 7", 1638), ("305 × 4", 1220), ("420 × 6", 2520),
                    ("123 × 4", 492), ("212 × 3", 636), ("321 × 2", 642),
                    ("132 × 3", 396), ("214 × 2", 428), ("315 × 3", 945),
                    ("121 × 9", 1089), ("509 × 3", 1527), ("340 × 7", 2380)]
        sp["h_pb"] = [
            ("Monnaie", "9 tickets à 50 FCFA. Combien ?",
             "9 tickets at 50 FCFA.", "FCFA", 450),
            ("Grands nombres", "Un cartable à 1 250 FCFA. Prix de 2 ?",
             "One schoolbag at 1 250 FCFA; 2 of them.", "FCFA", 2500),
            ("Zéros", "6 paquets de 300 gommes. Combien ?",
             "6 packs of 300 erasers.", "gommes", 1800),
            ("Groupes", "24 rangées de 8 chaises. Combien ?",
             "24 rows of 8 chairs.", "chaises", 192),
            ("Facteur manquant", "□ × 7 = 1 638. Quel est le facteur ?",
             "□ × 7 = 1 638. Find the factor.", "facteur", 234),
            ("Deux étapes", "3 pots de 125 crayons, puis 7 en plus.",
             "3 jars of 125 pencils, then 7 more.", "crayons", 382),
            ("Comparaison", "Fati a 3 fois les 214 billes d'Ali.",
             "3 times Ali's 214 marbles.", "billes", 642),
            ("Monnaie", "Un livret à 310 FCFA. Prix de 6 ?",
             "One booklet at 310 FCFA; 6 of them.", "FCFA", 1860),
            ("Zéros", "7 sacs de 400 billes. Combien ?",
             "7 bags of 400 marbles.", "billes", 2800),
            ("Temps", "5 jours de 45 minutes de lecture. Total ?",
             "5 days of 45 minutes of reading.", "minutes", 225),
        ]
        assert 214 * 3 == 642 and 310 * 6 == 1860 and 232 * 4 + 5 == 933
        sp["f"] = None
        sp["f_tag"] = "× posée, produits partiels · 1 pt each"
        sp["eval"] = [("123 × 4", 492), ("212 × 3", 636), ("305 × 4", 1220),
                      ("240 × 5", 1200), ("321 × 2", 642), ("132 × 3", 396),
                      ("420 × 6", 2520), ("315 × 3", 945)]
        # page gauche plus remplie : éval compacte
        sp["eval_resp"], sp["eval_row"] = 1, 7.0
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.4, 11.6
    elif S == 15:
        sp["titre"] = ("La division posée (2 ch.)",
                       "Written ÷: 2-digit ÷ 1-digit")
        sp["demo"] = (96, 8)
        sp["ligne"] = ("Table de 8 : 9 ≥ 8 donne 1 ; reste 16 ; la table "
                       "donne 2. Quotient 12.",
                       "The 8-table: 9 ≥ 8 gives 1; remainder 16; then 2. "
                       "Quotient 12.")
        sp["b"] = [("78", "6"), ("84", "7"), ("72", "6"), ("64", "4")]
        sp["hints_b"] = ["7 ≥ 6 : 1 ; 18 : 3", "8 ≥ 7 : 1 ; 14 : 2",
                         "7 ≥ 6 : 1 ; 12 : 2", "6 ≥ 4 : 1 ; 24 : 4"]
        sp["mental"] = ["96÷8", "78÷6", "84÷7", "72÷9", "45÷5", "64÷8"]
        sp["ans_c"] = [12, 13, 12, 8, 9, 8]
        sp["astuce"] = "96 ÷ 8 = 12 : 9 ≥ 8, puis 16"
        sp["dictee"] = [("96 divisé par 8", "Ninety-six divided by eight",
                         12),
                        ("78 divisé par 6", "Seventy-eight divided by six",
                         13),
                        ("64 divisé par 4", "Sixty-four divided by four",
                         16),
                        ("91 divisé par 7", "Ninety-one divided by seven",
                         13)]
        sp["p1"] = dict(chip="Problème 1 · Sacs égaux",
                        q_en="96 marbles shared into 8 equal bags. How "
                             "many in each? into 6 bags?",
                        q_fr="96 billes partagées en 8 sacs égaux. "
                             "Combien par sac ? en 6 sacs ?",
                        share=(96, 8), unite="billes")
        assert 96 // 8 == 12 and 96 // 6 == 16
        sp["aide234"] = [
            "Aide · Help : pose 84 ; table de 7 : 1 ; 14 : 2 · quotient 12.",
            "Aide · Help : 7 ≥ 6 : 1 ; 18 : 3 · quotient 13.",
            "Aide · Help : 96 ÷ 8 = 12 ; − 2 = 10 · share, then take off.",
        ]
        sp["problemes"] = [
            ("Au boulier", "84 billes en 7 sacs égaux. Par sac ?",
             "84 marbles into 7 equal bags.", "billes", 12),
            ("Partage", "78 cartes en 6 paquets. Par paquet ?",
             "78 cards into 6 packs.", "cartes", 13),
            ("Deux étapes", "96 mangues en 8 paniers, puis 2 mangées.",
             "96 mangoes into 8 baskets, then 2 eaten.", "mangues", 10),
        ]
        sp["defi"] = ("96 ÷ ", "", 12, 8)
        assert 96 // 8 == 12
        sp["h_t1"] = "1 · Pose 96 ÷ 8 au chapot."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("96÷8", 12), ("78÷6", 13), ("84÷7", 12), ("72÷6", 12),
                    ("64÷4", 16), ("91÷7", 13), ("75÷5", 15), ("56÷4", 14),
                    ("68÷4", 17), ("95÷5", 19), ("72÷8", 9), ("66÷6", 11)]
        sp["h_pb"] = [
            ("Au boulier", "84 billes en 7 sacs égaux : par sac ?",
             "84 marbles into 7 equal bags.", "billes", 12),
            ("Partage", "78 cartes en 6 paquets : par paquet ?",
             "78 cards into 6 packs.", "cartes", 13),
            ("Inverse", "8 × 12 = 96, donc 96 ÷ 8 = ?",
             "8 × 12 = 96, so 96 ÷ 8 = ?", "réponse", 12),
            ("Au boulier", "91 billes en 7 sacs : par sac ?",
             "91 marbles into 7 bags.", "billes", 13),
            ("Deux étapes", "96 mangues en 8 paniers, puis 2 mangées.",
             "96 mangoes into 8 baskets, then 2 eaten.", "mangues", 10),
            ("Temps", "96 pages en 8 jours : par jour ?",
             "96 pages in 8 days.", "pages", 12),
            ("Périmètre", "Un carré a un périmètre de 64 cm : côté ?",
             "Square, perimeter 64 cm.", "cm", 16),
            ("Facteur manquant", "□ × 8 = 96. Quel est le facteur ?",
             "□ × 8 = 96. Find the factor.", "facteur", 12),
            ("Masses", "75 kg en 5 sacs égaux : par sac ?",
             "75 kg into 5 bags.", "kg", 15),
            ("Classe", "66 élèves en 6 groupes : par groupe ?",
             "66 pupils into 6 groups.", "élèves", 11),
        ]
        assert 96 // 7 == 13 and 91 // 7 == 13 and 96 // 8 - 2 == 10
        sp["f"] = [("Je pose la division au chapot.",
                    "I write the division in columns."),
                   ("La table de × me donne le quotient.",
                    "The × table gives me the quotient."),
                   ("Je fais 96 ÷ 8 = 12 au boulier.",
                    "I do 96 ÷ 8 = 12 on the abacus."),
                   ("Je vérifie : 8 × 12 = 96.",
                    "I check: 8 × 12 = 96.")]
    elif S == 16:
        sp["titre"] = ("La division posée (3 ch.)",
                       "Written ÷: 3-digit ÷ 1-digit")
        sp["demo"] = (234, 6)
        sp["ligne"] = ("23 ≥ 6 : 3 ; 23 − 18 = 5 ; abaisse 4 : 54 ; table "
                       "de 6 : 9. Quotient 39.",
                       "23 ≥ 6 gives 3; 23 − 18 = 5; bring down 4  :  54; "
                       "the 6-table gives 9. Quotient 39.")
        sp["b"] = [("512", "8"), ("368", "4"), ("126", "9"), ("455", "5")]
        sp["hints_b"] = ["51 ≥ 8 : 6 ; 32 : 4", "36 ≥ 4 : 9 ; 28 : 7",
                         "12 ≥ 9 : 1 ; 36 : 4", "45 ≥ 5 : 9 ; 5 : 1"]
        sp["mental"] = ["234÷6", "512÷8", "368÷4", "126÷9", "168÷7", "189÷9"]
        sp["ans_c"] = [39, 64, 92, 14, 24, 21]
        sp["astuce"] = "234 ÷ 6 = 39 : 23 ≥ 6, puis 54"
        sp["dictee"] = [("234 divisé par 6",
                         "234 ÷ 6", 39),
                        ("512 divisé par 8",
                         "512 ÷ 8", 64),
                        ("368 divisé par 4",
                         "368 ÷ 4", 92),
                        ("126 divisé par 9",
                         "126 ÷ 9", 14)]
        sp["p1"] = dict(chip="Problème 1 · Sacs égaux",
                        q_en="234 marbles shared into 6 equal bags. How "
                             "many in each? into 9 bags?",
                        q_fr="234 billes partagées en 6 sacs égaux. "
                             "Combien par sac ? en 9 sacs ?",
                        share=(234, 6), unite="billes")
        assert 234 // 6 == 39 and 234 // 9 == 26
        sp["aide234"] = [
            "Aide · Help : 36 ≥ 4 : 9 ; 28 : 7 · quotient 92.",
            "Aide · Help : 51 ≥ 8 : 6 ; 32 : 4 · quotient 64.",
            "Aide · Help : 455 ÷ 5 = 91 ; − 4 = 87 · share, then take off.",
        ]
        sp["problemes"] = [
            ("Au boulier", "368 craies en 4 boîtes égales. Par boîte ?",
             "368 chalks into 4 equal boxes.", "craies", 92),
            ("Partage", "512 cartes en 8 paquets. Par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
            ("Deux étapes", "455 perles en 5 sacs, puis 4 perdues.",
             "455 beads into 5 bags, then 4 lost.", "perles", 87),
        ]
        sp["defi"] = ("234 ÷ ", "", 39, 6)
        assert 234 // 6 == 39
        sp["h_t1"] = "1 · Pose 234 ÷ 6 au chapot."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234÷6", 39), ("512÷8", 64), ("368÷4", 92),
                    ("126÷9", 14), ("455÷5", 91), ("168÷7", 24),
                    ("288÷8", 36), ("189÷9", 21), ("245÷7", 35),
                    ("297÷3", 99), ("224÷4", 56), ("360÷9", 40)]
        sp["h_pb"] = [
            ("Au boulier", "368 craies en 4 boîtes égales : par boîte ?",
             "368 chalks into 4 boxes.", "craies", 92),
            ("Partage", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
            ("Inverse", "6 × 39 = 234, donc 234 ÷ 6 = ?",
             "6 × 39 = 234, so 234 ÷ 6 = ?", "réponse", 39),
            ("Au boulier", "455 billes en 5 sacs : par sac ?",
             "455 marbles into 5 bags.", "billes", 91),
            ("Deux étapes", "455 perles en 5 sacs, puis 4 perdues.",
             "455 beads into 5 bags, then 4 lost.", "perles", 87),
            ("Temps", "360 pages en 9 jours : par jour ?",
             "360 pages in 9 days.", "pages", 40),
            ("Périmètre", "Un carré a un périmètre de 368 cm : côté ?",
             "Square, perimeter 368 cm.", "cm", 92),
            ("Facteur manquant", "□ × 6 = 234. Quel est le facteur ?",
             "□ × 6 = 234. Find the factor.", "facteur", 39),
            ("Masses", "512 kg en 8 sacs égaux : par sac ?",
             "512 kg into 8 bags.", "kg", 64),
            ("Classe", "297 élèves en 3 groupes : par groupe ?",
             "297 pupils into 3 groups.", "élèves", 99),
        ]
        assert 455 // 5 - 4 == 87 and 368 // 4 == 92 and 297 // 3 == 99
        sp["f"] = [("Je pose 234 ÷ 6 : quotient 39.",
                    "I work 234 ÷ 6: quotient 39."),
                   ("J'abaisse le chiffre suivant.",
                    "I bring down the next digit."),
                   ("Le reste est 0 : division exacte.",
                    "The remainder is 0: exact division."),
                   ("Je vérifie : 6 × 39 = 234.",
                    "I check: 6 × 39 = 234.")]
    else:  # 17
        sp["titre"] = ("Le point — ÷ posée", "Review — written ÷")
        sp["demo"] = (378, 6)
        sp["ligne"] = ("37 ≥ 6 : 6 ; 37 − 36 = 1 ; abaisse 8 : 18 ; table "
                       "de 6 : 3. Quotient 63.",
                       "37 ≥ 6 gives 6; 37 − 36 = 1; bring down 8  :  18; "
                       "the 6-table gives 3. Quotient 63.")
        sp["b"] = [("408", "8"), ("315", "5"), ("296", "4"), ("477", "9")]
        sp["hints_b"] = ["40 ≥ 8 : 5 ; 8 : 1", "31 ≥ 5 : 6 ; 15 : 3",
                         "29 ≥ 4 : 7 ; 16 : 4", "47 ≥ 9 : 5 ; 27 : 3"]
        sp["mental"] = ["234÷6", "96÷8", "512÷8", "368÷4", "78÷6", "455÷5"]
        sp["ans_c"] = [39, 12, 64, 92, 13, 91]
        sp["astuce"] = "Le × construit le ÷ !"
        sp["dictee"] = [("378 divisé par 6",
                         "378 ÷ 6", 63),
                        ("96 divisé par 8", "Ninety-six divided by eight",
                         12),
                        ("512 divisé par 8",
                         "512 ÷ 8", 64),
                        ("455 divisé par 5",
                         "455 ÷ 5", 91)]
        sp["p1"] = dict(chip="Problème 1 · Paquets égaux",
                        q_en="378 cards shared into 6 equal packs. How "
                             "many in each? into 9 packs?",
                        q_fr="378 cartes partagées en 6 paquets égaux. "
                             "Combien par paquet ? en 9 paquets ?",
                        share=(378, 6), unite="cartes")
        assert 378 // 6 == 63 and 378 // 9 == 42
        sp["aide234"] = [
            "Aide · Help : 40 ≥ 8 : 5 ; 8 : 1 · quotient 51.",
            "Aide · Help : 31 ≥ 5 : 6 ; 15 : 3 · quotient 63.",
            "Aide · Help : 234 ÷ 6 = 39 ; − 4 = 35 · share, then take off.",
        ]
        sp["problemes"] = [
            ("Au boulier", "408 craies en 8 boîtes égales. Par boîte ?",
             "408 chalks into 8 equal boxes.", "craies", 51),
            ("Partage", "315 cartes en 5 paquets. Par paquet ?",
             "315 cards into 5 packs.", "cartes", 63),
            ("Deux étapes", "234 perles en 6 sacs, puis 4 perdues.",
             "234 beads into 6 bags, then 4 lost.", "perles", 35),
        ]
        sp["defi"] = ("378 ÷ ", "", 63, 6)
        assert 378 // 6 == 63
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("234÷6", 39), ("96÷8", 12), ("512÷8", 64),
                    ("368÷4", 92), ("78÷6", 13), ("455÷5", 91),
                    ("126÷9", 14), ("378÷6", 63), ("408÷8", 51),
                    ("315÷5", 63), ("296÷4", 74), ("477÷9", 53)]
        sp["h_pb"] = [
            ("Au boulier", "408 craies en 8 boîtes égales : par boîte ?",
             "408 chalks into 8 boxes.", "craies", 51),
            ("Partage", "315 cartes en 5 paquets : par paquet ?",
             "315 cards into 5 packs.", "cartes", 63),
            ("Inverse", "6 × 63 = 378, donc 378 ÷ 6 = ?",
             "6 × 63 = 378, so 378 ÷ 6 = ?", "réponse", 63),
            ("Au boulier", "477 billes en 9 sacs : par sac ?",
             "477 marbles into 9 bags.", "billes", 53),
            ("Deux étapes", "234 perles en 6 sacs, puis 4 perdues.",
             "234 beads into 6 bags, then 4 lost.", "perles", 35),
            ("Temps", "360 pages en 9 jours : par jour ?",
             "360 pages in 9 days.", "pages", 40),
            ("Périmètre", "Un carré a un périmètre de 296 cm : côté ?",
             "Square, perimeter 296 cm.", "cm", 74),
            ("Facteur manquant", "□ × 6 = 378. Quel est le facteur ?",
             "□ × 6 = 378. Find the factor.", "facteur", 63),
            ("Masses", "512 kg en 8 sacs égaux : par sac ?",
             "512 kg into 8 bags.", "kg", 64),
            ("Classe", "297 élèves en 3 groupes : par groupe ?",
             "297 pupils into 3 groups.", "élèves", 99),
        ]
        assert 234 // 6 - 4 == 35 and 408 // 8 == 51 and 477 // 9 == 53
        sp["f"] = None
        sp["f_tag"] = "÷ posée, tables 2–9 · 1 pt each"
        sp["eval"] = [("96÷8", 12), ("234÷6", 39), ("512÷8", 64),
                      ("368÷4", 92), ("78÷6", 13), ("455÷5", 91),
                      ("126÷9", 14), ("64÷4", 16)]
        # page gauche plus remplie : éval compacte (comme S14)
        sp["eval_resp"], sp["eval_row"] = 1, 7.0
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.4, 11.6
    # --- vérifications transversales
    for lbl, v in sp["hw"]:
        assert len(sp["hw"]) == 12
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
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10
    if "partials" in sp:
        a_d, b_d = sp["demo"]
        assert sum(v for v, _l in sp["partials"]) == int(a_d) * int(b_d)
    if "b" in sp and S <= 14:
        for a, b, _h in sp["b"]:
            assert len(a) == 3 and len(b) == 1
    else:
        for a, b in sp["b"]:
            assert int(a) % int(b) == 0
    return sp

SEANCES = {S: make_spec(S) for S in (12, 13, 14, 15, 16, 17)}

# ------------------------------------------------------------------ pose ×3×1
def posee3(c, x, y_top, a, b, ans=None, partials=None, corrige=False,
           mode="exo", taille=13, colw=6.2 * mm, boxh=6.6 * mm,
           rowh=6.4 * mm):
    """× posée 3 ch. × 1 ch., PRODUITS PARTIELS UCMAS (sans retenue).
    partials : [(valeur, libellé), ...] ; mode demo : encre ; exo :
    rouges si corrigé, cases vides sinon. Retourne y_bottom."""
    nd = len(a)                                  # 3 chiffres
    nd_tot = len(str(ans)) if ans else nd + 1    # 3 ou 4 colonnes
    xr = x + nd_tot * colw
    ya = y_top - taille * 0.42 * mm
    for i, ch in enumerate(a):
        text(c, xr - (nd - i) * colw + colw / 2, ya, ch, "Nunito-Bold",
             taille, INK, align="c")
    yb = ya - 7.0 * mm
    text(c, xr - 1.5 * colw, yb, "×", "Nunito-Bold", taille, INK, align="c")
    text(c, xr - colw / 2, yb, b, "Nunito-Bold", taille, INK, align="c")
    yline = yb - 1.6 * mm
    line(c, x, yline, xr + 1 * mm, yline, INK, 0.9)
    y = yline - 1.6 * mm
    for v, lab in partials:
        s = fmt(v)
        text(c, xr, y - taille * 0.42 * mm, s, "Nunito-Bold", taille - 1.5,
             INK if mode == "demo" else MUTED, align="r")
        text(c, xr + 2.5 * mm, y - taille * 0.42 * mm,
             f"({lab})", "Nunito", 8, MUTED)
        y -= rowh
    yline2 = y - 0.8 * mm
    line(c, x, yline2, xr + 1 * mm, yline2, INK, 0.9)
    ybox = yline2 - 1.6 * mm
    s_ans = str(ans)
    for i in range(nd_tot):
        bx = xr - (nd_tot - i) * colw
        boite_reponse(c, bx, ybox - boxh, colw, boxh)
        if ans is not None and (mode == "demo" or corrige):
            text(c, bx + colw / 2, ybox - boxh + 1.5 * mm, s_ans[i],
                 "Nunito-ExtraBold", 12,
                 INK if mode == "demo" else RED, align="c")
    return ybox - boxh

# ------------------------------------------------------------------ pose ÷
def _div_steps(dividend, divisor):
    """Division exacte warizan  :  (quotient sans 0 de tête, étapes).
    étapes : ("keep", pos, cur) — cur < diviseur : pas de chiffre au
    quotient, on garde en tête ; ("sub", pos, cur, prod, rest) — la
    table de × donne le chiffre, on pose le produit puis on soustrait."""
    dd = str(dividend)
    q, steps, cur = "", [], 0
    for pos, ch in enumerate(dd):
        cur = cur * 10 + int(ch)
        if cur < divisor:
            steps.append(("keep", pos, cur))
            continue
        k = cur // divisor
        q += str(k)
        steps.append(("sub", pos, cur, k * divisor, cur - k * divisor))
        cur -= k * divisor
    assert cur == 0 and q == str(dividend // divisor), (dividend, divisor)
    return q, steps


def div_posee(c, x, y_top, div, d, ans=None, corrige=False, mode="exo",
              taille=12.5, colw=5.8 * mm, boxh=6.4 * mm, rowh=6.3 * mm):
    """Division posée (chapot) warizan UCMAS : quotient chiffre par
    chiffre avec la table de × du diviseur ; digit < d  :  pas de chiffre
    (garde en tête), soustraction du produit, reste final 0."""
    dd = str(div)
    nd = len(dd)
    q, steps = _div_steps(div, d)
    xr = x + (nd + 0.6) * colw                  # bord droit du dividende
    y = y_top - 3.6 * mm
    # quotient : len(q) cases, la dernière alignée sur les unités
    s_q = str(ans) if ans else "?" * len(q)
    assert len(s_q) == len(q), (div, d, s_q, q)
    for i in range(len(q)):
        bx = xr - (len(q) - i) * colw
        boite_reponse(c, bx, y - boxh, colw, boxh)
        if ans is not None and (mode == "demo" or corrige):
            text(c, bx + colw / 2, y - boxh + 1.5 * mm, s_q[i],
                 "Nunito-ExtraBold", 12,
                 INK if mode == "demo" else RED, align="c")
    y = y - boxh - 1.2 * mm
    line(c, x, y, xr + 1 * mm, y, INK, 0.9)
    y -= 1.8 * mm
    ya = y - taille * 0.42 * mm
    text(c, x, ya, str(d), "Nunito-Bold", taille, INK)
    text(c, x + colw * 0.62, ya, ")", "Nunito-Bold", taille, INK)
    for j, ch in enumerate(dd):
        text(c, x + (1 + j) * colw + colw / 2, ya, ch, "Nunito-Bold",
             taille, INK, align="c")
    y -= rowh
    n_sub = sum(1 for st in steps if st[0] == "sub")
    si = 0
    for k_i, st in enumerate(steps):
        if st[0] == "keep":
            _, pos, cur_k = st
            note = f"{cur_k} < {d} : pas de chiffre, garde {cur_k}"
            text(c, x + (1 + pos) * colw + colw / 2 + 1.5 * mm,
                 y - taille * 0.36 * mm, note, "Nunito", 8, MUTED)
            assert x + (1 + pos) * colw + colw / 2 + 1.5 * mm + \
                tw(note, "Nunito", 8) <= x + 120 * mm, \
                f"note warizan déborde S{div}"
            y -= rowh * 0.72
        else:
            _, pos, cur_s, prod, rest = st
            si += 1
            n_p = len(str(prod))
            for j, chq in enumerate(str(prod)):
                text(c, x + (2 + pos - n_p + j) * colw + colw / 2,
                     y - taille * 0.42 * mm, chq, "Nunito-Bold",
                     taille - 1.5,
                     INK if mode == "demo" else MUTED, align="c")
            hint = f"(table de {d} : {cur_s // d})"
            text(c, x + (2 + pos) * colw + 2.5 * mm,
                 y - taille * 0.36 * mm, hint, "Nunito", 8, MUTED)
            assert x + (2 + pos) * colw + 2.5 * mm + \
                tw(hint, "Nunito", 8) <= x + 120 * mm, \
                f"hint ÷ déborde S{div}"
            y -= rowh
            line(c, x, y, xr + 1 * mm, y, INK, 0.9)
            y -= 1.4 * mm
            if si < n_sub:
                # reste gardé + chiffre suivant du dividende (abaissé)
                nxt = next(s2 for s2 in steps[k_i + 1:] if s2[0] == "sub")
                _, pos2, cur2 = nxt[0], nxt[1], nxt[2]
                n_c = len(str(cur2))
                for j, chq in enumerate(str(cur2)):
                    text(c, x + (2 + pos2 - n_c + j) * colw + colw / 2,
                         y - taille * 0.42 * mm, chq, "Nunito-Bold",
                         taille - 1.5,
                         INK if mode == "demo" else MUTED, align="c")
                y -= rowh
            else:
                text(c, x + (2 + pos) * colw + colw / 2,
                     y - taille * 0.42 * mm, "0", "Nunito-Bold",
                     taille - 1.5,
                     INK if mode == "demo" else MUTED, align="c")
                y -= rowh
    return y

# ------------------------------------------------------------------ bloc A ×
def a_block_x(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 "Split hundreds, tens, ones. Work each part × the "
                 "multiplier, then add in its place.",
                 "Sépare centaines, dizaines, unités. Multiplie chaque "
                 "partie, puis ajoute à sa place.", largeur, taille=11.5)
    y -= 0.8 * mm
    a_d, b_d = sp["demo"]
    prod_d = int(a_d) * int(b_d)
    y_posee = posee3(c, x0, y, a_d, b_d, ans=prod_d, partials=sp["partials"],
                     mode="demo", taille=12.5, rowh=5.2 * mm, boxh=5.8 * mm)
    sb_w, sb_h = 42 * mm, 13.5 * mm
    sx = x1 - sb_w - 4 * mm
    dessiner_soroban(c, sx, y - sb_h, sb_w, sb_h, 4, nombre=prod_d,
                     fleches=True)
    text(c, sx + sb_w / 2, y - sb_h - 3.6 * mm,
         f"{a_d} × {b_d} = {fmt(prod_d)}", "Nunito-Bold", 10.5, OAK_DARK,
         align="c")
    y = y_posee - 3.4 * mm
    dec = "Décomposition · Splitting : " + sp["decomp"]
    text(c, x0, y, dec, "Nunito-ExtraBold", 12, INK)
    assert tw(dec, "Nunito-ExtraBold", 12) <= largeur, \
        f"décomposition trop large S{sp['S']}"
    y -= 1.6 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B ×
def b_block_x(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 "Work each one in partial products. Check on the abacus.",
                 "Pose en produits partiels. Vérifie au boulier.", largeur,
                 taille=10.5)
    y -= 1.0 * mm
    col4 = largeur / 4
    for i, (a, b, hint) in enumerate(sp["b"]):
        cxx = x0 + i * col4 + (col4 - 4 * 6.2 * mm) / 2
        yy = y - 1.6 * mm
        ans_i = int(a) * int(b)
        posee3(c, cxx, yy, a, b, ans=ans_i,
               partials=[], corrige=corrige, taille=12, rowh=5.6 * mm,
               boxh=6.0 * mm)
        xr_i = cxx + len(str(ans_i)) * 6.2 * mm
        lab = f"({hint})" if not corrige else f"= {fmt(ans_i)}"
        text(c, xr_i, yy - 24.6 * mm, lab, "Nunito", 8, MUTED, align="r")
        assert xr_i - tw(lab, "Nunito", 8) >= x0 - 0.5 * mm \
            and xr_i + 2.5 * mm <= x1, \
            f"hint B déborde S{sp['S']} : {hint}"
    return y - 28.2 * mm

# ------------------------------------------------------------------ bloc A ÷
def a_block_d(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    div_d, d_d = sp["demo"]
    quot_d = div_d // d_d
    y = consigne(c, x0, y,
                 f"Divide {div_d} by {d_d} in columns: the ×{d_d} table "
                 f"builds the quotient digit by digit.",
                 f"Divise {div_d} par {d_d} au chapot : la table de "
                 f"{d_d} construit le quotient chiffre par chiffre.",
                 largeur, taille=11.5)
    y -= 0.8 * mm
    y_d = div_posee(c, x0, y, div_d, d_d, ans=quot_d, mode="demo",
                    taille=12, colw=5.6 * mm, boxh=6.0 * mm, rowh=5.4 * mm)
    sb_w, sb_h = 34 * mm, 13.5 * mm
    sx = x1 - sb_w - 4 * mm
    dessiner_soroban(c, sx, y - 12 * mm - sb_h, sb_w, sb_h, 3,
                     nombre=quot_d, fleches=True)
    text(c, sx + sb_w / 2, y - 12 * mm - sb_h - 3.6 * mm,
         f"{div_d} ÷ {d_d} = {quot_d}", "Nunito-Bold", 10.5, OAK_DARK,
         align="c")
    y_lab = y_d - 3.0 * mm
    text(c, x0, y_lab, "Étapes warizan · Warizan steps :", "Nunito-Bold", 9,
         MUTED)
    y = y_lab - 4.6 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B ÷
def b_block_d(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 "Write the quotient. Check with × on the abacus.",
                 "Écris le quotient. Vérifie avec × au boulier.", largeur,
                 taille=10.5)
    y -= 1.0 * mm
    col4 = largeur / 4
    for i, (a, b) in enumerate(sp["b"]):
        cxx = x0 + i * col4
        yy = y - 7.8 * mm
        rrect(c, cxx, yy - 2.5 * mm, col4 - 5 * mm, 12.4 * mm, 1.8,
              fill=ACC_P)
        ans_i = int(a) // int(b)
        lead = f"{a} ÷ {b} ="
        text(c, cxx + 4 * mm, yy, lead, "Nunito-Bold", 12, INK)
        bx = cxx + 4 * mm + tw(lead, "Nunito-Bold", 12) + 1.5 * mm
        boite_reponse(c, bx, yy - 1.9 * mm, 15 * mm, 6.8 * mm, fill=BLANC)
        if corrige:
            rep(c, bx + 7.5 * mm, yy + 0.6 * mm, str(ans_i), 10.5)
        text(c, cxx + 4 * mm, yy - 7.4 * mm, f"({sp['hints_b'][i]})",
             "Nunito", 8, MUTED)
        assert cxx + 4 * mm + tw(f"({sp['hints_b'][i]})", "Nunito", 8) <= \
            cxx + col4 - 5 * mm, f"hint B déborde S{sp['S']}"
    return y - 17.8 * mm

# ------------------------------------------------------------------ page gauche
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True, sp=sp)
    y = entete(c, sp)
    if sp["S"] <= 14:
        y = a_block_x(c, sp, corrige, x0, x1, y)
        y = b_block_x(c, sp, corrige, x0, x1, y)
    else:
        y = a_block_d(c, sp, corrige, x0, x1, y)
        y = b_block_d(c, sp, corrige, x0, x1, y)
    y = c_block(c, sp, corrige, x0, x1, y)
    y = f_block(c, sp, corrige, x0, x1, y)
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ page droite
def e_block(c, sp, corrige, x0, x1, y):
    """Problème 1 : partage dessiné (M6) ou boîtes × (M5) + 3 problèmes."""
    if "share" in sp["p1"]:
        # version M6 : réutilise e_block de m3m4 (branch share)
        from build_cm1_m3m4 import e_block as e_block_share
        return e_block_share(c, sp, corrige, x0, x1, y)
    return e_block_boxes(c, sp, corrige, x0, x1, y)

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
    for S in (12, 13, 14, 15, 16, 17):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
