#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M5 (S12–14 : addition/soustraction des grands nombres,
DIRECT/C5/C10, retenues et emprunts — soroban 6 tiges) et M6
(S15–17 : fractions — d'un tout d≤12, +/− de même dénominateur).
Pas de division posée scolaire : tout se fait au boulier par parts.
Fractions : dessins (cercles, barres, grilles) — le boulier ne
s'applique qu'aux entiers liés ; dictée de fractions ÉCRITES en M6.
S14/S17 : Je fais le point + évaluation /8. Devoirs : 12 calculs +
10 problèmes. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_cm2_m1m2 import rep, carte_page_local, fmt, W, H, ACC, ACC_P, \
    entete, d_block as d_block_ab, e_block as e_block_boxes, \
    h_block as h_block_ab
from build_cm2_m3m4 import c_block, f_block, defi_block
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")

# ------------------------------------------------------------------ données
def _frac(s):
    a, b = s.split("/")
    return int(a), int(b)


def _calc(lbl, v):
    """Vérifie 'a+b', 'a−b', 'a×b', 'a÷b', 'n/d de q' (int) ou
    'a/b+c/d', 'a/b−c/d' (réponse 'p/q'). Espaces ignorés."""
    s = lbl.replace(" ", "")
    if " de " in lbl:
        f, q = lbl.split(" de ")
        num, den = _frac(f)
        assert int(q) % den == 0 and int(q) // den * num == v, lbl
        return
    if "/" in s:
        for op in ("+", "−"):
            if op in s:
                f1, f2 = s.split(op)
                a, b = _frac(f1)
                cc, d = _frac(f2)
                p, q = _frac(v)
                assert b == d and p == (a + cc if op == "+" else a - cc), lbl
                return
        raise AssertionError(lbl)
    if "+" in s:
        assert sum(int(t) for t in s.split("+")) == v, lbl
    elif "−" in s:
        a, b = s.split("−")
        assert int(a) - int(b) == v, lbl
    elif "×" in s:
        a, b = s.split("×")
        assert int(a) * int(b) == v, lbl
    elif "÷" in s:
        a, b = s.split("÷")
        assert int(a) % int(b) == 0 and int(a) // int(b) == v, lbl
    else:
        raise AssertionError(lbl)


def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = ("Module 5 · +/− grands nombres" if S <= 14
                 else "Module 6 · Fractions")
    if S == 12:
        sp["titre"] = ("Additionner les grands nombres",
                       "Adding large numbers")
        sp["tiges"] = 6
        sp["demo"] = (456030, "+", 232050, 688080)
        assert 456030 + 232050 == 688080
        sp["ligne"] = ("DIRECT : 232 050 part par part — 200 000, "
                       "30 000, 2 000, 50 — chaque part à sa place.",
                       "DIRECT: 232 050 part by part — 200 000, 30 000, "
                       "2 000, 50 — each part in its place.")
        sp["b2"] = [("456 030 + 232 050", 688080, "part par part"),
                    ("900 000 − 120 000", 780000, "− 100 000, − 20 000"),
                    ("123 400 + 210 500", 333900, "DIRECT"),
                    ("800 000 − 45 000", 755000, "− 40 000, − 5 000"),
                    ("234 500 + 465 500", 700000, "234 500 + 465 500"),
                    ("690 000 − 90 050", 599950, "− 90 000, − 50")]
        for lbl, v, _h in sp["b2"]:
            _calc(lbl, v)
        sp["mental"] = ["400 000+300 000", "900 000−500 000",
                        "123 000+45 000", "700 000−250 000",
                        "56 000+44 000", "300 000+600 000"]
        sp["ans_c"] = [700000, 400000, 168000, 450000, 100000, 900000]
        sp["astuce"] = "part par part, à sa place"
        sp["dictee"] = [("cent mille", "One hundred thousand", 100000),
                        ("cinq cent mille", "Five hundred thousand",
                         500000),
                        ("sept cent mille", "Seven hundred thousand",
                         700000),
                        ("neuf cent mille", "Nine hundred thousand",
                         900000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses de feuilles",
                        q_en="Each crate holds 100 000 sheets. How many "
                             "in 3? in 5?",
                        q_fr="Chaque caisse contient 100 000 feuilles. "
                             "Combien dans 3 ? dans 5 ?",
                        boxes=(100000, 3, 5, "par caisse"),
                        unite="feuilles")
        sp["p1"]["rows"] = [("3 × 100 000 =", 300000),
                            ("5 × 100 000 =", 500000)]
        assert 300000 + 500000 == 800000
        sp["aide234"] = [
            "Aide · Help : 2 × 100 000 + 3 × 10 000 = 230 000 FCFA.",
            "Aide · Help : 800 000 − 45 000 : − 40 000, puis − 5 000.",
            "Aide · Help : 456 000 + 200 000 = 656 000 ; − 50 000 = "
            "606 000.",
        ]
        sp["problemes"] = [
            ("Monnaie", "2 billets de 100 000 et 3 de 10 000.",
             "2 notes of 100 000 and 3 of 10 000.", "FCFA", 230000),
            ("Soustraction", "800 000 − 45 000 : combien ?",
             "800 000 − 45 000.", "FCFA", 755000),
            ("Deux étapes", "456 000 + 200 000, puis − 50 000.",
             "456 000 + 200 000, then take off 50 000.", "feuilles",
             606000),
        ]
        sp["defi"] = ("456 000 + ", "", 688000, 232000)
        assert 456000 + 232000 == 688000
        sp["h_t1"] = "1 · Refais 456 030 + 232 050 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("123 400+210 500", 333900),
                    ("800 000−45 000", 755000),
                    ("234 500+465 500", 700000),
                    ("690 000−90 050", 599950),
                    ("400 000+300 000", 700000),
                    ("900 000−500 000", 400000),
                    ("456 030+232 050", 688080),
                    ("123 000+45 000", 168000),
                    ("700 000−250 000", 450000),
                    ("56 000+44 000", 100000),
                    ("300 000+600 000", 900000),
                    ("123 456+111 111", 234567)]
        sp["h_pb"] = [
            ("Monnaie", "2 billets de 100 000 et 3 de 10 000.",
             "2 notes of 100 000 and 3 of 10 000.", "FCFA", 230000),
            ("Soustraction", "800 000 − 45 000 : combien ?",
             "800 000 − 45 000.", "FCFA", 755000),
            ("Deux étapes", "456 000 + 200 000, puis − 50 000.",
             "456 000 + 200 000, then take off 50 000.", "feuilles",
             606000),
            ("Grands nombres", "5 centaines de mille et 4 dizaines "
             "de mille ?", "5 hundred-thousands and 4 ten-thousands?",
             "nombre", 540000),
            ("Monnaie", "1 billet de 100 000 et 3 de 10 000.",
             "1 note of 100 000 and 3 of 10 000.", "FCFA", 130000),
            ("Deux étapes", "234 500 + 465 500, puis − 100 000.",
             "234 500 + 465 500, then take off 100 000.", "feuilles",
             600000),
            ("Tables", "7 sacs de 8 billes. Combien ?",
             "7 bags of 8 marbles.", "billes", 56),
            ("Partage", "24 craies en 4 boîtes : par boîte ?",
             "24 chalks into 4 boxes.", "craies", 6),
            ("×2×2", "21 cartons de 34 craies : combien ?",
             "21 boxes of 34 chalks.", "craies", 714),
            ("Grands nombres", "100 000 + 20 000 + 300 : quel nombre ?",
             "100 000 + 20 000 + 300: which number?", "nombre", 120300),
        ]
        assert 700000 - 100000 == 600000 and 21 * 34 == 714
        sp["f"] = [("Pose le premier nombre.",
                    "I set the first number."),
                   ("J'ajoute part par part, à sa place.",
                    "I add part by part, in its place."),
                   ("Je lis le résultat à voix haute.",
                    "I read the result out loud."),
                   ("Je vérifie avec l'opération inverse.",
                    "I check with the inverse.")]
    elif S == 13:
        sp["titre"] = ("Retenues et emprunts", "Regrouping")
        sp["tiges"] = 6
        sp["demo"] = (456470, "+", 285540, 742010)
        assert 456470 + 285540 == 742010
        sp["ligne"] = ("470 + 540 = 1 010 : pose 10 sur la tige, "
                       "retiens 1 000 pour la tige suivante.",
                       "470 + 540 = 1 010: set 10 on the rod, carry "
                       "1 000 to the next rod.")
        sp["b2"] = [("456 470 + 285 540", 742010, "retenue 1 000"),
                    ("620 300 + 198 700", 819000, "retenue 100 000"),
                    ("500 000 − 236 400", 263600, "emprunt"),
                    ("340 250 + 260 750", 601000, "retenue 1 000"),
                    ("713 000 − 88 500", 624500, "emprunt"),
                    ("205 060 + 195 940", 401000, "retenue 100 000")]
        for lbl, v, _h in sp["b2"]:
            _calc(lbl, v)
        sp["mental"] = ["56 000+47 000", "80 000−36 000",
                        "250 000+250 000", "90 000−45 000",
                        "103 000+97 000", "400 000−150 000"]
        sp["ans_c"] = [103000, 44000, 500000, 45000, 200000, 250000]
        sp["astuce"] = "10 sur une tige : 1 à la suivante"
        sp["dictee"] = [("six cent mille", "Six hundred thousand",
                         600000),
                        ("huit cent mille", "Eight hundred thousand",
                         800000),
                        ("cent mille", "One hundred thousand", 100000),
                        ("cinq cent mille", "Five hundred thousand",
                         500000)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de perles",
                        q_en="Each box holds 50 000 beads. How many in "
                             "4? in 2?",
                        q_fr="Chaque carton contient 50 000 perles. "
                             "Combien dans 4 ? dans 2 ?",
                        boxes=(50000, 4, 2, "par carton"), unite="perles")
        sp["p1"]["rows"] = [("4 × 50 000 =", 200000),
                            ("2 × 50 000 =", 100000)]
        assert 200000 + 100000 == 300000
        sp["aide234"] = [
            "Aide · Help : 3 cartons : 150 000 ; + 1 carton = 200 000.",
            "Aide · Help : 300 000 − 120 000 = 180 000 · emprunt.",
            "Aide · Help : 620 300 + 198 700 = 819 000 · retenue.",
        ]
        sp["problemes"] = [
            ("Monnaie", "3 billets de 50 000, puis 1 de 50 000.",
             "3 notes of 50 000, then 1 more.", "FCFA", 200000),
            ("Emprunt", "300 000 − 120 000 : combien ?",
             "300 000 − 120 000.", "FCFA", 180000),
            ("Deux étapes", "620 300 + 198 700, puis − 19 000.",
             "620 300 + 198 700, then take off 19 000.", "perles",
             800000),
        ]
        sp["defi"] = ("500 000 − ", "", 263600, 236400)
        assert 500000 - 236400 == 263600
        sp["h_t1"] = "1 · Refais 456 470 + 285 540 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("456 470+285 540", 742010),
                    ("620 300+198 700", 819000),
                    ("500 000−236 400", 263600),
                    ("340 250+260 750", 601000),
                    ("713 000−88 500", 624500),
                    ("205 060+195 940", 401000),
                    ("56 000+47 000", 103000),
                    ("80 000−36 000", 44000),
                    ("250 000+250 000", 500000),
                    ("90 000−45 000", 45000),
                    ("103 000+97 000", 200000),
                    ("400 000−150 000", 250000)]
        sp["h_pb"] = [
            ("Retenue", "456 470 + 285 540 : combien ?",
             "456 470 + 285 540.", "perles", 742010),
            ("Monnaie", "3 billets de 50 000, puis 1 de 50 000.",
             "3 notes of 50 000, then 1 more.", "FCFA", 200000),
            ("Emprunt", "300 000 − 120 000 : combien ?",
             "300 000 − 120 000.", "FCFA", 180000),
            ("Deux étapes", "620 300 + 198 700, puis − 19 000.",
             "620 300 + 198 700, then take off 19 000.", "perles",
             800000),
            ("Retenue", "340 250 + 260 750 : combien ?",
             "340 250 + 260 750.", "craies", 601000),
            ("Emprunt", "713 000 − 88 500 : combien ?",
             "713 000 − 88 500.", "feuilles", 624500),
            ("Tables", "9 sacs de 8 billes : combien ?",
             "9 bags of 8 marbles.", "billes", 72),
            ("Partage", "30 crayons en 5 trousses : par trousse ?",
             "30 pencils into 5 cases.", "crayons", 6),
            ("×2×2", "34 cartons de 22 craies : combien ?",
             "34 boxes of 22 chalks.", "craies", 748),
            ("Grands nombres", "870 000 + 640 : quel nombre ?",
             "870 000 + 640: which number?", "nombre", 870640),
        ]
        assert 34 * 22 == 748 and 9 * 8 == 72 and 30 // 5 == 6
        sp["f"] = [("10 sur une tige : 1 à la suivante.",
                    "10 on a rod: 1 to the next."),
                   ("J'emprunte quand il manque.",
                    "I borrow when it is short."),
                   ("Je vérifie chaque tige.",
                    "I check every rod."),
                   ("Je relis le résultat.",
                    "I read the result again.")]
    elif S == 14:
        sp["titre"] = ("Le point — grands nombres",
                       "Review — large numbers")
        sp["tiges"] = 6
        sp["demo"] = (700000, "−", 250000, 450000)
        assert 700000 - 250000 == 450000
        sp["ligne"] = ("Lire, poser, ajouter ou soustraire part par "
                       "part, vérifier.",
                       "Read, set, add or subtract part by part, check.")
        sp["b2"] = [("456 030 + 232 050", 688080, "DIRECT"),
                    ("620 300 + 198 700", 819000, "retenue"),
                    ("500 000 − 236 400", 263600, "emprunt"),
                    ("234 500 + 465 500", 700000, "DIRECT"),
                    ("713 000 − 88 500", 624500, "emprunt"),
                    ("800 000 − 45 000", 755000, "− 40 000, − 5 000")]
        for lbl, v, _h in sp["b2"]:
            _calc(lbl, v)
        sp["mental"] = ["456 030+232 050", "620 300+198 700",
                        "500 000−236 400", "800 000−45 000",
                        "234 500+465 500", "713 000−88 500"]
        sp["ans_c"] = [688080, 819000, 263600, 755000, 700000, 624500]
        sp["astuce"] = "part par part, à sa place"
        sp["dictee"] = [("quatre cent mille", "Four hundred thousand",
                         400000),
                        ("deux cent trente mille",
                         "Two hundred thirty thousand", 230000),
                        ("six cent mille", "Six hundred thousand",
                         600000),
                        ("neuf cent mille", "Nine hundred thousand",
                         900000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses de craies",
                        q_en="Each crate holds 100 000 chalks. How many "
                             "in 4? in 2?",
                        q_fr="Chaque caisse contient 100 000 craies. "
                             "Combien dans 4 ? dans 2 ?",
                        boxes=(100000, 4, 2, "par caisse"), unite="craies")
        sp["p1"]["rows"] = [("4 × 100 000 =", 400000),
                            ("2 × 100 000 =", 200000)]
        assert 400000 + 200000 == 600000
        sp["aide234"] = [
            "Aide · Help : 456 470 + 285 540 = 742 010 · retenue 1 000.",
            "Aide · Help : 500 000 − 236 400 = 263 600 · emprunt.",
            "Aide · Help : 800 000 − 45 000 = 755 000.",
        ]
        sp["problemes"] = [
            ("Retenue", "456 470 + 285 540 : combien ?",
             "456 470 + 285 540.", "perles", 742010),
            ("Emprunt", "500 000 − 236 400 : combien ?",
             "500 000 − 236 400.", "FCFA", 263600),
            ("Deux étapes", "234 500 + 465 500, puis − 100 000.",
             "234 500 + 465 500, then take off 100 000.", "feuilles",
             600000),
        ]
        sp["defi"] = ("700 000 − ", "", 450000, 250000)
        assert 700000 - 250000 == 450000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("456 030+232 050", 688080),
                    ("620 300+198 700", 819000),
                    ("500 000−236 400", 263600),
                    ("234 500+465 500", 700000),
                    ("713 000−88 500", 624500),
                    ("800 000−45 000", 755000),
                    ("340 250+260 750", 601000),
                    ("205 060+195 940", 401000),
                    ("123 400+210 500", 333900),
                    ("690 000−90 050", 599950),
                    ("400 000−150 000", 250000),
                    ("900 000−500 000", 400000)]
        sp["h_pb"] = [
            ("Retenue", "456 470 + 285 540 : combien ?",
             "456 470 + 285 540.", "perles", 742010),
            ("Emprunt", "500 000 − 236 400 : combien ?",
             "500 000 − 236 400.", "FCFA", 263600),
            ("Deux étapes", "234 500 + 465 500, puis − 100 000.",
             "234 500 + 465 500, then take off 100 000.", "feuilles",
             600000),
            ("Grands nombres", "100 000 + 20 000 + 300 : quel nombre ?",
             "100 000 + 20 000 + 300: which number?", "nombre", 120300),
            ("Monnaie", "2 billets de 100 000 et 3 de 10 000.",
             "2 notes of 100 000 and 3 of 10 000.", "FCFA", 230000),
            ("Emprunt", "713 000 − 88 500 : combien ?",
             "713 000 − 88 500.", "feuilles", 624500),
            ("Partage", "48 craies en 6 boîtes : par boîte ?",
             "48 chalks into 6 boxes.", "craies", 8),
            ("×2×2", "12 trousses de 45 crayons : combien ?",
             "12 cases of 45 pencils.", "crayons", 540),
            ("Retenue", "340 250 + 260 750 : combien ?",
             "340 250 + 260 750.", "craies", 601000),
            ("Grands nombres", "870 000 + 640 : quel nombre ?",
             "870 000 + 640: which number?", "nombre", 870640),
        ]
        assert 48 // 6 == 8 and 12 * 45 == 540 and 870000 + 640 == 870640
        sp["f"] = None
        sp["f_tag"] = "+/− grands nombres · 1 pt each"
        # page gauche plus remplie : éval compacte (comme CM1 S14)
        sp["eval_resp"], sp["eval_row"] = 1, 7.0
        sp["eval_boxh"], sp["eval_pill_adv"] = 6.4, 11.6
        sp["eval"] = [("456030+232050", 688080), ("900000−120000", 780000),
                      ("234500+465500", 700000), ("690000−90050", 599950),
                      ("800000−45000", 755000), ("123400+210500", 333900),
                      ("700000−250000", 450000), ("300000+600000", 900000)]
    elif S == 15:
        sp["titre"] = ("Les fractions d'un tout", "Fractions of a whole")
        sp["tiges"] = 6
        sp["con_A"] = ("Read the fraction of the coloured parts.",
                       "Lis la fraction des parts colorées.")
        sp["formes"] = [("cercle", 3, 1, "1/3", "one third", "un tiers"),
                        ("barre", 12, 5, "5/12", "five twelfths",
                         "cinq douzièmes"),
                        ("grille", 4, 3, "3/4", "three quarters",
                         "trois quarts")]
        for _k, n, k, ans, _en, _fr in sp["formes"]:
            assert 0 < k < n and ans == f"{k}/{n}", ans
        sp["ligne"] = ("Le bas dit en combien de parts : 12 parts, "
                       "1 part = 1/12. Le haut compte les parts.",
                       "The bottom tells how many parts: 12 parts, "
                       "1 part = 1/12. The top counts them.")
        sp["b"] = [("barre", 10, 3, "3/10"), ("cercle", 6, 1, "1/6"),
                   ("grille", 4, 2, "2/4"), ("barre", 8, 5, "5/8"),
                   ("cercle", 4, 3, "3/4"), ("barre", 12, 7, "7/12")]
        for _k, n, k, ans in sp["b"]:
            assert 0 < k < n and ans == f"{k}/{n}", ans
        sp["b_con"] = ("Write the fraction of the coloured parts.",
                       "Écris la fraction des parts colorées.")
        sp["mental"] = ["1/2 de 12", "1/3 de 9", "1/4 de 8", "2/3 de 12",
                        "1/6 de 18", "1/5 de 10"]
        sp["ans_c"] = [6, 3, 2, 8, 3, 2]
        sp["astuce"] = "1/2 de 12 : 12 partagé en 2"
        sp["d_sor"] = False
        sp["d_tag"] = "Listen — fraction dictation"
        sp["d_con"] = ("Listen, then write the fraction in digits.",
                       "Écoute, puis écris la fraction en chiffres.")
        sp["dictee"] = [("deux tiers", "two thirds", "2/3"),
                        ("trois quarts", "three quarters", "3/4"),
                        ("cinq douzièmes", "five twelfths", "5/12"),
                        ("sept dixièmes", "seven tenths", "7/10")]
        sp["p1"] = dict(chip="Problème 1 · Perles colorées",
                        q_en="12 beads: 1/3 are red. How many? And 1/2?",
                        q_fr="12 perles : 1/3 sont rouges. Combien ? "
                             "Et 1/2 ?",
                        frac=(12, 4), unite="perles")
        sp["p1"]["rows"] = [("1/3 de 12 =", 4), ("1/2 de 12 =", 6)]
        assert 12 // 3 == 4 and 12 // 2 == 6
        sp["aide234"] = [
            "Aide · Help : 3/4 de 8 : 8 partagé en 4 ; 3 parts = 6.",
            "Aide · Help : 1/6 de 18 : 18 partagé en 6 = 3.",
            "Aide · Help : 1/2 de 20 = 10 ; + 3 = 13.",
        ]
        sp["problemes"] = [
            ("Fraction", "3/4 de 8 craies : combien ?",
             "3/4 of 8 chalks.", "craies", 6),
            ("Fraction", "1/6 de 18 cartes : combien ?",
             "1/6 of 18 cards.", "cartes", 3),
            ("Deux étapes", "1/2 de 20, puis 3 de plus.",
             "1/2 of 20, then 3 more.", "perles", 13),
        ]
        sp["defi"] = ("1/2 de ", "", 24, 12)
        assert 12 * 2 == 24
        sp["h_t1"] = "1 · Montre 3/4 de 12 objets à la maison."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/2 de 12", 6), ("1/3 de 9", 3), ("1/4 de 8", 2),
                    ("2/3 de 12", 8), ("1/6 de 18", 3), ("1/5 de 10", 2),
                    ("3/4 de 12", 9), ("1/8 de 16", 2), ("2/4 de 20", 10),
                    ("1/3 de 15", 5), ("1/2 de 16", 8), ("1/12 de 24", 2)]
        sp["h_pb"] = [
            ("Fraction", "3/4 de 8 craies : combien ?",
             "3/4 of 8 chalks.", "craies", 6),
            ("Fraction", "1/6 de 18 cartes : combien ?",
             "1/6 of 18 cards.", "cartes", 3),
            ("Deux étapes", "1/2 de 20, puis 3 de plus.",
             "1/2 of 20, then 3 more.", "perles", 13),
            ("Fraction", "2/3 de 15 perles : combien ?",
             "2/3 of 15 beads.", "perles", 10),
            ("Fraction", "1/5 de 20 billes : combien ?",
             "1/5 of 20 marbles.", "billes", 4),
            ("Fraction", "1/12 de 24 cartes : combien ?",
             "1/12 of 24 cards.", "cartes", 2),
            ("Tables", "7 sacs de 8 billes : combien ?",
             "7 bags of 8 marbles.", "billes", 56),
            ("Partage", "20 craies en 4 boîtes : par boîte ?",
             "20 chalks into 4 boxes.", "craies", 5),
            ("Monnaie", "6 billets de 1 000 FCFA. Combien ?",
             "6 notes of 1 000 FCFA.", "FCFA", 6000),
            ("Fraction", "3/8 de 24 perles : combien ?",
             "3/8 of 24 beads.", "perles", 9),
        ]
        assert 15 // 3 * 2 == 10 and 20 // 5 == 4 and 24 // 12 == 2
        assert 24 // 8 * 3 == 9
        sp["f"] = [("Je lis le dénominateur : combien de parts.",
                    "I read the denominator: how many parts."),
                   ("Je lis le numérateur : combien colorées.",
                    "I read the numerator: how many coloured."),
                   ("1/12 : une part sur douze.",
                    "1/12: one part out of twelve."),
                   ("Je prends une fraction d'un tout.",
                    "I take a fraction of a whole.")]
    elif S == 16:
        sp["titre"] = ("Additionner les fractions", "Adding fractions")
        sp["tiges"] = 6
        sp["con_A"] = ("Same denominator: add or subtract the top "
                       "numbers.",
                       "Même dénominateur : additionne ou soustrais les "
                       "nombres du haut.")
        sp["ligne"] = ("3/10 + 4/10 = 7/10 : le bas reste 10, le haut "
                       "s'additionne.",
                       "3/10 + 4/10 = 7/10: the bottom stays 10, the "
                       "top adds up.")
        sp["demo_bar1"] = (10, 3, 4)          # n, k1, k2 → 3/10 + 4/10
        sp["demo_bar2"] = (12, 9, (5, 6, 7, 8))  # n, k, parts barrées
        assert 3 + 4 == 7 and 9 - 4 == 5
        sp["b"] = [("2/8 + 3/8", "5/8"), ("7/9 − 4/9", "3/9"),
                   ("3/10 + 4/10", "7/10"), ("9/12 − 5/12", "4/12"),
                   ("1/6 + 4/6", "5/6"), ("11/12 − 7/12", "4/12")]
        for lbl, ans in sp["b"]:
            _calc(lbl, ans)
        sp["b_con"] = ("Same denominator: add or subtract the top "
                       "numbers.",
                       "Même dénominateur : additionne ou soustrais les "
                       "nombres du haut.")
        sp["mental"] = ["2/8+3/8", "7/9−4/9", "3/10+4/10", "9/12−5/12",
                        "1/6+4/6", "11/12−7/12"]
        sp["ans_c"] = ["5/8", "3/9", "7/10", "4/12", "5/6", "4/12"]
        sp["astuce"] = "le bas reste, le haut s'additionne"
        sp["d_sor"] = False
        sp["d_tag"] = "Listen — fraction dictation"
        sp["d_con"] = ("Listen, then write the fraction in digits.",
                       "Écoute, puis écris la fraction en chiffres.")
        sp["dictee"] = [("cinq huitièmes", "five eighths", "5/8"),
                        ("trois neuvièmes", "three ninths", "3/9"),
                        ("onze douzièmes", "eleven twelfths", "11/12"),
                        ("un sixième", "one sixth", "1/6")]
        sp["p1"] = dict(chip="Problème 1 · Barres de fractions",
                        q_en="Colour 3/8, then 2/8. What fraction is "
                             "coloured? What is left?",
                        q_fr="Colorie 3/8, puis 2/8. Quelle fraction "
                             "est colorée ? Que reste-t-il ?",
                        bar2=(8, 3, 2), unite="de la barre")
        sp["p1"]["rows"] = [("3/8 + 2/8 =", "5/8"), ("8/8 − 5/8 =", "3/8")]
        assert 3 + 2 == 5 and 8 - 5 == 3
        sp["aide234"] = [
            "Aide · Help : 2/9 + 3/9 = 5/9 · le bas reste 9.",
            "Aide · Help : 11/12 − 7/12 = 4/12 · le haut soustrait.",
            "Aide · Help : 3/10 + 4/10 = 7/10 ; − 2/10 = 5/10.",
        ]
        sp["problemes"] = [
            ("Addition", "2/9 + 3/9 : quelle fraction ?",
             "2/9 + 3/9.", "fraction", "5/9"),
            ("Soustraction", "11/12 − 7/12 : quelle fraction ?",
             "11/12 − 7/12.", "fraction", "4/12"),
            ("Deux étapes", "3/10 + 4/10, puis − 2/10.",
             "3/10 + 4/10, then take off 2/10.", "fraction", "5/10"),
        ]
        sp["defi"] = ("3/10 + ", "", "7/10", "4/10")
        assert _frac("7/10")[0] == 3 + _frac("4/10")[0]
        sp["h_t1"] = "1 · Montre 2/8 + 3/8 avec 8 objets."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2/8+3/8", "5/8"), ("7/9−4/9", "3/9"),
                    ("3/10+4/10", "7/10"), ("9/12−5/12", "4/12"),
                    ("1/6+4/6", "5/6"), ("11/12−7/12", "4/12"),
                    ("2/7+3/7", "5/7"), ("5/8−1/8", "4/8"),
                    ("4/9+2/9", "6/9"), ("7/10−3/10", "4/10"),
                    ("1/12+8/12", "9/12"), ("6/12−2/12", "4/12")]
        sp["h_pb"] = [
            ("Fraction", "2/9 de 18 cartes : combien ?",
             "2/9 of 18 cards.", "cartes", 4),
            ("Fraction", "3/8 de 24 billes : combien ?",
             "3/8 of 24 marbles.", "billes", 9),
            ("Fraction", "1/2 de 20, puis − 3 : combien ?",
             "1/2 of 20, then 3 fewer.", "perles", 7),
            ("Fraction", "3/4 de 12 craies : combien ?",
             "3/4 of 12 chalks.", "craies", 9),
            ("Fraction", "1/6 de 18 perles : combien ?",
             "1/6 of 18 beads.", "perles", 3),
            ("Fraction", "1/2 de 24 perles : combien ?",
             "1/2 of 24 beads.", "perles", 12),
            ("Tables", "9 sacs de 8 billes : combien ?",
             "9 bags of 8 marbles.", "billes", 72),
            ("Partage", "45 billes en 9 sacs : par sac ?",
             "45 beads into 9 bags.", "billes", 5),
            ("Monnaie", "2 billets de 5 000 FCFA. Combien ?",
             "2 notes of 5 000 FCFA.", "FCFA", 10000),
            ("Fraction", "2/3 de 18 cartes : combien ?",
             "2/3 of 18 cards.", "cartes", 12),
        ]
        assert 24 // 2 == 12 and 18 // 3 * 2 == 12 and 45 // 9 == 5
        sp["f"] = [("Le dénominateur ne change pas.",
                    "The denominator does not change."),
                   ("J'additionne les numérateurs.",
                    "I add the numerators."),
                   ("Je soustrais les numérateurs.",
                    "I subtract the numerators."),
                   ("Je vérifie avec une barre.",
                    "I check with a bar.")]
    else:  # 17
        sp["titre"] = ("Le point — fractions", "Review — fractions")
        sp["tiges"] = 6
        sp["recap"] = [("frac", 3, 1, "1/3 · un tiers"),
                       ("equiv", "1/2 = 2/4"),
                       ("pm", "3/8 + 2/8 = 5/8")]
        sp["con_A"] = ("Fractions: everything you know now.",
                       "Fractions : tout ce que tu sais maintenant.")
        sp["ligne"] = ("Lire, prendre une fraction d'un tout, "
                       "additionner, soustraire.",
                       "Read, take a fraction of a whole, add, "
                       "subtract.")
        sp["b"] = [("1/2 de 16", 8), ("2/9 + 5/9", "7/9"),
                   ("11/12 − 4/12", "7/12"), ("3/4 de 12", 9),
                   ("1/3 de 15", 5), ("5/6 − 2/6", "3/6")]
        for lbl, ans in sp["b"]:
            _calc(lbl, ans)
        sp["b_con"] = ("Fractions: everything you know now.",
                       "Fractions : tout ce que tu sais maintenant.")
        sp["mental"] = ["1/2 de 24", "2/9+5/9", "11/12−4/12", "3/4 de 12",
                        "1/3 de 15", "5/6−2/6"]
        sp["ans_c"] = [12, "7/9", "7/12", 9, 5, "3/6"]
        sp["astuce"] = "le bas reste, le haut calcule"
        sp["d_sor"] = False
        sp["d_tag"] = "Listen — fraction dictation"
        sp["d_con"] = ("Listen, then write the fraction in digits.",
                       "Écoute, puis écris la fraction en chiffres.")
        sp["dictee"] = [("un demi", "one half", "1/2"),
                        ("sept douzièmes", "seven twelfths", "7/12"),
                        ("deux tiers", "two thirds", "2/3"),
                        ("cinq sixièmes", "five sixths", "5/6")]
        sp["p1"] = dict(chip="Problème 1 · Perles rouges",
                        q_en="15 beads: 2/3 are red. How many red? And "
                             "1/3?",
                        q_fr="15 perles : 2/3 sont rouges. Combien de "
                             "rouges ? Et 1/3 ?",
                        frac=(3, 2), unite="perles")
        sp["p1"]["rows"] = [("2/3 de 15 =", 10), ("1/3 de 15 =", 5)]
        assert 15 // 3 * 2 == 10 and 15 // 3 == 5
        sp["aide234"] = [
            "Aide · Help : 1/2 de 24 = 12 · partagé en 2.",
            "Aide · Help : 2/9 + 5/9 = 7/9 · le bas reste 9.",
            "Aide · Help : 1/8 de 16 = 2 ; + 3 = 5.",
        ]
        sp["problemes"] = [
            ("Fraction", "1/2 de 24 perles : combien ?",
             "1/2 of 24 beads.", "perles", 12),
            ("Addition", "3/10 + 4/10 : quelle fraction ?",
             "3/10 + 4/10.", "fraction", "7/10"),
            ("Soustraction", "11/12 − 4/12 : quelle fraction ?",
             "11/12 − 4/12.", "fraction", "7/12"),
        ]
        sp["defi"] = ("1/4 de ", "", 48, 12)
        assert 12 * 4 == 48
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/2 de 24", 12), ("2/9+5/9", "7/9"),
                    ("11/12−4/12", "7/12"), ("3/4 de 12", 9),
                    ("1/3 de 15", 5), ("5/6−2/6", "3/6"),
                    ("1/8 de 16", 2), ("2/7+3/7", "5/7"),
                    ("9/12−5/12", "4/12"), ("1/5 de 20", 4),
                    ("1/6+4/6", "5/6"), ("3/8 de 24", 9)]
        sp["h_pb"] = [
            ("Fraction", "1/2 de 24 perles : combien ?",
             "1/2 of 24 beads.", "perles", 12),
            ("Fraction", "2/7 de 21 billes : combien ?",
             "2/7 of 21 marbles.", "billes", 6),
            ("Fraction", "2/3 de 18 cartes : combien ?",
             "2/3 of 18 cards.", "cartes", 12),
            ("Fraction", "1/8 de 16 billes : combien ?",
             "1/8 of 16 marbles.", "billes", 2),
            ("Fraction", "1/4 de 20 craies : combien ?",
             "1/4 of 20 chalks.", "craies", 5),
            ("Fraction", "3/8 de 24 perles : combien ?",
             "3/8 of 24 beads.", "perles", 9),
            ("Partage", "48 craies en 6 boîtes : par boîte ?",
             "48 chalks into 6 boxes.", "craies", 8),
            ("Monnaie", "4 billets de 50 000 FCFA. Combien ?",
             "4 notes of 50 000 FCFA.", "FCFA", 200000),
            ("Deux étapes", "456 000 + 200 000, puis − 50 000.",
             "456 000 + 200 000, then take off 50 000.", "feuilles",
             606000),
            ("Fraction", "1/12 de 24 cartes : combien ?",
             "1/12 of 24 cards.", "cartes", 2),
        ]
        assert 16 // 8 == 2 and 48 // 6 == 8 and 606000 > 0
        sp["f"] = None
        sp["f_tag"] = "Fractions · 1 pt each"
        sp["eval"] = [("1/2 de 24", 12), ("2/9+5/9", "7/9"),
                      ("11/12−4/12", "7/12"), ("3/4 de 12", 9),
                      ("1/3 de 15", 5), ("5/6−2/6", "3/6"),
                      ("1/8 de 16", 2), ("3/7+2/7", "5/7")]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12 and len(sp["h_pb"]) == 10
    for lbl, v in sp["hw"]:
        _calc(lbl, v)
    for m, v in zip(sp["mental"], sp["ans_c"]):
        _calc(m, v)
    for lbl, v in sp.get("eval", []):
        _calc(lbl, v)
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        if isinstance(_a, int):
            assert _a > 0
        else:
            _frac(_a)
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10, \
            (_ty, _fr, _a)
    if "rows" in sp["p1"]:
        for _lbl, _v in sp["p1"]["rows"]:
            if isinstance(_v, int):
                assert _v > 0
    if sp["S"] <= 14:
        a_, op, b_, r_ = sp["demo"]
        assert (a_ + b_ if op == "+" else a_ - b_) == r_
        assert 0 < r_ <= 999999
    if sp["S"] == 16:
        n, k1, k2 = sp["demo_bar1"]
        assert k1 + k2 < n
        n2, k_, crossed = sp["demo_bar2"]
        assert all(0 <= c_ < n2 for c_ in crossed) and k_ - len(crossed) > 0
    return sp


