#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
5e — Modules M9 (S24–26 : les problèmes — deux étapes, règle de trois,
bilan) et M10 (S27–29 : les mesures — périmètre et aire du rectangle,
conversions, bilan). Niveau 9 (G8) — EN : IB MYP 3. Soroban 8 tiges ;
le rectangle se dessine, les conversions s'expriment en ×10, ×100,
×1000. Évaluations /8 en S26 et S29.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "5e")
os.makedirs(OUT, exist_ok=True)
W, H = 210 * mm, 297 * mm
NIV = 9
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
FOOT = "Abacus · Livre de l'élève · 5e — AICB · Oak International School"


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


def hval(t):
    """Valeur d'un terme : accepte '1M' (= 1 000 000), espaces."""
    t = t.strip()
    if t.endswith("M"):
        digits = "".join(ch for ch in t[:-1] if ch.isdigit())
        return int(digits) * 1000000
    digits = "".join(ch for ch in t if ch.isdigit())
    return int(digits)


def tval(t):
    """Valeur d'un terme décimal : '0,35' -> 0.35 (virgule FR)."""
    t = t.strip()
    neg = t.startswith("\u2212")
    if neg:
        t = t[1:].strip()
    if "," not in t:
        return -float(hval(t)) if neg else float(hval(t))
    ent, dec = t.split(",")
    d_ent = "".join(ch for ch in ent if ch.isdigit()) or "0"
    d_dec = "".join(ch for ch in dec if ch.isdigit())
    v = int(d_ent) + (int(d_dec) / 10 ** len(d_dec) if d_dec else 0.0)
    return -v if neg else v


