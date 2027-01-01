#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KG (Maternelle 2, Niveau 1) — Modules M1 (S1-2 : passerelle, le soroban
et les perles) et M2 (S3-5 : compter et écrire de 0 à 10).
Gabarit CE2 adapté à la maternelle : DIRECT uniquement (aucune formule),
contenu pictural (points à compter, bouliers à lire, comparaisons),
évaluations notées /8 en S2 et S5. Bilingue EN au-dessus, FR en dessous.
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "KG")
os.makedirs(OUT, exist_ok=True)

W, H = 210 * mm, 297 * mm
NIV = 1
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
TIGES = 2          # soroban KG : dizaines + unités (nombres 0-10)
MUL3 = False        # CM1 : × posée 3 chiffres × 1 chiffre
MUL22 = False       # CM2 : × posée 2 chiffres × 2 chiffres
LIM = 10 ** TIGES - 1   # borne haute des nombres (99 = 2 tiges)
C10 = False        # CE1 : complément à 10 (échange 10 terres = 1 dizaine)

MOTS_FR = {0: "zéro", 1: "un", 2: "deux", 3: "trois", 4: "quatre",
           5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix",
           11: "onze", 12: "douze", 13: "treize", 14: "quatorze",
           15: "quinze", 16: "seize", 17: "dix-sept", 18: "dix-huit",
           19: "dix-neuf", 20: "vingt"}
MOTS_EN = {0: "Zero", 1: "One", 2: "Two", 3: "Three", 4: "Four",
           5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine",
           10: "Ten", 11: "Eleven", 12: "Twelve", 13: "Thirteen",
           14: "Fourteen", 15: "Fifteen", 16: "Sixteen", 17: "Seventeen",
           18: "Eighteen", 19: "Nineteen", 20: "Twenty"}

# ---- composition 21-99 (règles françaises : 21/31/41/51/61/71 « et »,
#      80 quatre-vingts, 81-89 quatre-vingt-X, 90-99 quatre-vingt-dix-X)
_TENS_FR = {30: "trente", 40: "quarante", 50: "cinquante", 60: "soixante",
            70: "soixante-dix", 80: "quatre-vingts", 90: "quatre-vingt-dix"}
_TENS_EN = {30: "Thirty", 40: "Forty", 50: "Fifty", 60: "Sixty",
            70: "Seventy", 80: "Eighty", 90: "Ninety"}
MOTS_FR.update({20: "vingt"})
MOTS_FR.update(_TENS_FR)
MOTS_EN.update({20: "Twenty"})
MOTS_EN.update(_TENS_EN)
for _t, _name in [(20, "vingt")] + list(_TENS_FR.items()):
    for _u in range(1, 10):
        _n = _t + _u
        if _n in MOTS_FR:
            continue
        if _t == 70:
            MOTS_FR[_n] = ("soixante et onze" if _u == 1
                           else "soixante-" + MOTS_FR[10 + _u])
        elif _t == 80:
            MOTS_FR[_n] = "quatre-vingt-" + MOTS_FR[_u]
        elif _t == 90:
            MOTS_FR[_n] = "quatre-vingt-" + MOTS_FR[10 + _u]
        elif _u == 1:
            MOTS_FR[_n] = _name + " et un"
        else:
            MOTS_FR[_n] = _name + "-" + MOTS_FR[_u]
for _t, _name_en in [(20, "Twenty")] + list(_TENS_EN.items()):
    for _u in range(1, 10):
        _n = _t + _u
        if _n not in MOTS_EN:
            MOTS_EN[_n] = _name_en + "-" + MOTS_EN[_u].lower()
assert MOTS_FR[21] == "vingt et un" and MOTS_FR[71] == "soixante et onze"
assert MOTS_FR[79] == "soixante-dix-neuf" and MOTS_FR[80] == "quatre-vingts"
assert MOTS_FR[84] == "quatre-vingt-quatre"
assert MOTS_FR[91] == "quatre-vingt-onze"
assert MOTS_FR[95] == "quatre-vingt-quinze"
assert MOTS_FR[99] == "quatre-vingt-dix-neuf"
assert MOTS_EN[47] == "Forty-seven" and MOTS_EN[90] == "Ninety"
assert set(MOTS_FR) == set(range(100)) == set(MOTS_EN)

# ---- centaines 100-999 (CE1 : soroban 3 tiges) — additif
_CENTS_FR = {1: "cent", 2: "deux cent", 3: "trois cent", 4: "quatre cent",
             5: "cinq cent", 6: "six cent", 7: "sept cent",
             8: "huit cent", 9: "neuf cent"}
_CENTS_EN = {1: "One hundred", 2: "Two hundred", 3: "Three hundred",
             4: "Four hundred", 5: "Five hundred", 6: "Six hundred",
             7: "Seven hundred", 8: "Eight hundred", 9: "Nine hundred"}
for _c in range(1, 10):
    MOTS_FR[_c * 100] = _CENTS_FR[_c] + ("s" if _c > 1 else "")
    MOTS_EN[_c * 100] = _CENTS_EN[_c]
    for _r in range(1, 100):
        _n = _c * 100 + _r
        MOTS_FR[_n] = _CENTS_FR[_c] + " " + MOTS_FR[_r]
        MOTS_EN[_n] = _CENTS_EN[_c] + " " + MOTS_EN[_r].lower()
MOTS_FR[1000] = "mille"
MOTS_EN[1000] = "One thousand"
assert MOTS_FR[100] == "cent" and MOTS_FR[200] == "deux cents"
assert MOTS_FR[285] == "deux cent quatre-vingt-cinq"
assert MOTS_FR[121] == "cent vingt et un"
assert MOTS_FR[999] == "neuf cent quatre-vingt-dix-neuf"
assert MOTS_EN[105] == "One hundred five"
assert MOTS_EN[340] == "Three hundred forty"
assert set(MOTS_FR) == set(range(1001)) == set(MOTS_EN)

# ---- milliers 1001-99 999 (CM1 : soroban 4 tiges ; « mille » invariable)
#      — additif
for _k in range(1, 100):
    _bf = "mille" if _k == 1 else MOTS_FR[_k] + " mille"
    _be = ("One thousand" if _k == 1
           else MOTS_EN[_k] + " thousand")
    for _r in range(0, 1000):
        _n = _k * 1000 + _r
        if _r == 0:
            MOTS_FR[_n] = _bf
            MOTS_EN[_n] = _be
        else:
            MOTS_FR[_n] = _bf + " " + MOTS_FR[_r]
            MOTS_EN[_n] = _be + " " + MOTS_EN[_r].lower()
assert MOTS_FR[1234] == "mille deux cent trente-quatre"
assert MOTS_FR[2100] == "deux mille cent"
assert MOTS_FR[2500] == "deux mille cinq cents"
assert MOTS_FR[10000] == "dix mille"
assert MOTS_FR[12500] == "douze mille cinq cents"
assert MOTS_FR[99000] == "quatre-vingt-dix-neuf mille"
assert MOTS_EN[1234] == "One thousand two hundred thirty-four"
assert MOTS_EN[2500] == "Two thousand five hundred"
assert set(MOTS_FR) == set(range(100000)) == set(MOTS_EN)

COTES = {"triangle": 3, "carré": 4, "rectangle": 4, "étoile": 5}

def dessiner_forme(c, cx, cy, r, forme, couleur):
    if forme == "triangle":
        polygon(c, [(cx, cy + r), (cx - 0.9 * r, cy - 0.7 * r),
                    (cx + 0.9 * r, cy - 0.7 * r)], fill=couleur)
    elif forme == "carré":
        rect(c, cx - r, cy - r, 2 * r, 2 * r, fill=couleur)
    elif forme == "rectangle":
        rect(c, cx - r, cy - 0.65 * r, 2 * r, 1.3 * r, fill=couleur)
    elif forme == "étoile":
        etoile(c, cx, cy, r, fill=couleur)
    else:
        circle(c, cx, cy, r, fill=couleur)

def suite_suivante(t_s):
    parts = [p.strip() for p in t_s.replace("?", "").split(",") if p.strip()]
    vals = [int(x) for x in parts]
    assert len(vals) >= 3, t_s
    step = vals[1] - vals[0]
    for i in range(1, len(vals) - 1):
        assert vals[i + 1] - vals[i] == step, t_s
    assert step != 0
    return vals[-1] + step

