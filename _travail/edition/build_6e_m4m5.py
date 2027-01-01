"""
6e — Modules M4 (S9–11 : décimaux, +/-, rendus place-value) et
M5 (S12–14 : relatifs — droite numérique, valeur absolue, opposés).
Niveau 8 (G7) — EN : IB MYP 2. Même gabarit que M1-M3 : page
gauche A/B/C/F, page droite D/E/Défi/H. Évaluations /8 en S11 et S14.
Pas de soroban ici (décimaux/relatifs = dessins) : bloc A = chips de
place value ou droite numérique, bloc D = cartes d'écoute.
Réponses CALCULÉES + asserts transversaux (fval : décimales, signes).
"""


import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "6e")
os.makedirs(OUT, exist_ok=True)
W, H = 210 * mm, 297 * mm
NIV = 8
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
FOOT = "Abacus · Livre de l'élève · 6e — AICB · Oak International School"


def fmt(n):
    """Affichage FR : espaces milliers, virgule décimale, moins U+2212."""
    if isinstance(n, float):
        if n == int(n) and abs(n) >= 10000:
            return fmt(int(n))
        s = f"{n:g}"
        if "." in s:
            ip, dp = s.split(".")
            if len(ip) > 4 and ip.isdigit():
                ip = f"{int(ip):,}".replace(",", " ")
            s = ip + "," + dp
        elif len(s) > 4 and s.isdigit():
            s = f"{int(s):,}".replace(",", " ")
        return s
    if n < 0:
        return "−" + fmt(-n)
    return str(n) if n < 10000 else f"{n:,}".replace(",", " ")


def fval(t):
    """Valeur d'un terme : '−3', '0,5', '12', '1M'."""
    t = t.strip().replace(" ", "")
    if t.endswith("M"):
        return float(int("".join(ch for ch in t[:-1] if ch.isdigit())
                         or "0")) * 1000000
    neg = t.startswith("−")
    digits = "".join(ch for ch in t if ch.isdigit() or ch == ",")
    if "," in digits:
        v = float(digits.replace(",", "."))
    else:
        v = float(int(digits or "0"))
    return -v if neg else v


def hval(t):
    """Valeur d'un terme : accepte '1M' (= 1 000 000), espaces."""
    t = t.strip()
    if t.endswith("M"):
        digits = "".join(ch for ch in t[:-1] if ch.isdigit())
        return int(digits) * 1000000
    digits = "".join(ch for ch in t if ch.isdigit())
    return int(digits)


def carte_page_local(c, page_gauche, sp):
    """Fond de page 6e (paramètre footer du kit)."""
    return carte_page(c, W, H, page_gauche=page_gauche,
                      numero=sp["pages"][0 if page_gauche else 1],
                      niveau=NIV, footer=FOOT)


