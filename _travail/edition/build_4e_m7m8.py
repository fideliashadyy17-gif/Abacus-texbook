#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — Modules M7 (S18–20 : algèbre — expressions, équations, point)
et M8 (S21–23 : écoute décimaux/calculs, écoute ×/÷ oral, point).
Niveau 10 (G9) — EN : IB MYP 4. Même gabarit : page gauche A/B/C/F,
page droite D/E/Défi/H. Évaluations /8 en S20 et S23. Algèbre :
□ + 12 = 20 → □ = 8 ; n × 5 = 45 → n = 9 ; expressions à calculer
(3a + b). Écoute : d_block à 4 colonnes (dictée) + b_div cartes
d'écoute 3 colonnes + d_4 cartes 4 colonnes (montre, écris, refais).
Le vérificateur transversal gère « n × 5 = 45 » (equation), « a/b de
nb » (fractions) et calc() standard.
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
    """calc() + équations ('n × 5 = 45' → 9) + fractions.
    Retourne la VALEUR DE LA BOÎTE."""
    if " de " in lbl:
        frac, nb = lbl.split(" de ")
        a, b = frac.strip().split("/")
        return int(nb.strip()) * int(a) // int(b)
    if "/" in lbl and "+" in lbl:
        total = 0
        for part in lbl.split("+"):
            a, b = part.strip().split("/")
            total += int(a)
        return total
    # expressions : 'a = 6 : 3 × a' -> 18 ; 'a = 7, b = 2 : a × b' -> 14
    m = re.match(r"a\s*=\s*(\d+)\s*,\s*b\s*=\s*(\d+)\s*:\s*(.+)$", lbl)
    if m:
        av, bv = int(m.group(1)), int(m.group(2))
        s = m.group(3).replace("=", " ").replace("×", "*") \
            .replace("÷", "/").replace("−", "-")
        s = re.sub(r"\bb\b", str(bv), re.sub(r"\ba\b", str(av), s))
        return eval(s.replace(" ", ""))
    m = re.match(r"a\s*=\s*(\d+)\s*:\s*(.+)$", lbl)
    if m:
        av = int(m.group(1))
        s = m.group(2).replace("=", " ").replace("×", "*") \
            .replace("÷", "/").replace("−", "-")
        s = re.sub(r"\ba\b", str(av), s)
        return eval(s.replace(" ", ""))
    if "=" in lbl:
        left, right = lbl.split("=", 1)
        if not right.strip():
            return calc(left)             # label d'exercice avec '=' final
        right_v = calc(right.strip())
        L = left.strip()
        assert L.startswith("n"), lbl
        if " × " in L:
            a = int(L.split("×")[1].strip())
            return right_v / a
        if " ÷ " in L:
            a = int(L.split("÷")[1].strip())
            return right_v * a
        if " + " in L:
            a = calc(L.split("+")[1].strip())
            return right_v - a
        if " − " in L:
            a = calc(L.split("−")[1].strip())
            return right_v + a
        assert False, lbl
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
    if S == 18:
        sp["tag"] = "Module 7 · Algèbre"
        sp["titre"] = ("Expressions, calculs numériques",
                       "Numerical expressions")
        sp["tiges"] = 3
        sp["ligne"] = ("Une lettre tient la place d'un nombre : "
                       "calcule avec.",
                       "A letter stands for a number: compute with it.")
        sp["b_expr"] = [("a = 5 : a + 3 = ", "", 8),
                        ("a = 5 : 2 × a = ", "", 10),
                        ("b = 20 : b − 4 = ", "", 16),
                        ("a = 3, b = 4 : a × b = ", "", 12)]
        assert 5 + 3 == 8 and 2 * 5 == 10 and 20 - 4 == 16 and 3 * 4 == 12
        sp["mental"] = ["n × 5 = 45", "n + 12 = 20", "n − 6 = 14",
                        "n × 3 = 27", "n + 25 = 50", "n ÷ 4 = 8"]
        sp["ans_c"] = [9, 8, 20, 9, 25, 32]
        sp["astuce"] = "n = la valeur cachée"
        sp["dictee"] = [("vingt", "Twenty", 20),
                        ("quarante-cinq", "Forty-five", 45),
                        ("trente-deux", "Thirty-two", 32),
                        ("cinquante", "Fifty", 50)]
        sp["p1"] = dict(chip="Problème 1 · Paniers de mangues",
                        q_en="n mangoes per basket. 8 baskets hold "
                             "96: what is n?",
                        q_fr="n mangues par panier. 8 paniers "
                             "contiennent 96 : quel est n ?",
                        packs=[96] * 8,
                        cap_fig="8 paniers de 96 mangues · 8 baskets of 96",
                        unite="mangues")
        sp["p1"]["rows"] = [("96 ÷ 8 =", 12), ("8 × 12 =", 96)]
        assert 96 / 8 == 12 and 8 * 12 == 96
        sp["aide234"] = [
            "Aide · Help : n × 5 = 45 · n = 45 ÷ 5.",
            "Aide · Help : n + 12 = 20 · n = 20 − 12.",
            "Aide · Help : a × b · remplace par les valeurs.",
        ]
        sp["problemes"] = [
            ("Équation", "n × 8 = 96 : quel est n ?",
             "n × 8 = 96. Find n.", "mangues", 12),
            ("Équation", "n + 15 = 40 : quel est n ?",
             "n + 15 = 40. Find n.", "FCFA", 25),
            ("Expression", "a = 6 : 3 × a + 2 ?",
             "a = 6: 3 × a + 2.", "cartes", 20),
        ]
        assert 96 / 8 == 12 and 40 - 15 == 25 and 3 * 6 + 2 == 20
        sp["defi"] = ("n × 7 = 84 · n = ", "", 12, 7)
        assert 84 / 7 == 12
        sp["h_t1"] = "1 · Trouve n : n × 6 = 54 ; n + 30 = 80."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("n × 5 = 45", 9), ("n + 12 = 20", 8),
                    ("n − 6 = 14", 20), ("n × 3 = 27", 9),
                    ("n + 25 = 50", 25), ("n ÷ 4 = 8", 32),
                    ("n × 6 = 54", 9), ("n + 30 = 80", 50),
                    ("n − 40 = 60", 100), ("n × 8 = 96", 12),
                    ("n ÷ 5 = 12", 60), ("n + 45 = 90", 45)]
        sp["h_pb"] = [
            ("Équation", "n × 8 = 96 : quel est n ?",
             "n × 8 = 96. Find n.", "mangues", 12),
            ("Équation", "n + 15 = 40 : quel est n ?",
             "n + 15 = 40. Find n.", "FCFA", 25),
            ("Expression", "a = 6 : 3 × a + 2 ?",
             "a = 6: 3 × a + 2.", "cartes", 20),
            ("Équation", "n − 40 = 60 : quel est n ?",
             "n − 40 = 60. Find n.", "perles", 100),
            ("Expression", "b = 25 : b − 5 + 10 ?",
             "b = 25: b − 5 + 10.", "FCFA", 30),
            ("Équation", "n × 12 = 96 : quel est n ?",
             "n × 12 = 96. Find n.", "feuillets", 8),
            ("Expression", "a = 10 : a × 3 − 5 ?",
             "a = 10: a × 3 − 5.", "cartes", 25),
            ("Équation", "n ÷ 6 = 15 : quel est n ?",
             "n ÷ 6 = 15. Find n.", "crayons", 90),
            ("Deux étapes", "n × 5 = 45, puis + 15 ?",
             "n × 5 = 45, then + 15.", "cartes", 24),
            ("Expression", "a = 7, b = 2 : a × b ?",
             "a = 7, b = 2: a × b.", "perles", 14),
        ]
        assert 40 - 15 == 25 and 25 - 5 + 10 == 30
        assert 96 / 12 == 8 and 10 * 3 - 5 == 25
        assert 15 * 6 == 90 and 45 / 5 + 15 == 24 and 7 * 2 == 14
        sp["f"] = [("Je lis n comme un nombre caché.",
                    "I read n as a hidden number."),
                   ("Je remplace a et b par leurs valeurs.",
                    "I replace a and b by their values."),
                   ("Je vérifie en remplaçant n.",
                    "I check by substituting n."),
                   ("Je pose les étapes au boulier.",
                    "I set the steps on the abacus.")]
    elif S == 19:
        sp["tag"] = "Module 7 · Algèbre"
        sp["titre"] = ("Équations numériques", "Simple equations")
        sp["tiges"] = 3
        sp["ligne"] = ("Chaque côté reste équilibré : ce que je fais à "
                       "gauche, je le fais à droite.",
                       "Both sides stay balanced: what I do on the "
                       "left, I do on the right.")
        sp["b_eq"] = [("n × 6 = 54 : n = ", "", 9),
                      ("n + 25 = 50 : n = ", "", 25),
                      ("n − 40 = 60 : n = ", "", 100),
                      ("n ÷ 5 = 12 : n = ", "", 60)]
        assert 54 / 6 == 9 and 50 - 25 == 25
        assert 60 + 40 == 100 and 12 * 5 == 60
        sp["mental"] = ["n × 4 = 36", "n + 18 = 30", "n − 9 = 21",
                        "n × 6 = 48", "n ÷ 3 = 15", "n + 45 = 90"]
        sp["ans_c"] = [9, 12, 30, 8, 45, 45]
        sp["astuce"] = "vérifie en remplaçant n"
        sp["dictee"] = [("neuf", "Nine", 9),
                        ("trente", "Thirty", 30),
                        ("quarante-cinq", "Forty-five", 45),
                        ("cent", "One hundred", 100)]
        sp["p1"] = dict(chip="Problème 1 · Liasses de feuillets",
                        q_en="n sheets per bundle. 6 bundles hold "
                             "3 000: what is n?",
                        q_fr="n feuillets par liasse. 6 liasses "
                             "contiennent 3 000 : quel est n ?",
                        packs=[500] * 6,
                        cap_fig="6 liasses de 500 feuillets · 6 bundles of 500",
                        unite="feuillets")
        sp["p1"]["rows"] = [("3 000 ÷ 6 =", 500), ("6 × 500 =", 3000)]
        assert 3000 / 6 == 500 and 6 * 500 == 3000
        sp["aide234"] = [
            "Aide · Help : n × 6 = 3 000 · n = 3 000 ÷ 6.",
            "Aide · Help : équilibre les deux côtés.",
            "Aide · Help : remplace n et vérifie.",
        ]
        sp["problemes"] = [
            ("Équation", "n × 6 = 3 000 : quel est n ?",
             "n × 6 = 3 000. Find n.", "feuillets", 500),
            ("Équation", "n + 250 = 1 000 : quel est n ?",
             "n + 250 = 1 000. Find n.", "FCFA", 750),
            ("Équation", "n ÷ 4 = 125 : quel est n ?",
             "n ÷ 4 = 125. Find n.", "perles", 500),
        ]
        assert 3000 / 6 == 500 and 1000 - 250 == 750
        assert 125 * 4 == 500
        sp["defi"] = ("n ÷ 8 = 1 500 · n = ", "", 12000, 8)
        assert 1500 * 8 == 12000
        sp["h_t1"] = "1 · Vérifie chaque équation en remplaçant n."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("n × 4 = 36", 9), ("n + 18 = 30", 12),
                    ("n − 9 = 21", 30), ("n × 6 = 48", 8),
                    ("n ÷ 3 = 15", 45), ("n + 45 = 90", 45),
                    ("n × 7 = 56", 8), ("n + 60 = 150", 90),
                    ("n − 75 = 25", 100), ("n × 12 = 120", 10),
                    ("n ÷ 6 = 20", 120), ("n + 130 = 300", 170)]
        sp["h_pb"] = [
            ("Équation", "n × 6 = 3 000 : quel est n ?",
             "n × 6 = 3 000. Find n.", "feuillets", 500),
            ("Équation", "n + 250 = 1 000 : quel est n ?",
             "n + 250 = 1 000. Find n.", "FCFA", 750),
            ("Équation", "n ÷ 4 = 125 : quel est n ?",
             "n ÷ 4 = 125. Find n.", "perles", 500),
            ("Équation", "n − 300 = 700 : quel est n ?",
             "n − 300 = 700. Find n.", "feuillets", 1000),
            ("Équation", "n × 25 = 1 000 : quel est n ?",
             "n × 25 = 1 000. Find n.", "cartes", 40),
            ("Deux étapes", "n × 5 = 45, puis × 2 ?",
             "n × 5 = 45, then × 2.", "cartes", 18),
            ("Équation", "n ÷ 8 = 125 : quel est n ?",
             "n ÷ 8 = 125. Find n.", "feuillets", 1000),
            ("Expression", "a = 12 : 2 × a + 6 ?",
             "a = 12: 2 × a + 6.", "perles", 30),
            ("Équation", "n + 1 200 = 2 000 : quel est n ?",
             "n + 1 200 = 2 000. Find n.", "FCFA", 800),
            ("Équation", "n × 9 = 108 : quel est n ?",
             "n × 9 = 108. Find n.", "crayons", 12),
        ]
        assert 700 + 300 == 1000 and 1000 / 25 == 40
        assert 45 / 5 * 2 == 18 and 125 * 8 == 1000
        assert 2 * 12 + 6 == 30 and 2000 - 1200 == 800
        assert 108 / 9 == 12
        sp["f"] = [("Je garde l'équilibre des deux côtés.",
                    "I keep both sides balanced."),
                   ("Je résous avec ÷, −, × ou +.",
                    "I solve with ÷, −, × or +."),
                   ("Je vérifie en remplaçant n.",
                    "I check by substituting n."),
                   ("Je pose n au boulier.",
                    "I set n on the abacus.")]
    elif S == 20:
        sp["tag"] = "Module 7 · Algèbre"
        sp["titre"] = ("Le point — l'algèbre", "Review — algebra")
        sp["tiges"] = 3
        sp["ligne"] = ("Expressions, équations : tout se vérifie.",
                       "Expressions, equations: check everything.")
        sp["b_mixte"] = [("a = 6 : 3 × a = ", "", 18),
                         ("n × 6 = 54 : n = ", "", 9),
                         ("n + 25 = 50 : n = ", "", 25),
                         ("n ÷ 5 = 12 : n = ", "", 60)]
        assert 3 * 6 == 18 and 54 / 6 == 9
        assert 50 - 25 == 25 and 12 * 5 == 60
        sp["mental"] = ["n × 5 = 45", "n + 12 = 20", "n − 6 = 14",
                        "n × 3 = 27", "n + 25 = 50", "n ÷ 4 = 8"]
        sp["ans_c"] = [9, 8, 20, 9, 25, 32]
        sp["astuce"] = "remplace et vérifie"
        sp["dictee"] = [("dix-huit", "Eighteen", 18),
                        ("neuf", "Nine", 9),
                        ("vingt-cinq", "Twenty-five", 25),
                        ("soixante", "Sixty", 60)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="n beads per bag. 4 bags hold 96: what "
                             "is n?",
                        q_fr="n billes par sac. 4 sacs contiennent "
                             "96 : quel est n ?",
                        packs=[24] * 4,
                        cap_fig="4 sacs de 24 billes · 4 bags of 24",
                        unite="billes")
        sp["p1"]["rows"] = [("96 ÷ 4 =", 24), ("4 × 24 =", 96)]
        assert 96 / 4 == 24 and 4 * 24 == 96
        sp["aide234"] = [
            "Aide · Help : n × 4 = 96 · n = 96 ÷ 4.",
            "Aide · Help : a = 6 · 3 × a = 18.",
            "Aide · Help : remplace n et vérifie.",
        ]
        sp["problemes"] = [
            ("Équation", "n × 4 = 96 : quel est n ?",
             "n × 4 = 96. Find n.", "billes", 24),
            ("Expression", "a = 5 : 4 × a + 3 ?",
             "a = 5: 4 × a + 3.", "cartes", 23),
            ("Équation", "n − 60 = 140 : quel est n ?",
             "n − 60 = 140. Find n.", "feuillets", 200),
        ]
        assert 96 / 4 == 24 and 4 * 5 + 3 == 23 and 140 + 60 == 200
        sp["defi"] = ("n × 12 = 96 · n = ", "", 8, 12)
        assert 96 / 12 == 8
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("n × 5 = 45", 9), ("n + 12 = 20", 8),
                    ("n − 6 = 14", 20), ("n × 3 = 27", 9),
                    ("n + 25 = 50", 25), ("n ÷ 4 = 8", 32),
                    ("a = 6 : 3 × a", 18), ("n × 6 = 54", 9),
                    ("n + 60 = 150", 90), ("n × 12 = 96", 8),
                    ("a = 5 : 4 × a + 3", 23), ("n − 40 = 60", 100)]
        sp["h_pb"] = [
            ("Équation", "n × 4 = 96 : quel est n ?",
             "n × 4 = 96. Find n.", "billes", 24),
            ("Expression", "a = 5 : 4 × a + 3 ?",
             "a = 5: 4 × a + 3.", "cartes", 23),
            ("Équation", "n − 60 = 140 : quel est n ?",
             "n − 60 = 140. Find n.", "feuillets", 200),
            ("Équation", "n × 6 = 3 000 : quel est n ?",
             "n × 6 = 3 000. Find n.", "feuillets", 500),
            ("Équation", "n + 250 = 1 000 : quel est n ?",
             "n + 250 = 1 000. Find n.", "FCFA", 750),
            ("Expression", "a = 10 : a × 3 − 5 ?",
             "a = 10: a × 3 − 5.", "cartes", 25),
            ("Équation", "n ÷ 4 = 125 : quel est n ?",
             "n ÷ 4 = 125. Find n.", "perles", 500),
            ("Équation", "n × 8 = 96 : quel est n ?",
             "n × 8 = 96. Find n.", "mangues", 12),
            ("Deux étapes", "n × 5 = 45, puis + 15 ?",
             "n × 5 = 45, then + 15.", "cartes", 24),
            ("Expression", "a = 7, b = 2 : a × b ?",
             "a = 7, b = 2: a × b.", "perles", 14),
        ]
        assert 140 + 60 == 200 and 3000 / 6 == 500
        assert 1000 - 250 == 750 and 10 * 3 - 5 == 25
        assert 125 * 4 == 500 and 96 / 8 == 12
        assert 45 / 5 + 15 == 24 and 7 * 2 == 14
        sp["f"] = None
        sp["f_tag"] = "Algèbre · Algebra · 1 pt each"
        sp["eval"] = [("n × 5 = 45", 9), ("n + 12 = 20", 8),
                      ("n − 6 = 14", 20), ("n × 3 = 27", 9),
                      ("n + 25 = 50", 25), ("n ÷ 4 = 8", 32),
                      ("n × 6 = 54", 9), ("n ÷ 5 = 12", 60)]
    elif S == 21:
        sp["tag"] = "Module 8 · Écoute"
        sp["titre"] = ("J'entends — décimaux et calculs",
                       "Listen — decimals and calculations")
        sp["tiges"] = 4
        sp["ligne"] = ("J'entends, je pose, le boulier calcule.",
                       "I listen, I set, the abacus computes.")
        sp["b_div"] = [("45 000 + 55 000", 100000),
                       ("340 000 + 25 000", 365000),
                       ("1 − 0,25", 0.75),
                       ("0,35 + 0,65", 1.0),
                       ("96 000 + 4 000", 100000),
                       ("0,2 + 0,8", 1.0)]
        assert 45000 + 55000 == 100000 and 340000 + 25000 == 365000
        assert proche(1 - 0.25, 0.75) and proche(0.35 + 0.65, 1.0)
        assert 96000 + 4000 == 100000 and proche(0.2 + 0.8, 1.0)
        sp["mental"] = ["45 000+55 000", "0,35+0,65", "340 000+25 000",
                        "1−0,25", "96 000+4 000", "0,2+0,8"]
        sp["ans_c"] = [100000, 1.0, 365000, 0.75, 100000, 1.0]
        sp["astuce"] = "j'entends, je pose"
        sp["dictee"] = [("trois cent mille", "Three hundred thousand",
                         300000),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("un million", "One million", 1000000),
                        ("zero virgule deux", "Zero point two", 0.2)]
        sp["d_4"] = [("340 000", 340000), ("0,45", 0.45),
                     ("1,25", 1.25), ("2 500", 2500)]
        sp["p1"] = dict(chip="Problème 1 · Liasses de billets",
                        q_en="Each bundle holds 100 000 FCFA. How much "
                             "in 3? in 5?",
                        q_fr="Chaque liasse contient 100 000 FCFA. "
                             "Combien dans 3 ? dans 5 ?",
                        packs=[100000] * 5,
                        cap_fig="5 liasses de 100 000 FCFA · 5 bundles of 100 000",
                        unite="FCFA")
        sp["p1"]["rows"] = [("3 × 100 000 =", 300000),
                            ("5 × 100 000 =", 500000)]
        assert 3 * 100000 == 300000 and 5 * 100000 == 500000
        sp["aide234"] = [
            "Aide · Help : lis 2 fois, pose tige par tige.",
            "Aide · Help : 0,45 × 100 = 45 · centièmes.",
            "Aide · Help : 2 500 = deux mille cinq cents.",
        ]
        sp["problemes"] = [
            ("Écoute", "45 000 FCFA, puis + 55 000 : total ?",
             "45 000 FCFA, then + 55 000.", "FCFA", 100000),
            ("Écoute", "0,45 L, puis + 0,55 L : plein ?",
             "0.45 L, then + 0.55 L.", "L", 1.0),
            ("Deux étapes", "340 000, puis − 25 000 ?",
             "340 000, then − 25 000.", "FCFA", 315000),
        ]
        assert 45000 + 55000 == 100000
        assert proche(0.45 + 0.55, 1.0) and 340000 - 25000 == 315000
        sp["defi"] = ("340 000 + ", "", 365000, 25000)
        assert 340000 + 25000 == 365000
        sp["h_t1"] = "1 · Dictée : cache le boulier entre chaque item."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 000 + 55 000", 100000),
                    ("340 000 + 25 000", 365000),
                    ("1 − 0,25", 0.75), ("0,35 + 0,65", 1.0),
                    ("96 000 + 4 000", 100000), ("0,2 + 0,8", 1.0),
                    ("0,45 + 0,55", 1.0), ("12 000 + 800", 12800),
                    ("1 − 0,125", 0.875), ("0,25 + 0,75", 1.0),
                    ("670 000 + 30 000", 700000), ("1,25 + 1,25", 2.5)]
        sp["h_pb"] = [
            ("Écoute", "45 000 FCFA, puis + 55 000 : total ?",
             "45 000 FCFA, then + 55 000.", "FCFA", 100000),
            ("Écoute", "0,45 L, puis + 0,55 L : plein ?",
             "0.45 L, then + 0.55 L.", "L", 1.0),
            ("Deux étapes", "340 000, puis − 25 000 ?",
             "340 000, then − 25 000.", "FCFA", 315000),
            ("Écoute", "96 000 + 4 000 : total ?",
             "96 000 + 4 000.", "feuillets", 100000),
            ("Écoute", "0,35 + 0,65 : plein ?",
             "0.35 + 0.65.", "L", 1.0),
            ("Écoute", "1 − 0,25 : reste ?",
             "1 − 0.25.", "L", 0.75),
            ("Deux étapes", "1,25 + 1,25, puis − 0,5 ?",
             "1.25 + 1.25, then − 0.5.", "L", 2.0),
            ("Écoute", "670 000 + 30 000 : total ?",
             "670 000 + 30 000.", "FCFA", 700000),
            ("Écoute", "0,125 + 0,875 : plein ?",
             "0.125 + 0.875.", "L", 1.0),
            ("Deux étapes", "12 000 + 800, puis − 800 ?",
             "12 000 + 800, then − 800.", "feuillets", 12000),
        ]
        assert proche(1.25 + 1.25 - 0.5, 2.0)
        assert 670000 + 30000 == 700000
        assert proche(0.125 + 0.875, 1.0) and 12800 - 800 == 12000
        sp["f"] = [("J'entends, je pose, je lis.",
                    "I listen, I set, I read."),
                   ("Je lis chaque item 2 fois.",
                    "I hear each item twice."),
                   ("Je cache le boulier et refais.",
                    "I hide the abacus and redo."),
                   ("Je vérifie tige par tige.",
                    "I check rod by rod.")]
    elif S == 22:
        sp["tag"] = "Module 8 · Écoute"
        sp["titre"] = ("J'entends — ×/÷ et oral",
                       "Listen — ×/÷ and mental")
        sp["tiges"] = 4
        sp["ligne"] = ("Le calcul se pose pendant que j'écoute.",
                       "The calculation sets while I listen.")
        sp["b_div"] = [("45 × 24", 1080), ("1080 − 300", 780),
                       ("15 000 ÷ 3", 5000), ("5000 × 5", 25000),
                       ("96 000 ÷ 8", 12000), ("12 × 4 + 800", 848)]
        assert 45 * 24 == 1080 and 1080 - 300 == 780
        assert 15000 / 3 == 5000 and 5000 * 5 == 25000
        assert 96000 / 8 == 12000 and 12 * 4 + 800 == 848
        sp["mental"] = ["45×24", "1080−300", "15 000÷3", "5000×5",
                        "96 000÷8", "12×4+800"]
        sp["ans_c"] = [1080, 780, 5000, 25000, 12000, 848]
        sp["astuce"] = "une étape à la fois"
        sp["dictee"] = [("quarante-cinq", "Forty-five", 45),
                        ("mille huit", "One thousand eight", 1008),
                        ("vingt-cinq mille", "Twenty-five thousand",
                         25000),
                        ("onze mille deux cents", "Eleven thousand two "
                         "hundred", 11200)]
        sp["d_4"] = [("45 × 24", 1080), ("15 000 ÷ 3", 5000),
                     ("96 000 ÷ 8", 12000), ("12 × 4 + 800", 848)]
        sp["p1"] = dict(chip="Problème 1 · Livres",
                        q_en="3 books cost 15 000 FCFA. How much for "
                             "5 books?",
                        q_fr="3 livres coûtent 15 000 FCFA. Combien "
                             "coûtent 5 livres ?",
                        packs=[15000] * 3,
                        cap_fig="3 livres pour 15 000 FCFA · 3 books for 15 000",
                        unite="FCFA")
        sp["p1"]["rows"] = [("15 000 ÷ 3 =", 5000), ("5 × 5 000 =", 25000)]
        assert 15000 / 3 == 5000 and 5 * 5000 == 25000
        sp["aide234"] = [
            "Aide · Help : 45 × 24 = 1 080 · produits partiels.",
            "Aide · Help : 15 000 ÷ 3 = 5 000 · le prix d'un.",
            "Aide · Help : 12 × 4 = 48, + 800 = 848.",
        ]
        sp["problemes"] = [
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Écoute", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "cartes", 780),
            ("Deux étapes", "96 000 ÷ 8, puis − 800 ?",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
        ]
        assert 15000 / 3 * 5 == 25000 and 45 * 24 - 300 == 780
        assert 96000 / 8 - 800 == 11200
        sp["defi"] = ("12 × 4 + ", "", 848, 800)
        assert 12 * 4 + 800 == 848
        sp["h_t1"] = "1 · Dictée ×/÷ : montre chaque étape."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("45 × 24", 1080), ("1080 − 300", 780),
                    ("15 000 ÷ 3", 5000), ("5000 × 5", 25000),
                    ("96 000 ÷ 8", 12000), ("12 × 4 + 800", 848),
                    ("60 ÷ 4 + 25", 40), ("2 × (5 + 3) − 6", 10),
                    ("45 × 24 ÷ 8", 135), ("875 ÷ 25 × 2", 70),
                    ("0,25 × 4 + 0,5", 1.5), ("346 × 27 − 42", 9300)]
        sp["h_pb"] = [
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Écoute", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "cartes", 780),
            ("Deux étapes", "96 000 ÷ 8, puis − 800 ?",
             "96 000 ÷ 8, then − 800.", "feuillets", 11200),
            ("Écoute", "5000 × 5 : total ?",
             "5000 × 5.", "FCFA", 25000),
            ("Écoute", "15 000 ÷ 3 : prix d'un ?",
             "15 000 ÷ 3.", "FCFA", 5000),
            ("Écoute", "12 × 4 + 800 : total ?",
             "12 × 4 + 800.", "perles", 848),
            ("Deux étapes", "1080 ÷ 3, puis + 120 ?",
             "1080 ÷ 3, then + 120.", "cartes", 480),
            ("Écoute", "60 ÷ 4 + 25 : total ?",
             "60 ÷ 4 + 25.", "crayons", 40),
            ("Règle de trois", "4 cahiers = 5 000. 8 cahiers ?",
             "4 books = 5 000. 8 books?", "FCFA", 10000),
            ("Écoute", "2 × (5 + 3) − 6 : total ?",
             "2 × (5 + 3) − 6.", "perles", 10),
        ]
        assert 1080 / 3 + 120 == 480 and 60 / 4 + 25 == 40
        assert 5000 / 4 * 8 == 10000 and 2 * 8 - 6 == 10
        sp["f"] = [("J'écris chaque étape en l'écoutant.",
                    "I write each step as I listen."),
                   ("Je pose × et ÷ au boulier.",
                    "I set × and ÷ on the abacus."),
                   ("Je refais dans ma tête les yeux fermés.",
                    "I redo in my head, eyes closed."),
                   ("Je vérifie chaque étape.",
                    "I check each step.")]
    elif S == 23:
        sp["tag"] = "Module 8 · Écoute"
        sp["titre"] = ("Le point — l'écoute", "Review — listening")
        sp["tiges"] = 4
        sp["ligne"] = ("Grands nombres, décimaux, calculs : tout "
                       "s'entend.",
                       "Large numbers, decimals, calculations: "
                       "everything is heard.")
        sp["b_div"] = [("340 000 + 25 000", 365000),
                       ("0,35 + 0,65", 1.0),
                       ("45 × 24", 1080), ("1080 − 300", 780),
                       ("96 000 ÷ 8", 12000), ("0,2 + 0,8", 1.0)]
        assert 340000 + 25000 == 365000
        assert proche(0.35 + 0.65, 1.0) and 45 * 24 == 1080
        assert 1080 - 300 == 780 and 96000 / 8 == 12000
        assert proche(0.2 + 0.8, 1.0)
        sp["mental"] = ["340 000+25 000", "0,35+0,65", "45×24",
                        "1080−300", "96 000÷8", "0,2+0,8"]
        sp["ans_c"] = [365000, 1.0, 1080, 780, 12000, 1.0]
        sp["astuce"] = "j'entends, je pose"
        sp["dictee"] = [("trois cent mille", "Three hundred thousand",
                         300000),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("un million", "One million", 1000000),
                        ("zero virgule deux", "Zero point two", 0.2)]
        sp["d_4"] = [("340 000", 340000), ("0,45", 0.45),
                     ("45 × 24", 1080), ("96 000 ÷ 8", 12000)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de billes",
                        q_en="Each bag holds 250 000 beads. How many "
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
            "Aide · Help : 340 000 + 25 000 · tiges.",
            "Aide · Help : 45 × 24 · produits partiels.",
            "Aide · Help : 0,45 + 0,55 = 1 · amis.",
        ]
        sp["problemes"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "cartes", 780),
            ("Deux étapes", "1,25 + 1,25, puis − 0,5 ?",
             "1.25 + 1.25, then − 0.5.", "L", 2.0),
        ]
        assert 340000 + 25000 == 365000 and 45 * 24 - 300 == 780
        assert proche(1.25 + 1.25 - 0.5, 2.0)
        sp["defi"] = ("250 000 × ", "", 1000000, 4)
        assert 250000 * 4 == 1000000
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("340 000 + 25 000", 365000),
                    ("0,35 + 0,65", 1.0), ("45 × 24", 1080),
                    ("1080 − 300", 780), ("96 000 ÷ 8", 12000),
                    ("0,2 + 0,8", 1.0), ("15 000 ÷ 3", 5000),
                    ("5000 × 5", 25000), ("12 000 + 800", 12800),
                    ("1 − 0,25", 0.75), ("12 × 4 + 800", 848),
                    ("0,25 + 0,75", 1.0)]
        sp["h_pb"] = [
            ("Écoute", "340 000, puis + 25 000 : total ?",
             "340 000, then + 25 000.", "FCFA", 365000),
            ("Écoute", "45 × 24, puis − 300 ?",
             "45 × 24, then − 300.", "cartes", 780),
            ("Deux étapes", "1,25 + 1,25, puis − 0,5 ?",
             "1.25 + 1.25, then − 0.5.", "L", 2.0),
            ("Écoute", "96 000 ÷ 8 : combien ?",
             "96 000 ÷ 8.", "feuillets", 12000),
            ("Règle de trois", "3 livres = 15 000. 5 livres ?",
             "3 books = 15 000. 5 books?", "FCFA", 25000),
            ("Écoute", "0,125 + 0,875 : plein ?",
             "0.125 + 0.875.", "L", 1.0),
            ("Écoute", "12 × 4 + 800 : total ?",
             "12 × 4 + 800.", "perles", 848),
            ("Deux étapes", "12 000 + 800, puis − 800 ?",
             "12 000 + 800, then − 800.", "feuillets", 12000),
            ("Écoute", "5000 × 5 : total ?",
             "5000 × 5.", "FCFA", 25000),
            ("Écoute", "0,25 + 0,75 : plein ?",
             "0.25 + 0.75.", "L", 1.0),
        ]
        assert 96000 / 8 == 12000 and 15000 / 3 * 5 == 25000
        assert proche(0.125 + 0.875, 1.0) and 12800 - 800 == 12000
        sp["f"] = None
        sp["f_tag"] = "Écoute · Listening · 1 pt each"
        sp["eval"] = [("12 000 + 800", 12800), ("0,35 + 0,65", 1.0),
                      ("12 000 − 800", 11200), ("1 − 0,25", 0.75),
                      ("960 + 40", 1000), ("0,25 + 0,75", 1.0),
                      ("1 200 + 800", 2000), ("1 − 0,45", 0.55)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        assert proche(calc5(lbl), v), lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert proche(calc5(m), v), m
    for lbl, v in sp.get("eval", []):
        assert proche(calc5(lbl), v), lbl
    for lbl, v in sp.get("b_div", []):
        assert proche(calc5(lbl), v), lbl
    for lbl, v in sp.get("d_4", []):
        assert proche(calc5(lbl), v), lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0
    return sp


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
A_DATA = {
    18: ("A letter stands for a number — compute with it.",
         "Une lettre tient la place d'un nombre — calcule avec.",
         [("Les expressions · Expressions", "a = 5 : 2 × a = 10"),
          ("Le nombre caché · Hidden number",
           "n × 5 = 45 · n = 9")],
         3, 45, "n × 5 = 45 : n = 9 — remplace et vérifie",
         "n × 5 = 45: n = 9 — substitute and check"),
    19: ("Keep both sides balanced — solve for n.",
         "Les deux côtés restent équilibrés — résous pour n.",
         [("Équilibre · Balance", "n + 25 = 50 · n = 25"),
          ("Vérifie · Check", "25 + 25 = 50 : oui !")],
         3, 50, "n + 25 = 50 : n = 25 — équilibre !",
         "n + 25 = 50: n = 25 — keep the balance!"),
    20: ("Quick recall before the check-up: expressions, equations!",
         "Rappel rapide avant le bilan : expressions, équations !",
         [("Expressions · Expressions", "a = 6 : 3 × a = 18"),
          ("Équations · Equations", "n × 6 = 54 · n = 9")],
         3, 18, "a = 6 : 3 × a = 18 — remplace a",
         "a = 6: 3 × a = 18 — substitute a"),
    21: ("I listen, I set, the abacus reads — each item twice.",
         "J'entends, je pose, le boulier lit — chaque item 2 fois.",
         [("Grands nombres · Large numbers",
           "340 000 : 3-4-0 puis 000"),
          ("Décimaux · Decimals", "0,45 : montre 45")],
         6, 340000, "340 000 : j'entends, je pose tige par tige",
         "340 000: I listen, I set rod by rod"),
    22: ("The calculation sets while I listen — one step at a time.",
         "Le calcul se pose pendant que j'écoute — une étape à la "
         "fois.",
         [("× et ÷ écoutés · Heard × and ÷",
           "45 × 24 = 1 080"),
          ("Deux étapes · Two steps", "12 × 4 + 800 = 848")],
         6, 1080, "45 × 24 = 1 080 : j'écris en écoutant",
         "45 × 24 = 1 080: I write as I listen"),
    23: ("Quick recall before the check-up: listening!",
         "Rappel rapide avant le bilan : l'écoute !",
         [("Grands nombres · Large numbers",
           "340 000 + 25 000"),
          ("Calculs · Calculations", "45 × 24 − 300")],
         6, 340000, "340 000 : l'écoute de tout",
         "340 000: listening to everything"),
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
    sw, sh = 34 * mm, 13 * mm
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
    if S in (21, 22, 23):
        y = consigne(c, x0, y,
                     "Listen and compute. Write each answer.",
                     "Écoute et calcule. Écris chaque réponse.",
                     largeur, taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        for i, (lbl, v) in enumerate(sp["b_div"]):
            cx = x0 + (i % 3) * col3
            yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            text(c, cx + 4 * mm, yy, lbl, "Nunito-Bold", 11, INK)
            zx = cx + 4 * mm + tw(lbl, "Nunito-Bold", 11) + 4 * mm
            zw = cx + col3 - 8 * mm - zx
            assert zw > 12 * mm, f"b_div trop large S{sp['S']} : {lbl}"
            if corrige:
                rep(c, zx + zw / 2, yy, fmt(v), 10)
            else:
                ligne_points(c, zx, yy, zw, couleur=ACC)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 18:
        y = consigne(c, x0, y,
                     "Replace the letters, then compute.",
                     "Remplace les lettres, puis calcule.", largeur,
                     taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_expr"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            if lead:
                text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
                tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_expr {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, fmt(v), 9.5)
            if tail:
                text(c, tx + 15 * mm, yy, tail, "Nunito-Bold", 11.5, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 19:
        y = consigne(c, x0, y,
                     "Solve each equation. Keep the balance!",
                     "Résous chaque équation. Garde l'équilibre !",
                     largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_eq"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            if lead:
                text(c, tx, yy, lead, "Nunito-Bold", 11.5, INK)
                tx += tw(lead, "Nunito-Bold", 11.5) + 1.5 * mm
            assert tx + 14 * mm <= cx + col2 - 6 * mm, f"b_eq {i}"
            boite_reponse(c, tx, yy - 1.9 * mm, 14 * mm, 6.6 * mm,
                          fill=BLANC)
            if corrige:
                rep(c, tx + 7 * mm, yy + 0.6 * mm, fmt(v), 9.5)
            if tail:
                text(c, tx + 15 * mm, yy, tail, "Nunito-Bold", 11.5, INK)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    elif S == 20:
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
    if "d_4" not in sp:
        return y_sor3 - 17.4 * mm
    # cartes d'écoute 4 colonnes (calculs entendus) — compact
    y = y_sor3 - 18.6 * mm
    cw_ = (largeur - 3 * 5 * mm) / 4
    for i, (lbl, v) in enumerate(sp["d_4"]):
        cx = x0 + i * (cw_ + 5 * mm)
        rrect(c, cx, y - 11 * mm, cw_, 11 * mm, 2, fill=ACC_P)
        text(c, cx + cw_ / 2, y - 4.4 * mm, lbl, "Nunito-Bold", 10.5,
             INK, align="c")
        boite_reponse_centree(c, cx + cw_ / 2, y - 10.4 * mm, 14 * mm,
                              5.8 * mm, fill=BLANC)
        if corrige:
            rep(c, cx + cw_ / 2, y - 8.7 * mm, fmt(v), 9)
    return y - 12.6 * mm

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
            else 9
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
    for S in (18, 19, 20, 21, 22, 23):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
