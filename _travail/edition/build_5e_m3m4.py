#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
5e — Modules M3 (S6–8 : la division avancée — warizan sur les grands
nombres, ÷ par 2 chiffres) et M4 (S9–11 : la multiplication posée —
produits partiels ×3×2 et ×4×2). Niveau 9 (G8) — EN : IB MYP 3.
Soroban 8 tiges partout. Chaque réponse est CALCULÉE puis vérifiée
par assertion (entiers via hval ; les × et ÷ par la boucle du bas).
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
    if S == 6:
        sp["tag"] = "Module 3 · Division avancée"
        sp["titre"] = ("Diviser — grands nombres",
                       "Dividing — large numbers")
        sp["tiges"] = 8
        sp["ligne"] = ("Warizan : la table du diviseur pilote chaque "
                       "tige — vérifie par ×.",
                       "Warizan: the divisor's table drives every rod — "
                       "check by ×.")
        sp["demo"] = 34670370
        assert 3 * 10000000 + 4 * 1000000 + 6 * 100000 + 7 * 10000 \
            + 3 * 100 + 7 * 10 == sp["demo"]
        sp["demo_cap"] = ("34 670 370 ÷ 5 = 6 934 074 : la table de 5, "
                          "tige par tige",
                          "34 670 370 ÷ 5 = 6 934 074: the table of 5 "
                          "drives each rod")
        assert 34670370 // 5 == 6934074
        sp["b1"] = [24000350, 75000800, 30040090]
        assert [2 * 10000000 + 4 * 1000000 + 3 * 100 + 5 * 10,
                7 * 10000000 + 5 * 1000000 + 8 * 100,
                3 * 10000000 + 4 * 10000 + 9 * 10] == sp["b1"]
        sp["mental"] = ["34560 ÷ 8", "9600 ÷ 8", "2400 ÷ 6", "455 ÷ 5",
                        "63 ÷ 7", "96 ÷ 8"]
        sp["ans_c"] = [4320, 1200, 400, 91, 9, 12]
        assert sp["ans_c"] == [34560 // 8, 9600 // 8, 2400 // 6, 91, 9,
                               12]
        sp["astuce"] = "table de 8 : 34560 ÷ 8 = 4320"
        sp["dictee"] = [("quinze millions", "Fifteen million", 15000000),
                        ("vingt millions", "Twenty million", 20000000),
                        ("trente millions", "Thirty million",
                         30000000),
                        ("cinquante mille", "Fifty thousand", 50000)]
        sp["p1"] = dict(chip="Problème 1 · Navires de feuillets",
                        q_en="Each ship carries 10 000 000 sheets. How "
                             "many in 6? in 5?",
                        q_fr="Chaque navire transporte 10 000 000 "
                             "feuillets. Combien dans 6 ? dans 5 ?",
                        boxes=(10000000, 6, 5, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("6 × 10 000 000 =", 6 * 10000000),
                            ("5 × 10 000 000 =", 5 * 10000000)]
        assert 6 * 10000000 == 60000000 and 5 * 10000000 == 50000000
        sp["aide234"] = [
            "Aide · Help : table de 8, tige par tige depuis la gauche.",
            "Aide · Help : 34 670 000 ÷ 25 · la table de 25 pilote.",
            "Aide · Help : 12 000 000 ÷ 4 = 3 000 000 ; puis × 3.",
        ]
        sp["problemes"] = [
            ("Division", "96 000 096 perles en 8 boîtes : par boîte ?",
             "96 000 096 beads into 8 boxes.", "perles", 96000096 // 8),
            ("Monnaie", "34 670 000 FCFA en 25 enfants : chacun ?",
             "34 670 000 FCFA among 25 children.", "FCFA",
             34670000 // 25),
            ("Deux étapes", "12 000 000 ÷ 4, puis × 3. Combien ?",
             "12 000 000 ÷ 4, then × 3.", "perles",
             12000000 // 4 * 3),
        ]
        assert 96000096 // 8 == 12000012
        assert 34670000 // 25 == 1386800
        assert 12000000 // 4 * 3 == 9000000
        sp["defi"] = ("", "× 8", 96000096, 12000012)
        assert 12000012 * 8 == 96000096
        sp["h_t1"] = "1 · Refais 34 670 370 ÷ 5 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("96 ÷ 8", 12), ("512 ÷ 8", 64), ("9600 ÷ 8", 1200),
                    ("455 ÷ 5", 91), ("34560 ÷ 8", 4320), ("63 ÷ 7", 9),
                    ("2400 ÷ 6", 400), ("45000 ÷ 9", 5000),
                    ("34560 ÷ 5", 6912), ("672 ÷ 56", 12),
                    ("875 ÷ 25", 35), ("120 000 ÷ 6", 20000)]
        sp["h_pb"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Division", "34 670 000 en 25 parts : par part ?",
             "34 670 000 into 25 shares.", "FCFA", 1386800),
            ("Deux étapes", "12 000 000 ÷ 4, puis × 3 ?",
             "12 000 000 ÷ 4, then × 3.", "perles", 9000000),
            ("Division", "45 000 000 en 9 camions : par camion ?",
             "45 000 000 into 9 trucks.", "feuillets", 5000000),
            ("Facteur manquant", "□ × 5 = 34 670 370 : facteur ?",
             "□ × 5 = 34 670 370.", "facteur", 6934074),
            ("Division", "24 000 350 en 2 sacs : par sac ?",
             "24 000 350 into 2 bags.", "billes", 12000175),
            ("Division", "75 000 000 en 75 parts : par part ?",
             "75 000 000 into 75 shares.", "parts", 1000000),
            ("Monnaie", "96 000 en 75 enfants : chacun ?",
             "96 000 among 75 children.", "FCFA", 1280),
            ("Comparaison", "3 fois les 1 200 000 cartes d'Ali.",
             "3 times 1 200 000 cards.", "cartes", 3600000),
            ("Deux étapes", "34 560 ÷ 8, puis + 300 ?",
             "34 560 ÷ 8, then + 300.", "perles", 4620),
        ]
        assert 24000350 // 2 == 12000175
        assert 75000000 // 75 == 1000000
        assert 3 * 1200000 == 3600000 and 34560 // 8 + 300 == 4620
        sp["f"] = [("Je divise un grand nombre, tige par tige.",
                    "I divide a large number, rod by rod."),
                   ("Je pose le quotient tige par tige.",
                    "I set the quotient rod by rod."),
                   ("Je vérifie par la multiplication.",
                    "I check by multiplying."),
                   ("Je garde le zéro sur sa tige.",
                    "I keep the zero on its rod.")]
    elif S == 7:
        sp["tag"] = "Module 3 · Division avancée"
        sp["titre"] = ("Diviser ÷ 2 chiffres", "Dividing by 2 digits")
        sp["tiges"] = 8
        sp["ligne"] = ("÷ par 2 chiffres : la table du diviseur, tige "
                       "par tige.",
                       "÷ by 2 digits: the divisor's table, rod by rod.")
        sp["demo"] = 96000000
        assert 96 * 1000000 == sp["demo"]
        sp["demo_cap"] = ("96 000 000 ÷ 32 = 3 000 000 : la table de "
                          "32 — 32 × 3 = 96",
                          "96 000 000 ÷ 32 = 3 000 000: the table of "
                          "32 — 32 × 3 = 96")
        assert 96000000 // 32 == 3000000
        sp["b_mixte"] = [("34 670 000 ÷ 25 =", "", 1386800),
                         ("96 000 000 ÷ 32 =", "", 3000000),
                         ("12 000 000 ÷ 75 =", "", 160000),
                         ("750 000 ÷ 25 =", "", 30000)]
        assert 34670000 // 25 == 1386800
        assert 96000000 // 32 == 3000000
        assert 12000000 // 75 == 160000
        assert 750000 // 25 == 30000
        sp["mental"] = ["936 ÷ 78", "875 ÷ 25", "672 ÷ 56", "884 ÷ 68",
                        "621 ÷ 27", "928 ÷ 29"]
        sp["ans_c"] = [12, 35, 12, 13, 23, 32]
        assert sp["ans_c"] == [936 // 78, 875 // 25, 672 // 56, 884 // 68,
                               621 // 27, 928 // 29]
        sp["astuce"] = "32 × 3 = 96 : pose 3"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("soixante mille", "Sixty thousand", 60000),
                        ("trente mille", "Thirty thousand", 30000),
                        ("deux mille douze", "Two thousand twelve",
                         2012)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de perles",
                        q_en="Each bag holds 25 marbles. How many in 96 "
                             "bags? in 32?",
                        q_fr="Chaque sac contient 25 perles. Combien "
                             "dans 96 sacs ? dans 32 ?",
                        boxes=(25, 96, 32, "perles"),
                        unite="perles")
        sp["p1"]["rows"] = [("96 × 25 =", 96 * 25), ("32 × 25 =",
                                                     32 * 25)]
        assert 96 * 25 == 2400 and 32 * 25 == 800
        sp["aide234"] = [
            "Aide · Help : table de 25 : 25 × 10 = 250, continue.",
            "Aide · Help : table de 32 : 32 × 3 = 96 — pose 3.",
            "Aide · Help : 12 000 000 ÷ 75 = 160 000 ; puis × 3.",
        ]
        sp["problemes"] = [
            ("Division", "34 670 000 FCFA en 25 enfants : chacun ?",
             "34 670 000 FCFA among 25 children.", "FCFA",
             34670000 // 25),
            ("Division",
             "96 000 000 feuillets en 32 classes : par classe ?",
             "96 000 000 sheets into 32 classes.", "feuillets",
             96000000 // 32),
            ("Deux étapes", "12 000 000 ÷ 75, puis × 3. Combien ?",
             "12 000 000 ÷ 75, then × 3.", "perles",
             12000000 // 75 * 3),
        ]
        assert 12000000 // 75 * 3 == 480000
        sp["defi"] = ("", "× 32", 96000000, 3000000)
        assert 3000000 * 32 == 96000000
        sp["h_t1"] = "1 · Refais 96 000 000 ÷ 32 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("936 ÷ 78", 12), ("875 ÷ 25", 35), ("672 ÷ 56", 12),
                    ("884 ÷ 68", 13), ("621 ÷ 27", 23), ("928 ÷ 29", 32),
                    ("2400 ÷ 32", 75), ("3200 ÷ 25", 128),
                    ("9600 ÷ 75", 128), ("7500 ÷ 25", 300),
                    ("45600 ÷ 38", 1200), ("96000 ÷ 75", 1280)]
        sp["h_pb"] = [
            ("Division", "34 670 000 en 25 parts : par part ?",
             "34 670 000 into 25 shares.", "FCFA", 1386800),
            ("Division", "96 000 000 en 32 classes : par classe ?",
             "96 000 000 into 32 classes.", "feuillets", 3000000),
            ("Deux étapes", "12 000 000 ÷ 75, puis × 3 ?",
             "12 000 000 ÷ 75, then × 3.", "perles", 480000),
            ("Division", "3 200 en 25 parts : par part ?",
             "3 200 into 25 shares.", "FCFA", 128),
            ("Facteur manquant", "□ × 32 = 96 000 000 : facteur ?",
             "□ × 32 = 96 000 000.", "facteur", 3000000),
            ("Division", "9 600 en 75 parts : par part ?",
             "9 600 into 75 shares.", "perles", 128),
            ("Division", "45 600 en 38 boîtes : par boîte ?",
             "45 600 into 38 boxes.", "craies", 1200),
            ("Division", "75 000 en 25 paniers : par panier ?",
             "75 000 into 25 baskets.", "mangues", 3000),
            ("Comparaison", "2 fois les 1 386 800 cartes d'Ali.",
             "2 times 1 386 800 cards.", "cartes", 2773600),
            ("Deux étapes", "96000 ÷ 75, puis − 300 ?",
             "96000 ÷ 75, then − 300.", "perles", 980),
        ]
        assert 45600 // 38 == 1200
        assert 75000 // 25 == 3000
        assert 2 * 1386800 == 2773600
        assert 96000 // 75 - 300 == 980
        sp["f"] = [("J'utilise la table du diviseur.",
                    "I use the divisor's table."),
                   ("Je divise par 2 chiffres.",
                    "I divide by 2 digits."),
                   ("Je vérifie par la multiplication.",
                    "I check by multiplying."),
                   ("Je pose le quotient à gauche.",
                    "I set the quotient on the left.")]
    elif S == 8:
        sp["tag"] = "Module 3 · Division avancée"
        sp["titre"] = ("Le point — la division", "Review — division")
        sp["tiges"] = 8
        sp["ligne"] = ("Diviser, vérifier : la × démasque la ÷ — tout "
                       "au boulier.",
                       "Divide and check: × reveals ÷ — all on the "
                       "abacus.")
        sp["exp"] = "34 670 370 ÷ 5 = 6 934 074"
        assert eval(sp["exp"].split("=")[1].replace(" ", "")) \
            == 34670370 // 5
        sp["exp_sous"] = "34 670 370 ÷ 5: the table of 5 drives each rod"
        sp["exp_sor"] = 6934074
        sp["b_mixte"] = [("34 670 370 ÷ 5 =", "", 6934074),
                         ("96 000 096 ÷ 8 =", "", 12000012),
                         ("24 000 000 ÷ 6 =", "", 4000000),
                         ("12 000 000 ÷ 4 =", "", 3000000)]
        assert 34670370 // 5 == 6934074
        assert 96000096 // 8 == 12000012
        assert 24000000 // 6 == 4000000
        assert 12000000 // 4 == 3000000
        sp["mental"] = ["96 ÷ 8", "34560 ÷ 8", "936 ÷ 78", "455 ÷ 5",
                        "512 ÷ 8", "875 ÷ 25"]
        sp["ans_c"] = [12, 4320, 12, 91, 64, 35]
        assert sp["ans_c"] == [96 // 8, 34560 // 8, 936 // 78, 91, 64,
                               875 // 25]
        sp["astuce"] = "× pour vérifier la ÷"
        sp["dictee"] = [("neuf millions", "Nine million", 9000000),
                        ("six millions", "Six million", 6000000),
                        ("douze mille", "Twelve thousand", 12000),
                        ("cinq mille", "Five thousand", 5000)]
        sp["p1"] = dict(chip="Problème 1 · Camions de feuillets",
                        q_en="Each truck carries 1 000 000 sheets. How "
                             "many in 8? in 6?",
                        q_fr="Chaque camion transporte 1 000 000 "
                             "feuillets. Combien dans 8 ? dans 6 ?",
                        boxes=(1000000, 8, 6, ""),
                        unite="feuillets")
        sp["p1"]["rows"] = [("8 × 1 000 000 =", 8 * 1000000),
                            ("6 × 1 000 000 =", 6 * 1000000)]
        assert 8 * 1000000 == 8000000 and 6 * 1000000 == 6000000
        sp["aide234"] = [
            "Aide · Help : table de 8, tige par tige.",
            "Aide · Help : 34 670 370 ÷ 5 = 6 934 074.",
            "Aide · Help : 24 000 000 ÷ 6 = 4 000 000 ; × 2.",
        ]
        sp["problemes"] = [
            ("Division", "96 000 096 perles en 8 boîtes : par boîte ?",
             "96 000 096 beads into 8 boxes.", "perles", 12000012),
            ("Division", "34 670 370 feuillets en 5 parts : par part ?",
             "34 670 370 sheets into 5 shares.", "feuillets",
             6934074),
            ("Deux étapes", "24 000 000 ÷ 6, puis × 2 ?",
             "24 000 000 ÷ 6, then × 2.", "perles", 8000000),
        ]
        assert 24000000 // 6 * 2 == 8000000
        sp["defi"] = ("", "× 25", 34670000, 1386800)
        assert 1386800 * 25 == 34670000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("96 ÷ 8", 12), ("9600 ÷ 8", 1200),
                    ("455 ÷ 5", 91), ("34560 ÷ 8", 4320),
                    ("936 ÷ 78", 12), ("875 ÷ 25", 35),
                    ("672 ÷ 56", 12), ("2400 ÷ 6", 400),
                    ("45000 ÷ 9", 5000), ("96000 ÷ 75", 1280),
                    ("34560 ÷ 5", 6912), ("120 000 ÷ 6", 20000)]
        sp["h_pb"] = [
            ("Division", "96 000 096 en 8 boîtes : par boîte ?",
             "96 000 096 into 8 boxes.", "perles", 12000012),
            ("Division", "34 670 370 en 5 parts : par part ?",
             "34 670 370 into 5 shares.", "feuillets", 6934074),
            ("Deux étapes", "24 000 000 ÷ 6, puis × 2 ?",
             "24 000 000 ÷ 6, then × 2.", "perles", 8000000),
            ("Division", "45 000 000 en 9 camions : par camion ?",
             "45 000 000 into 9 trucks.", "feuillets", 5000000),
            ("Facteur manquant", "□ × 8 = 96 000 096 : facteur ?",
             "□ × 8 = 96 000 096.", "facteur", 12000012),
            ("Deux étapes", "34560 ÷ 8, puis + 400 ?",
             "34560 ÷ 8, then + 400.", "perles", 4720),
            ("Division", "75 000 000 en 75 parts : par part ?",
             "75 000 000 into 75 shares.", "parts", 1000000),
            ("Division", "96 000 en 75 classes : par classe ?",
             "96 000 into 75 classes.", "cahiers", 1280),
            ("Comparaison", "3 fois les 12 000 cartes d'Ali.",
             "3 times 12 000 cards.", "cartes", 36000),
            ("Deux étapes", "120 000 ÷ 6, puis − 500 ?",
             "120 000 ÷ 6, then − 500.", "perles", 19500),
        ]
        assert 34560 // 8 + 400 == 4720
        assert 120000 // 6 - 500 == 19500
        sp["f"] = None
        sp["f_tag"] = "Division · Division · 1 pt each"
        sp["eval"] = [("96000 ÷ 8", 12000), ("455 ÷ 5", 91),
                      ("672 ÷ 56", 12), ("936 ÷ 78", 12),
                      ("875 ÷ 25", 35), ("9600 ÷ 8", 1200),
                      ("63 ÷ 7", 9), ("512 ÷ 8", 64)]
    elif S == 9:
        sp["tag"] = "Module 4 · × posée"
        sp["titre"] = ("La multiplication ×3×2",
                       "Multiplication ×3×2")
        sp["tiges"] = 8
        sp["ligne"] = ("Produits partiels : × les dizaines, × les "
                       "unités, puis j'ajoute.",
                       "Partial products: × the tens, × the ones, then "
                       "add.")
        sp["demo"] = 9342
        assert 346 * 27 == sp["demo"]
        sp["demo_cap"] = ("346 × 27 = 9 342 : 346 × 20, puis 346 × 7",
                          "346 × 27 = 9 342: 346 × 20, then 346 × 7")
        sp["b_mixte"] = [("346 × 27 =", "", 9342),
                         ("234 × 36 =", "", 8424),
                         ("123 × 45 =", "", 5535),
                         ("305 × 24 =", "", 7320)]
        assert 234 * 36 == 8424
        assert 123 * 45 == 5535
        assert 305 * 24 == 7320
        sp["mental"] = ["230 × 3", "450 × 2", "305 × 4", "1200 × 3",
                        "2500 × 4", "340 × 2"]
        sp["ans_c"] = [690, 900, 1220, 3600, 10000, 680]
        assert sp["ans_c"] == [230 * 3, 900, 1220, 3600, 10000, 680]
        sp["astuce"] = "346 × 20, puis × 7"
        sp["dictee"] = [("vingt mille", "Twenty thousand", 20000),
                        ("trente mille", "Thirty thousand", 30000),
                        ("douze mille", "Twelve thousand", 12000),
                        ("quarante mille", "Forty thousand", 40000)]
        sp["p1"] = dict(chip="Problème 1 · Paquets de cartes",
                        q_en="Each pack holds 27 cards. How many in 12 "
                             "packs? in 20?",
                        q_fr="Chaque paquet contient 27 cartes. Combien "
                             "dans 12 paquets ? dans 20 ?",
                        boxes=(27, 12, 20, "cartes"),
                        unite="cartes")
        sp["p1"]["rows"] = [("12 × 27 =", 12 * 27), ("20 × 27 =",
                                                     20 * 27)]
        assert 12 * 27 == 324 and 20 * 27 == 540
        sp["aide234"] = [
            "Aide · Help : 346 × 20, puis 346 × 7 — produits partiels.",
            "Aide · Help : 234 × 30, puis 234 × 6.",
            "Aide · Help : 123 × 45 = 5 535 ; − 35.",
        ]
        sp["problemes"] = [
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 346 * 27),
            ("Monnaie", "234 billets de 36 FCFA : total ?",
             "234 notes of 36 FCFA.", "FCFA", 234 * 36),
            ("Deux étapes", "123 × 45, puis − 35 ?",
             "123 × 45, then − 35.", "perles", 123 * 45 - 35),
        ]
        assert 123 * 45 - 35 == 5500
        sp["defi"] = ("", "× 27", 9342, 346)
        assert 346 * 27 == 9342
        sp["h_t1"] = "1 · Refais 346 × 27 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("346 × 27", 9342), ("234 × 36", 8424),
                    ("123 × 45", 5535), ("305 × 24", 7320),
                    ("456 × 23", 10488), ("307 × 40", 12280),
                    ("250 × 36", 9000), ("408 × 15", 6120),
                    ("512 × 30", 15360), ("25 × 400", 10000),
                    ("24 × 250", 6000), ("120 × 45", 5400)]
        sp["h_pb"] = [
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 9342),
            ("Monnaie", "234 billets de 36 FCFA : total ?",
             "234 notes of 36 FCFA.", "FCFA", 8424),
            ("Deux étapes", "123 × 45, puis − 35 ?",
             "123 × 45, then − 35.", "perles", 5500),
            ("Produits partiels", "305 cartons de 24 : total ?",
             "305 cartons of 24.", "craies", 7320),
            ("Facteur manquant", "□ × 27 = 9 342 : facteur ?",
             "□ × 27 = 9 342.", "facteur", 346),
            ("Produits partiels", "456 sacs de 23 billes : total ?",
             "456 bags of 23 marbles.", "billes", 10488),
            ("Produits partiels", "307 paniers de 40 mangues ?",
             "307 baskets of 40 mangoes.", "mangues", 12280),
            ("Comparaison", "2 fois les 5 400 billes d'Ali.",
             "2 times 5 400 marbles.", "billes", 10800),
            ("Produits partiels", "250 caisses de 36 craies ?",
             "250 boxes of 36 chalks.", "craies", 9000),
            ("Deux étapes", "1200 × 45, puis − 6 000 ?",
             "1200 × 45, then − 6 000.", "perles", 48000),
        ]
        assert 456 * 23 == 10488
        assert 307 * 40 == 12280
        assert 2 * 5400 == 10800
        assert 250 * 36 == 9000
        assert 1200 * 45 - 6000 == 48000
        sp["f"] = [("Je multiplie en produits partiels.",
                    "I multiply in partial products."),
                   ("Je × les dizaines d'abord.",
                    "I × the tens first."),
                   ("Je × les unités ensuite.",
                    "I × the ones next."),
                   ("J'ajoute les deux produits.",
                    "I add the two products.")]
    elif S == 10:
        sp["tag"] = "Module 4 · × posée"
        sp["titre"] = ("La multiplication ×4×2",
                       "Multiplication ×4×2")
        sp["tiges"] = 8
        sp["ligne"] = ("×4×2 : plus grands nombres, mêmes produits "
                       "partiels.",
                       "×4×2: bigger numbers, the same partial "
                       "products.")
        sp["demo"] = 84420
        assert 2345 * 36 == sp["demo"]
        sp["demo_cap"] = ("2 345 × 36 = 84 420 : 2 345 × 30, puis "
                          "2 345 × 6",
                          "2 345 × 36 = 84 420: 2 345 × 30, then "
                          "2 345 × 6")
        sp["b_mixte"] = [("2345 × 36 =", "", 84420),
                         ("1234 × 21 =", "", 25914),
                         ("1200 × 45 =", "", 54000),
                         ("2500 × 32 =", "", 80000)]
        assert 1234 * 21 == 25914
        assert 1200 * 45 == 54000
        assert 2500 * 32 == 80000
        sp["mental"] = ["1200 × 4", "2300 × 3", "120 × 60", "2500 × 4",
                        "1100 × 7", "45 × 200"]
        sp["ans_c"] = [4800, 6900, 7200, 10000, 7700, 9000]
        assert sp["ans_c"] == [1200 * 4, 2300 * 3, 7200, 10000, 7700,
                               9000]
        sp["astuce"] = "2 345 × 30, puis × 6"
        sp["dictee"] = [("vingt mille", "Twenty thousand", 20000),
                        ("quatre-vingt mille", "Eighty thousand",
                         80000),
                        ("trente mille", "Thirty thousand", 30000),
                        ("dix mille", "Ten thousand", 10000)]
        sp["p1"] = dict(chip="Problème 1 · Cartons de crayons",
                        q_en="Each carton holds 36 pencils. How many in "
                             "25? in 40?",
                        q_fr="Chaque carton contient 36 crayons. Combien "
                             "dans 25 cartons ? dans 40 ?",
                        boxes=(36, 25, 40, "crayons"),
                        unite="crayons")
        sp["p1"]["rows"] = [("25 × 36 =", 25 * 36), ("40 × 36 =",
                                                     40 * 36)]
        assert 25 * 36 == 900 and 40 * 36 == 1440
        sp["aide234"] = [
            "Aide · Help : 2 345 × 30, puis 2 345 × 6.",
            "Aide · Help : 1 200 × 45 = 54 000.",
            "Aide · Help : 25 000 × 2 = 50 000 ; − 4 000.",
        ]
        sp["problemes"] = [
            ("Produits partiels",
             "2 345 feuillets par classe, 36 classes ?",
             "2 345 sheets per class, 36 classes.", "feuillets",
             2345 * 36),
            ("Monnaie", "1 200 billets de 45 FCFA : total ?",
             "1 200 notes of 45 FCFA.", "FCFA", 1200 * 45),
            ("Deux étapes", "25 000 × 2, puis − 4 000 ?",
             "25 000 × 2, then − 4 000.", "perles", 46000),
        ]
        assert 25000 * 2 - 4000 == 46000
        sp["defi"] = ("", "× 36", 84420, 2345)
        assert 2345 * 36 == 84420
        sp["h_t1"] = "1 · Refais 2 345 × 36 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2345 × 36", 84420), ("1234 × 21", 25914),
                    ("1200 × 45", 54000), ("2500 × 32", 80000),
                    ("3210 × 30", 96300), ("4550 × 20", 91000),
                    ("1999 × 4", 7996), ("3050 × 24", 73200),
                    ("120 × 90", 10800), ("24 × 500", 12000),
                    ("1200 × 12", 14400), ("2400 × 25", 60000)]
        sp["h_pb"] = [
            ("Produits partiels", "2 345 cahiers × 36 classes : total ?",
             "2 345 books × 36 classes.", "cahiers", 84420),
            ("Monnaie", "1 200 billets de 45 FCFA : total ?",
             "1 200 notes of 45 FCFA.", "FCFA", 54000),
            ("Deux étapes", "25 000 × 2, puis − 4 000 ?",
             "25 000 × 2, then − 4 000.", "perles", 46000),
            ("Produits partiels", "3 050 cartons de 24 crayons ?",
             "3 050 cartons of 24 pencils.", "crayons", 73200),
            ("Facteur manquant", "□ × 36 = 84 420 : facteur ?",
             "□ × 36 = 84 420.", "facteur", 2345),
            ("Produits partiels", "1 234 paquets de 21 : total ?",
             "1 234 packs of 21.", "cartes", 25914),
            ("Produits partiels", "4550 boîtes de 20 perles ?",
             "4550 boxes of 20 beads.", "billes", 91000),
            ("Comparaison", "2 fois les 30 000 billes d'Ali.",
             "2 times 30 000 marbles.", "billes", 60000),
            ("Produits partiels", "2400 caisses de 25 cahiers ?",
             "2400 boxes of 25 books.", "cahiers", 60000),
            ("Deux étapes", "120 × 90, puis − 800 ?",
             "120 × 90, then − 800.", "perles", 10000),
        ]
        assert 3050 * 24 == 73200
        assert 1234 * 21 == 25914
        assert 4550 * 20 == 91000
        assert 2 * 30000 == 60000
        assert 2400 * 25 == 60000
        assert 120 * 90 - 800 == 10000
        sp["f"] = [("Je multiplie ×4×2.", "I multiply ×4×2."),
                   ("Je garde mes tiges alignées.",
                    "I keep my rods aligned."),
                   ("Je vérifie une estimation.",
                    "I check an estimate."),
                   ("J'ajoute les produits partiels.",
                    "I add partial products.")]
    elif S == 11:
        sp["tag"] = "Module 4 · × posée"
        sp["titre"] = ("Le point — la multiplication",
                       "Review — multiplication")
        sp["tiges"] = 8
        sp["ligne"] = ("Multipliquer, ajouter, vérifier : les produits "
                       "partiels au boulier.",
                       "Multiply, add, check: partial products on the "
                       "abacus.")
        sp["exp"] = "2 345 × 36 = 84 420"
        assert eval(sp["exp"].split("=")[0].replace("×", "*").replace(" ", "")) \
            == 84420
        sp["exp_sous"] = "2 345 × 36: 2 345 × 30, then 2 345 × 6"
        sp["exp_sor"] = 84420
        sp["b_mixte"] = [("346 × 27 =", "", 9342),
                         ("2345 × 36 =", "", 84420),
                         ("250 × 36 =", "", 9000),
                         ("1200 × 45 =", "", 54000)]
        assert 346 * 27 == 9342
        assert 250 * 36 == 9000
        assert 1200 * 45 == 54000
        sp["mental"] = ["346 × 27", "305 × 24", "1200 × 45", "250 × 36",
                        "123 × 45", "25 × 400"]
        sp["ans_c"] = [9342, 7320, 54000, 9000, 5535, 10000]
        assert sp["ans_c"] == [346 * 27, 305 * 24, 54000, 9000, 123 * 45,
                               10000]
        sp["astuce"] = "×30, ×6, puis j'ajoute"
        sp["dictee"] = [("neuf mille", "Nine thousand", 9000),
                        ("quatorze mille", "Fourteen thousand", 14400),
                        ("six mille", "Six thousand", 6000),
                        ("cent mille", "Hundred thousand", 100000)]
        sp["p1"] = dict(chip="Problème 1 · Caisses de cahiers",
                        q_en="Each crate holds 1 000 books. How many in "
                             "24? in 36?",
                        q_fr="Chaque caisse contient 1 000 cahiers. "
                             "Combien dans 24 ? dans 36 ?",
                        boxes=(1000, 24, 36, "cahiers"),
                        unite="cahiers")
        sp["p1"]["rows"] = [("24 × 1 000 =", 24 * 1000),
                            ("36 × 1 000 =", 36 * 1000)]
        assert 24 * 1000 == 24000 and 36 * 1000 == 36000
        sp["aide234"] = [
            "Aide · Help : 346 × 20, puis 346 × 7.",
            "Aide · Help : 1 200 × 45 = 54 000.",
            "Aide · Help : 2400 × 25 = 60 000 ; ÷ 4.",
        ]
        sp["problemes"] = [
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 346 * 27),
            ("Monnaie", "1 200 billets de 45 FCFA : total ?",
             "1 200 notes of 45 FCFA.", "FCFA", 1200 * 45),
            ("Deux étapes", "2400 × 25, puis ÷ 4 ?",
             "2400 × 25, then ÷ 4.", "perles", 2400 * 25 // 4),
        ]
        assert 2400 * 25 // 4 == 15000
        sp["defi"] = ("", "× 45", 54000, 1200)
        assert 1200 * 45 == 54000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("346 × 27", 9342), ("234 × 36", 8424),
                    ("123 × 45", 5535), ("305 × 24", 7320),
                    ("250 × 36", 9000), ("120 × 45", 5400),
                    ("25 × 400", 10000), ("456 × 23", 10488),
                    ("2345 × 36", 84420), ("1200 × 45", 54000),
                    ("24 × 500", 12000), ("2400 × 25", 60000)]
        sp["h_pb"] = [
            ("Produits partiels", "346 paquets de 27 cartes : total ?",
             "346 packs of 27 cards.", "cartes", 9342),
            ("Deux étapes", "2 345 × 36, puis − 420 ?",
             "2 345 × 36, then − 420.", "feuillets", 84000),
            ("Monnaie", "1 200 billets de 45 FCFA : total ?",
             "1 200 notes of 45 FCFA.", "FCFA", 54000),
            ("Produits partiels", "305 cartons de 24 : total ?",
             "305 cartons of 24.", "craies", 7320),
            ("Facteur manquant", "□ × 21 = 25 914 : facteur ?",
             "□ × 21 = 25 914.", "facteur", 1234),
            ("Produits partiels", "2500 caisses de 32 craies ?",
             "2500 boxes of 32 chalks.", "craies", 80000),
            ("Produits partiels", "456 sacs de 23 billes : total ?",
             "456 bags of 23 marbles.", "billes", 10488),
            ("Comparaison", "2 fois les 12 000 billes d'Ali.",
             "2 times 12 000 marbles.", "billes", 24000),
            ("Produits partiels", "408 paniers de 15 mangues ?",
             "408 baskets of 15 mangoes.", "mangues", 6120),
            ("Deux étapes", "2400 × 25, puis ÷ 4 ?",
             "2400 × 25, then ÷ 4.", "perles", 15000),
        ]
        assert 2345 * 36 - 420 == 84000
        assert 2500 * 32 == 80000
        assert 456 * 23 == 10488
        assert 2 * 12000 == 24000
        assert 408 * 15 == 6120
        sp["f"] = None
        sp["f_tag"] = "Multiplication · 1 pt each"
        sp["eval"] = [("346 × 27", 9342), ("234 × 36", 8424),
                      ("123 × 45", 5535), ("305 × 24", 7320),
                      ("250 × 36", 9000), ("120 × 45", 5400),
                      ("25 × 400", 10000), ("456 × 23", 10488)]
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


