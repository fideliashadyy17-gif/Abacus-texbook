#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — Modules M9 (S24–26 : problèmes décimaux complexes, mixtes 2–3
étapes, point) et M10 (S27–29 : monnaie FCFA décimale, données/
tableaux/pourcentages intro, point). Niveau 10 (G9) — EN : IB MYP 4.
Même gabarit : page gauche A/B/C/F, page droite D/E/Défi/H.
Évaluations /8 en S26 et S29. Problèmes complexes : 2–3 étapes au
boulier ; monnaie : FCFA entier + prix décimaux (FCFA n'a pas de
centimes au Benin : prix en milliers, total en FCFA) ; pourcentages
intro : 50 % = la moitié, 25 % = un quart, 10 % = ÷ 10.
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
    if S == 24:
        sp["tag"] = "Module 9 · Problèmes complexes"
        sp["titre"] = ("Problèmes décimaux complexes",
                       "Complex decimal problems")
        sp["tiges"] = 4
        sp["ligne"] = ("Chaque étape se pose au boulier — décimaux "
                       "par dessins.",
                       "Each step sets on the abacus — decimals by "
                       "drawings.")
        sp["b_mixte"] = [("0,25 × 12 + 0,5 = ", "", 3.5),
                         ("2,5 × 3 − 0,75 = ", "", 6.75),
                         ("1 − 0,125 − 0,375 = ", "", 0.5),
                         ("7,5 ÷ 3 + 0,25 = ", "", 2.75)]
        assert proche(0.25 * 12 + 0.5, 3.5)
        assert proche(2.5 * 3 - 0.75, 6.75)
        assert proche(1 - 0.125 - 0.375, 0.5)
        assert proche(7.5 / 3 + 0.25, 2.75)
        sp["mental"] = ["0,25×12", "2,5×3", "0,125×8", "7,5÷3",
                        "1−0,125", "0,5×6"]
        sp["ans_c"] = [3.0, 7.5, 1.0, 2.5, 0.875, 3.0]
        sp["astuce"] = "une étape à la fois"
        sp["dictee"] = [("trois virgule cinq", "Three point five", 3.5),
                        ("six virgule sept cinq", "Six point "
                         "seventy-five", 6.75),
                        ("deux virgule sept cinq", "Two point "
                         "seventy-five", 2.75),
                        ("zero virgule cinq", "Zero point five", 0.5)]
        sp["p1"] = dict(chip="Problème 1 · Marché FCFA",
                        q_en="1,25 FCFA per book. 3 books, then − 0,75 "
                             "FCFA discount?",
                        q_fr="1,25 FCFA le livre. 3 livres, puis "
                             "− 0,75 FCFA de remise ?",
                        packs=[1.25] * 3,
                        cap_fig="3 livres de 1,25 FCFA · 3 books of 1.25",
                        unite="FCFA")
        sp["p1"]["rows"] = [("3 × 1,25 =", 3.75),
                            ("3,75 − 0,75 =", 3.0)]
        assert proche(3 * 1.25, 3.75) and proche(3.75 - 0.75, 3.0)
        sp["aide234"] = [
            "Aide · Help : 0,25 × 12 · 25 × 12 = 300, la virgule.",
            "Aide · Help : 2,5 × 3 = 7,5, puis − 0,75.",
            "Aide · Help : 7,5 ÷ 3 = 2,5, puis + 0,25.",
        ]
        sp["problemes"] = [
            ("Décimaux", "0,25 L × 12, puis + 0,5 L ?",
             "0.25 L × 12, then + 0.5 L.", "L", 3.5),
            ("Décimaux", "2,5 kg × 3, puis − 0,75 kg ?",
             "2.5 kg × 3, then − 0.75 kg.", "kg", 6.75),
            ("Trois étapes", "1 − 0,125, puis − 0,375 ?",
             "1 − 0.125, then − 0.375.", "L", 0.5),
        ]
        assert proche(0.25 * 12 + 0.5, 3.5)
        assert proche(2.5 * 3 - 0.75, 6.75)
        assert proche(1 - 0.125 - 0.375, 0.5)
        sp["defi"] = ("0,25 × 12 + ", "", 3.5, 0.5)
        assert proche(0.25 * 12 + 0.5, 3.5)
        sp["h_t1"] = "1 · Refais 2,5 × 3 − 0,75 au boulier et aux " \
            "dessins."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,25 × 12 + 0,5", 3.5), ("2,5 × 3 − 0,75", 6.75),
                    ("1 − 0,125 − 0,375", 0.5), ("7,5 ÷ 3 + 0,25", 2.75),
                    ("0,5 × 8 − 1", 3.0), ("3,75 × 2 − 0,5", 7.0),
                    ("1,25 × 4 + 0,25", 5.25), ("0,125 × 8 − 0,5", 0.5),
                    ("2 − 1,125 + 0,125", 1.0), ("0,75 × 4 − 0,5", 2.5),
                    ("0,25 + 0,75 × 2", 1.75), ("1,5 ÷ 3 + 0,5", 1.0)]
        sp["h_pb"] = [
            ("Décimaux", "0,25 L × 12, puis + 0,5 L ?",
             "0.25 L × 12, then + 0.5 L.", "L", 3.5),
            ("Décimaux", "2,5 kg × 3, puis − 0,75 kg ?",
             "2.5 kg × 3, then − 0.75 kg.", "kg", 6.75),
            ("Trois étapes", "1 − 0,125, puis − 0,375 ?",
             "1 − 0.125, then − 0.375.", "L", 0.5),
            ("Décimaux", "0,5 L × 8, puis − 1 L ?",
             "0.5 L × 8, then − 1 L.", "L", 3.0),
            ("Décimaux", "3,75 m × 2, puis − 0,5 m ?",
             "3.75 m × 2, then − 0.5 m.", "m", 7.0),
            ("Décimaux", "1,25 FCFA × 4, puis + 0,25 ?",
             "1.25 FCFA × 4, then + 0.25.", "FCFA", 5.25),
            ("Trois étapes", "0,125 × 8, puis − 0,5 ?",
             "0.125 × 8, then − 0.5.", "L", 0.5),
            ("Décimaux", "2 kg − 1,125, puis + 0,125 ?",
             "2 kg − 1.125, then + 0.125.", "kg", 1.0),
            ("Décimaux", "0,75 L × 4, puis − 0,5 L ?",
             "0.75 L × 4, then − 0.5 L.", "L", 2.5),
            ("Décimaux", "0,25 + 0,75 × 2 : total ?",
             "0.25 + 0.75 × 2.", "L", 1.75),
        ]
        assert proche(0.5 * 8 - 1, 3.0) and proche(3.75 * 2 - 0.5, 7.0)
        assert proche(1.25 * 4 + 0.25, 5.25)
        assert proche(2 - 1.125 + 0.125, 1.0)
        assert proche(0.75 * 4 - 0.5, 2.5)
        assert proche(0.25 + 0.75 * 2, 1.75) and proche(1.5 / 3 + 0.5, 1.0)
        sp["f"] = [("Je pose chaque étape au boulier.",
                    "I set each step on the abacus."),
                   ("Les décimaux se vérifient par dessins.",
                    "Decimals are checked by drawings."),
                   ("Je compte les crans de virgule.",
                    "I count the comma steps."),
                   ("Je réponds avec l'unité.",
                    "I answer with the unit.")]
    elif S == 25:
        sp["tag"] = "Module 9 · Problèmes complexes"
        sp["titre"] = ("Problèmes mixtes 2–3 étapes",
                       "Mixed 2–3 step problems")
        sp["tiges"] = 5
        sp["ligne"] = ("× et ÷ d'abord, puis + et − — une étape à la "
                       "fois.",
                       "× and ÷ first, then + and − — one step at a "
                       "time.")
        sp["b_mixte"] = [("45 × 24 − 300 = ", "", 780),
                         ("(15 000 ÷ 3) × 5 = ", "", 25000),
                         ("96 000 ÷ 8 − 800 = ", "", 11200),
                         ("0,5 × 8 + 0,25 = ", "", 4.25)]
        assert 45 * 24 - 300 == 780 and 15000 / 3 * 5 == 25000
        assert 96000 / 8 - 800 == 11200
        assert proche(0.5 * 8 + 0.25, 4.25)
        sp["mental"] = ["45×24−300", "15 000÷3×5", "96 000÷8−800",
                        "1080÷3+120", "12×4+800", "875÷25×2"]
        sp["ans_c"] = [780, 25000, 11200, 480, 848, 70]
        sp["astuce"] = "3 étapes ? 3 bouliers !"
        sp["dictee"] = [("mille quatre-vingts", "One thousand "
                         "eighty", 1080),
                        ("onze mille deux cents", "Eleven thousand two "
                         "hundred", 11200),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000),
                        ("deux cent quarante", "Two hundred forty",
                         240)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="8 packs of 45 pencils, then − 300 given "
                             "away. How many left?",
                        q_fr="8 paquets de 45 crayons, puis − 300 "
                             "donnés. Combien restent ?",
                        packs=[45] * 8,
                        cap_fig="8 paquets de 45 crayons · 8 packs of 45",
                        unite="crayons")
        sp["p1"]["rows"] = [("8 × 45 =", 360), ("360 − 300 =", 60)]
        assert 8 * 45 == 360 and 360 - 300 == 60
        sp["aide234"] = [
            "Aide · Help : 8 × 45 = 360, puis − 300 = 60.",
            "Aide · Help : 15 000 ÷ 3 = 5 000, × 5 = 25 000.",
            "Aide · Help : 96 000 ÷ 8 = 12 000, − 800.",
        ]
        sp["problemes"] = [
            ("Mixtes", "8 × 45, puis − 300 : reste ?",
             "8 × 45, then − 300.", "crayons", 60),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Trois étapes", "96 000 ÷ 8, − 800, puis ÷ 4 ?",
             "96 000 ÷ 8, − 800, then ÷ 4.", "feuillets", 2800),
        ]
        assert 8 * 45 - 300 == 60 and 15000 / 3 * 5 == 25000
        assert (96000 / 8 - 800) / 4 == 2800
        sp["defi"] = ("96 000 ÷ 8 − ", "", 11200, 800)
        assert 96000 / 8 - 800 == 11200
        sp["h_t1"] = "1 · Refais (15 000 ÷ 3) × 5 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 × 24 − 300", 780), ("15 000 ÷ 3 × 5", 25000),
                    ("96 000 ÷ 8 − 800", 11200), ("1080 ÷ 3 + 120", 480),
                    ("12 × 4 + 800", 848), ("875 ÷ 25 × 2", 70),
                    ("60 ÷ 4 + 25", 40), ("2 × (5 + 3) − 6", 10),
                    ("45 × 24 ÷ 8", 135), ("346 × 27 − 42", 9300),
                    ("25 × 400 − 1000", 9000), ("0,5 × 8 + 0,25", 4.25)]
        sp["h_pb"] = [
            ("Mixtes", "8 × 45, puis − 300 : reste ?",
             "8 × 45, then − 300.", "crayons", 60),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Trois étapes", "96 000 ÷ 8, − 800, puis ÷ 4 ?",
             "96 000 ÷ 8, − 800, then ÷ 4.", "feuillets", 2800),
            ("Mixtes", "45 × 24 ÷ 8 : combien ?",
             "45 × 24 ÷ 8.", "cartes", 135),
            ("Trois étapes", "1080 ÷ 3, + 120, puis × 2 ?",
             "1080 ÷ 3, + 120, then × 2.", "cartes", 960),
            ("Mixtes", "346 × 27 − 42 : reste ?",
             "346 × 27 − 42.", "cartes", 9300),
            ("Mixtes", "25 × 400 − 1000 : reste ?",
             "25 × 400 − 1000.", "FCFA", 9000),
            ("Deux étapes", "875 ÷ 25, puis × 2 ?",
             "875 ÷ 25, then × 2.", "FCFA", 70),
            ("Mixtes", "0,5 × 8 + 0,25 : total ?",
             "0.5 × 8 + 0.25.", "L", 4.25),
            ("Trois étapes", "12 × 4, + 800, puis − 48 ?",
             "12 × 4, + 800, then − 48.", "perles", 800),
        ]
        assert 1080 / 3 + 120 == 480 and (1080 / 3 + 120) * 2 == 960
        assert 346 * 27 - 42 == 9300 and 25 * 400 - 1000 == 9000
        assert proche(0.5 * 8 + 0.25, 4.25)
        assert 12 * 4 + 800 - 48 == 800
        sp["f"] = [("Je lis le problème deux fois.",
                    "I read the problem twice."),
                   ("Je note les étapes avant de calculer.",
                    "I note the steps before computing."),
                   ("Je pose chaque étape au boulier.",
                    "I set each step on the abacus."),
                   ("Je vérifie la réponse à la question.",
                    "I check the answer to the question.")]
    elif S == 26:
        sp["tag"] = "Module 9 · Problèmes complexes"
        sp["titre"] = ("Le point — les problèmes",
                       "Review — word problems")
        sp["tiges"] = 5
        sp["ligne"] = ("Décimaux, étapes, unités : tout se vérifie.",
                       "Decimals, steps, units: check everything.")
        sp["b_mixte"] = [("0,25 × 12 + 0,5 = ", "", 3.5),
                         ("45 × 24 − 300 = ", "", 780),
                         ("(15 000 ÷ 3) × 5 = ", "", 25000),
                         ("7,5 ÷ 3 + 0,25 = ", "", 2.75)]
        assert proche(0.25 * 12 + 0.5, 3.5) and 45 * 24 - 300 == 780
        assert 15000 / 3 * 5 == 25000
        assert proche(7.5 / 3 + 0.25, 2.75)
        sp["mental"] = ["0,25×12", "45×24−300", "15 000÷3×5", "7,5÷3",
                        "96 000÷8−800", "1−0,125"]
        sp["ans_c"] = [3.0, 780, 25000, 2.5, 11200, 0.875]
        sp["astuce"] = "étape par étape"
        sp["dictee"] = [("trois virgule cinq", "Three point five", 3.5),
                        ("mille quatre-vingts", "One thousand "
                         "eighty", 1080),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000),
                        ("onze mille deux cents", "Eleven thousand two "
                         "hundred", 11200)]
        sp["p1"] = dict(chip="Problème 1 · Briques de jus",
                        q_en="6 packs of 0,5 L, then − 0,75 L drunk. "
                             "How much left?",
                        q_fr="6 paquets de 0,5 L, puis − 0,75 L bus. "
                             "Combien reste ?",
                        packs=[0.5] * 6,
                        cap_fig="6 paquets de 0,5 L · 6 packs of 0.5 L",
                        unite="L")
        sp["p1"]["rows"] = [("6 × 0,5 =", 3.0), ("3 − 0,75 =", 2.25)]
        assert proche(6 * 0.5, 3.0) and proche(3 - 0.75, 2.25)
        sp["aide234"] = [
            "Aide · Help : 0,25 × 12 · 25 × 12 = 300.",
            "Aide · Help : 45 × 24 = 1 080, − 300.",
            "Aide · Help : 15 000 ÷ 3 = 5 000, × 5.",
        ]
        sp["problemes"] = [
            ("Décimaux", "0,25 L × 12, puis + 0,5 L ?",
             "0.25 L × 12, then + 0.5 L.", "L", 3.5),
            ("Mixtes", "8 × 45, puis − 300 : reste ?",
             "8 × 45, then − 300.", "crayons", 60),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
        ]
        assert proche(0.25 * 12 + 0.5, 3.5) and 8 * 45 - 300 == 60
        assert 15000 / 3 * 5 == 25000
        sp["defi"] = ("6 × 0,5 − ", "", 2.25, 0.75)
        assert proche(6 * 0.5 - 0.75, 2.25)
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,25 × 12 + 0,5", 3.5), ("45 × 24 − 300", 780),
                    ("15 000 ÷ 3 × 5", 25000), ("7,5 ÷ 3 + 0,25", 2.75),
                    ("96 000 ÷ 8 − 800", 11200), ("1 − 0,125", 0.875),
                    ("2,5 × 3 − 0,75", 6.75), ("1080 ÷ 3 + 120", 480),
                    ("12 × 4 + 800", 848), ("875 ÷ 25 × 2", 70),
                    ("0,5 × 8 + 0,25", 4.25), ("346 × 27 − 42", 9300)]
        sp["h_pb"] = [
            ("Décimaux", "0,25 L × 12, puis + 0,5 L ?",
             "0.25 L × 12, then + 0.5 L.", "L", 3.5),
            ("Mixtes", "8 × 45, puis − 300 : reste ?",
             "8 × 45, then − 300.", "crayons", 60),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Décimaux", "2,5 kg × 3, puis − 0,75 kg ?",
             "2.5 kg × 3, then − 0.75 kg.", "kg", 6.75),
            ("Trois étapes", "96 000 ÷ 8, − 800, puis ÷ 4 ?",
             "96 000 ÷ 8, − 800, then ÷ 4.", "feuillets", 2800),
            ("Mixtes", "45 × 24 ÷ 8 : combien ?",
             "45 × 24 ÷ 8.", "cartes", 135),
            ("Décimaux", "0,5 L × 8, puis − 1 L ?",
             "0.5 L × 8, then − 1 L.", "L", 3.0),
            ("Mixtes", "25 × 400 − 1000 : reste ?",
             "25 × 400 − 1000.", "FCFA", 9000),
            ("Décimaux", "1,25 FCFA × 4, puis + 0,25 ?",
             "1.25 FCFA × 4, then + 0.25.", "FCFA", 5.25),
            ("Trois étapes", "1 − 0,125, puis − 0,375 ?",
             "1 − 0.125, then − 0.375.", "L", 0.5),
        ]
        assert proche(2.5 * 3 - 0.75, 6.75)
        assert (96000 / 8 - 800) / 4 == 2800
        assert proche(0.5 * 8 - 1, 3.0) and 25 * 400 - 1000 == 9000
        assert proche(1.25 * 4 + 0.25, 5.25)
        assert proche(1 - 0.125 - 0.375, 0.5)
        sp["f"] = None
        sp["f_tag"] = "Problèmes · Word problems · 1 pt each"
        sp["eval"] = [("45 × 24 − 300", 780), ("1080 − 300", 780),
                      ("15 000 ÷ 3", 5000), ("5000 × 5", 25000),
                      ("12 × 4 + 800", 848), ("60 ÷ 4 + 25", 40),
                      ("2 × (5 + 3)", 16), ("360 ÷ 6", 60)]
    elif S == 27:
        sp["tag"] = "Module 10 · Monnaie/ données"
        sp["titre"] = ("Monnaie FCFA, achats", "Money, transactions")
        sp["tiges"] = 5
        sp["ligne"] = ("Les billets et pièces se posent tige par "
                       "tige.",
                       "Notes and coins set rod by rod.")
        sp["b_mixte"] = [("2 × 5 000 + 3 × 1 000 = ", "", 13000),
                         ("10 000 − 4 × 2 500 = ", "", 0),
                         ("3 × 2 500 + 2 × 500 = ", "", 8500),
                         ("15 000 ÷ 3 × 5 = ", "", 25000)]
        assert 2 * 5000 + 3 * 1000 == 13000
        assert 10000 - 4 * 2500 == 0
        assert 3 * 2500 + 2 * 500 == 8500
        assert 15000 / 3 * 5 == 25000
        sp["mental"] = ["2×5 000+3×1 000", "10 000−4×2 500",
                        "3×2 500", "15 000÷3", "5000×5", "8500−500"]
        sp["ans_c"] = [13000, 0, 7500, 5000, 25000, 8000]
        sp["astuce"] = "pose les billets"
        sp["dictee"] = [("treize mille", "Thirteen thousand", 13000),
                        ("dix mille", "Ten thousand", 10000),
                        ("huit mille cinq cents", "Eight thousand "
                         "five hundred", 8500),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000)]
        sp["p1"] = dict(chip="Problème 1 · Achats au marché",
                        q_en="2 bags of rice at 5 000 FCFA and 3 bottles "
                             "of oil at 1 000 FCFA. Total?",
                        q_fr="2 sacs de riz à 5 000 FCFA et 3 bouteilles "
                             "d'huile à 1 000 FCFA. Total ?",
                        packs=[5000] * 2,
                        cap_fig="2 sacs de 5 000 FCFA · 2 bags of 5 000 FCFA",
                        unite="FCFA")
        sp["p1"]["rows"] = [("2 × 5 000 =", 10000),
                            ("3 × 1 000 =", 3000)]
        assert 2 * 5000 == 10000 and 3 * 1000 == 3000
        sp["aide234"] = [
            "Aide · Help : 2 × 5 000 = 10 000 · billets.",
            "Aide · Help : 10 000 − 4 × 2 500 = 0 · tout dépensé.",
            "Aide · Help : 15 000 ÷ 3 = 5 000 · le prix d'un.",
        ]
        sp["problemes"] = [
            ("Achats", "2 sacs de 5 000 + 3 bouteilles de 1 000 ?",
             "2 bags of 5 000 + 3 bottles of 1 000.", "FCFA", 13000),
            ("Rendu", "10 000 payés, 4 × 2 500 dépensés : rendu ?",
             "10 000 paid, 4 × 2 500 spent.", "FCFA", 0),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
        ]
        assert 2 * 5000 + 3 * 1000 == 13000
        assert 10000 - 4 * 2500 == 0 and 15000 / 3 * 5 == 25000
        sp["defi"] = ("3 × 2 500 + 2 × ", "", 8500, 500)
        assert 3 * 2500 + 2 * 500 == 8500
        sp["h_t1"] = "1 · Pose 13 000 FCFA au boulier avec les billets."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2×5 000+3×1 000", 13000),
                    ("10 000−4×2 500", 0),
                    ("3×2 500+2×500", 8500),
                    ("15 000÷3×5", 25000),
                    ("5000×5", 25000), ("8500−500", 8000),
                    ("10 000−2 500", 7500), ("4×2 500", 10000),
                    ("2×10 000", 20000), ("5×1 000", 5000),
                    ("20 000−15 000", 5000), ("3×5 000", 15000)]
        sp["h_pb"] = [
            ("Achats", "2 sacs de 5 000 + 3 bouteilles de 1 000 ?",
             "2 bags of 5 000 + 3 bottles of 1 000.", "FCFA", 13000),
            ("Rendu", "10 000 payés, 4 × 2 500 dépensés : rendu ?",
             "10 000 paid, 4 × 2 500 spent.", "FCFA", 0),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Achats", "3 cahiers de 2 500 + 2 stylos de 500 ?",
             "3 books of 2 500 + 2 pens of 500.", "FCFA", 8500),
            ("Rendu", "20 000 payés, 15 000 d'achats : rendu ?",
             "20 000 paid, 15 000 spent.", "FCFA", 5000),
            ("Monnaie", "4 billets de 2 500 : total ?",
             "4 notes of 2 500.", "FCFA", 10000),
            ("Achats", "5 pains de 1 000 : total ?",
             "5 loaves of 1 000.", "FCFA", 5000),
            ("Rendu", "10 000 payés, 7 500 d'achats : rendu ?",
             "10 000 paid, 7 500 spent.", "FCFA", 2500),
            ("Règle de trois", "4 cahiers = 5 000. 8 cahiers ?",
             "4 books = 5 000. 8 books?", "FCFA", 10000),
            ("Monnaie", "2 billets de 10 000 : total ?",
             "2 notes of 10 000.", "FCFA", 20000),
        ]
        assert 20000 - 15000 == 5000 and 4 * 2500 == 10000
        assert 10000 - 7500 == 2500 and 5000 / 4 * 8 == 10000
        sp["f"] = [("Je pose les billets tige par tige.",
                    "I set the notes rod by rod."),
                   ("Je calcule le rendu par soustraction.",
                    "I compute change by subtraction."),
                   ("Le prix d'un d'abord (÷, puis ×).",
                    "Unit price first (÷, then ×)."),
                   ("Je réponds en FCFA.",
                    "I answer in FCFA.")]
    elif S == 28:
        sp["tag"] = "Module 10 · Monnaie/ données"
        sp["titre"] = ("Données, tableaux, % intro",
                       "Data, tables, % intro")
        sp["tiges"] = 4
        sp["ligne"] = ("50 % = la moitié, 25 % = un quart, 10 % = "
                       "÷ 10.",
                       "50% = one half, 25% = one quarter, 10% = "
                       "÷ 10.")
        sp["b_pct"] = [("50 % de 8 000 = ", "", 4000),
                       ("25 % de 8 000 = ", "", 2000),
                       ("10 % de 8 000 = ", "", 800),
                       ("50 % de 2 500 = ", "", 1250)]
        assert 8000 // 2 == 4000 and 8000 // 4 == 2000
        assert 8000 // 10 == 800 and 2500 // 2 == 1250
        sp["mental"] = ["50% de 8 000", "25% de 8 000", "10% de 8 000",
                        "50% de 2 500", "25% de 2 000", "10% de 5 000"]
        sp["ans_c"] = [4000, 2000, 800, 1250, 500, 500]
        sp["astuce"] = "50 % = ÷ 2"
        sp["dictee"] = [("quatre mille", "Four thousand", 4000),
                        ("deux mille", "Two thousand", 2000),
                        ("huit cents", "Eight hundred", 800),
                        ("mille deux cents", "One thousand two "
                         "hundred", 1200)]
        sp["p1"] = dict(chip="Problème 1 · Ventes de la semaine",
                        q_en="Sales: Mon 2 000, Tue 3 000, Wed 1 000. "
                             "Total? Half of it?",
                        q_fr="Ventes : lun 2 000, mar 3 000, mer "
                             "1 000. Total ? La moitié ?",
                        packs=[2000, 3000, 1000],
                        cap_fig="Ventes : 2 000 + 3 000 + 1 000 FCFA · Sales",
                        unite="FCFA")
        sp["p1"]["rows"] = [("2 000 + 3 000 + 1 000 =", 6000),
                            ("50 % de 6 000 =", 3000)]
        assert 2000 + 3000 + 1000 == 6000 and 6000 // 2 == 3000
        sp["aide234"] = [
            "Aide · Help : 50 % de 8 000 · ÷ 2 = 4 000.",
            "Aide · Help : 25 % de 8 000 · ÷ 4 = 2 000.",
            "Aide · Help : 10 % de 8 000 · ÷ 10 = 800.",
        ]
        sp["problemes"] = [
            ("Pourcentage", "50 % de 6 000 FCFA ?",
             "50% of 6 000 FCFA.", "FCFA", 3000),
            ("Pourcentage", "25 % de 8 000 FCFA ?",
             "25% of 8 000 FCFA.", "FCFA", 2000),
            ("Pourcentage", "10 % de 5 000 FCFA ?",
             "10% of 5 000 FCFA.", "FCFA", 500),
        ]
        assert 6000 // 2 == 3000 and 8000 // 4 == 2000
        assert 5000 // 10 == 500
        sp["defi"] = ("50 % de ", "", 4000, 8000)
        assert 8000 // 2 == 4000
        sp["h_t1"] = "1 · Calcule 10 % de 12 000 FCFA."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("50 % de 8 000", 4000), ("25 % de 8 000", 2000),
                    ("10 % de 8 000", 800), ("50 % de 2 500", 1250),
                    ("25 % de 2 000", 500), ("10 % de 5 000", 500),
                    ("50 % de 6 000", 3000), ("10 % de 12 000", 1200),
                    ("25 % de 4 000", 1000), ("50 % de 10 000", 5000),
                    ("10 % de 2 500", 250), ("25 % de 12 000", 3000)]
        sp["h_pb"] = [
            ("Pourcentage", "50 % de 6 000 FCFA ?",
             "50% of 6 000 FCFA.", "FCFA", 3000),
            ("Pourcentage", "25 % de 8 000 FCFA ?",
             "25% of 8 000 FCFA.", "FCFA", 2000),
            ("Pourcentage", "10 % de 5 000 FCFA ?",
             "10% of 5 000 FCFA.", "FCFA", 500),
            ("Données", "2 000 + 3 000 + 1 000 : total ?",
             "2 000 + 3 000 + 1 000.", "FCFA", 6000),
            ("Pourcentage", "50 % de 6 000 : la moitié ?",
             "50% of 6 000.", "FCFA", 3000),
            ("Pourcentage", "10 % de 12 000 FCFA ?",
             "10% of 12 000 FCFA.", "FCFA", 1200),
            ("Pourcentage", "25 % de 4 000 FCFA ?",
             "25% of 4 000 FCFA.", "FCFA", 1000),
            ("Données", "8 000 − 2 000 − 3 000 : reste ?",
             "8 000 − 2 000 − 3 000.", "FCFA", 3000),
            ("Pourcentage", "50 % de 10 000 FCFA ?",
             "50% of 10 000 FCFA.", "FCFA", 5000),
            ("Pourcentage", "25 % de 12 000 FCFA ?",
             "25% of 12 000 FCFA.", "FCFA", 3000),
        ]
        assert 8000 - 2000 - 3000 == 3000
        assert 12000 // 10 == 1200 and 4000 // 4 == 1000
        assert 10000 // 2 == 5000 and 12000 // 4 == 3000
        sp["f"] = [("50 % = la moitié (÷ 2).",
                    "50% = one half (÷ 2)."),
                   ("25 % = un quart (÷ 4).",
                    "25% = one quarter (÷ 4)."),
                   ("10 % = ÷ 10.",
                    "10% = ÷ 10."),
                   ("Je lis les données du tableau.",
                    "I read the table data.")]
    elif S == 29:
        sp["tag"] = "Module 10 · Monnaie/ données"
        sp["titre"] = ("Le point — monnaie et données",
                       "Review — money and data")
        sp["tiges"] = 5
        sp["ligne"] = ("Billets, rendu, pourcentages : tout se "
                       "vérifie.",
                       "Notes, change, percentages: check "
                       "everything.")
        sp["b_mixte"] = [("50 % de 8 000 = ", "", 4000),
                         ("2 × 5 000 + 3 × 1 000 = ", "", 13000),
                         ("10 000 − 4 × 2 500 = ", "", 0),
                         ("10 % de 5 000 = ", "", 500)]
        assert 8000 // 2 == 4000
        assert 2 * 5000 + 3 * 1000 == 13000
        assert 10000 - 4 * 2500 == 0 and 5000 // 10 == 500
        sp["mental"] = ["50% de 8 000", "2×5 000+3×1 000",
                        "10 000−4×2 500", "10% de 5 000",
                        "25% de 8 000", "15 000÷3"]
        sp["ans_c"] = [4000, 13000, 0, 500, 2000, 5000]
        sp["astuce"] = "50 % = ÷ 2"
        sp["dictee"] = [("quatre mille", "Four thousand", 4000),
                        ("treize mille", "Thirteen thousand", 13000),
                        ("cinq cents", "Five hundred", 500),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000)]
        sp["p1"] = dict(chip="Problème 1 · Ventes de la semaine",
                        q_en="Sales: Mon 2 000, Tue 3 000, Wed 1 000. "
                             "Total? Half of it?",
                        q_fr="Ventes : lun 2 000, mar 3 000, mer "
                             "1 000. Total ? La moitié ?",
                        packs=[2000, 3000, 1000],
                        cap_fig="Ventes : 2 000 + 3 000 + 1 000 FCFA · Sales",
                        unite="FCFA")
        sp["p1"]["rows"] = [("2 000 + 3 000 + 1 000 =", 6000),
                            ("50 % de 6 000 =", 3000)]
        assert 2000 + 3000 + 1000 == 6000 and 6000 // 2 == 3000
        sp["aide234"] = [
            "Aide · Help : 50 % de 8 000 · ÷ 2.",
            "Aide · Help : 2 × 5 000 + 3 × 1 000 · billets.",
            "Aide · Help : 10 % de 5 000 · ÷ 10.",
        ]
        sp["problemes"] = [
            ("Pourcentage", "50 % de 6 000 FCFA ?",
             "50% of 6 000 FCFA.", "FCFA", 3000),
            ("Achats", "2 sacs de 5 000 + 3 bouteilles de 1 000 ?",
             "2 bags of 5 000 + 3 bottles of 1 000.", "FCFA", 13000),
            ("Rendu", "10 000 payés, 4 × 2 500 dépensés : rendu ?",
             "10 000 paid, 4 × 2 500 spent.", "FCFA", 0),
        ]
        assert 6000 // 2 == 3000
        assert 2 * 5000 + 3 * 1000 == 13000
        assert 10000 - 4 * 2500 == 0
        sp["defi"] = ("25 % de ", "", 3000, 12000)
        assert 12000 // 4 == 3000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("50 % de 8 000", 4000), ("25 % de 8 000", 2000),
                    ("10 % de 8 000", 800), ("50 % de 2 500", 1250),
                    ("2×5 000+3×1 000", 13000),
                    ("10 000−4×2 500", 0),
                    ("3×2 500+2×500", 8500),
                    ("15 000÷3×5", 25000),
                    ("10 % de 12 000", 1200), ("25 % de 4 000", 1000),
                    ("50 % de 10 000", 5000), ("10 % de 2 500", 250)]
        sp["h_pb"] = [
            ("Pourcentage", "50 % de 6 000 FCFA ?",
             "50% of 6 000 FCFA.", "FCFA", 3000),
            ("Achats", "2 sacs de 5 000 + 3 bouteilles de 1 000 ?",
             "2 bags of 5 000 + 3 bottles of 1 000.", "FCFA", 13000),
            ("Rendu", "10 000 payés, 4 × 2 500 dépensés : rendu ?",
             "10 000 paid, 4 × 2 500 spent.", "FCFA", 0),
            ("Pourcentage", "25 % de 8 000 FCFA ?",
             "25% of 8 000 FCFA.", "FCFA", 2000),
            ("Pourcentage", "10 % de 12 000 FCFA ?",
             "10% of 12 000 FCFA.", "FCFA", 1200),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Données", "2 000 + 3 000 + 1 000 : total ?",
             "2 000 + 3 000 + 1 000.", "FCFA", 6000),
            ("Rendu", "20 000 payés, 15 000 d'achats : rendu ?",
             "20 000 paid, 15 000 spent.", "FCFA", 5000),
            ("Pourcentage", "50 % de 10 000 FCFA ?",
             "50% of 10 000 FCFA.", "FCFA", 5000),
            ("Achats", "3 cahiers de 2 500 + 2 stylos de 500 ?",
             "3 books of 2 500 + 2 pens of 500.", "FCFA", 8500),
        ]
        assert 12000 // 10 == 1200 and 15000 / 3 * 5 == 25000
        assert 2000 + 3000 + 1000 == 6000
        assert 20000 - 15000 == 5000 and 10000 // 2 == 5000
        assert 3 * 2500 + 2 * 500 == 8500
        sp["f"] = None
        sp["f_tag"] = "Monnaie et données · Money and data · 1 pt each"
        sp["eval"] = [("2×5 000+3×1 000", 13000),
                      ("10 000−4×2 500", 0),
                      ("50 % de 8 000", 4000), ("25 % de 8 000", 2000),
                      ("10 % de 8 000", 800), ("50 % de 2 500", 1250),
                      ("15 000 ÷ 3 × 5", 25000), ("10 % de 12 000",
                                                  1200)]
    # --- vérifications transversales : calc() + « % de »
    def vcalc(lbl):
        m = re.match(r"(\d+)\s*%\s*de\s*(.+)$", lbl.replace("=", " "))
        if m:
            pct, base = int(m.group(1)), calc(m.group(2))
            return base * pct // 100
        return calc(lbl)
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        assert proche(vcalc(lbl), v), lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert proche(vcalc(m), v), m
    for lbl, v in sp.get("eval", []):
        assert proche(vcalc(lbl), v), lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0 or _a == 0, _a
    return sp


