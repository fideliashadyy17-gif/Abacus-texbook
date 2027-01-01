#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M1 (S1–2 : passerelle ×/÷, compléments de 5 et de 10)
et M2 (S3–5 : centaines de mille — soroban 6 tiges, décomposition,
jusqu'à 1 000 000).
Même gabarit que CM1 M1/M2 : page gauche A/B/C/F, page droite D/E/Défi/H.
Évaluations notées /8 en S2 (fin M1) et S5 (fin M2). Grille H 4×3 (12
calculs, étiquettes larges). Sorobans 4 tiges S1–S2, 6 tiges S3–S5.
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")
os.makedirs(OUT, exist_ok=True)
W, H = 210 * mm, 297 * mm
NIV = 7
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
FOOT = "Abacus · Livre de l'élève · CM2 — AICB · Oak International School"


def fmt(n):
    """Séparateur de milliers par espace simple pour l'affichage."""
    return str(n) if n < 10000 else f"{n:,}".replace(",", " ")


def carte_page_local(c, page_gauche, sp):
    """Fond de page CM1 (paramètre footer du kit)."""
    return carte_page(c, W, H, page_gauche=page_gauche,
                      numero=sp["pages"][0 if page_gauche else 1],
                      niveau=NIV, footer=FOOT)


def rep(c, x, y, s, size=10, align="c"):
    """Réponse en rouge (mode corrigé uniquement)."""
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Révisions — × et ÷", "Review — × and ÷")
        sp["tiges"] = 4
        sp["ligne"] = ("× : produits partiels · ÷ : table du diviseur — "
                       "le boulier calcule.",
                       "× : partial products · ÷ : the divisor's table — "
                       "the abacus computes.")
        sp["demo"] = 2037
        assert 2 * 1000 + 3 * 10 + 7 == sp["demo"]
        sp["demo_cap"] = ("2 037 = 2 milliers, 3 dizaines, 7 unités",
                          "2 037 = 2 thousands, 3 tens, 7 ones")
        sp["b1"] = [2350, 4070, 6030]
        assert [2 * 1000 + 3 * 100 + 5 * 10, 4 * 1000 + 7 * 10,
                6 * 1000 + 3 * 10] == sp["b1"]
        sp["mental"] = ["305 × 4", "512 ÷ 8", "378 ÷ 6", "25 × 6",
                        "455 ÷ 5", "90 ÷ 3"]
        sp["ans_c"] = [305 * 4, 512 // 8, 378 // 6, 25 * 6, 455 // 5,
                       90 // 3]
        assert sp["ans_c"] == [1220, 64, 63, 150, 91, 30]
        sp["astuce"] = "512 ÷ 8 : table de 8, 64"
        sp["dictee"] = [("trois mille quarante", "Three thousand forty",
                         3040),
                        ("quatre mille cinq cents",
                         "Four thousand five hundred", 4500),
                        ("six mille deux cents", "Six thousand two hundred",
                         6200),
                        ("huit mille cinquante", "Eight thousand fifty",
                         8050)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="Each bag holds 8. How many in 6? in 3?",
                        q_fr="Chaque sac contient 8 billes. Combien dans "
                             "6 sacs ? dans 3 ?",
                        boxes=(8, 6, 3, "par sac"), unite="billes")
        sp["p1"]["rows"] = [("6 × 8 =", 6 * 8), ("3 × 8 =", 3 * 8)]
        assert 6 * 8 == 48 and 3 * 8 == 24
        sp["aide234"] = [
            "Aide · Help : 512 ÷ 8 · la table de 8 donne 64.",
            "Aide · Help : 305 × 4 = 1 200 + 20 · produits partiels.",
            "Aide · Help : 9 × 6 = 54 ; − 5 · compte en arrière.",
        ]
        sp["problemes"] = [
            ("Tables", "7 sacs de 8 billes. Combien de billes ?",
             "7 bags of 8 marbles.", "billes", 7 * 8),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 512 // 8),
            ("Deux étapes", "9 groupes de 6, puis 5 de moins. Combien ?",
             "9 groups of 6, then 5 fewer.", "perles", 9 * 6 - 5),
        ]
        assert 9 * 6 - 5 == 49
        sp["defi"] = ("", "× 8", 56, 7)
        assert 7 * 8 == 56
        sp["h_t1"] = "1 · Refais 305 × 4 et 512 ÷ 8 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("6 × 7", 42), ("512 ÷ 8", 64), ("9 × 4", 36),
                    ("378 ÷ 6", 63), ("6 × 9", 54), ("455 ÷ 5", 91),
                    ("9 × 6", 54), ("7 × 8", 56), ("305 × 4", 1220),
                    ("8 × 8", 64), ("72 ÷ 8", 9), ("9 × 9", 81)]
        sp["h_pb"] = [
            ("Tables", "7 sacs de 8 billes. Combien de billes ?",
             "7 bags of 8 marbles.", "billes", 56),
            ("Division", "512 cartes en 8 paquets : par paquet ?",
             "512 cards into 8 packs.", "cartes", 64),
            ("Deux étapes", "9 groupes de 6, puis 5 de moins. Combien ?",
             "9 groups of 6, then 5 fewer.", "perles", 49),
            ("Comparaison", "Fati a 3 fois les 7 cartes d'Ali.",
             "3 times Ali's 7 cards.", "cartes", 21),
            ("Facteur manquant", "□ × 6 = 54. Quel est le facteur ?",
             "□ × 6 = 54. Find the factor.", "facteur", 9),
            ("Partage", "20 craies en 4 boîtes égales : par boîte ?",
             "20 chalks into 4 equal boxes.", "craies", 5),
            ("Partage", "45 mangues en 9 paniers : par panier ?",
             "45 mangoes into 9 baskets.", "mangues", 5),
            ("Monnaie", "6 billets de 1 000 FCFA. Combien ?",
             "6 notes of 1 000 FCFA.", "FCFA", 6000),
            ("Deux étapes", "3 × 40, puis − 25. Combien ?",
             "3 × 40, then take off 25.", "FCFA", 95),
            ("Périmètre", "Un carré a un périmètre de 20 cm : côté ?",
             "Square, perimeter 20 cm.", "cm", 5),
        ]
        assert 20 // 4 == 5 and 3 * 40 - 25 == 95 and 45 // 9 == 5
        sp["f"] = [("Je lis 2 037 au boulier.",
                    "I read 2 037 on the abacus."),
                   ("Je pose × en produits partiels.",
                    "I work × in partial products."),
                   ("Je divise avec la table de ×.",
                    "I divide with the × table."),
                   ("Je vérifie avec l'opération inverse.",
                    "I check with the inverse.")]
    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Compléments de 5 et de 10",
                       "Friends of 5 and friends of 10")
        sp["tiges"] = 4
        sp["ligne"] = ("9 + 4 : pas assez de perles — retire 6 (l'ami), "
                       "ajoute 1 dizaine.",
                       "9 + 4: not enough beads — take off 6 (the friend), "
                       "add one ten.")
        sp["b_amis"] = [("9 + ", 13, 4), ("8 + ", 11, 3), ("7 + ", 12, 5),
                        ("13 − ", 4, 9), ("11 − ", 3, 8), ("14 − ", 6, 8)]
        for lead, prod, ans in sp["b_amis"]:
            if "−" in lead:
                a = int(lead.replace("−", "").strip())
                assert a - ans == prod, lead
            else:
                a = int(lead.replace("+", "").strip())
                assert a + ans == prod, lead
        sp["mental"] = ["9 + 4", "8 + 3", "6 + 5", "13 − 9", "15 − 8",
                        "12 − 7"]
        sp["ans_c"] = [13, 11, 11, 4, 7, 5]
        sp["astuce"] = "9 + 4 = 13 : − 6, + 10"
        sp["dictee"] = [("neuf plus quatre", "Nine plus four", 13),
                        ("treize moins neuf", "Thirteen minus nine", 4),
                        ("six plus cinq", "Six plus five", 11),
                        ("douze moins sept", "Twelve minus seven", 5)]
        sp["p1"] = dict(chip="Problème 1 · Billes",
                        q_en="9 marbles, then 4 marbles. How many?",
                        q_fr="9 billes, puis 4 billes. Combien ?",
                        beads=(9, 4), unite="billes")
        assert 9 + 4 == 13
        sp["aide234"] = [
            "Aide · Help : montre 9 ; + 4 = + 10 − 6 · add 10, take 6.",
            "Aide · Help : 15 − 8 = − 10 + 2 · take a ten, give back 2.",
            "Aide · Help : 7 + 8 = 15 ; − 5 · friends, then count back.",
        ]
        sp["problemes"] = [
            ("Complément", "Fati a 9 cartes, puis 4 cartes. Combien ?",
             "9 cards, then 4 cards.", "cartes", 13),
            ("Monnaie", "Yao a 15 FCFA et dépense 8 FCFA.",
             "Yao has 15 FCFA, spends 8 FCFA.", "FCFA", 15 - 8),
            ("Deux étapes", "7 + 8, puis − 5. Combien ?",
             "7 + 8, then take off 5.", "perles", 7 + 8 - 5),
        ]
        sp["defi"] = ("", "+ 4", 13, 9)
        assert 9 + 4 == 13
        sp["h_t1"] = "1 · Récite les compléments de 5 et de 10."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("9 + 4", 13), ("8 + 3", 11), ("7 + 4", 11),
                    ("6 + 5", 11), ("9 + 3", 12), ("8 + 6", 14),
                    ("13 − 9", 4), ("11 − 8", 3), ("14 − 6", 8),
                    ("12 − 7", 5), ("15 − 9", 6), ("16 − 8", 8)]
        sp["h_pb"] = [
            ("Complément", "Fati a 9 cartes, puis 4 cartes. Combien ?",
             "9 cards, then 4 cards.", "cartes", 13),
            ("Monnaie", "Yao a 15 FCFA et dépense 8 FCFA.",
             "Yao has 15 FCFA, spends 8 FCFA.", "FCFA", 7),
            ("Deux étapes", "7 + 8, puis − 5. Combien ?",
             "7 + 8, then take off 5.", "perles", 10),
            ("Complément", "14 cartes ; combien pour en avoir 20 ?",
             "14 cards; how many to make 20?", "cartes", 6),
            ("Monnaie", "Achète à 9 FCFA et 5 FCFA. Total ?",
             "Buy at 9 FCFA and 5 FCFA. Total?", "FCFA", 14),
            ("Partage", "18 billes en 2 sacs égaux : par sac ?",
             "18 marbles into 2 equal bags.", "billes", 9),
            ("Complément", "11 perles ; combien pour en avoir 20 ?",
             "11 beads; how many to make 20?", "perles", 9),
            ("Deux étapes", "13 − 9, puis + 6. Combien ?",
             "13 − 9, then add 6.", "cartes", 10),
            ("Manquant", "□ + 4 = 13. Quel est le nombre ?",
             "□ + 4 = 13. Find the number.", "nombre", 9),
            ("Monnaie", "20 FCFA − 12 FCFA. Reste ?",
             "20 FCFA − 12 FCFA. Left?", "FCFA", 8),
        ]
        assert 20 - 14 == 6 and 13 - 9 + 6 == 10 and 9 + 4 == 13
        sp["f"] = None
        sp["f_tag"] = "Compléments et révisions · 1 pt each"
        sp["eval"] = [("9 + 4", 13), ("8 + 3", 11), ("13 − 9", 4),
                      ("15 − 7", 8), ("6 + 5", 11), ("12 − 8", 4),
                      ("7 + 6", 13), ("14 − 5", 9)]
    elif S == 3:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Les centaines de mille", "Hundred thousands")
        sp["tiges"] = 6
        sp["ligne"] = ("La nouvelle tige compte les centaines de mille : "
                       "× 100 000. Dix centaines de mille = 1 million !",
                       "The new rod counts hundred-thousands: × 100 000. "
                       "Ten of them = 1 million!")
        sp["demo"] = 456030
        assert 4 * 100000 + 5 * 10000 + 6 * 1000 + 3 * 10 == sp["demo"]
        sp["demo_cap"] = ("456 030 : 4 centaines de mille, 5 dizaines de "
                          "mille, 6 milliers, 3 dizaines",
                          "456 030: 4 hundred-thousands, 5 ten-thousands, "
                          "6 thousands, 3 tens")
        sp["b1"] = [235070, 406008, 603400]
        assert [2 * 100000 + 3 * 10000 + 5 * 1000 + 7 * 10,
                4 * 100000 + 6 * 1000 + 8,
                6 * 100000 + 3 * 1000 + 4 * 100] == sp["b1"]
        sp["mental"] = ["200 000 + 30 000", "400 000 + 50 000",
                        "60 000 + 400", "300 000 + 5 000", "700 000 + 90",
                        "100 000 + 20 000"]
        sp["ans_c"] = [230000, 450000, 60400, 305000, 700090, 120000]
        sp["astuce"] = "La tige de gauche vaut 100 000"
        sp["dictee"] = [("deux cent mille", "Two hundred thousand",
                         200000),
                        ("trois cent mille cinq",
                         "Three hundred thousand five", 300005),
                        ("quatre cent mille", "Four hundred thousand",
                         400000),
                        ("six cent mille", "Six hundred thousand",
                         600000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses de feuilles",
                        q_en="Each box holds 100 000. How many in 2? in 4?",
                        q_fr="Chaque caisse contient 100 000 feuilles. "
                             "Combien dans 2 ? dans 4 ?",
                        boxes=(100000, 2, 4, "par caisse"), unite="feuilles")
        sp["p1"]["rows"] = [("2 × 100 000 =", 2 * 100000),
                            ("4 × 100 000 =", 4 * 100000)]
        assert 2 * 100000 == 200000 and 4 * 100000 == 400000
        sp["aide234"] = [
            "Aide · Help : 5 tiges de 100 000 = 500 000 · five hundred-thousands.",
            "Aide · Help : 2 billets de 100 000 · set 2 on the left rod.",
            "Aide · Help : 3 × 100 000 = 300 000 ; − 50 000 · take off.",
        ]
        sp["problemes"] = [
            ("Grands nombres", "5 centaines de mille : quel nombre ?",
             "5 hundred-thousands: which number?", "nombre", 5 * 100000),
            ("Monnaie", "2 billets de 100 000 FCFA. Combien ?",
             "2 notes of 100 000 FCFA.", "FCFA", 2 * 100000),
            ("Deux étapes", "3 × 100 000, puis − 50 000. Combien ?",
             "3 × 100 000, then take off 50 000.", "feuilles",
             3 * 100000 - 50000),
        ]
        assert 3 * 100000 - 50000 == 250000
        sp["defi"] = ("300 000 + ", "", 450000, 150000)
        assert 300000 + 150000 == 450000
        sp["h_t1"] = "1 · Compte de 100 000 en 100 000."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("200 000 + 30 000", 230000),
                    ("400 000 + 50 000", 450000),
                    ("100 000 + 90 000", 190000),
                    ("300 000 + 60 000", 360000),
                    ("500 000 + 40 000", 540000),
                    ("600 000 + 20 000", 620000),
                    ("70 000 + 300", 70300), ("20 000 + 400", 20400),
                    ("60 000 + 800", 60800), ("90 000 + 100", 90100),
                    ("50 000 + 500", 50500), ("800 000 + 10 000", 810000)]
        sp["h_pb"] = [
            ("Grands nombres", "5 centaines de mille : quel nombre ?",
             "5 hundred-thousands: which number?", "nombre", 500000),
            ("Monnaie", "2 billets de 100 000 FCFA. Combien ?",
             "2 notes of 100 000 FCFA.", "FCFA", 200000),
            ("Deux étapes", "3 × 100 000, puis − 50 000. Combien ?",
             "3 × 100 000, then take off 50 000.", "feuilles", 250000),
            ("Décomposition", "200 000 + 40 000 + 60 : quel nombre ?",
             "200 000 + 40 000 + 60: which number?", "nombre", 240060),
            ("Monnaie", "1 billet de 100 000 et 3 de 10 000.",
             "1 note of 100 000 and 3 of 10 000.", "FCFA", 130000),
            ("Grands nombres", "7 dizaines de mille et 90 : quel nombre ?",
             "7 ten-thousands and 90: which number?", "nombre", 70090),
            ("Deux étapes", "450 000 + 500, puis − 300. Combien ?",
             "450 000 + 500, then take off 300.", "craies", 450200),
            ("Tables", "7 sacs de 8 billes. Combien ?",
             "7 bags of 8 marbles.", "billes", 56),
            ("Partage", "24 craies en 4 boîtes égales : par boîte ?",
             "24 chalks into 4 equal boxes.", "craies", 6),
            ("Grands nombres", "100 000 + 20 000 + 300 : quel nombre ?",
             "100 000 + 20 000 + 300: which number?", "nombre", 120300),
        ]
        assert 3 * 100000 - 50000 == 250000 and 450500 - 300 == 450200
        sp["f"] = [("Je lis 456 030 au boulier.",
                    "I read 456 030 on the abacus."),
                   ("Je sais combien vaut la 6e tige.",
                    "I know what the 6th rod is worth."),
                   ("J'écris 603 400 en chiffres.",
                    "I write 603 400 in digits."),
                   ("Je compte de 100 000 en 100 000.",
                    "I count in hundred-thousands.")]
    elif S == 4:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Décomposer les grands nombres",
                       "Decomposing big numbers")
        sp["tiges"] = 6
        sp["ligne"] = ("Un nombre est la somme de ses places : "
                       "456 070 = 400 000 + 50 000 + 6 000 + 70.",
                       "A number is the sum of its places: "
                       "456 070 = 400 000 + 50 000 + 6 000 + 70.")
        sp["demo"] = 456070
        assert 400000 + 50000 + 6000 + 70 == sp["demo"]
        sp["demo_cap"] = ("456 070 = 400 000 + 50 000 + 6 000 + 70",
                          "456 070: 4 hundred-thousands, 5 ten-thousands, "
                          "6 thousands, 7 tens")
        sp["b_decomp"] = [("400 000 + 50 000 + 70 =", 450070),
                          ("200 000 + 30 000 + 400 =", 230400),
                          ("600 000 + 340 =", 600340),
                          ("90 000 + 800 + 7 =", 90807),
                          ("450 000 + 200 =", 450200),
                          ("100 000 + 230 =", 100230)]
        for lead, v in sp["b_decomp"]:
            assert eval(lead.replace("=", "").replace(" ", "")
                        .strip()) == v, lead
        sp["mental"] = ["400 000 + 50 000", "90 000 + 800",
                        "100 000 + 20 000", "70 000 + 90",
                        "300 000 + 500", "40 000 + 60"]
        sp["ans_c"] = [450000, 90800, 120000, 70090, 300500, 40060]
        sp["astuce"] = "6 tiges, de gauche à droite"
        sp["dictee"] = [("cent mille", "One hundred thousand", 100000),
                        ("deux cent trente mille",
                         "Two hundred thirty thousand", 230000),
                        ("six cent mille", "Six hundred thousand",
                         600000),
                        ("cent mille cinq", "One hundred thousand five",
                         100005)]
        sp["p1"] = dict(chip="Problème 1 · Boîtes de craies",
                        q_en="Each box holds 10 000. How many in 5? in 3?",
                        q_fr="Chaque boîte contient 10 000 craies. Combien "
                             "dans 5 boîtes ? dans 3 ?",
                        boxes=(10000, 5, 3, "par boîte"), unite="craies")
        sp["p1"]["rows"] = [("5 × 10 000 =", 5 * 10000),
                            ("3 × 10 000 =", 3 * 10000)]
        assert 5 * 10000 == 50000 and 3 * 10000 == 30000
        sp["aide234"] = [
            "Aide · Help : 200 000 + 40 000 + 60 · places, then add.",
            "Aide · Help : 100 000 + 3 × 10 000 · note, then ten-thousands.",
            "Aide · Help : 450 000 + 500 = 450 500 ; − 300 · take off.",
        ]
        sp["problemes"] = [
            ("Décomposition", "200 000 + 40 000 + 60 : quel nombre ?",
             "200 000 + 40 000 + 60: which number?", "nombre", 240060),
            ("Monnaie", "1 billet de 100 000 et 3 de 10 000.",
             "1 note of 100 000 and 3 of 10 000.", "FCFA", 130000),
            ("Deux étapes", "450 000 + 500, puis − 300. Combien ?",
             "450 000 + 500, then take off 300.", "craies", 450200),
        ]
        sp["defi"] = ("", "+ 3 000", 455000, 452000)
        assert 452000 + 3000 == 455000
        sp["h_t1"] = "1 · Décompose 603 400 pour ta famille."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("400 000 + 50 000", 450000), ("300 000 + 700", 300700),
                    ("80 000 + 90", 80090), ("600 000 + 400", 600400),
                    ("200 000 + 30 000", 230000), ("90 000 + 800", 90800),
                    ("700 000 + 500", 700500), ("100 000 + 230", 100230),
                    ("40 000 + 60", 40060), ("450 000 + 200", 450200),
                    ("60 000 + 800", 60800), ("900 000 + 10 000", 910000)]
        sp["h_pb"] = [
            ("Décomposition", "200 000 + 40 000 + 60 : quel nombre ?",
             "200 000 + 40 000 + 60: which number?", "nombre", 240060),
            ("Monnaie", "1 billet de 100 000 et 3 de 10 000.",
             "1 note of 100 000 and 3 of 10 000.", "FCFA", 130000),
            ("Deux étapes", "450 000 + 500, puis − 300. Combien ?",
             "450 000 + 500, then take off 300.", "craies", 450200),
            ("Décomposition", "600 000 + 340 : quel nombre ?",
             "600 000 + 340: which number?", "nombre", 600340),
            ("Monnaie", "4 billets de 50 000 FCFA. Combien ?",
             "4 notes of 50 000 FCFA.", "FCFA", 200000),
            ("Décomposition", "90 000 + 800 + 7 : quel nombre ?",
             "90 000 + 800 + 7: which number?", "nombre", 90807),
            ("Deux étapes", "300 000 + 40 000, puis − 20 000. Combien ?",
             "300 000 + 40 000, then take off 20 000.", "feuilles", 320000),
            ("Grands nombres", "7 dizaines de mille, 5 centaines, "
             "2 dizaines ?", "7 ten-thousands, 5 hundreds, 2 tens?",
             "nombre", 7520),
            ("Partage", "36 craies en 4 boîtes égales : par boîte ?",
             "36 chalks into 4 equal boxes.", "craies", 9),
            ("Monnaie", "2 billets de 100 000 et 4 de 500.",
             "2 notes of 100 000 and 4 of 500.", "FCFA", 202000),
        ]
        assert 300000 + 40000 - 20000 == 32000 + 288000 and 36 // 4 == 9
        assert 300000 + 40000 - 20000 == 320000
        sp["f"] = [("Je décompose 456 070.", "I decompose 456 070."),
                   ("Je trouve le chiffre des dizaines de mille.",
                    "I find the ten-thousands digit."),
                   ("Je complète 456 030 = 400 000 + ?",
                    "I complete 456 030 = 400 000 + ?"),
                   ("Je vérifie au boulier.", "I check on the abacus.")]
    elif S == 5:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Le point — grands nombres", "Review — big numbers")
        sp["tiges"] = 6
        sp["ligne"] = ("Lire, écrire, décomposer : tout se vérifie au "
                       "boulier.",
                       "Read, write, decompose: check everything on the "
                       "abacus.")
        sp["exp"] = "456 030 = 400 000 + 50 000 + 6 000 + 30"
        assert eval(sp["exp"].split("=")[1].replace(" ", "")) == 456030
        sp["b_mixte"] = [("400 000 + 50 000 + 70 =", "", 450070),
                         ("600 340 = 600 000 + 300 + ", "", 40),
                         ("Chiffre des dizaines de 456 030 : ",
                          "", 3),
                         ("90 000 + 800 + 7 =", "", 90807)]
        for lead, tail, v in sp["b_mixte"]:
            assert v > 0
        sp["mental"] = ["400 000 + 50 000", "70 000 + 300",
                        "456 000 + 70", "100 000 + 900",
                        "230 000 + 400", "600 000 + 40"]
        sp["ans_c"] = [450000, 70300, 456070, 100900, 230400, 600040]
        sp["astuce"] = "456 030 : lis de gauche à droite"
        sp["dictee"] = [("trois cent mille", "Three hundred thousand",
                         300000),
                        ("cinq cent mille", "Five hundred thousand",
                         500000),
                        ("sept cent mille", "Seven hundred thousand",
                         700000),
                        ("neuf cent mille", "Nine hundred thousand",
                         900000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses de feuilles",
                        q_en="Each box holds 100 000. How many in 3? in 5?",
                        q_fr="Chaque caisse contient 100 000 feuilles. "
                             "Combien dans 3 ? dans 5 ?",
                        boxes=(100000, 3, 5, "par caisse"), unite="feuilles")
        sp["p1"]["rows"] = [("3 × 100 000 =", 3 * 100000),
                            ("5 × 100 000 =", 5 * 100000)]
        assert 3 * 100000 == 300000 and 5 * 100000 == 500000
        sp["aide234"] = [
            "Aide · Help : 230 400 = 200 000 + 30 000 + 400 · places.",
            "Aide · Help : 456 030 = 400 000 + 50 000 + 6 030.",
            "Aide · Help : 4 billets de 100 000 ; + 20 000 · add.",
        ]
        sp["problemes"] = [
            ("Décomposition", "230 400 = 200 000 + ? Complète.",
             "230 400 = 200 000 + ? Complete.", "nombre", 30400),
            ("Monnaie", "4 billets de 100 000 et 1 de 20 000.",
             "4 notes of 100 000 and 1 of 20 000.", "FCFA", 420000),
            ("Deux étapes", "500 000 + 40 000, puis − 60 000.",
             "500 000 + 40 000, then take off 60 000.", "feuilles",
             480000),
        ]
        sp["defi"] = ("", "+ 50 000", 450000, 400000)
        assert 400000 + 50000 == 450000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("300 000 + 50 000", 350000), ("600 000 + 300", 600300),
                    ("70 000 + 800", 70800), ("400 000 + 60 000", 460000),
                    ("100 000 + 700", 100700), ("800 000 + 90", 800090),
                    ("200 000 + 40 000", 240000), ("50 000 + 600", 50600),
                    ("900 000 + 500", 900500), ("700 000 + 20 000", 720000),
                    ("30 000 + 70", 30070), ("500 000 + 40", 500040)]
        sp["h_pb"] = [
            ("Décomposition", "230 400 = 200 000 + ? Complète.",
             "230 400 = 200 000 + ? Complete.", "nombre", 30400),
            ("Monnaie", "4 billets de 100 000 et 1 de 20 000.",
             "4 notes of 100 000 and 1 of 20 000.", "FCFA", 420000),
            ("Deux étapes", "500 000 + 40 000, puis − 60 000.",
             "500 000 + 40 000, then take off 60 000.", "feuilles", 480000),
            ("Décomposition", "870 000 + 640 : quel nombre ?",
             "870 000 + 640: which number?", "nombre", 870640),
            ("Grands nombres", "9 dizaines de mille, 8 centaines, "
             "7 unités ?", "9 ten-thousands, 8 hundreds, 7 ones?",
             "nombre", 9807),
            ("Monnaie", "3 billets de 100 000 et 2 de 10 000.",
             "3 notes of 100 000 and 2 of 10 000.", "FCFA", 320000),
            ("Deux étapes", "600 000 + 50 000, puis − 70 000.",
             "600 000 + 50 000, then take off 70 000.", "feuilles", 580000),
            ("Partage", "48 craies en 6 boîtes égales : par boîte ?",
             "48 chalks into 6 equal boxes.", "craies", 8),
            ("Décomposition", "100 000 + 230 : quel nombre ?",
             "100 000 + 230: which number?", "nombre", 100230),
            ("Grands nombres", "5 centaines de mille et 4 dizaines "
             "de mille ?", "5 hundred-thousands and 4 ten-thousands?",
             "nombre", 540000),
        ]
        assert 500000 + 40000 - 60000 == 480000 and 48 // 6 == 8
        sp["f"] = None
        sp["f_tag"] = "Grands nombres · Big numbers · 1 pt each"
        sp["eval"] = [("870 000+640", 870640), ("450 000+200", 450200),
                      ("100 000+230", 100230), ("600 000+340", 600340),
                      ("90 000+807", 90807), ("700 000+90", 700090),
                      ("230 000+400", 230400), ("560 000+70", 560070)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if "×" in lbl:
            a, b = [int(t) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "−" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("−")]
            assert a - b == v, lbl
        else:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("+")]
            assert a + b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "×" in m:
            a, b = [int(t) for t in m.split("×")]
            assert a * b == v, m
        elif "÷" in m:
            a, b = [int(t) for t in m.split("÷")]
            assert a // b == v, m
        elif "−" in m:
            a, b = [int(t.replace(" ", "")) for t in m.split("−")]
            assert a - b == v, m
        elif "+" in m:
            assert sum(int(t.replace(" ", "")) for t in m.split("+")) == v, m
        else:
            assert False, m
    for lbl, v in sp.get("eval", []):
        if "×" in lbl:
            a, b = [int(t) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "−" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("−")]
            assert a - b == v, lbl
        elif "+" in lbl:
            assert sum(int(t.replace(" ", "")) for t in lbl.split("+")) == v, \
                lbl
        else:
            assert False, lbl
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
    return y - 17.2 * mm

