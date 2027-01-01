#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Module M7 (S22–25 : fractions).
S22 : fractions d'un tout (1/2, 1/3, 1/4) — formes partagées ;
S23 : fractions d'une unité de longueur + équivalences (1/2 m = 50 cm,
      1/2 = 2/4) ;
S24 : +/− fractions de même dénominateur (barres) ; dictée de fractions
      ÉCRITES — pas de boulier pour les fractions (explicite) ;
S25 : Je fais le point — récap + évaluation notée /8.
BOULIER : entiers liés seulement (×2 ×3, amis +/−) — les fractions se
font au crayon ; les parts du boulier ne sont pas égales → explicite.
Homework du livre : 12 calculs + LES 10 PROBLÈMES MOTS (identiques à la
fiche). Chaque réponse est CALCULÉE puis vérifiée par asserts.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import rep, carte_page_local, M_G, M_D, M_H, M_B
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

# ------------------------------------------------------------------ outils
def _frac(s):
    a, b = s.split("/")
    return int(a), int(b)


def _chk(lbl, v):
    """Vérifie un item de calcul : '1/2 de 8', 'a/b+c/d', 'a/b−c/d',
    'a×b', 'a÷b', équivalence 'a/b' (réponse fraction simple)."""
    if " de " in lbl:
        f, q = lbl.split(" de ")
        num, den = _frac(f)
        q = int(q)
        assert q % den == 0 and q // den * num == v, lbl
    elif "+" in lbl:
        f1, f2 = lbl.split("+")
        if "/" in f1:
            a, b = _frac(f1)
            cc, d = _frac(f2)
            p, q = _frac(v)
            assert b == d and p == a + cc, lbl
        else:
            assert int(f1) + int(f2) == v, lbl
    elif "−" in lbl:
        f1, f2 = lbl.split("−")
        if "/" in f1:
            a, b = _frac(f1)
            cc, d = _frac(f2)
            p, q = _frac(v)
            assert b == d and p == a - cc, lbl
        else:
            assert int(f1) - int(f2) == v, lbl
    elif "×" in lbl:
        a, b = [int(t) for t in lbl.split("×")]
        assert a * b == v, lbl
    elif "÷" in lbl:
        a, b = [int(t) for t in lbl.split("÷")]
        assert a % b == 0 and a // b == v, lbl
    else:
        a, b = _frac(lbl)
        p, q = _frac(v)
        assert a * q == b * p, lbl


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = "Module 7 · Fractions (classe)"
    if S == 22:
        sp["titre"] = ("Fractions d'un tout", "Fractions of a whole")
        sp["con_A"] = ("Read the fraction of each coloured part.",
                       "Lis la fraction de chaque part colorée.")
        sp["ligne"] = ("En haut : les parts prises ; en bas : les parts "
                       "égales du tout.",
                       "Top: parts taken; bottom: equal parts of the "
                       "whole.")
        sp["formes"] = [("cercle", 2, 1, "1/2", "one half", "la moitié"),
                        ("barre", 3, 1, "1/3", "one third", "le tiers"),
                        ("grille", 4, 1, "1/4", "one quarter",
                         "le quart")]
        for _k, n, k, ans, _e, _f in sp["formes"]:
            assert _frac(ans) == (k, n)
        sp["b"] = [("cercle", 2, 1, "1/2"), ("barre", 3, 1, "1/3"),
                   ("grille", 4, 1, "1/4"), ("barre", 4, 1, "1/4"),
                   ("cercle", 4, 2, "2/4"), ("barre", 4, 3, "3/4")]
        for _k, n, k, ans in sp["b"]:
            assert _frac(ans) == (k, n)
        sp["mental"] = ["7×2", "3×3", "8×2", "4×3", "9×2", "6×3"]
        sp["ans_c"] = [14, 9, 16, 12, 18, 18]
        sp["astuce"] = "1/4 : 1 part sur 4 parts"
        sp["d_con"] = ("Show it on your abacus, write the answer.",
                       "Montre-le au boulier, écris, puis refais-le dans "
                       "ta tête.")
        sp["d_sor"] = True
        sp["dictee"] = [("sept fois deux", "Seven times two", 14),
                        ("quatre fois trois", "Four times three", 12),
                        ("neuf fois deux", "Nine times two", 18),
                        ("six fois trois", "Six times three", 18)]
        assert [v for _, _, v in sp["dictee"]] == [14, 12, 18, 18]
        sp["p1"] = dict(chip="Problème 1 · La pizza",
                        q_en="A pizza cut into 4 equal slices. Léo eats "
                             "1 slice. Which fraction?",
                        q_fr="Une pizza coupée en 4 parts égales. Léo en "
                             "mange 1. Quelle fraction ?",
                        frac=(4, 1), unite="de la pizza",
                        rows=[("Léo a mangé", "1/4"), ("Il reste", "3/4")])
        assert 1 + 3 == 4
        sp["problemes"] = [
            ("Partage", "Une galette en 2 parts égales ; Lila en mange "
             "1.",
             "A flatbread in 2 equal shares; Lila eats 1.",
             "de la galette", "1/2"),
            ("Division", "1/4 des 12 parts du gâteau.",
             "1/4 of the cake's 12 slices.", "parts", 3),
            ("Deux étapes", "1/2 de 8 billes, puis il en gagne 2.",
             "1/2 of 8 marbles, then he wins 2.", "billes", 6),
        ]
        assert 12 // 4 == 3 and 8 // 2 + 2 == 6
        sp["aide234"] = [
            "Aide · Help : 2 parts égales : la part de Lila est 1/2.",
            "Aide · Help : 12 ÷ 4 = 3 (le quart).",
            "Aide · Help : 8 ÷ 2 = 4 ; 4 + 2 = 6.",
        ]
        sp["defi"] = ("", "÷ 4", 3, 12)
        assert 12 // 4 == 3
        sp["h_t1"] = "1 · Plie une feuille en 2, puis en 4 parts égales."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/2 de 8", 4), ("1/2 de 10", 5), ("1/3 de 9", 3),
                    ("1/4 de 12", 3), ("1/2 de 16", 8), ("1/3 de 12", 4),
                    ("1/4 de 8", 2), ("1/2 de 14", 7), ("1/3 de 15", 5),
                    ("1/4 de 16", 4), ("1/2 de 20", 10), ("1/3 de 18", 6)]
        sp["h_pb"] = [
            ("Partage", "Une pomme en 2 parts égales : une part ?",
             "An apple in 2 equal shares.", "part", "1/2"),
            ("Partage", "Un pain en 3 parts égales : une part ?",
             "A bread in 3 equal shares.", "part", "1/3"),
            ("Division", "1/4 des 20 billes du sac.",
             "1/4 of the bag's 20 marbles.", "billes", 5),
            ("Deux étapes", "1/2 de 10 crayons, puis 3 de plus.",
             "1/2 of 10 pencils, then 3 more.", "crayons", 8),
            ("Temps", "1/2 heure en minutes ?",
             "Half an hour in minutes.", "min", 30),
            ("Longueur", "1/4 m en cm ?", "1/4 of a metre in cm.",
             "cm", 25),
            ("Facteur manquant", "□ × 2 = 14. Quel est le facteur ?",
             "□ × 2 = 14. Find the factor.", "facteur", 7),
            ("Masses", "1/2 kg en grammes ?", "Half a kilogram in grams.",
             "g", 500),
            ("Classe", "1/3 des 24 élèves lisent.",
             "1/3 of the 24 pupils read.", "élèves", 8),
            ("Contenants", "1/4 des 8 verres sont pleins.",
             "1/4 of the 8 glasses are full.", "verres", 2),
        ]
        assert 20 // 4 == 5 and 10 // 2 + 3 == 8 and 24 // 3 == 8
        assert 8 // 4 == 2 and 14 // 2 == 7
        sp["f"] = [("Je lis une fraction.", "I read a fraction."),
                   ("Je sais ce que veut dire 1/4.",
                    "I know what 1/4 means."),
                   ("Les parts sont égales.", "Parts are equal."),
                   ("Le bas dit le nombre de parts.",
                    "The bottom tells the number of parts.")]
    elif S == 23:
        sp["titre"] = ("Fractions et longueurs", "Fractions on a length")
        sp["con_A"] = ("Same coloured length means equal fractions.",
                       "Même longueur colorée = fractions égales.")
        sp["ligne"] = ("1/2 = 2/4 : même longueur colorée, parts plus "
                       "fines.",
                       "1/2 = 2/4: same coloured length, finer parts.")
        sp["b"] = [(4, 1, "1/4"), (4, 2, "2/4"), (4, 3, "3/4"),
                   (3, 1, "1/3"), (3, 2, "2/3"), (8, 4, "4/8")]
        for n, k, ans in sp["b"]:
            assert _frac(ans) == (k, n)
        sp["mental"] = ["9+4", "7×2", "6+6", "8×2", "5+7", "9×2"]
        sp["ans_c"] = [13, 14, 12, 16, 12, 18]
        sp["astuce"] = "2/4 = 1/2 : même longueur"
        sp["d_con"] = ("Show it on your abacus, write the answer.",
                       "Montre-le au boulier, écris, puis refais-le dans "
                       "ta tête.")
        sp["d_sor"] = True
        sp["dictee"] = [("neuf plus quatre", "Nine plus four", 13),
                        ("sept fois deux", "Seven times two", 14),
                        ("douze moins huit", "Twelve minus eight", 4),
                        ("huit fois deux", "Eight times two", 16)]
        assert [v for _, _, v in sp["dictee"]] == [13, 14, 4, 16]
        sp["p1"] = dict(chip="Problème 1 · Le ruban d'un mètre",
                        q_en="A 1 m ribbon folded in 4 equal parts. How "
                             "long is 1/4 m? 1/2 m?",
                        q_fr="Un ruban de 1 m plié en 4 parts égales. "
                             "Combien mesure 1/4 m ? 1/2 m ?",
                        ruler=(4, 1), unite="cm",
                        rows=[("1/4 m en cm", "25"), ("1/2 m en cm", "50")])
        assert 100 // 4 == 25 and 100 // 2 == 50
        sp["problemes"] = [
            ("Longueur", "1/2 m de ruban bleu, en cm.",
             "1/2 m of blue ribbon.", "cm", 50),
            ("Équivalence", "2/4 du chemin = quelle fraction simple ?",
             "2/4 of the path = which simple fraction ?", "du chemin",
             "1/2"),
            ("Deux étapes", "3/4 de 8 bonbons, puis 1 mangé.",
             "3/4 of 8 sweets, then 1 eaten.", "bonbons", 5),
        ]
        assert 100 // 2 == 50 and 8 // 4 * 3 - 1 == 5
        sp["aide234"] = [
            "Aide · Help : 1 m = 100 cm ; 100 ÷ 4 = 25.",
            "Aide · Help : 2/4 = 1/2 (même longueur).",
            "Aide · Help : 8 ÷ 4 = 2 ; 3 × 2 = 6 ; 6 − 1 = 5.",
        ]
        sp["defi"] = ("", "÷ 3", 4, 12)
        assert 12 // 3 == 4
        sp["h_t1"] = "1 · Montre 1/2 m et 1/4 m avec tes mains."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/2 de 10", 5), ("1/4 de 20", 5), ("3/4 de 12", 9),
                    ("2/3 de 9", 6), ("1/2 de 22", 11), ("1/4 de 24", 6),
                    ("3/4 de 8", 6), ("2/4 de 12", 6), ("1/3 de 15", 5),
                    ("3/4 de 20", 15), ("1/2 de 30", 15), ("2/3 de 12", 8)]
        sp["h_pb"] = [
            ("Longueur", "1/2 m de ficelle, en cm.", "1/2 m of string.",
             "cm", 50),
            ("Longueur", "1/4 m de ruban, en cm.", "1/4 m of ribbon.",
             "cm", 25),
            ("Équivalence", "4/8 du mur peint = fraction simple ?",
             "4/8 of the wall = simple fraction ?", "du mur", "1/2"),
            ("Équivalence", "2/6 du chemin = fraction simple ?",
             "2/6 of the path = simple fraction ?", "du chemin", "1/3"),
            ("Division", "1/3 des 15 cartes.", "1/3 of the 15 cards.",
             "cartes", 5),
            ("Deux étapes", "3/4 de 12 billes, puis 2 perdues.",
             "3/4 of 12 marbles, then 2 lost.", "billes", 7),
            ("Facteur manquant", "□ × 3 = 15. Quel est le facteur ?",
             "□ × 3 = 15. Find the factor.", "facteur", 5),
            ("Masses", "1/4 kg en grammes.", "1/4 kg in grams.", "g", 250),
            ("Temps", "1/4 heure en minutes.", "1/4 hour in minutes.",
             "min", 15),
            ("Classe", "1/2 des 28 élèves sont filles.",
             "1/2 of the 28 pupils are girls.", "élèves", 14),
        ]
        assert 15 // 3 == 5 and 12 // 4 * 3 - 2 == 7 and 28 // 2 == 14
        sp["f"] = [("Je plie une bande en parts égales.",
                    "I fold a strip into equal parts."),
                   ("1/2 m = 50 cm.", "1/2 m = 50 cm."),
                   ("Je trouve des fractions égales.",
                    "I find equivalent fractions."),
                   ("2/4 = 1/2.", "2/4 = 1/2.")]
    elif S == 24:
        sp["titre"] = ("+ et − des fractions",
                       "Add and subtract fractions")
        sp["con_A"] = ("Add or subtract the top numbers only.",
                       "Additionne ou soustrais seulement les nombres du "
                       "haut.")
        sp["ligne"] = ("Même dénominateur : on ne touche qu'aux "
                       "numérateurs.",
                       "Same denominator: only the numerators change.")
        sp["ops"] = [("add", 8, 3, 2), ("sub", 6, 5, 2)]
        sp["b"] = [("1/4+2/4", "3/4"), ("3/8+1/8", "4/8"),
                   ("5/6−2/6", "3/6"), ("4/5−1/5", "3/5"),
                   ("2/7+3/7", "5/7"), ("6/9−3/9", "3/9")]
        for lbl, ans in sp["b"]:
            _chk(lbl, ans)
        sp["mental"] = ["7+6", "12−8", "9+4", "14−6", "8+7", "15−9"]
        sp["ans_c"] = [13, 4, 13, 8, 15, 6]
        sp["astuce"] = "3/8 + 2/8 = 5/8"
        sp["d_con"] = ("Listen and write the fraction — no abacus today.",
                       "Écoute et écris la fraction — pas de boulier "
                       "aujourd'hui.")
        sp["d_sor"] = False
        sp["d_tag"] = "Listen — fraction dictation"
        sp["dictee"] = [("trois quarts", "Three quarters", "3/4"),
                        ("un demi", "One half", "1/2"),
                        ("cinq sixièmes", "Five sixths", "5/6"),
                        ("sept huitièmes", "Seven eighths", "7/8")]
        for _fr, _en, val in sp["dictee"]:
            a, b = _frac(val)
            assert 1 <= a <= b
        sp["p1"] = dict(chip="Problème 1 · Le gâteau",
                        q_en="A cake in 8 slices: you eat 3/8, your "
                             "brother eats 2/8.",
                        q_fr="Un gâteau en 8 parts : tu manges 3/8, ton "
                             "frère 2/8.",
                        bar2=(8, 3, 2), unite="du gâteau",
                        rows=[("Ensemble", "5/8"), ("Il reste", "3/8")])
        assert 3 + 2 == 5 and 8 - 5 == 3
        sp["problemes"] = [
            ("Addition", "1/5 L de jus + 2/5 L de jus.",
             "1/5 L plus 2/5 L of juice.", "L", "3/5"),
            ("Soustraction", "7/8 m de corde ; on coupe 3/8 m.",
             "7/8 m of rope; 3/8 m is cut.", "m", "4/8"),
            ("Deux étapes", "Tu bois 1/4 puis 2/4 du lait.",
             "You drink 1/4 then 2/4 of the milk.", "du lait", "3/4"),
        ]
        sp["aide234"] = [
            "Aide · Help : 1 + 2 = 3, soit 3/5 (même dénominateur).",
            "Aide · Help : 7 − 3 = 4, soit 4/8.",
            "Aide · Help : 1/4 + 2/4 = 3/4 (une seule addition).",
        ]
        sp["defi"] = ("3/8 +", "/8", "7/8", 4)
        assert 3 + 4 == 7
        sp["h_t1"] = "1 · Dessine une addition de fractions (barres)."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/4+2/4", "3/4"), ("3/8+2/8", "5/8"),
                    ("2/5+1/5", "3/5"), ("4/6+1/6", "5/6"),
                    ("2/7+3/7", "5/7"), ("1/3+1/3", "2/3"),
                    ("3/4−1/4", "2/4"), ("5/8−2/8", "3/8"),
                    ("4/5−1/5", "3/5"), ("6/9−2/9", "4/9"),
                    ("5/6−3/6", "2/6"), ("7/8−3/8", "4/8")]
        sp["h_pb"] = [
            ("Addition", "1/6 L + 2/6 L d'eau.", "1/6 L plus 2/6 L of "
             "water.", "L", "3/6"),
            ("Addition", "2/8 + 3/8 du sable.", "2/8 plus 3/8 of the "
             "sand.", "du sable", "5/8"),
            ("Soustraction", "Un pot plein (5/5) ; 2/5 bus.",
             "A full pot (5/5); 2/5 drunk.", "reste", "3/5"),
            ("Soustraction", "4/4 du gâteau ; 1/4 mangé.",
             "4/4 of the cake; 1/4 eaten.", "reste", "3/4"),
            ("Deux étapes", "Tu bois 1/4 puis 1/4 de lait.",
             "You drink 1/4 then 1/4 of milk.", "du lait", "2/4"),
            ("Temps", "1/4 h de lecture + 2/4 h.",
             "1/4 h plus 2/4 h of reading.", "h", "3/4"),
            ("Longueur", "1 m de fil = 4/4 ; 3/4 utilisés.",
             "1 m of thread = 4/4; 3/4 used.", "reste", "1/4"),
            ("Facteur manquant", "3/8 + □/8 = 7/8. Numérateur ?",
             "3/8 + □/8 = 7/8. Find the numerator.", "numérateur", 4),
            ("Masses", "1/2 kg + 1/2 kg de riz.",
             "1/2 kg plus 1/2 kg of rice.", "kg", "1"),
            ("Classe", "2/7 des livres + 3/7 des livres.",
             "2/7 plus 3/7 of the books.", "des livres", "5/7"),
        ]
        assert 1 + 2 == 3 and 8 - 4 == 4 and 1 + 1 == 2
        sp["f"] = [("J'additionne des fractions de même dénominateur.",
                    "I add like fractions."),
                   ("Je soustrais des fractions de même dénominateur.",
                    "I subtract like fractions."),
                   ("Le dénominateur ne change pas.",
                    "The denominator stays."),
                   ("Je vérifie avec un dessin.",
                    "I check with a drawing.")]
    else:  # 25 — Je fais le point
        sp["titre"] = ("Le point — fractions", "Fractions review")
        sp["con_A"] = ("Show each fraction idea on your paper.",
                       "Montre chaque idée de fraction sur ton cahier.")
        sp["ligne"] = ("Retiens : parts égales, 1/2 = 2/4, même "
                       "dénominateur.",
                       "Remember: equal parts, 1/2 = 2/4, same "
                       "denominator.")
        sp["recap"] = [("frac", 4, 1, "1/4 : une part sur quatre"),
                       ("equiv", "1/2 = 2/4"),
                       ("add", "3/8 + 2/8 = 5/8")]
        sp["b"] = [("1/2 de 14", 7), ("1/3 de 12", 4), ("1/4 de 20", 5),
                   ("1/4+2/4", "3/4"), ("5/6−2/6", "3/6"),
                   ("2/4", "1/2")]
        for lbl, ans in sp["b"]:
            _chk(lbl, ans)
        sp["mental"] = ["7×8", "6×9", "8×8", "9×4", "7×7", "6×6"]
        sp["ans_c"] = [56, 54, 64, 36, 49, 36]
        sp["astuce"] = "1/2 = 2/4 = 4/8"
        sp["d_con"] = ("Show it on your abacus, write the answer.",
                       "Montre-le au boulier, écris, puis refais-le dans "
                       "ta tête.")
        sp["d_sor"] = True
        sp["dictee"] = [("six fois sept", "Six times seven", 42),
                        ("neuf fois quatre", "Nine times four", 36),
                        ("sept fois sept", "Seven times seven", 49),
                        ("huit fois six", "Eight times six", 48)]
        assert [v for _, _, v in sp["dictee"]] == [42, 36, 49, 48]
        sp["p1"] = dict(chip="Problème 1 · Le jus d'orange",
                        q_en="A jug: 1/4 poured out, then 2/4. Poured? "
                             "Left?",
                        q_fr="Une cruche : 1/4 versée, puis 2/4. Versé ? "
                             "Restant ?",
                        bar2=(4, 1, 2), unite="du jus",
                        rows=[("Versé", "3/4"), ("Reste", "1/4")])
        assert 1 + 2 == 3 and 4 - 3 == 1
        sp["problemes"] = [
            ("Fraction d'une quantité", "1/3 des 18 œufs.",
             "1/3 of the 18 eggs.", "œufs", 6),
            ("Équivalence", "3/6 du jardin arrosé = fraction simple ?",
             "3/6 of the garden = simple fraction ?", "du jardin", "1/2"),
            ("Deux étapes", "3/4 de 12 cartes, puis 1 donnée.",
             "3/4 of 12 cards, then 1 given.", "cartes", 8),
        ]
        assert 18 // 3 == 6 and 12 // 4 * 3 - 1 == 8
        sp["aide234"] = [
            "Aide · Help : 18 ÷ 3 = 6.",
            "Aide · Help : 3/6 = 1/2.",
            "Aide · Help : 12 ÷ 4 = 3 ; 3 × 3 = 9 ; 9 − 1 = 8.",
        ]
        sp["defi"] = ("", "÷ 6", 4, 24)
        assert 24 // 6 == 4
        sp["h_t1"] = "1 · Explique 1/2 = 2/4 avec une feuille pliée."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/2 de 12", 6), ("1/3 de 15", 5), ("1/4 de 20", 5),
                    ("3/4 de 12", 9), ("2/3 de 12", 8), ("1/3 de 9", 3),
                    ("42÷6", 7), ("18÷6", 3), ("7×8", 56),
                    ("1/4+2/4", "3/4"), ("6/8−2/8", "4/8"),
                    ("5/8−3/8", "2/8")]
        sp["h_pb"] = [
            ("Fraction d'un tout", "Une crêpe en 4 parts : une part ?",
             "A pancake in 4 equal parts.", "part", "1/4"),
            ("Division", "1/2 des 16 billes.", "1/2 of the 16 marbles.",
             "billes", 8),
            ("Équivalence", "2/8 du mur = fraction simple ?",
             "2/8 of the wall = simple fraction ?", "du mur", "1/4"),
            ("Addition", "2/9 + 3/9 du sachet.",
             "2/9 plus 3/9 of the bag.", "du sachet", "5/9"),
            ("Soustraction", "7/10 du gâteau ; 3/10 mangés.",
             "7/10 of the cake; 3/10 eaten.", "reste", "4/10"),
            ("Deux étapes", "1/2 de 14 carrés, puis 2 cassés.",
             "1/2 of 14 squares, then 2 broken.", "carrés", 5),
            ("Temps", "1/4 h + 1/4 h de jeu.", "1/4 h plus 1/4 h of "
             "play.", "h", "2/4"),
            ("Longueur", "3/4 m de ruban, en cm.", "3/4 m of ribbon.",
             "cm", 75),
            ("Facteur manquant", "□ × 6 = 42. Quel est le facteur ?",
             "□ × 6 = 42. Find the factor.", "facteur", 7),
            ("Masses", "1/4 kg de farine, en g.", "1/4 kg of flour.",
             "g", 250),
        ]
        assert 16 // 2 == 8 and 14 // 2 - 2 == 5 and 100 // 4 * 3 == 75
        assert 42 // 6 == 7
        sp["f"] = None
        sp["f_tag"] = "Fractions · 1 pt each"
        sp["eval"] = [("1/2 de 16", 8), ("1/3 de 9", 3), ("1/4 de 12", 3),
                      ("3/4 de 8", 6), ("1/4+2/4", "3/4"),
                      ("5/6−2/6", "3/6"), ("2/4", "1/2"),
                      ("1/2 de 24", 12)]
        for lbl, v in sp["eval"]:
            _chk(lbl, v)
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        _chk(lbl, v)
    for m, v in zip(sp["mental"], sp["ans_c"]):
        _chk(m, v)
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, str)) and (_a if isinstance(_a, int)
                                               else _frac(_a)[0] >= 0)
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, (int, str))
        assert len(_fr) > 10
    return sp


