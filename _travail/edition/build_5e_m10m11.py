#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
5e — Module M11 (S30–35 : la révision — grands nombres, ÷ et ×,
décimaux, bilan 1 en S33, problèmes et mesures, grande révision en
S35). Niveau 9 (G8) — EN : IB MYP 3. Soroban 8 tiges. Évaluations /8
en S33 et S35.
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
    if S == 30:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — grands nombres",
                       "Review — large numbers")
        sp["tiges"] = 8
        sp["ligne"] = ("Décomposer, additionner, soustraire : chaque "
                       "tige garde sa place.",
                       "Decompose, add, subtract: every rod keeps its "
                       "place.")
        sp["exp"] = "34 670 370 = 30 000 000 + 4 000 000 + 670 370"
        assert 30000000 + 4000000 + 670370 == 34670370
        sp["exp_sous"] = "3 ten-millions, 4 millions, 670 370"
        sp["exp_sor"] = 34670370
        sp["b_mixte"] = [("34 670 000 + 25 000 =", "", 34695000),
                         ("24 000 350 − 240 000 =", "", 23760350),
                         ("3 000 000 + 400 000 + 7 000 =", "", 3407000),
                         ("8 750 000 ÷ 25 =", "", 350000)]
        assert 34670000 + 25000 == 34695000
        assert 24000350 - 240000 == 23760350
        assert 3000000 + 400000 + 7000 == 3407000
        assert 8750000 // 25 == 350000
        sp["mental"] = ["45 000 + 25 000", "96 000 − 3 000",
                        "3 400 + 600", "12 000 − 800", "34 000 + 6 000",
                        "960 + 40"]
        sp["ans_c"] = [70000, 93000, 4000, 11200, 40000, 1000]
        assert sp["ans_c"] == [45000 + 25000, 93000, 4000, 11200,
                               40000, 1000]
        sp["astuce"] = "décompose, vérifie au boulier"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("quarante mille", "Forty thousand", 40000),
                        ("sept cents", "Seven hundred", 700),
                        ("douze mille", "Twelve thousand", 12000)]
        sp["p1"] = dict(chip="Problème 1 · Liasses de billets",
                        q_en="Each bundle holds 100 000 FCFA. How much "
                             "in 4? in 5?",
                        q_fr="Chaque liasse contient 100 000 FCFA. "
                             "Combien dans 4 ? dans 5 ?",
                        packs=[100000] * 5,
                        cap_fig="5 liasses de 100 000 FCFA · 5 bundles of 100 000",
                        unite="FCFA")
        sp["p1"]["rows"] = [("4 × 100 000 =", 400000),
                            ("5 × 100 000 =", 500000)]
        assert 4 * 100000 == 400000 and 5 * 100000 == 500000
        sp["aide234"] = [
            "Aide · Help : décompose 34 670 370 en tiges.",
            "Aide · Help : 24 000 350 − 240 000 = 23 760 350.",
            "Aide · Help : 8 750 000 ÷ 25 = 350 000.",
        ]
        sp["problemes"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Deux étapes", "12 000 ÷ 4, puis × 7 ?",
             "12 000 ÷ 4, then × 7.", "perles", 21000),
        ]
        assert 12000 // 4 * 7 == 21000
        sp["defi"] = ("", "+ 25 000", 34695000, 34670000)
        assert 34670000 + 25000 == 34695000
        sp["h_t1"] = "1 · Refais ta dictée de grands nombres."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 000 + 25 000", 70000), ("96 000 − 3 000", 93000),
                    ("3 400 + 600", 4000), ("12 000 − 800", 11200),
                    ("34 000 + 6 000", 40000), ("960 + 40", 1000),
                    ("1 200 + 800", 2000), ("23 000 + 7 000", 30000),
                    ("96 ÷ 8 + 400", 412), ("45 × 24", 1080),
                    ("1080 − 300", 780), ("60 ÷ 4 + 25", 40)]
        sp["h_pb"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
            ("Deux étapes", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "crayons", 780),
            ("Manquant", "□ + 800 = 848. Le nombre ?",
             "□ + 800 = 848. Find it.", "nombre", 48),
            ("Facteur manquant", "□ × 24 = 1 080 : facteur ?",
             "□ × 24 = 1 080.", "facteur", 45),
            ("Comparaison", "2 fois les 12 000 billes d'Ali.",
             "2 times 12 000 marbles.", "billes", 24000),
            ("Division", "34 670 370 en 5 parts : par part ?",
             "34 670 370 into 5 shares.", "feuillets", 6934074),
            ("Deux étapes", "12 000 ÷ 4, puis × 7 ?",
             "12 000 ÷ 4, then × 7.", "perles", 21000),
            ("Profondeur", "Plongée à −24 m, remonte de 20 m.",
             "Dive −24 m, up 20 m.", "m", -4),
        ]
        sp["f"] = [("Je décompose les grands nombres.",
                    "I decompose large numbers."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus."),
                   ("Je pose chaque étape.",
                    "I write every step."),
                   ("Je réponds avec l'unité.",
                    "I answer with the unit.")]
    elif S == 31:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — ÷ et ×", "Review — ÷ and ×")
        sp["tiges"] = 8
        sp["ligne"] = ("Warizan et produits partiels : la table pilote "
                       "chaque tige.",
                       "Warizan and partial products: the table drives "
                       "every rod.")
        sp["exp"] = "96 000 096 ÷ 8 = 12 000 012"
        assert 96000096 // 8 == 12000012
        sp["exp_sous"] = "warizan: the table of 8 drives each rod"
        sp["exp_sor"] = 12000012
        sp["b_mixte"] = [("9600 ÷ 8 =", "", 1200),
                         ("346 × 27 =", "", 9342),
                         ("875 ÷ 25 =", "", 35),
                         ("2345 × 36 =", "", 84420)]
        assert 9600 // 8 == 1200
        assert 346 * 27 == 9342
        assert 875 // 25 == 35
        assert 2345 * 36 == 84420
        sp["mental"] = ["9600 ÷ 8", "875 ÷ 25", "346 × 27",
                        "2345 × 36", "672 ÷ 56", "250 × 36"]
        sp["ans_c"] = [1200, 35, 9342, 84420, 12, 9000]
        assert sp["ans_c"] == [1200, 35, 9342, 84420, 12, 9000]
        sp["astuce"] = "table du diviseur"
        sp["dictee"] = [("deux mille douze", "Two thousand twelve",
                         2012),
                        ("quatre-vingt mille", "Eighty thousand",
                         80000),
                        ("trois millions", "Three million", 3000000),
                        ("cinq cents", "Five hundred", 500)]
        sp["p1"] = dict(chip="Problème 1 · Navires de feuillets",
                        q_en="Each ship carries 5 000 sheets. How many "
                             "in 8? in 25?",
                        q_fr="Chaque navire transporte 5 000 feuillets. "
                             "Combien dans 8 ? dans 25 ?",
                        packs=[5000] * 8,
                        cap_fig="8 navires de 5 000 feuillets · 8 ships of 5 000",
                        unite="feuillets")
        sp["p1"]["rows"] = [("8 × 5000 =", 40000),
                            ("25 × 5000 =", 125000)]
        assert 8 * 5000 == 40000 and 25 * 5000 == 125000
        sp["aide234"] = [
            "Aide · Help : 96 000 096 ÷ 8, tige par tige.",
            "Aide · Help : 346 × 27 = 9 342.",
            "Aide · Help : 2 345 × 36 = 84 420.",
        ]
        sp["problemes"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 9342),
            ("Deux étapes", "34560 ÷ 8, puis + 400 ?",
             "34560 ÷ 8, then + 400.", "perles", 4720),
        ]
        assert 34560 // 8 + 400 == 4720
        sp["defi"] = ("", "× 8", 96000096, 12000012)
        assert 12000012 * 8 == 96000096
        sp["h_t1"] = "1 · Refais 96 000 096 ÷ 8 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("9600 ÷ 8", 1200), ("875 ÷ 25", 35),
                    ("346 × 27", 9342), ("672 ÷ 56", 12),
                    ("2345 × 36", 84420), ("936 ÷ 78", 12),
                    ("250 × 36", 9000), ("512 ÷ 8", 64),
                    ("123 × 45", 5535), ("45600 ÷ 38", 1200),
                    ("305 × 24", 7320), ("1200 × 45", 54000)]
        sp["h_pb"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 9342),
            ("Division", "8 750 000 en 25 parts : par part ?",
             "8 750 000 into 25 shares.", "perles", 350000),
            ("Produits partiels", "2 345 cahiers × 36 classes ?",
             "2 345 books × 36 classes.", "cahiers", 84420),
            ("Facteur manquant", "□ × 8 = 96 000 096 : facteur ?",
             "□ × 8 = 96 000 096.", "facteur", 12000012),
            ("Division", "936 en 78 parts : par part ?",
             "936 into 78 shares.", "perles", 12),
            ("Comparaison", "3 fois les 2 340 billes d'Ali.",
             "3 times 2 340 marbles.", "billes", 7020),
            ("Deux étapes", "34560 ÷ 8, puis + 400 ?",
             "34560 ÷ 8, then + 400.", "perles", 4720),
            ("Manquant", "□ × 27 = 9 342. Le nombre ?",
             "□ × 27 = 9 342. Find it.", "nombre", 346),
            ("Deux étapes", "250 × 36, puis − 500 ?",
             "250 × 36, then − 500.", "perles", 8500),
        ]
        assert 936 // 78 == 12
        assert 3 * 2340 == 7020
        assert 250 * 36 - 500 == 8500
        sp["f"] = [("Je divise avec la table du diviseur.",
                    "I divide with the divisor's table."),
                   ("Je multiplie en produits partiels.",
                    "I multiply in partial products."),
                   ("Je vérifie par la multiplication.",
                    "I check by multiplying."),
                   ("Je garde le zéro sur sa tige.",
                    "I keep the zero on its rod.")]
    elif S == 32:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — décimaux", "Review — decimals")
        sp["tiges"] = 8
        sp["ligne"] = ("Amis des centièmes, virgule décalée : tout "
                       "tient à un crân.",
                       "Hundredths friends, shifted comma: everything "
                       "hangs on one place.")
        sp["exp"] = "0,35 × 100 = 35"
        assert round(0.35 * 100, 6) == 35
        sp["exp_sous"] = "shift the comma two places"
        sp["exp_sor"] = 35
        sp["b_mixte"] = [("0,25 + 0,75 =", "", 1.0),
                         ("1 − 0,45 =", "", 0.55),
                         ("0,5 × 10 =", "", 5.0),
                         ("0,25 × 100 =", "", 25)]
        assert round(0.25 + 0.75, 6) == 1.0
        assert round(1 - 0.45, 6) == 0.55
        assert round(0.5 * 10, 6) == 5.0
        assert round(0.25 * 100, 6) == 25
        sp["mental"] = ["0,25 + 0,75", "1 − 0,45", "0,5 × 10",
                        "0,25 × 100", "0,4 + 0,6", "1 − 0,2"]
        sp["ans_c"] = [1.0, 0.55, 5.0, 25, 1.0, 0.8]
        sp["astuce"] = "amis des centièmes, virgule"
        sp["dictee"] = [("zero virgule cinq", "Zero point five", 0.5),
                        ("zero virgule deux", "Zero point two", 0.2),
                        ("un virgule cinq", "One point five", 1.5),
                        ("zero virgule huit", "Zero point eight", 0.8)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0,25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien dans "
                             "4 ? dans 8 ?",
                        packs=[0.25] * 4,
                        cap_fig="4 verres de 0,25 L · 4 glasses of 0.25 L",
                        unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert round(4 * 0.25, 6) == 1.0
        assert round(8 * 0.25, 6) == 2.0
        sp["aide234"] = [
            "Aide · Help : 0,25 + 0,75 = 1 · centièmes amis.",
            "Aide · Help : 0,5 × 10 = 5 · décale la virgule.",
            "Aide · Help : 1 − 0,45 = 0,55.",
        ]
        sp["problemes"] = [
            ("Complément", "0,35 : combien pour 1 ?",
             "0.35: how much for 1?", "L", 0.65),
            ("Virgule", "0,45 × 10 : total ?",
             "0.45 × 10.", "L", 4.5),
            ("Deux étapes", "0,75 × 10, puis − 2 ?",
             "0.75 × 10, then − 2.", "L", 5.5),
        ]
        assert round(1 - 0.35, 6) == 0.65
        assert round(0.45 * 10, 6) == 4.5
        assert round(0.75 * 10 - 2, 6) == 5.5
        sp["defi"] = ("0,35 + ", "", 1, 0.65)
        assert round(0.35 + 0.65, 6) == 1
        sp["h_t1"] = "1 · Récite les amis des centièmes."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,25 + 0,75", 1.0), ("1 − 0,45", 0.55),
                    ("0,5 × 10", 5.0), ("0,25 × 100", 25),
                    ("0,4 + 0,6", 1.0), ("1 − 0,2", 0.8),
                    ("0,75 + 0,25", 1.0), ("0,12 × 10", 1.2),
                    ("2,5 × 100", 250), ("0,35 × 10", 3.5),
                    ("1 − 0,75", 0.25), ("0,45 × 10", 4.5)]
        sp["h_pb"] = [
            ("Complément", "0,35 + □ = 1 : combien ?",
             "0.35 + □ = 1.", "L", 0.65),
            ("Virgule", "0,45 × 10 : total ?",
             "0.45 × 10.", "L", 4.5),
            ("Complément", "0,4 L, puis 0,6 L : plein ?",
             "0.4 L, then 0.6 L.", "L", 1.0),
            ("Virgule", "2,5 × 100 : total ?",
             "2.5 × 100.", "L", 250),
            ("Manquant", "0,5 × □ = 25. Le facteur ?",
             "0.5 × □ = 25. Find it.", "nombre", 50),
            ("Deux étapes", "0,75 × 10, puis − 2 ?",
             "0.75 × 10, then − 2.", "L", 5.5),
            ("Comparaison", "2 fois les 1,5 L d'Ali.",
             "2 times 1.5 L.", "L", 3.0),
            ("Écoute", "1,2 kg, puis − 0,2 kg ?",
             "1.2 kg, then − 0.2 kg.", "kg", 1.0),
            ("Complément", "0,25 + 0,25 : total ?",
             "0.25 plus 0.25.", "L", 0.5),
            ("Manquant", "0,25 × □ = 25. Le facteur ?",
             "0.25 × □ = 25. Find it.", "nombre", 100),
        ]
        assert round(2 * 1.5, 6) == 3.0
        assert round(1 - 0.35, 6) == 0.65
        assert round(25 / 0.5, 6) == 50
        assert round(25 / 0.25, 6) == 100
        sp["f"] = [("Je complète les décimaux à 1.",
                    "I complete decimals to 1."),
                   ("Je décale la virgule.",
                    "I shift the comma."),
                   ("Je repère dixièmes et centièmes.",
                    "I spot tenths and hundredths."),
                   ("Je vérifie au boulier.",
                    "I check on the abacus.")]
    elif S == 33:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Le bilan 1", "Check-up 1")
        sp["tiges"] = 8
        sp["ligne"] = ("Grands nombres, ÷ et × : relis, pose, vérifie — "
                       "tout au boulier.",
                       "Large numbers, ÷ and ×: read, pose, check — all "
                       "on the abacus.")
        sp["exp"] = "34 670 370 ÷ 5 = 6 934 074"
        assert 34670370 // 5 == 6934074
        sp["exp_sous"] = "the table of 5 drives each rod"
        sp["exp_sor"] = 6934074
        sp["b_mixte"] = [("24 000 350 − 240 000 =", "", 23760350),
                         ("34 670 000 + 25 000 =", "", 34695000),
                         ("2345 × 36 =", "", 84420),
                         ("8 750 000 ÷ 25 =", "", 350000)]
        assert 24000350 - 240000 == 23760350
        assert 34670000 + 25000 == 34695000
        assert 2345 * 36 == 84420
        assert 8750000 // 25 == 350000
        sp["mental"] = ["45 000 + 25 000", "9600 ÷ 8", "346 × 27",
                        "12 000 − 800", "875 ÷ 25", "1080 − 300"]
        sp["ans_c"] = [70000, 1200, 9342, 11200, 35, 780]
        assert sp["ans_c"] == [70000, 1200, 9342, 11200, 35, 780]
        sp["astuce"] = "relis, pose, vérifie"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("quarante mille", "Forty thousand", 40000),
                        ("deux mille douze", "Two thousand twelve",
                         2012),
                        ("cinq cents", "Five hundred", 500)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="Each bag holds 250 000 marbles. How many "
                             "in 2? in 4?",
                        q_fr="Chaque sac contient 250 000 billes. "
                             "Combien dans 2 ? dans 4 ?",
                        packs=[250000] * 4,
                        cap_fig="4 sacs de 250 000 billes · 4 bags of 250 000",
                        unite="billes")
        sp["p1"]["rows"] = [("2 × 250 000 =", 500000),
                            ("4 × 250 000 =", 1000000)]
        assert 2 * 250000 == 500000 and 4 * 250000 == 1000000
        sp["aide234"] = [
            "Aide · Help : 34 670 370 ÷ 5 = 6 934 074.",
            "Aide · Help : 2 345 × 36 = 84 420.",
            "Aide · Help : 8 750 000 ÷ 25 = 350 000.",
        ]
        sp["problemes"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Deux étapes", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "crayons", 780),
        ]
        sp["defi"] = ("", "+ 25 000", 34695000, 34670000)
        assert 34670000 + 25000 == 34695000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 000 + 25 000", 70000), ("9600 ÷ 8", 1200),
                    ("346 × 27", 9342), ("12 000 − 800", 11200),
                    ("875 ÷ 25", 35), ("1080 − 300", 780),
                    ("2345 × 36", 84420), ("512 ÷ 8", 64),
                    ("672 ÷ 56", 12), ("96 ÷ 8 + 400", 412),
                    ("123 × 45", 5535), ("60 ÷ 4 + 25", 40)]
        sp["h_pb"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 9342),
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Deux étapes", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "crayons", 780),
            ("Facteur manquant", "□ × 24 = 1 080 : facteur ?",
             "□ × 24 = 1 080.", "facteur", 45),
            ("Division", "34 670 370 en 5 parts : par part ?",
             "34 670 370 into 5 shares.", "feuillets", 6934074),
            ("Comparaison", "2 fois les 12 000 billes d'Ali.",
             "2 times 12 000 marbles.", "billes", 24000),
            ("Deux étapes", "34560 ÷ 8, puis + 400 ?",
             "34560 ÷ 8, then + 400.", "perles", 4720),
            ("Manquant", "□ × 27 = 9 342. Le nombre ?",
             "□ × 27 = 9 342. Find it.", "nombre", 346),
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
        ]
        sp["f"] = None
        sp["f_tag"] = "Révision · Mixed review · 1 pt each"
        sp["eval"] = [("45 × 24", 1080), ("1080 − 300", 780),
                      ("9600 ÷ 8", 1200), ("875 ÷ 25", 35),
                      ("346 × 27", 9342), ("936 ÷ 78", 12),
                      ("12 000 − 800", 11200), ("2345 × 36", 84420)]
    elif S == 34:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — problèmes et mesures",
                       "Review — problems, measures")
        sp["tiges"] = 8
        sp["ligne"] = ("Une étape à la fois : règle de trois, aire, "
                       "conversions.",
                       "One step at a time: rule of three, area, "
                       "conversions.")
        sp["exp"] = "5 × 1000 = 5 000"
        assert 5 * 1000 == 5000
        sp["exp_sous"] = "5 kg = 5 000 g ; area = L × l"
        sp["exp_sor"] = 5000
        sp["b_mixte"] = [("2 × (5 + 3) =", "", 16),
                         ("15 000 ÷ 3 × 5 =", "", 25000),
                         ("5 × 3 =", "", 15),
                         ("45 × 24 − 300 =", "", 780)]
        assert 2 * (5 + 3) == 16
        assert 15000 // 3 * 5 == 25000
        assert 5 * 3 == 15
        assert 45 * 24 - 300 == 780
        sp["mental"] = ["2 × (5 + 3)", "15 000 ÷ 3", "5 × 3",
                        "45 × 24", "7 × 100", "5000 × 5"]
        sp["ans_c"] = [16, 5000, 15, 1080, 700, 25000]
        assert sp["ans_c"] == [16, 5000, 15, 1080, 700, 25000]
        sp["astuce"] = "une étape à la fois"
        sp["dictee"] = [("cinq mille", "Five thousand", 5000),
                        ("douze mille", "Twelve thousand", 12000),
                        ("sept cents", "Seven hundred", 700),
                        ("quinze mille", "Fifteen thousand", 15000)]
        sp["p1"] = dict(chip="Problème 1 · Livres",
                        q_en="3 books cost 15 000 FCFA. One book? And 5 "
                             "books?",
                        q_fr="3 livres coûtent 15 000 FCFA. Un livre ? Et "
                             "5 livres ?",
                        packs=[15000] * 3,
                        cap_fig="3 livres pour 15 000 FCFA · 3 books for 15 000",
                        unite="FCFA")
        sp["p1"]["rows"] = [("15 000 ÷ 3 =", 5000), ("5000 × 5 =",
                                                     25000)]
        assert 15000 // 3 == 5000 and 5000 * 5 == 25000
        sp["aide234"] = [
            "Aide · Help : 15 000 ÷ 3 = 5 000, puis × 5.",
            "Aide · Help : aire = 5 × 3 = 15.",
            "Aide · Help : 5 kg = 5 000 g.",
        ]
        sp["problemes"] = [
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
            ("Aire", "Aire de 5 cm sur 3 cm ?", "Area of 5 by 3.",
             "cm", 15),
            ("Masse", "5 kg en grammes ?", "5 kg in grams.", "g",
             5000),
        ]
        sp["defi"] = ("2 × (5 + ", "", 16, 3)
        assert 2 * (5 + 3) == 16
        sp["h_t1"] = "1 · Récite : 1 kg = 1 000 g."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2 × (5 + 3)", 16), ("15 000 ÷ 3", 5000),
                    ("5000 × 5", 25000), ("5 × 1000", 5000),
                    ("12 × 1000", 12000), ("45 × 24 − 300", 780),
                    ("7 × 100", 700), ("125 × 10", 1250),
                    ("60 ÷ 4 + 25", 40), ("2 × (8 + 2)", 20),
                    ("8 × 2", 16), ("96 ÷ 8 + 400", 412)]
        sp["h_pb"] = [
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
            ("Aire", "Aire de 5 cm sur 3 cm ?", "Area of 5 by 3.",
             "cm", 15),
            ("Périmètre", "Périmètre de 5 cm sur 3 cm ?",
             "Perimeter of 5 by 3.", "cm", 16),
            ("Masse", "5 kg en grammes ?", "5 kg in grams.", "g",
             5000),
            ("Longueur", "12 km en mètres ?", "12 km in meters.", "m",
             12000),
            ("Contenance", "7 L en centilitres ?",
             "7 L in centilitres.", "cL", 700),
            ("Deux étapes", "45 cartons de 24, puis − 300 ?",
             "45 cartons of 24, then − 300.", "crayons", 780),
            ("Partage", "12 000 FCFA en 3 parts égales ?",
             "12 000 FCFA in 3 shares.", "FCFA", 4000),
            ("Manquant", "□ × 1000 = 12 000. Le facteur ?",
             "□ × 1000 = 12 000. Find it.", "nombre", 12),
            ("Facteur manquant", "□ × 3 = 15 : facteur ?",
             "□ × 3 = 15.", "facteur", 5),
        ]
        sp["f"] = [("Je cherche le prix d'un.",
                    "I find the unit price."),
                   ("Je calcule l'aire et le tour.",
                    "I compute area and around."),
                   ("Je convertis kg, km, L.",
                    "I convert kg, km, L."),
                   ("Je réponds avec l'unité.",
                    "I answer with the unit.")]
    elif S == 35:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Grande révision — bilan 2",
                       "Big review — check-up 2")
        sp["tiges"] = 8
        sp["ligne"] = ("Tout l'année au boulier : relis, pose, "
                       "vérifie, réponds.",
                       "The whole year on the abacus: read, pose, "
                       "check, answer.")
        sp["exp"] = "96 000 096 ÷ 8 = 12 000 012"
        assert 96000096 // 8 == 12000012
        sp["exp_sous"] = "warizan: the table of 8 drives each rod"
        sp["exp_sor"] = 12000012
        sp["b_mixte"] = [("96 000 096 ÷ 8 =", "", 12000012),
                         ("2 × (5 + 3) =", "", 16),
                         ("0,35 + 0,65 =", "", 1.0),
                         ("2345 × 36 =", "", 84420)]
        assert 96000096 // 8 == 12000012
        assert 2 * (5 + 3) == 16
        assert round(0.35 + 0.65, 6) == 1.0
        assert 2345 * 36 == 84420
        sp["mental"] = ["96 ÷ 8", "0,25 + 0,75", "45 × 24", "5 × 1000",
                        "2 × (5 + 3)", "1080 − 300"]
        sp["ans_c"] = [12, 1.0, 1080, 5000, 16, 780]
        assert sp["ans_c"] == [12, 1.0, 1080, 5000, 16, 780]
        sp["astuce"] = "relis, pose, vérifie"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("douze mille", "Twelve thousand", 12000),
                        ("un million", "One million", 1000000)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0,25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien dans "
                             "4 ? dans 8 ?",
                        packs=[0.25] * 4,
                        cap_fig="4 verres de 0,25 L · 4 glasses of 0.25 L",
                        unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert round(4 * 0.25, 6) == 1.0
        assert round(8 * 0.25, 6) == 2.0
        sp["aide234"] = [
            "Aide · Help : 96 000 096 ÷ 8 = 12 000 012.",
            "Aide · Help : 0,35 + 0,65 = 1.",
            "Aide · Help : aire = 5 × 3 = 15.",
        ]
        sp["problemes"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Complément", "0,35 : combien pour 1 ?",
             "0.35: how much for 1?", "L", 0.65),
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
        ]
        sp["defi"] = ("", "+ 800", 848, 48)
        assert 48 + 800 == 848
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("9600 ÷ 8", 1200), ("0,25 + 0,75", 1.0),
                    ("45 × 24", 1080), ("5 × 1000", 5000),
                    ("2 × (5 + 3)", 16), ("1080 − 300", 780),
                    ("0,45 × 10", 4.5), ("12 000 − 800", 11200),
                    ("875 ÷ 25", 35), ("5000 × 5", 25000),
                    ("2 × (8 + 2)", 20), ("96 ÷ 8 + 400", 412)]
        sp["h_pb"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Complément", "0,35 + □ = 1 : combien ?",
             "0.35 + □ = 1.", "L", 0.65),
            ("Règle de trois", "3 livres coûtent 15 000 FCFA. Et 5 ?",
             "3 books cost 15 000. And 5?", "FCFA", 25000),
            ("Aire", "Aire de 5 cm sur 3 cm ?", "Area of 5 by 3.",
             "cm", 15),
            ("Masse", "5 kg en grammes ?", "5 kg in grams.", "g",
             5000),
            ("Deux étapes", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "crayons", 780),
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Deux étapes", "0,5 × 10, puis + 20 ?",
             "0.5 × 10, then + 20.", "L", 25),
            ("Périmètre", "Périmètre de 5 cm sur 3 cm ?",
             "Perimeter of 5 by 3.", "cm", 16),
            ("Comparaison", "2 fois les 12 000 billes d'Ali.",
             "2 times 12 000 marbles.", "billes", 24000),
        ]
        assert 2 * 12000 == 24000
        sp["f"] = None
        sp["f_tag"] = "Grande révision · Big review · 1 pt each"
        sp["eval"] = [("9600 ÷ 8", 1200), ("0,25 + 0,75", 1.0),
                      ("45 × 24", 1080), ("5 × 1000", 5000),
                      ("2 × (5 + 3)", 16), ("0,45 × 10", 4.5),
                      ("12 000 − 800", 11200), ("5000 × 5", 25000)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    from fractions import Fraction

    def _xval(lbl):
        e = lbl.replace("\u00d7", "*").replace("\u00f7", "/") \
            .replace("\u2212", "-").replace(" ", "")
        assert e and all(ch in "0123456789.+-*/()" for ch in e), lbl
        return eval(e)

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
        elif "," in lbl:
            if "×" in lbl:
                a, b = [t.strip() for t in lbl.split("×")]
                av = tval(a) if "," in a else hval(a)
                bv = tval(b) if "," in b else hval(b)
                assert round(av * bv, 6) == round(float(v), 6), lbl
            elif "÷" in lbl:
                a, b = [t.strip() for t in lbl.split("÷")]
                av = tval(a) if "," in a else hval(a)
                bv = tval(b) if "," in b else hval(b)
                assert round(av / bv, 6) == round(float(v), 6), lbl
            elif "\u2212" in lbl:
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


SEANCES = {S: make_spec(S) for S in (30, 31, 32, 33, 34, 35)}

SEANCES = {S: make_spec(S) for S in (30, 31, 32, 33, 34, 35)}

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
    y = consigne(c, x0, y,
                 {"30": "Decompose large numbers, check on the abacus.",
                  "31": "Divide and multiply: two engines, one abacus.",
                  "32": "Decimals: complete to 1, shift the comma.",
                  "33": "Quick recall before the check-up: read, pose, "
                        "check!",
                  "34": "Problems and measures: one step at a time.",
                  "35": "Big review: read, pose, check, answer!"
                  }[str(S)],
                 {"30": "Décompose les grands nombres, vérifie au "
                        "boulier.",
                  "31": "Divise et multiplie : deux moteurs, un "
                        "boulier.",
                  "32": "Décimaux : complète à 1, décale la virgule.",
                  "33": "Rappel rapide avant le bilan : lire, poser, "
                        "vérifier !",
                  "34": "Problèmes et mesures : une étape à la fois.",
                  "35": "Grande révision : lire, poser, vérifier, "
                        "répondre !"}[str(S)],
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
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise",
                   ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 {"30": "Decompose, add, subtract large numbers.",
                  "31": "Divide and multiply: warizan and partial "
                        "products.",
                  "32": "Complete to 1, shift the comma.",
                  "33": "Mixed review: large numbers, ÷ and ×.",
                  "34": "Problems and measures: compute and convert.",
                  "35": "Big review: everything together!"
                  }[str(S)],
                 {"30": "Décompose, additionne, soustrais les grands "
                        "nombres.",
                  "31": "Divise et multiplie : warizan et produits "
                        "partiels.",
                  "32": "Complète à 1, décale la virgule.",
                  "33": "Révision mixte : grands nombres, ÷ et ×.",
                  "34": "Problèmes et mesures : calcule et convertis.",
                  "35": "Grande révision : tout ensemble !"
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
    elif "packs" in p1:
        packs = p1["packs"]
        nbox = len(packs)
        assert 1 <= nbox <= 8, f"trop de cartons S{sp['S']}"
        pw = (largeur - (nbox - 1) * 6 * mm) / nbox
        ph = 7.2 * mm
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
            rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
                  2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
            text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, nb_s,
                 "Nunito-ExtraBold", 9, INK, align="c")
        text(c, x0 + largeur / 2, y_p - 4.2 * mm, p1["cap_fig"], "Nunito",
             8.5, MUTED, align="c")
        y = y_p - 10.4 * mm
        rows = p1["rows"]
        for _lbl, _v in rows:
            assert eval(_lbl.replace("×", "*").replace("÷", "/")
                        .replace("\u2212", "-").replace("=", "")
                        .replace(",", ".").replace(" ", "")
                        .strip()) == _v, _lbl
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
    for S in (30, 31, 32, 33, 34, 35):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