def calc_val(a, op, b):
    if op == "+":
        if C10:
            # CE1 : l'échange C10 (retenue) est visible tige par tige ;
            # le total reste sur TIGES tiges.
            assert 0 <= a + b <= LIM, "hors tiges (CE1)"
            return a + b
        assert 0 <= a + b <= 99 and a % 10 + b % 10 <= 9 \
            and a // 10 + b // 10 <= 9, "retenue interdite (CI)"
        return a + b
    if op == "\u00d7":
        # CE2 : tables \u00d72-9 et \u00d7 pos\u00e9e 2 chiffres \u00d7 1 chiffre ;
        # CM1 (MUL3) : \u00d7 pos\u00e9e 3 chiffres \u00d7 1 chiffre ;
        # CM2 (MUL22) : \u00d7 pos\u00e9e 2 chiffres \u00d7 2 chiffres
        # (pas de \u00d73\u00d72 avant la 6e). Le produit reste sur TIGES tiges.
        assert 2 <= b <= (99 if MUL22 else 9), "\u00d7 b hors r\u00e8gle"
        assert 1 <= a <= (99 if b > 9 else (999 if MUL3 else 99)), \
            "\u00d7 a hors r\u00e8gle"
        assert a * b <= LIM, "\u00d7 hors r\u00e8gle"
        return a * b
    if op == "\u00f7":
        # CE2 : \u00f7 comme inverse de \u00d7 (pas de \u00f7 au boulier) ;
        # partage exact, quotient sur TIGES tiges.
        assert 2 <= b <= 9 and a % b == 0 and a // b <= LIM, \
            "\u00f7 hors r\u00e8gle (CE2)"
        return a // b
    if op == "\u00f7r":
        # CM2 : \u00f7 pos\u00e9e AVEC reste (reste non nul) —
        # renvoie « q r r » (texte), ex. « 12 r 4 ».
        assert 2 <= b <= 9 and a % b != 0 and 1 <= a <= LIM, \
            "\u00f7r hors r\u00e8gle (CM2)"
        return f"{a // b} r {a % b}"
    if C10:
        # CE1 : l'échange C10 (emprunt) est visible ; jamais sous 0.
        assert a > b, "emprunt interdit (CE1)"
        return a - b
    assert a > b and a // 10 >= b // 10, "emprunt interdit (CI)"
    # C5 : retirer k (1-4) sans terres suffisantes -> on retire la
    # perle du ciel (5) et on remet l'ami 5-k ; jamais sous 0.
    assert a % 10 >= b % 10 or (b <= 4 and a % 10 >= 5
                                and b > a % 10 - 5), \
        "emprunt interdit (CI)"
    return a - b


def op_affiche(op):
    """Symbole affiché : « ÷r » (division avec reste) se rend « ÷ »."""
    return "\u00f7" if op == "\u00f7r" else op


def pv_val(pv):
    """Valeur d'une décomposition (m, c, d, u), (c, d, u) ou (d, u)."""
    if len(pv) == 4:
        return 1000 * pv[0] + 100 * pv[1] + 10 * pv[2] + pv[3]
    if len(pv) == 3:
        return 100 * pv[0] + 10 * pv[1] + pv[2]
    return 10 * pv[0] + pv[1]