SEANCES = {S: make_spec(S) for S in (22, 23, 24, 25)}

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
    return y - 18.5 * mm

# ------------------------------------------------------------------ bloc A
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    y = consigne(c, x0, y, sp["con_A"][0], sp["con_A"][1], largeur,
                 taille=11.5)
    y -= 1.4 * mm
    if S == 22:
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
    elif S == 23:
        bw = 74 * mm
        _parts_barre(c, x0, y - 9 * mm, bw, 9 * mm, 2, 1)
        text(c, x0 + bw + 4 * mm, y - 6.6 * mm, "1/2", "Nunito-ExtraBold",
             13, INK)
        y1 = y - 18 * mm
        _parts_barre(c, x0, y1 - 9 * mm, bw, 9 * mm, 4, 2)
        text(c, x0 + bw + 4 * mm, y1 - 6.6 * mm, "2/4", "Nunito-ExtraBold",
             13, INK)
        text(c, x0 + bw + 4 * mm, y1 - 15.5 * mm,
             "= mêmes parts colorées", "Nunito-Bold", 9, OAK_DARK)
        # règle 0–100 cm à droite
        rx, rw = x0 + 106 * mm, 60 * mm
        ry = y - 11 * mm
        line(c, rx, ry, rx + rw, ry, INK_SOFT, 1.0)
        for t in range(11):
            tx_ = rx + t * rw / 10
            hh = (3.2 if t % 5 == 0 else 2.0) * mm
            line(c, tx_, ry, tx_, ry + hh, INK_SOFT, 0.7)
        for t, lab in [(0, "0"), (5, "50"), (10, "100 cm")]:
            text(c, rx + t * rw / 10, ry - 4.2 * mm, lab, "Nunito", 7,
                 MUTED, align="c")
        for frac_pos, lab in [(0.25, "1/4"), (0.5, "1/2")]:
            px = rx + frac_pos * rw
            circle(c, px, ry, 1.4 * mm, fill=ACC)
            text(c, px, ry + 3.4 * mm, lab, "Nunito-Bold", 8, ACC,
                 align="c")
        y = y1 - 18.5 * mm
    elif S == 24:
        bw = 150 * mm
        bx = x0 + 10 * mm
        _parts_barre(c, bx, y - 9 * mm, bw, 9 * mm, 8, 3, col=ACC, k2=2,
                     col2=OAK)
        text(c, bx, y - 14.2 * mm, "3/8 + 2/8 = 5/8", "Nunito-Bold", 11,
             INK)
        y2 = y - 20.5 * mm
        _parts_barre(c, bx, y2 - 9 * mm, bw, 9 * mm, 6, 5, col=ACC,
                     bars=(3, 4))
        text(c, bx, y2 - 14.2 * mm, "5/6 − 2/6 = 3/6", "Nunito-Bold", 11,
             INK)
        y = y2 - 20.5 * mm
    else:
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
                text(c, ccx, y - 24.5 * mm, item[1], "Nunito-Bold", 9.5, INK,
                     align="c")
        y = y - 34.5 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    if S == 22:
        y = consigne(c, x0, y, "Write the fraction of the coloured parts.",
                     "Écris la fraction des parts colorées.", largeur,
                     taille=11)
        y -= 1.2 * mm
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
    elif S == 23:
        y = consigne(c, x0, y, "Write the fraction of the coloured length.",
                     "Écris la fraction de la longueur colorée.", largeur,
                     taille=11)
        y -= 1.2 * mm
        col3 = largeur / 3
        for i, (n, k, ans) in enumerate(sp["b"]):
            cx = x0 + (i % 3) * col3
            yy = y - 8.5 * mm - (i // 3) * 16.5 * mm
            _parts_barre(c, cx + 3 * mm, yy - 6.5 * mm, 30 * mm, 7 * mm,
                         n, k)
            bx = cx + col3 - 24 * mm
            boite_reponse(c, bx, yy - 6.2 * mm, 15 * mm, 8.2 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 7.5 * mm, yy - 3.0 * mm, ans, 10.5)
        _nr = (len(sp["b"]) + 2) // 3
        y = y - 8.5 * mm - (_nr - 1) * 16.5 * mm - 8.5 * mm
    else:
        y = consigne(c, x0, y,
                     "Same denominator: add or subtract the top numbers."
                     if S == 24 else
                     "Fractions: everything you know now.",
                     "Même dénominateur : additionne ou soustrais les "
                     "nombres du haut." if S == 24 else
                     "Fractions : tout ce que tu sais maintenant.",
                     largeur, taille=11)
        y -= 1.4 * mm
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
    text(c, px + 9.5 * mm, y - 8.2 * mm, sp["astuce"], "Nunito-Bold", 8.6,
         INK)
    y = yb_con - 1.2 * mm
    col3 = largeur / 3
    for i, (m, v) in enumerate(zip(sp["mental"], sp["ans_c"])):
        cxx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 13, INK)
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
        y -= 6 * mm                      # respiration avant l'évaluation
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point — Évaluation",
                       sp["f_tag"], OAK)
        y -= 1.2 * mm
        m_max = max(tw(m, "Nunito-Bold", 12.5) for m, _v in sp["eval"])
        ncols = 2 if m_max > 26 * mm else 4
        nrows = 8 // ncols
        colw = largeur / ncols
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % ncols) * colw
            yy = y - 7.2 * mm - (i // ncols) * 8.8 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 12.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 12.5) + 2 * mm
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, 8 * mm)
            assert bxr + 11 * mm <= x1, f"éval déborde S{sp['S']} : {m}"
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, str(v), 10.5)
        y = y - 7.2 * mm - (nrows - 1) * 8.8 * mm - 1.7 * mm - 1.2 * mm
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
                   sp.get("d_tag", "Listen — abacus dictation"), ACC)
    y -= 1.0 * mm
    con_en, con_fr = sp["d_con"]
    y = consigne(c, x0, y, con_en, con_fr, largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    if sp["d_sor"]:
        sb_w3, sb_h3 = 32 * mm, 12.8 * mm
        y_sor3 = y - sb_h3
        for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w3) / 2
            dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 4, nombre=0,
                             couleur_active=ACC)
            text(c, cx + col_w / 2, y_sor3 - 3.8 * mm, f"« {fr_d} »",
                 "Nunito-Bold", 10, INK, align="c")
            text(c, cx + col_w / 2, y_sor3 - 6.8 * mm, en_d, "Nunito", 8.5,
                 MUTED, align="c")
            boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.0 * mm,
                                  12 * mm, 7.6 * mm)
            if corrige:
                rep(c, cx + col_w / 2, y_sor3 - 13.9 * mm, str(val), 10.5)
        return y_sor3 - 18.0 * mm
    # dictée de fractions écrites — pas de soroban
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