def carte_page_local(c, page_gauche, sp):
    """Fond de page 5e (paramètre footer du kit)."""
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
        sp["tag"] = "Module 9 · Problèmes"
        sp["titre"] = ("Problèmes — deux étapes",
                       "Word problems — two steps")
        sp["tiges"] = 8
        sp["ligne"] = ("Un problème = deux étapes : je calcule, puis "
                       "je continue.",
                       "A problem = two steps: compute, then carry on.")
        sp["exp"] = "45 × 24 − 300 = 780"
        assert 45 * 24 - 300 == 780
        sp["exp_sous"] = "two steps: × first, then − 300"
        sp["exp_sor"] = 780
        sp["b_mixte"] = [("12 × 4 + 800 =", "", 848),
                         ("60 ÷ 4 + 25 =", "", 40),
                         ("45 × 24 − 300 =", "", 780),
                         ("360 ÷ 6 − 35 =", "", 25)]
        assert 12 * 4 + 800 == 848
        assert 60 // 4 + 25 == 40
        assert 45 * 24 - 300 == 780
        assert 360 // 6 - 35 == 25
        sp["mental"] = ["12 × 4", "60 ÷ 4", "45 × 2", "96 ÷ 8",
                        "360 ÷ 6", "24 × 6"]
        sp["ans_c"] = [48, 15, 90, 12, 60, 144]
        assert sp["ans_c"] == [12 * 4, 60 // 4, 45 * 2, 96 // 8,
                               360 // 6, 24 * 6]
        sp["astuce"] = "une étape à la fois"
        sp["dictee"] = [("quarante-cinq", "Forty-five", 45),
                        ("douze mille", "Twelve thousand", 12000),
                        ("cent mille", "Hundred thousand", 100000),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="Each carton holds 24 pencils. How many in "
                             "4? in 6?",
                        q_fr="Chaque carton contient 24 crayons. Combien "
                             "dans 4 ? dans 6 ?",
                        boxes=(24, 4, 6, "crayons"),
                        unite="crayons")
        sp["p1"]["rows"] = [("4 × 24 =", 96), ("6 × 24 =", 144)]
        assert 4 * 24 == 96 and 6 * 24 == 144
        sp["aide234"] = [
            "Aide · Help : 45 × 24 d'abord = 1 080.",
            "Aide · Help : puis − 300 = 780.",
            "Aide · Help : 96 ÷ 8 = 12, puis × 25.",
        ]
        sp["problemes"] = [
            ("Deux étapes", "45 cartons de 24 crayons, puis − 300 ?",
             "45 cartons of 24 pencils, then − 300.", "crayons",
             45 * 24 - 300),
            ("Partage", "12 000 FCFA en 3 parts égales ?",
             "12 000 FCFA in 3 equal shares.", "FCFA", 12000 // 3),
            ("Deux étapes", "96 ÷ 8, puis × 25 ?",
             "96 ÷ 8, then × 25.", "perles", 96 // 8 * 25),
        ]
        assert 12000 // 3 == 4000
        assert 96 // 8 * 25 == 300
        sp["defi"] = ("1080 − ", "", 780, 300)
        assert 1080 - 300 == 780
        sp["h_t1"] = "1 · Refais 45 × 24 − 300 en deux étapes."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("12 × 4 + 800", 848), ("45 × 2 − 50", 40),
                    ("60 ÷ 4 + 25", 40), ("360 ÷ 6 − 35", 25),
                    ("96 ÷ 8 + 400", 412), ("24 × 4 + 100", 196),
                    ("50 ÷ 5 + 90", 100), ("72 ÷ 8 + 51", 60),
                    ("63 ÷ 9 + 93", 100), ("45 × 24", 1080),
                    ("1080 − 300", 780), ("24 × 6", 144)]
        sp["h_pb"] = [
            ("Deux étapes", "45 cartons de 24 crayons, puis − 300 ?",
             "45 cartons of 24, then − 300.", "crayons", 780),
            ("Partage", "12 000 FCFA en 3 parts égales ?",
             "12 000 FCFA in 3 shares.", "FCFA", 4000),
            ("Deux étapes", "96 ÷ 8, puis × 25 ?",
             "96 ÷ 8, then × 25.", "perles", 300),
            ("Deux étapes", "45 × 2, puis − 50 ?",
             "45 × 2, then − 50.", "perles", 40),
            ("Facteur manquant", "□ × 24 = 1 080 : facteur ?",
             "□ × 24 = 1 080.", "facteur", 45),
            ("Deux étapes", "360 ÷ 6, puis − 35 ?",
             "360 ÷ 6, then − 35.", "craies", 25),
            ("Comparaison", "2 fois les 6 000 billes d'Ali.",
             "2 times 6 000 marbles.", "billes", 12000),
            ("Deux étapes", "24 × 6, puis + 100 ?",
             "24 × 6, then + 100.", "crayons", 244),
            ("Manquant", "□ + 800 = 848. Quel est le nombre ?",
             "□ + 800 = 848. Find it.", "nombre", 32),
            ("Deux étapes", "63 ÷ 9, puis + 93 ?",
             "63 ÷ 9, then + 93.", "perles", 100),
        ]
        assert 45 * 2 - 50 == 40
        assert 24 * 6 + 100 == 244
        assert 63 // 9 + 93 == 100
        sp["f"] = [("Je lis le problème deux fois.",
                    "I read the problem twice."),
                   ("Je pose chaque étape.",
                    "I write every step."),
                   ("Je vérifie mon résultat.",
                    "I check my answer."),
                   ("Je réponds à la question.",
                    "I answer the question.")]
    elif S == 25:
        sp["tag"] = "Module 9 · Problèmes"
        sp["titre"] = ("La règle de trois", "The rule of three")
        sp["tiges"] = 8
        sp["ligne"] = ("Le prix d'un d'abord : je divise, puis je "
                       "multiplie.",
                       "Unit price first: divide, then multiply.")
        sp["exp"] = "15 000 ÷ 3 × 5 = 25 000"
        assert 15000 // 3 * 5 == 25000
        sp["exp_sous"] = "unit price: 15 000 ÷ 3 = 5 000, then × 5"
        sp["exp_sor"] = 25000
        sp["b_mixte"] = [("15 000 ÷ 3 =", "", 5000),
                         ("5000 × 5 =", "", 25000),
                         ("24 000 ÷ 6 =", "", 4000),
                         ("4000 × 8 =", "", 32000)]
        assert 15000 // 3 == 5000
        assert 5000 * 5 == 25000
        assert 24000 // 6 == 4000
        assert 4000 * 8 == 32000
        sp["mental"] = ["15 000 ÷ 3", "24 000 ÷ 6", "5000 × 5",
                        "18 000 ÷ 3", "36 000 ÷ 4", "6000 × 4"]
        sp["ans_c"] = [5000, 4000, 25000, 6000, 9000, 24000]
        assert sp["ans_c"] == [15000 // 3, 24000 // 6, 5000 * 5,
                               18000 // 3, 36000 // 4, 6000 * 4]
        sp["astuce"] = "prix d'un, puis ×"
        sp["dictee"] = [("cinq mille", "Five thousand", 5000),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000),
                        ("quatre mille", "Four thousand", 4000),
                        ("trente-deux mille", "Thirty-two thousand",
                         32000)]
        sp["p1"] = dict(chip="Problème 1 · Livres",
                        q_en="3 books cost 15 000 FCFA. One book? And 5 "
                             "books?",
                        q_fr="3 livres coûtent 15 000 FCFA. Un livre ? Et "
                             "5 livres ?",
                        boxes=(15000, 3, 5, "FCFA"),
                        unite="FCFA")
        sp["p1"]["rows"] = [("15 000 ÷ 3 =", 5000), ("5000 × 5 =",
                                                     25000)]
        assert 15000 // 3 == 5000 and 5000 * 5 == 25000
        sp["aide234"] = [
            "Aide · Help : 15 000 ÷ 3 = 5 000 le livre.",
            "Aide · Help : 5 000 × 5 = 25 000.",
            "Aide · Help : 24 000 ÷ 6 = 4 000, puis × 8.",
        ]
        sp["problemes"] = [
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000 FCFA. And 5?", "FCFA", 25000),
            ("Règle de trois", "6 perles coûtent 24 000 FCFA. Et 8 ?",
             "6 beads cost 24 000 FCFA. And 8?", "FCFA", 32000),
            ("Partage", "36 000 FCFA en 4 parts égales ?",
             "36 000 FCFA in 4 equal shares.", "FCFA", 9000),
        ]
        assert 24000 // 6 * 8 == 32000
        assert 36000 // 4 == 9000
        sp["defi"] = ("", "× 5", 25000, 5000)
        assert 5000 * 5 == 25000
        sp["h_t1"] = "1 · Trouve le prix d'un, puis multiplie."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("15 000 ÷ 3", 5000), ("5000 × 5", 25000),
                    ("24 000 ÷ 6", 4000), ("4000 × 8", 32000),
                    ("18 000 ÷ 3", 6000), ("6000 × 4", 24000),
                    ("36 000 ÷ 4", 9000), ("9000 × 5", 45000),
                    ("25 000 ÷ 5", 5000), ("5000 × 9", 45000),
                    ("12 000 ÷ 4", 3000), ("3000 × 7", 21000)]
        sp["h_pb"] = [
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
            ("Règle de trois", "6 perles coûtent 24 000 FCFA. Et 8 ?",
             "6 beads cost 24 000. And 8?", "FCFA", 32000),
            ("Partage", "36 000 FCFA en 4 parts égales ?",
             "36 000 FCFA in 4 shares.", "FCFA", 9000),
            ("Règle de trois", "18 000 FCFA pour 3 cahiers. Et 4 ?",
             "18 000 for 3 books. And 4?", "FCFA", 24000),
            ("Facteur manquant", "□ × 5 = 25 000 : facteur ?",
             "□ × 5 = 25 000.", "facteur", 5000),
            ("Règle de trois", "45 000 FCFA pour 9 paniers. Et 5 ?",
             "45 000 for 9 baskets. And 5?", "FCFA", 25000),
            ("Partage", "25 000 FCFA en 5 parts égales ?",
             "25 000 FCFA in 5 shares.", "FCFA", 5000),
            ("Comparaison", "2 fois les 12 000 billes d'Ali.",
             "2 times 12 000 marbles.", "billes", 24000),
            ("Deux étapes", "12 000 ÷ 4, puis × 7 ?",
             "12 000 ÷ 4, then × 7.", "perles", 21000),
            ("Manquant", "□ × 4 = 32 000. Le nombre ?",
             "□ × 4 = 32 000. Find it.", "nombre", 8000),
        ]
        assert 18000 // 3 * 4 == 24000
        assert 45000 // 9 * 5 == 25000
        assert 12000 // 4 * 7 == 21000
        assert 8000 * 4 == 32000
        sp["f"] = [("Je cherche le prix d'un.",
                    "I find the unit price."),
                   ("Je divise, puis je multiplie.",
                    "I divide, then multiply."),
                   ("Je vérifie ma règle de trois.",
                    "I check my rule of three."),
                   ("Je réponds avec l'unité.",
                    "I answer with the unit.")]
    elif S == 26:
        sp["tag"] = "Module 9 · Problèmes"
        sp["titre"] = ("Le point — les problèmes",
                       "Review — word problems")
        sp["tiges"] = 8
        sp["ligne"] = ("Deux étapes, règle de trois : je pose chaque "
                       "étape.",
                       "Two steps, rule of three: I write every step.")
        sp["exp"] = "45 × 24 − 300 = 780"
        assert 45 * 24 - 300 == 780
        sp["exp_sous"] = "two steps: × first, then − 300"
        sp["exp_sor"] = 780
        sp["b_mixte"] = [("45 × 24 − 300 =", "", 780),
                         ("15 000 ÷ 3 × 5 =", "", 25000),
                         ("2 × (5 + 3) =", "", 16),
                         ("7 × 1000 =", "", 7000)]
        assert 45 * 24 - 300 == 780
        assert 15000 // 3 * 5 == 25000
        assert 2 * (5 + 3) == 16
        assert 7 * 1000 == 7000
        sp["mental"] = ["45 × 24", "1080 − 300", "15 000 ÷ 3",
                        "5000 × 5", "12 × 4", "60 ÷ 4"]
        sp["ans_c"] = [1080, 780, 5000, 25000, 48, 15]
        assert sp["ans_c"] == [45 * 24, 780, 15000 // 3, 5000 * 5,
                               12 * 4, 60 // 4]
        sp["astuce"] = "une étape à la fois"
        sp["dictee"] = [("onze mille", "Eleven thousand", 11000),
                        ("sept cents", "Seven hundred", 700),
                        ("sept mille", "Seven thousand", 7000),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="Each carton holds 24 pencils. How many in "
                             "4? in 5?",
                        q_fr="Chaque carton contient 24 crayons. Combien "
                             "dans 4 ? dans 5 ?",
                        boxes=(24, 4, 5, "crayons"),
                        unite="crayons")
        sp["p1"]["rows"] = [("4 × 24 =", 96), ("5 × 24 =", 120)]
        assert 4 * 24 == 96 and 5 * 24 == 120
        sp["aide234"] = [
            "Aide · Help : 45 × 24 = 1 080, puis − 300.",
            "Aide · Help : 15 000 ÷ 3 = 5 000, puis × 5.",
            "Aide · Help : 96 ÷ 8 = 12, puis × 25.",
        ]
        sp["problemes"] = [
            ("Deux étapes", "45 cartons de 24 crayons, puis − 300 ?",
             "45 cartons of 24 pencils, then − 300.", "crayons", 780),
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000 FCFA. And 5?", "FCFA", 25000),
            ("Deux étapes", "96 ÷ 8, puis × 25 ?",
             "96 ÷ 8, then × 25.", "perles", 300),
        ]
        sp["defi"] = ("", "× 24", 1080, 45)
        assert 45 * 24 == 1080
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 × 24", 1080), ("1080 − 300", 780),
                    ("15 000 ÷ 3", 5000), ("5000 × 5", 25000),
                    ("2 × (5 + 3)", 16), ("7 × 1000", 7000),
                    ("12 × 4 + 800", 848), ("60 ÷ 4 + 25", 40),
                    ("24 × 6", 144), ("360 ÷ 6 − 35", 25),
                    ("45 × 2", 90), ("96 ÷ 8 + 400", 412)]
        sp["h_pb"] = [
            ("Deux étapes", "45 cartons de 24 crayons, puis − 300 ?",
             "45 cartons of 24, then − 300.", "crayons", 780),
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
            ("Deux étapes", "96 ÷ 8, puis × 25 ?",
             "96 ÷ 8, then × 25.", "perles", 300),
            ("Partage", "12 000 FCFA en 3 parts égales ?",
             "12 000 FCFA in 3 shares.", "FCFA", 4000),
            ("Facteur manquant", "□ × 24 = 1 080 : facteur ?",
             "□ × 24 = 1 080.", "facteur", 45),
            ("Deux étapes", "360 ÷ 6, puis − 35 ?",
             "360 ÷ 6, then − 35.", "craies", 25),
            ("Comparaison", "2 fois les 6 000 billes d'Ali.",
             "2 times 6 000 marbles.", "billes", 12000),
            ("Deux étapes", "24 × 6, puis + 100 ?",
             "24 × 6, then + 100.", "crayons", 244),
            ("Manquant", "□ + 800 = 848. Le nombre ?",
             "□ + 800 = 848. Find it.", "nombre", 32),
            ("Deux étapes", "63 ÷ 9, puis + 93 ?",
             "63 ÷ 9, then + 93.", "perles", 100),
        ]
        sp["f"] = None
        sp["f_tag"] = "Problèmes · Word problems · 1 pt each"
        sp["eval"] = [("45 × 24", 1080), ("1080 − 300", 780),
                      ("15 000 ÷ 3", 5000), ("5000 × 5", 25000),
                      ("12 × 4 + 800", 848), ("60 ÷ 4 + 25", 40),
                      ("2 × (5 + 3)", 16), ("360 ÷ 6", 60)]
    elif S == 27:
        sp["tag"] = "Module 10 · Mesures"
        sp["titre"] = ("Périmètre et aire", "Perimeter and area")
        sp["tiges"] = 8
        sp["ligne"] = ("Aire = L × l ; périmètre = 2 × (L + l) — le "
                       "rectangle.",
                       "Area = L × l; perimeter = 2 × (L + l) — the "
                       "rectangle.")
        sp["b_mixte"] = [("2 × (5 + 3) =", "", 16), ("5 × 3 =", "", 15),
                         ("2 × (8 + 2) =", "", 20), ("8 × 2 =", "", 16)]
        assert 2 * (5 + 3) == 16
        assert 5 * 3 == 15
        assert 2 * (8 + 2) == 20
        assert 8 * 2 == 16
        sp["mental"] = ["5 × 3", "2 × (5 + 3)", "8 × 2", "2 × (8 + 2)",
                        "7 × 4", "2 × (7 + 4)"]
        sp["ans_c"] = [15, 16, 16, 20, 28, 22]
        assert sp["ans_c"] == [15, 16, 16, 20, 28, 22]
        sp["astuce"] = "aire : × ; tour : ×2"
        sp["dictee"] = [("quinze", "Fifteen", 15), ("seize", "Sixteen",
                                                    16),
                        ("vingt-huit", "Twenty-eight", 28),
                        ("cinquante-quatre", "Fifty-four", 54)]
        sp["p1"] = dict(chip="Problème 1 · Rectangle",
                        q_en="A rectangle is 5 cm by 3 cm. Area? "
                             "Perimeter?",
                        q_fr="Un rectangle mesure 5 cm sur 3 cm. Aire ? "
                             "Périmètre ?",
                        rect=(5, 3),
                        unite="cm")
        sp["p1"]["rows"] = [("5 × 3 =", 15), ("2 × (5 + 3) =", 16)]
        assert 5 * 3 == 15 and 2 * (5 + 3) == 16
        sp["aide234"] = [
            "Aide · Help : aire = 5 × 3 = 15.",
            "Aide · Help : périmètre = 2 × (5 + 3) = 16.",
            "Aide · Help : 8 × 2 = 16 d'aire.",
        ]
        sp["problemes"] = [
            ("Aire", "Aire d'un rectangle de 5 cm sur 3 cm ?",
             "Area of 5 cm by 3 cm.", "cm", 15),
            ("Périmètre", "Périmètre de 5 cm sur 3 cm ?",
             "Perimeter of 5 by 3.", "cm", 16),
            ("Aire", "Aire d'un rectangle de 8 cm sur 2 cm ?",
             "Area of 8 by 2.", "cm", 16),
        ]
        sp["defi"] = ("2 × (5 + ", "", 16, 3)
        assert 2 * (5 + 3) == 16
        sp["h_t1"] = "1 · Dessine un rectangle de 6 sur 2, calcule."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2 × (5 + 3)", 16), ("5 × 3", 15),
                    ("2 × (8 + 2)", 20), ("8 × 2", 16),
                    ("2 × (7 + 4)", 22), ("7 × 4", 28),
                    ("2 × (9 + 6)", 30), ("9 × 6", 54),
                    ("2 × (6 + 1)", 14), ("6 × 1", 6),
                    ("2 × (10 + 5)", 30), ("10 × 5", 50)]
        sp["h_pb"] = [
            ("Aire", "Aire d'un rectangle de 5 cm sur 3 cm ?",
             "Area of 5 by 3.", "cm", 15),
            ("Périmètre", "Périmètre de 5 cm sur 3 cm ?",
             "Perimeter of 5 by 3.", "cm", 16),
            ("Aire", "Aire d'un rectangle de 8 cm sur 2 cm ?",
             "Area of 8 by 2.", "cm", 16),
            ("Aire", "Aire d'un rectangle de 7 cm sur 4 cm ?",
             "Area of 7 by 4.", "cm", 28),
            ("Périmètre", "Périmètre de 7 cm sur 4 cm ?",
             "Perimeter of 7 by 4.", "cm", 22),
            ("Aire", "Aire d'un rectangle de 9 cm sur 6 cm ?",
             "Area of 9 by 6.", "cm", 54),
            ("Périmètre", "Périmètre de 9 cm sur 6 cm ?",
             "Perimeter of 9 by 6.", "cm", 30),
            ("Facteur manquant", "□ × 3 = 15 : facteur ?",
             "□ × 3 = 15.", "facteur", 5),
            ("Aire", "Aire d'un rectangle de 10 sur 5 ?",
             "Area of 10 by 5.", "cm", 50),
            ("Périmètre", "Périmètre de 6 cm sur 1 cm ?",
             "Perimeter of 6 by 1.", "cm", 14),
        ]
        assert 5 * 3 == 15
        assert 7 * 4 == 28
        assert 9 * 6 == 54
        assert 10 * 5 == 50
        assert 2 * (6 + 1) == 14
        sp["f"] = [("Je calcule l'aire : L × l.",
                    "I compute the area: L × l."),
                   ("Je calcule le tour : 2 × (L + l).",
                    "I compute the perimeter: 2 × (L + l)."),
                   ("Je dessine le rectangle.",
                    "I draw the rectangle."),
                   ("Je vérifie mes unités.",
                    "I check my units.")]
    elif S == 28:
        sp["tag"] = "Module 10 · Mesures"
        sp["titre"] = ("Conversions", "Unit conversions")
        sp["tiges"] = 8
        sp["ligne"] = ("kg vers g : × 1000 ; L vers cL : × 100 ; km "
                       "vers m : × 1000.",
                       "kg to g: × 1000; L to cL: × 100; km to m: "
                       "× 1000.")
        sp["exp"] = "5 × 1000 = 5 000"
        assert 5 * 1000 == 5000
        sp["exp_sous"] = "5 kg = 5 000 g : multiply by 1000"
        sp["exp_sor"] = 5000
        sp["b_mixte"] = [("5 × 1000 =", "", 5000),
                         ("12 × 1000 =", "", 12000),
                         ("7 × 100 =", "", 700),
                         ("45 × 10 =", "", 450)]
        assert 5 * 1000 == 5000
        assert 12 * 1000 == 12000
        assert 7 * 100 == 700
        assert 45 * 10 == 450
        sp["mental"] = ["5 × 1000", "12 × 1000", "7 × 100", "45 × 10",
                        "25 × 1000", "9 × 100"]
        sp["ans_c"] = [5000, 12000, 700, 450, 25000, 900]
        assert sp["ans_c"] == [5000, 12000, 700, 450, 25000, 900]
        sp["astuce"] = "kg vers g : × 1000"
        sp["dictee"] = [("cinq mille", "Five thousand", 5000),
                        ("douze mille", "Twelve thousand", 12000),
                        ("sept cents", "Seven hundred", 700),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000)]
        sp["p1"] = dict(chip="Problème 1 · Sachets de farine",
                        q_en="Each sachet holds 500 g. How much in 3? "
                             "in 2?",
                        q_fr="Chaque sachet contient 500 g. Combien dans "
                             "3 ? dans 2 ?",
                        boxes=(500, 3, 2, "g"),
                        unite="g")
        sp["p1"]["rows"] = [("3 × 500 =", 1500), ("2 × 500 =", 1000)]
        assert 3 * 500 == 1500 and 2 * 500 == 1000
        sp["aide234"] = [
            "Aide · Help : 5 kg = 5 000 g · × 1000.",
            "Aide · Help : 12 km = 12 000 m.",
            "Aide · Help : 7 L = 700 cL · × 100.",
        ]
        sp["problemes"] = [
            ("Masse", "5 kg en grammes ?", "5 kg in grams.", "g",
             5000),
            ("Longueur", "12 km en mètres ?", "12 km in meters.", "m",
             12000),
            ("Contenance", "7 L en centilitres ?",
             "7 L in centilitres.", "cL", 700),
        ]
        sp["defi"] = ("7 × ", "", 700, 100)
        assert 7 * 100 == 700
        sp["h_t1"] = "1 · Récite : 1 kg = 1 000 g."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("5 × 1000", 5000), ("12 × 1000", 12000),
                    ("7 × 100", 700), ("45 × 10", 450),
                    ("3 × 1000", 3000), ("25 × 1000", 25000),
                    ("9 × 100", 900), ("125 × 10", 1250),
                    ("6 × 1000", 6000), ("8 × 100", 800),
                    ("35 × 10", 350), ("2 × 1000", 2000)]
        sp["h_pb"] = [
            ("Masse", "5 kg en grammes ?", "5 kg in grams.", "g",
             5000),
            ("Longueur", "12 km en mètres ?", "12 km in meters.", "m",
             12000),
            ("Contenance", "7 L en centilitres ?",
             "7 L in centilitres.", "cL", 700),
            ("Masse", "3 kg en grammes ?", "3 kg in grams.", "g",
             3000),
            ("Longueur", "45 m en décimètres ?", "45 m in dm.", "dm",
             450),
            ("Masse", "25 kg en grammes ?", "25 kg in grams.", "g",
             25000),
            ("Facteur manquant", "□ × 1000 = 6 000 : facteur ?",
             "□ × 1000 = 6 000.", "facteur", 6),
            ("Contenance", "9 L en centilitres ?",
             "9 L in centilitres.", "cL", 900),
            ("Comparaison", "2 fois les 6 000 g d'Ali.",
             "2 times 6 000 g.", "g", 12000),
            ("Manquant", "□ × 100 = 800. Le nombre ?",
             "□ × 100 = 800. Find it.", "nombre", 8),
        ]
        assert 45 * 10 == 450
        assert 2 * 6000 == 12000
        assert 8 * 100 == 800
        sp["f"] = [("Je convertis kg, km, L.",
                    "I convert kg, km, L."),
                   ("Je multiplie par 10, 100, 1000.",
                    "I multiply by 10, 100, 1000."),
                   ("Je garde l'unité dans ma réponse.",
                    "I keep the unit in my answer."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus.")]
    elif S == 29:
        sp["tag"] = "Module 10 · Mesures"
        sp["titre"] = ("Le point — les mesures",
                       "Review — measures")
        sp["tiges"] = 8
        sp["ligne"] = ("Mesures : je convertis, je calcule l'aire et "
                       "le tour.",
                       "Measures: convert, compute area and around.")
        sp["exp"] = "5 × 1000 = 5 000"
        assert 5 * 1000 == 5000
        sp["exp_sous"] = "5 kg = 5 000 g ; area = L × l"
        sp["exp_sor"] = 5000
        sp["b_mixte"] = [("5 × 1000 =", "", 5000),
                         ("2 × (5 + 3) =", "", 16),
                         ("12 × 1000 =", "", 12000),
                         ("45 × 24 − 300 =", "", 780)]
        assert 5 * 1000 == 5000
        assert 2 * (5 + 3) == 16
        assert 12 * 1000 == 12000
        assert 45 * 24 - 300 == 780
        sp["mental"] = ["5 × 1000", "2 × (5 + 3)", "45 × 24", "7 × 100",
                        "1080 − 300", "5000 × 5"]
        sp["ans_c"] = [5000, 16, 1080, 700, 780, 25000]
        assert sp["ans_c"] == [5000, 16, 1080, 700, 780, 25000]
        sp["astuce"] = "× 1000 et aire = L × l"
        sp["dictee"] = [("cinq mille", "Five thousand", 5000),
                        ("douze mille", "Twelve thousand", 12000),
                        ("sept cents", "Seven hundred", 700),
                        ("un mille", "One thousand", 1000)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de farine",
                        q_en="Each bag holds 1 000 g. How much in 5? "
                             "in 2?",
                        q_fr="Chaque sac contient 1 000 g. Combien dans "
                             "5 ? dans 2 ?",
                        boxes=(1000, 5, 2, "g"),
                        unite="g")
        sp["p1"]["rows"] = [("5 × 1000 =", 5000), ("2 × 1000 =", 2000)]
        assert 5 * 1000 == 5000 and 2 * 1000 == 2000
        sp["aide234"] = [
            "Aide · Help : 5 kg = 5 000 g.",
            "Aide · Help : aire = 5 × 3 = 15.",
            "Aide · Help : périmètre = 2 × (5 + 3) = 16.",
        ]
        sp["problemes"] = [
            ("Masse", "5 kg en grammes ?", "5 kg in grams.", "g",
             5000),
            ("Périmètre", "Périmètre de 5 cm sur 3 cm ?",
             "Perimeter of 5 by 3.", "cm", 16),
            ("Deux étapes", "45 cartons de 24, puis − 300 ?",
             "45 cartons of 24, then − 300.", "crayons", 780),
        ]
        sp["defi"] = ("", "× 1000", 5000, 5)
        assert 5 * 1000 == 5000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("5 × 1000", 5000), ("2 × (5 + 3)", 16),
                    ("12 × 1000", 12000), ("45 × 24 − 300", 780),
                    ("7 × 100", 700), ("15 000 ÷ 3", 5000),
                    ("8 × 100", 800), ("5000 × 5", 25000),
                    ("9 × 100", 900), ("60 ÷ 4 + 25", 40),
                    ("125 × 10", 1250), ("96 ÷ 8 + 400", 412)]
        sp["h_pb"] = [
            ("Masse", "5 kg en grammes ?", "5 kg in grams.", "g",
             5000),
            ("Périmètre", "Périmètre de 5 cm sur 3 cm ?",
             "Perimeter of 5 by 3.", "cm", 16),
            ("Deux étapes", "45 cartons de 24, puis − 300 ?",
             "45 cartons of 24, then − 300.", "crayons", 780),
            ("Aire", "Aire de 5 cm sur 3 cm ?", "Area of 5 by 3.",
             "cm", 15),
            ("Longueur", "12 km en mètres ?", "12 km in meters.", "m",
             12000),
            ("Contenance", "7 L en centilitres ?",
             "7 L in centilitres.", "cL", 700),
            ("Facteur manquant", "□ × 1000 = 12 000 : facteur ?",
             "□ × 1000 = 12 000.", "facteur", 12),
            ("Comparaison", "2 fois les 25 000 g d'Ali.",
             "2 times 25 000 g.", "g", 50000),
            ("Manquant", "□ × 100 = 900. Le nombre ?",
             "□ × 100 = 900. Find it.", "nombre", 9),
            ("Deux étapes", "60 ÷ 4, puis + 25 ?",
             "60 ÷ 4, then + 25.", "perles", 40),
        ]
        assert 5 * 3 == 15
        assert 2 * 25000 == 50000
        assert 9 * 100 == 900
        assert 60 // 4 + 25 == 40
        sp["f"] = None
        sp["f_tag"] = "Mesures · Measures · 1 pt each"
        sp["eval"] = [("5 × 1000", 5000), ("12 × 1000", 12000),
                      ("7 × 100", 700), ("45 × 10", 450),
                      ("2 × (5 + 3)", 16), ("25 × 1000", 25000),
                      ("9 × 100", 900), ("125 × 10", 1250)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    from fractions import Fraction

    def _xval(lbl):
        e = lbl.replace("\u00d7", "*").replace("\u00f7", "/") \
            .replace("\u2212", "-").replace(" ", "")
        assert e and all(ch in "0123456789.+-*/()" for ch in e), lbl
        return eval(e)

    def _check(lbl, v):
        assert _xval(lbl) == v, lbl

    for lbl, v in sp["hw"]:
        _check(lbl, v)
    for m, v in zip(sp["mental"], sp["ans_c"]):
        _check(m, v)
    for lbl, v in sp.get("eval", []):
        _check(lbl, v)
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a != 0
    return sp


SEANCES = {S: make_spec(S) for S in (24, 25, 26, 27, 28, 29)}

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
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    if S == 27:
        y = consigne(c, x0, y,
                     "Area = L × l; perimeter = 2 × (L + l) — draw it!",
                     "Aire = L × l ; périmètre = 2 × (L + l) — dessine !",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        y -= 4.5 * mm
        rw, rh = 44 * mm, 21 * mm
        rx = x0 + 10 * mm
        ry = y - rh
        rrect(c, rx, ry, rw, rh, 2, fill=ACC_P, stroke=ACC, lw=1.2)
        text(c, rx + rw / 2, ry + rh + 2.6 * mm, "L = 5 cm",
             "Nunito-Bold", 9.5, OAK_DARK, align="c")
        text(c, rx + rw + 8 * mm, ry + rh / 2 - 1.6 * mm, "l = 3 cm",
             "Nunito-Bold", 9.5, OAK_DARK)
        fx = rx + rw + 30 * mm
        text(c, fx, ry + rh - 5.4 * mm, "A = 5 × 3 = 15",
             "Nunito-ExtraBold", 11, INK)
        text(c, fx, ry + rh / 2 - 1.6 * mm, "P = 2 × (5 + 3) = 16",
             "Nunito-ExtraBold", 11, INK)
        assert fx + tw("P = 2 × (5 + 3) = 16", "Nunito-ExtraBold", 11) \
            < x1 - 4 * mm, "S27 formules"
        y = ry - 3.0 * mm
    else:
        y = consigne(c, x0, y,
                     {"24": "Two steps: compute, then carry on.",
                      "25": "Unit price first: divide, then multiply.",
                      "26": "Quick recall before the check-up: every "
                            "step!",
                      "28": "kg to g: × 1000; L to cL: × 100.",
                      "29": "Quick recall before the check-up: "
                            "convert!"}[str(S)],
                     {"24": "Deux étapes : je calcule, puis je "
                            "continue.",
                      "25": "Le prix d'un d'abord : je divise, puis je "
                            "multiplie.",
                      "26": "Rappel rapide avant le bilan : chaque "
                            "étape !",
                      "28": "kg vers g : × 1000 ; L vers cL : × 100.",
                      "29": "Rappel rapide avant le bilan : "
                            "convertir !"}[str(S)],
                     largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 50 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 8,
                         nombre=sp["exp_sor"])
        tx = x0 + sw + 14 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 10.5,
             INK)
        assert tx + tw(sp["exp"], "Nunito-ExtraBold", 10.5) < x1 \
            - 4 * mm, f"exp S{S} trop large"
        text(c, tx, y - 11.2 * mm, sp["exp_sous"], "Nunito", 8.8,
             OAK_DARK)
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
    y = consigne(c, x0, y,
                 {"24": "Two steps: compute, then carry on!",
                  "25": "Unit price first, then multiply!",
                  "26": "Mixed review: write every step.",
                  "27": "Compute the area and the perimeter.",
                  "28": "Convert: multiply by 10, 100, 1000.",
                  "29": "Mixed review: convert and compute."
                  }[str(S)],
                 {"24": "Deux étapes : je calcule, puis je continue !",
                  "25": "Le prix d'un d'abord, puis je multiplie !",
                  "26": "Révision mixte : je pose chaque étape.",
                  "27": "Calcule l'aire et le périmètre.",
                  "28": "Convertis : × 10, × 100, × 1000.",
                  "29": "Révision mixte : convertir et calculer."
                  }[str(S)],
                 largeur, taille=11)
    y -= 1.4 * mm
    col2 = largeur / 2
    for i, (lead, tail, v) in enumerate(sp["b_mixte"]):
        cx = x0 + (i % 2) * col2
        yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
        rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
              fill=ACC_P)
        tx = cx + 4 * mm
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
    def _row_ok(_lbl, _v):
        from fractions import Fraction
        s = _lbl.replace("=", "").strip()
        if " de " in s:
            f, nb = s.split(" de ")
            n, d = f.split("/")
            assert int(nb) * int(n) // int(d) == _v, _lbl
        elif "/" in s:
            tot = Fraction(0)
            for tok in s.replace(" ", "").replace("-", "+-").split("+"):
                if not tok:
                    continue
                if "/" in tok:
                    n, d = tok.split("/")
                    tot += Fraction(int(n), int(d))
                else:
                    tot += Fraction(int(tok))
            assert abs(float(tot) - float(_v)) < 1e-9, _lbl
        else:
            assert eval(s.replace("\u00d7", "*").replace("\u00f7", "/")
                        .replace("\u2212", "-").replace(",", ".")
                        .replace(" ", "")) == _v, _lbl

    if "nline" in p1:
        start, mv, land = p1["nline"]
        lo = int(min(start, land, 0) - 10)
        hi = int(max(start, land, 0) + 10)
        n_seg = (hi - lo) // 5
        yl = y - 10.5 * mm
        xa, xb = x0 + 8 * mm, x1 - 8 * mm
        line(c, xa, yl, xb, yl, INK_SOFT, 1.0)
        for i in range(n_seg + 1):
            xx = xa + (xb - xa) * i / n_seg
            val = lo + 5 * i
            maj = val % 10 == 0
            ylo = yl - 1.4 * mm if maj else yl - 0.9 * mm
            line(c, xx, ylo, xx, yl + 1.4 * mm, INK_SOFT,
                 0.9 if maj else 0.5)
            if maj:
                text(c, xx, yl - 4.0 * mm, str(val), "Nunito", 7.5,
                     MUTED, align="c")
        for val, coul in ((start, RED), (land, ACC)):
            xx = xa + (xb - xa) * (val - lo) / (hi - lo)
            circle(c, xx, yl, 1.8 * mm, fill=coul)
            text(c, xx, yl + 2.6 * mm, f"{val:+d}" if val else "0",
                 "Nunito-Bold", 8.5, coul, align="c")
        ax0 = xa + (xb - xa) * (start - lo) / (hi - lo)
        ax1 = xa + (xb - xa) * (land - lo) / (hi - lo)
        ym = yl + 5.2 * mm
        line(c, ax0, ym, ax1, ym, ACC, 1.1)
        if ax1 >= ax0:
            fleche_droite(c, ax1 - 3.5 * mm, ym, 3.5 * mm, 2 * mm, ACC,
                          1.1)
        else:
            c.polygon([(ax0, ym), (ax0 + 3.5 * mm, ym + 1.8 * mm),
                       (ax0 + 3.5 * mm, ym - 1.8 * mm)], fillColor=ACC,
                      strokeColor=None)
        text(c, (ax0 + ax1) / 2, ym + 3.2 * mm, f"{mv:+d}",
             "Nunito-Bold", 8.5, ACC, align="c")
        y = yl - 8.0 * mm
        rows = p1["rows"]
        for _lbl, _v in rows:
            _row_ok(_lbl, _v)
    elif "fbar" in p1:
        n, f1, f2 = p1["fbar"]
        yb = y - 11 * mm
        bw_bar = 96 * mm
        bx0 = x0 + (largeur - bw_bar) / 2
        pw = bw_bar / n
        for i in range(n):
            xx = bx0 + i * pw
            if i < f1:
                rrect(c, xx, yb, pw, 9 * mm, 1, fill=ACC, stroke=ACC,
                      lw=0.7)
            elif i < f1 + f2:
                rrect(c, xx, yb, pw, 9 * mm, 1, fill=GOLD, stroke=GOLD,
                      lw=0.7)
            else:
                rrect(c, xx, yb, pw, 9 * mm, 1, fill=BLANC, stroke=ACC,
                      lw=0.7)
        text(c, bx0 + bw_bar / 2, yb - 4.2 * mm,
             f"{f1}/{n} + {f2}/{n} = {f1 + f2}/{n} · out of {n}",
             "Nunito", 8.5, MUTED, align="c")
        y = yb - 7.6 * mm
        rows = p1["rows"]
        for _lbl, _v in rows:
            _row_ok(_lbl, _v)
    elif "share" in p1:
        nb, g1, g2, cap = p1["share"]
        pw = (largeur - (g1 - 1) * 6 * mm) / g1
        ph = 8.6 * mm
        y_p = y - ph
        per = nb // g1
        for i in range(g1):
            px = x0 + i * (pw + 6 * mm)
            rrect(c, px, y_p, pw, ph * 0.78, 1.5,
                  fill=HexColor("#E8C99A"), stroke=HexColor("#B97745"),
                  lw=0.6)
            arc(c, px, y_p + ph * 0.50, pw, ph * 0.55, 0, 180,
                HexColor("#B97745"), 0.8)
            for j in range(per):
                circle(c, px + pw / 2 + (j - (per - 1) / 2) * 3.2 * mm,
                       y_p + ph * 0.42, 1.1 * mm, fill=INK_SOFT)
        text(c, x0 + largeur / 2, y_p - 4.2 * mm,
             f"{fmt(nb)} ÷ {g1} = {per} {cap}", "Nunito", 8.8, MUTED,
             align="c")
        y = y_p - 8.4 * mm
        rows = p1["rows"]
        for _lbl, _v in rows:
            _row_ok(_lbl, _v)
    elif "rect" in p1:
        L_, l_ = p1["rect"]
        rw, rh = 40 * mm, 21 * mm
        rx = x0 + 8 * mm
        ry = y - rh
        rrect(c, rx, ry, rw, rh, 2, fill=HexColor("#E8C99A"),
              stroke=HexColor("#B97745"), lw=0.8)
        text(c, rx + rw / 2, ry + rh + 2.4 * mm, f"{fmt(L_)} cm",
             "Nunito-Bold", 9, OAK_DARK, align="c")
        text(c, rx + rw + 7 * mm, ry + rh / 2 - 1.6 * mm, f"{fmt(l_)} cm",
             "Nunito-Bold", 9, OAK_DARK)
        text(c, rx + rw / 2, ry + rh / 2 - 1.8 * mm, "Aire ? Périmètre ?",
             "Nunito-Bold", 9, HexColor("#8A5A16"), align="c")
        y = ry - 4.0 * mm
        rows = p1["rows"]
        for _lbl, _v in rows:
            _row_ok(_lbl, _v)
    elif "boxes" in p1:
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
        path = os.path.join(OUT, f"5e_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · 5e · Séance {S} — {sp['titre'][0]}"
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