# ------------------------------------------------------------------ données
def make_spec(S):
    assert 1 <= S <= 5
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 1 · Passerelle" if S <= 2
                 else "Module 2 · Nombres 0–10")
    # bande de nombres 1..10 : 3 trous (réponses calculées)
    sp["band_holes"] = {1: (2, 4, 6), 2: (1, 5, 8), 3: (2, 6, 9),
                        4: (3, 5, 7), 5: (2, 6, 9)}[S]
    assert len(set(sp["band_holes"])) == 3

    if S == 1:
        sp["titre"] = ("Le soroban et les perles", "The soroban and the beads")
        sp["ligne_t"] = ("1 perle de la terre = 1. 1 perle du ciel = 5. "
                         "Une tige pleine = 9.",
                         "1 earth bead is 1. 1 heaven bead is 5. "
                         "A full rod is 9.")
        sp["cons_A"] = ("Count the beads on each abacus. Say each number "
                        "out loud.",
                        "Compte les perles de chaque boulier. Dis chaque "
                        "nombre à voix haute.")
        sp["a_sor"] = [2, 5, 7]
        sp["captions"] = ["2 · deux", "5 · cinq", "7 · sept"]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [4, 9, 10])
        sp["c_items"] = [("dots", 3, 3), ("dots", 6, 6), ("dots", 1, 1),
                         ("dots", 8, 8), ("dots", 5, 5), ("dots", 2, 2)]
        sp["astuce"] = "7 : 5 du ciel, 2 de la terre."
        sp["dictee"] = [("quatre", "Four", 4), ("dix", "Ten", 10),
                        ("deux", "Two", 2), ("sept", "Seven", 7)]
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "Aïcha a 6 billes et son frère en a 3. Compte "
             "toutes les billes.",
             "Aïsha has 6 marbles and her brother has 3. Count all the "
             "marbles.", "billes", 6 + 3),
            ("Monnaie", "Une pièce vaut 1 FCFA. Yao a 5 pièces. Combien "
             "de FCFA ?",
             "One coin is 1 FCFA. Yao has 5 coins. How many FCFA?",
             "FCFA", 5),
            ("Retrait", "8 oiseaux sont sur l'arbre. 2 s'envolent. "
             "Combien restent ?",
             "8 birds sit on the tree. 2 fly away. How many are left?",
             "oiseaux", 8 - 2)]
        sp["aides"] = [
            "Aide · Help : commence à 6, puis 7, 8, 9 · start at 6, then "
            "7, 8, 9.",
            "Aide · Help : compte les pièces une par une · count the coins "
            "one by one.",
            "Aide · Help : montre 8, enlève 2 · set 8, take 2 away."]
        sp["defi"] = ("5 du ciel et 4 de la terre :",
                      "perles", 5 + 4)
        sp["hw"] = [4, 7, 2, 9, 1, 10, 6, 3]
        sp["hw_pb"] = ("Il y a 4 chaises et 3 tabourets. Compte : combien "
                       "en tout ?",
                       "4 chairs and 3 stools. Count them all.",
                       "objets", 4 + 3)
        sp["t1"] = "Compte de 1 à 10 à voix haute."
        sp["selfcheck"] = [
            ("Je montre 5 sur le boulier.", "I can show 5 on the abacus."),
            ("Je compte de 1 à 10.", "I can count from 1 to 10."),
            ("La perle du ciel vaut 5.", "The heaven bead is 5."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 2:
        sp["titre"] = ("Le point — les perles", "Check-up — the beads")
        sp["ligne_t"] = ("Compte chaque perle : la terre vaut 1, le ciel "
                         "vaut 5. Tige vide = 0.",
                         "Count each bead: earth is 1, heaven is 5. "
                         "Empty rod is 0.")
        sp["cons_A"] = ("Review: read the abacuses, then complete the "
                        "number band.",
                        "Révise : lis les bouliers, puis complète la bande "
                        "de nombres.")
        sp["a_sor"] = [5, 9, 3]
        sp["captions"] = ["5 · cinq", "9 · neuf", "3 · trois"]
        sp["cons_B"] = ("Count the dots and write the number.",
                        "Compte les points et écris le nombre.")
        sp["b_items"] = ("dots", [6, 10, 4])
        sp["c_items"] = [("dots", 7, 7), ("dots", 2, 2), ("dots", 9, 9),
                         ("dots", 4, 4), ("dots", 1, 1), ("dots", 8, 8)]
        sp["astuce"] = "Tige vide = 0 : c'est zéro."
        sp["dictee"] = [("dix", "Ten", 10), ("trois", "Three", 3),
                        ("six", "Six", 6), ("neuf", "Nine", 9)]
        sp["eval_items"] = [("soroban", 3), ("soroban", 8), ("soroban", 5),
                            ("soroban", 10), ("soroban", 2), ("soroban", 9),
                            ("soroban", 6), ("soroban", 1)]
        sp["eval_ans"] = [v for _, v in sp["eval_items"]]
        sp["eval_consg"] = ("Read each abacus. Write the number. 1 point "
                            "each.",
                            "Lis chaque boulier. Écris le nombre. 1 point "
                            "par réponse.")
        sp["p1"] = dict(nb=3, k=3,
                        q_en="Each basket holds 3 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 3 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("3 + 3 + 3 =", 3 + 3 + 3)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "5 balles rouges et 4 balles bleues. Compte "
             "les balles.",
             "5 red balls and 4 blue balls. Count the balls.", "balles",
             5 + 4),
            ("Monnaie", "Ali a 2 pièces et 3 pièces. Combien de pièces ?",
             "Ali has 2 coins and 3 coins. How many coins?", "pièces",
             2 + 3),
            ("Retrait", "7 chèvres sont dans le champ. 1 part. Combien "
             "restent ?",
             "7 goats are in the field. 1 leaves. How many are left?",
             "chèvres", 7 - 1)]
        sp["aides"] = [
            "Aide · Help : 5, puis 6, 7, 8, 9 · 5, then 6, 7, 8, 9.",
            "Aide · Help : compte 2, puis 3 de plus · count 2, then 3 more.",
            "Aide · Help : montre 7, enlève 1 · set 7, take 1 away."]
        sp["defi"] = ("5 doigts et 5 doigts :",
                      "doigts", 5 + 5)
        sp["hw"] = [5, 3, 8, 1, 10, 4, 7, 2]
        sp["hw_pb"] = ("6 poules et 2 poussins. Compte : combien ?",
                       "6 hens and 2 chicks. Count them.",
                       "volailles", 6 + 2)
        sp["t1"] = "Compte de 10 à 1 à voix haute."

    elif S == 3:
        sp["titre"] = ("Compter et écrire de 0 à 10",
                       "Counting and writing 0 to 10")
        sp["ligne_t"] = ("Les chiffres s'écrivent 0, 1, 2, 3, 4, 5, 6, 7, "
                         "8, 9, 10.",
                         "Digits are written 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, "
                         "10.")
        sp["cons_A"] = ("Count 1 to 10 on the abacus, then complete the "
                        "number band.",
                        "Compte de 1 à 10 sur le boulier, puis complète la "
                        "bande.")
        sp["a_sor"] = [0, 1, 10]
        sp["captions"] = ["0 · zéro", "1 · un", "10 · dix"]
        sp["cons_B"] = ("Count the dots and write the number.",
                        "Compte les points et écris le nombre.")
        sp["b_items"] = ("dots", [2, 7, 5])
        sp["c_items"] = [("dots", 4, 4), ("dots", 9, 9), ("dots", 1, 1),
                         ("dots", 6, 6), ("dots", 10, 10), ("dots", 3, 3)]
        sp["astuce"] = "10 : 1 perle de dizaine."
        sp["dictee"] = [("zéro", "Zero", 0), ("cinq", "Five", 5),
                        ("un", "One", 1), ("huit", "Eight", 8)]
        sp["p1"] = dict(nb=2, k=4,
                        q_en="Each basket holds 4 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 4 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("4 + 4 =", 4 + 4)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "3 mangues vertes et 5 mangues jaunes. Compte "
             "les mangues.",
             "3 green mangoes and 5 yellow mangoes. Count the mangoes.",
             "mangues", 3 + 5),
            ("Monnaie", "Une pomme coûte 4 FCFA et une autre 5 FCFA. "
             "Combien pour les deux ?",
             "One apple costs 4 FCFA, another 5 FCFA. How much for both?",
             "FCFA", 4 + 5),
            ("Deux étapes", "6 billes, puis 2 de plus, puis 1 de plus. "
             "Combien ?",
             "6 marbles, then 2 more, then 1 more. How many?", "billes",
             6 + 2 + 1)]
        sp["aides"] = [
            "Aide · Help : 3, puis 4, 5, 6, 7, 8 · 3, then 4, 5, 6, 7, 8.",
            "Aide · Help : 4 et 5, compte tout · 4 and 5, count them all.",
            "Aide · Help : montre 6, puis 8, puis 9 · set 6, then 8, then 9."]
        sp["defi"] = ("10 = 5 au ciel, combien au sol ?",
                      "perles", 10 - 5)
        sp["hw"] = [8, 1, 6, 10, 2, 5, 9, 4]
        sp["hw_pb"] = ("2 oiseaux, puis 4 oiseaux. Combien ?",
                       "2 birds, then 4 birds. How many?",
                       "oiseaux", 2 + 4)
        sp["t1"] = "Écris les nombres de 0 à 10."
        sp["selfcheck"] = [
            ("Je compte de 0 à 10.", "I can count from 0 to 10."),
            ("J'écris les chiffres de 0 à 9.", "I can write digits 0 to 9."),
            ("Je compte des objets jusqu'à 10.",
             "I can count objects up to 10."),
            ("Je montre 10 sur le boulier.", "I can show 10 on the abacus.")]

    elif S == 4:
        sp["titre"] = ("Représenter et comparer", "Representing and comparing")
        sp["ligne_t"] = ("Le plus grand a plus de perles. Le plus petit a "
                         "moins de perles.",
                         "Greater means more beads. Smaller means fewer "
                         "beads.")
        sp["cons_A"] = ("Read each abacus, then complete the number band.",
                        "Lis chaque boulier, puis complète la bande de "
                        "nombres.")
        sp["a_sor"] = [9, 2, 6]
        sp["captions"] = ["9 · neuf", "2 · deux", "6 · six"]
        sp["cons_B"] = ("Two groups: write the greater number.",
                        "Deux groupes : écris le plus grand nombre.")
        sp["b_items"] = ("compare", [(4, 7), (9, 2), (6, 8)])
        sp["c_items"] = [("cmp", "4 ou 6 : + grand ?", max(4, 6)),
                         ("cmp", "9 ou 2 : + grand ?", max(9, 2)),
                         ("cmp", "7 ou 3 : + petit ?", min(7, 3)),
                         ("cmp", "5 ou 8 : + grand ?", max(5, 8)),
                         ("cmp", "10 ou 1 : + petit ?", min(10, 1)),
                         ("cmp", "2 ou 7 : + grand ?", max(2, 7))]
        sp["astuce"] = "Compte, puis compare."
        sp["dictee"] = [("six", "Six", 6), ("un", "One", 1),
                        ("dix", "Ten", 10), ("quatre", "Four", 4)]
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Comparaison", "Aïcha a 8 billes, Ali a 3 billes. Qui a le "
             "plus ? Combien de plus ?",
             "Aïsha has 8 marbles, Ali has 3. Who has more? How many "
             "more?", "billes", 8 - 3),
            ("Monnaie", "Une pomme coûte 6 FCFA, une poire 4 FCFA. "
             "Combien de plus pour la pomme ?",
             "An apple costs 6 FCFA, a pear 4 FCFA. How much more for the "
             "apple?", "FCFA", 6 - 4),
            ("Retrait", "10 perles sur le boulier. On enlève 4. Combien "
             "restent ?",
             "10 beads on the abacus. Take away 4. How many are left?",
             "perles", 10 - 4)]
        sp["aides"] = [
            "Aide · Help : 8, enlève 3 : 7, 6, 5 · 8, take away 3: 7, 6, 5.",
            "Aide · Help : 6 moins 4, montre-le au boulier · show 6 minus 4.",
            "Aide · Help : montre 10, enlève 4 · set 10, take away 4."]
        sp["defi"] = ("7 ou 9 ? Le plus grand :", "", 9)
        sp["hw"] = [3, 9, 5, 10, 1, 7, 2, 8]
        sp["hw_pb"] = ("9 perles. On enlève 3. Combien restent ?",
                       "9 beads. Take away 3. How many are left?",
                       "perles", 9 - 3)
        sp["t1"] = "Compare les objets de la maison."
        sp["selfcheck"] = [
            ("Je compare deux groupes.", "I can compare two groups."),
            ("Je trouve le plus grand.", "I can find the greater one."),
            ("Je trouve le plus petit.", "I can find the smaller one."),
            ("Je montre 6 et 9 sur le boulier.",
             "I can show 6 and 9 on the abacus.")]

    else:
        sp["titre"] = ("Le point — nombres de 0 à 10",
                       "Check-up — numbers 0 to 10")
        sp["ligne_t"] = ("Montre le nombre sur le boulier, puis écris-le.",
                         "Show the number on the abacus, then write it.")
        sp["cons_A"] = ("Review numbers 0 to 10: abacuses, then the number "
                        "band.",
                        "Révise les nombres de 0 à 10 : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [1, 8, 4]
        sp["captions"] = ["1 · un", "8 · huit", "4 · quatre"]
        sp["cons_B"] = ("Count the dots and write the number.",
                        "Compte les points et écris le nombre.")
        sp["b_items"] = ("dots", [6, 2, 9])
        sp["c_items"] = [("dots", 5, 5), ("dots", 8, 8), ("dots", 2, 2),
                         ("dots", 10, 10), ("dots", 4, 4), ("dots", 7, 7)]
        sp["astuce"] = "0 = vide, 10 = 1 dizaine."
        sp["dictee"] = [("sept", "Seven", 7), ("deux", "Two", 2),
                        ("huit", "Eight", 8), ("cinq", "Five", 5)]
        sp["eval_items"] = [("soroban", 7), ("soroban", 10), ("soroban", 2),
                            ("soroban", 9), ("dots", 5), ("dots", 3),
                            ("dots", 8), ("dots", 6)]
        sp["eval_ans"] = [v for _, v in sp["eval_items"]]
        sp["eval_consg"] = ("Read each abacus or count the dots. Write the "
                            "number. 1 point each.",
                            "Lis le boulier ou compte les points. Écris le "
                            "nombre. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "4 lapins et 5 lapins. Compte les lapins.",
             "4 rabbits and 5 rabbits. Count the rabbits.", "lapins",
             4 + 5),
            ("Monnaie", "Maman a 8 pièces. Elle donne 3 pièces. Combien "
             "lui restent ?",
             "Mum has 8 coins. She gives away 3. How many are left?",
             "pièces", 8 - 3),
            ("Deux étapes", "10 perles. On enlève 2, puis 3. Combien "
             "restent ?",
             "10 beads. Take away 2, then 3. How many are left?", "perles",
             10 - 2 - 3)]
        sp["aides"] = [
            "Aide · Help : 4, puis 5, 6, 7, 8, 9 · 4, then 5, 6, 7, 8, 9.",
            "Aide · Help : montre 8, enlève 3 · set 8, take away 3.",
            "Aide · Help : montre 10, enlève 2, puis 3 · set 10, take 2 "
            "then 3."]
        sp["defi"] = ("Le plus petit entre 6 et 10 :", "", 6)
        sp["hw"] = [7, 4, 10, 2, 9, 1, 6, 3]
        sp["hw_pb"] = ("3 chèvres, puis 6 chèvres. Combien ?",
                       "3 goats, then 6 goats. How many?",
                       "chèvres", 3 + 6)
        sp["t1"] = "Compte de 1 à 10, puis de 10 à 1."

    return verifier(sp)