SEANCES = {S: make_spec(S) for S in (6, 7, 8, 9, 10, 11)}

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
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    if S in (6, 7, 9, 10):
        y = consigne(c, x0, y,
                     {"6": "Warizan: the divisor's table drives every "
                           "rod — check by ×.",
                      "7": "Dividing by 2 digits: use the divisor's "
                           "table, rod by rod.",
                      "9": "Partial products: × the tens, × the ones, "
                           "then add.",
                      "10": "×4×2: bigger numbers, the same partial "
                            "products."}[str(S)],
                     {"6": "Warizan : la table du diviseur pilote "
                           "chaque tige — vérifie par ×.",
                      "7": "÷ par 2 chiffres : la table du diviseur, "
                           "tige par tige.",
                      "9": "Produits partiels : × les dizaines, × les "
                           "unités, puis j'ajoute.",
                      "10": "×4×2 : plus grands nombres, mêmes "
                            "produits partiels."}[str(S)],
                     largeur, taille=11.5)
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
    else:                            # S8, S11 : carte exp avant bilan
        y = consigne(c, x0, y,
                     {"8": "Quick recall before the check-up: divide, "
                           "check, verify!",
                      "11": "Quick recall before the check-up: "
                            "multiply, add, check!"}[str(S)],
                     {"8": "Rappel rapide avant le bilan : diviser, "
                           "vérifier !",
                      "11": "Rappel rapide avant le bilan : "
                            "multiplier, ajouter, vérifier !"}[str(S)],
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
    if S == 6:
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
    else:
        y = consigne(c, x0, y,
                     {"7": "Divide on the abacus, then write the "
                           "quotient.",
                      "8": "Divide and check: the × reveals the ÷.",
                      "9": "Multiply in partial products: tens first, "
                           "then ones.",
                      "10": "Multiply ×4×2 in partial products.",
                      "11": "Multiply, then check your total."
                      }[str(S)],
                     {"7": "Divise au boulier, puis écris le quotient.",
                      "8": "Divise et vérifie : la × démasque la ÷.",
                      "9": "Multiplie en produits partiels : dizaines "
                           "d'abord, puis unités.",
                      "10": "Multiplie ×4×2 en produits partiels.",
                      "11": "Multiplie, puis vérifie ton total."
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
    for S in (6, 7, 8, 9, 10, 11):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
