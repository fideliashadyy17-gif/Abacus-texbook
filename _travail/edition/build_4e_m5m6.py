#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — Modules M5 (S12–14 : ×/÷ par puissances de 10, grands nombres
et ordres, point) et M6 (S15–17 : fractions/équivalences, opérations
fractions, point). Niveau 10 (G9) — EN : IB MYP 4. Même gabarit :
page gauche A/B/C/F, page droite D/E/Défi/H. Évaluations /8 en S14
et S17. Fractions : équivalences (3/4 = 75/100 = 0,75), même
dénominateur (3/8 + 2/8 = 5/8), fraction d'un nombre (÷ le bas,
× le haut). Le vérificateur transversal gère « a/b de nb » (nb×a//d)
et les additions de fractions (somme des numérateurs).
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
    '5M − 2M', '2 × (5 + 3)'. Retourne int ou float."""
    s = lbl.replace("=", " ")
    ok = all(ch in "0123456789 ,+−×÷().M-" for ch in s)
    assert ok, lbl
    s = s.replace("×", "*").replace("÷", "/").replace("−", "-")
    s = s.replace(",", ".").replace(" ", "")
    s = re.sub(r"(\d+)M", r"(\1*1000000)", s)
    return eval(s)


def calc5(lbl):
    """calc() + fractions : '1/4 de 12' -> 3 ; '3/8+2/8' -> 5."""
    lbl = lbl.replace("=", " ")
    if " de " in lbl:
        frac, nb = lbl.split(" de ")
        a, b = frac.strip().split("/")
        return int(nb.strip()) * int(a) // int(b)
    if "/" in lbl:
        total = 0
        for part in lbl.split("+"):
            a, b = part.strip().split("/")
            total += int(a)
        return total
    return calc(lbl)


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
    if S == 12:
        sp["tag"] = "Module 5 · Puissances de 10"
        sp["titre"] = ("×/÷ par 10, 100, 1000", "×/÷ by 10, 100, 1000")
        sp["tiges"] = 5
        sp["ligne"] = ("Chaque zéro = un bond de tige ; la virgule "
                       "saute en sens inverse.",
                       "Each zero = one rod jump; the comma jumps the "
                       "other way.")
        sp["b_add"] = [("346 × 100 =", 34600), ("34 600 ÷ 100 =", 346),
                       ("0,35 × 100 =", 35), ("25 × 1000 =", 25000),
                       ("45 ÷ 10 =", 4.5), ("0,45 × 10 =", 4.5)]
        assert 346 * 100 == 34600 and 34600 / 100 == 346
        assert proche(0.35 * 100, 35) and 25 * 1000 == 25000
        assert proche(45 / 10, 4.5) and proche(0.45 * 10, 4.5)
        sp["mental"] = ["346×100", "34 600÷100", "0,35×100", "25×1000",
                        "45÷10", "0,05×100"]
        sp["ans_c"] = [34600, 346, 35.0, 25000, 4.5, 5.0]
        sp["astuce"] = "compte les zéros"
        sp["dictee"] = [("dix mille", "Ten thousand", 10000),
                        ("cent mille", "Hundred thousand", 100000),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("trois virgule cinq", "Three point five", 3.5)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="Each carton holds 24 crayons. How many "
                             "in 10? in 100?",
                        q_fr="Chaque carton contient 24 crayons. "
                             "Combien dans 10 ? dans 100 ?",
                        boxes=(24, 10, 100, ""), unite="crayons")
        sp["p1"]["rows"] = [("10 × 24 =", 240), ("100 × 24 =", 2400)]
        assert 10 * 24 == 240 and 100 * 24 == 2400
        sp["aide234"] = [
            "Aide · Help : 2,45 m = 245 cm · deux bonds de 100.",
            "Aide · Help : 5,25 kg = 5 250 g · trois bonds.",
            "Aide · Help : 346 × 100 = 34 600, ÷ 10 = 3 460.",
        ]
        sp["problemes"] = [
            ("Puissances", "2,45 m en cm : × 100 ?",
             "2.45 m in cm.", "cm", 245),
            ("Puissances", "5,25 kg en g : × 1000 ?",
             "5.25 kg in g.", "g", 5250),
            ("Deux étapes", "346 × 100, puis ÷ 10 ?",
             "346 × 100, then ÷ 10.", "crayons", 3460),
        ]
        assert proche(2.45 * 100, 245) and proche(5.25 * 1000, 5250)
        assert 346 * 100 / 10 == 3460
        sp["defi"] = ("34 600 ÷ ", "", 346, 100)
        assert 34600 / 100 == 346
        sp["h_t1"] = "1 · Refais 346 × 100 et 0,35 × 100 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("346 × 100", 34600), ("34 600 ÷ 100", 346),
                    ("0,35 × 100", 35), ("25 × 1000", 25000),
                    ("45 ÷ 10", 4.5), ("0,45 × 10", 4.5),
                    ("7 × 1000", 7000), ("0,5 × 100", 50),
                    ("250 × 10", 2500), ("0,05 × 10", 0.5),
                    ("5 × 1000", 5000), ("12 ÷ 10", 1.2)]
        sp["h_pb"] = [
            ("Puissances", "2,45 m en cm : × 100 ?",
             "2.45 m in cm.", "cm", 245),
            ("Puissances", "5,25 kg en g : × 1000 ?",
             "5.25 kg in g.", "g", 5250),
            ("Deux étapes", "346 × 100, puis ÷ 10 ?",
             "346 × 100, then ÷ 10.", "crayons", 3460),
            ("Puissances", "0,5 L en cL : × 100 ?",
             "0.5 L in cL.", "cL", 50),
            ("Manquant", "□ × 10 = 450. Quel est le facteur ?",
             "□ × 10 = 450. Find the factor.", "facteur", 45),
            ("Puissances", "12 m en mm : × 1000 ?",
             "12 m in mm.", "mm", 12000),
            ("Puissances", "45 FCFA × 100 : total ?",
             "45 FCFA × 100.", "FCFA", 4500),
            ("Deux étapes", "0,125 × 1000, puis − 25 ?",
             "0.125 × 1000, then − 25.", "g", 100),
            ("Puissances", "3,5 L en dL : × 10 ?",
             "3.5 L in dL.", "dL", 35),
            ("Deux étapes", "25 × 1000, puis ÷ 100 ?",
             "25 × 1000, then ÷ 100.", "crayons", 250),
        ]
        assert 0.5 * 100 == 50 and 12 * 1000 == 12000
        assert proche(0.125 * 1000 - 25, 100) and proche(3.5 * 10, 35)
        assert 25 * 1000 / 100 == 250
        sp["f"] = [("×100 : deux bonds de tige.",
                    "×100: two rod jumps."),
                   ("÷100 : la virgule saute à gauche.",
                    "÷100: the comma jumps left."),
                   ("Je convertis m en cm par ×100.",
                    "I convert m to cm by ×100."),
                   ("Je vérifie l'ordre de grandeur.",
                    "I check the size of the answer.")]
    elif S == 13:
        sp["tag"] = "Module 5 · Puissances de 10"
        sp["titre"] = ("Grands nombres, ordres", "Large numbers, orders")
        sp["tiges"] = 8
        sp["ligne"] = ("La tige de gauche décide : 34 670 370 > "
                       "34 607 370.",
                       "The left rod decides: 34 670 370 > 34 607 370.")
        sp["b_mixte"] = [("9 DM, 9 unités = ", "", 90000009),
                         ("7 DM, 5M, 2 milliers = ", "", 75002000),
                         ("60 000 000 + 40 000 = ", "", 60040000),
                         ("20M + 300 000 + 400 = ", "", 20300400)]
        assert 90000000 + 9 == 90000009
        assert 70000000 + 5000000 + 2000 == 75002000
        assert 60000000 + 40000 == 60040000
        assert 20000000 + 300000 + 400 == 20300400
        sp["mental"] = ["60M+340", "25M+5M", "34M−4M", "50 000+60",
                        "70M−20M", "10M+90"]
        sp["ans_c"] = [60000340, 30000000, 30000000, 50060, 50000000,
                       10000090]
        sp["astuce"] = "la tige de gauche décide"
        sp["dictee"] = [("vingt-cinq millions", "Twenty-five million",
                         25000000),
                        ("quatre-vingt millions", "Eighty million",
                         80000000),
                        ("neuf millions neuf", "Nine million nine",
                         9000009),
                        ("soixante millions", "Sixty million",
                         60000000)]
        sp["p1"] = dict(chip="Problème 1 · Navires de feuillets",
                        q_en="Each ship carries 10 000 000 sheets. How "
                             "many in 3? in 5?",
                        q_fr="Chaque navire transporte 10 000 000 "
                             "feuillets. Combien dans 3 ? dans 5 ?",
                        boxes=(10000000, 3, 5, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("3 × 10 000 000 =", 30000000),
                            ("5 × 10 000 000 =", 50000000)]
        assert 3 * 10000000 == 30000000 and 5 * 10000000 == 50000000
        sp["aide234"] = [
            "Aide · Help : 9 DM = 90 000 000, + 9 unités.",
            "Aide · Help : 25M < 96M : la tige de gauche.",
            "Aide · Help : 60M + 340 = 60 000 340.",
        ]
        sp["problemes"] = [
            ("Comparaison", "25M ou 96M : le plus grand ?",
             "25M or 96M?", "nombre", 96000000),
            ("Décomposition", "20 300 400 = 20M + ?",
             "20 300 400 = 20M + ?.", "nombre", 300400),
            ("Deux étapes", "60M + 340, puis − 300 ?",
             "60M + 340, then − 300.", "feuillets", 60000040),
        ]
        assert 96000000 > 25000000 and 20300400 - 20000000 == 300400
        assert 60000340 - 300 == 60000040
        sp["defi"] = ("9 DM + ", "", 90000009, 9)
        assert 90000000 + 9 == 90000009
        sp["h_t1"] = "1 · Compare 45M et 54M au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("60M + 340", 60000340), ("25M + 5M", 30000000),
                    ("34M − 4M", 30000000), ("50 000 + 60", 50060),
                    ("70M − 20M", 50000000), ("10M + 90", 10000090),
                    ("20M + 300 000", 20300000), ("90M + 800", 90000800),
                    ("70M + 500", 70000500), ("1M + 230", 1000230),
                    ("40 000 + 60", 40060), ("9M + 10 000", 9010000)]
        sp["h_pb"] = [
            ("Décomposition", "20M + 300 000 + 400 : quel nombre ?",
             "20M + 300 000 + 400.", "nombre", 20300400),
            ("Comparaison", "25M ou 96M : le plus grand ?",
             "25M or 96M?", "nombre", 96000000),
            ("Grands nombres", "9 DM, 9 unités ?",
             "9 DM, 9 ones?", "nombre", 90000009),
            ("Monnaie", "3 billets de 10M et 2 de 1M ?",
             "3 notes of 10M and 2 of 1M.", "FCFA", 32000000),
            ("Deux étapes", "60M + 340, puis − 300 ?",
             "60M + 340, then − 300.", "feuillets", 60000040),
            ("Décomposition", "60 000 000 + 40 000 : quel nombre ?",
             "60 000 000 + 40 000.", "nombre", 60040000),
            ("Grands nombres", "7 DM, 5M, 2 milliers ?",
             "7 DM, 5 M, 2 Th?", "nombre", 75002000),
            ("Monnaie", "4 billets de 5M FCFA ?",
             "4 notes of 5M FCFA.", "FCFA", 20000000),
            ("Deux étapes", "50M + 400 000, puis − 60 000 ?",
             "50M + 400 000, then − 60 000.", "feuillets", 50340000),
            ("Comparaison", "45M ou 54M : le plus grand ?",
             "45M or 54M?", "nombre", 54000000),
        ]
        assert 3 * 10000000 + 2 * 1000000 == 32000000
        assert 50000000 + 400000 - 60000 == 50340000
        assert 54000000 > 45000000
        sp["f"] = [("Je compare par la tige de gauche.",
                    "I compare from the left rod."),
                   ("J'écris 90 000 009 en chiffres.",
                    "I write 90 000 009 in digits."),
                   ("J'ordonne des millions.",
                    "I order millions."),
                   ("Je décompose jusqu'aux DM.",
                    "I decompose up to tens of millions.")]
    elif S == 14:
        sp["tag"] = "Module 5 · Puissances de 10"
        sp["titre"] = ("Le point — ×10 et grands nombres",
                       "Review — ×10 and large numbers")
        sp["tiges"] = 8
        sp["ligne"] = ("Tout se vérifie : lire, décomposer, comparer, "
                       "×10.",
                       "Check everything: read, decompose, compare, "
                       "×10.")
        sp["b_mixte"] = [("9 DM, 9 unités = ", "", 90000009),
                         ("34 600 ÷ 100 = ", "", 346),
                         ("0,35 × 100 = ", "", 35),
                         ("20M + 300 000 = ", "", 20300000)]
        assert 90000000 + 9 == 90000009
        assert 34600 / 100 == 346 and proche(0.35 * 100, 35)
        assert 20000000 + 300000 == 20300000
        sp["mental"] = ["60M+340", "34 600÷100", "0,35×100", "9M+10 000",
                        "50 000+60", "70M−20M"]
        sp["ans_c"] = [60000340, 346, 35.0, 9010000, 50060, 50000000]
        sp["astuce"] = "lis de gauche à droite"
        sp["dictee"] = [("dix millions", "Ten million", 10000000),
                        ("neuf millions neuf", "Nine million nine",
                         9000009),
                        ("vingt-cinq millions", "Twenty-five million",
                         25000000),
                        ("soixante millions", "Sixty million",
                         60000000)]
        sp["p1"] = dict(chip="Problème 1 · Navires de feuillets",
                        q_en="Each ship carries 10 000 000 sheets. How "
                             "many in 3? in 5?",
                        q_fr="Chaque navire transporte 10 000 000 "
                             "feuillets. Combien dans 3 ? dans 5 ?",
                        boxes=(10000000, 3, 5, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("3 × 10 000 000 =", 30000000),
                            ("5 × 10 000 000 =", 50000000)]
        assert 3 * 10000000 == 30000000 and 5 * 10000000 == 50000000
        sp["aide234"] = [
            "Aide · Help : 34 670 370 = 30M + 4M + 670 370.",
            "Aide · Help : 25M < 96M : la tige de gauche.",
            "Aide · Help : 346 × 100, ÷ 10 = 3 460.",
        ]
        sp["problemes"] = [
            ("Décomposition", "34 670 370 = 30M + 4M + ?",
             "34 670 370 = 30M + 4M + ?.", "nombre", 670370),
            ("Comparaison", "25M ou 96M : le plus grand ?",
             "25M or 96M?", "nombre", 96000000),
            ("Deux étapes", "346 × 100, puis ÷ 10 ?",
             "346 × 100, then ÷ 10.", "crayons", 3460),
        ]
        assert 34670370 - 34000000 == 670370 and 96000000 > 25000000
        assert 346 * 100 / 10 == 3460
        sp["defi"] = ("60M + ", "", 60000040, 40)
        assert 60000000 + 40 == 60000040
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("60M + 340", 60000340), ("34 600 ÷ 100", 346),
                    ("0,35 × 100", 35), ("20M + 300 000", 20300000),
                    ("9M + 10 000", 9010000), ("70M − 20M", 50000000),
                    ("50 000 + 60", 50060), ("25 × 1000", 25000),
                    ("346 × 100", 34600), ("1M + 230", 1000230),
                    ("0,5 × 100", 50), ("40M − 4M", 36000000)]
        sp["h_pb"] = [
            ("Décomposition", "34 670 370 = 30M + 4M + ?",
             "34 670 370 = 30M + 4M + ?.", "nombre", 670370),
            ("Comparaison", "25M ou 96M : le plus grand ?",
             "25M or 96M?", "nombre", 96000000),
            ("Deux étapes", "346 × 100, puis ÷ 10 ?",
             "346 × 100, then ÷ 10.", "crayons", 3460),
            ("Grands nombres", "9 DM, 9 unités ?",
             "9 DM, 9 ones?", "nombre", 90000009),
            ("Décomposition", "60 000 000 + 40 000 : quel nombre ?",
             "60 000 000 + 40 000.", "nombre", 60040000),
            ("Puissances", "5,25 kg en g : × 1000 ?",
             "5.25 kg in g.", "g", 5250),
            ("Monnaie", "3 billets de 10M et 2 de 1M ?",
             "3 notes of 10M and 2 of 1M.", "FCFA", 32000000),
            ("Deux étapes", "60M + 340, puis − 300 ?",
             "60M + 340, then − 300.", "feuillets", 60000040),
            ("Manquant", "□ × 100 = 3 460. Quel est le facteur ?",
             "□ × 100 = 3 460. Find the factor.", "facteur", 34.6),
            ("Grands nombres", "7 DM, 5M, 2 milliers ?",
             "7 DM, 5 M, 2 Th?", "nombre", 75002000),
        ]
        assert 34600 / 100 == 346 and proche(5.25 * 1000, 5250)
        assert 60000340 - 300 == 60000040 and 70000000 + 5000000 \
            + 2000 == 75002000
        sp["f"] = None
        sp["f_tag"] = "Puissances et grands nombres · Powers and large numbers · 1 pt each"
        sp["eval"] = [("60M + 340", 60000340), ("0,5 × 100", 50),
                      ("0,35 × 100", 35), ("20M + 400", 20000400),
                      ("9M + 90", 9000090), ("70M − 20M", 50000000),
                      ("50 000 + 60", 50060), ("25 × 1000", 25000)]
    elif S == 15:
        sp["tag"] = "Module 6 · Fractions/ décimaux"
        sp["titre"] = ("Fractions, équivalences", "Fractions, equivalences")
        sp["tiges"] = 3
        sp["ligne"] = ("3/4 = 75/100 = 0,75 : même quantité, trois "
                       "écritures.",
                       "3/4 = 75/100 = 0.75: same amount, three ways.")
        sp["b_eq"] = [("3/4 = ", "0,75"), ("1/2 = ", "0,5"),
                      ("1/4 = ", "0,25"), ("2/4 = ", "0,5"),
                      ("1/5 = ", "0,2"), ("3/5 = ", "0,6")]
        assert proche(3 / 4, 0.75) and proche(1 / 2, 0.5)
        assert proche(1 / 4, 0.25) and proche(2 / 4, 0.5)
        assert proche(1 / 5, 0.2) and proche(3 / 5, 0.6)
        sp["mental"] = ["3/4 de 8", "1/2 de 18", "1/4 de 12", "3/4 de 12",
                        "1/5 de 20", "2/4 de 8"]
        sp["ans_c"] = [6, 9, 3, 9, 4, 4]
        sp["astuce"] = "÷ le bas, × le haut"
        sp["dictee"] = [("trois quarts", "Three quarters", 0.75),
                        ("un demi", "One half", 0.5),
                        ("zero virgule deux", "Zero point two", 0.2),
                        ("zero virgule six", "Zero point six", 0.6)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 1/4 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 1/4 L. Combien "
                             "dans 4 ? dans 8 ?",
                        boxes=(0.25, 4, 8, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert 4 * 0.25 == 1.0 and 8 * 0.25 == 2.0
        sp["aide234"] = [
            "Aide · Help : 1/2 = 0,5 = 50/100.",
            "Aide · Help : 1/4 de 12 · 12 ÷ 4 = 3.",
            "Aide · Help : 3/4 = 0,75 · trois quarts.",
        ]
        sp["problemes"] = [
            ("Équivalence", "1/2 L en décimal : combien ?",
             "1/2 L as a decimal.", "L", 0.5),
            ("Équivalence", "3/4 kg en décimal ?",
             "3/4 kg as a decimal.", "kg", 0.75),
            ("Fraction", "1/5 de 20 FCFA ?",
             "1/5 of 20 FCFA.", "FCFA", 4),
        ]
        assert proche(1 / 2, 0.5) and proche(3 / 4, 0.75)
        assert 20 // 5 == 4
        sp["defi"] = ("3/4 de ", "", 9, 12)
        assert 12 * 3 // 4 == 9
        sp["h_t1"] = "1 · Récite : 1/2 = 0,5 · 1/4 = 0,25 · 3/4 = 0,75."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/2 de 16", 8), ("1/4 de 12", 3), ("3/4 de 8", 6),
                    ("1/5 de 20", 4), ("3/5 de 15", 9), ("2/4 de 12", 6),
                    ("1/3 de 15", 5), ("2/3 de 15", 10), ("1/2 de 24", 12),
                    ("1/4 de 20", 5), ("3/4 de 20", 15), ("1/5 de 15", 3)]
        sp["h_pb"] = [
            ("Équivalence", "1/2 L en décimal : combien ?",
             "1/2 L as a decimal.", "L", 0.5),
            ("Équivalence", "3/4 kg en décimal ?",
             "3/4 kg as a decimal.", "kg", 0.75),
            ("Fraction", "1/5 de 20 FCFA ?",
             "1/5 of 20 FCFA.", "FCFA", 4),
            ("Fraction", "3/4 de 20 mangues ?",
             "3/4 of 20 mangoes.", "mangues", 15),
            ("Manquant", "1/2 = 0,5 = □/100 : quel numérateur ?",
             "1/2 = 0.5 = □/100.", "numérateur", 50),
            ("Fraction", "2/3 de 15 billes ?",
             "2/3 of 15 beads.", "billes", 10),
            ("Équivalence", "2/5 en décimal ?",
             "2/5 as a decimal.", "L", 0.4),
            ("Fraction", "1/3 de 18 crayons ?",
             "1/3 of 18 crayons.", "crayons", 6),
            ("Deux étapes", "1/4 de 20, puis + 5 ?",
             "1/4 of 20, then + 5.", "crayons", 10),
            ("Fraction", "3/5 de 25 FCFA ?",
             "3/5 of 25 FCFA.", "FCFA", 15),
        ]
        assert 20 // 2 == 10 and 20 * 3 // 4 == 15
        assert 15 * 2 // 3 == 10 and 18 // 3 == 6
        assert 20 // 4 + 5 == 10 and 25 * 3 // 5 == 15
        sp["f"] = [("Je connais 1/2, 1/4, 3/4 en décimal.",
                    "I know 1/2, 1/4, 3/4 as decimals."),
                   ("Je prends une fraction d'un nombre.",
                    "I take a fraction of a number."),
                   ("÷ le bas, × le haut.",
                    "Divide by the bottom, × by the top."),
                   ("Je vérifie au boulier (75 pour 3/4).",
                    "I check on the abacus (75 for 3/4).")]
    elif S == 16:
        sp["tag"] = "Module 6 · Fractions/ décimaux"
        sp["titre"] = ("Opérations fractions", "Fraction operations")
        sp["tiges"] = 3
        sp["ligne"] = ("Même dénominateur : j'ajoute les numérateurs. "
                       "3/8 + 2/8 = 5/8.",
                       "Same denominator: add the numerators. "
                       "3/8 + 2/8 = 5/8.")
        sp["b_frac"] = [("3/8 + 2/8 = ", "5/8"), ("1/5 + 2/5 = ", "3/5"),
                        ("2/7 + 3/7 = ", "5/7"), ("4/9 + 2/9 = ", "6/9"),
                        ("1/6 + 4/6 = ", "5/6"), ("3/10 + 4/10 = ",
                                                  "7/10")]
        for lead, ans_s in sp["b_frac"]:
            a, b = lead.replace(" = ", "").split("+")
            n1, d1 = a.strip().split("/")
            n2, d2 = b.strip().split("/")
            assert d1 == d2 and int(n1) + int(n2) == int(ans_s.split("/")[0]), \
                lead
        sp["mental"] = ["3/4 de 8", "1/2 de 18", "3/4 de 12", "1/5 de 20",
                        "1/2 de 8", "2/3 de 15"]
        sp["ans_c"] = [6, 9, 9, 4, 4, 10]
        sp["astuce"] = "le bas ne change pas"
        sp["dictee"] = [("trois quarts", "Three quarters", 0.75),
                        ("un demi", "One half", 0.5),
                        ("un quart", "One quarter", 0.25),
                        ("zero virgule sept", "Zero point seven", 0.7)]
        sp["p1"] = dict(chip="Problème 1 · Mangues en paniers",
                        q_en="12 mangoes in 4 equal baskets. How many "
                             "is 1/4? 3/4?",
                        q_fr="12 mangues en 4 paniers égaux. Combien "
                             "font 1/4 ? 3/4 ?",
                        beads=(9, 3), beads_label="mangues · mangoes",
                        unite="mangues")
        sp["p1"]["rows"] = [("1/4 de 12 =", 3), ("3/4 de 12 =", 9)]
        assert 12 // 4 == 3 and 12 * 3 // 4 == 9
        sp["aide234"] = [
            "Aide · Help : 3/8 + 2/8 · 5 huitièmes.",
            "Aide · Help : 1/4 de 12 = 3 · ÷ 4.",
            "Aide · Help : 3/4 de 12 · ÷ 4, × 3.",
        ]
        sp["problemes"] = [
            ("Fraction", "1/4 de 12 mangues ?",
             "1/4 of 12 mangoes.", "mangues", 3),
            ("Fraction", "3/4 de 12 mangues ?",
             "3/4 of 12 mangoes.", "mangues", 9),
            ("Fraction", "2/3 de 15 billes ?",
             "2/3 of 15 beads.", "billes", 10),
        ]
        assert 12 // 4 == 3 and 12 * 3 // 4 == 9 and 15 * 2 // 3 == 10
        sp["defi"] = ("1/4 de ", "", 3, 12)
        assert 12 // 4 == 3
        sp["h_t1"] = "1 · Dessine 3/8 + 2/8 en barres."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/4 de 12", 3), ("3/4 de 12", 9), ("1/2 de 16", 8),
                    ("2/3 de 15", 10), ("1/5 de 20", 4), ("3/4 de 20", 15),
                    ("1/3 de 15", 5), ("2/4 de 12", 6), ("1/2 de 24", 12),
                    ("1/4 de 20", 5), ("2/5 de 20", 8), ("3/5 de 15", 9)]
        sp["h_pb"] = [
            ("Fraction", "1/4 de 12 mangues ?",
             "1/4 of 12 mangoes.", "mangues", 3),
            ("Fraction", "3/4 de 20 crayons ?",
             "3/4 of 20 crayons.", "crayons", 15),
            ("Fraction", "2/3 de 15 billes ?",
             "2/3 of 15 beads.", "billes", 10),
            ("Fraction", "1/5 de 20 FCFA ?",
             "1/5 of 20 FCFA.", "FCFA", 4),
            ("Addition", "3/8 + 2/8 : combien de huitièmes ?",
             "3/8 + 2/8: how many eighths?", "huitièmes", 5),
            ("Addition", "1/5 + 2/5 : combien de cinquièmes ?",
             "1/5 + 2/5: how many fifths?", "cinquièmes", 3),
            ("Fraction", "1/2 de 24 feuillets ?",
             "1/2 of 24 sheets.", "feuillets", 12),
            ("Deux étapes", "1/4 de 20, puis + 5 ?",
             "1/4 of 20, then + 5.", "crayons", 10),
            ("Fraction", "3/5 de 25 cartes ?",
             "3/5 of 25 cards.", "cartes", 15),
            ("Manquant", "□ ÷ 4 = 3 : quel nombre ?",
             "□ ÷ 4 = 3: find the number.", "nombre", 12),
        ]
        assert 20 * 3 // 4 == 15 and 15 * 2 // 3 == 10
        assert 20 // 5 == 4 and 24 // 2 == 12
        assert 20 // 4 + 5 == 10 and 25 * 3 // 5 == 15
        assert 3 * 4 == 12
        sp["f"] = [("J'ajoute les numérateurs.",
                    "I add the numerators."),
                   ("Le dénominateur ne change pas.",
                    "The denominator stays."),
                   ("Je dessine des barres de fractions.",
                    "I draw fraction bars."),
                   ("Je prends une fraction d'un nombre.",
                    "I take a fraction of a number.")]
    elif S == 17:
        sp["tag"] = "Module 6 · Fractions/ décimaux"
        sp["titre"] = ("Le point — les fractions",
                       "Review — fractions")
        sp["tiges"] = 3
        sp["ligne"] = ("Équivalences, partages : tout se vérifie.",
                       "Equivalences, shares: check everything.")
        sp["b_mixte"] = [("3/4 de 12 = ", "", 9),
                         ("1/5 de 20 = ", "", 4),
                         ("3/8 + 2/8 = ", "", 5),
                         ("1/2 de 16 = ", "", 8)]
        assert 12 * 3 // 4 == 9 and 20 // 5 == 4
        assert 3 + 2 == 5 and 16 // 2 == 8
        sp["mental"] = ["3/4 de 12", "1/5 de 20", "1/2 de 16", "3/8+2/8",
                        "2/3 de 15", "1/4 de 20"]
        sp["ans_c"] = [9, 4, 8, 5, 10, 5]
        sp["astuce"] = "÷ le bas, × le haut"
        sp["dictee"] = [("trois quarts", "Three quarters", 0.75),
                        ("un demi", "One half", 0.5),
                        ("zero virgule deux", "Zero point two", 0.2),
                        ("un quart", "One quarter", 0.25)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0.25 L (= 1/4 L). How "
                             "much in 4? in 8?",
                        q_fr="Chaque verre contient 0,25 L (= 1/4 L). "
                             "Combien dans 4 ? dans 8 ?",
                        boxes=(0.25, 4, 8, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert 4 * 0.25 == 1.0 and 8 * 0.25 == 2.0
        sp["aide234"] = [
            "Aide · Help : 3/4 de 16 · ÷ 4, × 3 = 12.",
            "Aide · Help : 2/4 = 1/2 = 0,5.",
            "Aide · Help : 1/2 de 20 = 10, − 4 = 6.",
        ]
        sp["problemes"] = [
            ("Fraction", "3/4 de 16 perles ?",
             "3/4 of 16 beads.", "perles", 12),
            ("Équivalence", "2/4 en décimal ?",
             "2/4 as a decimal.", "L", 0.5),
            ("Deux étapes", "1/2 de 20, puis − 4 ?",
             "1/2 of 20, then − 4.", "perles", 6),
        ]
        assert 16 * 3 // 4 == 12 and proche(2 / 4, 0.5)
        assert 20 // 2 - 4 == 6
        sp["defi"] = ("2/3 de ", "", 10, 15)
        assert 15 * 2 // 3 == 10
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3/4 de 12", 9), ("1/5 de 20", 4), ("1/2 de 16", 8),
                    ("2/3 de 15", 10), ("1/4 de 12", 3), ("3/4 de 20", 15),
                    ("1/3 de 15", 5), ("2/4 de 12", 6), ("1/2 de 24", 12),
                    ("3/5 de 15", 9), ("1/4 de 20", 5), ("2/5 de 20", 8)]
        sp["h_pb"] = [
            ("Fraction", "3/4 de 16 perles ?",
             "3/4 of 16 beads.", "perles", 12),
            ("Équivalence", "2/4 en décimal ?",
             "2/4 as a decimal.", "L", 0.5),
            ("Deux étapes", "1/2 de 20, puis − 4 ?",
             "1/2 of 20, then − 4.", "perles", 6),
            ("Fraction", "1/4 de 12 mangues ?",
             "1/4 of 12 mangoes.", "mangues", 3),
            ("Addition", "3/8 + 2/8 : combien de huitièmes ?",
             "3/8 + 2/8: how many eighths?", "huitièmes", 5),
            ("Fraction", "3/4 de 20 crayons ?",
             "3/4 of 20 crayons.", "crayons", 15),
            ("Équivalence", "1/2 L en décimal : combien ?",
             "1/2 L as a decimal.", "L", 0.5),
            ("Fraction", "2/3 de 15 billes ?",
             "2/3 of 15 beads.", "billes", 10),
            ("Deux étapes", "1/4 de 20, puis + 5 ?",
             "1/4 of 20, then + 5.", "crayons", 10),
            ("Fraction", "1/5 de 25 FCFA ?",
             "1/5 of 25 FCFA.", "FCFA", 5),
        ]
        assert 16 * 3 // 4 == 12 and 20 // 2 - 4 == 6
        assert 20 * 3 // 4 == 15 and 15 * 2 // 3 == 10
        assert 20 // 4 + 5 == 10 and 25 // 5 == 5
        sp["f"] = None
        sp["f_tag"] = "Fractions · Fractions · 1 pt each"
        sp["eval"] = [("1/4 de 12", 3), ("3/4 de 12", 9),
                      ("1/2 de 16", 8), ("1/5 de 20", 4),
                      ("2/3 de 15", 10), ("1/3 de 15", 5),
                      ("3/4 de 20", 15), ("1/2 de 24", 12)]
    # --- vérifications transversales : calc5 sur tous les labels purs
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        assert proche(calc5(lbl), v), lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert proche(calc5(m), v), m
    for lbl, v in sp.get("eval", []):
        assert proche(calc5(lbl), v), lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0
    return sp


SEANCES = {S: make_spec(S) for S in (12, 13, 14, 15, 16, 17)}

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
A_DATA = {
    12: ("Each zero is one rod jump; the comma jumps the other way.",
         "Chaque zéro = un bond de tige ; la virgule saute en sens "
         "inverse.",
         [("Puissances de 10 · Powers of 10",
           "346 × 100 = 34 600 : deux bonds"),
          ("÷ 100 · Dividing by 100",
           "34 600 ÷ 100 = 346 : retour")],
         5, 34600, "346 × 100 = 34 600 : chaque perle monte 2 tiges",
         "346 × 100 = 34 600: every bead jumps 2 rods"),
    13: ("The left rod decides — compare millions rod by rod.",
         "La tige de gauche décide — compare tige par tige.",
         [("Comparer · Compare", "34 670 370 > 34 607 370"),
          ("Ordonner · Order", "9M < 25M < 96M")],
         8, 34670370, "34 670 370 > 34 607 370 : la tige de gauche",
         "34 670 370 > 34 607 370: the left rod decides"),
    14: ("Quick recall before the check-up: read, compare, ×10!",
         "Rappel rapide avant le bilan : lire, comparer, ×10 !",
         [("Grands nombres · Large numbers",
           "9 DM + 9 unités = 90 000 009"),
          ("Puissances · Powers", "0,35 × 100 = 35")],
         8, 34670370, "34 670 370 : le point — tout se vérifie",
         "34 670 370: the check-up — check everything"),
    15: ("3/4 = 75/100 = 0.75 — same amount, three ways.",
         "3/4 = 75/100 = 0,75 — même quantité, trois écritures.",
         [("Équivalences · Equivalences", "1/2 = 0,5 = 50/100"),
          ("Les quarts · Quarters", "1/4 = 0,25 · 3/4 = 0,75")],
         3, 75, "3/4 × 100 = 75 : montre 75 sur le boulier",
         "3/4 × 100 = 75: show 75 on the abacus"),
    16: ("Same denominator: add the numerators — 3/8 + 2/8 = 5/8.",
         "Même dénominateur : j'ajoute les numérateurs — "
         "3/8 + 2/8 = 5/8.",
         [("Même dénominateur · Same denominator",
           "3/8 + 2/8 = 5/8"),
          ("Fraction d'un nombre · Fraction of a number",
           "1/4 de 12 = 12 ÷ 4 = 3")],
         3, 5, "3/8 + 2/8 = 5/8 : 5 huitièmes",
         "3/8 + 2/8 = 5/8: five eighths"),
    17: ("Quick recall before the check-up: fractions!",
         "Rappel rapide avant le bilan : les fractions !",
         [("Équivalences · Equivalences", "3/4 = 0,75"),
          ("Partages · Shares", "3/4 de 12 = 9")],
         3, 8, "1/2 de 16 = 8 : le point des fractions",
         "1/2 of 16 = 8: the fraction check-up"),
}


def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    con_en, con_fr, cartes, sb_t, sb_n, cap_fr, cap_en = A_DATA[S]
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
    sw, sh = 42 * mm if sb_t >= 8 else 30 * mm, 13 * mm
    dessiner_soroban(c, x0, y - sh, sw, sh, sb_t, nombre=sb_n)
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
    if S == 12:
        y = consigne(c, x0, y,
                     "Complete each one. Count the zeros!",
                     "Complète chaque ligne. Compte les zéros !",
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
    elif S in (13, 14, 17):
        y = consigne(c, x0, y,
                     "Complete each one. Write the missing number.",
                     "Complète chaque ligne. Écris le nombre manquant.",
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
    elif S == 15:
        y = consigne(c, x0, y,
                     "Write each fraction as a decimal.",
                     "Écris chaque fraction en décimal.", largeur,
                     taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        for i, (lead, ans_s) in enumerate(sp["b_eq"]):
            cx = x0 + (i % 3) * col3
            yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 12, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, bx, yy - 1.9 * mm, 8 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 4 * mm, yy + 0.6 * mm, ans_s, 10.5)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 16:
        y = consigne(c, x0, y,
                     "Same denominator: add the numerators.",
                     "Même dénominateur : j'ajoute les numérateurs.",
                     largeur, taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        for i, (lead, ans_s) in enumerate(sp["b_frac"]):
            cx = x0 + (i % 3) * col3
            yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 12, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, bx, yy - 1.9 * mm, 8 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 4 * mm, yy + 0.6 * mm, ans_s, 10.5)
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
                assert proche(calc5(_lbl), _v), _lbl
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
        bl = p1.get("beads_label", "perles · beads")
        text(c, x1, y - 6.6 * mm, f"{filled} + {empty} {bl}",
             "Nunito", 9, MUTED, align="r")
        y = y - 10.4 * mm
        rows = p1["rows"]
        for _lbl, _v in rows:
            assert proche(calc5(_lbl), _v), _lbl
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
    for S in (12, 13, 14, 15, 16, 17):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