def verifier(sp):
# ------------------------------------------------------------------ vérifications

    sp.setdefault("band_from", 1)
    assert (sp["band_from"] - 1) % 10 == 0
    assert all(0 <= i <= 9 for i in sp["band_holes"])
    sp["band_ans"] = [sp["band_from"] + i for i in sp["band_holes"]]
    sp.setdefault("hw_ans", list(sp["hw"]))
    assert len(sp["hw_ans"]) == 8
    for v in sp["a_sor"]:
        assert 0 <= v <= LIM
    rev = {w: k for k, w in MOTS_FR.items()}
    rev.update(COTES)
    for kind, payload, val in sp["c_items"]:
        if kind == "dots":
            assert 1 <= payload <= 10 and payload == val
        elif kind == "seq":
            assert suite_suivante(payload) == val, payload
        else:
            t_s = payload
            if t_s.count("/") == 1 and " de " in t_s \
                    and " : " not in t_s:
                f_s, n_s = t_s.split(" de ")
                num_s, den_s = f_s.split("/")
                n_i, num_i, den_i = int(n_s), int(num_s), int(den_s)
                assert 1 <= num_i < den_i <= 12 and n_i % den_i == 0 \
                    and n_i > 0, t_s
                assert val == n_i * num_i // den_i, t_s
            elif t_s.count("/") == 2 and " : " not in t_s \
                    and (" + " in t_s or " \u2212 " in t_s):
                p_s, q_s = (t_s.split(" + ") if " + " in t_s
                            else t_s.split(" \u2212 "))
                a_s, d1_s = p_s.split("/")
                b_s, d2_s = q_s.split("/")
                a_i, b_i = int(a_s), int(b_s)
                assert d1_s == d2_s, t_s
                d_i = int(d1_s)
                if " + " in t_s:
                    assert a_i + b_i <= d_i and val \
                        == f"{a_i + b_i}/{d_i}", t_s
                else:
                    assert a_i > b_i and val == f"{a_i - b_i}/{d_i}", t_s
            elif t_s.startswith("quotient de ") and " \u00f7 " in t_s:
                a_s, b_s = t_s.split("quotient de ")[1].split(" \u00f7 ")
                a_i, b_i = int(a_s), int(b_s)
                assert b_i * (a_i // b_i) != a_i and a_i // b_i == val, t_s
            elif t_s.startswith("reste de ") and " \u00f7 " in t_s:
                a_s, b_s = t_s.split("reste de ")[1].split(" \u00f7 ")
                a_i, b_i = int(a_s), int(b_s)
                assert a_i % b_i != 0 and a_i % b_i == val, t_s
            elif " ou " in t_s or ("/" in t_s and " : " in t_s):
                head_s = t_s.split(" :")[0]
                sep = " ou " if " ou " in head_s else "/"
                nombres = [int(x) for x in head_s.split(sep)]
                assert len(nombres) >= 2 and len(set(nombres)) >= 1, t_s
                if len(set(nombres)) == 1:
                    assert val == nombres[0], t_s   # égalité
                else:
                    cible = max(nombres) if "+ grand" in t_s \
                        else min(nombres)
                    assert val == cible, t_s
            elif " \u00d7 " in t_s and " + " in t_s:
                # mixte : a \u00d7 b + c (vérification du reste)
                a_s, rest_s = t_s.split(" \u00d7 ")
                b_s, c_s = rest_s.split(" + ")
                assert int(a_s) * int(b_s) + int(c_s) == val, t_s
            elif " \u00d7 " in t_s:
                a_s, b_s = t_s.split(" \u00d7 ")
                assert int(a_s) * int(b_s) == val, t_s
            elif " \u00f7r " in t_s:
                # division avec reste : « A \u00f7r B » -> « q r r »
                a_s, b_s = t_s.split(" \u00f7r ")
                a_i, b_i = int(a_s), int(b_s)
                assert a_i % b_i != 0 \
                    and val == f"{a_i // b_i} r {a_i % b_i}", t_s
            elif " \u00f7 " in t_s:
                a_s, b_s = t_s.split(" \u00f7 ")
                assert int(a_s) % int(b_s) == 0 and \
                    int(a_s) // int(b_s) == val, t_s
            elif " + " in t_s:
                a_s, b_s = t_s.split(" + ")
                assert int(a_s) + int(b_s) == val, t_s
            elif " \u2212 " in t_s:
                a_s, b_s = t_s.split(" \u2212 ")
                assert int(a_s) - int(b_s) == val, t_s
            elif t_s.startswith("moiti\u00e9 de "):
                a_i = int(t_s.split("moiti\u00e9 de ")[1])
                assert a_i % 2 == 0 and val == a_i // 2, t_s
            elif t_s.startswith("tiers de "):
                a_i = int(t_s.split("tiers de ")[1])
                assert a_i % 3 == 0 and val == a_i // 3, t_s
            elif t_s.startswith("quart de "):
                a_i = int(t_s.split("quart de ")[1])
                assert a_i % 4 == 0 and val == a_i // 4, t_s
            elif " centaine" in t_s and "dizaine" in t_s:
                a_s, r_s = t_s.split(" centaine", 1)
                a_i = rev[a_s] if a_s in rev else int(a_s)
                r_s = r_s.lstrip("s").lstrip(", ")
                b_s, r2 = r_s.split(" dizaine", 1)
                b_i = rev[b_s] if b_s in rev else int(b_s)
                r2 = r2.lstrip("s").lstrip(" et ")
                if "unit" in r2:
                    c_s = r2.split(" unit")[0]
                    c_i = rev[c_s] if c_s in rev else int(c_s)
                else:
                    c_i = 0
                assert val == 100 * a_i + 10 * b_i + c_i, t_s
            elif " centaine" in t_s:
                a_s, r_s = t_s.split(" centaine", 1)
                a_i = rev[a_s] if a_s in rev else int(a_s)
                assert r_s.lstrip("s").strip() == "", t_s
                assert val == 100 * a_i, t_s
            elif t_s.isdigit():
                assert int(t_s) == val, t_s
            elif " dizaine" in t_s and " et " in t_s:
                a_s, rest_s = t_s.split(" dizaine", 1)
                mid_s, rest_s = rest_s.split(" et ", 1)
                assert mid_s.strip("") in ("s", ""), t_s
                b_s = rest_s.split(" unit")[0]
                assert val == 10 * int(a_s) + int(b_s), t_s
            elif " dizaine" in t_s:
                a_s, rest_s = t_s.split(" dizaine", 1)
                assert rest_s.strip("s ") == "", t_s
                a_i = rev[a_s] if a_s in rev else int(a_s)
                assert val == 10 * a_i, t_s
            elif " et " in t_s:
                a_s, b_s = t_s.split(" et ")
                assert rev.get(a_s) is not None and rev.get(b_s) is not None, t_s
                assert rev[a_s] + rev[b_s] == val, t_s
            elif t_s in rev:
                assert rev[t_s] == val, t_s
            else:
                raise AssertionError(t_s)
    for fr_w, en_w, val in sp["dictee"]:
        if " et " in fr_w:
            a_s, b_s = fr_w.split(" et ")
            assert rev.get(a_s) is not None and rev.get(b_s) is not None, fr_w
            assert rev[a_s] + rev[b_s] == val, (fr_w, val)
        else:
            assert MOTS_FR[val] == fr_w and MOTS_EN[val] == en_w, (fr_w, val)
    kind_b, payload_b = sp["b_items"]
    if kind_b == "soroban":
        assert all(0 <= v <= LIM for v in payload_b)
    elif kind_b == "dots":
        assert all(1 <= v <= 10 for v in payload_b)
    elif kind_b == "dec":
        for ten, extra in payload_b:
            assert ten == 10 and 0 <= extra <= 10 and 10 + extra <= 20
    elif kind_b in ("add", "sub"):
        for a, b in payload_b:
            assert 0 <= a <= 10 and 0 <= b <= 10
            if kind_b == "add":
                assert 1 <= a + b <= 10
            else:
                assert 0 <= a - b <= 10 and a > b
    elif kind_b == "seq":
        for t_s in payload_b:
            assert 0 <= suite_suivante(t_s) <= 20
    elif kind_b == "shape":
        assert all(t_s in COTES for t_s in payload_b)
    elif kind_b == "pv":
        for pv_i in payload_b:
            assert len(pv_i) in (2, 3, 4) and all(0 <= x <= 9
                                                  for x in pv_i)
            assert pv_i != tuple([0] * len(pv_i))
    elif kind_b == "calc":
        for a, op, b in payload_b:
            if op in ("\u00d7", "\u00f7", "\u00f7r"):
                calc_val(a, op, b)   # CE2-CM2 : tables, partages, reste
            else:
                assert op in ("+", "\u2212")
                calc_val(a, "+" if op == "+" else "-", b)
    elif kind_b == "mix":
        for sub_kind, payload_i in payload_b:
            if sub_kind == "calc":
                calc_val(*payload_i)
            elif sub_kind == "add":
                assert 0 <= payload_i[0] + payload_i[1] <= 20
            elif sub_kind == "sub":
                assert payload_i[0] > payload_i[1]
                assert 0 <= payload_i[0] - payload_i[1] <= 20
            elif sub_kind == "soroban":
                assert 0 <= payload_i <= 20
            elif sub_kind == "dots":
                assert 1 <= payload_i <= 10
            elif sub_kind == "seq":
                assert 0 <= suite_suivante(payload_i) <= 20
            else:
                assert payload_i in COTES
    else:
        for a, b in payload_b:
            assert 1 <= a <= 99 and 1 <= b <= 99 and a != b
    assert 1 <= sp["p1"]["nb"] <= 3 and 1 <= sp["p1"]["k"] <= 10
    assert 0 <= sp["p1"].get("loose", 0) <= 10
    for chip, fr_p, en_p, unite, val in sp["problemes"]:
        assert 0 <= val <= (100 if TIGES == 2 else LIM + 1)
    assert 0 <= sp["defi"][2] <= (100 if TIGES == 2 else LIM + 1)
    assert len(sp["hw"]) == 8
    for it, va in zip(sp["hw"], sp["hw_ans"]):
        if isinstance(it, tuple) and it[0] == "calc":
            exp = calc_val(*it[1])
        elif isinstance(it, tuple):
            assert it[0] in ("add", "sub")
            a, b = it[1]
            exp = a + b if it[0] == "add" else a - b
        else:
            assert 1 <= it <= LIM
            exp = it
        assert va == exp, (it, va)
    assert 0 <= sp["hw_pb"][3] <= (100 if TIGES == 2 else LIM + 1)
    if "eval_items" in sp:
        assert len(sp["eval_items"]) == 8
        assert len(sp["eval_ans"]) == 8
        for (kind, payload), va in zip(sp["eval_items"], sp["eval_ans"]):
            if kind in ("soroban", "dots"):
                assert payload == va
            elif kind == "shape":
                assert va == COTES[payload]
            elif kind == "seq":
                assert va == suite_suivante(payload)
            elif kind == "calc":
                assert va == calc_val(*payload)
            elif kind == "pv":
                assert va == pv_val(payload)
            elif kind in ("add", "sub"):
                a, b = payload
                assert va == (a + b if kind == "add" else a - b)
            else:
                raise AssertionError(kind)
    return sp

SEANCES = {S: make_spec(S) for S in range(1, 6)}

def carte_page_local(c, page_gauche, sp):
    return carte_page(c, W, H, page_gauche=page_gauche,
                      numero=sp["pages"][0 if page_gauche else 1],
                      niveau=NIV,
                      footer=f"Abacus · Livre de l'élève · "
                             f"{NIVEAU[NIV][1]} — AICB · Oak "
                             f"International School")

def rep(c, x, y, s, size=10, align="c"):
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)