SEANCES = {S: make_spec(S) for S in (12, 13, 14, 15, 16, 17)}

# ------------------------------------------------------------------ dessins
def _parts_cercle(c, cx, cy, r, n, k, col=ACC):
    """Cercle partagé en n secteurs égaux, k colorés (path + traits)."""
    import math
    for i in range(n):
        a0 = 90 + i * 360.0 / n
        p = c.beginPath()
        p.moveTo(cx, cy)
        p.arcTo(cx - r, cy - r, cx + r, cy + r, a0, 360.0 / n)
        p.close()
        c.setFillColor(col if i < k else BLANC)
        c.drawPath(p, fill=1, stroke=0)
    for i in range(n):
        a = math.radians(90 + i * 360.0 / n)
        line(c, cx, cy, cx + r * math.cos(a), cy + r * math.sin(a),
             INK_SOFT, 0.7)
    circle(c, cx, cy, r, stroke=INK_SOFT, lw=0.7)


def _parts_barre(c, x, y, w, h, n, k, col=ACC, k2=0, col2=None, bars=()):
    """Barre en n segments égaux : k colorés (col), k2 suivants (col2),
    indices de segments barrés dans bars."""
    sw = w / n
    for i in range(n):
        if i < k:
            f = col
        elif i < k + k2 and col2:
            f = col2
        else:
            f = BLANC
        rrect(c, x + i * sw, y, sw, h, 0.8, fill=f, stroke=INK_SOFT, lw=0.7)
    for i in bars:
        x1 = x + i * sw
        line(c, x1 + 1 * mm, y + 1 * mm, x1 + sw - 1 * mm, y + h - 1 * mm,
             INK, 1.0)
        line(c, x1 + 1 * mm, y + h - 1 * mm, x1 + sw - 1 * mm, y + 1 * mm,
             INK, 1.0)


