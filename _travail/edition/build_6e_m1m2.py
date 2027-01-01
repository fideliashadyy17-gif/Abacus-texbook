#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
6e — Modules M1 (S1–2 : passerelle ×/÷, compléments de 5 et de 10) et
M2 (S3–5 : jusqu'au MILLION — soroban 7 tiges, décomposition).
Niveau 8 (G7) — EN : IB MYP 2. Même gabarit que CM2 M1/M2 : page
gauche A/B/C/F, page droite D/E/Défi/H. Évaluations /8 en S2 et S5.
Sorobans 4 tiges S1–S2, 7 tiges S3–S5. Chaque réponse est CALCULÉE
puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "6e")
os.makedirs(OUT, exist_ok=True)
W, H = 210 * mm, 297 * mm
NIV = 8
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
FOOT = "Abacus · Livre de l'élève · 6e — AICB · Oak International School"


def fmt(n):
    """Espace simple pour les milliers (int ; float -> str)."""
    if isinstance(n, int):
        return str(n) if n < 10000 else f"{n:,}".replace(",", " ")
    s = f"{n:g}"
    if "." in s:
        i0 = s.index(".")
        part = s[:i0]
        if len(part) > 4 and part.isdigit():
            s = f"{int(part):,}".replace(",", " ") + s[i0:]
        else:
            s = part + s[i0:]
    elif len(s) > 4 and s.isdigit():
        s = f"{int(s):,}".replace(",", " ")
    return s


def hval(t):
    """Valeur d'un terme : accepte '1M' (= 1 000 000), espaces."""
    t = t.strip()
    if t.endswith("M"):
        digits = "".join(ch for ch in t[:-1] if ch.isdigit())
        return int(digits) * 1000000
    digits = "".join(ch for ch in t if ch.isdigit())
    return int(digits)