def points_ligne(c, x, cy, n, r=1.15 * mm, gap=2.3 * mm, col=ACC):
    """n points pleins alignés (comptage pictural)."""
    for i in range(n):
        circle(c, x + i * gap, cy, r, fill=col)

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
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, sp["tag"], ACC_P,
              couleur_texte=OAK_DARK, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm

# ------------------------------------------------------------------ PAGE GAUCHE
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, True, sp)
    y = entete(c, sp)
    largeur = x1 - x0

    # ---------------- A · Je découvre
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y, sp["cons_A"][0], sp["cons_A"][1], largeur,
                 taille=12)
    y -= 1.5 * mm
    sb_h, sb_w = 12 * mm, 30 * mm
    n = 3
    gapx = (largeur - n * sb_w) / (n - 1)
    y_sor = y - sb_h
    for i, v in enumerate(sp["a_sor"]):
        sx = x0 + i * (sb_w + gapx)
        dessiner_soroban(c, sx, y_sor, sb_w, sb_h, TIGES, nombre=v,
                         fleches=True)
        tc_c = 10
        while tw(sp["captions"][i], "Nunito-Bold", tc_c) \
                > (sb_w + gapx - 4 * mm) and tc_c > 7.0:
            tc_c -= 0.25
        text(c, sx + sb_w / 2, y_sor - 4.0 * mm, sp["captions"][i],
             "Nunito-Bold", tc_c, OAK_DARK, align="c")
    y = y_sor - 6 * mm
    # bande de nombres 1..10 avec 3 trous
    bw = (largeur - 44 * mm - 9 * 3 * mm) / 10
    bh_ = 8.5 * mm
    yb = y - bh_ / 2 - 4.25 * mm
    bfrom = sp.get("band_from", 1)
    text(c, x0, yb + bh_ / 2 - 1.6 * mm, f"De {bfrom} à {bfrom + 9}",
         "Nunito-Bold", 10.5, INK)
    text(c, x0, yb + bh_ / 2 + 1.4 * mm, f"From {bfrom} to {bfrom + 9}",
         "Nunito", 8.5, OAK_DARK)
    bx0_ = x0 + 44 * mm
    k_ans = 0
    for i in range(10):
        bx = bx0_ + i * (bw + 3 * mm)
        if i in sp["band_holes"]:
            rrect(c, bx, yb, bw, bh_, 1.8, fill=BLANC, stroke=ACC, lw=0.9)
            if corrige:
                rep(c, bx + bw / 2, yb + bh_ / 2 - 1.5 * mm,
                    str(sp["band_ans"][k_ans]), 11)
            k_ans += 1
            if not corrige:
                ligne_points(c, bx + bw * 0.18, yb + bh_ / 2 - 1.2 * mm,
                             bw * 0.64, couleur=ACC)
        else:
            rrect(c, bx, yb, bw, bh_, 1.8, fill=ACC)
            text(c, bx + bw / 2, yb + bh_ / 2 - 1.5 * mm,
                 str(bfrom + i),
                 "Nunito-ExtraBold", 11.5, BLANC, align="c")
        if i < 9:
            fleche_droite(c, bx + bw + 0.4 * mm, yb + bh_ / 2 - 0.8 * mm,
                          2.2 * mm, 1.6 * mm, ACC, 0.8)
    assert k_ans == 3
    y = yb - 3.5 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne_t"][0],
                        sp["ligne_t"][1], ACC, chip="COMMENT ?", taille=10)

    # ---------------- B · Je m'entraîne
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y, sp["cons_B"][0], sp["cons_B"][1], largeur,
                 taille=11)
    y -= 1.5 * mm
    kind_b, payload_b = sp["b_items"]
    col_w = largeur / 3
    y_row = y - 11.5 * mm
    for i in range(3):
        cx = x0 + i * col_w
        if kind_b == "soroban":
            sbw, sbh = 24 * mm, 11.5 * mm
            sbx = cx + (col_w - sbw) / 2
            dessiner_soroban(c, sbx, y_row, sbw, sbh, TIGES,
                             nombre=payload_b[i])
        elif kind_b == "dots":
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            n_d = payload_b[i]
            total_d = (n_d - 1) * 2.3 * mm
            points_ligne(c, chx + (chw - total_d) / 2, y_row + 5.75 * mm,
                         n_d, col=ACC)
        elif kind_b == "dec":
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            ten, extra = payload_b[i]
            ccx = chx + chw / 2
            w1 = 9 * 1.7 * mm
            points_ligne(c, ccx - w1 / 2, y_row + 7.1 * mm, 10,
                         r=0.9 * mm, gap=1.7 * mm, col=ACC)
            if extra == 10:
                points_ligne(c, ccx - w1 / 2, y_row + 3.9 * mm, 10,
                             r=0.9 * mm, gap=1.7 * mm, col=ACC)
            elif extra:
                w2 = (extra - 1) * 1.7 * mm
                points_ligne(c, ccx - w2 / 2, y_row + 3.9 * mm, extra,
                             r=0.9 * mm, gap=1.7 * mm, col=GOLD)
        elif kind_b == "seq":
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            t_s = payload_b[i]
            assert tw(t_s, "Nunito-Bold", 10) <= chw - 5 * mm, t_s
            text(c, cx + col_w / 2, y_row + 4.4 * mm, t_s, "Nunito-Bold",
                 10, INK, align="c")
        elif kind_b == "shape":
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            dessiner_forme(c, cx + col_w / 2, y_row + 5.75 * mm,
                           3.6 * mm, payload_b[i], ACC)
        elif kind_b == "pv":
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            pv_i = payload_b[i]
            t_s = (f"{pv_i[0]}m + {pv_i[1]}c + {pv_i[2]}d + {pv_i[3]}u"
                   if len(pv_i) == 4
                   else f"{pv_i[0]}c + {pv_i[1]}d + {pv_i[2]}u"
                   if len(pv_i) == 3 else f"{pv_i[0]}d + {pv_i[1]}u")
            assert tw(t_s, "Nunito-Bold", 12) <= chw - 5 * mm, t_s
            text(c, cx + col_w / 2, y_row + 4.6 * mm, t_s, "Nunito-Bold",
                 12, INK, align="c")
        elif kind_b == "calc":
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            a, op, b = payload_b[i]
            t_s = f"{a} {op_affiche(op)} {b}"
            assert tw(t_s, "Nunito-Bold", 12) <= chw - 5 * mm, t_s
            text(c, cx + col_w / 2, y_row + 4.6 * mm, t_s, "Nunito-Bold",
                 12, INK, align="c")
        elif kind_b == "mix":
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            sub_kind, payload_i = payload_b[i]
            if sub_kind in ("add", "sub"):
                a, b = payload_i
                op_s = "+" if sub_kind == "add" else "\u2212"
                wa = (a - 1) * 1.9 * mm
                wb = (b - 1) * 1.9 * mm
                tot = wa + 4.5 * mm + wb
                assert tot <= chw - 4 * mm, f"S{sp['S']} B : groupe large"
                xs = chx + (chw - tot) / 2
                points_ligne(c, xs, y_row + 5.75 * mm, a, r=1.0 * mm,
                             gap=1.9 * mm, col=ACC)
                text(c, xs + wa + 2.25 * mm, y_row + 4.4 * mm, op_s,
                     "Nunito-Bold", 12, INK, align="c")
                points_ligne(c, xs + wa + 4.5 * mm, y_row + 5.75 * mm, b,
                             r=1.0 * mm, gap=1.9 * mm, col=GOLD)
            elif sub_kind == "soroban":
                dessiner_soroban(c, chx + chw - 26 * mm, y_row + 0.9 * mm,
                                 24 * mm, 9.2 * mm, TIGES, nombre=payload_i)
            elif sub_kind == "seq":
                assert tw(payload_i, "Nunito-Bold", 10) <= chw - 5 * mm
                text(c, cx + col_w / 2, y_row + 4.4 * mm, payload_i,
                     "Nunito-Bold", 10, INK, align="c")
            else:
                dessiner_forme(c, cx + col_w / 2, y_row + 5.75 * mm,
                               3.6 * mm, payload_i, ACC)
        elif kind_b in ("add", "sub"):
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            a, b = payload_b[i]
            op_s = "+" if kind_b == "add" else "\u2212"
            wa = (a - 1) * 1.9 * mm
            wb = (b - 1) * 1.9 * mm
            tot = wa + 4.5 * mm + wb
            assert tot <= chw - 4 * mm, f"S{sp['S']} B : groupe large"
            xs = chx + (chw - tot) / 2
            points_ligne(c, xs, y_row + 5.75 * mm, a, r=1.0 * mm,
                         gap=1.9 * mm, col=ACC)
            text(c, xs + wa + 2.25 * mm, y_row + 4.4 * mm, op_s,
                 "Nunito-Bold", 12, INK, align="c")
            points_ligne(c, xs + wa + 4.5 * mm, y_row + 5.75 * mm, b,
                         r=1.0 * mm, gap=1.9 * mm, col=GOLD)
        else:
            a, b = payload_b[i]
            chw, chh = col_w - 6 * mm, 10.5 * mm
            chx = cx + 3 * mm
            rrect(c, chx, y_row + 0.5 * mm, chw, chh, 2, fill=ACC_P)
            wa = (a - 1) * 1.9 * mm
            wb = (b - 1) * 1.9 * mm
            x_a = chx + 4 * mm
            x_b = chx + chw - 4 * mm - wb
            assert x_a + wa < x_b - 3 * mm, f"S{sp['S']} B : groupes serrés"
            points_ligne(c, x_a, y_row + 5.75 * mm, a, r=1.0 * mm,
                         gap=1.9 * mm, col=ACC)
            points_ligne(c, x_b, y_row + 5.75 * mm, b, r=1.0 * mm,
                         gap=1.9 * mm, col=GOLD)
        boite_reponse_centree(c, cx + col_w / 2, y_row - 10.5 * mm, 12 * mm,
                              8.5 * mm)
        if corrige:
            if kind_b in ("soroban", "dots"):
                v_ans = payload_b[i]
            elif kind_b == "dec":
                v_ans = 10 + payload_b[i][1]
            elif kind_b == "add":
                v_ans = payload_b[i][0] + payload_b[i][1]
            elif kind_b == "sub":
                v_ans = payload_b[i][0] - payload_b[i][1]
            elif kind_b == "seq":
                v_ans = suite_suivante(payload_b[i])
            elif kind_b == "shape":
                v_ans = COTES[payload_b[i]]
            elif kind_b == "calc":
                a, op, b = payload_b[i]
                v_ans = calc_val(a, op, b)
            elif kind_b == "pv":
                v_ans = pv_val(payload_b[i])
            elif kind_b == "mix":
                sub_kind, payload_i = payload_b[i]
                if sub_kind == "calc":
                    v_ans = calc_val(*payload_i)
                elif sub_kind == "add":
                    v_ans = payload_i[0] + payload_i[1]
                elif sub_kind == "sub":
                    v_ans = payload_i[0] - payload_i[1]
                elif sub_kind == "seq":
                    v_ans = suite_suivante(payload_i)
                elif sub_kind == "shape":
                    v_ans = COTES[payload_i]
                else:
                    v_ans = payload_i
            else:
                v_ans = max(payload_b[i][0], payload_b[i][1])
            rep(c, cx + col_w / 2, y_row - 7.9 * mm, str(v_ans), 10.5)
    y = y_row - 10.5 * mm - 1.4 * mm

    # ---------------- C · Je compte de tête
    y = bande_bloc(c, x0, y, largeur, "C", "Je compte de tête",
                   "Mental maths", ACC)
    y -= 2 * mm
    yb_con = consigne(c, x0, y, "Answer before your friend counts to 3!",
                      "Réponds avant que ton camarade compte jusqu'à 3 !",
                      largeur - 62 * mm, taille=11)
    pil_w = 58 * mm
    px = x1 - pil_w
    py = yb_con + 0.5 * mm
    rrect(c, px, py, pil_w, y - py, 2, fill=GOLD_PALE, stroke=GOLD, lw=0.7)
    etoile(c, px + 4.5 * mm, (py + y) / 2, 2.6 * mm, fill=GOLD)
    text(c, px + 9.5 * mm, y - 3.4 * mm, "Astuce · Tip :", "Nunito-Bold",
         9, HexColor("#8A5A16"))
    assert tw(sp["astuce"], "Nunito-Bold", 9) <= 46 * mm, sp["astuce"]
    text(c, px + 9.5 * mm, y - 8.0 * mm, sp["astuce"], "Nunito-Bold", 9, INK)
    y = yb_con - 2 * mm
    col3 = largeur / 3
    for i, (kind, payload, val) in enumerate(sp["c_items"]):
        cxx = x0 + (i % 3) * col3
        yy = y - 8.6 * mm - (i // 3) * 8.6 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.4 * mm, 1.8, fill=ACC_P)
        if kind == "dots":
            n_d = payload
            total_d = (n_d - 1) * 2.3 * mm
            points_ligne(c, cxx + 4 * mm, yy + 1.9 * mm, n_d, r=1.15 * mm,
                         gap=2.3 * mm, col=ACC)
            dx = cxx + 4 * mm + total_d + 3 * mm
        else:
            t_s = payload
            assert tw(t_s, "Nunito-Bold", 10) <= 35 * mm, t_s
            text(c, cxx + 4 * mm, yy, t_s, "Nunito-Bold", 10, INK)
            dx = cxx + 4 * mm + tw(t_s, "Nunito-Bold", 10) + 2.5 * mm
        dw = col3 - 6 * mm - (dx - cxx) - 2.5 * mm
        assert dw >= 10 * mm, f"S{sp['S']} C : ligne trop courte"
        if corrige:
            rep(c, dx + dw / 2, yy, str(val), 11)
        else:
            ligne_points(c, dx, yy, dw, couleur=ACC)
    y = y - 8.6 * mm - 8.6 * mm - 1.8 * mm

    # ---------------- F · Je fais le point (ou ÉVALUATION notée)
    if "eval_items" in sp:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point — Évaluation",
                       "Self-check — scored assessment · 1 pt each", OAK)
        y -= 2 * mm
        y = consigne(c, x0, y, sp["eval_consg"][0], sp["eval_consg"][1],
                     largeur, taille=10)
        y -= 1.4 * mm
        col4 = largeur / 4
        row_h = 10.5 * mm
        for i, (kind, payload) in enumerate(sp["eval_items"]):
            cxx = x0 + (i % 4) * col4
            yy = y - row_h - (i // 4) * row_h
            num_item(c, cxx, yy + 1.8 * mm, str(i + 1), OAK, r=2.6 * mm)
            bxr = cxx + col4 - 12.5 * mm
            va = sp["eval_ans"][i]
            if kind == "soroban":
                dessiner_soroban(c, cxx + 8 * mm, yy + 0.3 * mm, 22 * mm,
                                 9.5 * mm, TIGES, nombre=payload)
            elif kind == "shape":
                dessiner_forme(c, (cxx + 8 * mm + bxr - 2 * mm) / 2,
                               yy + 5.0 * mm, 3.4 * mm, payload, ACC)
            elif kind == "seq":
                zl, zr = cxx + 8 * mm, bxr - 2 * mm
                assert tw(payload, "Nunito-Bold", 9) <= zr - zl, payload
                text(c, (zl + zr) / 2, yy + 5.0 * mm, payload,
                     "Nunito-Bold", 9, INK, align="c")
            elif kind == "pv":
                t_s = (f"{payload[0]}m + {payload[1]}c + {payload[2]}d"
                       f" + {payload[3]}u"
                       if len(payload) == 4
                       else f"{payload[0]}c + {payload[1]}d + "
                            f"{payload[2]}u"
                       if len(payload) == 3
                       else f"{payload[0]}d + {payload[1]}u")
                zl, zr = cxx + 8 * mm, bxr - 2 * mm
                taille_pv = 9
                while taille_pv > 7 and tw(t_s, "Nunito-Bold",
                                           taille_pv) > zr - zl:
                    taille_pv -= 0.5
                assert tw(t_s, "Nunito-Bold", taille_pv) <= zr - zl, t_s
                text(c, (zl + zr) / 2, yy + 5.0 * mm, t_s,
                     "Nunito-Bold", taille_pv, INK, align="c")
            elif kind == "calc":
                a, op, b = payload
                t_s = f"{a} {op_affiche(op)} {b}"
                zl, zr = cxx + 8 * mm, bxr - 2 * mm
                assert tw(t_s, "Nunito-Bold", 9) <= zr - zl, t_s
                text(c, (zl + zr) / 2, yy + 5.0 * mm, t_s,
                     "Nunito-Bold", 9, INK, align="c")
            elif kind in ("add", "sub"):
                a, b = payload
                op_s = "+" if kind == "add" else "\u2212"
                wa = (a - 1) * 1.5 * mm
                wb = (b - 1) * 1.5 * mm
                tot = wa + 3.5 * mm + wb
                zl, zr = cxx + 8 * mm, bxr - 2 * mm
                assert tot <= zr - zl, f"S{sp['S']} éval : groupe large"
                xs = (zl + zr) / 2 - tot / 2
                points_ligne(c, xs, yy + 5.0 * mm, a, r=0.85 * mm,
                             gap=1.5 * mm, col=ACC)
                text(c, xs + wa + 1.75 * mm, yy + 3.6 * mm, op_s,
                     "Nunito-Bold", 11, INK, align="c")
                points_ligne(c, xs + wa + 3.5 * mm, yy + 5.0 * mm, b,
                             r=0.85 * mm, gap=1.5 * mm, col=GOLD)
            else:
                if payload <= 10:
                    total_d = (payload - 1) * 2.2 * mm
                    points_ligne(c, cxx + 9 * mm, yy + 5.0 * mm, payload,
                                 r=1.1 * mm, gap=2.2 * mm, col=ACC)
                else:
                    n2 = payload - 10
                    w1 = 9 * 1.6 * mm
                    w2 = (n2 - 1) * 1.6 * mm
                    ccx = (cxx + 8 * mm + bxr - 2 * mm) / 2
                    points_ligne(c, ccx - w1 / 2, yy + 6.6 * mm, 10,
                                 r=0.9 * mm, gap=1.6 * mm, col=ACC)
                    if n2 == 10:
                        points_ligne(c, ccx - w1 / 2, yy + 3.4 * mm, 10,
                                     r=0.9 * mm, gap=1.6 * mm, col=ACC)
                    else:
                        points_ligne(c, ccx - w2 / 2, yy + 3.4 * mm, n2,
                                     r=0.9 * mm, gap=1.6 * mm, col=GOLD)
            boite_reponse(c, bxr, yy + 0.8 * mm, 11 * mm, 7.5 * mm)
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 3.2 * mm, str(va), 10.5)
        y = y - 2 * row_h - 1.4 * mm
        pill = "Mes points · My score :        / 8"
        mw = tw(pill, "Nunito-Bold", 11) + 6 * mm
        rrect(c, x0, y - 7.8 * mm, mw, 7.8 * mm, 3 * mm, fill=OAK_PALE,
              stroke=OAK, lw=0.8)
        text(c, x0 + 3 * mm, y - 5.1 * mm, pill, "Nunito-Bold", 11, OAK_DARK)
        y -= 8.6 * mm
    else:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point",
                       "Self-check — tick what you can do", OAK)
        y -= 2.5 * mm
        for fr_s, en_s in sp["selfcheck"]:
            yy = y - 6.3 * mm
            case_cocher(c, x0, yy - 1.2 * mm)
            text(c, x0 + 8 * mm, yy, fr_s, "Nunito-Bold", 11.5, INK)
            text(c, x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + 2.5 * mm,
                 yy, "· " + en_s, "Nunito", 9.5, OAK_DARK)
            y -= 7.2 * mm
        y -= 2.6 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Ma signature · My signature", "Nunito",
             9.5, MUTED)
        y -= 6 * mm
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ PAGE DROITE
def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, False, sp)
    y = entete(c, sp)
    largeur = x1 - x0

    # ---------------- D · J'écoute (dictée au boulier)
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute",
                   "Listen — abacus dictation", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Your teacher says the number. Show it on your abacus, "
                 "then write it.",
                 "Le maître dit le nombre. Montre-le au boulier, "
                 "écris-le.", largeur, taille=11)
    y -= 1.5 * mm
    col_w = largeur / 4
    sb_w3, sb_h3 = 30 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_w, en_w, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, TIGES, nombre=0,
                         couleur_active=ACC)
        fr_s = f"« {fr_w} »"
        tc_d = 11.5
        while tw(fr_s, "Nunito-Bold", tc_d) > col_w - 1.5 * mm \
                and tc_d > 7.0:
            tc_d -= 0.25
        text(c, cx + col_w / 2, y_sor3 - 4.0 * mm, fr_s,
             "Nunito-Bold", tc_d, INK, align="c")
        te_d = 9.0
        while tw(en_w, "Nunito", te_d) > col_w - 1.5 * mm \
                and te_d > 6.5:
            te_d -= 0.25
        text(c, cx + col_w / 2, y_sor3 - 7.2 * mm, en_w, "Nunito",
             te_d, MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.6 * mm,
                              12 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 14.4 * mm, str(val), 10.5)
    y = y_sor3 - 18.8 * mm

    # ---------------- E · Je résous
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Count with your abacus, then write the answer.",
                 "Compte avec le boulier, puis écris la réponse.", largeur,
                 taille=10.5)
    y -= 1.0 * mm
    # P1 · comptage de paniers
    ch1 = "Problème 1 · Comptage"
    cw1 = tw(ch1, "Nunito-Bold", 8.5) + 5 * mm
    rrect(c, x0, y - 7.8 * mm, cw1, 5 * mm, 2.5 * mm, fill=ACC_P)
    text(c, x0 + cw1 / 2, y - 6.3 * mm, ch1, "Nunito-Bold", 8.5, OAK_DARK,
         align="c")
    qx = x0 + cw1 + 3 * mm
    text(c, qx, y - 3.4 * mm, sp["p1"]["q_en"], "Nunito", 9.5, INK_SOFT)
    text(c, qx, y - 7.4 * mm, sp["p1"]["q_fr"], "Nunito-Bold", 9.5, INK)
    y -= 9.0 * mm
    nb = sp["p1"]["nb"]
    k = sp["p1"]["k"]
    loose = sp["p1"].get("loose", 0)
    assert 1 <= nb <= 3 and 1 <= k <= 10
    pw = min(45 * mm, (largeur - (nb - 1) * 8 * mm) / nb)
    ph = 8.5 * mm
    total_w = nb * pw + (nb - 1) * 8 * mm
    px0 = x0 + (largeur - total_w) / 2
    y_p = y - ph
    step_f = pw / (k + 1)
    r_m = min(2.0 * mm, step_f * 0.42)
    for i in range(nb):
        px = px0 + i * (pw + 8 * mm)
        rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
              stroke=HexColor("#B97745"), lw=0.6)
        arc(c, px, y_p + ph * 0.45, pw, ph * 0.75, 0, 180,
            HexColor("#B97745"), 0.8)
        for j in range(k):
            circle(c, px + (j + 1) * step_f, y_p + ph * 0.74, r_m,
                   fill=HexColor("#E2725B") if j % 2 == 0
                   else HexColor("#F2B134"))
        text(c, px + pw / 2, y_p - 4.0 * mm,
             f"{k} {sp['p1'].get('unite', 'mangues')}", "Nunito", 8.5,
             MUTED, align="c")
    if loose:
        lw2 = loose * 2 * r_m + (loose - 1) * 1.2 * mm
        lx = px0 + total_w + 7 * mm
        assert lx + lw2 <= x1 - 2 * mm, f"S{sp['S']} p1 : vrac déborde"
        for j in range(loose):
            circle(c, lx + r_m + j * (2 * r_m + 1.2 * mm), y_p + ph * 0.74,
                   r_m, fill=HexColor("#E2725B") if j % 2 == 0
                   else HexColor("#F2B134"))
        text(c, lx + lw2 / 2, y_p - 4.0 * mm,
             f"{loose} {sp['p1'].get('unite', 'mangues')}",
             "Nunito", 8.5, MUTED, align="c")
    y = y_p - 9.8 * mm
    yy = y
    bx = x0 + 2 * mm
    for lbl, valeur in sp["p1"]["rows"]:
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, 13 * mm, 7.5 * mm)
        if corrige:
            rep(c, bxr + 6.5 * mm, yy + 0.6 * mm, str(valeur), 10)
        bx = bxr + 16.5 * mm
        text(c, bx, yy, sp["p1"]["unite"], "Nunito", 9.5, MUTED)
        bx = bx + tw(sp["p1"]["unite"], "Nunito", 9.5) + 7 * mm
    y = yy - 6.8 * mm
    # P2-P4 + aides
    for kk, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        lh = 4.6 * mm
        y_fr0 = y - 4 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(kk + 2), ACC, r=2.7 * mm)
        for i, ln in enumerate(lignes):
            text(c, x0 + 9 * mm, y_fr0 - i * lh, ln, "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - (len(lignes) - 1) * lh - 4.7 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        text(c, x0 + 9 * mm, y_en - 4.1 * mm, sp["aides"][kk],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.8 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 6.4 * mm

    # ---------------- Défi
    rrect(c, x0, y - 9 * mm, largeur, 9 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.5 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 6.2 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    txt_d, unite_d, ans_d = sp["defi"]
    text(c, dtx, y - 6.3 * mm, txt_d, "Nunito-Bold", 12, INK)
    bxr = dtx + tw(txt_d, "Nunito-Bold", 12) + 2 * mm
    boite_reponse(c, bxr, y - 7.4 * mm, 11 * mm, 8 * mm)
    if corrige:
        rep(c, bxr + 5.5 * mm, y - 4.9 * mm, str(ans_d), 10.5)
    tx2 = bxr + 14 * mm
    if unite_d:
        text(c, tx2, y - 6.3 * mm, unite_d, "Nunito-Bold", 12, INK)
        tx2 = tx2 + tw(unite_d, "Nunito-Bold", 12) + 4 * mm
    else:
        tx2 = tx2 - 3 * mm
    text(c, tx2, y - 6.2 * mm, "Compte ! · Count!", "Nunito", 10, OAK_DARK)
    assert tx2 + tw("Compte ! · Count!", "Nunito", 10) <= x1 - 2 * mm, \
        f"S{sp['S']} défi déborde"
    y -= 9.2 * mm

    # ---------------- H · À la maison
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.4 * mm
    t1 = sp["t1"]
    t2 = "Fiche à la maison : 8 compte-et-écris, 6 problèmes."
    text(c, x0 + 1.5 * mm, y - 4.4 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.4 * mm, t1, "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1, "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.4 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.4 * mm, t2, "Nunito-Bold", 10.5, INK)
    assert tx + 5.5 * mm + tw(t2, "Nunito-Bold", 10.5) + 2 * mm <= x1, \
        f"S{sp['S']} H : déborde"
    y -= 5.2 * mm
    col4 = largeur / 4
    row1 = y - 7.0 * mm
    row2 = row1 - 9.6 * mm
    for i, item in enumerate(sp["hw"]):
        cxx = x0 + (i % 4) * col4
        yy = row1 if i < 4 else row2
        num_item(c, cxx, yy - 1.1 * mm, str(i + 1), OAK, r=2.4 * mm)
        bxr = cxx + col4 - 11.5 * mm
        zone_l = cxx + 6.5 * mm
        zone_r = bxr - 2 * mm
        zone_cx = (zone_l + zone_r) / 2
        if isinstance(item, tuple) and item[0] == "calc":
            a, op, b = item[1]
            t_s = f"{a} {op_affiche(op)} {b}"
            assert tw(t_s, "Nunito-Bold", 10.5) <= zone_r - zone_l, t_s
            text(c, zone_cx, yy, t_s, "Nunito-Bold", 10.5, INK, align="c")
        elif isinstance(item, tuple):
            a, b = item[1]
            op_s = "+" if item[0] == "add" else "\u2212"
            wa = (a - 1) * 1.3 * mm
            wb = (b - 1) * 1.3 * mm
            tot = wa + 3.0 * mm + wb
            assert tot <= zone_r - zone_l, f"S{sp['S']} H : groupe large"
            xs = zone_cx - tot / 2
            points_ligne(c, xs, yy + 0.6 * mm, a, r=0.8 * mm,
                         gap=1.3 * mm, col=ACC)
            text(c, xs + wa + 1.5 * mm, yy, op_s, "Nunito-Bold", 10, INK,
                 align="c")
            points_ligne(c, xs + wa + 3.0 * mm, yy + 0.6 * mm, b,
                         r=0.8 * mm, gap=1.3 * mm, col=GOLD)
        elif item <= 10:
            total_d = (item - 1) * 2.1 * mm
            assert total_d <= zone_r - zone_l, f"S{sp['S']} H : bande large"
            points_ligne(c, zone_cx - total_d / 2, yy + 0.6 * mm, item,
                         r=1.05 * mm, gap=2.1 * mm, col=ACC)
        elif item <= LIM:
            dessiner_soroban(c, zone_cx - 9 * mm, yy - 2.2 * mm, 18 * mm,
                             7.6 * mm, TIGES, nombre=item)
        else:
            n2 = item - 10
            w1 = 9 * 1.55 * mm
            w2 = (n2 - 1) * 1.55 * mm
            assert max(w1, w2) <= zone_r - zone_l, f"S{sp['S']} H : bande 2L"
            points_ligne(c, zone_cx - w1 / 2, yy + 2.0 * mm, 10,
                         r=0.85 * mm, gap=1.55 * mm, col=ACC)
            if n2 == 10:
                points_ligne(c, zone_cx - w1 / 2, yy - 1.2 * mm, 10,
                             r=0.85 * mm, gap=1.55 * mm, col=ACC)
            else:
                points_ligne(c, zone_cx - w2 / 2, yy - 1.2 * mm, n2,
                             r=0.85 * mm, gap=1.55 * mm, col=GOLD)
        boite_reponse(c, bxr, yy - 0.8 * mm, 9.5 * mm, 6.2 * mm)
        assert bxr + 9.5 * mm <= x1 + 0.5 * mm, f"S{sp['S']} H : déborde"
        if corrige:
            rep(c, bxr + 4.75 * mm, yy + 0.9 * mm, str(sp["hw_ans"][i]), 10)
    grid_bottom = row2 - 0.8 * mm - 6.2 * mm
    pb_y = grid_bottom - 3.8 * mm
    fr_h, en_h, unite_h, ans_h = sp["hw_pb"]
    text(c, x0, pb_y, f"3 · {fr_h}", "Nunito-Bold", 10, INK)
    tx_en = x0 + tw(f"3 · {fr_h}", "Nunito-Bold", 10) + 2.5 * mm
    text(c, tx_en, pb_y + 0.4 * mm, en_h, "Nunito", 8, OAK_DARK)
    bw_h = 12 * mm
    bh_h = 7.2 * mm
    boite_reponse(c, x1 - bw_h, pb_y - 0.6 * mm, bw_h, bh_h)
    if corrige:
        rep(c, x1 - bw_h / 2, pb_y + 1.9 * mm, str(ans_h), 10)
    text(c, x1 - bw_h - tw(unite_h, "Nunito", 9) - 2.5 * mm, pb_y,
         unite_h, "Nunito", 9, MUTED, align="r")
    assert tw(en_h, "Nunito", 8) + (tx_en - x0) < x1 - bw_h - 16 * mm
    y = pb_y - 0.6 * mm - bh_h
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ assemblage
def generer_seance(sp, prefix="KG", niv=1):
    global NIV, ACC, ACC_P
    NIV, ACC, ACC_P = niv, ACCENT[niv], ACCENT_PALE[niv]
    S = sp["S"]
    outdir = os.path.join(os.path.dirname(OUT), prefix)
    os.makedirs(outdir, exist_ok=True)
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(outdir, f"{prefix}_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · {prefix} · Séance {S} — {sp['titre'][0]} "
                   f"(pages {sp['pages'][0]}–{sp['pages'][1]})"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in sorted(SEANCES):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
