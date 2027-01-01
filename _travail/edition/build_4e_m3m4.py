#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — Modules M3 (S6–8 : × et ÷ des décimaux, point) et M4 (S9–11 :
opérations mixtes 4 opérations, calculs multi-étapes, point).
Niveau 10 (G9) — EN : IB MYP 4. Même gabarit que 4e M1/M2 : page
gauche A/B/C/F, page droite D/E/Défi/H. Évaluations /8 en S8 et S11.
× décimal : produits partiels sur l'entier, puis la virgule (2,5 × 3 :
montre 75, la virgule donne 7,5). ÷ décimal : warizan sur l'entier,
la virgule revient (7,5 ÷ 3 : 75 ÷ 3 = 25, devient 2,5). Opérations
mixtes : × ÷ d'abord, puis + −. Chaque réponse est CALCULÉE puis
vérifiée par assertion (calc : entiers, décimaux, M, parenthèses).
"""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "4e")
os.makedirs(OUT, exist_ok=True)
W, H = 210 * mm, 297 * mm
NIV = 10
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
FOOT = "Abacus · Livre de l'élève · 4e — AICB · Oak International School"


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
    return s.replace(".", ",")


def calc(lbl):
    """Évalue un label mathématique : '875 ÷ 25', '0,35 + 0,65',
    '5M − 2M', '2 × (5 + 3)', '−24 + 30'. Retourne int ou float."""
    s = lbl.replace("=", " ")
    ok = all(ch in "0123456789 ,+−×÷().M-" for ch in s)
    assert ok, lbl
    s = s.replace("×", "*").replace("÷", "/").replace("−", "-")
    s = s.replace(",", ".").replace(" ", "")
    s = re.sub(r"(\d+)M", r"(\1*1000000)", s)
    return eval(s)


def proche(a, b):
    return abs(a - b) < 1e-9


def carte_page_local(c, page_gauche, sp):
    """Fond de page 4e (paramètre footer du kit)."""
    return carte_page(c, W, H, page_gauche=page_gauche,
                      numero=sp["pages"][0 if page_gauche else 1],
                      niveau=NIV, footer=FOOT)


def rep(c, x, y, s, size=10, align="c"):
    """Réponse en rouge (mode corrigé uniquement)."""
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    if S == 6:
        sp["tag"] = "Module 3 · ×/÷ décimaux"
        sp["titre"] = ("Multiplier les décimaux", "Multiplying decimals")
        sp["tiges"] = 7
        sp["ligne"] = ("Produits partiels sur l'entier, puis la "
                       "virgule.",
                       "Partial products on the whole number, then the "
                       "comma.")
        sp["b_add"] = [("0,25 × 4 =", 1.0), ("2,5 × 3 =", 7.5),
                       ("1,25 × 4 =", 5.0), ("0,125 × 8 =", 1.0),
                       ("0,5 × 6 =", 3.0), ("3,75 × 2 =", 7.5)]
        assert proche(0.25 * 4, 1.0) and proche(2.5 * 3, 7.5)
        assert proche(1.25 * 4, 5.0) and proche(0.125 * 8, 1.0)
        assert proche(0.5 * 6, 3.0) and proche(3.75 * 2, 7.5)
        sp["mental"] = ["0,25 × 4", "0,5 × 8", "2,5 × 3", "1,25 × 4",
                        "0,125 × 8", "3,75 × 2"]
        sp["ans_c"] = [1.0, 4.0, 7.5, 5.0, 1.0, 7.5]
        sp["astuce"] = "compte les crans de virgule"
        sp["dictee"] = [("zero virgule vingt-cinq",
                         "Zero point twenty-five", 0.25),
                        ("deux virgule cinq", "Two point five", 2.5),
                        ("sept virgule cinq", "Seven point five", 7.5),
                        ("quarante-cinq", "Forty-five", 45)]
        sp["p1"] = dict(chip="Problème 1 · Briques de jus",
                        q_en="Each brick holds 0.25 L. How much in 3? "
                             "in 12?",
                        q_fr="Chaque brique contient 0,25 L. Combien "
                             "dans 3 ? dans 12 ?",
                        boxes=(0.25, 3, 12, ""), unite="L")
        sp["p1"]["rows"] = [("3 × 0,25 =", 0.75), ("12 × 0,25 =", 3.0)]
        assert 3 * 0.25 == 0.75 and 12 * 0.25 == 3.0
        sp["aide234"] = [
            "Aide · Help : 25 × 3 = 75 · la virgule donne 0,75.",
            "Aide · Help : 2,5 × 3 · 25 × 3 = 75, puis 7,5.",
            "Aide · Help : 0,125 × 8 = 1 · huit fois.",
        ]
        sp["problemes"] = [
            ("Décimaux", "2,5 L, 3 fois : total ?",
             "2.5 L, 3 times.", "L", 7.5),
            ("Millièmes", "0,125 kg, 8 fois : total ?",
             "0.125 kg, 8 times.", "kg", 1.0),
            ("Deux étapes", "0,25 × 4, puis + 0,5 ?",
             "0.25 × 4, then + 0.5.", "L", 1.5),
        ]
        assert proche(2.5 * 3, 7.5) and proche(0.125 * 8, 1.0)
        assert proche(0.25 * 4 + 0.5, 1.5)
        sp["defi"] = ("0,25 × ", "", 1.0, 4)
        assert 0.25 * 4 == 1.0
        sp["h_t1"] = "1 · Refais 2,5 × 3 au boulier (75, puis la virgule)."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,25 × 4", 1.0), ("2,5 × 3", 7.5),
                    ("1,25 × 4", 5.0), ("0,125 × 8", 1.0),
                    ("0,5 × 6", 3.0), ("3,75 × 2", 7.5),
                    ("0,5 × 8", 4.0), ("0,125 × 4", 0.5),
                    ("2,5 × 2", 5.0), ("0,25 × 8", 2.0),
                    ("1,5 × 2", 3.0), ("0,75 × 4", 3.0)]
        sp["h_pb"] = [
            ("Décimaux", "2,5 L, 3 fois : total ?",
             "2.5 L, 3 times.", "L", 7.5),
            ("Millièmes", "0,125 kg, 8 fois : total ?",
             "0.125 kg, 8 times.", "kg", 1.0),
            ("Monnaie", "1,25 FCFA le cahier, 4 cahiers ?",
             "1.25 FCFA each, 4 books.", "FCFA", 5.0),
            ("Deux étapes", "0,25 × 4, puis + 0,5 ?",
             "0.25 × 4, then + 0.5.", "L", 1.5),
            ("Facteur manquant", "□ × 4 = 1. Quel est le facteur ?",
             "□ × 4 = 1. Find the factor.", "facteur", 0.25),
            ("Décimaux", "0,5 L, 6 fois : total ?",
             "0.5 L, 6 times.", "L", 3.0),
            ("Millièmes", "0,125 m, 4 fois : total ?",
             "0.125 m, 4 times.", "m", 0.5),
            ("Deux étapes", "0,125 × 8, puis − 0,5 ?",
             "0.125 × 8, then − 0.5.", "L", 0.5),
            ("Mesure", "3,75 m, 2 fois : total ?",
             "3.75 m, 2 times.", "m", 7.5),
            ("Décimaux", "0,75 L, 4 fois : total ?",
             "0.75 L, 4 times.", "L", 3.0),
        ]
        assert proche(0.125 * 4, 0.5) and proche(0.125 * 8 - 0.5, 0.5)
        assert proche(3.75 * 2, 7.5) and proche(0.75 * 4, 3.0)
        sp["f"] = [("Je multiplie l'entier d'abord.",
                    "I multiply the whole number first."),
                   ("Je décale la virgule ensuite.",
                    "I shift the comma afterwards."),
                   ("Je vérifie par l'ordre de grandeur.",
                    "I check by the size of the answer."),
                   ("Je pose 2,5 × 3 au boulier.",
                    "I set 2.5 × 3 on the abacus.")]
    elif S == 7:
        sp["tag"] = "Module 3 · ×/÷ décimaux"
        sp["titre"] = ("Diviser les décimaux", "Dividing decimals")
        sp["tiges"] = 7
        sp["ligne"] = ("Warizan sur l'entier, puis la virgule revient.",
                       "Warizan on the whole number, then the comma "
                       "comes back.")
        sp["b_add"] = [("7,5 ÷ 3 =", 2.5), ("1 ÷ 4 =", 0.25),
                       ("3 ÷ 8 =", 0.375), ("0,5 ÷ 2 =", 0.25),
                       ("2 ÷ 5 =", 0.4), ("4,8 ÷ 8 =", 0.6)]
        assert proche(7.5 / 3, 2.5) and proche(1 / 4, 0.25)
        assert proche(3 / 8, 0.375) and proche(0.5 / 2, 0.25)
        assert proche(2 / 5, 0.4) and proche(4.8 / 8, 0.6)
        sp["mental"] = ["7,5 ÷ 3", "1 ÷ 4", "1 ÷ 8", "0,5 ÷ 2",
                        "2 ÷ 5", "4,8 ÷ 8"]
        sp["ans_c"] = [2.5, 0.25, 0.125, 0.25, 0.4, 0.6]
        sp["astuce"] = "warizan, puis la virgule"
        sp["dictee"] = [("zero virgule vingt-cinq",
                         "Zero point twenty-five", 0.25),
                        ("deux virgule cinq", "Two point five", 2.5),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("zero virgule deux", "Zero point two", 0.2)]
        sp["p1"] = dict(chip="Problème 1 · Briques de jus",
                        q_en="How many 0.5 L bricks fill 4 L? 2 L?",
                        q_fr="Combien de briques de 0,5 L pour 4 L ? "
                             "pour 2 L ?",
                        boxes=(0.5, 8, 4, "L"), unite="briques")
        sp["p1"]["rows"] = [("4 ÷ 0,5 =", 8), ("2 ÷ 0,5 =", 4)]
        assert proche(4 / 0.5, 8) and proche(2 / 0.5, 4)
        sp["aide234"] = [
            "Aide · Help : 4 ÷ 0,5 · 40 ÷ 5 = 8 briques.",
            "Aide · Help : 7,5 ÷ 3 · 75 ÷ 3 = 25, puis 2,5.",
            "Aide · Help : 1 ÷ 8 = 0,125 · huitièmes.",
        ]
        sp["problemes"] = [
            ("Partage", "2 L en 8 verres : par verre ?",
             "2 L into 8 glasses.", "L", 0.25),
            ("Partage", "1 L en 4 verres : par verre ?",
             "1 L into 4 glasses.", "L", 0.25),
            ("Deux étapes", "1 ÷ 8, puis × 2 ?",
             "1 ÷ 8, then × 2.", "L", 0.25),
        ]
        assert proche(2 / 8, 0.25) and proche(1 / 4, 0.25)
        assert proche(1 / 8 * 2, 0.25)
        sp["defi"] = ("1 ÷ ", "", 0.125, 8)
        assert proche(1 / 8, 0.125)
        sp["h_t1"] = "1 · Refais 7,5 ÷ 3 au boulier (75 ÷ 3, la virgule)."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("7,5 ÷ 3", 2.5), ("1 ÷ 4", 0.25),
                    ("3 ÷ 8", 0.375), ("0,5 ÷ 2", 0.25),
                    ("2 ÷ 5", 0.4), ("4,8 ÷ 8", 0.6),
                    ("1 ÷ 8", 0.125), ("1 ÷ 2", 0.5),
                    ("2,4 ÷ 6", 0.4), ("0,9 ÷ 3", 0.3),
                    ("1 ÷ 5", 0.2), ("6,4 ÷ 8", 0.8)]
        sp["h_pb"] = [
            ("Partage", "2 L en 8 verres : par verre ?",
             "2 L into 8 glasses.", "L", 0.25),
            ("Partage", "1 L en 4 verres : par verre ?",
             "1 L into 4 glasses.", "L", 0.25),
            ("Partage", "3 L en 8 verres : par verre ?",
             "3 L into 8 glasses.", "L", 0.375),
            ("Monnaie", "2 500 FCFA en 5 enfants : chacun ?",
             "2 500 FCFA among 5 children.", "FCFA", 500),
            ("Deux étapes", "1 ÷ 8, puis × 2 ?",
             "1 ÷ 8, then × 2.", "L", 0.25),
            ("Manquant", "□ ÷ 8 = 0,125. Quel est le nombre ?",
             "□ ÷ 8 = 0.125. Find the number.", "nombre", 1),
            ("Partage", "4,8 m en 8 parts : par part ?",
             "4.8 m into 8 parts.", "m", 0.6),
            ("Partage", "0,9 L en 3 verres : par verre ?",
             "0.9 L into 3 glasses.", "L", 0.3),
            ("Deux étapes", "7,5 ÷ 3, puis × 4 ?",
             "7.5 ÷ 3, then × 4.", "L", 10.0),
            ("Partage", "2 L en 5 bouteilles : par bouteille ?",
             "2 L into 5 bottles.", "L", 0.4),
        ]
        assert proche(3 / 8, 0.375) and proche(1 / 8 * 2, 0.25)
        assert proche(7.5 / 3 * 4, 10.0) and proche(2 / 5, 0.4)
        sp["f"] = [("Je divise comme des entiers.",
                    "I divide as whole numbers."),
                   ("La virgule revient à sa place.",
                    "The comma comes back to its place."),
                   ("Je pose 7,5 ÷ 3 au boulier.",
                    "I set 7.5 ÷ 3 on the abacus."),
                   ("Je vérifie par la multiplication.",
                    "I check by multiplying.")]
    elif S == 8:
        sp["tag"] = "Module 3 · ×/÷ décimaux"
        sp["titre"] = ("Le point — ×/÷ décimaux",
                       "Review — decimal ×/÷")
        sp["tiges"] = 7
        sp["ligne"] = ("La virgule voyage : compte les crans !",
                       "The comma travels: count the steps!")
        sp["b_mixte"] = [("0,125 × 8 = ", "", 1.0),
                         ("7,5 ÷ 3 = ", "", 2.5),
                         ("2,5 × 3 = ", "", 7.5),
                         ("1 ÷ 5 = ", "", 0.2)]
        assert proche(0.125 * 8, 1.0) and proche(7.5 / 3, 2.5)
        assert proche(2.5 * 3, 7.5) and proche(1 / 5, 0.2)
        sp["mental"] = ["0,25 × 4", "0,125 × 8", "7,5 ÷ 3", "3 ÷ 8",
                        "2,5 × 3", "1 ÷ 5"]
        sp["ans_c"] = [1.0, 1.0, 2.5, 0.375, 7.5, 0.2]
        sp["astuce"] = "× d'abord, ÷ ensuite"
        sp["dictee"] = [("un", "One", 1),
                        ("sept virgule cinq", "Seven point five", 7.5),
                        ("cent vingt-cinq", "One hundred twenty-five",
                         125),
                        ("douze mille", "Twelve thousand", 12000)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0.25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien "
                             "dans 4 ? dans 8 ?",
                        boxes=(0.25, 4, 8, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert 4 * 0.25 == 1.0 and 8 * 0.25 == 2.0
        sp["aide234"] = [
            "Aide · Help : 0,25 × 12 · 25 × 12 = 300.",
            "Aide · Help : 3 ÷ 8 = 0,375 · huitièmes.",
            "Aide · Help : 7,5 ÷ 3, puis × 4 · étapes.",
        ]
        sp["problemes"] = [
            ("Décimaux", "0,25 L, 12 fois : total ?",
             "0.25 L, 12 times.", "L", 3.0),
            ("Partage", "3 L en 8 verres : par verre ?",
             "3 L into 8 glasses.", "L", 0.375),
            ("Deux étapes", "7,5 ÷ 3, puis × 4 ?",
             "7.5 ÷ 3, then × 4.", "L", 10.0),
        ]
        assert proche(0.25 * 12, 3.0) and proche(3 / 8, 0.375)
        assert proche(7.5 / 3 * 4, 10.0)
        sp["defi"] = ("7,5 ÷ ", "", 2.5, 3)
        assert proche(7.5 / 3, 2.5)
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,25 × 4", 1.0), ("2,5 × 3", 7.5),
                    ("0,125 × 8", 1.0), ("7,5 ÷ 3", 2.5),
                    ("3 ÷ 8", 0.375), ("1 ÷ 5", 0.2),
                    ("1,25 × 4", 5.0), ("4,8 ÷ 8", 0.6),
                    ("0,5 ÷ 2", 0.25), ("2 ÷ 5", 0.4),
                    ("0,5 × 6", 3.0), ("1 ÷ 8", 0.125)]
        sp["h_pb"] = [
            ("Décimaux", "0,25 L, 12 fois : total ?",
             "0.25 L, 12 times.", "L", 3.0),
            ("Partage", "3 L en 8 verres : par verre ?",
             "3 L into 8 glasses.", "L", 0.375),
            ("Deux étapes", "7,5 ÷ 3, puis × 4 ?",
             "7.5 ÷ 3, then × 4.", "L", 10.0),
            ("Manquant", "□ × 8 = 1. Quel est le facteur ?",
             "□ × 8 = 1. Find the factor.", "facteur", 0.125),
            ("Partage", "2 L en 8 verres : par verre ?",
             "2 L into 8 glasses.", "L", 0.25),
            ("Décimaux", "3,75 m, 2 fois : total ?",
             "3.75 m, 2 times.", "m", 7.5),
            ("Millièmes", "0,125 kg, 4 fois : total ?",
             "0.125 kg, 4 times.", "kg", 0.5),
            ("Deux étapes", "1 ÷ 8, puis × 2 ?",
             "1 ÷ 8, then × 2.", "L", 0.25),
            ("Monnaie", "2,5 FCFA le crayon, 3 crayons ?",
             "2.5 FCFA each, 3 pencils.", "FCFA", 7.5),
            ("Partage", "2 L en 5 bouteilles : par bouteille ?",
             "2 L into 5 bottles.", "L", 0.4),
        ]
        assert proche(0.125 * 4, 0.5) and proche(2.5 * 3, 7.5)
        assert proche(2 / 5, 0.4)
        sp["f"] = None
        sp["f_tag"] = "×/÷ décimaux · Decimal ×/÷ · 1 pt each"
        sp["eval"] = [("0,25 × 4", 1.0), ("0,125 × 8", 1.0),
                      ("7,5 ÷ 3", 2.5), ("3 ÷ 8", 0.375),
                      ("2,5 × 3", 7.5), ("1 ÷ 5", 0.2),
                      ("1,25 × 4", 5.0), ("4,8 ÷ 8", 0.6)]
    elif S == 9:
        sp["tag"] = "Module 4 · Opérations mixtes"
        sp["titre"] = ("Opérations mixtes", "Mixed operations")
        sp["tiges"] = 4
        sp["ligne"] = ("× et ÷ d'abord, puis + et − — le boulier "
                       "suit.",
                       "× and ÷ first, then + and − — the abacus "
                       "follows.")
        sp["b_mixte"] = [("346 × 27 + 35 = ", "", 9377),
                         ("25 × 400 − 1000 = ", "", 9000),
                         ("12 000 − 800 ÷ 4 = ", "", 11800),
                         ("0,5 × 8 + 0,25 = ", "", 4.25)]
        assert 346 * 27 + 35 == 9377 and 25 * 400 - 1000 == 9000
        assert 12000 - 800 // 4 == 11800
        assert proche(0.5 * 8 + 0.25, 4.25)
        sp["mental"] = ["45×24−300", "96÷8+45", "2,5×3", "1080−300",
                        "875÷25", "0,5×8"]
        sp["ans_c"] = [780, 57, 7.5, 780, 35, 4.0]
        sp["astuce"] = "× et ÷ avant + et −"
        sp["dictee"] = [("quarante-cinq", "Forty-five", 45),
                        ("trente-cinq", "Thirty-five", 35),
                        ("quatre-vingt-dix", "Ninety", 90),
                        ("deux mille cinq cents", "Two thousand five "
                         "hundred", 2500)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="Each carton holds 24 crayons. How many "
                             "in 4? in 6?",
                        q_fr="Chaque carton contient 24 crayons. "
                             "Combien dans 4 ? dans 6 ?",
                        boxes=(24, 4, 6, ""), unite="crayons")
        sp["p1"]["rows"] = [("4 × 24 =", 96), ("6 × 24 =", 144)]
        assert 4 * 24 == 96 and 6 * 24 == 144
        sp["aide234"] = [
            "Aide · Help : 346 × 27 = 9 342, + 35 = 9 377.",
            "Aide · Help : 25 × 400 = 10 000, − 1000.",
            "Aide · Help : 800 ÷ 4 = 200, puis 12 000 − 200.",
        ]
        sp["problemes"] = [
            ("Mixtes", "346 × 27 + 35 : total ?",
             "346 × 27 + 35.", "cartes", 9377),
            ("Mixtes", "25 × 400 − 1000 : reste ?",
             "25 × 400 − 1000.", "FCFA", 9000),
            ("Deux étapes", "96 000 ÷ 8, puis − 800 ?",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
        ]
        assert 346 * 27 + 35 == 9377 and 25 * 400 - 1000 == 9000
        assert 96000 // 8 - 800 == 11200
        sp["defi"] = ("346 × 27 + ", "", 9377, 35)
        assert 346 * 27 + 35 == 9377
        sp["h_t1"] = "1 · Refais 346 × 27 + 35 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("346 × 27 + 35", 9377), ("25 × 400 − 1000", 9000),
                    ("12 000 − 800 ÷ 4", 11800), ("0,5 × 8 + 0,25", 4.25),
                    ("96 000 ÷ 8 − 800", 11200), ("45 × 24 − 300", 780),
                    ("60 ÷ 4 + 25", 40), ("2 × (5 + 3) − 6", 10),
                    ("12 × 4 + 800", 848), ("1080 − 300 ÷ 3", 980),
                    ("0,25 × 4 + 0,5", 1.5), ("875 ÷ 25 × 2", 70)]
        sp["h_pb"] = [
            ("Mixtes", "346 × 27 + 35 : total ?",
             "346 × 27 + 35.", "cartes", 9377),
            ("Mixtes", "25 × 400 − 1000 : reste ?",
             "25 × 400 − 1000.", "FCFA", 9000),
            ("Deux étapes", "96 000 ÷ 8, puis − 800 ?",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
            ("Mixtes", "0,5 × 8 + 0,25 : total ?",
             "0.5 × 8 + 0.25.", "L", 4.25),
            ("Deux étapes", "1080 ÷ 3, puis + 120 ?",
             "1080 ÷ 3, then + 120.", "cartes", 480),
            ("Mixtes", "2 345 × 2 − 690 : reste ?",
             "2 345 × 2 − 690.", "FCFA", 4000),
            ("Partage", "144 crayons en 6 cartons : par carton ?",
             "144 crayons into 6 cartons.", "crayons", 24),
            ("Mixtes", "12 × 4 + 800 : total ?",
             "12 × 4 + 800.", "perles", 848),
            ("Deux étapes", "875 ÷ 25, puis × 2 ?",
             "875 ÷ 25, then × 2.", "FCFA", 70),
            ("Mixtes", "0,25 × 4 + 0,5 : total ?",
             "0.25 × 4 + 0.5.", "L", 1.5),
        ]
        assert 1080 // 3 + 120 == 480 and 2345 * 2 - 690 == 4000
        assert 144 // 6 == 24 and proche(0.25 * 4 + 0.5, 1.5)
        sp["f"] = [("Je respecte les priorités × ÷.",
                    "I respect the × ÷ order."),
                   ("Je pose chaque étape au boulier.",
                    "I set each step on the abacus."),
                   ("Je vérifie chaque étape.",
                    "I check each step."),
                   ("Je réponds avec l'unité.",
                    "I answer with the unit.")]
    elif S == 10:
        sp["tag"] = "Module 4 · Opérations mixtes"
        sp["titre"] = ("Calculs multi-étapes", "Multi-step problems")
        sp["tiges"] = 5
        sp["ligne"] = ("Une étape à la fois — parenthèses d'abord.",
                       "One step at a time — brackets first.")
        sp["b_mixte"] = [("(15 000 ÷ 3) × 5 = ", "", 25000),
                         ("45 × 24 ÷ 8 = ", "", 135),
                         ("96 000 ÷ 8 − 800 = ", "", 11200),
                         ("(0,5 + 0,125) × 2 = ", "", 1.25)]
        assert (15000 / 3) * 5 == 25000 and 45 * 24 / 8 == 135
        assert 96000 // 8 - 800 == 11200
        assert proche((0.5 + 0.125) * 2, 1.25)
        sp["mental"] = ["15 000÷3×5", "45×24÷8", "96 000÷8",
                        "2×(5+3)", "875÷25×2", "1−0,125"]
        sp["ans_c"] = [25000, 135, 12000, 16, 70, 0.875]
        sp["astuce"] = "une étape à la fois"
        sp["dictee"] = [("cent trente-cinq", "One hundred thirty-five",
                         135),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000),
                        ("onze mille deux cents", "Eleven thousand two "
                         "hundred", 11200),
                        ("un virgule vingt-cinq",
                         "One point twenty-five", 1.25)]
        sp["p1"] = dict(chip="Problème 1 · Liasses de feuillets",
                        q_en="Each bundle holds 500 sheets. How many "
                             "in 8? in 4?",
                        q_fr="Chaque liasse contient 500 feuillets. "
                             "Combien dans 8 ? dans 4 ?",
                        boxes=(500, 8, 4, ""), unite="feuillets")
        sp["p1"]["rows"] = [("8 × 500 =", 4000), ("4 × 500 =", 2000)]
        assert 8 * 500 == 4000 and 4 * 500 == 2000
        sp["aide234"] = [
            "Aide · Help : 15 000 ÷ 3 = 5 000, puis × 5.",
            "Aide · Help : 45 × 24 = 1080, puis ÷ 8 = 135.",
            "Aide · Help : (0,5 + 0,125) = 0,625, puis × 2.",
        ]
        sp["problemes"] = [
            ("Règle de trois", "3 livres = 15 000 FCFA. 5 livres ?",
             "3 books = 15 000 FCFA. 5 books?", "FCFA", 25000),
            ("Mixtes", "45 × 24 ÷ 8 : combien ?",
             "45 × 24 ÷ 8.", "cartes", 135),
            ("Deux étapes", "(0,5 + 0,125) × 2 : total ?",
             "(0.5 + 0.125) × 2.", "L", 1.25),
        ]
        assert 15000 / 3 * 5 == 25000 and 45 * 24 / 8 == 135
        assert proche((0.5 + 0.125) * 2, 1.25)
        sp["defi"] = ("(15 000 ÷ 3) × ", "", 25000, 5)
        assert (15000 / 3) * 5 == 25000
        sp["h_t1"] = "1 · Refais (15 000 ÷ 3) × 5 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("(15 000 ÷ 3) × 5", 25000), ("45 × 24 ÷ 8", 135),
                    ("96 000 ÷ 8 − 800", 11200),
                    ("(0,5 + 0,125) × 2", 1.25),
                    ("15 000 ÷ 3 × 5", 25000), ("346 × 27 − 42", 9300),
                    ("12 × 4 + 800", 848), ("(875 ÷ 25) × 2", 70),
                    ("25 × 400 − 1000", 9000), ("(1 − 0,125) × 8", 7.0),
                    ("60 ÷ 4 + 25", 40), ("(0,25 + 0,25) × 4", 2.0)]
        sp["h_pb"] = [
            ("Règle de trois", "3 livres = 15 000 FCFA. 5 livres ?",
             "3 books = 15 000 FCFA. 5 books?", "FCFA", 25000),
            ("Mixtes", "45 × 24 ÷ 8 : combien ?",
             "45 × 24 ÷ 8.", "cartes", 135),
            ("Deux étapes", "(0,5 + 0,125) × 2 : total ?",
             "(0.5 + 0.125) × 2.", "L", 1.25),
            ("Deux étapes", "8 × 500, puis − 1000 ?",
             "8 × 500, then − 1000.", "feuillets", 3000),
            ("Mixtes", "346 × 27 − 42 : reste ?",
             "346 × 27 − 42.", "cartes", 9300),
            ("Règle de trois", "4 cahiers = 5 000 FCFA. 8 cahiers ?",
             "4 books = 5 000 FCFA. 8 books?", "FCFA", 10000),
            ("Deux étapes", "96 000 ÷ 8, puis − 800 ?",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
            ("Mixtes", "(1 − 0,125) × 8 : total ?",
             "(1 − 0.125) × 8.", "L", 7.0),
            ("Partage", "4 200 FCFA en 6 enfants : chacun ?",
             "4 200 FCFA among 6 children.", "FCFA", 700),
            ("Deux étapes", "12 × 4 + 800 : total ?",
             "12 × 4 + 800.", "perles", 848),
        ]
        assert 8 * 500 - 1000 == 3000 and 4 * 3 == 12
        assert 5000 / 4 * 8 == 10000 and 4200 // 6 == 700
        sp["f"] = [("Je commence par les parenthèses.",
                    "I start with the brackets."),
                   ("Je pose chaque étape au boulier.",
                    "I set each step on the abacus."),
                   ("Je garde l'unité jusqu'au bout.",
                    "I keep the unit to the end."),
                   ("Je vérifie l'ordre de grandeur.",
                    "I check the size of the answer.")]
    elif S == 11:
        sp["tag"] = "Module 4 · Opérations mixtes"
        sp["titre"] = ("Le point — opérations mixtes",
                       "Review — mixed operations")
        sp["tiges"] = 3
        sp["ligne"] = ("Priorités, étapes, unités : tout se vérifie.",
                       "Order, steps, units: check everything.")
        sp["b_mixte"] = [("2,5 × 3 = ", "", 7.5),
                         ("7,5 ÷ 3 = ", "", 2.5),
                         ("346 × 27 − 42 = ", "", 9300),
                         ("1 ÷ 8 = ", "", 0.125)]
        assert proche(2.5 * 3, 7.5) and proche(7.5 / 3, 2.5)
        assert 346 * 27 - 42 == 9300 and proche(1 / 8, 0.125)
        sp["mental"] = ["2,5×3", "7,5÷3", "0,125×8", "45×24÷8",
                        "875÷25", "1÷8"]
        sp["ans_c"] = [7.5, 2.5, 1.0, 135, 35, 0.125]
        sp["astuce"] = "priorités !"
        sp["dictee"] = [("deux virgule cinq", "Two point five", 2.5),
                        ("cent trente-cinq", "One hundred thirty-five",
                         135),
                        ("cent vingt-cinq", "One hundred twenty-five",
                         125),
                        ("douze mille", "Twelve thousand", 12000)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0.25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien "
                             "dans 4 ? dans 8 ?",
                        boxes=(0.25, 4, 8, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert 4 * 0.25 == 1.0 and 8 * 0.25 == 2.0
        sp["aide234"] = [
            "Aide · Help : 2,5 × 3 · 25 × 3 = 75, puis 7,5.",
            "Aide · Help : 45 × 24 ÷ 8 · étapes.",
            "Aide · Help : 1 ÷ 8 = 0,125 · huitièmes.",
        ]
        sp["problemes"] = [
            ("Mixtes", "2,5 × 3 + 0,25 : total ?",
             "2.5 × 3 + 0.25.", "L", 7.75),
            ("Mixtes", "45 × 24 ÷ 8 : combien ?",
             "45 × 24 ÷ 8.", "cartes", 135),
            ("Deux étapes", "25 × 400 − 1000 : reste ?",
             "25 × 400 − 1000.", "FCFA", 9000),
        ]
        assert proche(2.5 * 3 + 0.25, 7.75) and 45 * 24 / 8 == 135
        assert 25 * 400 - 1000 == 9000
        sp["defi"] = ("25 × 400 − ", "", 9000, 1000)
        assert 25 * 400 - 1000 == 9000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,5 × 3", 7.5), ("7,5 ÷ 3", 2.5),
                    ("0,125 × 8", 1.0), ("1 ÷ 8", 0.125),
                    ("45 × 24 ÷ 8", 135), ("346 × 27 − 42", 9300),
                    ("25 × 400 − 1000", 9000), ("12 000 − 800 ÷ 4",
                                                11800),
                    ("(0,5 + 0,125) × 2", 1.25), ("96 000 ÷ 8", 12000),
                    ("0,25 × 4 + 0,5", 1.5), ("875 ÷ 25 × 2", 70)]
        sp["h_pb"] = [
            ("Mixtes", "2,5 × 3 + 0,25 : total ?",
             "2.5 × 3 + 0.25.", "L", 7.75),
            ("Mixtes", "45 × 24 ÷ 8 : combien ?",
             "45 × 24 ÷ 8.", "cartes", 135),
            ("Deux étapes", "25 × 400 − 1000 : reste ?",
             "25 × 400 − 1000.", "FCFA", 9000),
            ("Règle de trois", "3 livres = 15 000 FCFA. 5 livres ?",
             "3 books = 15 000 FCFA. 5 books?", "FCFA", 25000),
            ("Mixtes", "0,5 × 8 + 0,25 : total ?",
             "0.5 × 8 + 0.25.", "L", 4.25),
            ("Partage", "144 crayons en 6 cartons : par carton ?",
             "144 crayons into 6 cartons.", "crayons", 24),
            ("Deux étapes", "96 000 ÷ 8, puis − 800 ?",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
            ("Mixtes", "12 × 4 + 800 : total ?",
             "12 × 4 + 800.", "perles", 848),
            ("Décimaux", "0,25 L, 12 fois : total ?",
             "0.25 L, 12 times.", "L", 3.0),
            ("Deux étapes", "875 ÷ 25, puis × 2 ?",
             "875 ÷ 25, then × 2.", "FCFA", 70),
        ]
        assert 144 // 6 == 24 and proche(0.25 * 12, 3.0)
        assert proche(875 / 25 * 2, 70)
        sp["f"] = None
        sp["f_tag"] = "Opérations mixtes · Mixed ops · 1 pt each"
        sp["eval"] = [("2,5 × 3", 7.5), ("7,5 ÷ 3", 2.5),
                      ("346 × 27", 9342), ("96 000 ÷ 8", 12000),
                      ("0,125 × 8", 1.0), ("1 ÷ 8", 0.125),
                      ("45 × 24 − 300", 780), ("25 × 40 − 100", 900)]
    # --- vérifications transversales : calc() sur tous les labels purs
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        assert proche(calc(lbl), v), lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert proche(calc(m), v), m
    for lbl, v in sp.get("eval", []):
        assert proche(calc(lbl), v), lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0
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
A_CARTES = {
    6: ("Multiply the whole number, then shift the comma.",
        "Multiplie l'entier, puis décale la virgule.",
        [("Produits partiels · Partial products",
          "25 × 3 = 75, la virgule donne 7,5"),
         ("Les crans de virgule · Comma steps",
          "2,5 × 3 = 7,5 : un cran")],
        75, "2,5 × 3 = 7,5 : montre 75, la virgule donne 7,5",
        "2.5 × 3 = 7.5: show 75, the comma gives 7.5"),
    7: ("Divide as whole numbers — the comma comes back.",
        "Divise comme des entiers — la virgule revient.",
        [("Warizan sur l'entier · Warizan first",
          "7,5 ÷ 3 : 75 ÷ 3 = 25"),
         ("La virgule revient · Comma back",
          "75 ÷ 3 = 25, devient 2,5")],
        25, "7,5 ÷ 3 = 2,5 : montre 25, la virgule revient",
        "7.5 ÷ 3 = 2.5: show 25, the comma comes back"),
    8: ("Multiply and divide decimals — check by the inverse.",
        "Multiplie et divise les décimaux — vérifie par l'inverse.",
        [("× et ÷ décimaux · Decimal × and ÷",
          "0,25 × 4 = 1 · 7,5 ÷ 3 = 2,5"),
         ("Vérifie par l'inverse · Check by inverse",
          "2,5 × 3 = 7,5 : vérifie !")],
        75, "2,5 × 3 = 7,5 : montre 75 pour vérifier",
        "2.5 × 3 = 7.5: show 75 to check"),
    9: ("× and ÷ first, then + and −.",
        "× et ÷ d'abord, puis + et −.",
        [("Les priorités · Order of operations",
          "× ÷ d'abord, puis + −"),
         ("Un exemple · One example",
          "346 × 27 + 35 = 9 377")],
        9377, "346 × 27 + 35 : deux étapes au boulier",
        "346 × 27 + 35: two steps on the abacus"),
    10: ("One step at a time. Brackets first!",
         "Une étape à la fois. Les parenthèses d'abord !",
         [("Étape par étape · Step by step",
           "15 000 ÷ 3 = 5 000, × 5 = 25 000"),
          ("Parenthèses · Brackets",
           "(0,5 + 0,125) × 2 = 1,25")],
         25000, "(15 000 ÷ 3) × 5 = 25 000 : étape par étape",
         "(15 000 ÷ 3) × 5 = 25 000: step by step"),
    11: ("Quick recall before the check-up: priorities!",
         "Rappel rapide avant le bilan : les priorités !",
         [("Révision ×÷ décimaux · Decimal review",
           "0,125 × 8 = 1 · 1 ÷ 8 = 0,125"),
          ("Révision mixtes · Mixed review",
           "45 × 24 − 300 = 780")],
         780, "45 × 24 − 300 = 780 : priorités !",
         "45 × 24 − 300 = 780: order of operations!"),
}


def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    con_en, con_fr, cartes, sb_n, cap_fr, cap_en = A_CARTES[S]
    y = consigne(c, x0, y, con_en, con_fr, largeur, taille=11.5)
    y -= 1.0 * mm
    tw5 = (largeur - 6 * mm) / 2
    for k, (tit, pairs) in enumerate(cartes):
        cx = x0 + k * (tw5 + 6 * mm)
        rrect(c, cx, y - 14 * mm, tw5, 14 * mm, 2, fill=ACC_P)
        text(c, cx + 4 * mm, y - 5.2 * mm, tit, "Nunito-Bold", 9.5,
             OAK_DARK)
        text(c, cx + 4 * mm, y - 11.2 * mm, pairs, "Nunito-ExtraBold",
             11.5, INK)
    y -= 16.4 * mm
    sw, sh = 30 * mm, 13 * mm
    dessiner_soroban(c, x0, y - sh, sw, sh, 4 if sb_n < 10000 else 5,
                     nombre=sb_n)
    dx = x0 + sw + 4 * mm
    text(c, dx, y - 5.4 * mm, cap_fr, "Nunito-ExtraBold", 11.5, INK)
    text(c, dx, y - 9.8 * mm, cap_en, "Nunito", 9, OAK_DARK)
    y -= 14.4 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y


# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise",
                   ACC)
    y -= 1.4 * mm
    if S in (6, 7):
        y = consigne(c, x0, y,
                     "Line up the commas, then compute.",
                     "J'aligne les virgules, puis je calcule.",
                     largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, v) in enumerate(sp["b_add"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11) + 1.5 * mm
            assert bx + 15 * mm <= cx + col2 - 6 * mm, f"b_add {i}"
            boite_reponse(c, bx, yy - 1.9 * mm, 15 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 7.5 * mm, yy + 0.6 * mm, fmt(v), 9.5)
        _nr = (len(sp["b_add"]) + 1) // 2
        y = y - 7.8 * mm - (_nr - 1) * 9.6 * mm - 2.5 * mm - 1.4 * mm
    else:
        y = consigne(c, x0, y,
                     "Complete each one. Watch the order!",
                     "Complète chaque ligne. Attention à l'ordre !",
                     largeur, taille=11)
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
            bw_m = 16 * mm if v >= 1000000 else 14 * mm
            assert tx + bw_m <= cx + col2 - 6 * mm, f"b_mixte {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, bw_m, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + bw_m / 2, yy + 0.6 * mm, fmt(v),
                    8 if v >= 1000000 else 9.5)
            if tail:
                text(c, tx + bw_m + 1 * mm, yy, tail, "Nunito-Bold",
                     11.5, INK)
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
    text(c, px + 9.5 * mm, y - 3.6 * mm, "Astuce · Tip:", "Nunito-Bold",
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
    sb_w3 = (34 if t == 4 else (38 if t == 5 else
             (48 if t == 7 else 52))) * mm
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
                            .replace("−", "-").replace("=", "")
                            .replace(",", ".").replace(" ", "")
                            .strip()) == _v, _lbl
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
        path = os.path.join(OUT, f"4e_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · 4e · Séance {S} — {sp['titre'][0]}"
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