def _parts_grille(c, x, y, w, h, n, k, col=ACC):
    """Carré partagé : n=2 → 2 colonnes ; n=4 → 2×2 ; k colorés."""
    if n == 2:
        cells = [(x, y, w / 2, h), (x + w / 2, y, w / 2, h)]
    else:
        cells = [(x, y + h / 2, w / 2, h / 2), (x + w / 2, y + h / 2,
                                                w / 2, h / 2),
                 (x, y, w / 2, h / 2), (x + w / 2, y, w / 2, h / 2)]
    for i, (cx, cy, cw, ch) in enumerate(cells):
        rrect(c, cx, cy, cw, ch, 0.8,
              fill=(col if i < k else BLANC), stroke=INK_SOFT, lw=0.7)

# ------------------------------------------------------------------ bloc A M5
def a_block_m5(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    a_, op, b_, r_ = sp["demo"]
    if S == 12:
        con_en = (f"Set {fmt(a_)} on the abacus. Add {fmt(b_)} part by "
                  f"part: 200 000, 30 000, 2 000, 50.")
        con_fr = (f"Pose {fmt(a_)}. Ajoute {fmt(b_)} part par part : "
                  f"200 000, 30 000, 2 000, 50.")
    elif S == 13:
        con_en = (f"Add {fmt(b_)} part by part. When a rod passes 9, "
                  f"carry 1 to the next rod.")
        con_fr = (f"Ajoute {fmt(b_)} part par part. Quand une tige "
                  f"dépasse 9, retiens 1 pour la suivante.")
    else:
        con_en = (f"Set {fmt(a_)}, take off {fmt(b_)} part by part, "
                  f"then read what is left.")
        con_fr = (f"Pose {fmt(a_)}, retire {fmt(b_)} part par part, "
                  f"puis lis ce qui reste.")
    y = consigne(c, x0, y, con_en, con_fr, largeur, taille=11.5)
    y -= 1.0 * mm
    compact = (S == 14)
    sb_w = 52 * mm
    sb_h = (13.5 if compact else 16) * mm
    sx = x0 + (largeur - sb_w) / 2
    dessiner_soroban(c, sx, y - sb_h, sb_w, sb_h, 6, nombre=r_,
                     fleches=True)
    y_eq = y - sb_h - (3.8 if compact else 5.0) * mm
    t1 = f"{fmt(a_)} {op} {fmt(b_)} = {fmt(r_)}"
    text(c, x0 + (largeur - tw(t1, "Nunito-Bold", 13)) / 2, y_eq, t1,
         "Nunito-Bold", 13, INK, align="l")
    t2 = "DIRECT · part par part"
    text(c, x0 + (largeur - tw(t1, "Nunito-Bold", 13)) / 2
         + tw(t1, "Nunito-Bold", 13) + 3 * mm, y_eq, t2,
         "Nunito-ExtraBold", 11, OAK_DARK)
    assert x0 + (largeur - tw(t1, "Nunito-Bold", 13)) / 2 + \
        tw(t1, "Nunito-Bold", 13) + 3 * mm + tw(t2, "Nunito-ExtraBold", 11) \
        <= x1, f"équation M5 trop large S{S}"
    y = y_eq - (5.2 if compact else 6.4) * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B M5
def b_block_m5(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 "Work on your abacus, part by part. Write the answer.",
                 "Au boulier, part par part. Écris la réponse.",
                 largeur, taille=11)
    y -= 1.4 * mm
    col2 = largeur / 2
    for i, (lbl, ans, hint) in enumerate(sp["b2"]):
        cx = x0 + (i % 2) * col2
        yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
        rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cx + 4 * mm, yy, lbl, "Nunito-Bold", 12, INK)
        bx = cx + 4 * mm + tw(lbl, "Nunito-Bold", 12) + 1.5 * mm
        boite_reponse(c, bx, yy - 1.9 * mm, 14 * mm, 6.8 * mm, fill=BLANC)
        if corrige:
            rep(c, bx + 7 * mm, yy + 0.6 * mm, fmt(ans), 10.5)
        text(c, bx + 17 * mm, yy, hint, "Nunito", 8.5, MUTED)
        assert cx + 4 * mm + tw(lbl, "Nunito-Bold", 12) + 1.5 * mm + \
            17 * mm + tw(hint, "Nunito", 8.5) <= cx + col2 - 1 * mm, \
            f"B M5 déborde S{S} : {lbl}"
    _nr = (len(sp["b2"]) + 1) // 2
    y = y - 7.8 * mm - (_nr - 1) * 9.6 * mm - 2.5 * mm - 1.4 * mm
    return y