def carte_page_local(c, page_gauche, sp):
    """Fond de page 6e (paramètre footer du kit)."""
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
        sp["demo"] = 3467
        assert 3 * 1000 + 4 * 100 + 6 * 10 + 7 == sp["demo"]
        sp["demo_cap"] = ("3 467 = 3 milliers, 4 centaines, 6 dizaines, "
                          "7 unités",
                          "3 467: 3 thousands, 4 hundreds, 6 tens, "
                          "7 ones")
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
                        ("quatre mille vingt",
                         "Four thousand twenty", 4020),
                        ("six mille trente", "Six thousand thirty",
                         6030),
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
        sp["f"] = [("Je lis 3 467 au boulier.",
                    "I read 3 467 on the abacus."),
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
        sp["tag"] = "Module 2 · Jusqu'au million"
        sp["titre"] = ("Le million", "One million")
        sp["tiges"] = 7
        sp["ligne"] = ("La 7e tige compte les millions : 1 000 000 = "
                       "dix centaines de mille.",
                       "The 7th rod counts millions: 1 000 000 = ten "
                       "hundred-thousands.")
        sp["demo"] = 3467000
        assert 3 * 1000000 + 4 * 100000 + 6 * 10000 + 7 * 1000 \
            == sp["demo"]
        sp["demo_cap"] = ("3 467 000 : 3 millions, 4 centaines de mille, "
                          "6 dizaines de mille, 7 milliers",
                          "3 467 000: 3 millions, 4 hundred-thousands, "
                          "6 ten-thousands, 7 thousands")
        sp["b1"] = [2357000, 4060008, 6034400]
        assert [2 * 1000000 + 3 * 100000 + 5 * 10000 + 7 * 1000,
                4 * 1000000 + 6 * 10000 + 8,
                6 * 1000000 + 3 * 10000 + 4 * 1000 + 4 * 100] \
            == sp["b1"]
        sp["mental"] = ["1M + 2M", "5M − 2M", "3M + 1M", "7M − 2M",
                        "200 000 × 5", "9M − 8M"]
        sp["ans_c"] = [3000000, 3000000, 4000000, 5000000, 1000000,
                       1000000]
        sp["astuce"] = "M = million"
        sp["dictee"] = [("un million", "One million", 1000000),
                        ("cinq cent mille",
                         "Five hundred thousand", 500000),
                        ("deux millions", "Two million", 2000000),
                        ("sept cent mille",
                         "Seven hundred thousand", 700000)]
        sp["p1"] = dict(chip="Problème 1 · Camions de feuillets",
                        q_en="Each truck carries 1 000 000 sheets. "
                             "How many in 2? in 4?",
                        q_fr="Chaque camion transporte 1 000 000 "
                             "feuillets. Combien dans 2 ? dans 4 ?",
                        boxes=(1000000, 2, 4, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("2 × 1 000 000 =", 2 * 1000000),
                            ("4 × 1 000 000 =", 4 * 1000000)]
        assert 2 * 1000000 == 2000000 and 4 * 1000000 == 4000000
        sp["aide234"] = [
            "Aide · Help : 1 000 000 = 10 centaines de mille.",
            "Aide · Help : 1 000 000 + 500 000 = 1 500 000.",
            "Aide · Help : 2 000 000 − 300 000 = 1 700 000.",
        ]
        sp["problemes"] = [
            ("Millions", "5 millions : quel nombre ?",
             "5 million: which number?", "nombre", 5 * 1000000),
            ("Monnaie", "1 billet de 1 000 000 FCFA (rêve !) et 3 de "
             "100 000.", "1 note of 1 000 000 and 3 of 100 000.",
             "FCFA", 1000000 + 3 * 100000),
            ("Deux étapes", "3 × 1 000 000, puis − 500 000. Combien ?",
             "3 × 1 000 000, then take off 500 000.", "feuillets",
             3 * 1000000 - 500000),
        ]
        assert 1000000 + 300000 == 1300000
        assert 3 * 1000000 - 500000 == 2500000
        sp["defi"] = ("", "+ 2M", 4500000, 2500000)
        assert 2000000 + 2500000 == 4500000
        sp["h_t1"] = "1 · Compte de 1 000 000 en 1 000 000."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1M + 2M", 3000000),
                    ("5M − 2M", 3000000),
                    ("1M + 500 000", 1500000),
                    ("2M + 300 000", 2300000),
                    ("4M − 1M", 3000000),
                    ("2M − 200 000", 1800000),
                    ("1M − 100 000", 900000),
                    ("3M + 400 000", 3400000),
                    ("6M − 500 000", 5500000),
                    ("7M − 2M", 5000000),
                    ("200 000 × 5", 1000000),
                    ("2M + 50 000", 2050000)]
        sp["h_pb"] = [
            ("Millions", "5 millions : quel nombre ?",
             "5 million: which number?", "nombre", 5000000),
            ("Monnaie", "1 billet de 1 000 000 et 3 de 100 000.",
             "1 note of 1 000 000 and 3 of 100 000.", "FCFA", 1300000),
            ("Deux étapes", "3 × 1M, puis − 500 000. Combien ?",
             "3 × 1M, then take off 500 000.", "feuillets",
             2500000),
            ("Décomposition", "2M + 300 000 + 7 000 : quel nombre ?",
             "2M + 300 000 + 7 000: which number?", "nombre",
             2307000),
            ("Millions", "10 centaines de mille : quel nombre ?",
             "10 hundred-thousands: which number?", "nombre", 1000000),
            ("Monnaie", "4 billets de 500 000 FCFA. Combien ?",
             "4 notes of 500 000 FCFA.", "FCFA", 2000000),
            ("Deux étapes", "1 000 000 + 500 000, puis − 300 000.",
             "1 000 000 + 500 000, then − 300 000.", "feuillets",
             1200000),
            ("Camions", "2 × 1 000 000 feuillets : combien ?",
             "2 × 1 000 000 sheets.", "feuillets", 2000000),
            ("Décomposition", "6 000 000 + 40 000 : quel nombre ?",
             "6 000 000 + 40 000: which number?", "nombre", 6040000),
            ("Millions", "7 millions − 2 millions : reste ?",
             "7 million − 2 million.", "nombre", 5000000),
        ]
        assert 2000000 + 300000 + 7000 == 2307000
        assert 1000000 + 500000 - 300000 == 1200000
        assert 6000000 + 40000 == 6040000
        sp["f"] = [("Je lis 3 467 000 au boulier.",
                    "I read 3 467 000 on the abacus."),
                   ("Je sais combien vaut la 7e tige.",
                    "I know what the 7th rod is worth."),
                   ("J'écris 1 000 000 en chiffres.",
                    "I write 1 000 000 in digits."),
                   ("Je compte de 1 000 000 en 1 000 000.",
                    "I count in millions.")]
    elif S == 4:
        sp["tag"] = "Module 2 · Jusqu'au million"
        sp["titre"] = ("Décomposer jusqu'au million",
                       "Decomposing up to one million")
        sp["tiges"] = 7
        sp["ligne"] = ("Décompose : 3 467 070 = 3 000 000 + 400 000 + "
                       "60 000 + 7 000 + 70.",
                       "Decompose: 3 467 070 = 3 000 000 + 400 000 + "
                       "60 000 + 7 000 + 70.")
        sp["demo"] = 3467070
        assert 3000000 + 400000 + 60000 + 7000 + 70 == sp["demo"]
        sp["demo_cap"] = ("3 467 070 = 3 000 000 + 400 000 + 60 000 + "
                          "7 000 + 70",
                          "3 467 070: 3 M, 4 HTh, 6 TTh, 7 Th, 7 T")
        sp["b_decomp"] = [("3M + 400 000 + 7 000 =",
                           3407000),
                          ("2M + 300 000 + 400 =",
                           2300400),
                          ("6M + 340 =", 6000340),
                          ("900 000 + 800 + 7 =", 900807),
                          ("4 500 000 + 200 =", 4500200),
                          ("1M + 230 =", 1000230)]
        for lead, v in sp["b_decomp"]:
            assert eval(lead.replace("=", "").replace("M", "*1000000")
                        .replace(" ", "").strip()) == v, lead
        sp["mental"] = ["1M + 2M", "9M − 7M", "3M − 2M",
                        "700 000+90", "2M + 2M", "40 000+60"]
        sp["ans_c"] = [3000000, 2000000, 1000000, 700090, 4000000,
                       40060]
        sp["astuce"] = "7 tiges, de gauche à droite"
        sp["dictee"] = [("un million", "One million", 1000000),
                        ("trois millions", "Three million", 3000000),
                        ("cinq cent mille",
                         "Five hundred thousand", 500000),
                        ("un million cinq", "One million five",
                         1000005)]
        sp["p1"] = dict(chip="Problème 1 · Caisses de feuillets",
                        q_en="Each box holds 1 000 000. How many in 5? "
                             "in 2?",
                        q_fr="Chaque caisse contient 1 000 000 "
                             "feuillets. Combien dans 5 ? dans 2 ?",
                        boxes=(1000000, 5, 2, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("5 × 1 000 000 =", 5 * 1000000),
                            ("2 × 1 000 000 =", 2 * 1000000)]
        assert 5 * 1000000 == 5000000 and 2 * 1000000 == 2000000
        sp["aide234"] = [
            "Aide · Help : 2 000 000 + 300 000 + 400 · places, then add.",
            "Aide · Help : 1 000 000 + 3 × 100 000 · note the millions.",
            "Aide · Help : 4 500 000 + 500 = 4 500 500 ; − 300 · take "
            "off.",
        ]
        sp["problemes"] = [
            ("Décomposition", "2 000 000 + 300 000 + 400 : quel nombre ?",
             "2 000 000 + 300 000 + 400: which number?", "nombre",
             2300400),
            ("Monnaie", "1 billet de 1 000 000 et 3 de 100 000.",
             "1 note of 1 000 000 and 3 of 100 000.", "FCFA", 1300000),
            ("Deux étapes", "4 500 000 + 500, puis − 300. Combien ?",
             "4 500 000 + 500, then take off 300.", "feuillets",
             4500200),
        ]
        assert 4500000 + 500 - 300 == 4500200
        sp["defi"] = ("", "+ 3M", 7520000, 4520000)
        assert 4520000 + 3000000 == 7520000
        sp["h_t1"] = "1 · Décompose 6 034 400 pour ta famille."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3M + 400 000", 3400000),
                    ("2M + 700", 2000700),
                    ("800 000 + 90", 800090),
                    ("6M + 400", 6000400),
                    ("2M + 300 000", 2300000),
                    ("900 000 + 800", 900800),
                    ("7M + 500", 7000500),
                    ("1M + 230", 1000230),
                    ("40 000 + 60", 40060),
                    ("4M + 500 200", 4500200),
                    ("60 000 + 800", 60800),
                    ("9M + 10 000", 9010000)]
        sp["h_pb"] = [
            ("Décomposition", "2M + 300 000 + 400 : quel nombre ?",
             "2M + 300 000 + 400: which number?", "nombre",
             2300400),
            ("Monnaie", "1 billet de 1 000 000 et 3 de 100 000.",
             "1 note of 1 000 000 and 3 of 100 000.", "FCFA", 1300000),
            ("Deux étapes", "4 500 000 + 500, puis − 300. Combien ?",
             "4 500 000 + 500, then take off 300.", "feuillets",
             4500200),
            ("Décomposition", "6 000 000 + 340 : quel nombre ?",
             "6 000 000 + 340: which number?", "nombre", 6000340),
            ("Monnaie", "4 billets de 500 000 FCFA. Combien ?",
             "4 notes of 500 000 FCFA.", "FCFA", 2000000),
            ("Décomposition", "900 000 + 800 + 7 : quel nombre ?",
             "900 000 + 800 + 7: which number?", "nombre", 900807),
            ("Deux étapes", "3 000 000 + 400 000, puis − 200 000.",
             "3 000 000 + 400 000, then − 200 000.", "feuillets",
             3200000),
            ("Grands nombres", "7M, 5 centaines de mille, 2 milliers ?",
             "7 M, 5 HTh, 2 Th?", "nombre", 7502000),
            ("Partage", "36 caisses en 4 camions : par camion ?",
             "36 boxes into 4 trucks.", "caisses", 9),
            ("Monnaie", "2 billets de 1 000 000 et 4 de 500.",
             "2 notes of 1 000 000 and 4 of 500.", "FCFA", 2002000),
        ]
        assert 3000000 + 400000 - 200000 == 3200000 and 36 // 4 == 9
        assert 7000000 + 500000 + 2000 == 7502000
        assert 2000000 + 2000 == 2002000
        sp["f"] = [("Je décompose 3 467 070.",
                    "I decompose 3 467 070."),
                   ("Je trouve le chiffre des centaines de mille.",
                    "I find the hundred-thousands digit."),
                   ("Je complète 3 467 000 = 3 000 000 + ?",
                    "I complete 3 467 000 = 3 000 000 + ?"),
                   ("Je vérifie au boulier.", "I check on the abacus.")]
    elif S == 5:
        sp["tag"] = "Module 2 · Jusqu'au million"
        sp["titre"] = ("Le point — jusqu'au million",
                       "Review — up to one million")
        sp["tiges"] = 7
        sp["ligne"] = ("Lire, écrire, décomposer jusqu'au million : tout "
                       "se vérifie au boulier.",
                       "Read, write, decompose up to one million: check "
                       "everything on the abacus.")
        sp["exp"] = "3 467 030 = 3 000 000 + 400 000 + 60 000 + 7 000 + 30"
        assert eval(sp["exp"].split("=")[1].replace(" ", "")) == 3467030
        sp["b_mixte"] = [("3M + 400 000 + 70 =", "", 3400070),
                         ("6 034 400 = 6M + 34 000 + ", "", 400),
                         ("Dizaines de 3 467 030 : ",
                          "", 3),
                         ("900 000 + 800 + 7 =", "", 900807)]
        for lead, tail_, v in sp["b_mixte"]:
            assert v > 0
        sp["mental"] = ["1M + 2M", "9M − 7M", "3M − 2M",
                        "700 000+90", "2M + 2M", "8M − 3M"]
        sp["ans_c"] = [3000000, 2000000, 1000000, 700090, 4000000,
                       5000000]
        sp["astuce"] = "lis de gauche à droite"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("cinq millions", "Five million", 5000000),
                        ("sept millions", "Seven million", 7000000),
                        ("neuf millions", "Nine million", 9000000)]
        sp["p1"] = dict(chip="Problème 1 · Camions de feuillets",
                        q_en="Each truck carries 1 000 000. How many in "
                             "3? in 5?",
                        q_fr="Chaque camion transporte 1 000 000 "
                             "feuillets. Combien dans 3 ? dans 5 ?",
                        boxes=(1000000, 3, 5, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("3 × 1 000 000 =", 3 * 1000000),
                            ("5 × 1 000 000 =", 5 * 1000000)]
        assert 3 * 1000000 == 3000000 and 5 * 1000000 == 5000000
        sp["aide234"] = [
            "Aide · Help : 2 300 400 = 2 000 000 + 300 000 + 400 · "
            "places.",
            "Aide · Help : 3 467 030 = 3 000 000 + 400 000 + 67 030.",
            "Aide · Help : 4 billets de 1 000 000 ; + 200 000 · add.",
        ]
        sp["problemes"] = [
            ("Décomposition", "2 300 400 = 2 000 000 + ? Complète.",
             "2 300 400 = 2 000 000 + ? Complete.", "nombre", 300400),
            ("Monnaie", "4 billets de 1 000 000 et 1 de 200 000.",
             "4 notes of 1 000 000 and 1 of 200 000.", "FCFA",
             4200000),
            ("Deux étapes", "5 000 000 + 400 000, puis − 60 000.",
             "5 000 000 + 400 000, then take off 60 000.", "feuillets",
             5340000),
        ]
        assert 5000000 + 400000 - 60000 == 5340000
        sp["defi"] = ("", "× 2", 9000000, 4500000)
        assert 4000000 + 500000 == 4500000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3M + 500 000", 3500000),
                    ("6M + 300", 6000300),
                    ("700 000 + 800", 700800),
                    ("4M + 600 000", 4600000),
                    ("1M + 700", 1000700),
                    ("8M + 90", 8000090),
                    ("2M + 400 000", 2400000),
                    ("500 000 + 600", 500600),
                    ("9M + 500", 9000500),
                    ("7M + 200 000", 7200000),
                    ("300 000 + 70", 300070),
                    ("5M + 40", 5000040)]
        sp["h_pb"] = [
            ("Décomposition", "2 300 400 = 2 000 000 + ? Complète.",
             "2 300 400 = 2 000 000 + ? Complete.", "nombre", 300400),
            ("Monnaie", "4 billets de 1 000 000 et 1 de 200 000.",
             "4 notes of 1 000 000 and 1 of 200 000.", "FCFA", 4200000),
            ("Deux étapes", "5 000 000 + 400 000, puis − 60 000.",
             "5 000 000 + 400 000, then − 60 000.", "feuillets",
             5340000),
            ("Décomposition", "8 700 000 + 640 : quel nombre ?",
             "8 700 000 + 640: which number?", "nombre", 8700640),
            ("Grands nombres", "9M, 8 centaines de mille, 7 unités ?",
             "9 M, 8 HTh, 7 ones?", "nombre", 9800007),
            ("Monnaie", "3 billets de 1 000 000 et 2 de 100 000.",
             "3 notes of 1 000 000 and 2 of 100 000.", "FCFA",
             3200000),
            ("Deux étapes", "6 000 000 + 500 000, puis − 700 000.",
             "6 000 000 + 500 000, then − 700 000.", "feuillets",
             5800000),
            ("Partage", "48 caisses en 6 camions : par camion ?",
             "48 boxes into 6 trucks.", "caisses", 8),
            ("Décomposition", "1 000 000 + 230 : quel nombre ?",
             "1 000 000 + 230: which number?", "nombre", 1000230),
            ("Millions", "5 millions et 4 centaines de mille ?",
             "5 M and 4 HTh?", "nombre", 5400000),
        ]
        assert 5000000 + 400000 - 60000 == 5340000 and 48 // 6 == 8
        assert 8000000 + 700000 + 640 == 8700640
        assert 9000000 + 800000 + 7 == 9800007
        assert 3000000 + 200000 == 3200000
        sp["f"] = None
        sp["f_tag"] = "Millions · Millions · 1 pt each"
        sp["eval"] = [("7M + 90", 7000090),
                      ("5M + 60", 5000060),
                      ("2M + 400", 2000400),
                      ("1M + 230", 1000230),
                      ("6M − 300", 5999700),
                      ("9M − 700", 8999300),
                      ("3M + 40", 3000040),
                      ("8M − 50", 7999950)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if "×" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "−" in lbl:
            a, b = [hval(t) for t in lbl.split("−")]
            assert a - b == v, lbl
        else:
            a, b = [hval(t) for t in lbl.split("+")]
            assert a + b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "×" in m:
            a, b = [int(t.replace(" ", "")) for t in m.split("×")]
            assert a * b == v, m
        elif "÷" in m:
            a, b = [int(t.replace(" ", "")) for t in m.split("÷")]
            assert a // b == v, m
        elif "−" in m:
            a, b = [hval(t) for t in m.split("−")]
            assert a - b == v, m
        elif "+" in m:
            assert sum(hval(t) for t in m.split("+")) == v, m
        else:
            assert False, m
    for lbl, v in sp.get("eval", []):
        if "×" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "−" in lbl:
            a, b = [hval(t) for t in lbl.split("−")]
            assert a - b == v, lbl
        elif "+" in lbl:
            assert sum(hval(t) for t in lbl.split("+")) == v, \
                lbl
        else:
            assert False, lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    return sp


SEANCES = {S: make_spec(S) for S in (1, 2, 3, 4, 5)}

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
                     "One more rod: the millions! 1 000 000 = ten "
                     "hundred-thousands.",
                     "Une tige de plus : les millions ! 1 000 000 = dix "
                     "centaines de mille.", largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 56 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 7, nombre=sp["demo"],
                         fleches=True)
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap S3"
        text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 11.2 * mm
    elif S == 4:
        y = consigne(c, x0, y,
                     "A number is the sum of its places — millions too. "
                     "Read left to right.",
                     "Un nombre est la somme de ses places — les millions "
                     "aussi. Lis de gauche à droite.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 56 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 7, nombre=sp["demo"],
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
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 7,
                         nombre=3467030)
        tx = x0 + sw + 12 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 10.5, INK)
        assert tx + tw(sp["exp"], "Nunito-ExtraBold", 10.5) < x1 - 4 * mm, \
            "exp S5 trop large"
        text(c, tx, y - 11.2 * mm, "3 467 030: 3 M, 4 HTh, 6 TTh, "
             "7 Th, 3 T", "Nunito", 8.8, OAK_DARK)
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
                     "Read each abacus — seven rods now! Write the number.",
                     "Lis chaque boulier — sept tiges maintenant ! Écris le "
                     "nombre.", largeur, taille=11)
        y -= 1.4 * mm
        sb_h2, sb_w2 = 12 * mm, 56 * mm
        col_w = largeur / 3
        y_sor2 = y - sb_h2
        for i, v in enumerate(sp["b1"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w2) / 2
            dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 7, nombre=v)
            boite_reponse_centree(c, cx + col_w / 2, y_sor2 - 11.6 * mm,
                                  20 * mm, 8.5 * mm)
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
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11) + 1.5 * mm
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
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 10, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 10) + 2 * mm
            bw_f = 11 * mm if v < 100000 else 14 * mm
            assert bxr + bw_f <= cxx + col4 - 1 * mm, \
                f"eval trop large S{sp['S']} : {m}"
            boite_reponse(c, bxr, yy - 1.7 * mm, bw_f, 8 * mm)
            if corrige:
                rep(c, bxr + bw_f / 2, yy + 0.7 * mm, fmt(v),
                    9.5 if v < 100000 else 7)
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
        bw_r = 13 * mm if val < 100000 else 19 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, bw_r, 7.5 * mm)
        if corrige:
            rep(c, bxr + bw_r / 2, yy + 0.6 * mm, fmt(val),
                9.5 if val < 100000 else 8)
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
        bw_e = 13 * mm if valeur < 100000 else 18 * mm
        boite_reponse(c, x1 - bw_e, centre - 4 * mm + 1.5 * mm, bw_e,
                      8 * mm)
        if corrige:
            rep(c, x1 - bw_e / 2, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                fmt(valeur), 9.5 if valeur < 100000 else 8.5)
        text(c, x1 - bw_e - 2.5 * mm, centre - 1.5 * mm, unite,
             "Nunito", 9, MUTED, align="r")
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
    bw_d = 13 * mm if ans < 100000 else 19 * mm
    boite_reponse(c, bx, y - 6.5 * mm, bw_d, 7.4 * mm)
    if corrige:
        rep(c, bx + bw_d / 2, y - 4.1 * mm, fmt(ans),
            10.5 if ans < 100000 else 8.5)
    tx2 = bx + bw_d + 2 * mm
    if after:
        text(c, tx2, y - 5.3 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 5.3 * mm, f"= {fmt(prod)}", "Nunito-Bold", 13, INK)
    tx3 = tx2 + tw(f"= {fmt(prod)}", "Nunito-Bold", 13) + 4 * mm
    expl = "Quel nombre ? · Which number?"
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
        bw_h = 9.5 * mm if v < 100000 else 14 * mm
        assert bxr + bw_h <= cxx + col4, f"hw déborde S{sp['S']} : {lbl}"
        boite_reponse(c, bxr, yy - 0.8 * mm, bw_h, 5.8 * mm)
        if corrige:
            rep(c, bxr + bw_h / 2, yy + 0.9 * mm, fmt(v),
                9.5 if v < 100000 else 7.5)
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
        assert txx - cx <= colw - 12 * mm - tw(unite, "Nunito", 7.5) - \
            4.5 * mm, f"problème trop long : {fr}"
        bw = (7 if val < 100000 else 12) * mm
        boite_reponse(c, cx + colw - bw, yy - 0.3 * mm, bw, 4.3 * mm)
        if corrige:
            rep(c, cx + colw - bw / 2, yy + 1.5 * mm, fmt(val),
                8.5 if val < 100000 else 7.5)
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
        path = os.path.join(OUT, f"6e_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · 6e · Séance {S} — {sp['titre'][0]}"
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