def rep(c, x, y, s, size=10, align="c"):
    """Réponse en rouge (mode corrigé uniquement)."""
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    if S == 9:
        sp["tag"] = "Module 4 · Les décimaux"
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")

        sp["titre"] = ("Les décimaux", "Decimal numbers")
        sp["a_en"] = ("Tenths and hundredths: 0.1 is one tenth, "
                      "0.01 is one hundredth.")
        sp["a_fr"] = ("Dixièmes et centièmes : 0,1 = un dixième, "
                      "0,01 = un centième.")
        sp["ligne"] = ("1 dixième = 0,1 ; 1 centième = 0,01.",
                       "1 tenth = 0.1; 1 hundredth = 0.01.")
        sp["a_chips"] = ["2 unités", "4 dixièmes", "5 centièmes",
                         "= 2,45"]
        sp["demo_cap"] = ("2,45 = 2 + 0,4 + 0,05",
                          "2.45 = 2 + 4 tenths + 5 hundredths")
        sp["b_en"] = "Write each number as a decimal."
        sp["b_fr"] = "Écris chaque nombre sous forme décimale."
        sp["b_div"] = [("2 u, 4 d, 5 c =", 2.45), ("1 u, 7 d =", 1.7),
                       ("0 u, 3 d, 2 c =", 0.32), ("5 u, 0 d, 8 c =",
                                                   5.08),
                       ("12 u, 6 d =", 12.6), ("4 u, 1 d, 9 c =", 4.19)]
        for lead, q in sp["b_div"]:
            pass
        assert round(2 + 0.4 + 0.05, 6) == 2.45
        assert round(1 + 0.7, 6) == 1.7
        assert round(0 + 0.3 + 0.02, 6) == 0.32
        assert round(5 + 0.0 + 0.08, 6) == 5.08
        assert round(12 + 0.6, 6) == 12.6
        assert round(4 + 0.1 + 0.09, 6) == 4.19
        sp["mental"] = ["0,5 + 0,3", "2,4 + 0,5", "0,8 − 0,3",
                        "1,5 + 0,4", "0,7 − 0,2", "2,6 + 0,3"]
        sp["ans_c"] = [0.8, 2.9, 0.5, 1.9, 0.5, 2.9]
        sp["astuce"] = "0,1 = 1 dixième"
        sp["dictee"] = [("un virgule huit", "One point eight", 1.8),
                        ("deux virgule cinq", "Two point five", 2.5),
                        ("trois virgule six", "Three point six", 3.6),
                        ("quatre virgule un", "Four point one", 4.1)]
        sp["p1"] = dict(chip="Problème 1 · Bouteilles d'eau",
                        q_en="Each bottle holds 1.25 L. How much in 2? "
                             "in 4?",
                        q_fr="Chaque bouteille contient 1,25 L. Combien "
                             "dans 2 ? dans 4 ?",
                        boxes=(1.25, 2, 4, ""), unite="L")
        sp["p1"]["rows"] = [("2 × 1,25 =", 2.5), ("4 × 1,25 =", 5.0)]
        assert round(2 * 1.25, 6) == 2.5 and round(4 * 1.25, 6) == 5.0
        sp["aide234"] = [
            "Aide · Help : 0,45 = 4 dixièmes + 5 centièmes.",
            "Aide · Help : 2 × 1,25 : double 1,25.",
            "Aide · Help : 5,08 : zéro dixième !",
        ]
        sp["problemes"] = [
            ("Mesure", "1,5 L + 2,25 L : total ?",
             "1.5 L plus 2.25 L.", "L", 3.75),
            ("Marché", "2,5 kg − 1,25 kg : reste ?",
             "2.5 kg minus 1.25 kg.", "kg", 1.25),
            ("Deux étapes", "0,8 + 1,2, puis − 0,5 ?",
             "0.8 plus 1.2, minus 0.5.", "L", 1.5),
        ]
        assert round(1.5 + 2.25, 6) == 3.75
        assert round(2.5 - 1.25, 6) == 1.25
        assert round(0.8 + 1.2 - 0.5, 6) == 1.5
        sp["defi"] = ("", "+ 0,5", 3.0, 2.5)
        assert round(2.5 + 0.5, 6) == 3.0
        sp["h_t1"] = "1 · Lis 2,45 et 5,08 à voix haute."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,5 + 0,3", 0.8), ("2,4 + 0,5", 2.9),
                    ("0,8 − 0,3", 0.5), ("1,5 + 0,4", 1.9),
                    ("0,7 − 0,2", 0.5), ("2,6 + 0,3", 2.9),
                    ("3,5 + 1,2", 4.7), ("4,6 − 0,4", 4.2),
                    ("1,25 + 0,5", 1.75), ("2,5 − 1,25", 1.25),
                    ("0,9 + 0,9", 1.8), ("5,5 − 2,5", 3.0)]
        sp["h_pb"] = [
            ("Mesure", "1,5 L + 2,25 L : total ?",
             "1.5 L plus 2.25 L.", "L", 3.75),
            ("Marché", "2,5 kg − 1,25 kg : reste ?",
             "2.5 kg minus 1.25 kg.", "kg", 1.25),
            ("Deux étapes", "0,8 + 1,2, puis − 0,5 ?",
             "0.8 plus 1.2, minus 0.5.", "L", 1.5),
            ("Mesure", "0,75 m + 0,25 m : total ?",
             "0.75 m plus 0.25 m.", "m", 1.0),
            ("Marché", "5,5 kg − 2,5 kg : reste ?",
             "5.5 kg minus 2.5 kg.", "kg", 3.0),
            ("Deux étapes", "2,4 + 0,6, puis − 1 ?",
             "2.4 plus 0.6, minus 1.", "kg", 2.0),
            ("Mesure", "1,25 m − 0,5 m : reste ?",
             "1.25 m minus 0.5 m.", "m", 0.75),
            ("Marché", "0,5 kg, 4 fois : total ?",
             "0.5 kg, 4 times.", "kg", 2.0),
            ("Deux étapes", "1,1 + 1,1, puis + 0,3 ?",
             "1.1 plus 1.1, plus 0.3.", "L", 2.5),
            ("Mesure", "3 − 0,25 L : reste ?",
             "3 minus 0.25 L.", "L", 2.75),
        ]
        assert round(0.75 + 0.25, 6) == 1.0
        assert round(2.4 + 0.6 - 1, 6) == 2.0
        assert round(1.25 - 0.5, 6) == 0.75
        assert round(0.5 * 4, 6) == 2.0
        assert round(1.1 + 1.1 + 0.3, 6) == 2.5
        assert round(3 - 0.25, 6) == 2.75
        sp["f"] = [("Je lis 2,45 à voix haute.", "I read 2.45 aloud."),
                   ("J'écris 0,05 en chiffres.", "I write 0.05 in digits."),
                   ("Je sais que 0,1 = 1 dixième.",
                    "I know 0.1 = 1 tenth."),
                   ("Je vérifie mes décimaux.", "I check my decimals.")]
    elif S == 10:
        sp["tag"] = "Module 4 · Les décimaux"
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")

        sp["titre"] = ("Additionner les décimaux",
                       "Adding decimals")
        sp["a_en"] = "Line up the decimal points, then add."
        sp["a_fr"] = ("J'aligne les virgules, puis j'additionne.")
        sp["ligne"] = ("J'aligne les virgules, puis j'additionne.",
                       "I line up the decimal points, then I add.")
        sp["a_chips"] = ["2,45", "+ 1,3", "= 3,75"]
        sp["demo_cap"] = ("j'aligne les virgules, puis j'ajoute",
                          "line up the decimal points, then add")
        sp["b_en"] = "Add. Line up the decimal points."
        sp["b_fr"] = "Additionne. Aligne les virgules."
        sp["b_div"] = [("2,45 + 1,3 =", 3.75), ("1,5 + 2,25 =", 3.75),
                       ("0,6 + 0,45 =", 1.05), ("3,5 + 1,25 =", 4.75),
                       ("2,6 + 0,4 =", 3.0), ("1,15 + 2,85 =", 4.0)]
        assert round(2.45 + 1.3, 6) == 3.75
        assert round(1.5 + 2.25, 6) == 3.75
        assert round(0.6 + 0.45, 6) == 1.05
        assert round(3.5 + 1.25, 6) == 4.75
        assert round(2.6 + 0.4, 6) == 3.0
        assert round(1.15 + 2.85, 6) == 4.0
        sp["mental"] = ["0,5 + 0,45", "1,2 + 1,3", "0,75 + 0,25",
                        "2,5 + 2,5", "0,9 + 1,1", "1,5 + 0,5"]
        sp["ans_c"] = [0.95, 2.5, 1.0, 5.0, 2.0, 2.0]
        sp["astuce"] = "aligne les virgules"
        sp["dictee"] = [("trois virgule cinq", "Three point five", 3.5),
                        ("un virgule deux", "One point two", 1.2),
                        ("cinq virgule six", "Five point six", 5.6),
                        ("deux virgule neuf", "Two point nine", 2.9)]
        sp["p1"] = dict(chip="Problème 1 · Bidons d'eau",
                        q_en="Each can holds 1.5 L. How much in 2? in 4?",
                        q_fr="Chaque bidon contient 1,5 L. Combien dans "
                             "2 ? dans 4 ?",
                        boxes=(1.5, 2, 4, ""), unite="L")
        sp["p1"]["rows"] = [("2 × 1,5 =", 3.0), ("4 × 1,5 =", 6.0)]
        assert round(2 * 1.5, 6) == 3.0 and round(4 * 1.5, 6) == 6.0
        sp["aide234"] = [
            "Aide · Help : 2,45 + 1,3 : les virgules d'abord.",
            "Aide · Help : 5 − 2,25 : 5,00 − 2,25.",
            "Aide · Help : 1,5 + 2,5 = 4, puis − 0,75.",
        ]
        sp["problemes"] = [
            ("Mesure", "2,45 L + 1,3 L : total ?",
             "2.45 L plus 1.3 L.", "L", 3.75),
            ("Marché", "5 − 2,25 kg : reste ?",
             "5 minus 2.25 kg.", "kg", 2.75),
            ("Deux étapes", "1,5 + 2,5, puis − 0,75 ?",
             "1.5 plus 2.5, minus 0.75.", "L", 3.25),
        ]
        assert round(2.45 + 1.3, 6) == 3.75
        assert round(5 - 2.25, 6) == 2.75
        assert round(1.5 + 2.5 - 0.75, 6) == 3.25
        sp["defi"] = ("", "+ 1,25", 5.0, 3.75)
        assert round(3.75 + 1.25, 6) == 5.0
        sp["h_t1"] = "1 · Refais 2,45 + 1,3 dans ta tête."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,45 + 1,3", 3.75), ("1,5 + 2,25", 3.75),
                    ("0,6 + 0,45", 1.05), ("3,5 + 1,25", 4.75),
                    ("2,6 + 0,4", 3.0), ("1,15 + 2,85", 4.0),
                    ("0,5 + 0,5", 1.0), ("1,25 + 1,25", 2.5),
                    ("2,2 − 0,2", 2.0), ("5,5 − 0,5", 5.0),
                    ("3,3 − 1,3", 2.0), ("4,4 − 2,4", 2.0)]
        sp["h_pb"] = [
            ("Mesure", "2,45 L + 1,3 L : total ?",
             "2.45 L plus 1.3 L.", "L", 3.75),
            ("Marché", "5 − 2,25 kg : reste ?",
             "5 minus 2.25 kg.", "kg", 2.75),
            ("Deux étapes", "1,5 + 2,5, puis − 0,75 ?",
             "1.5 plus 2.5, minus 0.75.", "L", 3.25),
            ("Mesure", "0,5 L + 0,5 L + 0,5 L : total ?",
             "0.5 L three times.", "L", 1.5),
            ("Marché", "10 − 3,5 kg : reste ?",
             "10 minus 3.5 kg.", "kg", 6.5),
            ("Deux étapes", "2,75 + 1,25, puis − 2 ?",
             "2.75 plus 1.25, minus 2.", "L", 2.0),
            ("Mesure", "1,5 m + 1,5 m + 0,25 m : total ?",
             "1.5 m, 1.5 m, 0.25 m.", "m", 3.25),
            ("Marché", "0,75 kg, 2 fois : total ?",
             "0.75 kg, 2 times.", "kg", 1.5),
            ("Deux étapes", "4,5 − 1,5, puis + 0,25 ?",
             "4.5 minus 1.5, plus 0.25.", "kg", 3.25),
            ("Mesure", "2 − 0,5 − 0,5 : reste ?",
             "2 minus 0.5 minus 0.5.", "L", 1.0),
        ]
        assert round(0.5 * 3, 6) == 1.5
        assert round(10 - 3.5, 6) == 6.5
        assert round(2.75 + 1.25 - 2, 6) == 2.0
        assert round(1.5 + 1.5 + 0.25, 6) == 3.25
        assert round(0.75 * 2, 6) == 1.5
        assert round(4.5 - 1.5 + 0.25, 6) == 3.25
        assert round(2 - 0.5 - 0.5, 6) == 1.0
        sp["f"] = [("J'aligne les virgules.", "I line up the decimal "
                                                 "points."),
                   ("J'additionne les décimaux.", "I add decimals."),
                   ("Je soustrais les décimaux.", "I subtract decimals."),
                   ("Je vérifie avec une addition.",
                    "I check with an addition.")]
    elif S == 11:
        sp["tag"] = "Module 4 · Les décimaux"
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")

        sp["titre"] = ("Le point — les décimaux",
                       "Review — decimals")
        sp["a_en"] = "Check-up: read, write, add, subtract decimals."
        sp["a_fr"] = ("Bilan : lire, écrire, additionner, soustraire les "
                      "décimaux.")
        sp["ligne"] = ("Lire, écrire, additionner, vérifier.",
                       "Read, write, add, check.")
        sp["a_chips"] = ["2,5 − 1,25", "= 1,25"]
        sp["demo_cap"] = ("récap : lire, écrire, additionner",
                          "recap: read, write, add")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("0,5 + 0,3 =", 0.8), ("2,5 − 1,25 =", 1.25),
                       ("2,45 + 1,3 =", 3.75), ("5 − 0,25 =", 4.75),
                       ("1,5 + 1,5 =", 3.0), ("3,6 − 0,6 =", 3.0)]
        assert round(0.5 + 0.3, 6) == 0.8
        assert round(2.5 - 1.25, 6) == 1.25
        assert round(2.45 + 1.3, 6) == 3.75
        assert round(5 - 0.25, 6) == 4.75
        assert round(1.5 + 1.5, 6) == 3.0
        assert round(3.6 - 0.6, 6) == 3.0
        sp["mental"] = ["0,2 + 0,7", "1,5 − 0,3", "0,6 + 0,6",
                        "2,8 − 1,5", "1,25 + 1,25", "4,5 − 2,5"]
        sp["ans_c"] = [0.9, 1.2, 1.2, 1.3, 2.5, 2.0]
        sp["astuce"] = "aligne les virgules"
        sp["dictee"] = [("trois virgule un", "Three point one", 3.1),
                        ("deux virgule six", "Two point six", 2.6),
                        ("un virgule neuf", "One point nine", 1.9),
                        ("cinq virgule cinq", "Five point five", 5.5)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0.25 L. How much in 4? "
                             "in 8?",
                        q_fr="Chaque verre contient 0,25 L. Combien dans "
                             "4 ? dans 8 ?",
                        boxes=(0.25, 4, 8, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("8 × 0,25 =", 2.0)]
        assert round(4 * 0.25, 6) == 1.0 and round(8 * 0.25, 6) == 2.0
        sp["aide234"] = [
            "Aide · Help : 0,5 + 0,3 = 0,8.",
            "Aide · Help : 5 − 0,25 = 4,75.",
            "Aide · Help : 8 × 0,25 = 2.",
        ]
        sp["problemes"] = [
            ("Mesure", "0,75 L + 0,25 L : total ?",
             "0.75 L plus 0.25 L.", "L", 1.0),
            ("Marché", "2 − 1,5 kg : reste ?",
             "2 minus 1.5 kg.", "kg", 0.5),
            ("Deux étapes", "1,25 + 1,25, puis − 0,5 ?",
             "1.25 plus 1.25, minus 0.5.", "L", 2.0),
        ]
        assert round(0.75 + 0.25, 6) == 1.0
        assert round(2 - 1.5, 6) == 0.5
        assert round(1.25 + 1.25 - 0.5, 6) == 2.0
        sp["defi"] = ("", "× 4", 1.0, 0.25)
        assert round(0.25 * 4, 6) == 1.0
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,2 + 0,7", 0.9), ("1,5 − 0,3", 1.2),
                    ("0,6 + 0,6", 1.2), ("2,8 − 1,5", 1.3),
                    ("1,25 + 1,25", 2.5), ("4,5 − 2,5", 2.0),
                    ("0,9 + 0,1", 1.0), ("3,5 − 0,5", 3.0),
                    ("2,45 + 1,55", 4.0), ("6 − 1,25", 4.75),
                    ("0,75 + 0,75", 1.5), ("5,5 − 0,75", 4.75)]
        sp["h_pb"] = [
            ("Mesure", "0,75 L + 0,25 L : total ?",
             "0.75 L plus 0.25 L.", "L", 1.0),
            ("Marché", "2 − 1,5 kg : reste ?",
             "2 minus 1.5 kg.", "kg", 0.5),
            ("Deux étapes", "1,25 + 1,25, puis − 0,5 ?",
             "1.25 plus 1.25, minus 0.5.", "L", 2.0),
            ("Mesure", "3 verres de 0,25 L : total ?",
             "3 glasses of 0.25 L.", "L", 0.75),
            ("Marché", "5 − 2,5 kg : reste ?",
             "5 minus 2.5 kg.", "kg", 2.5),
            ("Deux étapes", "0,5 + 0,5, puis + 1,25 ?",
             "0.5 plus 0.5, plus 1.25.", "L", 2.25),
            ("Mesure", "1,75 m − 0,25 m : reste ?",
             "1.75 m minus 0.25 m.", "m", 1.5),
            ("Marché", "1,5 kg, 2 fois : total ?",
             "1.5 kg, 2 times.", "kg", 3.0),
            ("Deux étapes", "3 − 0,5, puis − 1,25 ?",
             "3 minus 0.5, minus 1.25.", "L", 1.25),
            ("Mesure", "0,25 m, 4 fois : total ?",
             "0.25 m, 4 times.", "m", 1.0),
        ]
        assert round(3 * 0.25, 6) == 0.75
        assert round(5 - 2.5, 6) == 2.5
        assert round(0.5 + 0.5 + 1.25, 6) == 2.25
        assert round(1.75 - 0.25, 6) == 1.5
        assert round(1.5 * 2, 6) == 3.0
        assert round(3 - 0.5 - 1.25, 6) == 1.25
        assert round(0.25 * 4, 6) == 1.0
        sp["f"] = None
        sp["f_tag"] = "Décimaux · Decimals · 1 pt each"
        sp["eval"] = [("0,5 + 0,3", 0.8), ("2,5 − 1,25", 1.25),
                      ("2,45 + 1,3", 3.75), ("0,6 + 0,45", 1.05),
                      ("5 − 0,25", 4.75), ("1,15 + 2,85", 4.0),
                      ("3,6 − 0,6", 3.0), ("1,25 + 1,25", 2.5)]
    elif S == 12:
        sp["tag"] = "Module 5 · Les relatifs"
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")

        sp["titre"] = ("Les nombres relatifs", "Signed numbers")
        sp["a_en"] = ("New numbers: negatives! They live left of zero "
                      "on the number line.")
        sp["a_fr"] = ("De nouveaux nombres : les négatifs, à gauche de "
                      "zéro sur la droite numérique.")
        sp["ligne"] = ("À droite de 0 : positifs. À gauche : négatifs.",
                       "Right of 0: positives. Left: negatives.")
        sp["nl"] = (-5, 5)
        sp["nl_hi"] = [(-3, "négatif !")]
        sp["demo_cap"] = ("−3 : 3 unités à gauche de zéro",
                          "−3: 3 units to the left of zero")
        sp["b_en"] = "Find each answer on the number line."
        sp["b_fr"] = "Trouve chaque réponse sur la droite numérique."
        sp["b_div"] = [("−3 + 5 =", 2), ("−4 + 6 =", 2),
                       ("−2 − 3 =", -5), ("3 − 7 =", -4),
                       ("−5 + 5 =", 0), ("−1 + 4 =", 3)]
        assert -3 + 5 == 2 and -4 + 6 == 2 and -2 - 3 == -5
        assert 3 - 7 == -4 and -5 + 5 == 0 and -1 + 4 == 3
        sp["mental"] = ["−5 + 3", "−2 + 7", "−1 − 4", "2 − 6",
                        "−6 + 6", "−3 + 8"]
        sp["ans_c"] = [-2, 5, -5, -4, 0, 5]
        sp["astuce"] = "gauche = négatif"
        sp["dictee"] = [("moins trois", "Minus three", -3),
                        ("plus cinq", "Plus five", 5),
                        ("moins sept", "Minus seven", -7),
                        ("plus neuf", "Plus nine", 9)]
        sp["p1"] = dict(chip="Problème 1 · Sur la droite",
                        q_en="Start at −2, go up 5. Where do you land?",
                        q_fr="Part de −2, avance de 5. Où arrives-tu ?",
                        nline=(-2, 5, 3),
                        nline_cap=("de −2 à +3 : 5 pas",
                                   "from −2 to +3: 5 steps"),
                        unite="pas")
        sp["p1"]["rows"] = [("−2 + 5 =", 3), ("−2 + 4 =", 2)]
        assert -2 + 5 == 3 and -2 + 4 == 2
        sp["aide234"] = [
            "Aide · Help : −5 + 3 : avance de 3 vers zéro.",
            "Aide · Help : −2 − 3 : continue vers la gauche.",
            "Aide · Help : 2 − 6 : traverse zéro !",
        ]
        sp["problemes"] = [
            ("Température", "Il fait −3 °C, puis + 5 °C. Bilan ?",
             "−3 °C, then + 5 °C.", "°C", 2),
            ("Ascenseur", "Niveau −2, monte de 5 : niveau ?",
             "Floor −2, up 5 floors.", "niveau", 3),
            ("Dettes", "Tu dois 5 FCFA, puis tu donnes 8 FCFA.",
             "You owe 5 FCFA, then give 8.", "FCFA", 3),
        ]
        assert -3 + 5 == 2 and -2 + 5 == 3 and -5 + 8 == 3
        sp["defi"] = ("−2 + ", "", 3, 5)
        assert -2 + 5 == 3
        sp["h_t1"] = "1 · Compte de −5 à 5 à voix haute."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("−3 + 5", 2), ("−4 + 6", 2), ("−2 − 3", -5),
                    ("3 − 7", -4), ("−5 + 5", 0), ("−1 + 4", 3),
                    ("−6 + 8", 2), ("−5 − 2", -7), ("4 − 9", -5),
                    ("−7 + 7", 0), ("−2 + 9", 7), ("−8 + 3", -5)]
        sp["h_pb"] = [
            ("Température", "−3 °C, puis + 5 °C : bilan ?",
             "−3 °C, then + 5 °C.", "°C", 2),
            ("Ascenseur", "Niveau −2, + 5 : niveau ?",
             "Floor −2, up 5.", "niveau", 3),
            ("Dettes", "5 FCFA de dette, puis + 8 FCFA.",
             "5 FCFA debt, then + 8.", "FCFA", 3),
            ("Température", "−7 °C, puis + 9 °C : bilan ?",
             "−7 °C, then + 9 °C.", "°C", 2),
            ("Ascenseur", "Niveau −4, + 6 : niveau ?",
             "Floor −4, up 6.", "niveau", 2),
            ("Dettes", "9 FCFA de dette, puis + 12 FCFA.",
             "9 FCFA debt, then + 12.", "FCFA", 3),
            ("Deux étapes", "−5 + 8, puis − 4 : bilan ?",
             "−5 + 8, then − 4.", "°C", -1),
            ("Profondeur", "Plongée à −6 m, remonte de 2 m.",
             "Dive −6 m, up 2 m.", "m", -4),
            ("Jeu", "Tu gagnes 7 points, tu perds 10.",
             "Win 7 points, lose 10.", "points", -3),
            ("Température", "−2 °C, puis − 3 °C : bilan ?",
             "−2 °C, then − 3 °C.", "°C", -5),
        ]
        assert -5 + 8 - 4 == -1 and -6 + 2 == -4 and 7 - 10 == -3
        assert -2 - 3 == -5
        sp["f"] = [("Je place un négatif sur la droite.",
                    "I place a negative on the number line."),
                   ("J'additionne des relatifs.",
                    "I add signed numbers."),
                   ("Je soustrais des relatifs.",
                    "I subtract signed numbers."),
                   ("Je trouve un bilan.", "I find a final balance.")]
    elif S == 13:
        sp["tag"] = "Module 5 · Les relatifs"
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")

        sp["titre"] = ("Valeur absolue et opposé",
                       "Absolute value and opposites")
        sp["a_en"] = ("Absolute value = distance to zero, never negative. "
                      "Opposite flips the sign.")
        sp["a_fr"] = ("Valeur absolue = distance à zéro, jamais négative. "
                      "L'opposé change le signe.")
        sp["ligne"] = ("|−3| = 3 : distance à zéro. Opposé de 3 : −3.",
                       "|−3| = 3: distance to zero. Opposite of 3: −3.")
        sp["nl"] = (-5, 5)
        sp["nl_hi"] = [(-3, "|−3| = 3")]
        sp["demo_cap"] = ("la distance à zéro est toujours positive",
                          "distance to zero is never negative")
        sp["b_en"] = "Absolute value or opposite? Write the answer."
        sp["b_fr"] = "Valeur absolue ou opposé ? Écris la réponse."
        sp["b_div"] = [("|−3| =", 3), ("|5| =", 5), ("opp de 4 =", -4),
                       ("|−7| =", 7), ("opp de −2 =", 2), ("|0| =", 0)]
        assert abs(-3) == 3 and abs(5) == 5 and abs(-7) == 7
        assert abs(0) == 0 and -4 == -4 and 2 == -(-2)
        sp["mental"] = ["−4 + 9", "−3 + 8", "−6 + 15", "0 − 7",
                        "−12 + 5", "−9 + 9"]
        sp["ans_c"] = [5, 5, 9, -7, -7, 0]
        sp["astuce"] = "|x| ≥ 0"
        sp["dictee"] = [("moins neuf", "Minus nine", -9),
                        ("plus quatre", "Plus four", 4),
                        ("moins un", "Minus one", -1),
                        ("plus six", "Plus six", 6)]
        sp["p1"] = dict(chip="Problème 1 · Sur la droite",
                        q_en="Start at −4, go up 7. Where do you land?",
                        q_fr="Part de −4, avance de 7. Où arrives-tu ?",
                        nline=(-4, 7, 3),
                        nline_cap=("de −4 à +3 : 7 pas",
                                   "from −4 to +3: 7 steps"),
                        unite="pas")
        sp["p1"]["rows"] = [("−4 + 7 =", 3), ("−4 + 3 =", -1)]
        assert -4 + 7 == 3 and -4 + 3 == -1
        sp["aide234"] = [
            "Aide · Help : |−5| = 5 : 5 pas jusqu'à zéro.",
            "Aide · Help : opposé de 6 : −6.",
            "Aide · Help : −4 + 7 : avance de 7.",
        ]
        sp["problemes"] = [
            ("Valeur absolue", "|−5| : distance à zéro ?",
             "|−5|: distance to zero.", "unités", 5),
            ("Opposé", "Opposé de −6 ?",
             "Opposite of −6.", "", 6),
            ("Température", "|−8| °C : écart au zéro ?",
             "|−8| °C: gap to zero.", "°C", 8),
        ]
        assert abs(-5) == 5 and -(-6) == 6 and abs(-8) == 8
        sp["defi"] = ("|−6| + ", "", 9, 3)
        assert abs(-6) + 3 == 9
        sp["h_t1"] = "1 · Récite les opposés de 1 à 10."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("−4 + 9", 5), ("−3 + 8", 5), ("−6 + 15", 9),
                    ("0 − 7", -7), ("−12 + 5", -7), ("−9 + 9", 0),
                    ("−5 + 12", 7), ("−8 − 2", -10), ("6 − 14", -8),
                    ("−1 + 1", 0), ("−20 + 25", 5), ("−15 + 6", -9)]
        sp["h_pb"] = [
            ("Valeur absolue", "|−5| : distance à zéro ?",
             "|−5|: distance to zero.", "unités", 5),
            ("Opposé", "Opposé de −6 ?",
             "Opposite of −6.", "", 6),
            ("Température", "|−8| °C : écart au zéro ?",
             "|−8| °C: gap to zero.", "°C", 8),
            ("Valeur absolue", "|12| : distance à zéro ?",
             "|12|: distance to zero.", "unités", 12),
            ("Opposé", "Opposé de −9 ?",
             "Opposite of −9.", "", 9),
            ("Température", "−4 °C, puis + 11 °C : bilan ?",
             "−4 °C, then + 11 °C.", "°C", 7),
            ("Ascenseur", "Niveau −3, + 10 : niveau ?",
             "Floor −3, up 10.", "niveau", 7),
            ("Jeu", "Tu perds 5 points, puis gagnes 12.",
             "Lose 5 points, win 12.", "points", 7),
            ("Profondeur", "Plongée à −8 m, remonte de 3 m.",
             "Dive −8 m, up 3 m.", "m", -5),
            ("Dettes", "12 FCFA de dette, puis + 20 FCFA.",
             "12 FCFA debt, then + 20.", "FCFA", 8),
        ]
        assert abs(12) == 12 and -(-9) == 9 and -4 + 11 == 7
        assert -3 + 10 == 7 and -5 + 12 == 7 and -8 + 3 == -5
        assert -12 + 20 == 8
        sp["f"] = [("Je calcule une valeur absolue.",
                    "I compute an absolute value."),
                   ("Je trouve l'opposé d'un nombre.",
                    "I find the opposite of a number."),
                   ("Je sais que |x| n'est jamais négatif.",
                    "I know |x| is never negative."),
                   ("Je résous des bilans relatifs.",
                    "I solve signed-balance problems.")]
    elif S == 14:
        sp["tag"] = "Module 5 · Les relatifs"
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")

        sp["titre"] = ("Le point — les relatifs",
                       "Review — signed numbers")
        sp["a_en"] = ("Check-up: place, add, subtract, absolute value, "
                      "opposites.")
        sp["a_fr"] = ("Bilan : placer, additionner, soustraire, valeur "
                      "absolue, opposés.")
        sp["ligne"] = ("Tout se lit depuis zéro, sur la droite numérique.",
                       "Everything reads from zero, on the number line.")
        sp["nl"] = (-5, 5)
        sp["nl_hi"] = [(-5, "négatif"), (4, "positif")]
        sp["demo_cap"] = ("tout se lit depuis zéro",
                          "everything reads from zero")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("−3 + 5 =", 2), ("|−8| =", 8),
                       ("opp de 5 =", -5), ("−7 + 12 =", 5),
                       ("−4 − 6 =", -10), ("6 − 9 =", -3)]
        assert -3 + 5 == 2 and -6 - 3 == -9 and -5 == -5
        assert -7 + 12 == 5 and -4 - 6 == -10 and 6 - 9 == -3
        sp["mental"] = ["−2 + 7", "−9 + 4", "−1 − 6", "5 − 12",
                        "−8 + 8", "−3 + 10"]
        sp["ans_c"] = [5, -5, -7, -7, 0, 7]
        sp["astuce"] = "gauche = négatif"
        sp["dictee"] = [("moins six", "Minus six", -6),
                        ("plus deux", "Plus two", 2),
                        ("moins huit", "Minus eight", -8),
                        ("plus sept", "Plus seven", 7)]
        sp["p1"] = dict(chip="Problème 1 · Sur la droite",
                        q_en="Start at −3, go up 9. Where do you land?",
                        q_fr="Part de −3, avance de 9. Où arrives-tu ?",
                        nline=(-3, 9, 6),
                        nline_cap=("de −3 à +6 : 9 pas",
                                   "from −3 to +6: 9 steps"),
                        unite="pas")
        sp["p1"]["rows"] = [("−3 + 9 =", 6), ("−3 + 5 =", 2)]
        assert -3 + 9 == 6 and -3 + 5 == 2
        sp["aide234"] = [
            "Aide · Help : −7 + 12 : avance vers la droite.",
            "Aide · Help : −4 − 6 : continue vers la gauche.",
            "Aide · Help : |−9| = 9.",
        ]
        sp["problemes"] = [
            ("Température", "−6 °C, puis + 10 °C : bilan ?",
             "−6 °C, then + 10 °C.", "°C", 4),
            ("Opposé", "Opposé de −9 ?",
             "Opposite of −9.", "", 9),
            ("Deux étapes", "−5 + 12, puis − 3 ?",
             "−5 + 12, then − 3.", "°C", 4),
        ]
        assert -6 + 10 == 4 and -(-9) == 9 and -5 + 12 - 3 == 4
        sp["defi"] = ("", "+ 4", 2, -2)
        assert -2 + 4 == 2
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("−2 + 7", 5), ("−9 + 4", -5), ("−1 − 6", -7),
                    ("5 − 12", -7), ("−8 + 8", 0), ("−3 + 10", 7),
                    ("−6 + 13", 7), ("−7 − 4", -11), ("9 − 15", -6),
                    ("−14 + 20", 6), ("−10 + 3", -7), ("−5 − 5", -10)]
        sp["h_pb"] = [
            ("Température", "−6 °C, puis + 10 °C : bilan ?",
             "−6 °C, then + 10 °C.", "°C", 4),
            ("Opposé", "Opposé de −9 ?",
             "Opposite of −9.", "", 9),
            ("Deux étapes", "−5 + 12, puis − 3 ?",
             "−5 + 12, then − 3.", "°C", 4),
            ("Valeur absolue", "|−11| : distance à zéro ?",
             "|−11|: distance to zero.", "unités", 11),
            ("Ascenseur", "Niveau −5, + 9 : niveau ?",
             "Floor −5, up 9.", "niveau", 4),
            ("Jeu", "Tu perds 8 points, puis gagnes 15.",
             "Lose 8, then win 15.", "points", 7),
            ("Température", "−9 °C, puis + 4 °C : bilan ?",
             "−9 °C, then + 4 °C.", "°C", -5),
            ("Profondeur", "Plongée à −10 m, remonte de 4 m.",
             "Dive −10 m, up 4 m.", "m", -6),
            ("Dettes", "15 FCFA de dette, puis + 25 FCFA.",
             "15 FCFA debt, then + 25.", "FCFA", 10),
            ("Deux étapes", "−8 + 6, puis − 2 : bilan ?",
             "−8 + 6, then − 2.", "°C", -4),
        ]
        assert abs(-11) == 11 and -5 + 9 == 4 and -8 + 15 == 7
        assert -9 + 4 == -5 and -10 + 4 == -6 and -15 + 25 == 10
        assert -8 + 6 - 2 == -4
        sp["f"] = None
        sp["f_tag"] = "Relatifs · Signed numbers · 1 pt each"
        sp["eval"] = [("−3 + 5", 2), ("−6 − 3", -9), ("−7 + 12", 5),
                      ("−4 − 6", -10), ("6 − 9", -3), ("−12 + 5", -7),
                      ("−9 + 4", -5), ("−2 − 3", -5)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if "×" in lbl:
            a, b = [fval(t) for t in lbl.split("×")]
            assert round(a * b, 6) == round(v, 6), lbl
        elif "÷" in lbl:
            a, b = [fval(t) for t in lbl.split("÷")]
            assert round(a / b, 6) == round(v, 6), lbl
        elif "+" in lbl:
            assert round(sum(fval(t) for t in lbl.split("+")), 6) == \
                round(v, 6), lbl
        elif "−" in lbl:
            parts = lbl.split("−")
            neg0 = parts[0].strip() == ""
            vals = [fval(t) for t in parts if t.strip()]
            if neg0:
                vals[0] = -vals[0]
            a, b = vals[0], vals[1]
            assert round(a - b, 6) == round(v, 6), lbl
        else:
            assert False, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "×" in m:
            a, b = [fval(t) for t in m.split("×")]
            assert round(a * b, 6) == round(v, 6), m
        elif "÷" in m:
            a, b = [fval(t) for t in m.split("÷")]
            assert round(a / b, 6) == round(v, 6), m
        elif "+" in m:
            assert round(sum(fval(t) for t in m.split("+")), 6) == \
                round(v, 6), m
        elif "−" in m:
            parts = m.split("−")
            neg0 = parts[0].strip() == ""
            vals = [fval(t) for t in parts if t.strip()]
            if neg0:
                vals[0] = -vals[0]
            a, b = vals[0], vals[1]
            assert round(a - b, 6) == round(v, 6), m
        else:
            assert False, m
    for lbl, v in sp.get("eval", []):
        if "×" in lbl:
            a, b = [fval(t) for t in lbl.split("×")]
            assert round(a * b, 6) == round(v, 6), lbl
        elif "÷" in lbl:
            a, b = [fval(t) for t in lbl.split("÷")]
            assert round(a / b, 6) == round(v, 6), lbl
        elif "+" in lbl:
            assert round(sum(fval(t) for t in lbl.split("+")), 6) == \
                round(v, 6), lbl
        elif "−" in lbl:
            parts = lbl.split("−")
            neg0 = parts[0].strip() == ""
            vals = [fval(t) for t in parts if t.strip()]
            if neg0:
                vals[0] = -vals[0]
            a, b = vals[0], vals[1]
            assert round(a - b, 6) == round(v, 6), lbl
        else:
            assert False, lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0
    return sp


SEANCES = {S: make_spec(S) for S in (9, 10, 11, 12, 13, 14)}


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
def _numline(c, x0, x1, yc, lo, hi, hi_list):
    """Droite numérique lo..hi avec pastilles ACC et légendes."""
    xs, xe = x0 + 8 * mm, x1 - 8 * mm
    line(c, xs, yc, xe, yc, INK_SOFT, 1.2)
    line(c, xe - 3.2 * mm, yc + 1.4 * mm, xe, yc, INK_SOFT, 1.2)
    line(c, xe - 3.2 * mm, yc - 1.4 * mm, xe, yc, INK_SOFT, 1.2)
    for v in range(lo, hi + 1):
        x = xs + (v - lo) / (hi - lo) * (xe - xs)
        line(c, x, yc - 1.6 * mm, x, yc + 1.6 * mm, INK_SOFT, 1.0)
        bold = (v == 0) or any(v == hv for hv, _c in hi_list)
        text(c, x, yc - 5.6 * mm, fmt(v),
             "Nunito-Bold" if bold else "Nunito", 8.2,
             INK if bold else MUTED, align="c")
    for hv, cap in hi_list:
        x = xs + (hv - lo) / (hi - lo) * (xe - xs)
        circle(c, x, yc, 1.7 * mm, fill=ACC)
        text(c, x, yc + 2.8 * mm, cap, "Nunito-Bold", 9, OAK_DARK,
             align="c")


def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    y = consigne(c, x0, y, sp["a_en"], sp["a_fr"], largeur, taille=11.5)
    y -= 1.0 * mm
    if S in (9, 10, 11):
        cx = x0
        for s_ in sp["a_chips"]:
            w = tw(s_, "Nunito-ExtraBold", 13) + 6 * mm
            rrect(c, cx, y - 9.0 * mm, w, 9.0 * mm, 2, fill=ACC_P)
            text(c, cx + w / 2, y - 6.3 * mm, s_, "Nunito-ExtraBold", 13,
                 INK, align="c")
            cx += w + 3 * mm
        assert cx - 3 * mm <= x1 - 4 * mm, f"chips A S{S}"
        y -= 12.6 * mm
        text(c, x0 + largeur / 2, y - 4.6 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10.5, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - 8.6 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y -= 11.0 * mm
    else:
        assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap A"
        _numline(c, x0, x1, y - 7.0 * mm, sp["nl"][0], sp["nl"][1],
                 sp["nl_hi"])
        y -= 13.0 * mm
        text(c, x0 + largeur / 2, y - 4.6 * mm, sp["demo_cap"][0],
             "Nunito-Bold", 10, OAK_DARK, align="c")
        text(c, x0 + largeur / 2, y - 8.4 * mm, sp["demo_cap"][1],
             "Nunito", 8.8, MUTED, align="c")
        y -= 10.8 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y, sp["b_en"], sp["b_fr"], largeur, taille=11)
    y -= 1.4 * mm
    col3 = largeur / 3
    n = len(sp["b_div"])
    for i, (lead, q) in enumerate(sp["b_div"]):
        cx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
              fill=ACC_P)
        text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11, INK)
        bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11) + 1.5 * mm
        assert bx + 14 * mm <= cx + col3 - 6 * mm, f"b_div {i}"
        boite_reponse(c, bx, yy - 1.9 * mm, 13 * mm, 6.6 * mm, fill=BLANC)
        if corrige:
            rep(c, bx + 6.5 * mm, yy + 0.6 * mm, fmt(q), 9.5)
    _nr = (n + 2) // 3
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
                   "Listen — write the number", ACC)
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 "Listen carefully, then write the number in the box.",
                 "Écoute bien, puis écris le nombre dans la case.",
                 largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    card_h = 12.8 * mm
    y_card = y - card_h
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        rrect(c, cx + 4 * mm, y_card, col_w - 8 * mm, card_h, 2,
              fill=ACC_P)
        assert tw(f"« {fr_d} »", "Nunito-Bold", 10) < col_w - 2 * mm, \
            f"dictée trop large : {fr_d}"
        text(c, cx + col_w / 2, y_card - 3.4 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        assert tw(en_d, "Nunito", 8.5) < col_w - 2 * mm, \
            f"dictée EN trop large : {en_d}"
        text(c, cx + col_w / 2, y_card - 6.4 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_card - 16.6 * mm,
                              14 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_card - 13.6 * mm, fmt(val), 10.5)
    return y_card - 17.4 * mm

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 sp.get("e_en",
                 "Show each problem on the abacus, then write the answer."),
                 sp.get("e_fr",
                 "Montre chaque problème au boulier, puis écris la réponse."),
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
    if "nline" in p1:
        s0, dl, s1 = p1["nline"]
        lo, hi = min(s0, s1) - 1, max(s0, s1) + 1
        xs, xe = x0 + 8 * mm, x1 - 8 * mm
        yl = y - 7.0 * mm
        line(c, xs, yl, xe, yl, INK_SOFT, 1.2)
        line(c, xe - 3.2 * mm, yl + 1.4 * mm, xe, yl, INK_SOFT, 1.2)
        line(c, xe - 3.2 * mm, yl - 1.4 * mm, xe, yl, INK_SOFT, 1.2)
        for v in range(lo, hi + 1):
            x = xs + (v - lo) / (hi - lo) * (xe - xs)
            line(c, x, yl - 1.5 * mm, x, yl + 1.5 * mm, INK_SOFT, 1.0)
            text(c, x, yl - 5.2 * mm, fmt(v), "Nunito", 8, MUTED,
                 align="c")
        xa = xs + (s0 - lo) / (hi - lo) * (xe - xs)
        xb = xs + (s1 - lo) / (hi - lo) * (xe - xs)
        circle(c, xa, yl, 1.6 * mm, fill=INK)
        circle(c, xb, yl, 1.6 * mm, fill=ACC)
        line(c, xa, yl + 2.8 * mm, xb - 2.6 * mm, yl + 2.8 * mm, ACC, 1.4)
        line(c, xb - 3.0 * mm, yl + 3.8 * mm, xb - 1.4 * mm,
             yl + 2.8 * mm, ACC, 1.2)
        line(c, xb - 3.0 * mm, yl + 1.8 * mm, xb - 1.4 * mm,
             yl + 2.8 * mm, ACC, 1.2)
        text(c, (xa + xb) / 2, yl - 9.4 * mm, p1["nline_cap"][0],
             "Nunito-Bold", 9, OAK_DARK, align="c")
        text(c, (xa + xb) / 2, yl - 12.8 * mm, p1["nline_cap"][1],
             "Nunito", 8.6, MUTED, align="c")
        y = yl - 22.0 * mm
        rows = p1["rows"]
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
                            .replace("\u2212", "-").replace(",", ".")
                            .replace("=", "")
                            .replace(" ", "").strip()) == _v, _lbl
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
        bw = (12 if isinstance(val, float) or val >= 100000 else 7) * mm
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
        path = os.path.join(OUT, f"6e_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · 6e · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (9, 10, 11, 12, 13, 14):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
