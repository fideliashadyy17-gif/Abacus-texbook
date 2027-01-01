#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — Module M11 (S30–35 : la révision — ×/÷ décimaux, opérations
mixtes, algèbre et données, bilan 1 en S33, dictée finale, bilan
final en S35). Niveau 10 (G9) — EN : IB MYP 4. Soroban 8 tiges.
Évaluations /8 en S33 et S35. Pas de nouvelle technique : tout
l'année est révisée au boulier (produits partiels, warizan, décimaux
par dessins, équations, pourcentages).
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
    '5M − 2M', '2 × (5 + 3)', '50 % de 8 000'. Retourne int ou float."""
    s = lbl.replace("=", " ")
    m = re.match(r"(\d+)\s*%\s*de\s*(.+)$", s)
    if m:
        base = calc(m.group(2))
        assert isinstance(base, int), lbl
        return base * int(m.group(1)) // 100
    ok = all(ch in "0123456789 ,+−×÷().MD-" for ch in s)
    assert ok, lbl
    s = s.replace("×", "*").replace("÷", "/").replace("−", "-")
    s = s.replace(",", ".").replace(" ", "")
    s = re.sub(r"(\d+)DM", r"(\1*10000000)", s)
    s = re.sub(r"(\d+)M", r"(\1*1000000)", s)
    return eval(s)


def proche(a, b):
    return abs(a - b) < 1e-9


def vcalc(lbl):
    """calc() + équations « n × 5 = 45 » + pourcentages « 50 % de … »."""
    m = re.match(r"(\d+)\s*%\s*de\s*(.+)$", lbl)
    if m:
        base = calc(m.group(2))
        assert isinstance(base, int), lbl
        return base * int(m.group(1)) // 100
    m = re.match(r"n\s*([+−×÷])\s*(\d+)\s*=\s*(\d+)"
                 r"(?:\s*:\s*n\s*=?)?$", lbl)
    if m:
        op, a, r = m.group(1), int(m.group(2)), int(m.group(3))
        return {"×": r // a, "+": r - a, "−": r + a, "÷": r * a}[op]
    return calc(lbl)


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
    if S == 30:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — ×/÷ décimaux",
                       "Review — decimal ×/÷")
        sp["tiges"] = 8
        sp["ligne"] = ("Produits partiels puis la virgule ; warizan "
                       "pour diviser.",
                       "Partial products then the comma; warizan to "
                       "divide.")
        sp["exp"] = "2,5 × 3 = 7,5 · 7,5 ÷ 3 = 2,5"
        assert proche(2.5 * 3, 7.5) and proche(7.5 / 3, 2.5)
        sp["exp_sous"] = "25 × 3 = 75, then the comma · 75 ÷ 3 = 25"
        sp["exp_sor"] = 75
        sp["b_mixte"] = [("2,5 × 3 =", "", 7.5),
                         ("7,5 ÷ 3 =", "", 2.5),
                         ("0,25 × 12 =", "", 3.0),
                         ("1,25 × 4 =", "", 5.0)]
        assert proche(2.5 * 3, 7.5) and proche(7.5 / 3, 2.5)
        assert proche(0.25 * 12, 3.0) and proche(1.25 * 4, 5.0)
        sp["mental"] = ["2,5×3", "7,5÷3", "0,25×12", "1,25×4",
                        "0,5×8", "2,5×100"]
        sp["ans_c"] = [7.5, 2.5, 3.0, 5.0, 4.0, 250]
        sp["astuce"] = "75 ÷ 3, puis la virgule"
        sp["dictee"] = [("deux virgule cinq", "Two point five", 2.5),
                        ("trois millions", "Three million", 3000000),
                        ("sept cent cinquante", "Seven hundred fifty",
                         750),
                        ("douze mille cinq cents", "Twelve thousand "
                         "five hundred", 12500)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0,25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien "
                             "dans 4 ? dans 8 ?",
                        packs=[0.25] * 4,
                        cap_fig="4 verres de 0,25 L · 4 glasses of "
                                "0.25 L",
                        unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert proche(4 * 0.25, 1.0) and proche(8 * 0.25, 2.0)
        sp["aide234"] = [
            "Aide · Help : 25 × 3 = 75, puis la virgule.",
            "Aide · Help : 75 ÷ 3 = 25, donc 7,5 ÷ 3 = 2,5.",
            "Aide · Help : 0,25 × 12 = 3, puis + 0,5.",
        ]
        sp["problemes"] = [
            ("Virgule", "2,5 × 3 : total ?",
             "2.5 × 3.", "L", 7.5),
            ("Division", "7,5 L en 3 parts : par part ?",
             "7.5 L into 3 shares.", "L", 2.5),
            ("Deux étapes", "0,25 × 12, puis + 0,5 ?",
             "0.25 × 12, then + 0.5.", "L", 3.5),
        ]
        assert proche(2.5 * 3, 7.5) and proche(7.5 / 3, 2.5)
        assert proche(0.25 * 12 + 0.5, 3.5)
        sp["defi"] = ("2,5 × ", "", 7.5, 3)
        assert proche(2.5 * 3, 7.5)
        sp["h_t1"] = "1 · Refais 2,5 × 3 au boulier et aux dessins."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,5 × 3", 7.5), ("7,5 ÷ 3", 2.5),
                    ("0,25 × 12", 3.0), ("1,25 × 4", 5.0),
                    ("0,5 × 8", 4.0), ("2,5 × 100", 250),
                    ("0,45 × 10", 4.5), ("3,75 × 2", 7.5),
                    ("0,125 × 8", 1.0), ("1 − 0,25", 0.75),
                    ("0,35 + 0,65", 1.0), ("7,5 ÷ 3 + 0,25", 2.75)]
        sp["h_pb"] = [
            ("Virgule", "2,5 × 3 : total ?",
             "2.5 × 3.", "L", 7.5),
            ("Division", "7,5 L en 3 parts : par part ?",
             "7.5 L into 3 shares.", "L", 2.5),
            ("Deux étapes", "0,25 × 12, puis + 0,5 ?",
             "0.25 × 12, then + 0.5.", "L", 3.5),
            ("Virgule", "0,45 × 10 : total ?",
             "0.45 × 10.", "L", 4.5),
            ("Décimaux", "3,75 × 2 : total ?",
             "3.75 × 2.", "L", 7.5),
            ("Division", "1,5 ÷ 3 : combien ?",
             "1.5 ÷ 3.", "L", 0.5),
            ("Manquant", "2,5 × □ = 7,5. Le facteur ?",
             "2.5 × □ = 7.5.", "facteur", 3),
            ("Décimaux", "0,125 × 8 : total ?",
             "0.125 × 8.", "L", 1.0),
            ("Complément", "0,25 + 0,75 : plein ?",
             "0.25 + 0.75.", "L", 1.0),
            ("Deux étapes", "0,5 × 8, puis − 1 ?",
             "0.5 × 8, then − 1.", "L", 3.0),
        ]
        assert proche(0.45 * 10, 4.5) and proche(3.75 * 2, 7.5)
        assert proche(1.5 / 3, 0.5) and proche(0.125 * 8, 1.0)
        assert proche(0.5 * 8 - 1, 3.0)
        sp["f"] = [("Je multiplie en produits partiels.",
                    "I multiply in partial products."),
                   ("Puis je pose la virgule.",
                    "Then I set the comma."),
                   ("Je divise avec la table du diviseur.",
                    "I divide with the divisor's table."),
                   ("Je vérifie par dessins.",
                    "I check by drawings.")]
    elif S == 31:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — opérations mixtes",
                       "Review — mixed operations")
        sp["tiges"] = 8
        sp["ligne"] = ("Priorités : × et ÷ d'abord, puis + et − — "
                       "une étape à la fois.",
                       "Order: × and ÷ first, then + and − — one step "
                       "at a time.")
        sp["exp"] = "(15 000 ÷ 3) × 5 = 25 000"
        assert 15000 / 3 * 5 == 25000
        sp["exp_sous"] = "divide first, then multiply"
        sp["exp_sor"] = 25000
        sp["b_mixte"] = [("45 × 24 − 300 =", "", 780),
                         ("(15 000 ÷ 3) × 5 =", "", 25000),
                         ("96 000 ÷ 8 − 800 =", "", 11200),
                         ("12 × 4 + 800 =", "", 848)]
        assert 45 * 24 - 300 == 780 and 15000 / 3 * 5 == 25000
        assert 96000 / 8 - 800 == 11200 and 12 * 4 + 800 == 848
        sp["mental"] = ["45×24", "15 000÷3", "96 000÷8", "12×4",
                        "875÷25", "346×27"]
        sp["ans_c"] = [1080, 5000, 12000, 48, 35, 9342]
        sp["astuce"] = "× et ÷ d'abord"
        sp["dictee"] = [("vingt-cinq mille", "Twenty-five thousand",
                         25000),
                        ("onze mille deux cents", "Eleven thousand two "
                         "hundred", 11200),
                        ("quatre-vingt mille", "Eighty thousand",
                         80000),
                        ("cinq cents", "Five hundred", 500)]
        sp["p1"] = dict(chip="Problème 1 · Livres",
                        q_en="3 books cost 15 000 FCFA. One book? And "
                             "5 books?",
                        q_fr="3 livres coûtent 15 000 FCFA. Un livre ? "
                             "Et 5 livres ?",
                        packs=[15000] * 3,
                        cap_fig="3 livres pour 15 000 FCFA · 3 books "
                                "for 15 000",
                        unite="FCFA")
        sp["p1"]["rows"] = [("15 000 ÷ 3 =", 5000),
                            ("5000 × 5 =", 25000)]
        assert 15000 / 3 == 5000 and 5000 * 5 == 25000
        sp["aide234"] = [
            "Aide · Help : 15 000 ÷ 3 = 5 000, puis × 5.",
            "Aide · Help : 45 × 24 = 1 080, − 300.",
            "Aide · Help : 96 000 ÷ 8 = 12 000, − 800.",
        ]
        sp["problemes"] = [
            ("Mixtes", "45 cartons de 24, puis − 300 ?",
             "45 packs of 24, then − 300.", "crayons", 780),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Trois étapes", "96 000 ÷ 8, − 800, puis ÷ 4 ?",
             "96 000 ÷ 8, − 800, then ÷ 4.", "feuillets", 2800),
        ]
        assert 45 * 24 - 300 == 780 and 15000 / 3 * 5 == 25000
        assert (96000 / 8 - 800) / 4 == 2800
        sp["defi"] = ("(15 000 ÷ 3) × ", "", 25000, 5)
        assert 15000 / 3 * 5 == 25000
        sp["h_t1"] = "1 · Refais (15 000 ÷ 3) × 5 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 × 24 − 300", 780), ("(15 000 ÷ 3) × 5", 25000),
                    ("96 000 ÷ 8 − 800", 11200), ("12 × 4 + 800", 848),
                    ("875 ÷ 25 × 2", 70), ("346 × 27 − 42", 9300),
                    ("25 × 400 − 1000", 9000), ("1080 ÷ 3 + 120", 480),
                    ("45 × 24 ÷ 8", 135), ("2 × (5 + 3) − 6", 10),
                    ("60 ÷ 4 + 25", 40), ("0,5 × 8 + 0,25", 4.25)]
        sp["h_pb"] = [
            ("Mixtes", "45 cartons de 24, puis − 300 ?",
             "45 packs of 24, then − 300.", "crayons", 780),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Trois étapes", "96 000 ÷ 8, − 800, puis ÷ 4 ?",
             "96 000 ÷ 8, − 800, then ÷ 4.", "feuillets", 2800),
            ("Mixtes", "12 × 4, + 800, puis − 48 ?",
             "12 × 4, + 800, then − 48.", "perles", 800),
            ("Deux étapes", "875 ÷ 25, puis × 2 ?",
             "875 ÷ 25, then × 2.", "FCFA", 70),
            ("Mixtes", "346 × 27 − 42 : reste ?",
             "346 × 27 − 42.", "cartes", 9300),
            ("Deux étapes", "1080 ÷ 3, + 120, puis × 2 ?",
             "1080 ÷ 3, + 120, then × 2.", "cartes", 960),
            ("Mixtes", "25 × 400 − 1000 : reste ?",
             "25 × 400 − 1000.", "FCFA", 9000),
            ("Décimaux", "0,5 × 8 + 0,25 : total ?",
             "0.5 × 8 + 0.25.", "L", 4.25),
            ("Manquant", "□ × 24 = 1 080. Le facteur ?",
             "□ × 24 = 1 080.", "facteur", 45),
        ]
        assert 12 * 4 + 800 - 48 == 800 and 875 / 25 * 2 == 70
        assert 346 * 27 - 42 == 9300
        assert (1080 / 3 + 120) * 2 == 960
        assert 25 * 400 - 1000 == 9000 and proche(0.5 * 8 + 0.25, 4.25)
        sp["f"] = [("Je respecte les priorités.",
                    "I follow the order of operations."),
                   ("Je pose chaque étape au boulier.",
                    "I set each step on the abacus."),
                   ("Je vérifie par une opération contraire.",
                    "I check with the inverse operation."),
                   ("Je réponds avec l'unité.",
                    "I answer with the unit.")]
    elif S == 32:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — algèbre et données",
                       "Review — algebra, data")
        sp["tiges"] = 8
        sp["ligne"] = ("Une lettre cache un nombre ; 50 %, c'est la "
                       "moitié.",
                       "A letter hides a number; 50% is one half.")
        sp["exp"] = "n × 5 = 45 : n = 9 · 50 % de 8 000 = 4 000"
        assert 45 / 5 == 9 and 8000 // 2 == 4000
        sp["exp_sous"] = "hidden numbers and percentages"
        sp["exp_sor"] = 4000
        sp["b_mixte"] = [("n × 6 = 54 : n =", "", 9),
                         ("50 % de 8 000 =", "", 4000),
                         ("n − 25 = 50 : n =", "", 75),
                         ("10 % de 5 000 =", "", 500)]
        assert 54 / 6 == 9 and 8000 // 2 == 4000
        assert 50 + 25 == 75 and 5000 // 10 == 500
        sp["mental"] = ["n×6=54", "50% de 8 000", "n−25=50",
                        "10% de 5 000", "n÷4=8", "25% de 8 000"]
        sp["ans_c"] = [9, 4000, 75, 500, 32, 2000]
        sp["astuce"] = "n = le nombre caché"
        sp["dictee"] = [("neuf", "Nine", 9),
                        ("quatre mille", "Four thousand", 4000),
                        ("cinq cents", "Five hundred", 500),
                        ("trois millions", "Three million", 3000000)]
        sp["p1"] = dict(chip="Problème 1 · Ventes de la semaine",
                        q_en="Sales: Mon 2 000, Tue 3 000, Wed 1 000. "
                             "Total? Half of it?",
                        q_fr="Ventes : lun 2 000, mar 3 000, mer "
                             "1 000. Total ? La moitié ?",
                        packs=[2000, 3000, 1000],
                        cap_fig="Ventes : 2 000 + 3 000 + 1 000 FCFA "
                                "· Sales",
                        unite="FCFA")
        sp["p1"]["rows"] = [("2 000 + 3 000 + 1 000 =", 6000),
                            ("50 % de 6 000 =", 3000)]
        assert 2000 + 3000 + 1000 == 6000 and 6000 // 2 == 3000
        sp["aide234"] = [
            "Aide · Help : n × 5 = 45, donc n = 45 ÷ 5 = 9.",
            "Aide · Help : 50 % = ÷ 2 · 25 % = ÷ 4.",
            "Aide · Help : 10 % de 5 000 = 500.",
        ]
        sp["problemes"] = [
            ("Équation", "n × 5 = 45 : nombre caché ?",
             "n × 5 = 45.", "nombre", 9),
            ("Pourcentage", "50 % de 6 000 FCFA ?",
             "50% of 6 000 FCFA.", "FCFA", 3000),
            ("Équation", "n + 12 = 20 : nombre caché ?",
             "n + 12 = 20.", "nombre", 8),
        ]
        assert 45 / 5 == 9 and 6000 // 2 == 3000 and 20 - 12 == 8
        sp["defi"] = ("n × ", "", 9, 5)
        assert 45 / 5 == 9
        sp["h_t1"] = "1 · Cache un nombre : fais-le deviner."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("n × 5 = 45", 9), ("n + 12 = 20", 8),
                    ("n − 6 = 14", 20), ("n ÷ 4 = 8", 32),
                    ("50 % de 8 000", 4000), ("25 % de 8 000", 2000),
                    ("10 % de 12 000", 1200), ("50 % de 2 500", 1250),
                    ("n × 6 = 54", 9), ("n + 25 = 50", 25),
                    ("2×5 000+3×1 000", 13000),
                    ("10 000−4×2 500", 0)]
        sp["h_pb"] = [
            ("Équation", "n × 5 = 45 : nombre caché ?",
             "n × 5 = 45.", "nombre", 9),
            ("Pourcentage", "50 % de 6 000 FCFA ?",
             "50% of 6 000 FCFA.", "FCFA", 3000),
            ("Équation", "n + 12 = 20 : nombre caché ?",
             "n + 12 = 20.", "nombre", 8),
            ("Pourcentage", "25 % de 8 000 FCFA ?",
             "25% of 8 000 FCFA.", "FCFA", 2000),
            ("Équation", "n − 6 = 14 : nombre caché ?",
             "n − 6 = 14.", "nombre", 20),
            ("Données", "2 000 + 3 000 + 1 000 : total ?",
             "2 000 + 3 000 + 1 000.", "FCFA", 6000),
            ("Pourcentage", "10 % de 12 000 FCFA ?",
             "10% of 12 000 FCFA.", "FCFA", 1200),
            ("Équation", "n ÷ 4 = 8 : nombre caché ?",
             "n ÷ 4 = 8.", "nombre", 32),
            ("Monnaie", "2 sacs de 5 000 + 3 bouteilles de 1 000 ?",
             "2 bags of 5 000 + 3 bottles of 1 000.", "FCFA", 13000),
            ("Pourcentage", "50 % de 10 000 FCFA ?",
             "50% of 10 000 FCFA.", "FCFA", 5000),
        ]
        assert 14 + 6 == 20 and 6000 // 2 == 3000
        assert 12000 // 10 == 1200 and 32 * 4 == 128
        assert 2 * 5000 + 3 * 1000 == 13000 and 10000 // 2 == 5000
        sp["f"] = [("Je remplace n par sa valeur.",
                    "I replace n by its value."),
                   ("50 % = ÷ 2, 25 % = ÷ 4, 10 % = ÷ 10.",
                    "50% = ÷ 2, 25% = ÷ 4, 10% = ÷ 10."),
                   ("Je lis les données avant de calculer.",
                    "I read the data before computing."),
                   ("Je vérifie en remplaçant n.",
                    "I check by substituting n.")]
    elif S == 33:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Le bilan 1", "Check-up 1")
        sp["tiges"] = 8
        sp["ligne"] = ("Décimaux, étapes, équations : relis, pose, "
                       "vérifie.",
                       "Decimals, steps, equations: read, pose, check.")
        sp["exp"] = "45 × 24 − 300 = 780"
        assert 45 * 24 - 300 == 780
        sp["exp_sous"] = "×, then −: two steps"
        sp["exp_sor"] = 780
        sp["b_mixte"] = [("n × 5 = 45 : n =", "", 9),
                         ("45 × 24 − 300 =", "", 780),
                         ("0,25 × 12 + 0,5 =", "", 3.5),
                         ("50 % de 8 000 =", "", 4000)]
        assert 45 / 5 == 9 and 45 * 24 - 300 == 780
        assert proche(0.25 * 12 + 0.5, 3.5) and 8000 // 2 == 4000
        sp["mental"] = ["45×24", "n×5=45", "0,25×12", "15 000÷3",
                        "50% de 8 000", "1080−300"]
        sp["ans_c"] = [1080, 9, 3.0, 5000, 4000, 780]
        sp["astuce"] = "relis, pose, vérifie"
        sp["dictee"] = [("mille quatre-vingts", "One thousand "
                         "eighty", 1080),
                        ("trois virgule cinq", "Three point five", 3.5),
                        ("quatre-vingt mille", "Eighty thousand",
                         80000),
                        ("cinq cents", "Five hundred", 500)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="8 packs of 45 pencils, then − 300 given "
                             "away. How many left?",
                        q_fr="8 paquets de 45 crayons, puis − 300 "
                             "donnés. Combien restent ?",
                        packs=[45] * 8,
                        cap_fig="8 paquets de 45 crayons · 8 packs of "
                                "45",
                        unite="crayons")
        sp["p1"]["rows"] = [("8 × 45 =", 360), ("360 − 300 =", 60)]
        assert 8 * 45 == 360 and 360 - 300 == 60
        sp["aide234"] = [
            "Aide · Help : 45 × 24 = 1 080, − 300 = 780.",
            "Aide · Help : n × 5 = 45, donc n = 9.",
            "Aide · Help : 0,25 × 12 = 3, puis + 0,5.",
        ]
        sp["problemes"] = [
            ("Mixtes", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "crayons", 780),
            ("Équation", "n ÷ 4 = 8 : nombre caché ?",
             "n ÷ 4 = 8.", "nombre", 32),
            ("Décimaux", "0,25 × 12, puis + 0,5 ?",
             "0.25 × 12, then + 0.5.", "L", 3.5),
        ]
        assert 45 * 24 - 300 == 780 and 32 * 4 == 128
        assert proche(0.25 * 12 + 0.5, 3.5)
        sp["defi"] = ("45 × 24 − ", "", 780, 300)
        assert 45 * 24 - 300 == 780
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 × 24 − 300", 780), ("n × 5 = 45", 9),
                    ("0,25 × 12 + 0,5", 3.5), ("50 % de 8 000", 4000),
                    ("15 000 ÷ 3 × 5", 25000), ("1 − 0,125", 0.875),
                    ("96 000 ÷ 8 − 800", 11200), ("n ÷ 4 = 8", 32),
                    ("2,5 × 3 − 0,75", 6.75), ("12 × 4 + 800", 848),
                    ("875 ÷ 25 × 2", 70), ("346 × 27 − 42", 9300)]
        sp["h_pb"] = [
            ("Mixtes", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "crayons", 780),
            ("Équation", "n ÷ 4 = 8 : nombre caché ?",
             "n ÷ 4 = 8.", "nombre", 32),
            ("Décimaux", "0,25 × 12, puis + 0,5 ?",
             "0.25 × 12, then + 0.5.", "L", 3.5),
            ("Pourcentage", "25 % de 8 000 FCFA ?",
             "25% of 8 000 FCFA.", "FCFA", 2000),
            ("Trois étapes", "96 000 ÷ 8, − 800, puis ÷ 4 ?",
             "96 000 ÷ 8, − 800, then ÷ 4.", "feuillets", 2800),
            ("Équation", "n + 25 = 50 : nombre caché ?",
             "n + 25 = 50.", "nombre", 25),
            ("Décimaux", "2,5 kg × 3, puis − 0,75 kg ?",
             "2.5 kg × 3, then − 0.75 kg.", "kg", 6.75),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Pourcentage", "10 % de 12 000 FCFA ?",
             "10% of 12 000 FCFA.", "FCFA", 1200),
            ("Manquant", "□ × 27 = 9 342. Le facteur ?",
             "□ × 27 = 9 342.", "facteur", 346),
        ]
        assert 8000 // 4 == 2000 and 50 - 25 == 25
        assert proche(2.5 * 3 - 0.75, 6.75) and 15000 / 3 * 5 == 25000
        assert 12000 // 10 == 1200 and 9342 / 27 == 346
        sp["f"] = None
        sp["f_tag"] = "Bilan 1 · Check-up 1 · 1 pt each"
        sp["eval"] = [("45 × 24", 1080), ("1080 − 300", 780),
                      ("n × 5 = 45", 9), ("15 000 ÷ 3 × 5", 25000),
                      ("0,25 × 12", 3.0), ("1 − 0,125", 0.875),
                      ("50 % de 8 000", 4000), ("12 000 − 800", 11200)]
    elif S == 34:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Dictée finale", "Final dictation")
        sp["tiges"] = 8
        sp["ligne"] = ("J'entends, je pose, j'écris — tige par "
                       "tige.",
                       "I hear, I set, I write — rod by rod.")
        sp["exp"] = "90 000 009 · 0,5 · 2 012 · 1 000 000"
        assert 90000009 == 90 * 1000000 + 9 and 1000000 == 1 * 1000000
        sp["exp_sous"] = "listen, set, write — final dictation"
        sp["exp_sor"] = 90000009
        sp["b_mixte"] = [("90 000 009 + 1 =", "", 90000010),
                         ("0,35 + 0,65 =", "", 1.0),
                         ("12 000 − 800 =", "", 11200),
                         ("9 600 ÷ 8 =", "", 1200)]
        assert 90000009 + 1 == 90000010
        assert proche(0.35 + 0.65, 1.0) and 12000 - 800 == 11200
        assert 9600 / 8 == 1200
        sp["mental"] = ["9 DM+9", "0,35+0,65", "12 000−800", "9 600÷8",
                        "45 000+55 000", "1−0,25"]
        sp["ans_c"] = [90000009, 1.0, 11200, 1200, 100000, 0.75]
        sp["astuce"] = "une tige par chiffre"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("deux mille douze", "Two thousand twelve",
                         2012),
                        ("un million", "One million", 1000000)]
        sp["p1"] = dict(chip="Problème 1 · Bouteilles de jus",
                        q_en="Each bottle holds 0,5 L. How much in 6? "
                             "Then − 0,25 L drunk.",
                        q_fr="Chaque bouteille contient 0,5 L. Combien "
                             "dans 6 ? Puis − 0,25 L bus.",
                        packs=[0.5] * 6,
                        cap_fig="6 bouteilles de 0,5 L · 6 bottles of "
                                "0.5 L",
                        unite="L")
        sp["p1"]["rows"] = [("6 × 0,5 =", 3.0), ("3 − 0,25 =", 2.75)]
        assert proche(6 * 0.5, 3.0) and proche(3 - 0.25, 2.75)
        sp["aide234"] = [
            "Aide · Help : 9 DM + 9 = 90 000 009.",
            "Aide · Help : 45 000 + 55 000 = 100 000.",
            "Aide · Help : 1 − 0,25 = 0,75.",
        ]
        sp["problemes"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "45 000, puis + 55 000 : total ?",
             "45 000, then + 55 000.", "FCFA", 100000),
            ("Écoute", "1, puis − 0,25 : reste ?",
             "1, then − 0.25.", "L", 0.75),
        ]
        assert 340000 + 25000 == 365000 and 45000 + 55000 == 100000
        assert proche(1 - 0.25, 0.75)
        sp["defi"] = ("90 000 009 + ", "", 90000010, 1)
        assert 90000009 + 1 == 90000010
        sp["h_t1"] = "1 · Refais ta dictée : cache le boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("90 000 009 + 1", 90000010), ("0,35 + 0,65", 1.0),
                    ("12 000 − 800", 11200), ("9 600 ÷ 8", 1200),
                    ("45 000 + 55 000", 100000), ("1 − 0,25", 0.75),
                    ("60M + 340", 60000340), ("8M + 250", 8000250),
                    ("2,5 × 3", 7.5), ("340 000 + 25 000", 365000),
                    ("96 000 + 4 000", 100000), ("1 200 + 800", 2000)]
        sp["h_pb"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "45 000, puis + 55 000 : total ?",
             "45 000, then + 55 000.", "FCFA", 100000),
            ("Écoute", "1, puis − 0,25 : reste ?",
             "1, then − 0.25.", "L", 0.75),
            ("Grands nombres", "60M + 340 : total ?",
             "60M + 340.", "perles", 60000340),
            ("Grands nombres", "8M + 250 : total ?",
             "8M + 250.", "perles", 8000250),
            ("Décimaux", "0,35 + 0,65 : plein ?",
             "0.35 + 0.65.", "L", 1.0),
            ("Décimaux", "1 − 0,45 : reste ?",
             "1 − 0.45.", "L", 0.55),
            ("Écoute", "96 000, puis − 800 : reste ?",
             "96 000, then − 800.", "feuillets", 95200),
            ("Écoute", "12 × 4, puis + 800 : total ?",
             "12 × 4, then + 800.", "perles", 848),
            ("Écoute", "2 500, puis + 2 500 : total ?",
             "2 500, then + 2 500.", "FCFA", 5000),
        ]
        assert proche(1 - 0.45, 0.55) and 96000 - 800 == 95200
        assert 12 * 4 + 800 == 848 and 2500 + 2500 == 5000
        sp["f"] = [("J'entends le nombre entier.",
                    "I hear the whole number."),
                   ("Je le pose tige par tige.",
                    "I set it rod by rod."),
                   ("Je l'écris avec les espaces.",
                    "I write it with the spaces."),
                   ("Je le refais dans ma tête.",
                    "I redo it in my head.")]
    elif S == 35:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Bilan final — Je fais le point",
                       "Final review")
        sp["tiges"] = 8
        sp["ligne"] = ("Toute l'année au boulier : relis, pose, "
                       "vérifie, réponds.",
                       "The whole year on the abacus: read, pose, "
                       "check, answer.")
        sp["exp"] = "9 600 ÷ 8 = 1 200"
        assert 9600 / 8 == 1200
        sp["exp_sous"] = "warizan: the table of 8 drives each rod"
        sp["exp_sor"] = 12000
        sp["b_mixte"] = [("9 600 ÷ 8 =", "", 1200),
                         ("n × 5 = 45 : n =", "", 9),
                         ("0,25 × 12 + 0,5 =", "", 3.5),
                         ("50 % de 8 000 =", "", 4000)]
        assert 9600 / 8 == 1200 and 45 / 5 == 9
        assert proche(0.25 * 12 + 0.5, 3.5) and 8000 // 2 == 4000
        sp["mental"] = ["96÷8", "n×5=45", "0,25+0,75", "45×24",
                        "50% de 8 000", "12×4+800"]
        sp["ans_c"] = [12, 9, 1.0, 1080, 4000, 848]
        sp["astuce"] = "relis, pose, vérifie"
        sp["dictee"] = [("trois virgule cinq", "Three point five", 3.5),
                        ("quatre-vingt mille", "Eighty thousand",
                         80000),
                        ("douze mille", "Twelve thousand", 12000),
                        ("cinq cents", "Five hundred", 500)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0,25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien "
                             "dans 4 ? dans 8 ?",
                        packs=[0.25] * 4,
                        cap_fig="4 verres de 0,25 L · 4 glasses of "
                                "0.25 L",
                        unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert proche(4 * 0.25, 1.0) and proche(8 * 0.25, 2.0)
        sp["aide234"] = [
            "Aide · Help : 9 600 ÷ 8 = 1 200.",
            "Aide · Help : n × 5 = 45, donc n = 9.",
            "Aide · Help : 25 % de 8 000 = 2 000.",
        ]
        sp["problemes"] = [
            ("Division", "9 600 en 8 parts : par part ?",
             "9 600 into 8 shares.", "perles", 1200),
            ("Équation", "n ÷ 5 = 12 : nombre caché ?",
             "n ÷ 5 = 12.", "nombre", 60),
            ("Pourcentage", "25 % de 8 000 FCFA ?",
             "25% of 8 000 FCFA.", "FCFA", 2000),
        ]
        assert 9600 / 8 == 1200 and 12 * 5 == 60 and 8000 // 4 == 2000
        sp["defi"] = ("", "× 8", 96000, 12000)
        assert 12000 * 8 == 96000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("9 600 ÷ 8", 1200), ("n × 5 = 45", 9),
                    ("0,25 × 12 + 0,5", 3.5), ("45 × 24 − 300", 780),
                    ("0,35 + 0,65", 1.0), ("25 % de 8 000", 2000),
                    ("15 000 ÷ 3 × 5", 25000), ("12 000 − 800", 11200),
                    ("50 % de 8 000", 4000), ("875 ÷ 25 × 2", 70),
                    ("n ÷ 4 = 8", 32), ("2,5 × 100", 250)]
        sp["h_pb"] = [
            ("Division", "9 600 en 8 parts : par part ?",
             "9 600 into 8 shares.", "perles", 1200),
            ("Équation", "n ÷ 5 = 12 : nombre caché ?",
             "n ÷ 5 = 12.", "nombre", 60),
            ("Pourcentage", "25 % de 8 000 FCFA ?",
             "25% of 8 000 FCFA.", "FCFA", 2000),
            ("Mixtes", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "crayons", 780),
            ("Décimaux", "0,25 × 12, puis + 0,5 ?",
             "0.25 × 12, then + 0.5.", "L", 3.5),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Pourcentage", "50 % de 10 000 FCFA ?",
             "50% of 10 000 FCFA.", "FCFA", 5000),
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Équation", "n + 25 = 50 : nombre caché ?",
             "n + 25 = 50.", "nombre", 25),
            ("Décimaux", "1 − 0,125 : reste ?",
             "1 − 0.125.", "L", 0.875),
        ]
        assert 12 * 5 == 60 and 8000 // 4 == 2000 and 45 * 24 - 300 == 780
        assert proche(0.25 * 12 + 0.5, 3.5) and 15000 / 3 * 5 == 25000
        assert 10000 // 2 == 5000 and 340000 + 25000 == 365000
        assert 50 - 25 == 25 and proche(1 - 0.125, 0.875)
        sp["f"] = None
        sp["f_tag"] = "Bilan final · Final review · 1 pt each"
        sp["eval"] = [("9 600 ÷ 8", 1200), ("0,35 + 0,65", 1.0),
                      ("n × 6 = 54", 9), ("45 × 24 − 300", 780),
                      ("0,25 × 12", 3.0), ("25 % de 8 000", 2000),
                      ("15 000 ÷ 3 × 5", 25000), ("12 000 − 800",
                                                  11200)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        assert proche(vcalc(lbl), v), lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert proche(vcalc(m), v), m
    for lbl, v in sp.get("eval", []):
        assert proche(vcalc(lbl), v), lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0, _a
    return sp


SEANCES = {S: make_spec(S) for S in (30, 31, 32, 33, 34, 35)}

CONSIGNES_A = {
    30: ("Decimal ×/÷: partial products, then the comma.",
         "Décimaux : produits partiels, puis la virgule."),
    31: ("Order of operations: × and ÷ first, then + and −.",
         "Priorités : × et ÷ d'abord, puis + et −."),
    32: ("Hidden numbers and percentages: compute and check.",
         "Nombres cachés et pourcentages : calcule et vérifie."),
    33: ("Quick recall before the check-up: read, pose, check!",
         "Rappel rapide avant le bilan : lire, poser, vérifier !"),
    34: ("Listen, set on the abacus, write the number.",
         "Écoute, pose au boulier, écris le nombre."),
    35: ("Big review: read, pose, check, answer!",
         "Grande révision : lire, poser, vérifier, répondre !"),
}

CONSIGNES_B = {
    30: ("Complete each one. Watch the comma!",
         "Complète chaque ligne. Attention à la virgule !"),
    31: ("Complete each one. Watch the order!",
         "Complète chaque ligne. Attention à l'ordre !"),
    32: ("Find n, compute the percentage.",
         "Trouve n, calcule le pourcentage."),
    33: ("Mixed review: everything together!",
         "Révision mixte : tout ensemble !"),
    34: ("Complete each one, then say it aloud.",
         "Complète chaque ligne, puis dis-la à voix haute."),
    35: ("Big review: everything together!",
         "Grande révision : tout ensemble !"),
}

# ------------------------------------------------------------------ en-tête
def entete(c, sp):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold",
         13, BLANC, align="c")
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
    y = consigne(c, x0, y, CONSIGNES_A[S][0], CONSIGNES_A[S][1],
                 largeur, taille=11.5)
    y -= 1.0 * mm
    hc = 15 * mm
    rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
    sw, sh = 50 * mm, 12 * mm
    dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 8,
                     nombre=sp["exp_sor"])
    tx = x0 + sw + 14 * mm
    text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 10.5, INK)
    assert tx + tw(sp["exp"], "Nunito-ExtraBold", 10.5) < x1 - 4 * mm, \
        f"exp S{S} trop large"
    text(c, tx, y - 11.2 * mm, sp["exp_sous"], "Nunito", 8.8, OAK_DARK)
    y -= hc + 3.0 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise",
                   ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y, CONSIGNES_B[sp["S"]][0],
                 CONSIGNES_B[sp["S"]][1], largeur, taille=11)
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
        boite_reponse(c, tx, yy - 1.9 * mm, bw_m, 6.6 * mm, fill=BLANC)
        if corrige:
            rep(c, tx + bw_m / 2, yy + 0.6 * mm, fmt(v),
                8 if v >= 1000000 else 9.5)
        if tail:
            text(c, tx + bw_m + 1 * mm, yy, tail, "Nunito-Bold", 11.5,
                 INK)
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
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
              fill=ACC_P)
        msz = 10.5 if tw(m, "Nunito-Bold", 10.5) + 14 * mm <= col3 - 6 * mm \
            else 8.5
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", msz, INK)
        zx = cxx + 4 * mm + tw(m, "Nunito-Bold", msz) + 4 * mm
        zw = cxx + col3 - 8 * mm - zx
        assert zw > 10 * mm, f"mental trop large S{sp['S']} : {m}"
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
        y = bande_bloc(c, x0, y, largeur, "F",
                       "Je fais le point — Évaluation", sp["f_tag"], OAK)
        y -= 1.2 * mm
        col4 = largeur / 4
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % 4) * col4
            yy = y - 7.2 * mm - (i // 4) * 8.8 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            esz = 10 if tw(m, "Nunito-Bold", 10) + 22 * mm <= col4 else \
                (8.5 if tw(m, "Nunito-Bold", 8.5) + 22 * mm <= col4 else
                 (8 if tw(m, "Nunito-Bold", 8) + 22 * mm <= col4 else 7.5))
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", esz, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", esz) + 2 * mm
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
        text(c, x0 + 3 * mm, y - 5.0 * mm, pill, "Nunito-Bold", 11,
             OAK_DARK)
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
            assert x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + \
                2.5 * mm + tw("· " + en_s, "Nunito", 9.5) < x1, \
                f"f S{sp['S']}"
            text(c, x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) +
                 2.5 * mm, yy, "· " + en_s, "Nunito", 9.5, OAK_DARK)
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
    packs = p1["packs"]
    nbox = len(packs)
    assert 1 <= nbox <= 8, f"trop de cartons S{sp['S']}"
    pw = (largeur - (nbox - 1) * 6 * mm) / nbox
    ph = 6.6 * mm
    y_p = y - ph
    for i, pv in enumerate(packs):
        px = x0 + i * (pw + 6 * mm)
        rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
              stroke=HexColor("#B97745"), lw=0.6)
        arc(c, px, y_p + ph * 0.45, pw, ph * 0.55, 0, 180,
            HexColor("#B97745"), 0.8)
        nb_s = fmt(pv)
        chw_ = tw(nb_s, "Nunito-ExtraBold", 9) + 3.6 * mm
        assert chw_ <= pw, f"pack label trop large S{sp['S']}"
        rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.2 * mm,
              2.1 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
        text(c, px + pw / 2, y_p + ph * 0.20 + 1.0 * mm, nb_s,
             "Nunito-ExtraBold", 9, INK, align="c")
    text(c, x0 + largeur / 2, y_p - 3.8 * mm, p1["cap_fig"], "Nunito",
         8.5, MUTED, align="c")
    y = y_p - 10.2 * mm
    rows = p1["rows"]
    for _lbl, _v in rows:
        assert proche(calc(_lbl), _v), _lbl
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
    y = yy - 6.6 * mm
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.0 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 3.9 * mm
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
        y = y_en - 4.9 * mm
    return y

def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 7.4 * mm, largeur, 7.4 * mm, 2,
          fill=HexColor("#FFF7E6"), stroke=GOLD, lw=0.8)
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
    return y - 7.6 * mm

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
        text(c, tx3, y - 4.4 * mm, "· homework sheet", "Nunito", 9,
             OAK_DARK)
    assert tx3 <= x1, f"tâches H trop larges S{sp['S']}"
    y -= 4.2 * mm
    col4 = largeur / 4
    row1 = y - 5.4 * mm
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 4) * col4
        yy = row1 - (i // 4) * 7.6 * mm
        hsz = 10.5 if tw(lbl, "Nunito-Bold", 10.5) + 18.5 * mm <= col4 \
            else (9 if tw(lbl, "Nunito-Bold", 9) + 18.5 * mm <= col4
                  else 8.5)
        text(c, cxx, yy, lbl, "Nunito-Bold", hsz, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", hsz) + 1.5 * mm, yy, "=",
             "Nunito-Bold", hsz, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", hsz) + 4.5 * mm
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
    pitch = 4.25 * mm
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
    y = rows_top - 4 * pitch - 3.6 * mm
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
    for S in (30, 31, 32, 33, 34, 35):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
