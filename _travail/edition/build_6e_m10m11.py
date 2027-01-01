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
    if S == 27:
        sp["tag"] = "Module 10 · Mesures"
        sp["titre"] = ("Les longueurs", "Lengths")
        sp["tiges"] = 7
        sp["a_en"] = ("Lengths: 1 m = 100 cm, 1 cm = 10 mm, 1 km = "
                      "1000 m. Convert, sketch, compute.")
        sp["a_fr"] = ("Les longueurs : 1 m = 100 cm, 1 cm = 10 mm, "
                      "1 km = 1000 m. Convertis, dessine, calcule.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("1 m = 100 cm : la virgule saute 2 places.",
                       "1 m = 100 cm: the comma jumps 2 places.")
        sp["demo"] = 250
        assert 250 == 2 * 100 + 5 * 10
        sp["demo_cap"] = ("2,5 m = 250 cm : deux bonds de 100",
                          "2.5 m = 250 cm: two jumps of 100")
        sp["b_en"] = "Convert, then compute."
        sp["b_fr"] = "Convertis, puis calcule."
        sp["b_div"] = [("2,5 m en cm =", 250.0), ("3,4 m en cm =", 340.0),
                       ("250 cm en m =", 2.5), ("75 mm en cm =", 7.5),
                       ("2 km en m =", 2000.0), ("1,25 m en cm =", 125.0)]
        assert round(2.5 * 100, 6) == 250.0
        assert round(3.4 * 100, 6) == 340.0
        assert round(250 / 100, 6) == 2.5
        assert round(75 / 10, 6) == 7.5
        assert round(2 * 1000, 6) == 2000.0
        assert round(1.25 * 100, 6) == 125.0
        sp["mental"] = ["1 m en cm", "1 cm en mm", "1 km en m",
                        "5 m en cm", "10 mm en cm", "3 km en m"]
        sp["ans_c"] = [100.0, 10.0, 1000.0, 500.0, 1.0, 3000.0]
        sp["astuce"] = "1 m = 100 cm"
        sp["dictee"] = [("deux virgule cinq", "Two point five", 2.5),
                        ("trois virgule quatre", "Three point four", 3.4),
                        ("vingt-cinq", "Twenty-five", 25.0),
                        ("trois virgule cinq", "Three point five", 3.5)]
        sp["p1"] = dict(chip="Problème 1 · Corde à sauter",
                        q_en="Each rope is 2.5 m. How long in 4? in 2?",
                        q_fr="Chaque corde mesure 2,5 m. Combien dans "
                             "4 ? dans 2 ?",
                        boxes=(2.5, 4, 2, ""), unite="m")
        sp["p1"]["rows"] = [("4 × 2,5 =", 10.0), ("2 × 2,5 =", 5.0)]
        assert round(4 * 2.5, 6) == 10.0 and round(2 * 2.5, 6) == 5.0
        sp["aide234"] = [
            "Aide · Help : 2,5 m = 250 cm.",
            "Aide · Help : 1,25 m = 125 cm.",
            "Aide · Help : 2 km = 2000 m.",
        ]
        sp["problemes"] = [
            ("Mesure", "2,5 m + 1,25 m : total ?",
             "2.5 m plus 1.25 m.", "m", 3.75),
            ("Mesure", "5 − 2,5 m : reste ?",
             "5 minus 2.5 m.", "m", 2.5),
            ("Conversion", "375 cm en m : ÷100.",
             "375 cm in m: ÷100.", "m", 3.75),
        ]
        assert round(2.5 + 1.25, 6) == 3.75
        assert round(5 - 2.5, 6) == 2.5
        assert round(375 / 100, 6) == 3.75
        sp["defi"] = ("", "+ 1,25 m", 5.0, 3.75)
        assert round(3.75 + 1.25, 6) == 5.0
        sp["h_t1"] = "1 · Mesure 5 objets de la maison en cm."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,5 m en cm", 250.0), ("3,4 m en cm", 340.0),
                    ("250 cm en m", 2.5), ("75 mm en cm", 7.5),
                    ("2 km en m", 2000.0), ("1,25 m en cm", 125.0),
                    ("4 m en cm", 400.0), ("850 cm en m", 8.5),
                    ("1,75 m en cm", 175.0), ("6,2 m en cm", 620.0),
                    ("95 mm en cm", 9.5), ("5 km en m", 5000.0)]
        sp["h_pb"] = [
            ("Mesure", "2,5 m + 1,25 m : total ?",
             "2.5 m plus 1.25 m.", "m", 3.75),
            ("Mesure", "5 − 2,5 m : reste ?",
             "5 minus 2.5 m.", "m", 2.5),
            ("Conversion", "375 cm en m : ÷100.",
             "375 cm in m: ÷100.", "m", 3.75),
            ("Mesure", "1,75 m + 2,25 m : total ?",
             "1.75 m plus 2.25 m.", "m", 4.0),
            ("Mesure", "10 − 7,5 m : reste ?",
             "10 minus 7.5 m.", "m", 2.5),
            ("Conversion", "4,5 m en cm : ×100.",
             "4.5 m in cm: ×100.", "cm", 450.0),
            ("Mesure", "0,5 m + 0,5 m + 1 m : total ?",
             "0.5 m, 0.5 m, 1 m.", "m", 2.0),
            ("Conversion", "60 mm en cm : ÷10.",
             "60 mm in cm: ÷10.", "cm", 6.0),
            ("Deux étapes", "3 m + 50 cm, puis − 2,25 m ?",
             "3 m + 50 cm, − 2.25 m.", "m", 1.25),
            ("Mesure", "2 cordes de 1,25 m : total ?",
             "2 ropes of 1.25 m.", "m", 2.5),
        ]
        assert round(1.75 + 2.25, 6) == 4.0
        assert round(10 - 7.5, 6) == 2.5
        assert round(4.5 * 100, 6) == 450.0
        assert round(0.5 + 0.5 + 1, 6) == 2.0
        assert round(60 / 10, 6) == 6.0
        assert round(3 + 0.5 - 2.25, 6) == 1.25
        assert round(1.25 * 2, 6) == 2.5
        sp["f"] = [("Je convertis m, cm, mm.", "I convert m, cm, mm."),
                   ("Je convertis km en m.", "I convert km to m."),
                   ("Je calcule des longueurs.", "I add lengths."),
                   ("Je vérifie mes conversions.",
                    "I check my conversions.")]
    elif S == 28:
        sp["tag"] = "Module 10 · Mesures"
        sp["titre"] = ("Aires et périmètres", "Areas and perimeters")
        sp["tiges"] = 7
        sp["a_en"] = ("Perimeter = all the way around. Area of the "
                      "rectangle = length × width.")
        sp["a_fr"] = ("Périmètre = le tour complet. Aire du rectangle = "
                      "longueur × largeur.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Périmètre : le tour. Aire : la surface.",
                       "Perimeter: around. Area: the surface.")
        sp["demo"] = 620
        assert 620 == 6 * 100 + 2 * 10
        sp["demo_cap"] = ("6 × 2 : périmètre 16, aire 12",
                          "6 × 2: perimeter 16, area 12")
        sp["b_en"] = "Perimeter or area? Compute."
        sp["b_fr"] = "Périmètre ou aire ? Calcule."
        sp["b_div"] = [("P : 5 + 3 + 5 + 3 =", 16.0),
                       ("A : 5 × 3 =", 15.0),
                       ("P : 6 + 2 + 6 + 2 =", 16.0),
                       ("A : 6 × 2 =", 12.0),
                       ("A : 4 × 4 =", 16.0),
                       ("P carré (côté 4) =", 16.0)]
        assert round(5 + 3 + 5 + 3, 6) == 16.0
        assert round(5 * 3, 6) == 15.0
        assert round(6 + 2 + 6 + 2, 6) == 16.0
        assert round(6 * 2, 6) == 12.0
        assert round(4 * 4, 6) == 16.0
        assert round(4 * 4, 6) == 16.0
        sp["mental"] = ["5 × 3", "5 + 3 + 5 + 3", "6 × 2",
                        "4 × 4", "10 × 2", "7 + 7"]
        sp["ans_c"] = [15.0, 16.0, 12.0, 16.0, 20.0, 14.0]
        sp["astuce"] = "le tour ou la surface"
        sp["dictee"] = [("seize", "Sixteen", 16.0),
                        ("quinze", "Fifteen", 15.0),
                        ("douze", "Twelve", 12.0),
                        ("vingt", "Twenty", 20.0)]
        sp["p1"] = dict(chip="Problème 1 · Jardins",
                        q_en="Each garden is 5 m × 3 m. Perimeter? "
                             "Area?",
                        q_fr="Chaque jardin mesure 5 m × 3 m. "
                             "Périmètre ? Aire ?",
                        boxes=(5, 3, 3, "et 3 m"), unite="")
        sp["p1"]["rows"] = [("2 × (5 + 3) =", 16.0),
                            ("5 × 3 =", 15.0)]
        assert round(2 * (5 + 3), 6) == 16.0 and round(5 * 3, 6) == 15.0
        sp["aide234"] = [
            "Aide · Help : P = 2 × (L + l).",
            "Aide · Help : A = L × l.",
            "Aide · Help : côté × 4 pour le carré.",
        ]
        sp["problemes"] = [
            ("Périmètre", "Carré de côté 7 m : périmètre ?",
             "Square, side 7 m: perimeter?", "m", 28.0),
            ("Aire", "Rectangle 8 × 5 : aire ?",
             "Rectangle 8 × 5: area?", "m2", 40.0),
            ("Deux étapes", "P de 5 × 3, puis + 4 : total ?",
             "P of 5 × 3, then + 4.", "m", 20.0),
        ]
        assert round(7 * 4, 6) == 28.0
        assert round(8 * 5, 6) == 40.0
        assert round(2 * (5 + 3) + 4, 6) == 20.0
        sp["defi"] = ("", "× 2", 32.0, 16.0)
        assert round(16 * 2, 6) == 32.0
        sp["h_t1"] = "1 · Mesure ton bureau : P et A."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("P : 5+3+5+3", 16.0), ("A : 5 × 3", 15.0),
                    ("P : 6+2+6+2", 16.0), ("A : 6 × 2", 12.0),
                    ("A : 4 × 4", 16.0), ("P carré 4", 16.0),
                    ("A : 9 × 2", 18.0), ("P : 9+2+9+2", 22.0),
                    ("A carré 7", 49.0), ("P carré 7", 28.0),
                    ("A : 10 × 3", 30.0), ("P : 10+3+10+3", 26.0)]
        sp["h_pb"] = [
            ("Périmètre", "Carré de côté 7 m : périmètre ?",
             "Square, side 7 m: perimeter?", "m", 28.0),
            ("Aire", "Rectangle 8 × 5 : aire ?",
             "Rectangle 8 × 5: area?", "m2", 40.0),
            ("Deux étapes", "P de 5 × 3, puis + 4 : total ?",
             "P of 5 × 3, then + 4.", "m", 20.0),
            ("Aire", "Rectangle 9 × 2 : aire ?",
             "Rectangle 9 × 2: area?", "m2", 18.0),
            ("Périmètre", "Rectangle 9 × 2 : périmètre ?",
             "Rectangle 9 × 2: perimeter?", "m", 22.0),
            ("Aire", "Carré de côté 7 : aire ?",
             "Square, side 7: area?", "m2", 49.0),
            ("Périmètre", "Rectangle 10 × 3 : périmètre ?",
             "Rectangle 10 × 3: perimeter?", "m", 26.0),
            ("Aire", "Rectangle 10 × 3 : aire ?",
             "Rectangle 10 × 3: area?", "m2", 30.0),
            ("Deux étapes", "A de 6 × 2, puis × 2 : total ?",
             "A of 6 × 2, then × 2.", "m2", 24.0),
            ("Périmètre", "Carré de côté 25 cm : P ?",
             "Square, side 25 cm: P?", "cm", 100.0),
        ]
        assert round(9 * 2, 6) == 18.0
        assert round(9 + 2 + 9 + 2, 6) == 22.0
        assert round(7 * 7, 6) == 49.0
        assert round(10 + 3 + 10 + 3, 6) == 26.0
        assert round(6 * 2 * 2, 6) == 24.0
        assert round(25 * 4, 6) == 100.0
        sp["f"] = [("Je calcule un périmètre.", "I find a perimeter."),
                   ("Je calcule une aire.", "I find an area."),
                   ("Je connais P et A du rectangle.",
                    "I know rectangle P and A."),
                   ("Je vérifie mes mesures.", "I check my measures.")]
    elif S == 29:
        sp["tag"] = "Module 10 · Mesures"
        sp["titre"] = ("Le point — mesures",
                       "Review — measures")
        sp["tiges"] = 7
        sp["a_en"] = ("Check-up: lengths, perimeters, areas — convert, "
                      "sketch, compute.")
        sp["a_fr"] = ("Bilan : longueurs, périmètres, aires — je "
                      "convertis, je dessine, je calcule.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Le tour ou la surface : à toi de choisir !",
                       "Around or surface: you choose!")
        sp["demo"] = 455
        assert 455 == 4 * 100 + 5 * 10 + 5
        sp["demo_cap"] = ("4,5 m = 450 cm ; P carré (côté 5) = 20",
                          "4.5 m = 450 cm; square P (side 5) = 20")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("2,5 m en cm =", 250.0),
                       ("P : 5+3+5+3 =", 16.0),
                       ("A : 5 × 3 =", 15.0),
                       ("250 cm en m =", 2.5),
                       ("P carré (côté 7) =", 28.0),
                       ("A : 8 × 5 =", 40.0)]
        assert round(2.5 * 100, 6) == 250.0
        assert round(5 + 3 + 5 + 3, 6) == 16.0
        assert round(5 * 3, 6) == 15.0
        assert round(250 / 100, 6) == 2.5
        assert round(7 * 4, 6) == 28.0
        assert round(8 * 5, 6) == 40.0
        sp["mental"] = ["1 km en m", "5 m en cm", "4 × 4",
                        "10 × 2", "8 × 5", "7 × 4"]
        sp["ans_c"] = [1000.0, 500.0, 16.0, 20.0, 40.0, 28.0]
        sp["astuce"] = "1 m = 100 cm"
        sp["dictee"] = [("vingt-huit", "Twenty-eight", 28.0),
                        ("quarante", "Forty", 40.0),
                        ("deux cent cinquante", "Two hundred fifty",
                         250.0),
                        ("seize", "Sixteen", 16.0)]
        sp["p1"] = dict(chip="Problème 1 · Jardins",
                        q_en="Each garden is 5 m × 3 m. Perimeter of 2 "
                             "side by side?",
                        q_fr="Chaque jardin mesure 5 m × 3 m. "
                             "Périmètre de 2 côte à côte ?",
                        boxes=(5, 2, 2, "m × 3 m"), unite="m")
        sp["p1"]["rows"] = [("10+3+10+3 =", 26.0),
                            ("10 × 3 =", 30.0)]
        assert round(10 + 3 + 10 + 3, 6) == 26.0
        assert round(10 * 3, 6) == 30.0
        sp["aide234"] = [
            "Aide · Help : 2,5 m = 250 cm.",
            "Aide · Help : P = 2 × (L + l).",
            "Aide · Help : 2 jardins : L = 10 m.",
        ]
        sp["problemes"] = [
            ("Conversion", "4,5 m en cm : ×100.",
             "4.5 m in cm: ×100.", "cm", 450.0),
            ("Aire", "Rectangle 12 × 5 : aire ?",
             "Rectangle 12 × 5: area?", "m2", 60.0),
            ("Deux étapes", "P carré (côté 7), puis − 8 ?",
             "P of square (side 7), − 8.", "m", 20.0),
        ]
        assert round(4.5 * 100, 6) == 450.0
        assert round(12 * 5, 6) == 60.0
        assert round(7 * 4 - 8, 6) == 20.0
        sp["defi"] = ("", "÷ 2", 15.0, 30.0)
        assert round(30 / 2, 6) == 15.0
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,5 m en cm", 250.0), ("P : 5+3+5+3", 16.0),
                    ("A : 5 × 3", 15.0), ("250 cm en m", 2.5),
                    ("P carré 7", 28.0), ("A : 8 × 5", 40.0),
                    ("1 km en m", 1000.0), ("5 m en cm", 500.0),
                    ("4 × 4", 16.0), ("10 × 2", 20.0),
                    ("6,2 m en cm", 620.0), ("P carré 25 cm", 100.0)]
        sp["h_pb"] = [
            ("Conversion", "4,5 m en cm : ×100.",
             "4.5 m in cm: ×100.", "cm", 450.0),
            ("Aire", "Rectangle 12 × 5 : aire ?",
             "Rectangle 12 × 5: area?", "m2", 60.0),
            ("Deux étapes", "P carré (côté 7), puis − 8 ?",
             "P of square (side 7), − 8.", "m", 20.0),
            ("Périmètre", "Rectangle 10 × 3 : périmètre ?",
             "Rectangle 10 × 3: perimeter?", "m", 26.0),
            ("Aire", "Rectangle 10 × 3 : aire ?",
             "Rectangle 10 × 3: area?", "m2", 30.0),
            ("Conversion", "60 mm en cm : ÷10.",
             "60 mm in cm: ÷10.", "cm", 6.0),
            ("Mesure", "2 cordes de 1,25 m : total ?",
             "2 ropes of 1.25 m.", "m", 2.5),
            ("Périmètre", "Carré de côté 9 m : périmètre ?",
             "Square, side 9 m: perimeter?", "m", 36.0),
            ("Aire", "Carré de côté 9 m : aire ?",
             "Square, side 9 m: area?", "m2", 81.0),
            ("Deux étapes", "A de 6 × 2, puis × 2 : total ?",
             "A of 6 × 2, then × 2.", "m2", 24.0),
        ]
        assert round(10 + 3 + 10 + 3, 6) == 26.0
        assert round(10 * 3, 6) == 30.0
        assert round(60 / 10, 6) == 6.0
        assert round(1.25 * 2, 6) == 2.5
        assert round(9 * 4, 6) == 36.0
        assert round(9 * 9, 6) == 81.0
        assert round(6 * 2 * 2, 6) == 24.0
        sp["f"] = None
        sp["f_tag"] = "Mesures · Measures · 1 pt each"
        sp["eval"] = [("2,5 m en cm", 250.0), ("250 cm en m", 2.5),
                      ("P : 5+3+5+3", 16.0), ("A : 5 × 3", 15.0),
                      ("P carré 7", 28.0), ("A : 8 × 5", 40.0),
                      ("1 km en m", 1000.0), ("60 mm en cm", 6.0)]
    elif S == 30:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : million et division",
                       "Review: million and division")
        sp["tiges"] = 7
        sp["a_en"] = ("Big review 1: read 3 467 030, divide 846 ÷ 2, "
                      "check with ×.")
        sp["a_fr"] = ("Grande révision 1 : lire 3 467 030, diviser "
                      "846 ÷ 2, vérifier avec ×.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Millions et divisions : tout au boulier.",
                       "Millions and divisions: all on the abacus.")
        sp["demo"] = 3467030
        assert 3467030 == 3 * 1000000 + 4 * 100000 + 6 * 10000 + 7000 + 30
        sp["demo_cap"] = ("3 467 030 : 3 M, 4 HTh, 6 TTh, 7 Th, 3 T",
                          "3 467 030: 3 M, 4 HTh, 6 TTh, 7 Th, 3 T")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("3M + 400 030 =", 3400030),
                       ("936 ÷ 78 =", 12.0), ("875 ÷ 25 =", 35.0),
                       ("846 ÷ 2 =", 423.0), ("4 032 ÷ 6 =", 672.0),
                       ("2M + 5 000 =", 2005000)]
        assert round(3000000 + 400000 + 30, 6) == 3400030
        assert round(936 / 78, 6) == 12.0
        assert round(875 / 25, 6) == 35.0
        assert round(846 / 2, 6) == 423.0
        assert round(4032 / 6, 6) == 672.0
        assert round(2000000 + 5000, 6) == 2005000
        sp["mental"] = ["1M + 2M", "9M − 7M", "846 ÷ 2",
                        "936 ÷ 78", "875 ÷ 25", "4 032 ÷ 6"]
        sp["ans_c"] = [3000000.0, 2000000.0, 423.0, 12.0, 35.0, 672.0]
        sp["astuce"] = "vérifie chaque ÷ avec ×"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("neuf cent douze", "Nine hundred twelve", 912),
                        ("cinq cent mille", "Five hundred thousand",
                         500000),
                        ("un million cinq", "One million five", 1000005)]
        sp["p1"] = dict(chip="Problème 1 · Feuillets",
                        q_en="Each pack holds 96 sheets. How many in 8? "
                             "in 4?",
                        q_fr="Chaque paquet contient 96 feuillets. "
                             "Combien dans 8 ? dans 4 ?",
                        boxes=(96, 8, 4, ""), unite="feuillets")
        sp["p1"]["rows"] = [("8 × 96 =", 768), ("4 × 96 =", 384)]
        assert 8 * 96 == 768 and 4 * 96 == 384
        sp["aide234"] = [
            "Aide · Help : 3 467 030 : place par place.",
            "Aide · Help : 936 ÷ 78 = 12.",
            "Aide · Help : 8 × 96 = 768.",
        ]
        sp["problemes"] = [
            ("Millions", "5M + 400 000 : quel nombre ?",
             "5M + 400 000: which number?", "nombre", 5400000),
            ("Division", "855 mangues en 9 paniers : par panier ?",
             "855 mangoes into 9 baskets.", "mangues", 95),
            ("Deux étapes", "846 ÷ 2, puis × 3 ?",
             "846 ÷ 2, then × 3.", "perles", 1269),
        ]
        assert 5000000 + 400000 == 5400000
        assert 855 // 9 == 95
        assert 846 // 2 * 3 == 1269
        sp["defi"] = ("", "÷ 6", 672, 4032)
        assert 4032 // 6 == 672
        sp["h_t1"] = "1 · Lis 3 467 030 à ta famille."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1M + 2M", 3000000), ("9M − 7M", 2000000),
                    ("846 ÷ 2", 423), ("936 ÷ 78", 12),
                    ("875 ÷ 25", 35), ("4 032 ÷ 6", 672),
                    ("672 ÷ 56", 12), ("855 ÷ 9", 95),
                    ("3M + 500 000", 3500000), ("884 ÷ 68", 13),
                    ("2M + 40 000", 2040000), ("952 ÷ 4", 238)]
        sp["h_pb"] = [
            ("Millions", "5M + 400 000 : quel nombre ?",
             "5M + 400 000: which number?", "nombre", 5400000),
            ("Division", "855 mangues en 9 paniers : par panier ?",
             "855 mangoes into 9 baskets.", "mangues", 95),
            ("Deux étapes", "846 ÷ 2, puis × 3 ?",
             "846 ÷ 2, then × 3.", "perles", 1269),
            ("Millions", "10 centaines de mille : quel nombre ?",
             "10 hundred-thousands: which number?", "nombre", 1000000),
            ("Division", "936 cartes en 78 paquets : par paquet ?",
             "936 cards into 78 packs.", "cartes", 12),
            ("Deux étapes", "875 ÷ 25, puis × 2 ?",
             "875 ÷ 25, then × 2.", "FCFA", 70),
            ("Millions", "6M + 30 000 : quel nombre ?",
             "6M + 30 000: which number?", "nombre", 6030000),
            ("Division", "952 feuillets en 4 classes : par classe ?",
             "952 sheets into 4 classes.", "feuillets", 238),
            ("Deux étapes", "4 032 ÷ 6, puis − 600 ?",
             "4 032 ÷ 6, then − 600.", "feuillets", 72),
            ("Millions", "8M et 700 000 : quel nombre ?",
             "8M and 700 000: which number?", "nombre", 8700000),
        ]
        assert 936 // 78 == 12
        assert 875 // 25 * 2 == 70
        assert 6000000 + 30000 == 6030000
        assert 952 // 4 == 238
        assert 4032 // 6 - 600 == 72
        assert 8000000 + 700000 == 8700000
        sp["f"] = [("Je lis les millions.", "I read millions."),
                   ("Je décompose au million.",
                    "I decompose up to a million."),
                   ("Je divise avec le boulier.",
                    "I divide with the abacus."),
                   ("Je vérifie avec ×.", "I check with ×.")]
    elif S == 31:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : décimaux et relatifs",
                       "Review: decimals and signed numbers")
        sp["tiges"] = 4
        sp["a_en"] = ("Big review 2: 2,45 + 1,3, −3 + 5, |−8|, "
                      "opposites.")
        sp["a_fr"] = ("Grande révision 2 : 2,45 + 1,3, −3 + 5, |−8|, "
                      "les opposés.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Décimaux : la virgule. Relatifs : le signe.",
                       "Decimals: the comma. Signed: the sign.")
        sp["demo"] = 245
        assert 245 == 2 * 100 + 4 * 10 + 5
        sp["demo_cap"] = ("2,45 : 2 unités, 4 dixièmes, 5 centièmes",
                          "2.45: 2 ones, 4 tenths, 5 hundredths")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("2,45 + 1,3 =", 3.75), ("−3 + 5 =", 2.0),
                       ("|−8| =", 8.0), ("opp de 5 =", -5.0),
                       ("5 − 0,25 =", 4.75), ("−4 − 6 =", -10.0)]
        assert round(2.45 + 1.3, 6) == 3.75
        assert round(-3 + 5, 6) == 2.0
        assert round(abs(-8), 6) == 8.0
        assert round(-5, 6) == -5.0
        assert round(5 - 0.25, 6) == 4.75
        assert round(-4 - 6, 6) == -10.0
        sp["mental"] = ["0,5 + 0,45", "−2 + 7", "1 − 0,25",
                        "−6 − 3", "0,35 + 0,65", "5 − 12"]
        sp["ans_c"] = [0.95, 5.0, 0.75, -9.0, 1.0, -7.0]
        sp["astuce"] = "virgule et signe"
        sp["dictee"] = [("moins cinq", "Minus five", -5),
                        ("deux virgule cinq", "Two point five", 2.5),
                        ("plus sept", "Plus seven", 7),
                        ("zero virgule huit", "Zero point eight", 0.8)]
        sp["p1"] = dict(chip="Problème 1 · Températures",
                        q_en="−3 °C, then + 9 °C. Balance? Then − 4 °C?",
                        q_fr="−3 °C, puis + 9 °C. Bilan ? Puis − 4 °C ?",
                        nline=(-3, 6, 2),
                        nline_cap=("de −3 à +6 : 9 pas, puis 2 de moins",
                                   "from −3 to +6: 9 steps, then 2 less"),
                        unite="°C")
        sp["p1"]["rows"] = [("−3 + 9 =", 6), ("−3 + 9 − 4 =", 2)]
        assert -3 + 9 == 6 and -3 + 9 - 4 == 2
        sp["aide234"] = [
            "Aide · Help : −3 + 9 : avance vers la droite.",
            "Aide · Help : 2,45 + 1,3 : virgules alignées.",
            "Aide · Help : |−8| = 8.",
        ]
        sp["problemes"] = [
            ("Décimaux", "5 − 2,25 : reste ?",
             "5 minus 2.25.", "kg", 2.75),
            ("Relatifs", "−6 + 10 : bilan ?",
             "−6 + 10: balance?", "°C", 4),
            ("Opposé", "Opposé de −9 ?",
             "Opposite of −9.", "", 9),
        ]
        assert round(5 - 2.25, 6) == 2.75
        assert -6 + 10 == 4
        assert -(-9) == 9
        sp["defi"] = ("−2 + ", "", 3, 5)
        assert -2 + 5 == 3
        sp["h_t1"] = "1 · Dicte −3 + 5 et 2,45 + 1,3."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,45 + 1,3", 3.75), ("−3 + 5", 2),
                    ("−8 + 16", 8), ("0 − 5", -5),
                    ("5 − 0,25", 4.75), ("−4 − 6", -10),
                    ("0,5 + 0,45", 0.95), ("−2 + 7", 5),
                    ("1 − 0,25", 0.75), ("−6 − 3", -9),
                    ("0,35 + 0,65", 1.0), ("5 − 12", -7)]
        sp["h_pb"] = [
            ("Décimaux", "5 − 2,25 : reste ?",
             "5 minus 2.25.", "kg", 2.75),
            ("Relatifs", "−6 + 10 : bilan ?",
             "−6 + 10: balance?", "°C", 4),
            ("Opposé", "Opposé de −9 ?",
             "Opposite of −9.", "", 9),
            ("Décimaux", "2,45 + 1,55 : total ?",
             "2.45 plus 1.55.", "L", 4.0),
            ("Relatifs", "−9 + 4 : bilan ?",
             "−9 + 4: balance?", "°C", -5),
            ("Deux étapes", "−5 + 12, puis − 3 ?",
             "−5 + 12, then − 3.", "°C", 4),
            ("Décimaux", "10 − 4,25 : reste ?",
             "10 minus 4.25.", "L", 5.75),
            ("Valeur absolue", "|−11| : distance ?",
             "|−11|: distance?", "unités", 11),
            ("Deux étapes", "2,5 × 4, puis − 2,5 ?",
             "2.5 × 4, then − 2.5.", "L", 7.5),
            ("Relatifs", "−8 + 6, puis − 2 ?",
             "−8 + 6, then − 2.", "°C", -4),
        ]
        assert round(2.45 + 1.55, 6) == 4.0
        assert -9 + 4 == -5
        assert -5 + 12 - 3 == 4
        assert round(10 - 4.25, 6) == 5.75
        assert abs(-11) == 11
        assert round(2.5 * 4 - 2.5, 6) == 7.5
        assert -8 + 6 - 2 == -4
        sp["f"] = [("J'additionne les décimaux.", "I add decimals."),
                   ("Je calcule avec des relatifs.",
                    "I compute with signed numbers."),
                   ("Je connais |x| et les opposés.",
                    "I know |x| and opposites."),
                   ("Je vérifie virgule et signe.",
                    "I check comma and sign.")]
    elif S == 32:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : ×10 et fractions",
                       "Review: ×10 and fractions")
        sp["tiges"] = 4
        sp["a_en"] = ("Big review 3: 2,45 × 100, 245 ÷ 100, 1/2 = 0,5, "
                      "comparisons.")
        sp["a_fr"] = ("Grande révision 3 : 2,45 × 100, 245 ÷ 100, "
                      "1/2 = 0,5, comparaisons.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("La virgule saute ; 1/2 = 0,5.",
                       "The comma jumps; 1/2 = 0.5.")
        sp["demo"] = 2450
        assert 2450 == 2 * 1000 + 4 * 100 + 5 * 10
        sp["demo_cap"] = ("2,45 × 100 : montre 245 × 10 = 2450",
                          "2.45 × 100: show 245 × 10 = 2450")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("2,45 × 100 =", 245.0), ("245 ÷ 100 =", 2.45),
                       ("1/2 =", 0.5), ("0,45 ... 0,5", None),
                       ("3/4 =", 0.75), ("1,2 × 1000 =", 1200.0)]
        assert round(2.45 * 100, 6) == 245.0
        assert round(245 / 100, 6) == 2.45
        assert round(1 / 2, 6) == 0.5
        assert 0.45 < 0.5
        assert round(3 / 4, 6) == 0.75
        assert round(1.2 * 1000, 6) == 1200.0
        sp["sym"] = ["<"]
        sp["mental"] = ["3,5 × 10", "35 ÷ 10", "0,9 × 100",
                        "90 ÷ 100", "1 − 0,25", "0,5 + 0,25"]
        sp["ans_c"] = [35.0, 3.5, 90.0, 0.9, 0.75, 0.75]
        sp["astuce"] = "× droite, ÷ gauche"
        sp["dictee"] = [("deux cent quarante", "Two hundred forty",
                         240.0),
                        ("deux virgule quatre", "Two point four", 2.4),
                        ("zero virgule sept", "Zero point seven", 0.7),
                        ("trois virgule cinq", "Three point five", 3.5)]
        sp["p1"] = dict(chip="Problème 1 · Rubans",
                        q_en="Each ribbon is 1/4 m. How long in 4? in 8?",
                        q_fr="Chaque ruban mesure 1/4 m. Combien dans "
                             "4 ? dans 8 ?",
                        boxes=(0.25, 4, 8, ""), unite="m")
        sp["p1"]["rows"] = [("4 × 1/4 =", 1.0), ("8 × 1/4 =", 2.0)]
        assert round(4 * 0.25, 6) == 1.0 and round(8 * 0.25, 6) == 2.0
        sp["aide234"] = [
            "Aide · Help : 2,45 × 100 = 245.",
            "Aide · Help : 1/4 = 0,25.",
            "Aide · Help : 8 × 1/4 = 2.",
        ]
        sp["problemes"] = [
            ("Puissance de 10", "3,7 × 100, puis ÷ 1000 ?",
             "3.7 × 100, then ÷ 1000.", "", 0.37),
            ("Fraction", "3/4 heure en décimal ?",
             "3/4 hour as a decimal.", "h", 0.75),
            ("Comparer", "0,09 ou 1/10 : le plus grand ?",
             "0.09 or 1/10: the bigger?", "", 0.1),
        ]
        assert round(3.7 * 100 / 1000, 6) == 0.37
        assert round(3 / 4, 6) == 0.75
        assert 0.1 > 0.09
        sp["defi"] = ("", "× 100", 245.0, 2.45)
        assert round(2.45 * 100, 6) == 245.0
        sp["h_t1"] = "1 · Récite ×10, ×100, ×1000 et ÷10, ÷100, ÷1000."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2,45 × 100", 245.0), ("245 ÷ 100", 2.45),
                    ("1/2 =", 0.5), ("3/4 =", 0.75),
                    ("1,2 × 1000", 1200.0), ("1200 ÷ 1000", 1.2),
                    ("3,5 × 10", 35.0), ("35 ÷ 10", 3.5),
                    ("0,9 × 100", 90.0), ("90 ÷ 100", 0.9),
                    ("1 − 0,25", 0.75), ("0,5 + 0,25", 0.75)]
        sp["h_pb"] = [
            ("Puissance de 10", "3,7 × 100, puis ÷ 1000 ?",
             "3.7 × 100, then ÷ 1000.", "", 0.37),
            ("Fraction", "3/4 heure en décimal ?",
             "3/4 hour as a decimal.", "h", 0.75),
            ("Comparer", "0,09 ou 1/10 : le plus grand ?",
             "0.09 or 1/10: the bigger?", "", 0.1),
            ("Puissance de 10", "0,5 m en mm : ×1000.",
             "0.5 m in mm: ×1000.", "mm", 500.0),
            ("Fraction", "1/4 + 1/4 : total ?",
             "1/4 plus 1/4.", "L", 0.5),
            ("Comparer", "0,25 ou 1/2 : le plus grand ?",
             "0.25 or 1/2: the bigger?", "", 0.5),
            ("Puissance de 10", "5250 g en kg : ÷1000.",
             "5250 g in kg: ÷1000.", "kg", 5.25),
            ("Fraction", "9/10 kg en décimal ?",
             "9/10 kg as a decimal.", "kg", 0.9),
            ("Deux étapes", "0,75 + 0,25, puis − 1/2 ?",
             "0.75 + 0.25, then − 1/2.", "L", 0.5),
            ("Puissance de 10", "12 m en cm : ×100.",
             "12 m in cm: ×100.", "cm", 1200.0),
        ]
        assert round(0.5 * 1000, 6) == 500.0
        assert round(0.25 + 0.25, 6) == 0.5
        assert 0.5 > 0.25
        assert round(5250 / 1000, 6) == 5.25
        assert round(9 / 10, 6) == 0.9
        assert round(0.75 + 0.25 - 0.5, 6) == 0.5
        assert round(12 * 100, 6) == 1200.0
        sp["f"] = [("Je multiplie par 10, 100, 1000.",
                    "I multiply by 10, 100, 1000."),
                   ("Je divise par 10, 100, 1000.",
                    "I divide by 10, 100, 1000."),
                   ("Je convertis les fractions.",
                    "I convert to decimals."),
                   ("Je compare place par place.",
                    "I compare place by place.")]
    elif S == 33:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : écoute et mesures",
                       "Review: listening and measures")
        sp["tiges"] = 7
        sp["a_en"] = ("Big review 4: complements, word problems, "
                      "lengths, areas.")
        sp["a_fr"] = ("Grande révision 4 : compléments, problèmes, "
                      "longueurs, aires.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("J'entends, je pose, je convertis.",
                       "I hear, I set, I convert.")
        sp["demo"] = 625
        assert 625 == 6 * 100 + 2 * 10 + 5
        sp["demo_cap"] = ("6,25 : 6 unités, 25 centièmes",
                          "6.25: 6 ones, 25 hundredths")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("10 − 4,25 =", 5.75), ("2,5 m en cm =", 250.0),
                       ("6,75 + 3,25 =", 10.0), ("P carré (côté 7) =",
                                                 28.0),
                       ("A : 8 × 5 =", 40.0), ("2,35 × 3 =", 7.05)]
        assert round(10 - 4.25, 6) == 5.75
        assert round(2.5 * 100, 6) == 250.0
        assert round(6.75 + 3.25, 6) == 10.0
        assert round(7 * 4, 6) == 28.0
        assert round(8 * 5, 6) == 40.0
        assert round(2.35 * 3, 6) == 7.05
        sp["mental"] = ["0,5 + 0,5", "10 − 3,5", "1 km en m",
                        "4 × 4", "0,25 × 4", "5 m en cm"]
        sp["ans_c"] = [1.0, 6.5, 1000.0, 16.0, 1.0, 500.0]
        sp["astuce"] = "compléments et mesures"
        sp["dictee"] = [("six virgule deux", "Six point two", 6.2),
                        ("vingt-huit", "Twenty-eight", 28.0),
                        ("dix", "Ten", 10.0),
                        ("quarante", "Forty", 40.0)]
        sp["p1"] = dict(chip="Problème 1 · Clôture",
                        q_en="Each side is 25 m. Perimeter of the square?",
                        q_fr="Chaque côté mesure 25 m. Périmètre du "
                             "carré ?",
                        boxes=(25, 4, 4, "côtés de"), unite="m")
        sp["p1"]["rows"] = [("4 × 25 =", 100), ("2 × 50 =", 100)]
        assert 4 * 25 == 100 and 2 * 50 == 100
        sp["aide234"] = [
            "Aide · Help : 10 − 4,25 = 5,75.",
            "Aide · Help : P = côté × 4.",
            "Aide · Help : 2,35 × 3 = 7,05.",
        ]
        sp["problemes"] = [
            ("Complément", "10 − 6,5 : reste ?",
             "10 minus 6.5.", "L", 3.5),
            ("Conversion", "4,5 m en cm : ×100.",
             "4.5 m in cm: ×100.", "cm", 450.0),
            ("Deux étapes", "2,75 × 4, puis − 5,5 ?",
             "2.75 × 4, then − 5.5.", "m", 5.5),
        ]
        assert round(10 - 6.5, 6) == 3.5
        assert round(4.5 * 100, 6) == 450.0
        assert round(2.75 * 4 - 5.5, 6) == 5.5
        sp["defi"] = ("", "+ 3,75", 10.0, 6.25)
        assert round(6.25 + 3.75, 6) == 10.0
        sp["h_t1"] = "1 · Mesure ta table : P et A."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("10 − 4,25", 5.75), ("2,5 m en cm", 250.0),
                    ("6,75 + 3,25", 10.0), ("P carré 7", 28.0),
                    ("A : 8 × 5", 40.0), ("2,35 × 3", 7.05),
                    ("10 − 6,5", 3.5), ("4,5 m en cm", 450.0),
                    ("0,5 + 0,5", 1.0), ("1 km en m", 1000.0),
                    ("22,5 ÷ 5", 4.5), ("10 − 8,75", 1.25)]
        sp["h_pb"] = [
            ("Complément", "10 − 6,5 : reste ?",
             "10 minus 6.5.", "L", 3.5),
            ("Conversion", "4,5 m en cm : ×100.",
             "4.5 m in cm: ×100.", "cm", 450.0),
            ("Deux étapes", "2,75 × 4, puis − 5,5 ?",
             "2.75 × 4, then − 5.5.", "m", 5.5),
            ("Écoute", "J'entends 0,45 et 0,55 : total ?",
             "I hear 0.45 and 0.55.", "L", 1.0),
            ("Aire", "Rectangle 12 × 5 : aire ?",
             "Rectangle 12 × 5: area?", "m2", 60.0),
            ("Périmètre", "Rectangle 10 × 3 : périmètre ?",
             "Rectangle 10 × 3: perimeter?", "m", 26.0),
            ("Écoute", "J'entends 9,9, je retire 2,9.",
             "I hear 9.9, take off 2.9.", "L", 7.0),
            ("Marché", "3 cahiers à 1,25 : total ?",
             "3 notebooks at 1.25.", "FCFA", 3.75),
            ("Deux étapes", "0,5 × 8, puis − 1,5 ?",
             "0.5 × 8, then − 1.5.", "kg", 2.5),
            ("Conversion", "60 mm en cm : ÷10.",
             "60 mm in cm: ÷10.", "cm", 6.0),
        ]
        assert round(0.45 + 0.55, 6) == 1.0
        assert round(12 * 5, 6) == 60.0
        assert round(10 + 3 + 10 + 3, 6) == 26.0
        assert round(9.9 - 2.9, 6) == 7.0
        assert round(3 * 1.25, 6) == 3.75
        assert round(0.5 * 8 - 1.5, 6) == 2.5
        assert round(60 / 10, 6) == 6.0
        sp["f"] = [("Je trouve les compléments.", "I find complements."),
                   ("Je résous des problèmes.", "I solve problems."),
                   ("Je convertis les longueurs.", "I convert lengths."),
                   ("Je calcule P et A.", "I compute P and A.")]
    elif S == 34:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Grande dictée", "The great dictation")
        sp["tiges"] = 7
        sp["a_en"] = ("The great dictation: millions, decimals, signed "
                      "numbers — I hear, I write.")
        sp["a_fr"] = ("La grande dictée : millions, décimaux, relatifs "
                      "— j'entends, j'écris.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("J'entends, j'écris : millions, décimaux, "
                       "relatifs.",
                       "I hear, I write: millions, decimals, signed "
                       "numbers.")
        sp["demo"] = 3467030
        assert 3467030 == 3 * 1000000 + 4 * 100000 + 6 * 10000 + 7000 + 30
        sp["demo_cap"] = ("3 467 030 : la plus grande dictée de l'année",
                          "3 467 030: the longest dictation of the year")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("3M + 400 030 =", 3400030),
                       ("2,45 + 1,3 =", 3.75), ("−3 + 5 =", 2.0),
                       ("0,5 + 0,45 =", 0.95), ("opp de 7 =", -7.0),
                       ("2M + 50 000 =", 2050000)]
        assert round(3000000 + 400000 + 30, 6) == 3400030
        assert round(2.45 + 1.3, 6) == 3.75
        assert round(-3 + 5, 6) == 2.0
        assert round(0.5 + 0.45, 6) == 0.95
        assert round(-7, 6) == -7.0
        assert round(2000000 + 50000, 6) == 2050000
        sp["mental"] = ["1M + 2M", "0,5 + 0,5", "−2 + 7",
                        "3,5 × 10", "846 ÷ 2", "1 − 0,25"]
        sp["ans_c"] = [3000000.0, 1.0, 5.0, 35.0, 423.0, 0.75]
        sp["astuce"] = "j'entends, j'écris"
        sp["dictee"] = [("un million", "One million", 1000000),
                        ("moins six", "Minus six", -6),
                        ("trois virgule cinq", "Three point five", 3.5),
                        ("deux millions", "Two million", 2000000)]
        sp["p1"] = dict(chip="Problème 1 · Dictée du marché",
                        q_en="You hear 2,50, 1,25 and 0,25. Total?",
                        q_fr="Tu entends 2,50, 1,25 et 0,25. Total ?",
                        boxes=(2.5, 1, 1, "premier prix"), unite="FCFA")
        sp["p1"]["rows"] = [("2,5 + 1,25 =", 3.75),
                            ("3,75 + 0,25 =", 4.0)]
        assert round(2.5 + 1.25, 6) == 3.75
        assert round(3.75 + 0.25, 6) == 4.0
        sp["aide234"] = [
            "Aide · Help : 3 467 030 : place par place.",
            "Aide · Help : 2,5 + 1,25 + 0,25 = 4.",
            "Aide · Help : −6 : à gauche de zéro.",
        ]
        sp["problemes"] = [
            ("Dictée", "Tu entends 1,5 et 2,5 : total ?",
             "You hear 1.5 and 2.5.", "FCFA", 4.0),
            ("Dictée", "Tu entends −3 puis + 5 : bilan ?",
             "You hear −3 then + 5.", "°C", 2),
            ("Deux étapes", "1M + 500 000, puis − 200 000 ?",
             "1M + 500 000, − 200 000.", "nombre", 1300000),
        ]
        assert round(1.5 + 2.5, 6) == 4.0
        assert -3 + 5 == 2
        assert 1000000 + 500000 - 200000 == 1300000
        sp["defi"] = ("", "+ 0,5", 4.0, 3.5)
        assert round(3.5 + 0.5, 6) == 4.0
        sp["h_t1"] = "1 · Dicte 6 nombres à ta famille."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1M + 2M", 3000000), ("2M + 50 000", 2050000),
                    ("2,45 + 1,3", 3.75), ("−3 + 5", 2),
                    ("0,5 + 0,45", 0.95), ("0 − 7", -7),
                    ("−8 + 16", 8), ("3,5 × 10", 35),
                    ("846 ÷ 2", 423), ("1 − 0,25", 0.75),
                    ("936 ÷ 78", 12), ("0,35 + 0,65", 1.0)]
        sp["h_pb"] = [
            ("Dictée", "Tu entends 1,5 et 2,5 : total ?",
             "You hear 1.5 and 2.5.", "FCFA", 4.0),
            ("Dictée", "Tu entends −3 puis + 5 : bilan ?",
             "You hear −3 then + 5.", "°C", 2),
            ("Deux étapes", "1M + 500 000, puis − 200 000 ?",
             "1M + 500 000, − 200 000.", "nombre", 1300000),
            ("Dictée", "Tu entends 0,45 et 0,55 : total ?",
             "You hear 0.45 and 0.55.", "L", 1.0),
            ("Millions", "5M + 400 000 : quel nombre ?",
             "5M + 400 000: which number?", "nombre", 5400000),
            ("Dictée", "Tu entends 10, je retire 4,25.",
             "You hear 10, take off 4.25.", "L", 5.75),
            ("Relatifs", "−9 + 4 : bilan ?",
             "−9 + 4: balance?", "°C", -5),
            ("Décimaux", "2,45 + 1,55 : total ?",
             "2.45 plus 1.55.", "L", 4.0),
            ("Deux étapes", "0,25 × 6, puis − 0,5 ?",
             "0.25 × 6, then − 0.5.", "L", 1.0),
            ("Millions", "6M + 30 000 : quel nombre ?",
             "6M + 30 000: which number?", "nombre", 6030000),
        ]
        assert round(0.45 + 0.55, 6) == 1.0
        assert 5000000 + 400000 == 5400000
        assert round(10 - 4.25, 6) == 5.75
        assert -9 + 4 == -5
        assert round(2.45 + 1.55, 6) == 4.0
        assert round(0.25 * 6 - 0.5, 6) == 1.0
        assert 6000000 + 30000 == 6030000
        sp["f"] = [("J'écris les millions.", "I write millions."),
                   ("J'écris les décimaux.", "I write decimals."),
                   ("J'écris les relatifs.", "I write signed numbers."),
                   ("Je vérifie chaque nombre.",
                    "I check every number.")]
    elif S == 35:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Bilan final", "Final check-up")
        sp["tiges"] = 7
        sp["a_en"] = ("Final check-up: everything of the year — "
                      "millions, division, decimals, signed, measures.")
        sp["a_fr"] = ("Bilan final : tout ce que tu sais — millions, "
                      "division, décimaux, relatifs, mesures.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Millions, division, décimaux, relatifs, mesures.",
                       "Millions, division, decimals, signed, measures.")
        sp["demo"] = 3467030
        assert 3467030 == 3 * 1000000 + 4 * 100000 + 6 * 10000 + 7000 + 30
        sp["demo_cap"] = ("l'année entière en un nombre",
                          "the whole year in one number")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("3M + 400 030 =", 3400030),
                       ("936 ÷ 78 =", 12.0), ("2,45 + 1,3 =", 3.75),
                       ("−3 + 5 =", 2.0), ("2,5 m en cm =", 250.0),
                       ("A : 5 × 3 =", 15.0)]
        assert round(3000000 + 400000 + 30, 6) == 3400030
        assert round(936 / 78, 6) == 12.0
        assert round(2.45 + 1.3, 6) == 3.75
        assert round(-3 + 5, 6) == 2.0
        assert round(2.5 * 100, 6) == 250.0
        assert round(5 * 3, 6) == 15.0
        sp["mental"] = ["1M + 2M", "846 ÷ 2", "0,5 + 0,45",
                        "−2 + 7", "2,5 × 4", "4 × 4"]
        sp["ans_c"] = [3000000.0, 423.0, 0.95, 5.0, 10.0, 16.0]
        sp["astuce"] = "tout se vérifie au boulier"
        sp["dictee"] = [("trois millions", "Three million", 3000000),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("moins quatre", "Minus four", -4),
                        ("vingt-cinq", "Twenty-five", 25.0)]
        sp["p1"] = dict(chip="Problème 1 · Kiosque",
                        q_en="3 notebooks at 1,25 and 1M + 500 000 in "
                             "savings: total FCFA?",
                        q_fr="3 cahiers à 1,25 et 1M + 500 000 d'épargne : "
                             "total FCFA ?",
                        boxes=(1.25, 3, 3, "cahiers de"), unite="FCFA")
        sp["p1"]["rows"] = [("3 × 1,25 =", 3.75),
                            ("1000000 + 500000 =", 1500000)]
        assert round(3 * 1.25, 6) == 3.75
        assert 1000000 + 500000 == 1500000
        sp["aide234"] = [
            "Aide · Help : 3M + 400 000 + 30 : place par place.",
            "Aide · Help : 2,45 + 1,3 = 3,75.",
            "Aide · Help : −3 + 5 = 2.",
        ]
        sp["problemes"] = [
            ("Millions", "5M + 400 000 : quel nombre ?",
             "5M + 400 000: which number?", "nombre", 5400000),
            ("Décimaux", "10 − 6,45 : reste ?",
             "10 minus 6.45.", "FCFA", 3.55),
            ("Relatifs", "−6 + 10 : bilan ?",
             "−6 + 10: balance?", "°C", 4),
        ]
        assert 5000000 + 400000 == 5400000
        assert round(10 - 6.45, 6) == 3.55
        assert -6 + 10 == 4
        sp["defi"] = ("", "÷ 6", 672, 4032)
        assert 4032 // 6 == 672
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1M + 2M", 3000000), ("846 ÷ 2", 423),
                    ("936 ÷ 78", 12), ("0,5 + 0,45", 0.95),
                    ("−2 + 7", 5), ("2,5 × 4", 10.0),
                    ("4 × 4", 16.0), ("2,45 + 1,3", 3.75),
                    ("1 − 0,25", 0.75), ("P carré 7", 28.0),
                    ("875 ÷ 25", 35), ("0 − 7", -7)]
        sp["h_pb"] = [
            ("Millions", "5M + 400 000 : quel nombre ?",
             "5M + 400 000: which number?", "nombre", 5400000),
            ("Décimaux", "10 − 6,45 : reste ?",
             "10 minus 6.45.", "FCFA", 3.55),
            ("Relatifs", "−6 + 10 : bilan ?",
             "−6 + 10: balance?", "°C", 4),
            ("Division", "855 mangues en 9 paniers : par panier ?",
             "855 mangoes into 9 baskets.", "mangues", 95),
            ("Mesures", "4,5 m en cm : ×100.",
             "4.5 m in cm: ×100.", "cm", 450.0),
            ("Aire", "Rectangle 12 × 5 : aire ?",
             "Rectangle 12 × 5: area?", "m2", 60.0),
            ("Deux étapes", "846 ÷ 2, puis × 3 ?",
             "846 ÷ 2, then × 3.", "perles", 1269),
            ("Fraction", "3/4 heure en décimal ?",
             "3/4 hour as a decimal.", "h", 0.75),
            ("Deux étapes", "2,75 × 4, puis − 5,5 ?",
             "2.75 × 4, then − 5.5.", "m", 5.5),
            ("Millions", "6M + 30 000 : quel nombre ?",
             "6M + 30 000: which number?", "nombre", 6030000),
        ]
        assert 855 // 9 == 95
        assert round(4.5 * 100, 6) == 450.0
        assert round(12 * 5, 6) == 60.0
        assert 846 // 2 * 3 == 1269
        assert round(3 / 4, 6) == 0.75
        assert round(2.75 * 4 - 5.5, 6) == 5.5
        assert 6000000 + 30000 == 6030000
        sp["f"] = None
        sp["f_tag"] = "Bilan final · Final check-up · 1 pt each"
        sp["eval"] = [("1M + 2M", 3000000), ("846 ÷ 2", 423),
                      ("0,5 + 0,45", 0.95), ("−2 + 7", 5),
                      ("2,5 × 4", 10.0), ("4 × 4", 16),
                      ("2,45 + 1,3", 3.75), ("1 − 0,25", 0.75)]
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
        elif "/" in lbl:
            import re as _re
            mm_ = _re.match(r"(\d+)/(\d+)", lbl)
            assert mm_ and round(int(mm_.group(1)) / int(mm_.group(2)),
                                 6) == round(v, 6), lbl
        elif lbl.startswith("P :") or lbl.startswith("P carré"):
            continue
        elif lbl.startswith("A :") or lbl.startswith("A carré"):
            continue
        elif " en " in lbl:
            continue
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
        elif m in ("1 km en m", "1 m en cm", "5 m en cm", "1 cm en mm",
                   "10 mm en cm", "3 km en m"):
            conv = {"1 km en m": 1000.0, "1 m en cm": 100.0,
                    "5 m en cm": 500.0, "1 cm en mm": 10.0,
                    "10 mm en cm": 1.0, "3 km en m": 3000.0}
            assert conv[m] == round(v, 6), m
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
        elif " en " in lbl:
            continue
        elif lbl.startswith("P :") or lbl.startswith("P carré") or \
                lbl.startswith("A :"):
            continue
        else:
            assert False, lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0
    return sp


SEANCES = {S: make_spec(S) for S in (27, 28, 29, 30, 31, 32, 33, 34, 35)}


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
    for S in (27, 28, 29, 30, 31, 32, 33, 34, 35):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
