#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
5e — Modules M7 (S18–20 : multiplier par 10, 100, 1000 — zéros pour
les entiers, virgule décalée pour les décimaux) et M8 (S21–23 :
l'écoute — j'entends, je pose, le boulier calcule, grands nombres puis
décimaux). Niveau 9 (G8) — EN : IB MYP 3. Soroban 8 tiges.
Évaluations /8 en S20 et S23.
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
    if S == 18:
        sp["tag"] = "Module 7 · ×10, ×100, ×1000"
        sp["titre"] = ("Multiplier par 10, 100, 1000",
                       "Multiplying by 10, 100, 1000")
        sp["tiges"] = 8
        sp["ligne"] = ("×10 : un zéro ; ×100 : deux zéros ; ×1000 : "
                       "trois zéros — les tiges glissent.",
                       "×10: one zero; ×100: two zeros; ×1000: three "
                       "zeros — the rods slide.")
        sp["exp"] = "346 × 100 = 34 600"
        assert 346 * 100 == 34600
        sp["exp_sous"] = "346 × 100: shift the digits, two zeros"
        sp["exp_sor"] = 34600
        sp["b_mixte"] = [("24 × 100 =", "", 2400),
                         ("350 × 10 =", "", 3500),
                         ("12 × 1000 =", "", 12000),
                         ("45 × 100 =", "", 4500)]
        assert 24 * 100 == 2400
        assert 350 * 10 == 3500
        assert 12 * 1000 == 12000
        assert 45 * 100 == 4500
        sp["mental"] = ["23 × 10", "40 × 100", "7 × 1000", "250 × 10",
                        "300 × 100", "80 × 1000"]
        sp["ans_c"] = [230, 4000, 7000, 2500, 30000, 80000]
        assert sp["ans_c"] == [23 * 10, 4000, 7000, 2500, 30000, 80000]
        sp["astuce"] = "×100 : deux zéros"
        sp["dictee"] = [("vingt mille", "Twenty thousand", 20000),
                        ("cent mille", "Hundred thousand", 100000),
                        ("trois cent mille", "Three hundred thousand",
                         300000),
                        ("deux millions", "Two million", 2000000)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="Each carton holds 24 pencils. How many in "
                             "10? in 100?",
                        q_fr="Chaque carton contient 24 crayons. Combien "
                             "dans 10 ? dans 100 ?",
                        boxes=(24, 10, 100, "crayons"),
                        unite="crayons")
        sp["p1"]["rows"] = [("10 × 24 =", 240), ("100 × 24 =", 2400)]
        assert 10 * 24 == 240 and 100 * 24 == 2400
        sp["aide234"] = [
            "Aide · Help : ×10 · un zéro de plus.",
            "Aide · Help : 350 × 10 = 3 500.",
            "Aide · Help : 12 × 1000 = 12 000 ; + 800.",
        ]
        sp["problemes"] = [
            ("×10", "23 paquets de 10 billes : total ?",
             "23 packs of 10 marbles.", "billes", 230),
            ("×100", "40 sacs de 100 perles : total ?",
             "40 bags of 100 beads.", "perles", 4000),
            ("Deux étapes", "12 × 1000, puis + 800 ?",
             "12 × 1000, then + 800.", "feuillets", 12800),
        ]
        assert 23 * 10 == 230
        assert 40 * 100 == 4000
        assert 12 * 1000 + 800 == 12800
        sp["defi"] = ("", "× 100", 2400, 24)
        assert 24 * 100 == 2400
        sp["h_t1"] = "1 · Refais 346 × 100 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("23 × 10", 230), ("40 × 100", 4000),
                    ("7 × 1000", 7000), ("250 × 10", 2500),
                    ("300 × 100", 30000), ("80 × 1000", 80000),
                    ("12 × 1000", 12000), ("45 × 100", 4500),
                    ("350 × 10", 3500), ("24 × 100", 2400),
                    ("120 × 100", 12000), ("205 × 10", 2050)]
        sp["h_pb"] = [
            ("×10", "23 paquets de 10 billes : total ?",
             "23 packs of 10 marbles.", "billes", 230),
            ("×100", "40 sacs de 100 perles : total ?",
             "40 bags of 100 beads.", "perles", 4000),
            ("Deux étapes", "12 × 1000, puis + 800 ?",
             "12 × 1000, then + 800.", "feuillets", 12800),
            ("×10", "456 caisses de 10 craies : total ?",
             "456 boxes of 10 chalks.", "craies", 4560),
            ("Facteur manquant", "□ × 100 = 4 500 : facteur ?",
             "□ × 100 = 4 500.", "facteur", 45),
            ("×100", "120 liasses de 100 billets : total ?",
             "120 bundles of 100 notes.", "FCFA", 12000),
            ("×10", "205 paniers de 10 mangues : total ?",
             "205 baskets of 10 mangoes.", "mangues", 2050),
            ("Comparaison", "2 fois les 12 000 billes d'Ali.",
             "2 times 12 000 marbles.", "billes", 24000),
            ("Deux étapes", "250 × 10, puis − 500 ?",
             "250 × 10, then − 500.", "perles", 2000),
            ("Manquant", "□ × 10 = 2 050. Quel est le nombre ?",
             "□ × 10 = 2 050. Find the number.", "nombre", 205),
        ]
        assert 456 * 10 == 4560
        assert 45 * 100 == 4500
        assert 120 * 100 == 12000
        assert 205 * 10 == 2050
        assert 2 * 12000 == 24000
        assert 250 * 10 - 500 == 2000
        assert 205 * 10 == 2050
        sp["f"] = [("Je multiplie par 10, 100, 1000.",
                    "I multiply by 10, 100, 1000."),
                   ("J'ajoute les zéros.", "I add the zeros."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus."),
                   ("Je reste sur mes tiges.", "I stay on my rods.")]
    elif S == 19:
        sp["tag"] = "Module 7 · ×10, ×100, ×1000"
        sp["titre"] = ("Multiplier les décimaux",
                       "Multiplying decimals")
        sp["tiges"] = 8
        sp["ligne"] = ("Décimaux : la virgule se décale d'autant de "
                       "crans — les chiffres restent.",
                       "Decimals: the comma shifts that many places — "
                       "the digits stay.")
        sp["exp"] = "0,35 × 100 = 35"
        assert round(0.35 * 100, 6) == 35
        sp["exp_sous"] = "0,35 × 100: shift the comma two places"
        sp["exp_sor"] = 35
        sp["b_mixte"] = [("0,5 × 10 =", "", 5.0),
                         ("0,25 × 10 =", "", 2.5),
                         ("0,35 × 100 =", "", 35),
                         ("1,5 × 10 =", "", 15.0)]
        assert round(0.5 * 10, 6) == 5.0
        assert round(0.25 * 10, 6) == 2.5
        assert round(0.35 * 100, 6) == 35
        assert round(1.5 * 10, 6) == 15.0
        sp["mental"] = ["0,35 × 10", "0,5 × 10", "0,25 × 100",
                        "1,5 × 10", "0,45 × 10", "0,05 × 100"]
        sp["ans_c"] = [3.5, 5.0, 25, 15.0, 4.5, 5.0]
        sp["astuce"] = "décale la virgule"
        sp["dictee"] = [("zero virgule deux", "Zero point two", 0.2),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("un virgule cinq", "One point five", 1.5),
                        ("zero virgule huit", "Zero point eight", 0.8)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0,25 L. How much in 10 "
                             "glasses? in 100?",
                        q_fr="Chaque verre contient 0,25 L. Combien dans "
                             "10 verres ? dans 100 ?",
                        boxes=(0.25, 10, 100, "L"),
                        unite="L")
        sp["p1"]["rows"] = [("10 × 0,25 =", 2.5), ("100 × 0,25 =", 25)]
        assert round(10 * 0.25, 6) == 2.5
        assert round(100 * 0.25, 6) == 25
        sp["aide234"] = [
            "Aide · Help : 0,35 × 10 = 3,5 · décale la virgule.",
            "Aide · Help : 0,25 × 100 = 25.",
            "Aide · Help : 2,5 L = 2 500 mL.",
        ]
        sp["problemes"] = [
            ("Virgule", "0,35 × 10 : total ?",
             "0.35 × 10.", "L", 3.5),
            ("Virgule", "2,5 × 100 : total ?",
             "2.5 × 100.", "L", 250),
            ("Deux étapes", "0,5 × 10, puis + 1 ?",
             "0.5 × 10, then + 1.", "L", 6.0),
        ]
        assert round(0.35 * 10, 6) == 3.5
        assert round(2.5 * 100, 6) == 250
        assert round(0.5 * 10 + 1, 6) == 6.0
        sp["defi"] = ("0,35 × ", "", 35, 100)
        assert round(0.35 * 100, 6) == 35
        sp["h_t1"] = "1 · Refais 0,35 × 10, × 100 à voix haute."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,35 × 10", 3.5), ("0,5 × 10", 5.0),
                    ("0,25 × 100", 25), ("1,5 × 10", 15.0),
                    ("0,45 × 10", 4.5), ("0,05 × 100", 5.0),
                    ("2,5 × 100", 250), ("0,12 × 10", 1.2),
                    ("3,5 × 10", 35), ("0,25 × 10", 2.5),
                    ("4,5 × 100", 450), ("0,75 × 10", 7.5)]
        sp["h_pb"] = [
            ("Virgule", "0,35 × 10 : total ?",
             "0.35 × 10.", "L", 3.5),
            ("Virgule", "2,5 × 100 : total ?",
             "2.5 × 100.", "L", 250),
            ("Deux étapes", "0,5 × 10, puis + 1 ?",
             "0.5 × 10, then + 1.", "L", 6.0),
            ("Virgule", "0,12 × 10 : total ?",
             "0.12 × 10.", "kg", 1.2),
            ("Facteur manquant", "□ × 100 = 450 : facteur ?",
             "□ × 100 = 450.", "facteur", 4.5),
            ("Virgule", "3,5 × 10 : total ?",
             "3.5 × 10.", "L", 35),
            ("Deux étapes", "0,75 × 10, puis − 2 ?",
             "0.75 × 10, then − 2.", "L", 5.5),
            ("Comparaison", "2 fois les 2,5 L d'Ali.",
             "2 times 2.5 L.", "L", 5.0),
            ("Virgule", "0,05 × 100 : total ?",
             "0.05 × 100.", "kg", 5.0),
            ("Manquant", "0,25 × □ = 25. Quel est le facteur ?",
             "0.25 × □ = 25. Find the factor.", "nombre", 100),
        ]
        assert round(0.12 * 10, 6) == 1.2
        assert round(4.5 * 100, 6) == 450
        assert round(3.5 * 10, 6) == 35
        assert round(0.75 * 10 - 2, 6) == 5.5
        assert round(2 * 2.5, 6) == 5.0
        assert round(0.05 * 100, 6) == 5.0
        assert round(25 / 0.25, 6) == 100
        sp["f"] = [("Je multiplie les décimaux.",
                    "I multiply decimals."),
                   ("Je décale la virgule.",
                    "I shift the comma."),
                   ("Je garde tous les chiffres.",
                    "I keep every digit."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus.")]
    elif S == 20:
        sp["tag"] = "Module 7 · ×10, ×100, ×1000"
        sp["titre"] = ("Le point — ×10, ×100, ×1000",
                       "Review — ×10, ×100, ×1000")
        sp["tiges"] = 8
        sp["ligne"] = ("Zéros pour les entiers, virgule pour les "
                       "décimaux : tout se vérifie au boulier.",
                       "Zeros for whole numbers, comma for decimals: "
                       "check everything on the abacus.")
        sp["exp"] = "12 × 1000 = 12 000"
        assert 12 * 1000 == 12000
        sp["exp_sous"] = "12 × 1000: three zeros"
        sp["exp_sor"] = 12000
        sp["b_mixte"] = [("346 × 100 =", "", 34600),
                         ("0,35 × 100 =", "", 35),
                         ("12 × 1000 =", "", 12000),
                         ("0,5 × 10 =", "", 5.0)]
        assert 346 * 100 == 34600
        assert round(0.35 * 100, 6) == 35
        assert 12 * 1000 == 12000
        assert round(0.5 * 10, 6) == 5.0
        sp["mental"] = ["23 × 10", "0,35 × 10", "7 × 1000",
                        "0,25 × 100", "250 × 10", "0,05 × 100"]
        sp["ans_c"] = [230, 3.5, 7000, 25, 2500, 5.0]
        sp["astuce"] = "zéros et virgule"
        sp["dictee"] = [("cent mille", "Hundred thousand", 100000),
                        ("deux mille cinq cents",
                         "Two thousand five hundred", 2500),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("trois millions", "Three million", 3000000)]
        sp["p1"] = dict(chip="Problème 1 · Liasses de feuillets",
                        q_en="Each bundle holds 500 sheets. How many in "
                             "10? in 100?",
                        q_fr="Chaque liasse contient 500 feuillets. "
                             "Combien dans 10 ? dans 100 ?",
                        boxes=(500, 10, 100, "feuillets"),
                        unite="feuillets")
        sp["p1"]["rows"] = [("10 × 500 =", 5000), ("100 × 500 =", 50000)]
        assert 10 * 500 == 5000 and 100 * 500 == 50000
        sp["aide234"] = [
            "Aide · Help : ×10 · un zéro ; ×100 · deux zéros.",
            "Aide · Help : 0,35 × 100 = 35 · virgule.",
            "Aide · Help : 500 × 100 = 50 000.",
        ]
        sp["problemes"] = [
            ("×10", "23 paquets de 10 billes : total ?",
             "23 packs of 10 marbles.", "billes", 230),
            ("Virgule", "0,45 × 10 : total ?",
             "0.45 × 10.", "L", 4.5),
            ("Deux étapes", "350 × 10, puis − 500 ?",
             "350 × 10, then − 500.", "feuillets", 3000),
        ]
        assert 23 * 10 == 230
        assert round(0.45 * 10, 6) == 4.5
        assert 350 * 10 - 500 == 3000
        sp["defi"] = ("", "× 10", 450, 45)
        assert 45 * 10 == 450
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("23 × 10", 230), ("40 × 100", 4000),
                    ("0,35 × 10", 3.5), ("7 × 1000", 7000),
                    ("0,5 × 100", 50), ("250 × 10", 2500),
                    ("0,05 × 100", 5.0), ("45 × 100", 4500),
                    ("120 × 100", 12000), ("1,5 × 10", 15.0),
                    ("300 × 100", 30000), ("0,75 × 10", 7.5)]
        sp["h_pb"] = [
            ("×10", "23 paquets de 10 billes : total ?",
             "23 packs of 10 marbles.", "billes", 230),
            ("Virgule", "0,45 × 10 : total ?",
             "0.45 × 10.", "L", 4.5),
            ("Deux étapes", "350 × 10, puis − 500 ?",
             "350 × 10, then − 500.", "feuillets", 3000),
            ("×100", "40 sacs de 100 perles : total ?",
             "40 bags of 100 beads.", "perles", 4000),
            ("Facteur manquant", "□ × 10 = 4 500 : facteur ?",
             "□ × 10 = 4 500.", "facteur", 450),
            ("Virgule", "2,5 × 100 : total ?",
             "2.5 × 100.", "L", 250),
            ("Deux étapes", "12 × 1000, puis + 800 ?",
             "12 × 1000, then + 800.", "feuillets", 12800),
            ("Comparaison", "2 fois les 25 000 billes d'Ali.",
             "2 times 25 000 marbles.", "billes", 50000),
            ("Virgule", "0,05 × 100 : total ?",
             "0.05 × 100.", "kg", 5.0),
            ("Manquant", "0,5 × □ = 50. Quel est le facteur ?",
             "0.5 × □ = 50. Find the factor.", "nombre", 100),
        ]
        assert 40 * 100 == 4000
        assert 450 * 10 == 4500
        assert round(2.5 * 100, 6) == 250
        assert 2 * 25000 == 50000
        assert round(0.05 * 100, 6) == 5.0
        assert round(50 / 0.5, 6) == 100
        sp["f"] = None
        sp["f_tag"] = "×10, ×100, ×1000 · 1 pt each"
        sp["eval"] = [("23 × 10", 230), ("40 × 100", 4000),
                      ("0,25 × 10", 2.5), ("7 × 1000", 7000),
                      ("0,5 × 100", 50), ("250 × 10", 2500),
                      ("0,05 × 10", 0.5), ("45 × 100", 4500)]
    elif S == 21:
        sp["tag"] = "Module 8 · Écoute"
        sp["titre"] = ("J'entends — grands nombres",
                       "I listen — large numbers")
        sp["tiges"] = 8
        sp["ligne"] = ("J'entends, je pose, le boulier lit : chaque "
                       "tige garde sa place.",
                       "I listen, I set, the abacus reads: every rod "
                       "keeps its place.")
        sp["demo"] = 34670370
        assert 3 * 10000000 + 4 * 1000000 + 6 * 100000 + 7 * 10000 \
            + 3 * 100 + 7 * 10 == sp["demo"]
        sp["demo_cap"] = ("Écoute : pose 34 670 370, tige par tige",
                          "Listen: set 34 670 370, rod by rod")
        sp["b_mixte"] = [("300 000 + 40 000 =", "", 340000),
                         ("2 000 000 + 500 000 =", "", 2500000),
                         ("45 000 + 55 000 =", "", 100000),
                         ("1 200 000 + 800 000 =", "", 2000000)]
        assert 300000 + 40000 == 340000
        assert 2000000 + 500000 == 2500000
        assert 45000 + 55000 == 100000
        assert 1200000 + 800000 == 2000000
        sp["mental"] = ["45 000 + 55 000", "340 000 + 25 000",
                        "300 000 + 40 000", "670 000 + 30 000",
                        "250 000 + 50 000", "96 000 + 4 000"]
        sp["ans_c"] = [100000, 365000, 340000, 700000, 300000, 100000]
        assert sp["ans_c"] == [45000 + 55000, 340000 + 25000,
                               300000 + 40000, 670000 + 30000,
                               250000 + 50000, 96000 + 4000]
        sp["astuce"] = "une tige, un chiffre"
        sp["dictee"] = [("trois cent mille", "Three hundred thousand",
                         300000),
                        ("cinq cent mille", "Five hundred thousand",
                         500000),
                        ("un million", "One million", 1000000),
                        ("sept cent mille", "Seven hundred thousand",
                         700000)]
        sp["p1"] = dict(chip="Problème 1 · Liasses de billets",
                        q_en="Each bundle holds 100 000 FCFA. How much "
                             "in 3? in 5?",
                        q_fr="Chaque liasse contient 100 000 FCFA. "
                             "Combien dans 3 ? dans 5 ?",
                        boxes=(100000, 3, 5, "FCFA"),
                        unite="FCFA")
        sp["p1"]["rows"] = [("3 × 100 000 =", 300000),
                            ("5 × 100 000 =", 500000)]
        assert 3 * 100000 == 300000 and 5 * 100000 == 500000
        sp["aide234"] = [
            "Aide · Help : pose 300 000, puis ajoute 40 000.",
            "Aide · Help : 45 000 + 55 000 = 100 000.",
            "Aide · Help : 1 200 000 − 800 000 = 400 000.",
        ]
        sp["problemes"] = [
            ("Écoute", "Le maître dicte 340 000, puis + 25 000.",
             "Dictated 340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "1 200 000, puis − 800 000 ?",
             "1 200 000, then − 800 000.", "FCFA", 400000),
            ("Deux étapes", "45 000 + 55 000, puis ÷ 2 ?",
             "45 000 + 55 000, then ÷ 2.", "perles", 50000),
        ]
        assert 340000 + 25000 == 365000
        assert 1200000 - 800000 == 400000
        assert (45000 + 55000) // 2 == 50000
        sp["defi"] = ("", "+ 40 000", 340000, 300000)
        assert 300000 + 40000 == 340000
        sp["h_t1"] = "1 · Dicte 5 grands nombres à un camarade."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 000 + 25 000", 70000),
                    ("12 000 + 800", 12800),
                    ("23 000 + 7 000", 30000),
                    ("96 000 + 3 000", 99000),
                    ("34 000 + 6 000", 40000),
                    ("45 000 − 25 000", 20000),
                    ("12 000 − 800", 11200),
                    ("96 000 − 4 000", 92000),
                    ("34 500 + 500", 35000),
                    ("1 200 + 800", 2000),
                    ("3 400 + 600", 4000),
                    ("960 + 40", 1000)]
        sp["h_pb"] = [
            ("Écoute", "Le maître dicte 340 000, puis + 25 000.",
             "Dictated 340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "1 200 000, puis − 800 000 ?",
             "1 200 000, then − 800 000.", "FCFA", 400000),
            ("Deux étapes", "45 000 + 55 000, puis ÷ 2 ?",
             "45 000 + 55 000, then ÷ 2.", "perles", 50000),
            ("Écoute", "3 400 000, puis + 600 000 ?",
             "3 400 000, then + 600 000.", "FCFA", 4000000),
            ("Écoute", "96 000, puis + 4 000 ?",
             "96 000, then + 4 000.", "FCFA", 100000),
            ("Écoute", "2 500 000, puis − 500 000 ?",
             "2 500 000, then − 500 000.", "FCFA", 2000000),
            ("Deux étapes", "250 000 + 750 000, puis ÷ 2 ?",
             "250 000 + 750 000, then ÷ 2.", "perles", 500000),
            ("Comparaison", "2 fois les 1 000 000 billes d'Ali.",
             "2 times 1 000 000 marbles.", "billes", 2000000),
            ("Écoute", "960 000, puis − 60 000 ?",
             "960 000, then − 60 000.", "FCFA", 900000),
            ("Manquant", "□ + 40 000 = 340 000. Le nombre ?",
             "□ + 40 000 = 340 000. Find it.", "nombre",
             300000),
        ]
        assert 3400000 + 600000 == 4000000
        assert 96000 + 4000 == 100000
        assert 2500000 - 500000 == 2000000
        assert (250000 + 750000) // 2 == 500000
        assert 2 * 1000000 == 2000000
        assert 960000 - 60000 == 900000
        assert 300000 + 40000 == 340000
        sp["f"] = [("J'entends et je pose le nombre.",
                    "I listen and set the number."),
                   ("Chaque tige garde sa place.",
                    "Every rod keeps its place."),
                   ("Je lis le nombre au boulier.",
                    "I read the number on the abacus."),
                   ("Je calcule sans poser.",
                    "I compute without writing.")]
    elif S == 22:
        sp["tag"] = "Module 8 · Écoute"
        sp["titre"] = ("J'entends — décimaux", "I listen — decimals")
        sp["tiges"] = 8
        sp["ligne"] = ("Écoute les décimaux, pose-les : les amis font "
                       "un entier.",
                       "Listen to the decimals, set them: friends make "
                       "one whole.")
        sp["exp"] = "0,35 + 0,65 = 1"
        assert round(0.35 + 0.65, 6) == 1
        sp["exp_sous"] = "thirty-five plus sixty-five hundredths: one whole"
        sp["exp_sor"] = 1
        sp["b_mixte"] = [("0,35 + 0,65 =", "", 1.0),
                         ("0,5 + 0,5 =", "", 1.0),
                         ("1 − 0,25 =", "", 0.75),
                         ("0,45 + 0,55 =", "", 1.0)]
        assert round(0.35 + 0.65, 6) == 1.0
        assert round(0.5 + 0.5, 6) == 1.0
        assert round(1 - 0.25, 6) == 0.75
        assert round(0.45 + 0.55, 6) == 1.0
        sp["mental"] = ["0,35 + 0,65", "0,5 + 0,5", "1 − 0,25",
                        "0,45 + 0,55", "0,2 + 0,8", "1 − 0,45"]
        sp["ans_c"] = [1.0, 1.0, 0.75, 1.0, 1.0, 0.55]
        sp["astuce"] = "amis des centièmes"
        sp["dictee"] = [("zero virgule quatre", "Zero point four", 0.4),
                        ("zero virgule six", "Zero point six", 0.6),
                        ("un virgule deux", "One point two", 1.2),
                        ("zero virgule neuf", "Zero point nine", 0.9)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0,5 L. How much in 2 "
                             "glasses? in 4?",
                        q_fr="Chaque verre contient 0,5 L. Combien dans "
                             "2 verres ? dans 4 ?",
                        boxes=(0.5, 2, 4, "L"),
                        unite="L")
        sp["p1"]["rows"] = [("2 × 0,5 =", 1.0), ("4 × 0,5 =", 2.0)]
        assert round(2 * 0.5, 6) == 1.0 and round(4 * 0.5, 6) == 2.0
        sp["aide234"] = [
            "Aide · Help : 0,35 + 0,65 = 1 · centièmes amis.",
            "Aide · Help : 1 − 0,25 = 0,75.",
            "Aide · Help : 0,5 + 0,5, puis − 0,25 = 0,75.",
        ]
        sp["problemes"] = [
            ("Écoute", "0,4 L, puis 0,6 L : plein ?",
             "0.4 L, then 0.6 L.", "L", 1.0),
            ("Écoute", "1,2 kg, puis − 0,2 kg ?",
             "1.2 kg, then − 0.2 kg.", "kg", 1.0),
            ("Deux étapes", "0,5 + 0,5, puis − 0,25 ?",
             "0.5 plus 0.5, then − 0.25.", "L", 0.75),
        ]
        assert round(0.4 + 0.6, 6) == 1.0
        assert round(1.2 - 0.2, 6) == 1.0
        assert round(0.5 + 0.5 - 0.25, 6) == 0.75
        sp["defi"] = ("0,25 + ", "", 1, 0.75)
        assert round(0.25 + 0.75, 6) == 1
        sp["h_t1"] = "1 · Dicte 5 décimaux à un camarade."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,35 + 0,65", 1.0), ("0,5 + 0,5", 1.0),
                    ("1 − 0,25", 0.75), ("0,45 + 0,55", 1.0),
                    ("0,2 + 0,8", 1.0), ("1 − 0,45", 0.55),
                    ("0,4 + 0,6", 1.0), ("1 − 0,2", 0.8),
                    ("0,25 + 0,25", 0.5), ("1,5 − 0,5", 1.0),
                    ("0,75 + 0,25", 1.0), ("1 − 0,75", 0.25)]
        sp["h_pb"] = [
            ("Écoute", "0,4 L, puis 0,6 L : plein ?",
             "0.4 L, then 0.6 L.", "L", 1.0),
            ("Écoute", "1,2 kg, puis − 0,2 kg ?",
             "1.2 kg, then − 0.2 kg.", "kg", 1.0),
            ("Deux étapes", "0,5 + 0,5, puis − 0,25 ?",
             "0.5 plus 0.5, then − 0.25.", "L", 0.75),
            ("Écoute", "0,75 kg, puis 0,25 kg : total ?",
             "0.75 kg, then 0.25 kg.", "kg", 1.0),
            ("Écoute", "2,5 L, puis − 0,5 L ?",
             "2.5 L, then − 0.5 L.", "L", 2.0),
            ("Écoute", "0,3 + 0,7 : total ?", "0.3 plus 0.7.", "L",
             1.0),
            ("Deux étapes", "1 − 0,45, puis + 0,05 ?",
             "1 minus 0.45, then + 0.05.", "L", 0.6),
            ("Comparaison", "2 fois les 1,5 L d'Ali.",
             "2 times 1.5 L.", "L", 3.0),
            ("Écoute", "0,9 − 0,4 : reste ?", "0.9 minus 0.4.", "L",
             0.5),
            ("Manquant", "0,3 + □ = 1. Quel est le nombre ?",
             "0.3 + □ = 1. Find the number.", "nombre", 0.7),
        ]
        assert round(0.75 + 0.25, 6) == 1.0
        assert round(2.5 - 0.5, 6) == 2.0
        assert round(0.3 + 0.7, 6) == 1.0
        assert round(1 - 0.45 + 0.05, 6) == 0.6
        assert round(2 * 1.5, 6) == 3.0
        assert round(0.9 - 0.4, 6) == 0.5
        assert round(1 - 0.3, 6) == 0.7
        sp["f"] = [("J'entends et je pose les décimaux.",
                    "I listen and set the decimals."),
                   ("Je repère dixièmes et centièmes.",
                    "I spot tenths and hundredths."),
                   ("Je complète à 1.", "I complete to 1."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus.")]
    elif S == 23:
        sp["tag"] = "Module 8 · Écoute"
        sp["titre"] = ("Le point — l'écoute", "Review — listening")
        sp["tiges"] = 8
        sp["ligne"] = ("Grands nombres et décimaux : j'entends, je "
                       "pose, je calcule.",
                       "Large numbers and decimals: I listen, I set, I "
                       "compute.")
        sp["exp"] = "2 000 000 + 500 000 = 2 500 000"
        assert 2000000 + 500000 == 2500000
        sp["exp_sous"] = "listen, set, add the millions"
        sp["exp_sor"] = 2500000
        sp["b_mixte"] = [("340 000 + 25 000 =", "", 365000),
                         ("0,35 + 0,65 =", "", 1.0),
                         ("1 200 000 − 800 000 =", "", 400000),
                         ("1 − 0,45 =", "", 0.55)]
        assert 340000 + 25000 == 365000
        assert round(0.35 + 0.65, 6) == 1.0
        assert 1200000 - 800000 == 400000
        assert round(1 - 0.45, 6) == 0.55
        sp["mental"] = ["45 000 + 55 000", "0,35 + 0,65",
                        "300 000 + 40 000", "1 − 0,25",
                        "96 000 + 4 000", "0,2 + 0,8"]
        sp["ans_c"] = [100000, 1.0, 340000, 0.75, 100000, 1.0]
        assert sp["ans_c"] == [45000 + 55000, 1.0, 300000 + 40000,
                               0.75, 96000 + 4000, 1.0]
        sp["astuce"] = "une tige, un chiffre"
        sp["dictee"] = [("trois cent mille", "Three hundred thousand",
                         300000),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("un million", "One million", 1000000),
                        ("zero virgule deux", "Zero point two", 0.2)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="Each bag holds 250 000 marbles. How many "
                             "in 2? in 4?",
                        q_fr="Chaque sac contient 250 000 billes. "
                             "Combien dans 2 ? dans 4 ?",
                        boxes=(250000, 2, 4, "billes"),
                        unite="billes")
        sp["p1"]["rows"] = [("2 × 250 000 =", 500000),
                            ("4 × 250 000 =", 1000000)]
        assert 2 * 250000 == 500000 and 4 * 250000 == 1000000
        sp["aide234"] = [
            "Aide · Help : pose 340 000, puis 25 000.",
            "Aide · Help : 1 − 0,25 = 0,75.",
            "Aide · Help : 2 000 000 + 500 000 = 2 500 000.",
        ]
        sp["problemes"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "0,4 L, puis 0,6 L : plein ?",
             "0.4 L, then 0.6 L.", "L", 1.0),
            ("Deux étapes", "45 000 + 55 000, puis ÷ 2 ?",
             "45 000 + 55 000, then ÷ 2.", "perles", 50000),
        ]
        assert 340000 + 25000 == 365000
        assert round(0.4 + 0.6, 6) == 1.0
        assert (45000 + 55000) // 2 == 50000
        sp["defi"] = ("", "+ 65 000", 365000, 300000)
        assert 300000 + 65000 == 365000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 000 + 25 000", 70000),
                    ("0,35 + 0,65", 1.0),
                    ("96 000 + 3 000", 99000),
                    ("1 − 0,25", 0.75),
                    ("23 000 + 7 000", 30000),
                    ("0,2 + 0,8", 1.0),
                    ("34 000 + 6 000", 40000),
                    ("1 − 0,45", 0.55),
                    ("12 000 − 800", 11200),
                    ("0,4 + 0,6", 1.0),
                    ("45 000 − 25 000", 20000),
                    ("1 − 0,75", 0.25)]
        sp["h_pb"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "0,4 L, puis 0,6 L : plein ?",
             "0.4 L, then 0.6 L.", "L", 1.0),
            ("Deux étapes", "45 000 + 55 000, puis ÷ 2 ?",
             "45 000 + 55 000, then ÷ 2.", "perles", 50000),
            ("Écoute", "3 400 000, puis + 600 000 ?",
             "3 400 000, then + 600 000.", "FCFA", 4000000),
            ("Écoute", "1,2 kg, puis − 0,2 kg ?",
             "1.2 kg, then − 0.2 kg.", "kg", 1.0),
            ("Deux étapes", "250 000 + 750 000, puis ÷ 2 ?",
             "250 000 + 750 000, then ÷ 2.", "perles", 500000),
            ("Écoute", "960 000, puis − 60 000 ?",
             "960 000, then − 60 000.", "FCFA", 900000),
            ("Comparaison", "2 fois les 1 000 000 billes d'Ali.",
             "2 times 1 000 000 marbles.", "billes", 2000000),
            ("Écoute", "2,5 L, puis − 0,5 L ?",
             "2.5 L, then − 0.5 L.", "L", 2.0),
            ("Manquant", "□ + 4 000 = 100 000. Le nombre ?",
             "□ + 4 000 = 100 000. Find it.", "nombre",
             96000),
        ]
        assert 3400000 + 600000 == 4000000
        assert round(1.2 - 0.2, 6) == 1.0
        assert (250000 + 750000) // 2 == 500000
        assert 960000 - 60000 == 900000
        assert 2 * 1000000 == 2000000
        assert round(2.5 - 0.5, 6) == 2.0
        assert 96000 + 4000 == 100000
        sp["f"] = None
        sp["f_tag"] = "Écoute · Listening · 1 pt each"
        sp["eval"] = [("12 000 + 800", 12800),
                      ("0,35 + 0,65", 1.0),
                      ("12 000 − 800", 11200),
                      ("1 − 0,25", 0.75),
                      ("960 + 40", 1000),
                      ("0,25 + 0,75", 1.0),
                      ("1 200 + 800", 2000),
                      ("1 − 0,45", 0.55)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    from fractions import Fraction

    def _xval(lbl):
        e = lbl.replace("\u00d7", "*").replace("\u00f7", "/") \
            .replace("\u2212", "-").replace(" ", "")
        assert e and all(ch in "0123456789.+-*/()" for ch in e), lbl
        return eval(e)

    def _frac(lbl):
        n, d = lbl.split("/")
        return Fraction(int(n), int(d))

    def _check(lbl, v):
        if " de " in lbl:                      # « 3/4 de 12 »
            f, nb = lbl.split(" de ")
            n, d = f.split("/")
            assert int(nb) * int(n) // int(d) == v, lbl
        elif "/" in lbl:                       # sommes de fractions
            tot = Fraction(0)
            for tok in lbl.replace(" ", "").split("+"):
                if "\u2212" in tok:
                    t2 = tok.split("\u2212")
                    tot += _frac(t2[0])
                    for t3 in t2[1:]:
                        tot -= _frac(t3)
                else:
                    tot += _frac(tok)
            assert abs(float(tot) - float(v)) < 1e-9, lbl
        elif "×" in lbl:
            a, b = [t.strip() for t in lbl.split("×")]
            av = tval(a) if "," in a else hval(a)
            bv = tval(b) if "," in b else hval(b)
            assert round(av * bv, 6) == round(float(v), 6), lbl
        elif "÷" in lbl:
            a, b = [t.strip() for t in lbl.split("÷")]
            av = tval(a) if "," in a else hval(a)
            bv = tval(b) if "," in b else hval(b)
            assert round(av / bv, 6) == round(float(v), 6), lbl
        elif "," in lbl:
            if "\u2212" in lbl:
                a, b = [tval(t) for t in lbl.split("\u2212")]
                assert round(a - b, 6) == round(v, 6), lbl
            else:
                assert round(sum(tval(t) for t in lbl.split("+")), 6) \
                    == round(v, 6), lbl
        else:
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


SEANCES = {S: make_spec(S) for S in (18, 19, 20, 21, 22, 23)}

SEANCES = {S: make_spec(S) for S in (18, 19, 20, 21, 22, 23)}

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
    if S == 21:
        y = consigne(c, x0, y,
                     "Listen, set, read: the abacus keeps every digit.",
                     "Écoute, pose, lis : le boulier garde chaque "
                     "chiffre.", largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 62 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 8, nombre=sp["demo"],
                         fleches=True)
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, \
            f"cap S{S}"
        text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 11.2 * mm
    else:
        y = consigne(c, x0, y,
                     {"18": "Shift the digits: ×10, ×100, ×1000 add "
                            "zeros.",
                      "19": "Multiply decimals: shift the comma, keep "
                            "the digits.",
                      "20": "Quick recall before the check-up: zeros "
                            "and comma!",
                      "22": "Listen, set, add: friends make one "
                            "whole.",
                      "23": "Quick recall before the check-up: listen "
                            "and compute!"}[str(S)],
                     {"18": "Décale les chiffres : ×10, ×100, ×1000 "
                            "ajoutent des zéros.",
                      "19": "Multiplie les décimaux : décale la "
                            "virgule, garde les chiffres.",
                      "20": "Rappel rapide avant le bilan : zéros et "
                            "virgule !",
                      "22": "Écoute, pose, ajoute : les amis font un "
                            "entier.",
                      "23": "Rappel rapide avant le bilan : écouter "
                            "et calculer !"}[str(S)],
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
                 {"18": "Multiply by 10, 100, 1000: add the zeros!",
                  "19": "Multiply the decimals: shift the comma!",
                  "20": "Mixed review: zeros and comma.",
                  "21": "Listen, set, then write each total.",
                  "22": "Listen, set, add the decimals.",
                  "23": "Mixed review: listen, set, compute."
                  }[str(S)],
                 {"18": "Multiplie par 10, 100, 1000 : ajoute les "
                        "zéros !",
                  "19": "Multiplie les décimaux : décale la virgule !",
                  "20": "Révision mixte : zéros et virgule.",
                  "21": "Écoute, pose, puis écris chaque total.",
                  "22": "Écoute, pose, ajoute les décimaux.",
                  "23": "Révision mixte : écouter, poser, calculer."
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
    for S in (18, 19, 20, 21, 22, 23):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