SEANCES = {S: make_spec(S) for S in (24, 25, 26, 27, 28, 29)}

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
    24: ("Each step sets on the abacus — decimals by drawings.",
         "Chaque étape se pose au boulier — décimaux par dessins.",
         [("Étape 1 puis 2 · Step 1 then 2",
           "0,25 × 12 = 3, puis + 0,5"),
          ("Trois étapes · Three steps",
           "1 − 0,125, puis − 0,375 = 0,5")],
         4, 3.5, "0,25 × 12 = 3 : deux étapes au boulier",
         "0.25 × 12 = 3: two steps on the abacus"),
    25: ("× and ÷ first, then + and − — one step at a time.",
         "× et ÷ d'abord, puis + et − — une étape à la fois.",
         [("Deux étapes · Two steps", "45 × 24 − 300 = 780"),
          ("Trois étapes · Three steps",
           "96 000 ÷ 8, − 800, ÷ 4")],
         6, 780, "45 × 24 − 300 = 780 : étape par étape",
         "45 × 24 − 300 = 780: step by step"),
    26: ("Quick recall before the check-up: problems!",
         "Rappel rapide avant le bilan : les problèmes !",
         [("Décimaux · Decimals", "0,25 × 12 + 0,5 = 3,5"),
          ("Mixtes · Mixed", "45 × 24 − 300 = 780")],
         6, 780, "45 × 24 − 300 = 780 : le point",
         "45 × 24 − 300 = 780: the check-up"),
    27: ("Notes and coins set rod by rod — FCFA has no decimals.",
         "Billets et pièces se posent tige par tige — pas de "
         "centimes en FCFA.",
         [("Les billets · The notes", "5 000 · 2 500 · 1 000 · 500"),
          ("Le rendu · The change",
           "10 000 − 7 500 = 2 500")],
         5, 13000, "13 000 = 2 × 5 000 + 3 × 1 000 : billets",
         "13 000 = 2 × 5 000 + 3 × 1 000: notes"),
    28: ("50% = one half, 25% = one quarter, 10% = ÷ 10.",
         "50 % = la moitié, 25 % = un quart, 10 % = ÷ 10.",
         [("Les pourcentages · Percentages",
           "50 % de 8 000 = 4 000"),
          ("Les données · The data",
           "2 000 + 3 000 + 1 000 = 6 000")],
         4, 4000, "50 % de 8 000 = 4 000 : la moitié",
         "50% of 8 000 = 4 000: one half"),
    29: ("Quick recall before the check-up: money and data!",
         "Rappel rapide avant le bilan : monnaie et données !",
         [("Billets · Notes", "13 000 : 2 × 5 000 + 3 × 1 000"),
          ("Pourcentages · Percentages", "50 % de 8 000 = 4 000")],
         5, 13000, "13 000 : le point monnaie-données",
         "13 000: the money-data check-up"),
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
    sw, sh = 36 * mm, 13 * mm
    dessiner_soroban(c, x0, y - sh, sw, sh, sb_t,
                     nombre=sb_n if isinstance(sb_n, int) else int(sb_n))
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
    if S == 28:
        y = consigne(c, x0, y,
                     "Complete each one. 50% = ÷ 2, 25% = ÷ 4, "
                     "10% = ÷ 10.",
                     "Complète chaque ligne. 50 % = ÷ 2, 25 % = ÷ 4, "
                     "10 % = ÷ 10.", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_pct"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            if lead:
                text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
                tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_pct {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, fmt(v), 9.5)
            if tail:
                text(c, tx + 15 * mm, yy, tail, "Nunito-Bold", 11.5, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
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
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 10.5, INK)
        zx = cxx + 4 * mm + tw(m, "Nunito-Bold", 10.5) + 4 * mm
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
    rrect(c, x0, y - 7.4 * mm, largeur, 7.4 * mm, 2, fill=HexColor("#FFF7E6"),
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
        text(c, tx3, y - 4.4 * mm, "· homework sheet", "Nunito", 9, OAK_DARK)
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
    for S in (24, 25, 26, 27, 28, 29):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