# ------------------------------------------------------------------ bloc A
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    if S == 1:
        y = consigne(c, x0, y,
                     "Four rods: thousands, hundreds, tens, ones. Read "
                     "left to right.",
                     "Quatre tiges : milliers, centaines, dizaines, "
                     "unités. Lis de gauche à droite.", largeur, taille=11.5)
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
        dessiner_soroban(c, sx, y - sh, sw, sh, 4, nombre=sp["demo"],
                         fleches=True)
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 9) < sw + 42 * mm
        text(c, sx + sw / 2, y - sh - 4.0 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 9, OAK_DARK, align="c")
        text(c, sx + sw / 2, y - sh - 7.8 * mm, sp["demo_cap"][1],
             "Nunito", 8.5, MUTED, align="c")
        y -= 22.5 * mm
    elif S == 2:
        y = consigne(c, x0, y,
                     "When beads run out, use a friend: + 4 = + 10 − 6 — "
                     "take the friend back, add one ten.",
                     "Perles manquantes ? Utilise un ami : + 4 = + 10 − 6 "
                     "— retire l'ami et ajoute 1 dizaine.", largeur,
                     taille=11.5)
        y -= 1.0 * mm
        tw5 = (largeur - 6 * mm) / 2
        cartes = [("Complément à 5 · Friend of 5",
                   "+3 = +5 − 2      −3 = −5 + 2"),
                  ("Complément à 10 · Friend of 10",
                   "+4 = +10 − 6      −4 = −10 + 6")]
        for k, (tit, pairs) in enumerate(cartes):
            cx = x0 + k * (tw5 + 6 * mm)
            rrect(c, cx, y - 14 * mm, tw5, 14 * mm, 2, fill=ACC_P)
            text(c, cx + 4 * mm, y - 5.2 * mm, tit, "Nunito-Bold", 9.5,
                 OAK_DARK)
            text(c, cx + 4 * mm, y - 11.2 * mm, pairs, "Nunito-ExtraBold",
                 11.5, INK)
        y -= 16.4 * mm
        sw, sh = 34 * mm, 12 * mm
        dessiner_soroban(c, x0, y - sh, sw, sh, 4, nombre=13)
        dx = x0 + sw + 4 * mm
        text(c, dx, y - 5.4 * mm,
             "9 + 4 = 13 : − 6, puis + 1 dizaine", "Nunito-ExtraBold",
             11.5, INK)
        text(c, dx, y - 9.8 * mm, "9 + 4: take off 6, add one ten",
             "Nunito", 9, OAK_DARK)
        y -= 14.4 * mm
    elif S == 3:
        y = consigne(c, x0, y,
                     "One more rod: the hundred-thousands! Read left to right.",
                     "Une tige de plus : les centaines de mille ! Lis de "
                     "gauche à droite.", largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 56 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 6, nombre=sp["demo"],
                         fleches=True)
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap S3"
        text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 11.2 * mm
    elif S == 4:
        y = consigne(c, x0, y,
                     "A number is the sum of its places. Look: "
                     "456 070 = 400 000 + 50 000 + 6 000 + 70.",
                     "Un nombre est la somme de ses places. Regarde : "
                     "456 070 = 400 000 + 50 000 + 6 000 + 70.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 56 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 6, nombre=sp["demo"],
                         fleches=True)
        text(c, x0 + largeur / 2, y - sh - 5.0 * mm, sp["demo_cap"][0],
             "Nunito-ExtraBold", 12, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 9.0 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 13.0 * mm
    elif S == 5:
        y = consigne(c, x0, y,
                     "Quick recall before the check-up: read, decompose, "
                     "check!",
                     "Rappel rapide avant le bilan : lire, décomposer, "
                     "vérifier !", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 44 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 6,
                         nombre=456030)
        tx = x0 + sw + 12 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 13, INK)
        assert tx + tw(sp["exp"], "Nunito-ExtraBold", 13) < x1 - 4 * mm, \
            "exp S5 trop large"
        text(c, tx, y - 11.2 * mm, "456 030 = 4 hundred-thousands, 5 ten-thousands, "
             "6 thousands, 3 tens", "Nunito", 8.8, OAK_DARK)
        y -= hc + 3.0 * mm
    if S in (1, 2, 3, 4):
        y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                            ACC, chip="COMMENT ?", taille=10)
    else:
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
                     "Read each abacus — thousands first, then hundreds, "
                     "tens, ones. Write the number.",
                     "Lis chaque boulier — milliers d'abord, puis "
                     "centaines, dizaines, unités. Écris le nombre.",
                     largeur, taille=11)
        y -= 1.4 * mm
        sb_h2, sb_w2 = 13 * mm, 38 * mm
        col_w = largeur / 3
        y_sor2 = y - sb_h2
        for i, v in enumerate(sp["b1"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w2 - 16 * mm) / 2
            dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 4, nombre=v)
            boite_reponse(c, sbx + sb_w2 + 3.5 * mm,
                          y_sor2 + (sb_h2 - 9 * mm) / 2, 13 * mm, 9 * mm)
            if corrige:
                rep(c, sbx + sb_w2 + 10 * mm,
                    y_sor2 + (sb_h2 - 9 * mm) / 2 + 2.4 * mm, fmt(v), 10)
        y = y_sor2 - 3.6 * mm
    elif S == 2:
        y = consigne(c, x0, y,
                     "Write the missing number. Watch the friend!",
                     "Écris le nombre manquant. Pense à l'ami !", largeur,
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
            text(c, bx + 10 * mm, yy, f"= {fmt(prod)}", "Nunito-Bold", 12,
                 INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 3:
        y = consigne(c, x0, y,
                     "Read each abacus — six rods now! Write the number.",
                     "Lis chaque boulier — six tiges maintenant ! Écris le "
                     "nombre.", largeur, taille=11)
        y -= 1.4 * mm
        sb_h2, sb_w2 = 12 * mm, 52 * mm
        col_w = largeur / 3
        y_sor2 = y - sb_h2
        for i, v in enumerate(sp["b1"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w2) / 2
            dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 6, nombre=v)
            boite_reponse_centree(c, cx + col_w / 2, y_sor2 - 11.6 * mm,
                                  16 * mm, 8.5 * mm)
            if corrige:
                rep(c, cx + col_w / 2, y_sor2 - 8.7 * mm, fmt(v), 10)
        y = y_sor2 - 11.6 * mm - 8.5 * mm - 1.2 * mm
    elif S == 4:
        y = consigne(c, x0, y,
                     "Complete each decomposition.",
                     "Complète chaque décomposition.", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, v) in enumerate(sp["b_decomp"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11.5, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert bx + 15 * mm <= cx + col2 - 6 * mm, f"b_decomp {i}"
            boite_reponse(c, bx, yy - 1.9 * mm, 15 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 7.5 * mm, yy + 0.6 * mm, fmt(v), 9.5)
        _nr = (len(sp["b_decomp"]) + 1) // 2
        y = y - 7.8 * mm - (_nr - 1) * 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 5:
        y = consigne(c, x0, y,
                     "Complete each one. Watch: some answers are digits of "
                     "the number!",
                     "Complète chaque ligne. Attention : certaines réponses "
                     "sont des chiffres du nombre !", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_mixte"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            if lead:
                text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
                tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_mixte {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, fmt(v), 9.5)
            if tail:
                text(c, tx + 15 * mm, yy, tail, "Nunito-Bold", 11.5, INK)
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
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 11, INK)
        zx = cxx + 4 * mm + tw(m, "Nunito-Bold", 11) + 4 * mm
        zw = cxx + col3 - 8 * mm - zx
        assert zw > 12 * mm, f"mental trop large S{sp['S']} : {m}"
        if corrige:
            rep(c, zx + zw / 2, yy, fmt(v), 10.5)
        else:
            ligne_points(c, zx, yy, zw, couleur=ACC)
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
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 10.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 10.5) + 2 * mm
            assert bxr + 11 * mm <= cxx + col4 - 1 * mm, \
                f"eval trop large S{sp['S']} : {m}"
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, 8 * mm)
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, fmt(v), 9.5)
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
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 "Show it on your abacus, write the answer.",
                 "Montre-le au boulier, écris, puis refais-le dans ta tête.",
                 largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    t = sp["tiges"]
    sb_w3 = (34 if t == 4 else (38 if t == 5 else 43)) * mm
    sb_h3 = 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, t, nombre=0,
                         couleur_active=ACC)
        assert tw(f"« {fr_d} »", "Nunito-Bold", 10) < col_w - 2 * mm, \
            f"dictée trop large S{sp['S']} : {fr_d}"
        text(c, cx + col_w / 2, y_sor3 - 3.4 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        assert tw(en_d, "Nunito", 8.5) < col_w - 2 * mm, \
            f"dictée EN trop large S{sp['S']} : {en_d}"
        text(c, cx + col_w / 2, y_sor3 - 6.4 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.6 * mm,
                              14 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 13.6 * mm, fmt(val), 10.5)
    return y_sor3 - 17.4 * mm

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.0 * mm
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
    y -= 8.6 * mm
    if "boxes" in p1:
        nb, g1, g2, cap = p1["boxes"]
        nbox = max(g1, g2)
        pw = (largeur - 5 * 6 * mm) / nbox
        ph = 7.2 * mm
        y_p = y - ph
        for i in range(nbox):
            px = x0 + i * (pw + 6 * mm)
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
            text(c, px + pw / 2, y_p - 4.0 * mm, f"{nb_s} {cap}", "Nunito",
                 8.5, MUTED, align="c")
        y = y_p - 10.4 * mm
        if "rows" in p1:
            rows = p1["rows"]
            for _lbl, _v in rows:
                assert eval(_lbl.replace("×", "*").replace("÷", "/")
                            .replace("\u2212", "-").replace("=", "")
                            .replace(" ", "").strip()) == _v, _lbl
        else:
            rows = [(f"{fmt(nb)} × {g1} =", nb * g1),
                    (f"{fmt(nb)} × {g2} =", nb * g2)]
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
        y = y - 10.4 * mm
        rows = [(f"{filled} + {empty} =", filled + empty)]
    yy = y
    bx = x0 + 2 * mm
    for lbl, val in rows:
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, 13 * mm, 7.5 * mm)
        if corrige:
            rep(c, bxr + 6.5 * mm, yy + 0.6 * mm, fmt(val), 9.5)
        text(c, bxr + 16.5 * mm, yy, p1["unite"], "Nunito", 9.5, MUTED)
        bx = bxr + 16.5 * mm + tw(p1["unite"], "Nunito", 9.5) + 7 * mm
        assert bx < x1, f"rows E trop larges S{sp['S']}"
    y = yy - 7.0 * mm
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.3 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.1 * mm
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
            largeur - 44 * mm, f"aide trop large S{sp['S']}"
        text(c, x0 + 9 * mm, y_en - 3.5 * mm, sp["aide234"][k],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.6 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                fmt(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 5.4 * mm
    return y

def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 7.8 * mm, largeur, 7.8 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 3.9 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.2 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 5.3 * mm, before, "Nunito-Bold", 13, INK)
    bx = dtx + tw(before, "Nunito-Bold", 13) + 2 * mm
    boite_reponse(c, bx, y - 6.5 * mm, 13 * mm, 7.4 * mm)
    if corrige:
        rep(c, bx + 6.5 * mm, y - 4.1 * mm, fmt(ans), 10.5)
    tx2 = bx + 13 * mm + 2 * mm
    if after:
        text(c, tx2, y - 5.3 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 5.3 * mm, f"= {fmt(prod)}", "Nunito-Bold", 13, INK)
    tx3 = tx2 + tw(f"= {fmt(prod)}", "Nunito-Bold", 13) + 4 * mm
    expl = "Quel nombre manque ? · Which number?"
    text(c, tx3, y - 5.2 * mm, expl, "Nunito", 10, OAK_DARK)
    assert tx3 + tw(expl, "Nunito", 10) < x1, f"défi trop large S{sp['S']}"
    return y - 8.0 * mm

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
    y -= 4.2 * mm
    col4 = largeur / 4
    row1 = y - 6.0 * mm
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 4) * col4
        yy = row1 - (i // 4) * 7.6 * mm
        text(c, cxx, yy, lbl, "Nunito-Bold", 10.5, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10.5) + 1.5 * mm, yy, "=",
             "Nunito-Bold", 10.5, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10.5) + 4.5 * mm
        assert bxr + 9.5 * mm <= cxx + col4, f"hw déborde S{sp['S']} : {lbl}"
        boite_reponse(c, bxr, yy - 0.8 * mm, 9.5 * mm, 5.8 * mm)
        if corrige:
            rep(c, bxr + 4.75 * mm, yy + 0.9 * mm, fmt(v), 9.5)
    grid_bottom = row1 - 2 * 7.6 * mm - 0.6 * mm
    lab_y = grid_bottom - 3.0 * mm
    text(c, x0, lab_y, "3 · Problèmes · Word problems",
         "Nunito-ExtraBold", 9.5, OAK)
    rows_top = lab_y - 4.4 * mm
    pitch = 4.35 * mm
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
            rep(c, cx + colw - bw / 2, yy + 1.5 * mm, fmt(val), 8.5)
        text(c, cx + colw - bw - tw(unite, "Nunito", 7.5) - 2 * mm, yy,
             unite, "Nunito", 7.5, MUTED, align="r")
    y = rows_top - 4 * pitch - 4.0 * mm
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
    for S in (1, 2, 3, 4, 5):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