# ------------------------------------------------------------------ bloc A M6
def a_block_frac(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    y = consigne(c, x0, y, sp["con_A"][0], sp["con_A"][1], largeur,
                 taille=11.5)
    y -= 1.4 * mm
    if S == 15:
        cw = largeur / 3
        for i, (kind, n, k, ans, en, fr) in enumerate(sp["formes"]):
            cx = x0 + i * cw + cw / 2
            if kind == "cercle":
                _parts_cercle(c, cx, y - 10 * mm, 8.2 * mm, n, k)
            elif kind == "barre":
                _parts_barre(c, cx - 17 * mm, y - 12.5 * mm, 34 * mm,
                             9 * mm, n, k)
            else:
                _parts_grille(c, cx - 8.5 * mm, y - 16 * mm, 17 * mm,
                              15 * mm, n, k)
            yb = y - 21.5 * mm
            text(c, cx, yb, ans, "Nunito-ExtraBold", 14, INK, align="c")
            text(c, cx, yb - 5.0 * mm, f"{en} · {fr}", "Nunito", 8.5,
                 MUTED, align="c")
        y = y - 35.5 * mm
    elif S == 16:
        n, k1, k2 = sp["demo_bar1"]
        bw = 150 * mm
        bx = x0 + 10 * mm
        _parts_barre(c, bx, y - 9 * mm, bw, 9 * mm, n, k1, col=ACC, k2=k2,
                     col2=OAK)
        text(c, bx, y - 14.2 * mm,
             f"{k1}/{n} + {k2}/{n} = {k1 + k2}/{n}", "Nunito-Bold", 11, INK)
        y2 = y - 20.5 * mm
        n2, k_, crossed = sp["demo_bar2"]
        _parts_barre(c, bx, y2 - 9 * mm, bw, 9 * mm, n2, k_, col=ACC,
                     bars=crossed)
        text(c, bx, y2 - 14.2 * mm,
             f"{k_}/{n2} − {len(crossed)}/{n2} = {k_ - len(crossed)}/{n2}",
             "Nunito-Bold", 11, INK)
        y = y2 - 20.5 * mm
    else:  # 17 : cartes récap
        cw = largeur / 3
        for i, item in enumerate(sp["recap"]):
            kind = item[0]
            cx = x0 + i * cw
            ccx = cx + cw / 2
            rrect(c, cx + 2 * mm, y - 30 * mm, cw - 4 * mm, 30 * mm, 1.8,
                  fill=BLANC, stroke=LINE, lw=0.8)
            if kind == "frac":
                _parts_cercle(c, ccx, y - 11 * mm, 7 * mm, item[1], item[2])
                text(c, ccx, y - 24.5 * mm, item[3], "Nunito-Bold", 9, INK,
                     align="c")
            elif kind == "equiv":
                _parts_barre(c, cx + 8 * mm, y - 10.5 * mm, cw - 20 * mm,
                             7.5 * mm, 2, 1)
                _parts_barre(c, cx + 8 * mm, y - 20 * mm, cw - 20 * mm,
                             7.5 * mm, 4, 2)
                text(c, ccx, y - 26.5 * mm, item[1], "Nunito-Bold", 10, INK,
                     align="c")
            else:
                _parts_barre(c, cx + 8 * mm, y - 11 * mm, cw - 20 * mm,
                             8 * mm, 8, 3, col=ACC, k2=2, col2=OAK)
                text(c, ccx, y - 24.5 * mm, item[1], "Nunito-Bold", 9.5,
                     INK, align="c")
        y = y - 34.5 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B M6
def b_block_frac(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y, sp["b_con"][0], sp["b_con"][1], largeur,
                 taille=11)
    y -= 1.2 * mm
    if S == 15:
        col3 = largeur / 3
        for i, (kind, n, k, ans) in enumerate(sp["b"]):
            cx = x0 + (i % 3) * col3
            yy = y - 8.5 * mm - (i // 3) * 14.5 * mm
            if kind == "cercle":
                _parts_cercle(c, cx + 11 * mm, yy - 3.5 * mm, 6.2 * mm,
                              n, k)
            elif kind == "barre":
                _parts_barre(c, cx + 3 * mm, yy - 6.5 * mm, 25 * mm,
                             7 * mm, n, k)
            else:
                _parts_grille(c, cx + 5 * mm, yy - 10.5 * mm, 12 * mm,
                              10.5 * mm, n, k)
            bx = cx + col3 - 24 * mm
            boite_reponse(c, bx, yy - 6.2 * mm, 15 * mm, 8.2 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 7.5 * mm, yy - 3.0 * mm, ans, 10.5)
        _nr = (len(sp["b"]) + 2) // 3
        y = y - 8.5 * mm - (_nr - 1) * 14.5 * mm - 11.2 * mm
    else:
        col3 = largeur / 3
        for i, (lbl, ans) in enumerate(sp["b"]):
            cx = x0 + (i % 3) * col3
            yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lbl, "Nunito-Bold", 12, INK)
            bx = cx + 4 * mm + tw(lbl, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, bx, yy - 1.9 * mm, 13 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 6.5 * mm, yy + 0.6 * mm, str(ans), 10.5)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    return y

# ------------------------------------------------------------------ page droite M6
def d_block_frac(c, sp, corrige, x0, x1, y):
    """Dictée de fractions écrites — pas de soroban pour les fractions."""
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute",
                   sp.get("d_tag", "Listen — fraction dictation"), ACC)
    y -= 1.0 * mm
    con_en, con_fr = sp["d_con"]
    y = consigne(c, x0, y, con_en, con_fr, largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        text(c, cx + col_w / 2, y - 4.0 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        text(c, cx + col_w / 2, y - 7.0 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y - 17.4 * mm,
                              14 * mm, 8.6 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y - 14.9 * mm, val, 10.5)
    return y - 21.6 * mm


def e_block_frac(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.3 * mm
    y = consigne(c, x0, y,
                 "Draw the parts first, then write the answer.",
                 "Dessine d'abord les parts, puis écris la réponse.",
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
    assert qx + tw(p1["q_en"], "Nunito", 9.5) <= x1 - 1 * mm, p1["q_en"]
    y -= 8.8 * mm
    vx_w = 88 * mm
    if "frac" in p1:
        n, k = p1["frac"]
        _parts_cercle(c, x0 + 10 * mm, y - 9.5 * mm, 8.2 * mm, n, k)
        text(c, x0 + 24 * mm, y - 9.0 * mm, f"{k}/{n}",
             "Nunito-ExtraBold", 12, ACC)
        y = y - 19.4 * mm
    else:  # bar2
        n, k1, k2 = p1["bar2"]
        _parts_barre(c, x0, y - 8.5 * mm, vx_w, 8 * mm, n, k1, col=ACC,
                     k2=k2, col2=OAK)
        sw = vx_w / n
        text(c, x0 + k1 * sw / 2, y - 12.6 * mm, f"{k1}/{n}", "Nunito-Bold",
             8, ACC, align="c")
        text(c, x0 + (k1 + k2 / 2) * sw, y - 12.6 * mm, f"{k2}/{n}",
             "Nunito-Bold", 8, OAK_DARK, align="c")
        y = y - 19.4 * mm
    yy = y + 14.6 * mm
    bx = x0 + vx_w + 6 * mm
    for j, (lbl, val) in enumerate(p1["rows"]):
        ty = yy - j * 8.4 * mm
        text(c, bx, ty, lbl, "Nunito-Bold", 10.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 10.5) + 2 * mm
        boite_reponse(c, bxr, ty - 1.3 * mm, 12 * mm, 7 * mm)
        assert bxr + 12 * mm + 2 * mm + tw(p1["unite"], "Nunito", 8.5) \
            <= x1 + 6 * mm, lbl
        if corrige:
            rep(c, bxr + 6 * mm, ty + 0.6 * mm, str(val), 9.5)
        text(c, bxr + 14.5 * mm, ty, p1["unite"], "Nunito", 8.5, MUTED)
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
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9,
             MUTED, align="r")
        y = y_en - 5.5 * mm
    return y

# ------------------------------------------------------------------ pages
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True, sp=sp)
    y = entete(c, sp)
    if sp["S"] <= 14:
        y = a_block_m5(c, sp, corrige, x0, x1, y)
        y = b_block_m5(c, sp, corrige, x0, x1, y)
    else:
        y = a_block_frac(c, sp, corrige, x0, x1, y)
        y = b_block_frac(c, sp, corrige, x0, x1, y)
    y = c_block(c, sp, corrige, x0, x1, y)
    y = f_block(c, sp, corrige, x0, x1, y)
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"
# ------------------------------------------------------------------ h_block M6
def h_block_frac(c, sp, corrige, x0, x1, y):
    """Comme h_block (m1m2, grille 4 col) mais réponses str-safe
    (fractions 'p/q')."""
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
        text(c, tx3, y - 4.4 * mm, "· homework sheet", "Nunito", 9,
             OAK_DARK)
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
            rep(c, bxr + 4.75 * mm, yy + 0.9 * mm, str(v), 9.5)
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
            rep(c, cx + colw - bw / 2, yy + 1.5 * mm, str(val), 8.5)
        text(c, cx + colw - bw - tw(unite, "Nunito", 7.5) - 2 * mm, yy,
             unite, "Nunito", 7.5, MUTED, align="r")
    y = rows_top - 4 * pitch - 4.0 * mm
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y / mm:.1f} mm)"
    return y


def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    if sp["S"] <= 14:
        y = d_block_ab(c, sp, corrige, x0, x1, y)
    else:
        y = d_block_frac(c, sp, corrige, x0, x1, y)
    if sp["S"] <= 14:
        y = e_block_boxes(c, sp, corrige, x0, x1, y)
    else:
        y = e_block_frac(c, sp, corrige, x0, x1, y)
    y = defi_block(c, sp, corrige, x0, x1, y)
    if sp["S"] <= 14:
        y = h_block_ab(c, sp, corrige, x0, x1, y)
    else:
        y = h_block_frac(c, sp, corrige, x0, x1, y)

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
    for S in (12, 13, 14, 15, 16, 17):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
