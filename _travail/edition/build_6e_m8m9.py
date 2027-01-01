"""
6e — Modules M8 (S21–23 : écoute décimaux, compléments à 1 et à 10,
calcul oral) et M9 (S24–26 : problèmes décimaux — ×, ÷, monnaie,
mesures). Niveau 8 (G7) — EN : IB MYP 2. Soroban 7 tiges pour les
demos (entiers × 1000 = dixièmes/centièmes), bloc A = démo + cap,
bloc B = cartes de calculs (avec virgule). Évaluations /8 en S23
et S26. Réponses CALCULÉES + asserts transversaux (fval décimaux).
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
    if S == 21:
        sp["tag"] = "Module 8 · J'entends, je pose"
        sp["titre"] = ("Écoute des décimaux", "Listening to decimals")
        sp["tiges"] = 7
        sp["a_en"] = ("J'entends, je pose, le boulier calcule: hear "
                      "3.5, show it on 4 rods, write 3.5.")
        sp["a_fr"] = ("J'entends, je pose, le boulier calcule : "
                      "j'entends 3,5, je montre 3 unités et 5 dixièmes "
                      "mentalement, j'écris 3,5.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("J'entends, je pose, le boulier calcule.",
                       "I hear, I set, the abacus computes.")
        sp["demo"] = 35
        assert 35 == 3 * 10 + 5
        sp["demo_cap"] = ("3,5 : 3 unités, 5 dixièmes (montre 35 = 3,5 × 10)",
                          "3.5: 3 ones, 5 tenths (show 35 = 3.5 × 10)")
        sp["b_en"] = "Complete each calculation."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("3,5 + 2,4 =", 5.9), ("7,8 − 2,5 =", 5.3),
                       ("2,45 + 1,55 =", 4.0), ("6,3 − 0,3 =", 6.0),
                       ("5,5 + 4,5 =", 10.0), ("9,9 − 4,9 =", 5.0)]
        assert round(3.5 + 2.4, 6) == 5.9
        assert round(7.8 - 2.5, 6) == 5.3
        assert round(2.45 + 1.55, 6) == 4.0
        assert round(6.3 - 0.3, 6) == 6.0
        assert round(5.5 + 4.5, 6) == 10.0
        assert round(9.9 - 4.9, 6) == 5.0
        sp["mental"] = ["3,5 × 10", "35 ÷ 10", "2,4 + 2,6",
                        "8,5 − 3,5", "0,45 × 100", "45 ÷ 100"]
        sp["ans_c"] = [35.0, 3.5, 5.0, 5.0, 45.0, 0.45]
        sp["astuce"] = "j'entends, je pose"
        sp["dictee"] = [("trois virgule six", "Three point six", 3.6),
                        ("sept virgule huit", "Seven point eight", 7.8),
                        ("deux virgule neuf", "Two point nine", 2.9),
                        ("zero virgule cinq", "Zero point five", 0.5)]
        sp["p1"] = dict(chip="Problème 1 · Bidons d'eau",
                        q_en="Each can holds 2.5 L. How much in 4? in 2?",
                        q_fr="Chaque bidon contient 2,5 L. Combien dans "
                             "4 ? dans 2 ?",
                        boxes=(2.5, 4, 2, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 2,5 =", 10.0), ("2 × 2,5 =", 5.0)]
        assert round(4 * 2.5, 6) == 10.0 and round(2 * 2.5, 6) == 5.0
        sp["aide234"] = [
            "Aide · Help : 3,5 : 3 unités, 5 dixièmes.",
            "Aide · Help : 4 × 2,5 = 10.",
            "Aide · Help : 5,5 + 4,5 = 10 : compléments !",
        ]
        sp["problemes"] = [
            ("Écoute", "J'entends 5,5 puis 4,5 : total ?",
             "I hear 5.5 then 4.5.", "L", 10.0),
            ("Écoute", "J'entends 9,9 puis je retire 4,9.",
             "I hear 9.9, then take off 4.9.", "L", 5.0),
            ("Deux étapes", "2,5 × 4, puis ÷ 10 ?",
             "2.5 × 4, then ÷ 10.", "L", 1.0),
        ]
        assert round(5.5 + 4.5, 6) == 10.0
        assert round(9.9 - 4.9, 6) == 5.0
        assert round(2.5 * 4 / 10, 6) == 1.0
        sp["defi"] = ("", "× 10", 35.0, 3.5)
        assert round(3.5 * 10, 6) == 35.0
        sp["h_t1"] = "1 · Dicte 5 nombres décimaux à ta famille."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3,5 + 2,4", 5.9), ("7,8 − 2,5", 5.3),
                    ("2,45 + 1,55", 4.0), ("6,3 − 0,3", 6.0),
                    ("5,5 + 4,5", 10.0), ("9,9 − 4,9", 5.0),
                    ("3,5 × 10", 35.0), ("35 ÷ 10", 3.5),
                    ("1,25 + 1,25", 2.5), ("5,5 − 2,5", 3.0),
                    ("0,75 + 0,25", 1.0), ("2,4 × 100", 240.0)]
        sp["h_pb"] = [
            ("Écoute", "J'entends 5,5 puis 4,5 : total ?",
             "I hear 5.5 then 4.5.", "L", 10.0),
            ("Écoute", "J'entends 9,9 puis je retire 4,9.",
             "I hear 9.9, then take off 4.9.", "L", 5.0),
            ("Deux étapes", "2,5 × 4, puis ÷ 10 ?",
             "2.5 × 4, then ÷ 10.", "L", 1.0),
            ("Écoute", "J'entends 1,25 trois fois : total ?",
             "I hear 1.25 three times.", "L", 3.75),
            ("Écoute", "J'entends 10 puis je retire 0,25.",
             "I hear 10, take off 0.25.", "L", 9.75),
            ("Deux étapes", "0,5 + 0,5, puis × 10 ?",
             "0.5 + 0.5, then × 10.", "", 10.0),
            ("Écoute", "J'entends 7,5 et 2,5 : différence ?",
             "I hear 7.5 and 2.5: difference?", "L", 5.0),
            ("Écoute", "J'entends 0,45 et 0,55 : total ?",
             "I hear 0.45 and 0.55.", "L", 1.0),
            ("Deux étapes", "3,5 × 2, puis − 1 ?",
             "3.5 × 2, then − 1.", "L", 6.0),
            ("Écoute", "J'entends 2,45 et 1,55 : total ?",
             "I hear 2.45 and 1.55.", "L", 4.0),
        ]
        assert round(1.25 * 3, 6) == 3.75
        assert round(10 - 0.25, 6) == 9.75
        assert round(0.5 + 0.5, 6) * 10 == 10.0
        assert round(7.5 - 2.5, 6) == 5.0
        assert round(0.45 + 0.55, 6) == 1.0
        assert round(3.5 * 2 - 1, 6) == 6.0
        assert round(2.45 + 1.55, 6) == 4.0
        sp["f"] = [("J'entends un décimal, je l'écris.",
                    "I hear a decimal, I write it."),
                   ("Je pose le calcul au boulier.",
                    "I set the sum on the abacus."),
                   ("Je vérifie avec la virgule.",
                    "I check with the decimal point."),
                   ("Je calcule vite, je calcule bien.",
                    "I compute fast and well.")]
    elif S == 22:
        sp["tag"] = "Module 8 · J'entends, je pose"
        sp["titre"] = ("Calcul oral : les compléments",
                       "Mental maths: complements")
        sp["tiges"] = 7
        sp["a_en"] = ("Complements to 1 and to 10: 0,35 + 0,65 = 1; "
                      "7,5 + 2,5 = 10. Hear, set, answer.")
        sp["a_fr"] = ("Compléments à 1 et à 10 : 0,35 + 0,65 = 1 ; "
                      "7,5 + 2,5 = 10. J'entends, je pose, je réponds.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("0,35 + 0,65 = 1 : complément à 1.",
                       "0.35 + 0.65 = 1: complement to 1.")
        sp["demo"] = 465
        assert 465 == 4 * 100 + 6 * 10 + 5
        sp["demo_cap"] = ("0,35 + 0,65 = 1 : montre 35 + 65 = 100",
                          "0.35 + 0.65 = 1: show 35 + 65 = 100")
        sp["b_en"] = "Find the complement."
        sp["b_fr"] = "Trouve le complément."
        sp["b_div"] = [("1 − 0,35 =", 0.65), ("1 − 0,65 =", 0.35),
                       ("10 − 7,5 =", 2.5), ("1 − 0,45 =", 0.55),
                       ("10 − 4,25 =", 5.75), ("1 − 0,08 =", 0.92)]
        assert round(1 - 0.35, 6) == 0.65
        assert round(1 - 0.65, 6) == 0.35
        assert round(10 - 7.5, 6) == 2.5
        assert round(1 - 0.45, 6) == 0.55
        assert round(10 - 4.25, 6) == 5.75
        assert round(1 - 0.08, 6) == 0.92
        sp["mental"] = ["0,5 + 0,5", "1 − 0,25", "7,5 + 2,5",
                        "10 − 3,5", "0,35 + 0,65", "10 − 9,5"]
        sp["ans_c"] = [1.0, 0.75, 10.0, 6.5, 1.0, 0.5]
        sp["astuce"] = "compléments à 1 et 10"
        sp["dictee"] = [("zero virgule deux", "Zero point two", 0.2),
                        ("un virgule sept", "One point seven", 1.7),
                        ("zero virgule huit", "Zero point eight", 0.8),
                        ("quatre virgule un", "Four point one", 4.1)]
        sp["p1"] = dict(chip="Problème 1 · Bouteilles de jus",
                        q_en="Each bottle holds 0.5 L. How much in 6? "
                             "in 10?",
                        q_fr="Chaque bouteille contient 0,5 L. Combien "
                             "dans 6 ? dans 10 ?",
                        boxes=(0.5, 6, 10, ""), unite="L")
        sp["p1"]["rows"] = [("6 × 0,5 =", 3.0), ("10 × 0,5 =", 5.0)]
        assert round(6 * 0.5, 6) == 3.0 and round(10 * 0.5, 6) == 5.0
        sp["aide234"] = [
            "Aide · Help : 0,35 + 0,65 = 1.",
            "Aide · Help : 10 − 4,25 = 5,75.",
            "Aide · Help : 10 × 0,5 = 5.",
        ]
        sp["problemes"] = [
            ("Complément", "1 − 0,25 : reste ?",
             "1 minus 0.25.", "L", 0.75),
            ("Complément", "10 − 6,5 : reste ?",
             "10 minus 6.5.", "L", 3.5),
            ("Deux étapes", "0,45 + 0,55, puis × 10 ?",
             "0.45 + 0.55, then × 10.", "", 10.0),
        ]
        assert round(1 - 0.25, 6) == 0.75
        assert round(10 - 6.5, 6) == 3.5
        assert round((0.45 + 0.55) * 10, 6) == 10.0
        sp["defi"] = ("", "+ 0,65", 1.0, 0.35)
        assert round(0.35 + 0.65, 6) == 1.0
        sp["h_t1"] = "1 · Récite les compléments à 1 et à 10."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,5 + 0,5", 1.0), ("1 − 0,25", 0.75),
                    ("7,5 + 2,5", 10.0), ("10 − 3,5", 6.5),
                    ("0,35 + 0,65", 1.0), ("10 − 9,5", 0.5),
                    ("1 − 0,45", 0.55), ("10 − 4,25", 5.75),
                    ("1 − 0,08", 0.92), ("4,75 + 5,25", 10.0),
                    ("0,15 + 0,85", 1.0), ("10 − 2,75", 7.25)]
        sp["h_pb"] = [
            ("Complément", "1 − 0,25 : reste ?",
             "1 minus 0.25.", "L", 0.75),
            ("Complément", "10 − 6,5 : reste ?",
             "10 minus 6.5.", "L", 3.5),
            ("Deux étapes", "0,45 + 0,55, puis × 10 ?",
             "0.45 + 0.55, then × 10.", "", 10.0),
            ("Complément", "1 − 0,75 : reste ?",
             "1 minus 0.75.", "L", 0.25),
            ("Complément", "10 − 1,25 : reste ?",
             "10 minus 1.25.", "L", 8.75),
            ("Deux étapes", "7,5 + 2,5, puis − 4 ?",
             "7.5 + 2.5, then − 4.", "", 6.0),
            ("Complément", "1 − 0,55 : reste ?",
             "1 minus 0.55.", "L", 0.45),
            ("Complément", "10 − 5,5 : reste ?",
             "10 minus 5.5.", "L", 4.5),
            ("Deux étapes", "0,25 × 4, puis + 2 ?",
             "0.25 × 4, then + 2.", "", 3.0),
            ("Complément", "6,75 + 3,25 : total ?",
             "6.75 plus 3.25.", "", 10.0),
        ]
        assert round(1 - 0.75, 6) == 0.25
        assert round(10 - 1.25, 6) == 8.75
        assert round(7.5 + 2.5 - 4, 6) == 6.0
        assert round(1 - 0.55, 6) == 0.45
        assert round(10 - 5.5, 6) == 4.5
        assert round(0.25 * 4 + 2, 6) == 3.0
        assert round(6.75 + 3.25, 6) == 10.0
        sp["f"] = [("Je trouve les compléments à 1.",
                    "I find complements to 1."),
                   ("Je trouve les compléments à 10.",
                    "I find complements to 10."),
                   ("Je réponds sans poser.", "I answer without writing."),
                   ("Je vérifie avec l'addition.",
                    "I check with addition.")]
    elif S == 23:
        sp["tag"] = "Module 8 · J'entends, je pose"
        sp["titre"] = ("Le point — écoute et calcul oral",
                       "Review — listening and mental maths")
        sp["tiges"] = 7
        sp["a_en"] = ("Check-up: hear, set on the abacus, compute in "
                      "your head.")
        sp["a_fr"] = ("Bilan : j'entends, je pose au boulier, je "
                      "calcule dans ma tête.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("J'entends, je pose, le boulier calcule.",
                       "I hear, I set, the abacus computes.")
        sp["demo"] = 125
        assert 125 == 100 + 2 * 10 + 5
        sp["demo_cap"] = ("1,25 : 1 unité, 2 dixièmes, 5 centièmes",
                          "1.25: 1 one, 2 tenths, 5 hundredths")
        sp["b_en"] = "Complete each calculation."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("0,5 + 0,45 =", 0.95), ("10 − 4,25 =", 5.75),
                       ("2,45 + 1,55 =", 4.0), ("1 − 0,35 =", 0.65),
                       ("6,75 + 3,25 =", 10.0), ("10 − 9,5 =", 0.5)]
        assert round(0.5 + 0.45, 6) == 0.95
        assert round(10 - 4.25, 6) == 5.75
        assert round(2.45 + 1.55, 6) == 4.0
        assert round(1 - 0.35, 6) == 0.65
        assert round(6.75 + 3.25, 6) == 10.0
        assert round(10 - 9.5, 6) == 0.5
        sp["mental"] = ["0,5 + 0,5", "1 − 0,45", "5,5 + 4,5",
                        "10 − 2,5", "0,25 + 0,75", "10 − 7,75"]
        sp["ans_c"] = [1.0, 0.55, 10.0, 7.5, 1.0, 2.25]
        sp["astuce"] = "compléments à 1 et 10"
        sp["dictee"] = [("un virgule deux", "One point two", 1.2),
                        ("zero virgule neuf", "Zero point nine", 0.9),
                        ("trois virgule six", "Three point six", 3.6),
                        ("neuf virgule un", "Nine point one", 9.1)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass holds 0.25 L. How much in 4? "
                             "in 6?",
                        q_fr="Chaque verre contient 0,25 L. Combien dans "
                             "4 ? dans 6 ?",
                        boxes=(0.25, 4, 6, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 0,25 =", 1.0), ("6 × 0,25 =", 1.5)]
        assert round(4 * 0.25, 6) == 1.0 and round(6 * 0.25, 6) == 1.5
        sp["aide234"] = [
            "Aide · Help : 1,25 : 1 unité, 25 centièmes.",
            "Aide · Help : 6,75 + 3,25 = 10.",
            "Aide · Help : 6 × 0,25 = 1,5.",
        ]
        sp["problemes"] = [
            ("Écoute", "J'entends 0,5 puis 0,45 : total ?",
             "I hear 0.5 then 0.45.", "L", 0.95),
            ("Complément", "J'entends 10, je retire 7,75.",
             "I hear 10, take off 7.75.", "L", 2.25),
            ("Deux étapes", "2,45 + 1,55, puis × 10 ?",
             "2.45 + 1.55, then × 10.", "", 40.0),
        ]
        assert round(0.5 + 0.45, 6) == 0.95
        assert round(10 - 7.75, 6) == 2.25
        assert round((2.45 + 1.55) * 10, 6) == 40.0
        sp["defi"] = ("", "÷ 10", 1.0, 10.0)
        assert round(10 / 10, 6) == 1.0
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,5 + 0,45", 0.95), ("10 − 4,25", 5.75),
                    ("2,45 + 1,55", 4.0), ("1 − 0,35", 0.65),
                    ("6,75 + 3,25", 10.0), ("10 − 9,5", 0.5),
                    ("0,25 + 0,75", 1.0), ("1 − 0,55", 0.45),
                    ("5,5 + 4,5", 10.0), ("10 − 0,25", 9.75),
                    ("0,45 + 0,45", 0.9), ("1 − 0,9", 0.1)]
        sp["h_pb"] = [
            ("Écoute", "J'entends 0,5 puis 0,45 : total ?",
             "I hear 0.5 then 0.45.", "L", 0.95),
            ("Complément", "J'entends 10, je retire 7,75.",
             "I hear 10, take off 7.75.", "L", 2.25),
            ("Deux étapes", "2,45 + 1,55, puis × 10 ?",
             "2.45 + 1.55, then × 10.", "", 40.0),
            ("Écoute", "J'entends 3,5 et 4,5 : total ?",
             "I hear 3.5 and 4.5.", "L", 8.0),
            ("Écoute", "J'entends 9,9, je retire 2,9.",
             "I hear 9.9, take off 2.9.", "L", 7.0),
            ("Deux étapes", "0,25 × 6, puis − 0,5 ?",
             "0.25 × 6, then − 0.5.", "L", 1.0),
            ("Écoute", "J'entends 1,25 et 1,25 : total ?",
             "I hear 1.25 twice.", "L", 2.5),
            ("Complément", "10 − 2,45 : reste ?",
             "10 minus 2.45.", "L", 7.55),
            ("Deux étapes", "5,5 + 4,5, puis ÷ 10 ?",
             "5.5 + 4.5, then ÷ 10.", "", 1.0),
            ("Écoute", "J'entends 0,75 trois fois : total ?",
             "I hear 0.75 three times.", "L", 2.25),
        ]
        assert round(3.5 + 4.5, 6) == 8.0
        assert round(9.9 - 2.9, 6) == 7.0
        assert round(0.25 * 6 - 0.5, 6) == 1.0
        assert round(1.25 * 2, 6) == 2.5
        assert round(10 - 2.45, 6) == 7.55
        assert round(10 / 10, 6) == 1.0
        assert round(0.75 * 3, 6) == 2.25
        sp["f"] = None
        sp["f_tag"] = "Écoute · Listening · 1 pt each"
        sp["eval"] = [("0,5 + 0,45", 0.95), ("1 − 0,35", 0.65),
                      ("10 − 4,25", 5.75), ("6,75 + 3,25", 10.0),
                      ("2,45 + 1,55", 4.0), ("10 − 9,5", 0.5),
                      ("0,25 + 0,75", 1.0), ("1 − 0,55", 0.45)]
    elif S == 24:
        sp["tag"] = "Module 9 · Problèmes décimaux"
        sp["titre"] = ("Problèmes : × et ÷ décimaux",
                       "Problems: decimal × and ÷")
        sp["tiges"] = 7
        sp["a_en"] = ("Word problems with decimals: hear, sketch, "
                      "compute. × and ÷ multi-digit too.")
        sp["a_fr"] = ("Des problèmes avec des décimaux : j'entends, je "
                      "dessine, je calcule. × et ÷ multi-chiffres aussi.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Je dessine, je calcule, je vérifie.",
                       "I sketch, I compute, I check.")
        sp["demo"] = 235
        assert 235 == 2 * 100 + 3 * 10 + 5
        sp["demo_cap"] = ("2,35 × 3 : montre 235 × 3 = 705, puis 7,05",
                          "2.35 × 3: show 235 × 3 = 705, then 7.05")
        sp["b_en"] = "Compute. Mind the comma!"
        sp["b_fr"] = "Calcule. Attention à la virgule !"
        sp["b_div"] = [("2,35 × 3 =", 7.05), ("1,45 × 2 =", 2.9),
                       ("4,5 × 6 =", 27.0), ("25,5 ÷ 5 =", 5.1),
                       ("12,6 ÷ 3 =", 4.2), ("0,8 × 40 =", 32.0)]
        assert round(2.35 * 3, 6) == 7.05
        assert round(1.45 * 2, 6) == 2.9
        assert round(4.5 * 6, 6) == 27.0
        assert round(25.5 / 5, 6) == 5.1
        assert round(12.6 / 3, 6) == 4.2
        assert round(0.8 * 40, 6) == 32.0
        sp["mental"] = ["2,5 × 4", "0,5 × 6", "1,5 × 4",
                        "0,25 × 4", "2,2 × 3", "1,1 × 3"]
        sp["ans_c"] = [10.0, 3.0, 6.0, 1.0, 6.6, 3.3]
        sp["astuce"] = "entiers d'abord, virgule ensuite"
        sp["dictee"] = [("cinq virgule un", "Five point one", 5.1),
                        ("vingt-sept", "Twenty-seven", 27.0),
                        ("trente-deux", "Thirty-two", 32.0),
                        ("six virgule neuf", "Six point nine", 6.9)]
        sp["p1"] = dict(chip="Problème 1 · Cartes de vœux",
                        q_en="Each card costs 1.45. How much for 3? "
                             "for 6?",
                        q_fr="Chaque carte coûte 1,45. Combien pour 3 ? "
                             "pour 6 ?",
                        boxes=(1.45, 3, 6, ""), unite="FCFA")
        sp["p1"]["rows"] = [("3 × 1,45 =", 4.35), ("6 × 1,45 =", 8.7)]
        assert round(3 * 1.45, 6) == 4.35
        assert round(6 * 1.45, 6) == 8.7
        sp["aide234"] = [
            "Aide · Help : 2,35 × 3 : 235 × 3 = 705, puis 7,05.",
            "Aide · Help : 25,5 ÷ 5 : 255 ÷ 5 = 51, puis 5,1.",
            "Aide · Help : 6 × 1,45 : double de 3 × 1,45.",
        ]
        sp["problemes"] = [
            ("Marché", "3 cahiers à 1,25 : total ?",
             "3 notebooks at 1.25.", "FCFA", 3.75),
            ("Partage", "27 mangues en 6 paniers égaux ?",
             "27 mangoes into 6 baskets.", "kg", 4.5),
            ("Deux étapes", "2,35 × 3, puis + 1,45 ?",
             "2.35 × 3, then add 1.45.", "FCFA", 8.5),
        ]
        assert round(3 * 1.25, 6) == 3.75
        assert round(27 / 6, 6) == 4.5
        assert round(2.35 * 3 + 1.45, 6) == 8.5
        sp["defi"] = ("", "× 2", 5.8, 2.9)
        assert round(2.9 * 2, 6) == 5.8
        sp["h_t1"] = "1 · Invente un problème avec 1,25 × 4."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,35 × 3", 7.05), ("1,45 × 2", 2.9),
                    ("4,5 × 6", 27.0), ("25,5 ÷ 5", 5.1),
                    ("12,6 ÷ 3", 4.2), ("0,8 × 40", 32.0),
                    ("2,5 × 4", 10.0), ("0,5 × 6", 3.0),
                    ("1,5 × 4", 6.0), ("0,25 × 4", 1.0),
                    ("3,45 × 2", 6.9), ("15,5 ÷ 5", 3.1)]
        sp["h_pb"] = [
            ("Marché", "3 cahiers à 1,25 : total ?",
             "3 notebooks at 1.25.", "FCFA", 3.75),
            ("Partage", "27 mangues en 6 paniers égaux ?",
             "27 mangoes into 6 baskets.", "kg", 4.5),
            ("Deux étapes", "2,35 × 3, puis + 1,45 ?",
             "2.35 × 3, then add 1.45.", "FCFA", 8.5),
            ("Marché", "5 stylos à 0,85 : total ?",
             "5 pens at 0.85.", "FCFA", 4.25),
            ("Partage", "32,4 kg en 4 sacs : par sac ?",
             "32.4 kg into 4 bags.", "kg", 8.1),
            ("Deux étapes", "1,45 × 6, puis − 2,7 ?",
             "1.45 × 6, then − 2.7.", "FCFA", 6.0),
            ("Marché", "2,25 kg, 3 fois : total ?",
             "2.25 kg, 3 times.", "kg", 6.75),
            ("Partage", "12,6 ÷ 3 : par groupe ?",
             "12.6 into 3 groups.", "kg", 4.2),
            ("Deux étapes", "0,8 × 40, puis ÷ 10 ?",
             "0.8 × 40, then ÷ 10.", "", 3.2),
            ("Marché", "1,15, 4 fois : total ?",
             "1.15, 4 times.", "FCFA", 4.6),
        ]
        assert round(5 * 0.85, 6) == 4.25
        assert round(32.4 / 4, 6) == 8.1
        assert round(1.45 * 6 - 2.7, 6) == 6.0
        assert round(2.25 * 3, 6) == 6.75
        assert round(12.6 / 3, 6) == 4.2
        assert round(32 / 10, 6) == 3.2
        assert round(1.15 * 4, 6) == 4.6
        sp["f"] = [("Je résous des problèmes décimaux.",
                    "I solve decimal word problems."),
                   ("Je multiplie des décimaux.",
                    "I multiply decimals."),
                   ("Je divise des décimaux.", "I divide decimals."),
                   ("Je vérifie mon calcul.", "I check my work.")]
    elif S == 25:
        sp["tag"] = "Module 9 · Problèmes décimaux"
        sp["titre"] = ("Problèmes : monnaie et mesures",
                       "Problems: money and measures")
        sp["tiges"] = 7
        sp["a_en"] = ("Money and measures with decimals: read, sketch, "
                      "compute, check.")
        sp["a_fr"] = ("Monnaie et mesures avec des décimaux : je lis, "
                      "je dessine, je calcule, je vérifie.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("FCFA et litres : même virgule !",
                       "FCFA and litres: same decimal point!")
        sp["demo"] = 875
        assert 875 == 8 * 100 + 7 * 10 + 5
        sp["demo_cap"] = ("8,75 : 8 unités et 75 centièmes (montre 875)",
                          "8.75: 8 ones and 75 hundredths (show 875)")
        sp["b_en"] = "Compute. Mind the comma!"
        sp["b_fr"] = "Calcule. Attention à la virgule !"
        sp["b_div"] = [("5,25 + 3,75 =", 9.0), ("10 − 6,45 =", 3.55),
                       ("2,75 × 4 =", 11.0), ("22,5 ÷ 5 =", 4.5),
                       ("1,15 + 2,85 =", 4.0), ("8,75 − 5,25 =", 3.5)]
        assert round(5.25 + 3.75, 6) == 9.0
        assert round(10 - 6.45, 6) == 3.55
        assert round(2.75 * 4, 6) == 11.0
        assert round(22.5 / 5, 6) == 4.5
        assert round(1.15 + 2.85, 6) == 4.0
        assert round(8.75 - 5.25, 6) == 3.5
        sp["mental"] = ["0,5 × 8", "2,4 + 2,6", "10 − 4,5",
                        "1,25 × 4", "3,5 + 6,5", "10 − 8,75"]
        sp["ans_c"] = [4.0, 5.0, 5.5, 5.0, 10.0, 1.25]
        sp["astuce"] = "compléments à 10"
        sp["dictee"] = [("onze", "Eleven", 11.0),
                        ("cinq virgule cinq", "Five point five", 5.5),
                        ("six virgule cinq", "Six point five", 6.5),
                        ("un virgule un", "One point one", 1.1)]
        sp["p1"] = dict(chip="Problème 1 · Ficelle",
                        q_en="Each bundle is 2.75 m. How long in 4? in 2?",
                        q_fr="Chaque botte mesure 2,75 m. Combien dans "
                             "4 ? dans 2 ?",
                        boxes=(2.75, 4, 2, ""), unite="m")
        sp["p1"]["rows"] = [("4 × 2,75 =", 11.0), ("2 × 2,75 =", 5.5)]
        assert round(4 * 2.75, 6) == 11.0 and round(2 * 2.75, 6) == 5.5
        sp["aide234"] = [
            "Aide · Help : 10 − 6,45 = 3,55.",
            "Aide · Help : 2,75 × 4 = 11.",
            "Aide · Help : 1,15 + 2,85 = 4.",
        ]
        sp["problemes"] = [
            ("Monnaie", "10 − 6,45 : la monnaie ?",
             "10 minus 6.45: the change?", "FCFA", 3.55),
            ("Mesure", "1,25 m, 4 fois : total ?",
             "1.25 m, 4 times.", "m", 5.0),
            ("Deux étapes", "2,75 × 4, puis − 5,5 ?",
             "2.75 × 4, then − 5.5.", "m", 5.5),
        ]
        assert round(10 - 6.45, 6) == 3.55
        assert round(1.25 * 4, 6) == 5.0
        assert round(2.75 * 4 - 5.5, 6) == 5.5
        sp["defi"] = ("", "− 1,25", 9.0, 10.25)
        assert round(10.25 - 1.25, 6) == 9.0
        sp["h_t1"] = "1 · Compte ta monnaie sur 10 FCFA."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("5,25 + 3,75", 9.0), ("10 − 6,45", 3.55),
                    ("2,75 × 4", 11.0), ("22,5 ÷ 5", 4.5),
                    ("1,15 + 2,85", 4.0), ("8,75 − 5,25", 3.5),
                    ("0,5 × 8", 4.0), ("2,4 + 2,6", 5.0),
                    ("10 − 4,5", 5.5), ("1,25 × 4", 5.0),
                    ("3,5 + 6,5", 10.0), ("10 − 8,75", 1.25)]
        sp["h_pb"] = [
            ("Monnaie", "10 − 6,45 : la monnaie ?",
             "10 minus 6.45: the change?", "FCFA", 3.55),
            ("Mesure", "1,25 m, 4 fois : total ?",
             "1.25 m, 4 times.", "m", 5.0),
            ("Deux étapes", "2,75 × 4, puis − 5,5 ?",
             "2.75 × 4, then − 5.5.", "m", 5.5),
            ("Monnaie", "8,75 − 5,25 : reste ?",
             "8.75 minus 5.25.", "FCFA", 3.5),
            ("Mesure", "2,75 m, 2 fois : total ?",
             "2.75 m, 2 times.", "m", 5.5),
            ("Deux étapes", "22,5 ÷ 5, puis × 2 ?",
             "22.5 ÷ 5, then × 2.", "kg", 9.0),
            ("Monnaie", "1,15 + 2,85 : total ?",
             "1.15 plus 2.85.", "FCFA", 4.0),
            ("Mesure", "10 − 4,5 : reste ?",
             "10 minus 4.5.", "m", 5.5),
            ("Deux étapes", "0,5 × 8, puis − 1,5 ?",
             "0.5 × 8, then − 1.5.", "kg", 2.5),
            ("Monnaie", "5,25 + 3,75 : total ?",
             "5.25 plus 3.75.", "FCFA", 9.0),
        ]
        assert round(8.75 - 5.25, 6) == 3.5
        assert round(2.75 * 2, 6) == 5.5
        assert round(22.5 / 5 * 2, 6) == 9.0
        assert round(1.15 + 2.85, 6) == 4.0
        assert round(10 - 4.5, 6) == 5.5
        assert round(0.5 * 8 - 1.5, 6) == 2.5
        assert round(5.25 + 3.75, 6) == 9.0
        sp["f"] = [("Je résous des problèmes de monnaie.",
                    "I solve money problems."),
                   ("Je résous des problèmes de mesure.",
                    "I solve measure problems."),
                   ("Je garde la virgule.", "I keep the decimal point."),
                   ("Je vérifie en deux étapes.",
                    "I check in two steps.")]
    elif S == 26:
        sp["tag"] = "Module 9 · Problèmes décimaux"
        sp["titre"] = ("Le point — problèmes décimaux",
                       "Review — decimal problems")
        sp["tiges"] = 7
        sp["a_en"] = ("Check-up: ×, ÷, money, measures — sketch, "
                      "compute, check.")
        sp["a_fr"] = ("Bilan : ×, ÷, monnaie, mesures — je dessine, je "
                      "calcule, je vérifie.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Je dessine, je calcule, je vérifie.",
                       "I sketch, I compute, I check.")
        sp["demo"] = 1130
        assert 1130 == 1000 + 100 + 3 * 10
        sp["demo_cap"] = ("11,3 ÷ 5 ? Non : 11,3 = 1130 dixièmes",
                          "11.3: 1130 tenths — divide, then place")
        sp["b_en"] = "Compute. Mind the comma!"
        sp["b_fr"] = "Calcule. Attention à la virgule !"
        sp["b_div"] = [("2,35 × 3 =", 7.05), ("22,5 ÷ 5 =", 4.5),
                       ("10 − 6,45 =", 3.55), ("1,25 × 4 =", 5.0),
                       ("32,4 ÷ 4 =", 8.1), ("5,25 + 3,75 =", 9.0)]
        assert round(2.35 * 3, 6) == 7.05
        assert round(22.5 / 5, 6) == 4.5
        assert round(10 - 6.45, 6) == 3.55
        assert round(1.25 * 4, 6) == 5.0
        assert round(32.4 / 4, 6) == 8.1
        assert round(5.25 + 3.75, 6) == 9.0
        sp["mental"] = ["2,5 × 4", "1,25 × 4", "10 − 6,45",
                        "0,5 × 6", "2,75 × 4", "22,5 ÷ 5"]
        sp["ans_c"] = [10.0, 5.0, 3.55, 3.0, 11.0, 4.5]
        sp["astuce"] = "entiers d'abord, virgule ensuite"
        sp["dictee"] = [("cinq virgule cinq", "Five point five", 5.5),
                        ("trois virgule six", "Three point six", 3.6),
                        ("huit virgule un", "Eight point one", 8.1),
                        ("vingt-sept", "Twenty-seven", 27.0)]
        sp["p1"] = dict(chip="Problème 1 · Cahiers",
                        q_en="Each notebook costs 1.25. How much for 4? "
                             "for 8?",
                        q_fr="Chaque cahier coûte 1,25. Combien pour 4 ? "
                             "pour 8 ?",
                        boxes=(1.25, 4, 8, ""), unite="FCFA")
        sp["p1"]["rows"] = [("4 × 1,25 =", 5.0), ("8 × 1,25 =", 10.0)]
        assert round(4 * 1.25, 6) == 5.0 and round(8 * 1.25, 6) == 10.0
        sp["aide234"] = [
            "Aide · Help : 2,35 × 3 = 7,05.",
            "Aide · Help : 10 − 6,45 = 3,55.",
            "Aide · Help : 8 × 1,25 = 10.",
        ]
        sp["problemes"] = [
            ("Marché", "4 cahiers à 1,25 : total ?",
             "4 notebooks at 1.25.", "FCFA", 5.0),
            ("Partage", "32,4 kg en 4 sacs : par sac ?",
             "32.4 kg into 4 bags.", "kg", 8.1),
            ("Deux étapes", "10 − 6,45, puis + 2 ?",
             "10 − 6.45, then + 2.", "FCFA", 5.55),
        ]
        assert round(4 * 1.25, 6) == 5.0
        assert round(32.4 / 4, 6) == 8.1
        assert round(10 - 6.45 + 2, 6) == 5.55
        sp["defi"] = ("", "× 4", 20.0, 5.0)
        assert round(5 * 4, 6) == 20.0
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,35 × 3", 7.05), ("22,5 ÷ 5", 4.5),
                    ("10 − 6,45", 3.55), ("1,25 × 4", 5.0),
                    ("32,4 ÷ 4", 8.1), ("5,25 + 3,75", 9.0),
                    ("0,8 × 40", 32.0), ("12,6 ÷ 3", 4.2),
                    ("1,45 × 6", 8.7), ("2,25 × 3", 6.75),
                    ("15,5 ÷ 5", 3.1), ("10 − 8,75", 1.25)]
        sp["h_pb"] = [
            ("Marché", "4 cahiers à 1,25 : total ?",
             "4 notebooks at 1.25.", "FCFA", 5.0),
            ("Partage", "32,4 kg en 4 sacs : par sac ?",
             "32.4 kg into 4 bags.", "kg", 8.1),
            ("Deux étapes", "10 − 6,45, puis + 2 ?",
             "10 − 6.45, then + 2.", "FCFA", 5.55),
            ("Marché", "6 stylos à 0,85 : total ?",
             "6 pens at 0.85.", "FCFA", 5.1),
            ("Mesure", "2,75 m, 2 fois : total ?",
             "2.75 m, 2 times.", "m", 5.5),
            ("Deux étapes", "1,45 × 6, puis − 2,7 ?",
             "1.45 × 6, then − 2.7.", "FCFA", 6.0),
            ("Partage", "27 mangues en 6 paniers ?",
             "27 mangoes into 6 baskets.", "kg", 4.5),
            ("Marché", "1,15, 4 fois : total ?",
             "1.15, 4 times.", "FCFA", 4.6),
            ("Deux étapes", "0,5 × 8, puis − 1,5 ?",
             "0.5 × 8, then − 1.5.", "kg", 2.5),
            ("Mesure", "22,5 ÷ 5, puis × 2 ?",
             "22.5 ÷ 5, then × 2.", "kg", 9.0),
        ]
        assert round(6 * 0.85, 6) == 5.1
        assert round(2.75 * 2, 6) == 5.5
        assert round(1.45 * 6 - 2.7, 6) == 6.0
        assert round(27 / 6, 6) == 4.5
        assert round(1.15 * 4, 6) == 4.6
        assert round(0.5 * 8 - 1.5, 6) == 2.5
        assert round(22.5 / 5 * 2, 6) == 9.0
        sp["f"] = None
        sp["f_tag"] = "Problèmes décimaux · Decimal problems · 1 pt each"
        sp["eval"] = [("2,35 × 3", 7.05), ("22,5 ÷ 5", 4.5),
                      ("10 − 6,45", 3.55), ("1,25 × 4", 5.0),
                      ("32,4 ÷ 4", 8.1), ("5,25 + 3,75", 9.0),
                      ("1,45 × 6", 8.7), ("15,5 ÷ 5", 3.1)]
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


SEANCES = {S: make_spec(S) for S in (21, 22, 23, 24, 25, 26)}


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
    y = consigne(c, x0, y, sp["a_en"], sp["a_fr"], largeur, taille=11.5)
    y -= 1.0 * mm
    sw, sh = 46 * mm, 14 * mm
    sx = x0 + (largeur - sw) / 2
    dessiner_soroban(c, sx, y - sh, sw, sh, sp["tiges"], nombre=sp["demo"],
                     fleches=True)
    assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap A"
    text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
         "Nunito-Bold", 10, OAK_DARK, align="c")
    text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
         "Nunito", 8.8, MUTED, align="c")
    y = y - sh - 11.2 * mm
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
    nsym = 0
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
            if q is None:
                rep(c, bx + 6.5 * mm, yy + 0.6 * mm, sp["sym"][nsym], 11)
                nsym += 1
            else:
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
    if "compare" in p1:
        left, right, sym = p1["compare"]
        half = (largeur - 12 * mm) / 2
        yb = y - 14 * mm
        rrect(c, x0, yb, half, 14 * mm, 2, fill=ACC_P)
        text(c, x0 + half / 2, yb + 5.2 * mm, left,
             "Nunito-ExtraBold", 13, INK, align="c")
        rrect(c, x0 + half + 12 * mm, yb, half, 14 * mm, 2, fill=ACC_P)
        text(c, x0 + half + 12 * mm + half / 2, yb + 5.2 * mm, right,
             "Nunito-ExtraBold", 13, INK, align="c")
        bxm = x0 + half + 2 * mm
        boite_reponse(c, bxm, yb + 3.6 * mm, 8 * mm, 6.8 * mm, fill=BLANC)
        if corrige:
            rep(c, bxm + 4 * mm, yb + 5.4 * mm, sym, 12)
        y = yb - 8.6 * mm
        rows = p1["rows"]
    elif "nline" in p1:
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
    for S in (21, 22, 23, 24, 25, 26):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
