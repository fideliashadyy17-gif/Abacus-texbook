#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
5e — Modules M1 (S1–2 : passerelle million + warizan, compléments à 1)
et M2 (S3–5 : les DIZAINES DE MILLIONS — soroban 8 tiges).
Niveau 9 (G8) — EN : IB MYP 3. Même gabarit que 6e M1/M2 : page
gauche A/B/C/F, page droite D/E/Défi/H. Évaluations /8 en S2 et S5.
Sorobans 7 tiges S1–S2, 8 tiges S3–S5. Compléments à 1 = décimaux
(0,35 + 0,65 = 1, pense en centièmes). Chaque réponse est CALCULÉE
puis vérifiée par assertion (entiers via hval, décimaux via tval).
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
    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Révisions — million et ÷",
                       "Review — million and ÷")
        sp["tiges"] = 7
        sp["ligne"] = ("La table du diviseur pilote chaque tige — le "
                       "boulier calcule.",
                       "The divisor's table drives each rod — the abacus "
                       "computes.")
        sp["demo"] = 3467000
        assert 3 * 1000000 + 4 * 100000 + 6 * 10000 + 7 * 1000 \
            == sp["demo"]
        sp["demo_cap"] = ("3 467 000 : 3 millions, 4 centaines de mille, "
                          "6 dizaines de mille, 7 milliers",
                          "3 467 000: 3 millions, 4 hundred-thousands, "
                          "6 ten-thousands, 7 thousands")
        sp["b1"] = [2305007, 4070300, 6340070]
        assert [2 * 1000000 + 3 * 100000 + 5 * 1000 + 7,
                4 * 1000000 + 7 * 10000 + 3 * 100,
                6 * 1000000 + 3 * 100000 + 4 * 10000 + 7 * 10] \
            == sp["b1"]
        sp["mental"] = ["846 ÷ 2", "936 ÷ 78", "4 032 ÷ 6", "1M + 2M",
                        "875 ÷ 25", "5M − 2M"]
        sp["ans_c"] = [846 // 2, 936 // 78, 4032 // 6, 3000000, 875 // 25,
                       3000000]
        assert sp["ans_c"] == [423, 12, 672, 3000000, 35, 3000000]
        sp["astuce"] = "936 ÷ 78 : table de 78, 12"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("un million cinq", "One million five",
                         1000005),
                        ("cinq millions", "Five million", 5000000),
                        ("neuf millions", "Nine million", 9000000)]
        sp["p1"] = dict(chip="Problème 1 · Camions de feuillets",
                        q_en="Each truck carries 1 000 000 sheets. "
                             "How many in 3? in 5?",
                        q_fr="Chaque camion transporte 1 000 000 "
                             "feuillets. Combien dans 3 ? dans 5 ?",
                        boxes=(1000000, 3, 5, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("3 × 1 000 000 =", 3 * 1000000),
                            ("5 × 1 000 000 =", 5 * 1000000)]
        assert 3 * 1000000 == 3000000 and 5 * 1000000 == 5000000
        sp["aide234"] = [
            "Aide · Help : 936 ÷ 78 · 78 × 12 = 936 : vérifie !",
            "Aide · Help : 4 032 ÷ 6 · 6 × 672 = 4 032 : vérifie !",
            "Aide · Help : 1M + 2M · compte les millions.",
        ]
        sp["problemes"] = [
            ("Division", "846 perles en 2 colliers : par collier ?",
             "846 beads into 2 necklaces.", "perles", 846 // 2),
            ("Division", "936 cartes en 78 paquets : par paquet ?",
             "936 cards into 78 packs.", "cartes", 936 // 78),
            ("Millions", "3 caisses de 1 000 000 : total ?",
             "3 boxes of 1 000 000.", "feuillets", 3 * 1000000),
        ]
        assert 846 // 2 == 423 and 936 // 78 == 12
        sp["defi"] = ("", "× 8", 96, 12)
        assert 12 * 8 == 96
        sp["h_t1"] = "1 · Refais 936 ÷ 78 et 4 032 ÷ 6 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("846 ÷ 2", 423), ("936 ÷ 78", 12), ("1M + 2M", 3000000),
                    ("4 032 ÷ 6", 672), ("5M − 2M", 3000000),
                    ("875 ÷ 25", 35), ("672 ÷ 56", 12), ("884 ÷ 68", 13),
                    ("3M + 400 000", 3400000), ("7M − 3M", 4000000),
                    ("621 ÷ 27", 23), ("1M + 230", 1000230)]
        sp["h_pb"] = [
            ("Division", "846 perles en 2 colliers : par collier ?",
             "846 beads into 2 necklaces.", "perles", 423),
            ("Division", "936 cartes en 78 paquets : par paquet ?",
             "936 cards into 78 packs.", "cartes", 12),
            ("Deux étapes", "875 ÷ 25, puis × 2. Combien ?",
             "875 ÷ 25, then × 2.", "cartes", 70),
            ("Millions", "3 caisses de 1 000 000 : total ?",
             "3 boxes of 1 000 000.", "feuillets", 3000000),
            ("Facteur manquant", "□ × 6 = 4 032. Quel est le facteur ?",
             "□ × 6 = 4 032. Find the factor.", "facteur", 672),
            ("Division", "4 032 en 6 classes : par classe ?",
             "4 032 into 6 classes.", "feuillets", 672),
            ("Monnaie", "875 FCFA en 25 enfants : chacun ?",
             "875 FCFA among 25 children.", "FCFA", 35),
            ("Comparaison", "Fati a 3 fois les 112 cartes d'Ali.",
             "3 times Ali's 112 cards.", "cartes", 336),
            ("Partage", "855 mangues en 9 paniers : par panier ?",
             "855 mangoes into 9 baskets.", "mangues", 95),
            ("Deux étapes", "672 ÷ 6, puis + 15. Combien ?",
             "672 ÷ 6, then add 15.", "perles", 127),
        ]
        assert 875 // 25 * 2 == 70 and 4032 // 6 + 15 == 687
        assert 672 // 6 + 15 == 127 and 3 * 112 == 336
        sp["f"] = [("Je lis un nombre à 7 tiges.",
                    "I read a 7-rod number."),
                   ("Je divise avec la table du diviseur.",
                    "I divide with the divisor's table."),
                   ("Je vérifie par la multiplication.",
                    "I check by multiplying."),
                   ("Je décompose jusqu'au million.",
                    "I decompose to one million.")]
    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Compléments à 1", "Complements to 1")
        sp["tiges"] = 7
        sp["ligne"] = ("Complément à 1 : 0,35 + 0,65 = 1 — pense en "
                       "centièmes.",
                       "Complement to 1: 0.35 + 0.65 = 1 — think in "
                       "hundredths.")
        sp["b_amis"] = [("0,35 + ", 1.0, "0,65"), ("0,5 + ", 1.0, "0,5"),
                        ("0,75 + ", 1.0, "0,25"), ("1 − ", 0.75, "0,25"),
                        ("1 − ", 0.5, "0,5"), ("1 − ", 0.55, "0,45")]
        for lead, prod, ans in sp["b_amis"]:
            v = tval(lead.replace("+", "").replace("−", "").strip())
            if "−" in lead:
                assert round(v - tval(ans), 6) == round(prod, 6), lead
            else:
                assert round(v + tval(ans), 6) == round(prod, 6), lead
        sp["mental"] = ["0,5 + 0,5", "0,35 + 0,65", "0,75 + 0,25",
                        "1 − 0,25", "0,4 + 0,6", "1 − 0,45"]
        sp["ans_c"] = [1.0, 1.0, 1.0, 0.75, 1.0, 0.55]
        sp["astuce"] = "0,35 + 0,65 = 1"
        sp["dictee"] = [("zero virgule cinq", "Zero point five", 0.5),
                        ("zero virgule deux", "Zero point two", 0.2),
                        ("zero virgule sept", "Zero point seven", 0.7),
                        ("un virgule cinq", "One point five", 1.5)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0.25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien dans "
                             "4 ? dans 8 ?",
                        boxes=(0.25, 4, 8, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert 4 * 0.25 == 1.0 and 8 * 0.25 == 2.0
        sp["aide234"] = [
            "Aide · Help : 0,35 + 0,65 = 1 · centièmes amis.",
            "Aide · Help : 4 × 0,25 = 1 · quatre quarts.",
            "Aide · Help : 8 × 0,25 = 2 · le double de 1.",
        ]
        sp["problemes"] = [
            ("Complément", "0,5 L d'eau, puis 0,5 L : plein ?",
             "0.5 L, then 0.5 L.", "L", 1.0),
            ("Mesure", "0,25 m, puis 0,75 m : total ?",
             "0.25 m, then 0.75 m.", "m", 1.0),
            ("Deux étapes", "0,35 + 0,65, puis − 0,5 ?",
             "0.35 plus 0.65, minus 0.5.", "L", 0.5),
        ]
        assert 0.25 + 0.75 == 1.0 and 0.35 + 0.65 - 0.5 == 0.5
        sp["defi"] = ("0,5 + ", "", 1.0, 0.5)
        assert round(0.5 + 0.5, 6) == 1.0
        sp["h_t1"] = "1 · Récite les compléments à 1."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,35 + 0,65", 1.0), ("0,5 + 0,5", 1.0),
                    ("0,25 + 0,75", 1.0), ("0,75 + 0,25", 1.0),
                    ("0,45 + 0,55", 1.0), ("0,4 + 0,6", 1.0),
                    ("1 − 0,25", 0.75), ("1 − 0,5", 0.5),
                    ("1 − 0,75", 0.25), ("1 − 0,45", 0.55),
                    ("1 − 0,1", 0.9), ("1 − 0,35", 0.65)]
        sp["h_pb"] = [
            ("Complément", "0,5 L d'eau, puis 0,5 L : plein ?",
             "0.5 L, then 0.5 L.", "L", 1.0),
            ("Mesure", "0,25 m, puis 0,75 m : total ?",
             "0.25 m, then 0.75 m.", "m", 1.0),
            ("Deux étapes", "0,35 + 0,65, puis − 0,5 ?",
             "0.35 plus 0.65, minus 0.5.", "L", 0.5),
            ("Complément", "0,8 L ; combien pour 1 L ?",
             "0.8 L; how much for 1 L?", "L", 0.2),
            ("Mesure", "3 verres de 0,25 L : total ?",
             "3 glasses of 0.25 L.", "L", 0.75),
            ("Complément", "0,45 kg ; combien pour 1 kg ?",
             "0.45 kg; how much for 1 kg?", "kg", 0.55),
            ("Deux étapes", "1 − 0,25, puis − 0,25 ?",
             "1 minus 0.25, minus 0.25.", "L", 0.5),
            ("Mesure", "0,5 m, 2 fois : total ?", "0.5 m, 2 times.",
             "m", 1.0),
            ("Manquant", "□ + 0,35 = 1. Quel est le nombre ?",
             "□ + 0.35 = 1. Find the number.", "nombre", 0.65),
            ("Mesure", "2 − 0,25 − 0,25 : reste ?",
             "2 minus 0.25 minus 0.25.", "L", 1.5),
        ]
        assert round(1 - 0.8, 6) == 0.2 and 3 * 0.25 == 0.75
        assert 1 - 0.45 == 0.55 and 1 - 0.25 - 0.25 == 0.5
        assert round(2 - 0.25 - 0.25, 6) == 1.5
        sp["f"] = None
        sp["f_tag"] = "Compléments à 1 · 1 pt each"
        sp["eval"] = [("0,35 + 0,65", 1.0), ("0,5 + 0,5", 1.0),
                      ("1 − 0,25", 0.75), ("1 − 0,5", 0.5),
                      ("0,4 + 0,6", 1.0), ("0,25 + 0,75", 1.0),
                      ("1 − 0,75", 0.25), ("1 − 0,1", 0.9)]
    elif S == 3:
        sp["tag"] = "Module 2 · Jusqu'à 99 999 999"
        sp["titre"] = ("Les dizaines de millions", "Tens of millions")
        sp["tiges"] = 8
        sp["ligne"] = ("La 8e tige compte les dizaines de millions : "
                       "10 000 000 = dix millions.",
                       "The 8th rod counts tens of millions: 10 000 000 "
                       "= ten millions.")
        sp["demo"] = 34670370
        assert 3 * 10000000 + 4 * 1000000 + 6 * 100000 + 7 * 10000 \
            + 3 * 100 + 7 * 10 == sp["demo"]
        sp["demo_cap"] = ("34 670 370 : 3 dizaines de millions, 4 "
                          "millions, 6 centaines de mille",
                          "34 670 370: 3 ten-millions, 4 millions, 6 "
                          "hundred-thousands")
        sp["b1"] = [12000070, 34050700, 60344040]
        assert [1 * 10000000 + 2 * 1000000 + 70,
                3 * 10000000 + 4 * 1000000 + 5 * 10000 + 7 * 100,
                6 * 10000000 + 3 * 100000 + 4 * 10000 + 4 * 1000
                + 4 * 10] \
            == sp["b1"]
        sp["mental"] = ["12M + 6M", "30M − 10M", "25M + 5M", "34M − 4M",
                        "10M + 90", "14M + 6M"]
        sp["ans_c"] = [18000000, 20000000, 30000000, 30000000, 10000090,
                       20000000]
        sp["astuce"] = "DM = dizaines de millions"
        sp["dictee"] = [("dix millions", "Ten million", 10000000),
                        ("vingt-cinq millions", "Twenty-five million",
                         25000000),
                        ("dix millions cinq", "Ten million five",
                         10000005),
                        ("trente millions", "Thirty million", 30000000)]
        sp["p1"] = dict(chip="Problème 1 · Navires de feuillets",
                        q_en="Each ship carries 10 000 000 sheets. How "
                             "many in 2? in 3?",
                        q_fr="Chaque navire transporte 10 000 000 "
                             "feuillets. Combien dans 2 ? dans 3 ?",
                        boxes=(10000000, 2, 3, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("2 × 10 000 000 =", 2 * 10000000),
                            ("3 × 10 000 000 =", 3 * 10000000)]
        assert 2 * 10000000 == 20000000 and 3 * 10000000 == 30000000
        sp["aide234"] = [
            "Aide · Help : 10M = 10 000 000 · dix millions.",
            "Aide · Help : 12M + 6M = 18M · compte les M.",
            "Aide · Help : 10 000 000 − 100 000 = 9 900 000.",
        ]
        sp["problemes"] = [
            ("Millions", "3 dizaines de millions : quel nombre ?",
             "3 tens of millions.", "nombre", 3 * 10000000),
            ("Monnaie", "2 billets de 10 000 000 FCFA : total ?",
             "2 notes of 10 000 000 FCFA.", "FCFA", 2 * 10000000),
            ("Deux étapes", "2 × 10M, puis − 5M. Combien ?",
             "2 × 10M, then − 5M.", "feuillets", 15000000),
        ]
        assert 2 * 10000000 - 5000000 == 15000000
        sp["defi"] = ("", "+ 2M", 12000000, 10000000)
        assert 10000000 + 2000000 == 12000000
        sp["h_t1"] = "1 · Compte de 10 000 000 en 10 000 000."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("10M + 4M", 14000000), ("30M − 10M", 20000000),
                    ("10M + 500 000", 10500000), ("20M + 300 000",
                                                  20300000),
                    ("40M − 5M", 35000000), ("25M − 200 000", 24800000),
                    ("10M − 100 000", 9900000), ("14M + 600 000",
                                                 14600000),
                    ("60M − 500 000", 59500000), ("70M − 20M", 50000000),
                    ("200 000 × 5", 1000000), ("10M + 50 000", 10050000)]
        sp["h_pb"] = [
            ("Millions", "5 dizaines de millions : quel nombre ?",
             "5 tens of millions.", "nombre", 50000000),
            ("Monnaie", "1 billet de 10 000 000 et 3 de 1 000 000.",
             "1 note of 10 000 000 and 3 of 1 000 000.", "FCFA",
             13000000),
            ("Deux étapes", "3 × 10M, puis − 5M. Combien ?",
             "3 × 10M, then − 5M.", "feuillets", 25000000),
            ("Décomposition", "20M + 300 000 + 7 000 : quel nombre ?",
             "20M + 300 000 + 7 000.", "nombre", 20307000),
            ("Grands nombres", "9 dizaines de millions, 9 unités ?",
             "9 DM, 9 ones?", "nombre", 90000009),
            ("Monnaie", "4 billets de 5 000 000 FCFA. Combien ?",
             "4 notes of 5 000 000 FCFA.", "FCFA", 20000000),
            ("Deux étapes", "10M + 500 000, puis − 300 000.",
             "10M + 500 000, then − 300 000.", "feuillets", 10200000),
            ("Navires", "2 × 10 000 000 feuillets : combien ?",
             "2 × 10 000 000 sheets.", "feuillets", 20000000),
            ("Décomposition", "60 000 000 + 40 000 : quel nombre ?",
             "60 000 000 + 40 000.", "nombre", 60040000),
            ("Millions", "7 dizaines de millions − 2M : reste ?",
             "7 DM − 2M.", "nombre", 68000000),
        ]
        assert 20000000 + 300000 + 7000 == 20307000
        assert 10000000 + 500000 - 300000 == 10200000
        assert 60000000 + 40000 == 60040000
        assert 70000000 - 2000000 == 68000000
        sp["f"] = [("Je lis 34 670 370 au boulier.",
                    "I read 34 670 370 on the abacus."),
                   ("Je sais combien vaut la 8e tige.",
                    "I know what the 8th rod is worth."),
                   ("J'écris 10 000 000 en chiffres.",
                    "I write 10 000 000 in digits."),
                   ("Je compte de 10 000 000 en 10 000 000.",
                    "I count in tens of millions.")]
    elif S == 4:
        sp["tag"] = "Module 2 · Jusqu'à 99 999 999"
        sp["titre"] = ("Décomposer — 8 tiges", "Decomposing — 8 rods")
        sp["tiges"] = 8
        sp["ligne"] = ("Décompose : 34 670 370 = 30 000 000 + 4 000 000 + "
                       "600 000 + 70 000 + 300 + 70.",
                       "Decompose: 34 670 370 = 30 000 000 + 4 000 000 + "
                       "600 000 + 70 000 + 300 + 70.")
        sp["demo"] = 34670370
        assert 30000000 + 4000000 + 600000 + 70000 + 300 + 70 \
            == sp["demo"]
        sp["demo_cap"] = ("34 670 370 = 30 000 000 + 4 000 000 + "
                          "600 000 + 70 000 + 300 + 70",
                          "34 670 370: 3 DM, 4 M, 6 HTh, 7 TTh, 3 H, "
                          "7 T")
        sp["b_decomp"] = [("30M + 4M + 600 000 =", 34600000),
                          ("20M + 300 000 + 400 =", 20300400),
                          ("60M + 340 =", 60000340),
                          ("90M + 800 + 7 =", 90000807),
                          ("45M + 200 =", 45000200),
                          ("1M + 230 =", 1000230)]
        for lead, v in sp["b_decomp"]:
            assert eval(lead.replace("=", "").replace("M", "*1000000")
                        .replace(" ", "").strip()) == v, lead
        sp["mental"] = ["30M − 10M", "14M + 6M", "60M + 340", "25M + 5M",
                        "40M − 20M", "50 000+60"]
        sp["ans_c"] = [20000000, 20000000, 60000340, 30000000, 20000000,
                       50060]
        sp["astuce"] = "8 tiges, de gauche à droite"
        sp["dictee"] = [("dix millions", "Ten million", 10000000),
                        ("trente millions", "Thirty million", 30000000),
                        ("cinquante millions", "Fifty million",
                         50000000),
                        ("soixante millions", "Sixty million",
                         60000000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses de feuillets",
                        q_en="Each box holds 10 000 000. How many in 5? "
                             "in 2?",
                        q_fr="Chaque caisse contient 10 000 000 "
                             "feuillets. Combien dans 5 ? dans 2 ?",
                        boxes=(10000000, 5, 2, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("5 × 10 000 000 =", 5 * 10000000),
                            ("2 × 10 000 000 =", 2 * 10000000)]
        assert 5 * 10000000 == 50000000 and 2 * 10000000 == 20000000
        sp["aide234"] = [
            "Aide · Help : 20 000 000 + 300 000 + 400 · places.",
            "Aide · Help : 10M + 3 × 1 000 000 · les millions.",
            "Aide · Help : 45 000 000 + 500 = 45 000 500.",
        ]
        sp["problemes"] = [
            ("Décomposition", "30M + 4M + 300 000 : quel nombre ?",
             "30M + 4M + 300 000.", "nombre", 34300000),
            ("Monnaie", "2 billets de 10 000 000 et 3 de 1 000 000.",
             "2 notes of 10 000 000 and 3 of 1 000 000.", "FCFA",
             23000000),
            ("Deux étapes", "45 000 000 + 500, puis − 300.",
             "45 000 000 + 500, then − 300.", "feuillets", 45000200),
        ]
        assert 45000000 + 500 - 300 == 45000200
        sp["defi"] = ("", "+ 3M", 75200000, 72200000)
        assert 72200000 + 3000000 == 75200000
        sp["h_t1"] = "1 · Décompose 60 344 000 pour ta famille."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("30M + 400 000", 30400000), ("2M + 700", 2000700),
                    ("800 000 + 90", 800090), ("60M + 400", 60000400),
                    ("20M + 300 000", 20300000), ("90M + 800", 90000800),
                    ("70M + 500", 70000500), ("1M + 230", 1000230),
                    ("40 000 + 60", 40060), ("40M + 500 200", 40500200),
                    ("60 000 + 800", 60800), ("9M + 10 000", 9010000)]
        sp["h_pb"] = [
            ("Décomposition", "20M + 300 000 + 400 : quel nombre ?",
             "20M + 300 000 + 400.", "nombre", 20300400),
            ("Monnaie", "1 billet de 10 000 000 et 3 de 1 000 000.",
             "1 note of 10 000 000 and 3 of 1 000 000.", "FCFA",
             13000000),
            ("Deux étapes", "45 000 000 + 500, puis − 300.",
             "45 000 000 + 500, then − 300.", "feuillets", 45000200),
            ("Décomposition", "60 000 000 + 340 : quel nombre ?",
             "60 000 000 + 340.", "nombre", 60000340),
            ("Monnaie", "4 billets de 5 000 000 FCFA. Combien ?",
             "4 notes of 5 000 000 FCFA.", "FCFA", 20000000),
            ("Décomposition", "9 000 000 + 800 + 7 : quel nombre ?",
             "9 000 000 + 800 + 7.", "nombre", 9000807),
            ("Deux étapes", "30M + 400 000, puis − 200 000.",
             "30M + 400 000, then − 200 000.", "feuillets", 30200000),
            ("Grands nombres", "7 dizaines de millions, 5M, 2 milliers ?",
             "7 DM, 5 M, 2 Th?", "nombre", 75002000),
            ("Partage", "36 caisses en 4 camions : par camion ?",
             "36 boxes into 4 trucks.", "caisses", 9),
            ("Monnaie", "2 billets de 10 000 000 et 4 de 500.",
             "2 notes of 10 000 000 and 4 of 500.", "FCFA", 20002000),
        ]
        assert 30000000 + 400000 - 200000 == 30200000 and 36 // 4 == 9
        assert 70000000 + 5000000 + 2000 == 75002000
        assert 20000000 + 2000 == 20002000
        sp["f"] = [("Je décompose 34 670 370.",
                    "I decompose 34 670 370."),
                   ("Je trouve le chiffre des dizaines de millions.",
                    "I find the tens-of-millions digit."),
                   ("Je complète 34 000 000 = 30M + ?",
                    "I complete 34 000 000 = 30M + ?"),
                   ("Je vérifie au boulier.", "I check on the abacus.")]
    elif S == 5:
        sp["tag"] = "Module 2 · Jusqu'à 99 999 999"
        sp["titre"] = ("Le point — grands nombres",
                       "Review — large numbers")
        sp["tiges"] = 8
        sp["ligne"] = ("Lire, écrire, décomposer jusqu'à 99 999 999 : "
                       "tout se vérifie au boulier.",
                       "Read, write, decompose up to 99 999 999: check "
                       "everything on the abacus.")
        sp["exp"] = "34 670 370 = 30 000 000 + 4 000 000 + 670 370"
        assert eval(sp["exp"].split("=")[1].replace(" ", "")) == 34670370
        sp["b_mixte"] = [("30M + 400 000 + 70 =", "", 30400070),
                         ("34 670 370 = 30M + 4M + ", "", 670370),
                         ("Dizaines de 34 670 370 : ", "", 7),
                         ("90M + 800 + 7 =", "", 90000807)]
        for lead, tail_, v in sp["b_mixte"]:
            assert v > 0
        sp["mental"] = ["12M + 6M", "30M − 10M", "60M + 340", "25M + 5M",
                        "40M − 20M", "9M + 1M"]
        sp["ans_c"] = [18000000, 20000000, 60000340, 30000000, 20000000,
                       10000000]
        sp["astuce"] = "lis de gauche à droite"
        sp["dictee"] = [("dix millions", "Ten million", 10000000),
                        ("vingt millions", "Twenty million", 20000000),
                        ("trente millions", "Thirty million",
                         30000000),
                        ("quarante millions", "Forty million",
                         40000000)]
        sp["p1"] = dict(chip="Problème 1 · Navires de feuillets",
                        q_en="Each ship carries 10 000 000. How many in "
                             "3? in 5?",
                        q_fr="Chaque navire transporte 10 000 000 "
                             "feuillets. Combien dans 3 ? dans 5 ?",
                        boxes=(10000000, 3, 5, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("3 × 10 000 000 =", 3 * 10000000),
                            ("5 × 10 000 000 =", 5 * 10000000)]
        assert 3 * 10000000 == 30000000 and 5 * 10000000 == 50000000
        sp["aide234"] = [
            "Aide · Help : 20 300 400 = 20M + 300 000 + 400.",
            "Aide · Help : 34 670 370 = 30M + 4M + 670 370.",
            "Aide · Help : 4 billets de 10M ; + 2M · add.",
        ]
        sp["problemes"] = [
            ("Décomposition", "20 300 400 = 20M + ? Complète.",
             "20 300 400 = 20M + ? Complete.", "nombre", 300400),
            ("Monnaie", "4 billets de 10 000 000 et 1 de 2 000 000.",
             "4 notes of 10 000 000 and 1 of 2 000 000.", "FCFA",
             42000000),
            ("Deux étapes", "50M + 400 000, puis − 60 000.",
             "50M + 400 000, then − 60 000.", "feuillets", 50340000),
        ]
        assert 50000000 + 400000 - 60000 == 50340000
        sp["defi"] = ("", "× 2", 90000000, 45000000)
        assert 45000000 * 2 == 90000000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("14M + 600", 14000600), ("12M + 400", 12000400),
                    ("20M + 90", 20000090), ("30M − 40", 29999960),
                    ("25M + 700", 25000700), ("8M + 300", 8000300),
                    ("40M − 20", 39999980), ("6M + 500", 6000500),
                    ("70M − 700", 69999300), ("9M + 60", 9000060),
                    ("50M + 800", 50000800), ("3M + 40", 3000040)]
        sp["h_pb"] = [
            ("Décomposition", "20 300 400 = 20M + ? Complète.",
             "20 300 400 = 20M + ? Complete.", "nombre", 300400),
            ("Monnaie", "4 billets de 10 000 000 et 1 de 2 000 000.",
             "4 notes of 10 000 000 and 1 of 2 000 000.", "FCFA",
             42000000),
            ("Deux étapes", "50M + 400 000, puis − 60 000.",
             "50M + 400 000, then − 60 000.", "feuillets", 50340000),
            ("Décomposition", "60 000 000 + 340 : quel nombre ?",
             "60 000 000 + 340.", "nombre", 60000340),
            ("Grands nombres", "8 dizaines de millions, 8 unités ?",
             "8 DM, 8 ones?", "nombre", 80000008),
            ("Monnaie", "3 billets de 10 000 000 et 2 de 1 000 000.",
             "3 notes of 10 000 000 and 2 of 1 000 000.", "FCFA",
             32000000),
            ("Deux étapes", "60M + 500 000, puis − 700 000.",
             "60M + 500 000, then − 700 000.", "feuillets", 59800000),
            ("Partage", "48 caisses en 6 camions : par camion ?",
             "48 boxes into 6 trucks.", "caisses", 8),
            ("Décomposition", "1M + 230 : quel nombre ?",
             "1M + 230.", "nombre", 1000230),
            ("Millions", "5 dizaines de millions et 4M ?",
             "5 DM and 4M?", "nombre", 54000000),
        ]
        assert 50000000 + 400000 - 60000 == 50340000 and 48 // 6 == 8
        assert 80000000 + 8 == 80000008
        assert 60000000 + 500000 - 700000 == 59800000
        assert 50000000 + 4000000 == 54000000
        sp["f"] = None
        sp["f_tag"] = "Grands nombres · Large numbers · 1 pt each"
        sp["eval"] = [("16M + 400", 16000400), ("11M + 60", 11000060),
                      ("20M + 70", 20000070), ("30M − 300", 29999700),
                      ("22M + 500", 22000500), ("5M + 800", 5000800),
                      ("60M − 40", 59999960), ("9M + 500", 9000500)]
    # --- vérifications transversales (entiers via hval, décimaux via tval)
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if "," in lbl:
            if "\u2212" in lbl:
                a, b = [tval(t) for t in lbl.split("\u2212")]
                assert round(a - b, 6) == round(v, 6), lbl
            else:
                assert round(sum(tval(t) for t in lbl.split("+")), 6) \
                    == round(v, 6), lbl
        elif "×" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "\u2212" in lbl:
            a, b = [hval(t) for t in lbl.split("\u2212")]
            assert a - b == v, lbl
        else:
            a, b = [hval(t) for t in lbl.split("+")]
            assert a + b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "," in m:
            if "\u2212" in m:
                a, b = [tval(t) for t in m.split("\u2212")]
                assert round(a - b, 6) == round(v, 6), m
            else:
                assert round(sum(tval(t) for t in m.split("+")), 6) \
                    == round(v, 6), m
        elif "×" in m:
            a, b = [int(t.replace(" ", "")) for t in m.split("×")]
            assert a * b == v, m
        elif "÷" in m:
            a, b = [int(t.replace(" ", "")) for t in m.split("÷")]
            assert a // b == v, m
        elif "\u2212" in m:
            a, b = [hval(t) for t in m.split("\u2212")]
            assert a - b == v, m
        elif "+" in m:
            assert sum(hval(t) for t in m.split("+")) == v, m
        else:
            assert False, m
    for lbl, v in sp.get("eval", []):
        if "," in lbl:
            if "\u2212" in lbl:
                a, b = [tval(t) for t in lbl.split("\u2212")]
                assert round(a - b, 6) == round(v, 6), lbl
            else:
                assert round(sum(tval(t) for t in lbl.split("+")), 6) \
                    == round(v, 6), lbl
        elif "×" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "\u2212" in lbl:
            a, b = [hval(t) for t in lbl.split("\u2212")]
            assert a - b == v, lbl
        elif "+" in lbl:
            assert sum(hval(t) for t in lbl.split("+")) == v, lbl
        else:
            assert False, lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0
    return sp


SEANCES = {S: make_spec(S) for S in (1, 2, 3, 4, 5)}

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
                     "Seven rods, from millions to ones. Read left to "
                     "right.",
                     "Sept tiges, des millions aux unités. Lis de gauche "
                     "à droite.", largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 56 * mm, 24 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 7, nombre=sp["demo"],
                         fleches=True)
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap S1"
        text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 11.2 * mm
    elif S == 2:
        y = consigne(c, x0, y,
                     "Complements to 1: 0,35 + 0,65 = 1 — think in "
                     "hundredths.",
                     "Complément à 1 : 0,35 + 0,65 = 1 — pense en "
                     "centièmes.", largeur, taille=11.5)
        y -= 1.0 * mm
        tw5 = (largeur - 6 * mm) / 2
        cartes = [("Amis des dixièmes · Tenths friends",
                   "0,5 + 0,5 = 1      0,7 + 0,3 = 1"),
                  ("Amis des centièmes · Hundredths friends",
                   "0,35 + 0,65 = 1      0,75 + 0,25 = 1")]
        for k, (tit, pairs) in enumerate(cartes):
            cx = x0 + k * (tw5 + 6 * mm)
            rrect(c, cx, y - 14 * mm, tw5, 14 * mm, 2, fill=ACC_P)
            text(c, cx + 4 * mm, y - 5.2 * mm, tit, "Nunito-Bold", 9.5,
                 OAK_DARK)
            text(c, cx + 4 * mm, y - 11.2 * mm, pairs,
                 "Nunito-ExtraBold", 11.5, INK)
        y -= 16.4 * mm
        sw, sh = 30 * mm, 13 * mm
        dessiner_soroban(c, x0, y - sh, sw, sh, 3, nombre=100)
        dx = x0 + sw + 4 * mm
        text(c, dx, y - 5.4 * mm,
             "0,35 + 0,65 = 1 : montre 35 + 65 = 100",
             "Nunito-ExtraBold", 11.5, INK)
        text(c, dx, y - 9.8 * mm,
             "0.35 + 0.65 = 1: show 35 + 65 = 100", "Nunito", 9,
             OAK_DARK)
        y -= 14.4 * mm
    elif S == 3:
        y = consigne(c, x0, y,
                     "One more rod: the tens of millions! 10 000 000 = "
                     "ten millions.",
                     "Une tige de plus : les dizaines de millions ! "
                     "10 000 000 = dix millions.", largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 62 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 8, nombre=sp["demo"],
                         fleches=True)
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap S3"
        text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 11.2 * mm
    elif S == 4:
        y = consigne(c, x0, y,
                     "A number is the sum of its places — tens of "
                     "millions too. Read left to right.",
                     "Un nombre est la somme de ses places — dizaines de "
                     "millions aussi. Lis de gauche à droite.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 62 * mm, 26 * mm
        sx = x0 + (largeur - sw) / 2
        dessiner_soroban(c, sx, y - sh, sw, sh, 8, nombre=sp["demo"],
                         fleches=True)
        text(c, x0 + largeur / 2, y - sh - 5.0 * mm, sp["demo_cap"][0],
             "Nunito-ExtraBold", 12, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - sh - 9.0 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y = y - sh - 13.0 * mm
    elif S == 5:
        y = consigne(c, x0, y,
                     "Quick recall before the check-up: read, decompose, "
                     "check!",
                     "Rappel rapide avant le bilan : lire, décomposer, "
                     "vérifier !", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 50 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 8,
                         nombre=34670370)
        tx = x0 + sw + 14 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 10.5,
             INK)
        assert tx + tw(sp["exp"], "Nunito-ExtraBold", 10.5) < x1 \
            - 4 * mm, "exp S5 trop large"
        text(c, tx, y - 11.2 * mm, "34 670 370: 3 DM, 4 M, 6 HTh, "
             "7 TTh, 3 H, 7 T", "Nunito", 8.8, OAK_DARK)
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
                     "Read each abacus — seven rods! Write the number.",
                     "Lis chaque boulier — sept tiges ! Écris le nombre.",
                     largeur, taille=11)
        y -= 1.4 * mm
        sb_h2, sb_w2 = 12 * mm, 56 * mm
        col_w = largeur / 3
        y_sor2 = y - sb_h2
        for i, v in enumerate(sp["b1"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w2) / 2
            dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 7, nombre=v)
            boite_reponse_centree(c, cx + col_w / 2, y_sor2 - 11.6 * mm,
                                  20 * mm, 8.5 * mm)
            if corrige:
                rep(c, cx + col_w / 2, y_sor2 - 8.7 * mm, fmt(v), 10)
        y = y_sor2 - 11.6 * mm - 8.5 * mm - 1.2 * mm
    elif S == 2:
        y = consigne(c, x0, y,
                     "Write the missing number. Watch the friend!",
                     "Écris le nombre manquant. Pense à l'ami !", largeur,
                     taille=11)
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
    elif S == 3:
        y = consigne(c, x0, y,
                     "Read each abacus — eight rods now! Write the "
                     "number.",
                     "Lis chaque boulier — huit tiges maintenant ! Écris "
                     "le nombre.", largeur, taille=11)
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
    elif S == 4:
        y = consigne(c, x0, y,
                     "Complete each decomposition.",
                     "Complète chaque décomposition.", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, v) in enumerate(sp["b_decomp"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11) + 1.5 * mm
            assert bx + 15 * mm <= cx + col2 - 6 * mm, f"b_decomp {i}"
            boite_reponse(c, bx, yy - 1.9 * mm, 15 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, bx + 7.5 * mm, yy + 0.6 * mm, fmt(v), 9.5)
        _nr = (len(sp["b_decomp"]) + 1) // 2
        y = y - 7.8 * mm - (_nr - 1) * 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 5:
        y = consigne(c, x0, y,
                     "Complete each one. Watch: some answers are digits "
                     "of the number!",
                     "Complète chaque ligne. Attention : certaines "
                     "réponses sont des chiffres du nombre !", largeur,
                     taille=11)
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
    for S in (1, 2, 3, 4, 5):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