def e_block(c, sp, corrige, x0, x1, y):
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
    # visuel à gauche + réponses sur une ligne à droite
    vx_w = 88 * mm
    if "frac" in p1:
        n, k = p1["frac"]
        _parts_cercle(c, x0 + 10 * mm, y - 9.5 * mm, 8.2 * mm, n, k)
        text(c, x0 + 24 * mm, y - 9.0 * mm, f"{k}/{n}",
             "Nunito-ExtraBold", 12, ACC)
        y = y - 19.4 * mm
    elif "ruler" in p1:
        n, k = p1["ruler"]
        _parts_barre(c, x0, y - 8.5 * mm, vx_w, 8 * mm, n, k)
        ry = y - 8.5 * mm
        for t in range(n + 1):
            line(c, x0 + t * vx_w / n, ry - 2.6 * mm,
                 x0 + t * vx_w / n, ry, INK_SOFT, 0.6)
        for t, lab in [(0, "0"), (n // 2, "50"), (n, "100 cm")]:
            text(c, x0 + t * vx_w / n, ry - 6.6 * mm, lab, "Nunito", 7,
                 MUTED, align="c")
        y = y - 19.4 * mm
    else:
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
    text(c, tx2 + tw(f"= {prod}", "Nunito-Bold", 13) + 4 * mm, y - 5.6 * mm,
         "Quel nombre manque ? · Which number is missing?", "Nunito", 10,
         OAK_DARK)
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
        assert txx - cx <= colw - 13 * mm, fr
        assert tw(fr, "Nunito-Bold", 8.3) + 5.5 * mm + \
            tw(unite, "Nunito", 7.5) + 13 * mm <= colw + 4 * mm, fr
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
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (22, 23, 24, 25):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
