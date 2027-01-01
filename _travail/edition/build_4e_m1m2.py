#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — Modules M1 (S1–2 : passerelle ÷, × et décimaux — révision 5e)
et M2 (S3–5 : les MILLIÈMES — décimaux avancés, +/− alignés).
Niveau 10 (G9) — EN : IB MYP 4. Même gabarit que 5e M1/M2 : page
gauche A/B/C/F, page droite D/E/Défi/H. Évaluations /8 en S2 et S5.
Sorobans 8 tiges S1–S2 et S5 (dictée), 7 tiges S3–S4. Millièmes :
0,125 = 0,1 + 0,02 + 0,005 ; compléments à 1 (0,125 + 0,875 = 1) ;
le boulier montre l'entier (125 pour 0,125 — × 1000). Chaque réponse
est CALCULÉE puis vérifiée par assertion (calc : entiers, décimaux,
M = millions, parenthèses).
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
    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Révisions — ÷, × et décimaux",
                       "Review — ÷, × and decimals")
        sp["tiges"] = 8
        sp["ligne"] = ("La table du diviseur et les produits partiels — "
                       "le boulier calcule.",
                       "The divisor's table and partial products — the "
                       "abacus computes.")
        sp["demo"] = 34670370
        assert 3 * 10000000 + 4 * 1000000 + 6 * 100000 + 7 * 10000 \
            + 3 * 100 + 7 * 10 == sp["demo"]
        sp["demo_cap"] = ("34 670 370 : 3 dizaines de millions, 4 "
                          "millions, 6 centaines de mille",
                          "34 670 370: 3 ten-millions, 4 millions, 6 "
                          "hundred-thousands")
        sp["b1"] = [24000350, 70300400, 12000096]
        assert [24 * 1000000 + 350,
                70 * 1000000 + 300000 + 400,
                12 * 1000000 + 96] == sp["b1"]
        sp["mental"] = ["875 ÷ 25", "2 345 × 36", "346 × 27",
                        "0,35 + 0,65", "12 000 − 800", "5M − 2M"]
        sp["ans_c"] = [35, 84420, 9342, 1.0, 11200, 3000000]
        sp["astuce"] = "875 ÷ 25 : table de 25"
        sp["dictee"] = [("trente millions", "Thirty million", 30000000),
                        ("neuf millions", "Nine million", 9000000),
                        ("soixante millions", "Sixty million",
                         60000000),
                        ("quatre-vingt millions", "Eighty million",
                         80000000)]
        sp["p1"] = dict(chip="Problème 1 · Briques de jus",
                        q_en="Each brick holds 0.5 L. How much in 2? "
                             "in 4?",
                        q_fr="Chaque brique contient 0,5 L. Combien "
                             "dans 2 ? dans 4 ?",
                        boxes=(0.5, 2, 4, ""), unite="L")
        sp["p1"]["rows"] = [("2 × 0,5 =", 1.0), ("4 × 0,5 =", 2.0)]
        assert 2 * 0.5 == 1.0 and 4 * 0.5 == 2.0
        sp["aide234"] = [
            "Aide · Help : 875 ÷ 25 · 25 × 35 = 875 : vérifie !",
            "Aide · Help : 2 345 × 36 · 30 puis 6, puis j'ajoute.",
            "Aide · Help : 0,5 + 0,5 = 1 · amis des dixièmes.",
        ]
        sp["problemes"] = [
            ("Division", "875 FCFA en 25 enfants : chacun ?",
             "875 FCFA among 25 children.", "FCFA", 35),
            ("Décimaux", "2,5 L en 5 bouteilles : par bouteille ?",
             "2.5 L into 5 bottles.", "L", 0.5),
            ("Deux étapes", "0,35 + 0,65, puis × 10 ?",
             "0.35 plus 0.65, times 10.", "L", 10.0),
        ]
        assert 875 // 25 == 35 and proche(2.5 / 5, 0.5)
        assert proche((0.35 + 0.65) * 10, 10.0)
        sp["defi"] = ("", "× 25", 875, 35)
        assert 35 * 25 == 875
        sp["h_t1"] = "1 · Refais 875 ÷ 25 et 346 × 27 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("875 ÷ 25", 35), ("346 × 27", 9342),
                    ("936 ÷ 78", 12), ("2 345 × 36", 84420),
                    ("9 600 ÷ 8", 1200), ("96 000 ÷ 8", 12000),
                    ("0,35 + 0,65", 1.0), ("1 − 0,25", 0.75),
                    ("12 000 − 800", 11200), ("3M − 300", 2999700),
                    ("875 × 4", 3500), ("96M − 96", 95999904)]
        sp["h_pb"] = [
            ("Division", "875 FCFA en 25 enfants : chacun ?",
             "875 FCFA among 25 children.", "FCFA", 35),
            ("Division", "9 600 en 8 classes : par classe ?",
             "9 600 sheets into 8 classes.", "feuillets", 1200),
            ("Décimaux", "0,35 L + 0,65 L : plein ?",
             "0.35 L + 0.65 L.", "L", 1.0),
            ("Millions", "5 caisses de 1 000 000 : total ?",
             "5 boxes of 1 000 000.", "feuillets", 5000000),
            ("Facteur manquant", "□ × 27 = 9 342. Quel est le facteur ?",
             "□ × 27 = 9 342. Find the factor.", "facteur", 346),
            ("Décimaux", "1 − 0,25 : reste ?", "1 − 0.25.", "L", 0.75),
            ("Deux étapes", "875 ÷ 25, puis × 2. Combien ?",
             "875 ÷ 25, then × 2.", "FCFA", 70),
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 9342),
            ("Monnaie", "2 345 FCFA, 36 fois : total ?",
             "2 345 FCFA, 36 times.", "FCFA", 84420),
            ("Deux étapes", "96 000 ÷ 8, puis − 800. Combien ?",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
        ]
        assert 9600 // 8 == 1200 and proche(0.35 + 0.65, 1.0)
        assert 5 * 1000000 == 5000000 and 346 * 27 == 9342
        assert 875 // 25 * 2 == 70 and 96000 // 8 - 800 == 11200
        assert 2345 * 36 == 84420
        sp["f"] = [("Je divise avec la table du diviseur.",
                    "I divide with the divisor's table."),
                   ("Je multiplie en produits partiels.",
                    "I multiply with partial products."),
                   ("Je complète les décimaux à 1.",
                    "I complete decimals to 1."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus.")]
    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le point — révisions", "Review — check-up")
        sp["tiges"] = 8
        sp["ligne"] = ("Tout se vérifie : ÷ par ×, décimaux par "
                       "dessins.",
                       "Check everything: ÷ by ×, decimals by drawings.")
        sp["exp"] = "96 000 096 ÷ 8 = 12 000 012 · vérifie par ×"
        assert 96000096 // 8 == 12000012 and 12000012 * 8 == 96000096
        sp["b_mixte"] = [("34 670 370 = 30M + 4M + ", "", 670370),
                         ("96 000 000 ÷ 32 = ", "", 3000000),
                         ("2 345 × 36 = ", "", 84420),
                         ("96 000 ÷ 8 = ", "", 12000)]
        assert 30000000 + 4000000 + 670370 == 34670370
        assert 96000000 // 32 == 3000000 and 2345 * 36 == 84420
        assert 96000 // 8 == 12000
        sp["mental"] = ["96 000 ÷ 8", "346 × 27", "875 ÷ 25",
                        "0,35 + 0,65", "1 − 0,25", "−24 + 30"]
        sp["ans_c"] = [12000, 9342, 35, 1.0, 0.75, 6]
        sp["astuce"] = "÷ : vérifie par ×"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("dix millions", "Ten million", 10000000),
                        ("trente millions", "Thirty million",
                         30000000),
                        ("quatre-vingt millions", "Eighty million",
                         80000000)]
        sp["p1"] = dict(chip="Problème 1 · Navires de feuillets",
                        q_en="Each ship carries 10 000 000 sheets. How "
                             "many in 3? in 5?",
                        q_fr="Chaque navire transporte 10 000 000 "
                             "feuillets. Combien dans 3 ? dans 5 ?",
                        boxes=(10000000, 3, 5, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("3 × 10 000 000 =", 3 * 10000000),
                            ("5 × 10 000 000 =", 5 * 10000000)]
        assert 3 * 10000000 == 30000000 and 5 * 10000000 == 50000000
        sp["aide234"] = [
            "Aide · Help : 30M + 4M + 670 370 · places.",
            "Aide · Help : 32 × 3 = 96 · la table de 32.",
            "Aide · Help : 2 345 × 30, puis × 6.",
        ]
        sp["problemes"] = [
            ("Décomposition", "34 670 370 = 30M + 4M + ?",
             "34 670 370 = 30M + 4M + ?.", "nombre", 670370),
            ("Division", "96 000 000 ÷ 32 : combien ?",
             "96 000 000 ÷ 32.", "feuillets", 3000000),
            ("Deux étapes", "45 × 24, puis − 300. Combien ?",
             "45 × 24, then − 300.", "cartes", 780),
        ]
        assert 34670370 - 34000000 == 670370
        assert 96000000 // 32 == 3000000 and 45 * 24 - 300 == 780
        sp["defi"] = ("", "÷ 8", 12000012, 96000096)
        assert 96000096 // 8 == 12000012
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("96 000 ÷ 5", 19200), ("346 × 27", 9342),
                    ("2 345 × 36", 84420), ("875 ÷ 25", 35),
                    ("120 × 60", 7200), ("0,125 + 0,875", 1.0),
                    ("1 − 0,125", 0.875), ("12 000 − 800", 11200),
                    ("34M − 4M", 30000000), ("672 ÷ 56", 12),
                    ("5 × 1000", 5000), ("45M + 90", 45000090)]
        sp["h_pb"] = [
            ("Décomposition", "20 300 400 = 20M + ?",
             "20 300 400 = 20M + ?.", "nombre", 300400),
            ("Division", "9 600 ÷ 8 : combien ?",
             "9 600 ÷ 8.", "feuillets", 1200),
            ("Décimaux", "0,125 + 0,875 : total ?",
             "0.125 + 0.875.", "L", 1.0),
            ("Grands nombres", "8 dizaines de millions, 8 unités ?",
             "8 DM, 8 ones?", "nombre", 80000008),
            ("Facteur manquant", "□ × 36 = 84 420. Quel est le facteur ?",
             "□ × 36 = 84 420. Find the factor.", "facteur", 2345),
            ("Relatifs", "−24 + 30 : où arrives-tu ?",
             "−24 + 30: where do you land?", "pas", 6),
            ("Deux étapes", "45 × 24, puis − 300. Combien ?",
             "45 × 24, then − 300.", "cartes", 780),
            ("Règle de trois", "3 livres = 15 000 FCFA. Un livre ?",
             "3 books = 15 000 FCFA. One book?", "FCFA", 5000),
            ("Mesures", "Aire d'un rectangle 5 cm × 3 cm ?",
             "Area of a 5 cm × 3 cm rectangle.", "cm", 15),
            ("Deux étapes", "96 000 ÷ 8, puis − 800.",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
        ]
        assert 20300400 - 20000000 == 300400 and 9600 // 8 == 1200
        assert proche(0.125 + 0.875, 1.0)
        assert 80000000 + 8 == 80000008 and 84420 // 36 == 2345
        assert 15000 // 3 == 5000 and 5 * 3 == 15
        assert 45 * 24 - 300 == 780 and 96000 // 8 - 800 == 11200
        sp["f"] = None
        sp["f_tag"] = "Révisions · Review · 1 pt each"
        sp["eval"] = [("875 ÷ 25", 35), ("96 000 ÷ 8", 12000),
                      ("2 345 × 36", 84420), ("12 000 − 800", 11200),
                      ("0,35 + 0,65", 1.0), ("1 − 0,25", 0.75),
                      ("346 × 27", 9342), ("−24 + 30", 6)]
    elif S == 3:
        sp["tag"] = "Module 2 · Décimaux avancés"
        sp["titre"] = ("Les millièmes", "Thousandths")
        sp["tiges"] = 7
        sp["ligne"] = ("0,125 = 1 dixième + 2 centièmes + 5 "
                       "millièmes.",
                       "0.125 = 1 tenth + 2 hundredths + 5 thousandths.")
        sp["b_amis"] = [("0,125 + ", 1.0, "0,875"), ("1 − ", 0.875, "0,125"),
                        ("0,5 + ", 0.625, "0,125"), ("0,25 + ", 0.375,
                                                     "0,125"),
                        ("1 − ", 0.962, "0,038"), ("0,375 + ", 1.0, "0,625")]
        for lead, prod, ans_s in sp["b_amis"]:
            v = float(ans_s.replace(",", "."))
            base = float(lead.replace("+", "").replace("−", "")
                         .strip().replace(",", "."))
            if "−" in lead:
                assert proche(base - v, prod), lead
            else:
                assert proche(base + v, prod), lead
        sp["mental"] = ["0,125 + 0,875", "1 − 0,125", "0,5 + 0,125",
                        "0,25 + 0,25", "0,125 + 0,125", "1 − 0,25"]
        sp["ans_c"] = [1.0, 0.875, 0.625, 0.5, 0.25, 0.75]
        sp["astuce"] = "0,125 : 125 millièmes"
        sp["dictee"] = [("zero virgule cinq", "Zero point five", 0.5),
                        ("zero virgule vingt-cinq",
                         "Zero point twenty-five", 0.25),
                        ("un virgule vingt-cinq",
                         "One point twenty-five", 1.25),
                        ("deux virgule cinq", "Two point five", 2.5)]
        sp["p1"] = dict(chip="Problème 1 · Bouteilles de sirop",
                        q_en="Each bottle holds 0.125 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque bouteille contient 0,125 L. "
                             "Combien dans 4 ? dans 8 ?",
                        boxes=(0.125, 4, 8, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,125 =", 0.5), ("8 × 0,125 =", 1.0)]
        assert 4 * 0.125 == 0.5 and 8 * 0.125 == 1.0
        sp["aide234"] = [
            "Aide · Help : 0,125 = 0,1 + 0,02 + 0,005.",
            "Aide · Help : 4 × 0,125 = 0,5 · millièmes.",
            "Aide · Help : 8 × 0,125 = 1 · huit fois.",
        ]
        sp["problemes"] = [
            ("Millièmes", "0,125 L de sirop, 2 fois : total ?",
             "0.125 L, 2 times.", "L", 0.25),
            ("Complément", "0,875 L ; combien pour 1 L ?",
             "0.875 L; how much for 1 L?", "L", 0.125),
            ("Deux étapes", "0,125 × 4, puis + 0,5 ?",
             "0.125 × 4, then + 0.5.", "L", 1.0),
        ]
        assert proche(0.125 * 2, 0.25) and proche(1 - 0.875, 0.125)
        assert proche(0.125 * 4 + 0.5, 1.0)
        sp["defi"] = ("0,125 + ", "", 1.0, 0.875)
        assert proche(0.125 + 0.875, 1.0)
        sp["h_t1"] = "1 · Récite les millièmes : 0,125."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,125 + 0,875", 1.0), ("1 − 0,125", 0.875),
                    ("0,5 + 0,125", 0.625), ("0,25 + 0,125", 0.375),
                    ("1 − 0,038", 0.962), ("0,375 + 0,625", 1.0),
                    ("0,125 + 0,125", 0.25), ("1 − 0,625", 0.375),
                    ("0,625 + 0,125", 0.75), ("1 − 0,875", 0.125),
                    ("0,875 + 0,125", 1.0), ("0,2 + 0,125", 0.325)]
        sp["h_pb"] = [
            ("Millièmes", "0,125 kg, 4 fois : total ?",
             "0.125 kg, 4 times.", "kg", 0.5),
            ("Complément", "0,962 L ; combien pour 1 L ?",
             "0.962 L; how much for 1 L?", "L", 0.038),
            ("Décomposition", "0,1 + 0,02 + 0,005 : total ?",
             "0.1 + 0.02 + 0.005.", "nombre", 0.125),
            ("Décimaux", "0,25 L, 4 fois : total ?",
             "0.25 L, 4 times.", "L", 1.0),
            ("Manquant", "□ + 0,125 = 1. Quel est le nombre ?",
             "□ + 0.125 = 1. Find the number.", "nombre", 0.875),
            ("Deux étapes", "0,125 × 8, puis − 0,5 ?",
             "0.125 × 8, then − 0.5.", "L", 0.5),
            ("Millièmes", "0,375 + 0,625 : total ?",
             "0.375 + 0.625.", "L", 1.0),
            ("Lecture", "Millièmes de 0,481 : quel chiffre ?",
             "Thousandths of 0.481: which digit?", "chiffre", 1),
            ("Mesure", "0,125 m, 8 fois : total ?",
             "0.125 m, 8 times.", "m", 1.0),
            ("Deux étapes", "1 − 0,5, puis − 0,125 ?",
             "1 − 0.5, then − 0.125.", "L", 0.375),
        ]
        assert proche(0.125 * 4, 0.5) and proche(1 - 0.962, 0.038)
        assert proche(0.1 + 0.02 + 0.005, 0.125)
        assert proche(0.25 * 4, 1.0) and proche(1 - 0.125, 0.875)
        assert proche(0.125 * 8 - 0.5, 0.5)
        assert proche(0.375 + 0.625, 1.0) and proche(0.125 * 8, 1.0)
        assert proche(1 - 0.5 - 0.125, 0.375)
        sp["f"] = [("Je lis 0,125 à voix haute.",
                    "I read 0.125 aloud."),
                   ("Je sais ce qu'est un millième.",
                    "I know one thousandth."),
                   ("Je décompose 0,481.",
                    "I decompose 0.481."),
                   ("Je montre 125 pour 0,125.",
                    "I show 125 for 0.125.")]
    elif S == 4:
        sp["tag"] = "Module 2 · Décimaux avancés"
        sp["titre"] = ("Millièmes — + et −", "Thousandths — + and −")
        sp["tiges"] = 7
        sp["ligne"] = ("J'aligne les virgules, puis j'ajoute — "
                       "millièmes aussi.",
                       "Line up the commas, then add — thousandths "
                       "too.")
        sp["b_add"] = [("0,125 + 0,250 =", 0.375),
                       ("1 − 0,125 =", 0.875),
                       ("0,5 + 0,125 =", 0.625),
                       ("2 − 1,125 =", 0.875),
                       ("0,375 + 0,625 =", 1.0),
                       ("1,5 − 0,125 =", 1.375)]
        assert proche(0.125 + 0.250, 0.375)
        assert proche(1 - 0.125, 0.875) and proche(0.5 + 0.125, 0.625)
        assert proche(2 - 1.125, 0.875)
        assert proche(0.375 + 0.625, 1.0)
        assert proche(1.5 - 0.125, 1.375)
        sp["mental"] = ["0,125 + 0,375", "0,375 + 0,625", "1 − 0,875",
                        "1,5 − 0,125", "2 − 1,375", "0,625 + 0,375"]
        sp["ans_c"] = [0.5, 1.0, 0.125, 1.375, 0.625, 1.0]
        sp["astuce"] = "aligne les virgules !"
        sp["dictee"] = [("un quart", "One quarter", 0.25),
                        ("trois quarts", "Three quarters", 0.75),
                        ("un virgule vingt-cinq",
                         "One point twenty-five", 1.25),
                        ("cinq virgule cinq", "Five point five", 5.5)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0.375 L. How much in 2? "
                             "in 4?",
                        q_fr="Chaque verre contient 0,375 L. Combien "
                             "dans 2 ? dans 4 ?",
                        boxes=(0.375, 2, 4, ""), unite="L")
        sp["p1"]["rows"] = [("2 × 0,375 =", 0.75), ("4 × 0,375 =", 1.5)]
        assert 2 * 0.375 == 0.75 and 4 * 0.375 == 1.5
        sp["aide234"] = [
            "Aide · Help : 0,125 + 0,875 = 1 · amis des millièmes.",
            "Aide · Help : 1 − 0,125 = 0,875 · complément.",
            "Aide · Help : 0,375 × 4 = 1,5 · millièmes.",
        ]
        sp["problemes"] = [
            ("Complément", "1 − 0,125 : reste ?",
             "1 − 0.125.", "L", 0.875),
            ("Mesure", "0,125 kg + 0,875 kg : total ?",
             "0.125 kg + 0.875 kg.", "kg", 1.0),
            ("Deux étapes", "1 − 0,25, puis − 0,125 ?",
             "1 − 0.25, then − 0.125.", "L", 0.625),
        ]
        assert proche(1 - 0.125, 0.875)
        assert proche(0.125 + 0.875, 1.0)
        assert proche(1 - 0.25 - 0.125, 0.625)
        sp["defi"] = ("1 − ", "", 0.875, 0.125)
        assert proche(1 - 0.125, 0.875)
        sp["h_t1"] = "1 · Refais 0,125 + 0,250 au brouillon."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,125 + 0,250", 0.375), ("1 − 0,125", 0.875),
                    ("0,375 + 0,625", 1.0), ("2 − 1,125", 0.875),
                    ("0,5 + 0,125", 0.625), ("1,5 − 0,125", 1.375),
                    ("0,125 + 0,375", 0.5), ("1 − 0,375", 0.625),
                    ("0,625 + 0,375", 1.0), ("2 − 1,375", 0.625),
                    ("0,875 + 0,125", 1.0), ("1 − 0,962", 0.038)]
        sp["h_pb"] = [
            ("Complément", "1 − 0,125 : reste ?",
             "1 − 0.125.", "L", 0.875),
            ("Mesure", "0,125 kg + 0,875 kg : total ?",
             "0.125 kg + 0.875 kg.", "kg", 1.0),
            ("Décimaux", "0,250 + 0,375 : total ?",
             "0.250 + 0.375.", "L", 0.625),
            ("Manquant", "□ + 0,375 = 1. Quel est le nombre ?",
             "□ + 0.375 = 1. Find the number.", "nombre", 0.625),
            ("Deux étapes", "1 − 0,375, puis − 0,125 ?",
             "1 − 0.375, then − 0.125.", "L", 0.5),
            ("Millièmes", "0,125 L, 8 fois : total ?",
             "0.125 L, 8 times.", "L", 1.0),
            ("Mesure", "2 kg − 1,125 kg : reste ?",
             "2 kg − 1.125 kg.", "kg", 0.875),
            ("Décimaux", "1,5 − 0,375 : reste ?",
             "1.5 − 0.375.", "L", 1.125),
            ("Complément", "0,875 + 0,125 : total ?",
             "0.875 + 0.125.", "L", 1.0),
            ("Deux étapes", "0,125 × 4, puis − 0,375 ?",
             "0.125 × 4, then − 0.375.", "L", 0.125),
        ]
        assert proche(1 - 0.125, 0.875) and proche(0.125 + 0.875, 1.0)
        assert proche(0.250 + 0.375, 0.625)
        assert proche(1 - 0.375, 0.625)
        assert proche(1 - 0.375 - 0.125, 0.5)
        assert proche(0.125 * 8, 1.0) and proche(2 - 1.125, 0.875)
        assert proche(1.5 - 0.375, 1.125)
        assert proche(0.125 * 4 - 0.375, 0.125)
        sp["f"] = [("J'aligne les virgules avant d'ajouter.",
                    "I line up commas before adding."),
                   ("Je complète les millièmes à 1.",
                    "I complete thousandths to 1."),
                   ("Je pose 0,125 + 0,250.",
                    "I set 0.125 + 0.250."),
                   ("Je vérifie par la complémentaire.",
                    "I check with complements.")]
    elif S == 5:
        sp["tag"] = "Module 2 · Décimaux avancés"
        sp["titre"] = ("Le point — les millièmes",
                       "Review — thousandths")
        sp["tiges"] = 8
        sp["ligne"] = ("Millièmes, compléments à 1 : tout se "
                       "vérifie.",
                       "Thousandths, complements to 1: check "
                       "everything.")
        sp["exp"] = "0,125 = 0,1 + 0,02 + 0,005"
        assert proche(0.1 + 0.02 + 0.005, 0.125)
        sp["b_mixte"] = [("0,1 + 0,02 + 0,005 = ", "", 0.125),
                         ("1 − 0,125 = ", "", 0.875),
                         ("Millièmes de 0,481 : ", "", 1),
                         ("0,125 + 0,875 = ", "", 1.0)]
        assert proche(0.1 + 0.02 + 0.005, 0.125)
        assert proche(1 - 0.125, 0.875) and proche(0.125 + 0.875, 1.0)
        sp["mental"] = ["1 − 0,125", "96 000 ÷ 8", "2 345 × 36",
                        "0,5 + 0,125", "5 × 1000", "0,25 + 0,75"]
        sp["ans_c"] = [0.875, 12000, 84420, 0.625, 5000, 1.0]
        sp["astuce"] = "lis de gauche à droite"
        sp["dictee"] = [("zero virgule cinq", "Zero point five", 0.5),
                        ("un virgule vingt-cinq",
                         "One point twenty-five", 1.25),
                        ("deux virgule cinq", "Two point five", 2.5),
                        ("un million", "One million", 1000000)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="Each bag holds 250 000 beads. How many "
                             "in 2? in 4?",
                        q_fr="Chaque sac contient 250 000 billes. "
                             "Combien dans 2 ? dans 4 ?",
                        boxes=(250000, 2, 4, ""), unite="billes")
        sp["p1"]["rows"] = [("2 × 250 000 =", 500000),
                            ("4 × 250 000 =", 1000000)]
        assert 2 * 250000 == 500000 and 4 * 250000 == 1000000
        sp["aide234"] = [
            "Aide · Help : 0,125 = 1 d + 2 c + 5 m.",
            "Aide · Help : 96 000 ÷ 8 = 12 000.",
            "Aide · Help : 250 000 + 250 000 · le double.",
        ]
        sp["problemes"] = [
            ("Décimaux", "1 − 0,125 : reste ?",
             "1 − 0.125.", "L", 0.875),
            ("Division", "96 000 000 ÷ 32 : combien ?",
             "96 000 000 ÷ 32.", "feuillets", 3000000),
            ("Deux étapes", "0,125 × 8, puis − 0,5 ?",
             "0.125 × 8, then − 0.5.", "L", 0.5),
        ]
        assert proche(1 - 0.125, 0.875)
        assert 96000000 // 32 == 3000000
        assert proche(0.125 * 8 - 0.5, 0.5)
        sp["defi"] = ("", "× 1000", 5000, 5)
        assert 5 * 1000 == 5000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,125 + 0,875", 1.0), ("1 − 0,125", 0.875),
                    ("0,5 + 0,125", 0.625), ("0,25 + 0,125", 0.375),
                    ("0,375 + 0,625", 1.0), ("1 − 0,875", 0.125),
                    ("96 000 ÷ 8", 12000), ("2 345 × 36", 84420),
                    ("12 000 − 800", 11200), ("5 × 1000", 5000),
                    ("346 × 27", 9342), ("96M − 96", 95999904)]
        sp["h_pb"] = [
            ("Décimaux", "1 − 0,125 : reste ?",
             "1 − 0.125.", "L", 0.875),
            ("Décomposition", "0,1 + 0,02 + 0,005 : total ?",
             "0.1 + 0.02 + 0.005.", "nombre", 0.125),
            ("Division", "96 000 000 ÷ 32 : combien ?",
             "96 000 000 ÷ 32.", "feuillets", 3000000),
            ("Manquant", "□ + 0,125 = 1. Quel est le nombre ?",
             "□ + 0.125 = 1. Find the number.", "nombre", 0.875),
            ("Deux étapes", "0,125 × 8, puis − 0,5 ?",
             "0.125 × 8, then − 0.5.", "L", 0.5),
            ("Grands nombres", "5 dizaines de millions et 4M ?",
             "5 DM and 4M?", "nombre", 54000000),
            ("Règle de trois", "3 livres = 15 000 FCFA. 5 livres ?",
             "3 books = 15 000 FCFA. 5 books?", "FCFA", 25000),
            ("Mesures", "5 kg en g : combien ?",
             "5 kg in g.", "g", 5000),
            ("Décimaux", "0,375 + 0,625 : total ?",
             "0.375 + 0.625.", "L", 1.0),
            ("Deux étapes", "45 × 24, puis − 300. Combien ?",
             "45 × 24, then − 300.", "cartes", 780),
        ]
        assert proche(1 - 0.125, 0.875)
        assert proche(0.1 + 0.02 + 0.005, 0.125)
        assert 96000000 // 32 == 3000000
        assert proche(0.125 * 8 - 0.5, 0.5)
        assert 50000000 + 4000000 == 54000000
        assert 15000 // 3 * 5 == 25000 and 5 * 1000 == 5000
        assert proche(0.375 + 0.625, 1.0) and 45 * 24 - 300 == 780
        sp["f"] = None
        sp["f_tag"] = "Millièmes · Thousandths · 1 pt each"
        sp["eval"] = [("1 − 0,125", 0.875), ("0,5 + 0,125", 0.625),
                      ("0,25 + 0,75", 1.0), ("96 000 ÷ 8", 12000),
                      ("2 345 × 36", 84420), ("5 × 1000", 5000),
                      ("12 000 − 800", 11200), ("875 ÷ 25", 35)]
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
                     "Eight rods, from tens of millions to ones. Read "
                     "left to right.",
                     "Huit tiges, des dizaines de millions aux unités. "
                     "Lis de gauche à droite.", largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 62 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 8, nombre=sp["demo"],
                         fleches=True)
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap S1"
        text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 11.2 * mm
    elif S == 2:
        y = consigne(c, x0, y,
                     "Quick recall before the check-up: divide, check "
                     "by ×!",
                     "Rappel rapide avant le bilan : diviser, vérifier "
                     "par × !", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 50 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 8,
                         nombre=96000096)
        tx = x0 + sw + 14 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 10.5,
             INK)
        assert tx + tw(sp["exp"], "Nunito-ExtraBold", 10.5) < x1 \
            - 4 * mm, "exp S2 trop large"
        text(c, tx, y - 11.2 * mm, "96 000 096 ÷ 8 = 12 000 012: check "
             "by multiplying", "Nunito", 8.8, OAK_DARK)
        y -= hc + 3.0 * mm
    elif S == 3:
        y = consigne(c, x0, y,
                     "One more decimal place: the thousandths! "
                     "0,001 = one thousandth.",
                     "Une place décimale de plus : les millièmes ! "
                     "0,001 = un millième.", largeur, taille=11.5)
        y -= 1.0 * mm
        tw5 = (largeur - 6 * mm) / 2
        cartes = [("Places décimales · Decimal places",
                   "0,1 d · 0,01 c · 0,001 m"),
                  ("Un millième · One thousandth",
                   "0,125 = 0,1 + 0,02 + 0,005")]
        for k, (tit, pairs) in enumerate(cartes):
            cx = x0 + k * (tw5 + 6 * mm)
            rrect(c, cx, y - 14 * mm, tw5, 14 * mm, 2, fill=ACC_P)
            text(c, cx + 4 * mm, y - 5.2 * mm, tit, "Nunito-Bold", 9.5,
                 OAK_DARK)
            text(c, cx + 4 * mm, y - 11.2 * mm, pairs,
                 "Nunito-ExtraBold", 11.5, INK)
        y -= 16.4 * mm
        sw, sh = 30 * mm, 13 * mm
        dessiner_soroban(c, x0, y - sh, sw, sh, 3, nombre=125)
        dx = x0 + sw + 4 * mm
        text(c, dx, y - 5.4 * mm,
             "0,125 × 1000 = 125 : le boulier montre 125",
             "Nunito-ExtraBold", 11.5, INK)
        text(c, dx, y - 9.8 * mm,
             "0.125 × 1000 = 125: the abacus shows 125", "Nunito", 9,
             OAK_DARK)
        y -= 14.4 * mm
    elif S == 4:
        y = consigne(c, x0, y,
                     "Line up the commas — thousandths under "
                     "thousandths — then add.",
                     "J'aligne les virgules — millièmes sous "
                     "millièmes — puis j'ajoute.", largeur, taille=11.5)
        y -= 1.0 * mm
        tw5 = (largeur - 6 * mm) / 2
        cartes = [("J'aligne les virgules · Line up commas",
                   "0,125 + 0,250 = 0,375"),
                  ("Complément à 1 · Complement to 1",
                   "0,125 + 0,875 = 1")]
        for k, (tit, pairs) in enumerate(cartes):
            cx = x0 + k * (tw5 + 6 * mm)
            rrect(c, cx, y - 14 * mm, tw5, 14 * mm, 2, fill=ACC_P)
            text(c, cx + 4 * mm, y - 5.2 * mm, tit, "Nunito-Bold", 9.5,
                 OAK_DARK)
            text(c, cx + 4 * mm, y - 11.2 * mm, pairs,
                 "Nunito-ExtraBold", 11.5, INK)
        y -= 16.4 * mm
        sw, sh = 30 * mm, 13 * mm
        dessiner_soroban(c, x0, y - sh, sw, sh, 3, nombre=875)
        dx = x0 + sw + 4 * mm
        text(c, dx, y - 5.4 * mm,
             "1 − 0,125 = 0,875 : montre 875 millièmes",
             "Nunito-ExtraBold", 11.5, INK)
        text(c, dx, y - 9.8 * mm,
             "1 − 0.125 = 0.875: show 875 thousandths", "Nunito", 9,
             OAK_DARK)
        y -= 14.4 * mm
    elif S == 5:
        y = consigne(c, x0, y,
                     "Quick recall before the check-up: read, decompose, "
                     "complete!",
                     "Rappel rapide avant le bilan : lire, décomposer, "
                     "compléter !", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 30 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 3,
                         nombre=125)
        tx = x0 + sw + 14 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 10.5,
             INK)
        assert tx + tw(sp["exp"], "Nunito-ExtraBold", 10.5) < x1 \
            - 4 * mm, "exp S5 trop large"
        text(c, tx, y - 11.2 * mm, "0.125 = 1 tenth, 2 hundredths, 5 "
             "thousandths", "Nunito", 8.8, OAK_DARK)
        y -= hc + 3.0 * mm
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
    if S == 1:
        y = consigne(c, x0, y,
                     "Read each abacus — eight rods! Write the number.",
                     "Lis chaque boulier — huit tiges ! Écris le nombre.",
                     largeur, taille=11)
        y -= 1.4 * mm
        sb_h2, sb_w2 = 12 * mm, 58 * mm
        col_w = largeur / 3
        y_sor2 = y - sb_h2
        for i, v in enumerate(sp["b1"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w2) / 2
            dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 8, nombre=v)
            boite_reponse_centree(c, cx + col_w / 2, y_sor2 - 11.6 * mm,
                                  20 * mm, 8.5 * mm)
            if corrige:
                rep(c, cx + col_w / 2, y_sor2 - 8.7 * mm, fmt(v), 10)
        y = y_sor2 - 11.6 * mm - 8.5 * mm - 1.2 * mm
    elif S in (2, 5):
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
    elif S == 3:
        y = consigne(c, x0, y,
                     "Write the missing number. Think thousandths!",
                     "Écris le nombre manquant. Pense millièmes !",
                     largeur, taille=11)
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
    elif S == 4:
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
    for S in (1, 2, 3, 4, 5):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
