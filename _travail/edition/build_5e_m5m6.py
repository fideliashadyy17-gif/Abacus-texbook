#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
5e — Modules M5 (S12–14 : les relatifs — somme et différence de deux
relatifs, |x| et opposé, droite graduée) et M6 (S15–17 : les fractions
— ajouter/val, × d'une fraction, comparer). Niveau 9 (G8) — EN :
IB MYP 3. Soroban 8 tiges ; les relatifs se montrent sur la droite
graduée, les fractions par dessins (le boulier reste réservé aux
entiers). Évaluations /8 en S14 et S17.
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
    if S == 12:
        sp["tag"] = "Module 5 · Relatifs"
        sp["titre"] = ("Somme de relatifs", "Adding signed numbers")
        sp["tiges"] = 8
        sp["ligne"] = ("Marche sur la droite : le signe donne la "
                       "direction, la distance donne le pas.",
                       "Walk the line: the sign gives the direction, "
                       "the distance the step.")
        sp["exp"] = "−12 + 20 = +8"
        assert -12 + 20 == 8
        sp["exp_sous"] = "−12 + 20: start at −12, walk 20 to the right"
        sp["exp_sor"] = 8
        sp["b_rel"] = [("−20 + 32 =", "", 12), ("−15 − 15 =", "", -30),
                       ("24 − 40 =", "", -16), ("−18 + 18 =", "", 0)]
        assert -20 + 32 == 12
        assert -15 - 15 == -30
        assert 24 - 40 == -16
        assert -18 + 18 == 0
        sp["mental"] = ["−12 + 20", "−15 − 15", "24 − 40", "−18 + 18",
                        "−7 − 9", "16 − 30"]
        sp["ans_c"] = [8, -30, -16, 0, -16, -14]
        assert sp["ans_c"] == [-12 + 20, -30, -16, 0, -16, -14]
        sp["astuce"] = "16 − 30 : traverse zéro"
        sp["dictee"] = [("moins douze", "Minus twelve", -12),
                        ("plus vingt", "Plus twenty", 20),
                        ("moins seize", "Minus sixteen", -16),
                        ("plus trente", "Plus thirty", 30)]
        sp["p1"] = dict(chip="Problème 1 · Sur la droite",
                        q_en="Start at −12, go up 20. Where do you land? "
                             "And from −12, down 4?",
                        q_fr="Part de −12, avance de 20. Où arrives-tu ? "
                             "Et de −12, recule de 4 ?",
                        nline=(-12, 20, 8), unite="position")
        sp["p1"]["rows"] = [("−12 + 20 =", 8), ("−12 − 4 =", -16)]
        assert -12 + 20 == 8 and -12 - 4 == -16
        sp["aide234"] = [
            "Aide · Help : −12 + 20 · 20 − 12 d'abord, puis le signe.",
            "Aide · Help : −15 − 15 · continue vers la gauche.",
            "Aide · Help : 24 − 40 · 40 − 24 = 16, à gauche de zéro.",
        ]
        sp["problemes"] = [
            ("Température", "Il fait −12 °C, puis + 20 °C. Bilan ?",
             "−12 °C, then + 20 °C.", "°C", 8),
            ("Ascenseur", "Niveau −15, + 32 : niveau ?",
             "Floor −15, up 32.", "niveau", 17),
            ("Jeu", "Tu gagnes 24 points, tu perds 40.",
             "Win 24 points, lose 40.", "points", -16),
        ]
        assert -15 + 32 == 17
        sp["defi"] = ("−12 + ", "", 8, 20)
        assert -12 + 20 == 8
        sp["h_t1"] = "1 · Marche de −20 à +20 à voix haute."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("−12 + 20", 8), ("−15 − 15", -30), ("24 − 40", -16),
                    ("−18 + 18", 0), ("−7 − 9", -16), ("16 − 30", -14),
                    ("−25 + 40", 15), ("−30 − 12", -42), ("28 − 50", -22),
                    ("−45 + 45", 0), ("−8 + 12", 4), ("−20 + 14", -6)]
        sp["h_pb"] = [
            ("Température", "−12 °C, puis + 20 °C : bilan ?",
             "−12 °C, then + 20 °C.", "°C", 8),
            ("Ascenseur", "Niveau −15, + 32 : niveau ?",
             "Floor −15, up 32.", "niveau", 17),
            ("Jeu", "Tu gagnes 24 points, tu perds 40.",
             "Win 24 points, lose 40.", "points", -16),
            ("Profondeur", "Plongée à −25 m, remonte de 40 m.",
             "Dive −25 m, up 40 m.", "m", 15),
            ("Dettes", "30 FCFA de dette, puis + 12 FCFA.",
             "30 FCFA debt, then + 12.", "FCFA", -18),
            ("Température", "−30 °C, puis − 12 °C : bilan ?",
             "−30 °C, then − 12 °C.", "°C", -42),
            ("Ascenseur", "Niveau 28, − 50 : niveau ?",
             "Floor 28, down 50.", "niveau", -22),
            ("Jeu", "Tu perds 45 points, puis gagnes 45.",
             "Lose 45, then win 45.", "points", 0),
            ("Deux étapes", "−8 + 12, puis − 6 : bilan ?",
             "−8 + 12, then − 6.", "°C", -2),
            ("Profondeur", "Plongée à −20 m, remonte de 14 m.",
             "Dive −20 m, up 14 m.", "m", -6),
        ]
        assert -30 + 12 == -18
        assert 28 - 50 == -22
        assert -8 + 12 - 6 == -2
        assert -20 + 14 == -6
        sp["f"] = [("J'additionne deux relatifs sur la droite.",
                    "I add two signed numbers on the line."),
                   ("Je traverse zéro sans erreur.",
                    "I cross zero without a mistake."),
                   ("Je garde le signe du plus fort.",
                    "I keep the sign of the stronger."),
                   ("Je vérifie par la marche.",
                    "I check by walking the line.")]
    elif S == 13:
        sp["tag"] = "Module 5 · Relatifs"
        sp["titre"] = ("Valeur absolue et opposé",
                       "Absolute value and opposites")
        sp["tiges"] = 8
        sp["ligne"] = ("|x| : la distance à zéro, toujours positive — "
                       "l'opposé change le signe.",
                       "|x|: the distance to zero, always positive — "
                       "the opposite flips the sign.")
        sp["exp"] = "|−24| = 24"
        assert abs(-24) == 24
        sp["exp_sous"] = "−24 is 24 steps from zero — the opposite is +24"
        sp["exp_sor"] = 24
        sp["b_rel"] = [("24 − 0 =", "", 24), ("0 + 16 =", "", 16),
                       ("30 − 0 =", "", 30), ("0 − 12 =", "", -12)]
        assert abs(-24) == 24
        assert abs(30) == 30
        sp["mental"] = ["24 − 0", "30 − 0", "0 + 16", "7 − 0", "45 − 0",
                        "0 − 12"]
        sp["ans_c"] = [24, 30, 16, 7, 45, -12]
        sp["astuce"] = "|x| = pas jusqu'à zéro"
        sp["dictee"] = [("moins vingt-quatre", "Minus twenty-four", -24),
                        ("plus seize", "Plus sixteen", 16),
                        ("moins trente", "Minus thirty", -30),
                        ("plus quarante", "Plus forty", 40)]
        sp["p1"] = dict(chip="Problème 1 · Sur la droite",
                        q_en="Start at −24, go up 30. Where do you land? "
                             "And |−24| + |−16|?",
                        q_fr="Part de −24, avance de 30. Où arrives-tu ? "
                             "Et |−24| + |−16| ?",
                        nline=(-24, 30, 6), unite="position")
        sp["p1"]["rows"] = [("−24 + 30 =", 6), ("24 + 16 =", 40)]
        assert -24 + 30 == 6 and 24 + 16 == 40
        sp["aide234"] = [
            "Aide · Help : |−24| = 24 · 24 pas jusqu'à zéro.",
            "Aide · Help : opp de −16 = +16 · signe changé.",
            "Aide · Help : |−24| + |−16| = 40 · deux distances.",
        ]
        sp["problemes"] = [
            ("Valeur absolue", "|−24| °C : écart au zéro ?",
             "|−24| °C: gap to zero.", "°C", 24),
            ("Opposé", "Opposé de −16 ?", "Opposite of −16.", "nombre",
             16),
            ("Distance", "|30| + |−12| : total ?",
             "|30| + |−12|.", "pas", 42),
        ]
        assert 30 + 12 == 42
        sp["defi"] = ("|−30| + ", "", 42, 12)
        assert 30 + 12 == 42
        sp["h_t1"] = "1 · Récite les opposés de −12 à +12."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("−12 + 20", 8), ("24 − 0", 24), ("0 + 16", 16),
                    ("30 − 0", 30), ("0 − 12", -12), ("45 − 0", 45),
                    ("7 − 0", 7), ("0 + 50", 50), ("25 − 0", 25),
                    ("0 − 30", -30), ("16 + 4", 20),
                    ("12 − 9", 3)]
        sp["h_pb"] = [
            ("Valeur absolue", "|−24| °C : écart au zéro ?",
             "|−24| °C: gap to zero.", "°C", 24),
            ("Opposé", "Opposé de −16 ?", "Opposite of −16.", "nombre",
             16),
            ("Distance", "|30| + |−12| : total ?",
             "|30| + |−12|.", "pas", 42),
            ("Valeur absolue", "|−45| m : profondeur ?",
             "|−45| m: depth.", "m", 45),
            ("Opposé", "Opposé de −50 ?", "Opposite of −50.", "nombre",
             50),
            ("Température", "|−7| °C puis + 25 °C : bilan ?",
             "|−7| °C then + 25 °C.", "°C", 32),
            ("Jeu", "Tu perds |−30| points, tu gagnes 12.",
             "Lose 30 points, win 12.", "points", -18),
            ("Distance", "|25| + |−25| : total ?",
             "|25| + |−25|.", "pas", 50),
            ("Manquant", "□ + 20 = 0. Quel est le nombre ?",
             "□ + 20 = 0. Find the number.", "nombre", -20),
            ("Deux étapes", "|−12| − |−9| : reste ?",
             "|−12| − |−9|.", "pas", 3),
        ]
        assert 7 + 25 == 32
        assert -30 + 12 == -18
        assert 25 + 25 == 50
        assert 12 - 9 == 3
        sp["f"] = [("Je connais |x| : distance à zéro.",
                    "I know |x|: distance to zero."),
                   ("Je trouve l'opposé d'un relatif.",
                    "I find the opposite of a signed number."),
                   ("Je trie du plus petit au plus grand.",
                    "I order from smallest to biggest."),
                   ("Je compare −x et |x|.",
                    "I compare −x and |x|.")]
    elif S == 14:
        sp["tag"] = "Module 5 · Relatifs"
        sp["titre"] = ("Le point — les relatifs", "Review — signed")
        sp["tiges"] = 8
        sp["ligne"] = ("Sommes, |x|, opposés : tout se marche sur la "
                       "droite graduée.",
                       "Sums, |x|, opposites: everything walks the "
                       "number line.")
        sp["exp"] = "−24 + 30 = +6"
        assert -24 + 30 == 6
        sp["exp_sous"] = "−24 + 30: 30 − 24 = 6, land right of zero"
        sp["exp_sor"] = 6
        sp["b_rel"] = [("−24 + 30 =", "", 6), ("|−24| =", "", 24),
                       ("Opp de −30 :", "", 30), ("−30 − 12 =", "", -42)]
        assert -30 - 12 == -42
        sp["mental"] = ["−12 + 20", "24 − 0", "0 + 16", "24 − 40",
                        "−7 − 9", "16 − 30"]
        sp["ans_c"] = [8, 24, 16, -16, -16, -14]
        assert sp["ans_c"] == [8, 24, 16, -16, -16, -14]
        sp["astuce"] = "signe du plus fort"
        sp["dictee"] = [("moins douze", "Minus twelve", -12),
                        ("plus vingt", "Plus twenty", 20),
                        ("moins trente", "Minus thirty", -30),
                        ("plus quarante", "Plus forty", 40)]
        sp["p1"] = dict(chip="Problème 1 · Sur la droite",
                        q_en="Start at −24, go up 32. Where do you land? "
                             "And from −24, down 20?",
                        q_fr="Part de −24, avance de 32. Où arrives-tu ? "
                             "Et de −24, recule de 20 ?",
                        nline=(-24, 32, 8), unite="position")
        sp["p1"]["rows"] = [("−24 + 32 =", 8), ("−24 − 20 =", -44)]
        assert -24 + 32 == 8 and -24 - 20 == -44
        sp["aide234"] = [
            "Aide · Help : 32 − 24 = 8 · à droite de zéro.",
            "Aide · Help : −24 − 20 · continue à gauche : −44.",
            "Aide · Help : |−45| + |−15| = 60 · distances.",
        ]
        sp["problemes"] = [
            ("Température", "−24 °C, puis + 32 °C. Bilan ?",
             "−24 °C, then + 32 °C.", "°C", 8),
            ("Profondeur", "Plongée à −24 m, remonte de 20 m.",
             "Dive −24 m, up 20 m.", "m", -4),
            ("Deux étapes", "−45 + 15, puis − 15 ?",
             "−45 + 15, then − 15.", "°C", -45),
        ]
        assert -45 + 15 - 15 == -45
        sp["defi"] = ("−24 + ", "", 8, 32)
        assert -24 + 32 == 8
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("−24 + 32", 8), ("−24 − 20", -44), ("45 − 0", 45),
                    ("0 + 30", 30), ("−45 + 15", -30), ("50 − 80", -30),
                    ("7 − 0", 7), ("0 − 25", -25), ("−16 − 16", -32),
                    ("12 + 9", 21), ("−8 + 12", 4), ("40 − 90", -50)]
        sp["h_pb"] = [
            ("Température", "−24 °C, puis + 32 °C : bilan ?",
             "−24 °C, then + 32 °C.", "°C", 8),
            ("Profondeur", "Plongée à −24 m, remonte de 20 m.",
             "Dive −24 m, up 20 m.", "m", -4),
            ("Deux étapes", "−45 + 15, puis − 15 ?",
             "−45 + 15, then − 15.", "°C", -45),
            ("Température", "50 °C puis − 80 : bilan ?",
             "50 °C then − 80.", "°C", -30),
            ("Opposé", "Opposé de −30 ?", "Opposite of −30.", "nombre",
             30),
            ("Jeu", "Tu perds 16 points, puis perds 16.",
             "Lose 16, then lose 16.", "points", -32),
            ("Ascenseur", "Niveau 40, − 90 : niveau ?",
             "Floor 40, down 90.", "niveau", -50),
            ("Distance", "|−12| + |−9| : total ?",
             "|−12| + |−9|.", "pas", 21),
            ("Manquant", "□ − 45 = 0. Quel est le nombre ?",
             "□ − 45 = 0. Find the number.", "nombre", 45),
            ("Deux étapes", "−8 + 12, puis − 6 ?",
             "−8 + 12, then − 6.", "°C", -2),
        ]
        assert -45 + 15 == -30
        assert 50 - 80 == -30
        assert -16 - 16 == -32
        assert 40 - 90 == -50
        sp["f"] = None
        sp["f_tag"] = "Relatifs · Signed numbers · 1 pt each"
        sp["eval"] = [("−24 + 32", 8), ("−24 − 20", -44),
                      ("−45 + 15", -30), ("50 − 80", -30),
                      ("45 − 0", 45), ("0 + 30", 30),
                      ("16 + 9", 25), ("−16 − 16", -32)]
    elif S == 15:
        sp["tag"] = "Module 6 · Fractions"
        sp["titre"] = ("Ajouter des fractions", "Adding fractions")
        sp["tiges"] = 8
        sp["ligne"] = ("Même dénominateur : j'ajoute les numérateurs — "
                       "1/2 + 1/2 = 1.",
                       "Same denominator: add the numerators — 1/2 + "
                       "1/2 = 1.")
        sp["exp"] = "3/8 + 2/8 = 5/8"
        assert 3 + 2 == 5
        sp["exp_sous"] = "3 eighths plus 2 eighths: 5 eighths of the bar"
        sp["exp_sor"] = 8
        sp["b_frac"] = [("3/8 + 2/8 =", "", "5/8"),
                        ("1/2 + 1/2 =", "", "1"),
                        ("5/10 + 3/10 =", "", "8/10"),
                        ("1/4 + 2/4 =", "", "3/4")]
        sp["mental"] = ["0,5 + 0,5", "1 − 0,25", "0,75 + 0,25",
                        "0,5 + 0,25", "1 − 0,5", "0,25 + 0,25"]
        sp["ans_c"] = [1.0, 0.75, 1.0, 0.75, 0.5, 0.5]
        sp["astuce"] = "même dénominateur"
        sp["dictee"] = [("zero virgule cinq", "Zero point five", 0.5),
                        ("zero virgule vingt-cinq", "Zero point "
                         "twenty-five", 0.25),
                        ("zero virgule deux", "Zero point two", 0.2),
                        ("un virgule cinq", "One point five", 1.5)]
        sp["p1"] = dict(chip="Problème 1 · Barres de fractions",
                        q_en="A bar has 10 equal parts. How much is "
                             "3/10 plus 4/10? And one half?",
                        q_fr="Une barre a 10 parts égales. Combien font "
                             "3/10 plus 4/10 ? Et la moitié ?",
                        fbar=(10, 3, 4),
                        unite="de la barre")
        sp["p1"]["rows"] = [("3/10 + 4/10 =", 0.7), ("1/2 =", 0.5)]
        assert round(0.3 + 0.4, 6) == 0.7
        sp["aide234"] = [
            "Aide · Help : 3/8 + 2/8 = 5/8 · dessine la barre.",
            "Aide · Help : 4/8 = 1/2 · la moitié.",
            "Aide · Help : 0,5 + 0,25 = 0,75 · 3/4.",
        ]
        sp["problemes"] = [
            ("Fraction", "1/2 litre + 1/4 litre : total ?",
             "1/2 L plus 1/4 L.", "L", 0.75),
            ("Fraction", "3/10 kg, puis 4/10 kg : total ?",
             "3/10 kg, then 4/10 kg.", "kg", 0.7),
            ("Deux étapes", "1 − 1/4, encore − 1/4 ?",
             "1 minus 1/4, then minus 1/4.", "L", 0.5),
        ]
        assert 0.5 + 0.25 == 0.75
        assert 0.3 + 0.4 == 0.7
        assert round(1 - 0.25 - 0.25, 6) == 0.5
        sp["defi"] = ("0,75 + ", "", 1, 0.25)
        sp["h_t1"] = "1 · Dessine 3/8 + 2/8 et 1/2."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3/10 + 4/10", 0.7), ("0,5 + 0,5", 1.0),
                    ("1 − 0,25", 0.75), ("0,75 + 0,25", 1.0),
                    ("7/10 + 2/10", 0.9), ("1 − 0,5", 0.5),
                    ("0,25 + 0,25", 0.5), ("2/8 + 5/8", 0.875),
                    ("1 − 0,75", 0.25), ("0,5 + 0,25", 0.75),
                    ("6/10 + 3/10", 0.9), ("1 − 0,1", 0.9)]
        sp["h_pb"] = [
            ("Fraction", "1/2 litre + 1/4 litre : total ?",
             "1/2 L plus 1/4 L.", "L", 0.75),
            ("Fraction", "3/10 kg, puis 4/10 kg : total ?",
             "3/10 kg, then 4/10 kg.", "kg", 0.7),
            ("Deux étapes", "1 − 1/4, encore − 1/4 ?",
             "1 minus 1/4, then minus 1/4.", "L", 0.5),
            ("Fraction", "2/8 + 5/8 : total ?", "2/8 plus 5/8.", "L",
             0.875),
            ("Complément", "0,3 ; combien pour 1 ?", "0.3; how much for "
             "1?", "L", 0.7),
            ("Fraction", "7/10 h en minutes : ?",
             "7/10 of an hour.", "min", 42),
            ("Fraction", "1/2 kg, 2 fois : total ?", "1/2 kg, 2 times.",
             "kg", 1.0),
            ("Deux étapes", "0,75 + 0,25, puis − 0,5 ?",
             "0.75 plus 0.25, minus 0.5.", "L", 0.5),
            ("Manquant", "□/10 + 3/10 = 1. Numérateur ?",
             "□/10 + 3/10 = 1. Numerator?", "nombre", 7),
            ("Fraction", "1/4 + 1/4 + 1/4 : total ?",
             "1/4 three times.", "L", 0.75),
        ]
        assert 2 / 8 + 5 / 8 == 0.875
        assert 1 - 0.3 == 0.7
        assert round(0.6 + 0.3, 6) == 0.9
        assert round(0.75 + 0.25 - 0.5, 6) == 0.5
        assert round(0.25 * 3, 6) == 0.75
        sp["f"] = [("J'ajoute des fractions de même dénominateur.",
                    "I add fractions with the same denominator."),
                   ("Je dessine la barre pour vérifier.",
                    "I draw the bar to check."),
                   ("Je passe de la fraction au décimal.",
                    "I go from fraction to decimal."),
                   ("Je complète à 1.", "I complete to 1.")]
    elif S == 16:
        sp["tag"] = "Module 6 · Fractions"
        sp["titre"] = ("Fraction d'un nombre",
                       "Fraction of a number")
        sp["tiges"] = 8
        sp["ligne"] = ("1/2 de 8 = 8 ÷ 2 ; 1/4 de 12 = 12 ÷ 4 — "
                       "partages équitables.",
                       "1/2 of 8 = 8 ÷ 2; 1/4 of 12 = 12 ÷ 4 — fair "
                       "shares.")
        sp["exp"] = "1/4 de 12 = 3"
        assert 12 // 4 == 3
        sp["exp_sous"] = "12 ÷ 4 = 3 — share 12 into 4 equal groups"
        sp["exp_sor"] = 3
        sp["b_frac"] = [("1/4 de 12 =", "", 3), ("1/2 de 16 =", "", 8),
                        ("3/4 de 8 =", "", 6), ("1/3 de 15 =", "", 5)]
        assert 16 // 2 == 8
        assert 8 * 3 // 4 == 6
        assert 15 // 3 == 5
        sp["mental"] = ["1/2 de 8", "1/4 de 12", "3/4 de 8", "1/3 de 15",
                        "1/2 de 18", "2/4 de 8"]
        sp["ans_c"] = [4, 3, 6, 5, 9, 4]
        assert sp["ans_c"] == [4, 3, 6, 5, 9, 4]
        sp["astuce"] = "÷ le dénominateur"
        sp["dictee"] = [("trois quarts", "Three quarters", 0.75),
                        ("un demi", "One half", 0.5),
                        ("zero virgule quatre", "Zero point four",
                         0.4),
                        ("un quart", "One quarter", 0.25)]
        sp["p1"] = dict(chip="Problème 1 · Paniers de mangues",
                        q_en="12 mangoes, shared into 4 equal baskets: "
                             "per basket? And 1/2 of 12?",
                        q_fr="12 mangues partagées en 4 paniers égaux : "
                             "par panier ? Et 1/2 de 12 ?",
                        share=(12, 4, 2, "paniers"),
                        unite="mangues")
        sp["p1"]["rows"] = [("12 ÷ 4 =", 3), ("12 ÷ 2 =", 6)]
        assert 12 // 4 == 3 and 12 // 2 == 6
        sp["aide234"] = [
            "Aide · Help : 1/4 de 12 = 12 ÷ 4 = 3.",
            "Aide · Help : 3/4 de 8 = 8 ÷ 4 = 2 ; × 3 = 6.",
            "Aide · Help : 1/3 de 15 = 15 ÷ 3 = 5.",
        ]
        sp["problemes"] = [
            ("Fraction", "1/4 de 24 craies : combien ?", "1/4 of 24 "
             "chalks.", "craies", 6),
            ("Fraction", "3/4 de 8 billes : combien ?", "3/4 of 8 "
             "beads.", "billes", 6),
            ("Deux étapes", "1/2 de 16, puis + 5 ?",
             "1/2 of 16, then + 5.", "perles", 13),
        ]
        assert 24 // 4 == 6
        assert 8 * 3 // 4 == 6
        assert 16 // 2 + 5 == 13
        sp["defi"] = ("1/4 de ", "", 3, 12)
        assert 12 // 4 == 3
        sp["h_t1"] = "1 · Partage 24 perles en 4 groupes égaux."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1/4 de 12", 3), ("1/2 de 16", 8), ("3/4 de 8", 6),
                    ("1/3 de 15", 5), ("1/2 de 18", 9), ("2/4 de 8", 4),
                    ("1/5 de 20", 4), ("3/4 de 12", 9), ("1/2 de 24", 12),
                    ("2/3 de 15", 10), ("1/4 de 40", 10), ("3/5 de 10", 6)]
        sp["h_pb"] = [
            ("Fraction", "1/4 de 24 craies : combien ?", "1/4 of 24 "
             "chalks.", "craies", 6),
            ("Fraction", "3/4 de 8 billes : combien ?", "3/4 of 8 "
             "beads.", "billes", 6),
            ("Deux étapes", "1/2 de 16, puis + 5 ?",
             "1/2 of 16, then + 5.", "perles", 13),
            ("Fraction", "1/5 de 20 paniers : combien ?", "1/5 of 20 "
             "baskets.", "paniers", 4),
            ("Fraction", "3/4 de 12 bouteilles ?", "3/4 of 12 bottles.",
             "bouteilles", 9),
            ("Fraction", "1/2 de 24 cahiers : combien ?", "1/2 of 24 "
             "books.", "cahiers", 12),
            ("Deux étapes", "2/3 de 15, puis − 1 ?",
             "2/3 of 15, then − 1.", "perles", 9),
            ("Fraction", "1/4 de 40 cartes : combien ?", "1/4 of 40 "
             "cards.", "cartes", 10),
            ("Fraction", "3/5 de 10 FCFA : combien ?", "3/5 of 10 "
             "FCFA.", "FCFA", 6),
            ("Manquant", "1/4 de □ = 9. Quel est le nombre ?",
             "1/4 of □ = 9. Find the number.", "nombre", 36),
        ]
        assert 20 // 5 == 4
        assert 12 * 3 // 4 == 9
        assert 24 // 2 == 12
        assert 15 * 2 // 3 - 1 == 9
        assert 40 // 4 == 10
        assert 10 * 3 // 5 == 6
        assert 9 * 4 == 36
        sp["f"] = [("Je prends une fraction d'un nombre.",
                    "I take a fraction of a number."),
                   ("Je divise par le dénominateur.",
                    "I divide by the denominator."),
                   ("Je multiplie par le numérateur.",
                    "I multiply by the numerator."),
                   ("Je partage en groupes égaux.",
                    "I share into equal groups.")]
    elif S == 17:
        sp["tag"] = "Module 6 · Fractions"
        sp["titre"] = ("Le point — les fractions",
                       "Review — fractions")
        sp["tiges"] = 8
        sp["ligne"] = ("Ajouter, prendre une fraction, comparer : le "
                       "dessin d'abord, le calcul ensuite.",
                       "Add, take a fraction, compare: draw first, "
                       "compute next.")
        sp["exp"] = "3/4 de 12 = 9"
        assert 12 * 3 // 4 == 9
        sp["exp_sous"] = "12 ÷ 4 = 3, then 3 × 3 = 9"
        sp["exp_sor"] = 9
        sp["b_frac"] = [("3/4 de 12 =", "", 9), ("1/2 + 1/2 =", "", "1"),
                        ("1/4 de 40 =", "", 10), ("5/10 + 3/10 =", "",
                                                  "8/10")]
        assert 40 // 4 == 10
        sp["mental"] = ["1/4 de 12", "3/4 de 8", "0,5 + 0,5", "1 − 0,25",
                        "1/2 de 18", "1/3 de 15"]
        sp["ans_c"] = [3, 6, 1.0, 0.75, 9, 5]
        assert sp["ans_c"] == [3, 6, 1.0, 0.75, 9, 5]
        sp["astuce"] = "÷ dénominateur, × numérateur"
        sp["dictee"] = [("trois quarts", "Three quarters", 0.75),
                        ("un demi", "One half", 0.5),
                        ("un quart", "One quarter", 0.25),
                        ("zero virgule sept", "Zero point seven", 0.7)]
        sp["p1"] = dict(chip="Problème 1 · Paniers de mangues",
                        q_en="12 mangoes in 4 equal baskets: per basket? "
                             "And 3/4 of 12?",
                        q_fr="12 mangues en 4 paniers égaux : par panier ? "
                             "Et 3/4 de 12 ?",
                        share=(12, 4, 3, "paniers"),
                        unite="mangues")
        sp["p1"]["rows"] = [("12 ÷ 4 =", 3), ("3/4 de 12 =", 9)]
        assert 12 // 4 == 3 and 12 * 3 // 4 == 9
        sp["aide234"] = [
            "Aide · Help : 3/4 de 12 = 12 ÷ 4, puis × 3 = 9.",
            "Aide · Help : 1/2 + 1/2 = 1 · la barre pleine.",
            "Aide · Help : 5/10 = 0,5 = 1/2.",
        ]
        sp["problemes"] = [
            ("Fraction", "3/4 de 8 billes : combien ?", "3/4 of 8 "
             "beads.", "billes", 6),
            ("Fraction", "1/2 de 16 + 1/4 de 16 : total ?",
             "1/2 of 16 plus 1/4 of 16.", "perles", 12),
            ("Deux étapes", "1/4 de 24, puis × 2 ?",
             "1/4 of 24, then × 2.", "craies", 12),
        ]
        assert 16 // 2 + 16 // 4 == 12
        assert 24 // 4 * 2 == 12
        sp["defi"] = ("3/4 de ", "", 9, 12)
        assert 12 * 3 // 4 == 9
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3/4 de 12", 9), ("1/4 de 12", 3), ("1/2 de 16", 8),
                    ("1/3 de 15", 5), ("3/4 de 8", 6), ("1/2 de 18", 9),
                    ("2/4 de 8", 4), ("1/5 de 20", 4), ("1/2 de 24", 12),
                    ("2/3 de 15", 10), ("1/4 de 40", 10), ("3/5 de 10", 6)]
        sp["h_pb"] = [
            ("Fraction", "3/4 de 8 billes : combien ?", "3/4 of 8 "
             "beads.", "billes", 6),
            ("Fraction", "1/2 de 16 + 1/4 de 16 : total ?",
             "1/2 of 16 plus 1/4 of 16.", "perles", 12),
            ("Deux étapes", "1/4 de 24, puis × 2 ?",
             "1/4 of 24, then × 2.", "craies", 12),
            ("Fraction", "1/5 de 20 paniers : combien ?", "1/5 of 20 "
             "baskets.", "paniers", 4),
            ("Fraction", "3/4 de 12 bouteilles ?", "3/4 of 12 bottles.",
             "bouteilles", 9),
            ("Deux étapes", "2/3 de 15, puis − 1 ?",
             "2/3 of 15, then − 1.", "perles", 9),
            ("Fraction", "1/2 de 24 cahiers : combien ?", "1/2 of 24 "
             "books.", "cahiers", 12),
            ("Fraction", "3/5 de 10 FCFA : combien ?", "3/5 of 10 "
             "FCFA.", "FCFA", 6),
            ("Manquant", "1/4 de □ = 9. Quel est le nombre ?",
             "1/4 of □ = 9. Find the number.", "nombre", 36),
            ("Deux étapes", "1/2 de 18, puis − 2 ?",
             "1/2 of 18, then − 2.", "perles", 7),
        ]
        assert 18 // 2 - 2 == 7
        sp["f"] = None
        sp["f_tag"] = "Fractions · Fractions · 1 pt each"
        sp["eval"] = [("1/4 de 12", 3), ("3/4 de 8", 6), ("1/2 de 16", 8),
                      ("1/3 de 15", 5), ("2/3 de 15", 10),
                      ("1/5 de 20", 4), ("3/4 de 12", 9),
                      ("1/2 de 24", 12)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    from fractions import Fraction

    def _xval(lbl):
        e = lbl.replace("×", "*").replace("÷", "/")             .replace("−", "-").replace(" ", "")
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
                if "−" in tok:
                    t2 = tok.split("−")
                    tot += _frac(t2[0])
                    for t3 in t2[1:]:
                        tot -= _frac(t3)
                else:
                    tot += _frac(tok)
            assert abs(float(tot) - float(v)) < 1e-9, lbl
        elif "," in lbl:
            if "−" in lbl:
                a, b = [tval(t) for t in lbl.split("−")]
                assert round(a - b, 6) == round(v, 6), lbl
            else:
                assert round(sum(tval(t) for t in lbl.split("+")), 6)                     == round(v, 6), lbl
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


SEANCES = {S: make_spec(S) for S in (12, 13, 14, 15, 16, 17)}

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
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    if S == 12:
        y = consigne(c, x0, y,
                     "Walk the line: the sign gives the direction, the "
                     "distance the step.",
                     "Marche sur la droite : le signe donne la "
                     "direction, la distance donne le pas.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        # droite graduée de démonstration : −30 à +40
        yl = y - 16 * mm
        xa, xb = x0 + 10 * mm, x1 - 10 * mm
        line(c, xa, yl, xb, yl, INK_SOFT, 1.0)
        fleche_droite(c, xb - 4 * mm, yl, 4 * mm, 2 * mm, INK_SOFT, 1.0)
        n_seg = 14
        for i in range(n_seg + 1):
            xx = xa + (xb - xa) * i / n_seg
            line(c, xx, yl - 1.2 * mm, xx, yl + 1.2 * mm, INK_SOFT, 0.7)
        zero_x = xa + (xb - xa) * 6 / n_seg
        for k, (val, coul) in enumerate([(-12, RED), (8, ACC)]):
            xx = zero_x + (xb - xa) / n_seg * val / 5
            circle(c, xx, yl, 1.8 * mm, fill=coul)
            text(c, xx, yl + 2.6 * mm, f"{val:+d}" if val else "0",
                 "Nunito-Bold", 8.5, coul, align="c")
        text(c, xa, yl - 4.4 * mm, "−30", "Nunito", 8, MUTED)
        text(c, zero_x, yl - 4.4 * mm, "0", "Nunito-Bold", 8, INK)
        text(c, xb, yl - 4.4 * mm, "+40", "Nunito", 8, MUTED)
        text(c, x0 + largeur / 2, yl - 9.6 * mm, sp["exp"],
             "Nunito-ExtraBold", 12, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, yl - 13.6 * mm, sp["exp_sous"],
             "Nunito", 8.8, MUTED, align="c")
        y = yl - 16.4 * mm
    elif S == 13:
        y = consigne(c, x0, y,
                     "|x| is the distance to zero — the opposite flips "
                     "the sign.",
                     "|x| : la distance à zéro — l'opposé change le "
                     "signe.", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 30 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 2,
                         nombre=sp["exp_sor"])
        tx = x0 + sw + 14 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 12,
             INK)
        text(c, tx, y - 11.2 * mm, sp["exp_sous"], "Nunito", 8.8,
             OAK_DARK)
        y -= hc + 3.0 * mm
    elif S == 14:
        y = consigne(c, x0, y,
                     "Quick recall before the check-up: walk, measure, "
                     "flip!",
                     "Rappel rapide avant le bilan : marcher, mesurer, "
                     "retourner !", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 30 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 2,
                         nombre=sp["exp_sor"])
        tx = x0 + sw + 14 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 12,
             INK)
        text(c, tx, y - 11.2 * mm, sp["exp_sous"], "Nunito", 8.8,
             OAK_DARK)
        y -= hc + 3.0 * mm
    elif S == 15:
        y = consigne(c, x0, y,
                     "Same denominator: add the numerators — draw the "
                     "bar!",
                     "Même dénominateur : j'ajoute les numérateurs — "
                     "dessine la barre !", largeur, taille=11.5)
        y -= 1.0 * mm
        # barre de fraction 3/8 + 2/8
        yb = y - 12 * mm
        bw_bar = 96 * mm
        bx0 = x0 + (largeur - bw_bar) / 2
        n = 8
        pw = bw_bar / n
        fill_n = 5
        for i in range(n):
            xx = bx0 + i * pw
            if i < fill_n:
                rrect(c, xx, yb, pw, 10 * mm, 1, fill=ACC, stroke=ACC,
                      lw=0.7)
            else:
                rrect(c, xx, yb, pw, 10 * mm, 1, fill=BLANC, stroke=ACC,
                      lw=0.7)
        text(c, bx0 + bw_bar / 2, yb - 4.4 * mm,
             "3/8 + 2/8 = 5/8 · 5 parts sur 8", "Nunito-ExtraBold",
             9.5, OAK_DARK, align="c")
        y = yb - 7.2 * mm
    elif S == 16:
        y = consigne(c, x0, y,
                     "1/2 of 8 = 8 ÷ 2; 1/4 of 12 = 12 ÷ 4 — fair "
                     "shares.",
                     "1/2 de 8 = 8 ÷ 2 ; 1/4 de 12 = 12 ÷ 4 — partages "
                     "équitables.", largeur, taille=11.5)
        y -= 1.0 * mm
        # boîtes de partage 12 → 4 groupes de 3
        nb, g = 12, 4
        pw = (largeur - 3 * 6 * mm) / g
        ph = 8.6 * mm
        y_p = y - ph
        for i in range(g):
            px = x0 + i * (pw + 6 * mm)
            rrect(c, px, y_p, pw, ph * 0.78, 1.5,
                  fill=HexColor("#E8C99A"), stroke=HexColor("#B97745"),
                  lw=0.6)
            arc(c, px, y_p + ph * 0.50, pw, ph * 0.55, 0, 180,
                HexColor("#B97745"), 0.8)
            for j in range(3):
                circle(c, px + pw / 2 + (j - 1) * 3.2 * mm,
                       y_p + ph * 0.42, 1.1 * mm, fill=INK_SOFT)
        text(c, x0 + largeur / 2, y_p - 4.4 * mm,
             "12 ÷ 4 = 3 per basket · 3 par panier", "Nunito", 8.8,
             MUTED, align="c")
        y = y_p - 8.0 * mm
    elif S == 17:
        y = consigne(c, x0, y,
                     "Quick recall before the check-up: add, share, "
                     "compare!",
                     "Rappel rapide avant le bilan : ajouter, partager, "
                     "comparer !", largeur, taille=11.5)
        y -= 1.0 * mm
        hc = 15 * mm
        rrect(c, x0, y - hc, largeur, hc, 2.5, fill=ACC_P)
        sw, sh = 30 * mm, 12 * mm
        dessiner_soroban(c, x0 + 6 * mm, y - hc + 1.5 * mm, sw, sh, 2,
                         nombre=sp["exp_sor"])
        tx = x0 + sw + 14 * mm
        text(c, tx, y - 6.2 * mm, sp["exp"], "Nunito-ExtraBold", 12,
             INK)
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
    if S == 12:
        y = consigne(c, x0, y,
                     "Write each sum. Walk the line, keep the sign!",
                     "Écris chaque somme. Marche sur la droite, garde "
                     "le signe !", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_rel"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
            tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_rel {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, fmt(v), 9.5)
            if tail:
                text(c, tx + 15 * mm, yy, tail, "Nunito-Bold", 11.5, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 13:
        y = consigne(c, x0, y,
                     "Write the absolute value or the opposite.",
                     "Écris la valeur absolue ou l'opposé.", largeur,
                     taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_rel"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
            tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_rel {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, fmt(v), 9.5)
            if tail:
                text(c, tx + 15 * mm, yy, tail, "Nunito-Bold", 11.5, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 14:
        y = consigne(c, x0, y,
                     "Mixed review: sums, absolute values, opposites.",
                     "Révision mixte : sommes, valeurs absolues, "
                     "opposés.", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_rel"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
            tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_rel {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, fmt(v), 9.5)
            if tail:
                text(c, tx + 15 * mm, yy, tail, "Nunito-Bold", 11.5, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    else:
        y = consigne(c, x0, y,
                     {"15": "Add the fractions. Draw the bar to check!",
                      "16": "Take the fraction of the number: divide, "
                            "then multiply.",
                      "17": "Mixed review: add, share, compare."
                      }[str(S)],
                     {"15": "Ajoute les fractions. Dessine la barre "
                            "pour vérifier !",
                      "16": "Prends la fraction du nombre : divise, "
                            "puis multiplie.",
                      "17": "Révision mixte : ajouter, partager, "
                            "comparer."}[str(S)],
                     largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_frac"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
            tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_frac {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, (v if isinstance(v, str) else fmt(v)), 9.5)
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
    for S in (12, 13, 14, 15, 16, 17):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
