"""
6e — Modules M6 (S15–17 : ×10/×100/×1000 et ÷10/÷100/÷1000 décimaux)
et M7 (S18–20 : équivalences fractions/décimaux, opérations simples).
Niveau 8 (G7) — EN : IB MYP 2. Même gabarit que M4/M5 : page
gauche A/B/C/F, page droite D/E/Défi/H. Évaluations /8 en S17 et S20.
Pas de soroban (puissances de 10 et fractions = dessins) : bloc A =
chips, bloc B = cartes de calculs ou comparaisons (<, >, =).
Réponses CALCULÉES + asserts transversaux (fval, fractions /a/b).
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
    if S == 15:
        sp["tag"] = "Module 6 · ×10, ×100, ×1000"
        sp["titre"] = ("×10, ×100, ×1000", "×10, ×100, ×1000")
        sp["a_en"] = ("Multiplying by 10, 100, 1000: digits keep their "
                      "order, the comma jumps right.")
        sp["a_fr"] = ("Multiplier par 10, 100, 1000 : les chiffres ne "
                      "changent pas, la virgule saute à droite.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("×10 : la virgule saute 1 place ; ×100 : 2 places.",
                       "×10: the comma jumps 1 place; ×100: 2 places.")
        sp["a_chips"] = ["2,45", "× 10", "= 24,5"]
        sp["demo_cap"] = ("la virgule saute 1 place à droite",
                          "the comma jumps 1 place to the right")
        sp["b_en"] = "Multiply. Watch the comma!"
        sp["b_fr"] = "Multiplie. Attention à la virgule !"
        sp["b_div"] = [("2,45 × 10 =", 24.5), ("3,7 × 10 =", 37.0),
                       ("2,45 × 100 =", 245.0), ("0,58 × 100 =", 58.0),
                       ("1,25 × 1000 =", 1250.0), ("0,4 × 1000 =", 400.0)]
        assert round(2.45 * 10, 6) == 24.5
        assert round(3.7 * 10, 6) == 37.0
        assert round(2.45 * 100, 6) == 245.0
        assert round(0.58 * 100, 6) == 58.0
        assert round(1.25 * 1000, 6) == 1250.0
        assert round(0.4 * 1000, 6) == 400.0
        sp["mental"] = ["3,5 × 10", "0,6 × 10", "2,45 × 100",
                        "0,9 × 100", "1,2 × 1000", "0,25 × 100"]
        sp["ans_c"] = [35.0, 6.0, 245.0, 90.0, 1200.0, 25.0]
        sp["astuce"] = "vers la droite"
        sp["dictee"] = [("deux virgule cinq", "Two point five", 2.5),
                        ("vingt-quatre", "Twenty-four", 24.0),
                        ("un virgule cinq", "One point five", 1.5),
                        ("zero virgule neuf", "Zero point nine", 0.9)]
        sp["p1"] = dict(chip="Problème 1 · Vermicelle",
                        q_en="Each strand is 10 cm. How long in 5? in 12?",
                        q_fr="Chaque brin mesure 10 cm. Combien dans 5 ? "
                             "dans 12 ?",
                        boxes=(10, 5, 12, ""), unite="cm")
        sp["p1"]["rows"] = [("5 × 10 =", 50), ("12 × 10 =", 120)]
        assert 5 * 10 == 50 and 12 * 10 == 120
        sp["aide234"] = [
            "Aide · Help : ×10 : la virgule saute à droite.",
            "Aide · Help : 0,5 × 100 = 50.",
            "Aide · Help : 12 × 10 = 120 : compte les zéros.",
        ]
        sp["problemes"] = [
            ("Puissance de 10", "2,45 m en cm : ×100.",
             "2.45 m in cm: ×100.", "cm", 245.0),
            ("Puissance de 10", "3,7 L en cL : ×100.",
             "3.7 L in cL: ×100.", "cL", 370.0),
            ("Deux étapes", "1,25 × 100, puis ÷ 10 ?",
             "1.25 × 100, then ÷ 10.", "", 12.5),
        ]
        assert round(2.45 * 100, 6) == 245.0
        assert round(3.7 * 100, 6) == 370.0
        assert round(1.25 * 100 / 10, 6) == 12.5
        sp["defi"] = ("", "× 10", 245.0, 24.5)
        assert round(24.5 * 10, 6) == 245.0
        sp["h_t1"] = "1 · Récite ×10, ×100, ×1000 avec la virgule."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3,5 × 10", 35.0), ("0,6 × 10", 6.0),
                    ("2,45 × 100", 245.0), ("0,9 × 100", 90.0),
                    ("1,2 × 1000", 1200.0), ("0,25 × 100", 25.0),
                    ("4,58 × 10", 45.8), ("0,75 × 100", 75.0),
                    ("2,3 × 1000", 2300.0), ("0,08 × 100", 8.0),
                    ("6,5 × 100", 650.0), ("1,45 × 10", 14.5)]
        sp["h_pb"] = [
            ("Puissance de 10", "2,45 m en cm : ×100.",
             "2.45 m in cm: ×100.", "cm", 245.0),
            ("Puissance de 10", "3,7 L en cL : ×100.",
             "3.7 L in cL: ×100.", "cL", 370.0),
            ("Deux étapes", "1,25 × 100, puis ÷ 10 ?",
             "1.25 × 100, then ÷ 10.", "", 12.5),
            ("Puissance de 10", "0,5 m en mm : ×1000.",
             "0.5 m in mm: ×1000.", "mm", 500.0),
            ("Puissance de 10", "5,25 kg en g : ×1000.",
             "5.25 kg in g: ×1000.", "g", 5250.0),
            ("Deux étapes", "2,4 × 100, puis ÷ 1000 ?",
             "2.4 × 100, then ÷ 1000.", "", 0.24),
            ("Puissance de 10", "12 m en cm : ×100.",
             "12 m in cm: ×100.", "cm", 1200.0),
            ("Puissance de 10", "0,75 L en cL : ×100.",
             "0.75 L in cL: ×100.", "cL", 75.0),
            ("Deux étapes", "3,15 × 1000, puis ÷ 100 ?",
             "3.15 × 1000, then ÷ 100.", "", 31.5),
            ("Puissance de 10", "0,9 m en cm : ×100.",
             "0.9 m in cm: ×100.", "cm", 90.0),
        ]
        assert round(0.5 * 1000, 6) == 500.0
        assert round(5.25 * 1000, 6) == 5250.0
        assert round(2.4 * 100 / 1000, 6) == 0.24
        assert round(12 * 100, 6) == 1200.0
        assert round(0.75 * 100, 6) == 75.0
        assert round(3.15 * 1000 / 100, 6) == 31.5
        assert round(0.9 * 100, 6) == 90.0
        sp["f"] = [("Je multiplie par 10, 100, 1000.",
                    "I multiply by 10, 100, 1000."),
                   ("Je déplace la virgule.", "I move the decimal point."),
                   ("Je convertis m en cm, L en cL.",
                    "I convert m to cm, L to cL."),
                   ("Je vérifie avec des zéros.", "I check with zeros.")]
    elif S == 16:
        sp["tag"] = "Module 6 · ×10, ×100, ×1000"
        sp["titre"] = ("÷10, ÷100, ÷1000", "÷10, ÷100, ÷1000")
        sp["a_en"] = ("Dividing by 10, 100, 1000: the comma jumps left. "
                      "It's the reverse of ×.")
        sp["a_fr"] = ("Diviser par 10, 100, 1000 : la virgule saute à "
                      "gauche. C'est l'inverse de ×.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("÷10 : la virgule saute 1 place à gauche.",
                       "÷10: the comma jumps 1 place to the left.")
        sp["a_chips"] = ["245", "÷ 10", "= 24,5"]
        sp["demo_cap"] = ("la virgule saute 1 place à gauche",
                          "the comma jumps 1 place to the left")
        sp["b_en"] = "Divide. Watch the comma!"
        sp["b_fr"] = "Divise. Attention à la virgule !"
        sp["b_div"] = [("245 ÷ 10 =", 24.5), ("37 ÷ 10 =", 3.7),
                       ("245 ÷ 100 =", 2.45), ("58 ÷ 100 =", 0.58),
                       ("1250 ÷ 1000 =", 1.25), ("400 ÷ 1000 =", 0.4)]
        assert round(245 / 10, 6) == 24.5
        assert round(37 / 10, 6) == 3.7
        assert round(245 / 100, 6) == 2.45
        assert round(58 / 100, 6) == 0.58
        assert round(1250 / 1000, 6) == 1.25
        assert round(400 / 1000, 6) == 0.4
        sp["mental"] = ["35 ÷ 10", "6 ÷ 10", "245 ÷ 100",
                        "90 ÷ 100", "1200 ÷ 1000", "25 ÷ 100"]
        sp["ans_c"] = [3.5, 0.6, 2.45, 0.9, 1.2, 0.25]
        sp["astuce"] = "vers la gauche"
        sp["dictee"] = [("deux virgule quatre", "Two point four", 2.4),
                        ("vingt-quatre", "Twenty-four", 24.0),
                        ("un virgule deux", "One point two", 1.2),
                        ("zero virgule huit", "Zero point eight", 0.8)]
        sp["p1"] = dict(chip="Problème 1 · Partage d'eau",
                        q_en="10 cans hold 24.5 L in total. One can?",
                        q_fr="10 bidons contiennent 24,5 L en tout. Un "
                             "bidon ?",
                        boxes=(24.5, 10, 10, "L au total"), unite="L")
        sp["p1"]["rows"] = [("24,5 ÷ 10 =", 2.45),
                            ("24,5 ÷ 5 =", 4.9)]
        assert round(24.5 / 10, 6) == 2.45 and round(24.5 / 5, 6) == 4.9
        sp["aide234"] = [
            "Aide · Help : ÷10 : la virgule saute à gauche.",
            "Aide · Help : 50 ÷ 100 = 0,5.",
            "Aide · Help : 24,5 ÷ 10 = 2,45.",
        ]
        sp["problemes"] = [
            ("Puissance de 10", "245 cm en m : ÷100.",
             "245 cm in m: ÷100.", "m", 2.45),
            ("Puissance de 10", "370 cL en L : ÷100.",
             "370 cL in L: ÷100.", "L", 3.7),
            ("Deux étapes", "1250 ÷ 100, puis × 10 ?",
             "1250 ÷ 100, then × 10.", "", 125.0),
        ]
        assert round(245 / 100, 6) == 2.45
        assert round(370 / 100, 6) == 3.7
        assert round(1250 / 100 * 10, 6) == 125.0
        sp["defi"] = ("", "÷ 10", 24.5, 245.0)
        assert round(245 / 10, 6) == 24.5
        sp["h_t1"] = "1 · Récite ÷10, ÷100, ÷1000 avec la virgule."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("35 ÷ 10", 3.5), ("6 ÷ 10", 0.6),
                    ("245 ÷ 100", 2.45), ("90 ÷ 100", 0.9),
                    ("1200 ÷ 1000", 1.2), ("25 ÷ 100", 0.25),
                    ("45,8 ÷ 10", 4.58), ("75 ÷ 100", 0.75),
                    ("2300 ÷ 1000", 2.3), ("8 ÷ 100", 0.08),
                    ("650 ÷ 100", 6.5), ("14,5 ÷ 10", 1.45)]
        sp["h_pb"] = [
            ("Puissance de 10", "245 cm en m : ÷100.",
             "245 cm in m: ÷100.", "m", 2.45),
            ("Puissance de 10", "370 cL en L : ÷100.",
             "370 cL in L: ÷100.", "L", 3.7),
            ("Deux étapes", "1250 ÷ 100, puis × 10 ?",
             "1250 ÷ 100, then × 10.", "", 125.0),
            ("Puissance de 10", "500 mm en m : ÷1000.",
             "500 mm in m: ÷1000.", "m", 0.5),
            ("Puissance de 10", "5250 g en kg : ÷1000.",
             "5250 g in kg: ÷1000.", "kg", 5.25),
            ("Deux étapes", "240 ÷ 100, puis × 1000 ?",
             "240 ÷ 100, then × 1000.", "", 2400.0),
            ("Puissance de 10", "1200 cm en m : ÷100.",
             "1200 cm in m: ÷100.", "m", 12.0),
            ("Puissance de 10", "75 cL en L : ÷100.",
             "75 cL in L: ÷100.", "L", 0.75),
            ("Deux étapes", "3150 ÷ 100, puis ÷ 10 ?",
             "3150 ÷ 100, then ÷ 10.", "", 3.15),
            ("Puissance de 10", "90 cm en m : ÷100.",
             "90 cm in m: ÷100.", "m", 0.9),
        ]
        assert round(500 / 1000, 6) == 0.5
        assert round(5250 / 1000, 6) == 5.25
        assert round(240 / 100 * 1000, 6) == 2400.0
        assert round(1200 / 100, 6) == 12.0
        assert round(75 / 100, 6) == 0.75
        assert round(3150 / 100 / 10, 6) == 3.15
        assert round(90 / 100, 6) == 0.9
        sp["f"] = [("Je divise par 10, 100, 1000.",
                    "I divide by 10, 100, 1000."),
                   ("Je déplace la virgule à gauche.",
                    "I move the decimal point left."),
                   ("Je convertis cm en m, cL en L.",
                    "I convert cm to m, cL to L."),
                   ("Je vérifie avec l'opération inverse.",
                    "I check with the inverse.")]
    elif S == 17:
        sp["tag"] = "Module 6 · ×10, ×100, ×1000"
        sp["titre"] = ("Le point — puissances de 10",
                       "Review — powers of 10")
        sp["a_en"] = ("Check-up: × and ÷ by 10, 100, 1000 — the comma "
                      "jumps both ways.")
        sp["a_fr"] = ("Bilan : × et ÷ par 10, 100, 1000 — la virgule "
                      "saute des deux côtés.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("La virgule saute : droite pour ×, gauche pour ÷.",
                       "The comma jumps: right for ×, left for ÷.")
        sp["a_chips"] = ["2,45", "× 100", "= 245"]
        sp["demo_cap"] = ("droite pour ×, gauche pour ÷",
                          "right for ×, left for ÷")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("2,45 × 100 =", 245.0), ("245 ÷ 100 =", 2.45),
                       ("3,7 × 10 =", 37.0), ("58 ÷ 1000 =", 0.058),
                       ("0,9 × 100 =", 90.0), ("1250 ÷ 10 =", 125.0)]
        assert round(2.45 * 100, 6) == 245.0
        assert round(245 / 100, 6) == 2.45
        assert round(3.7 * 10, 6) == 37.0
        assert round(58 / 1000, 6) == 0.058
        assert round(0.9 * 100, 6) == 90.0
        assert round(1250 / 10, 6) == 125.0
        sp["mental"] = ["3,5 × 10", "35 ÷ 10", "2,45 × 100",
                        "245 ÷ 100", "1,2 × 1000", "1200 ÷ 1000"]
        sp["ans_c"] = [35.0, 3.5, 245.0, 2.45, 1200.0, 1.2]
        sp["astuce"] = "× droite, ÷ gauche"
        sp["dictee"] = [("trois virgule cinq", "Three point five", 3.5),
                        ("quarante-cinq", "Forty-five", 45.0),
                        ("un virgule deux", "One point two", 1.2),
                        ("deux virgule quatre", "Two point four", 2.4)]
        sp["p1"] = dict(chip="Problème 1 · Ruban",
                        q_en="Each piece is 10 cm. How long in 5? in 12?",
                        q_fr="Chaque morceau mesure 10 cm. Combien dans "
                             "5 ? dans 12 ?",
                        boxes=(10, 5, 12, ""), unite="cm")
        sp["p1"]["rows"] = [("5 × 10 =", 50), ("12 × 10 =", 120)]
        assert 5 * 10 == 50 and 12 * 10 == 120
        sp["aide234"] = [
            "Aide · Help : ×10, puis ÷10 : retour au départ.",
            "Aide · Help : 245 ÷ 100 = 2,45.",
            "Aide · Help : 1,2 × 1000 = 1200.",
        ]
        sp["problemes"] = [
            ("Puissance de 10", "2,45 m en cm : ×100.",
             "2.45 m in cm: ×100.", "cm", 245.0),
            ("Puissance de 10", "245 cm en m : ÷100.",
             "245 cm in m: ÷100.", "m", 2.45),
            ("Deux étapes", "3,7 × 100, puis ÷ 1000 ?",
             "3.7 × 100, then ÷ 1000.", "", 0.37),
        ]
        assert round(2.45 * 100, 6) == 245.0
        assert round(245 / 100, 6) == 2.45
        assert round(3.7 * 100 / 1000, 6) == 0.37
        sp["defi"] = ("", "× 1000", 1200.0, 1.2)
        assert round(1.2 * 1000, 6) == 1200.0
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3,5 × 10", 35.0), ("35 ÷ 10", 3.5),
                    ("2,45 × 100", 245.0), ("245 ÷ 100", 2.45),
                    ("1,2 × 1000", 1200.0), ("1200 ÷ 1000", 1.2),
                    ("0,75 × 100", 75.0), ("75 ÷ 100", 0.75),
                    ("4,58 × 10", 45.8), ("45,8 ÷ 10", 4.58),
                    ("0,08 × 1000", 80.0), ("80 ÷ 1000", 0.08)]
        sp["h_pb"] = [
            ("Puissance de 10", "2,45 m en cm : ×100.",
             "2.45 m in cm: ×100.", "cm", 245.0),
            ("Puissance de 10", "245 cm en m : ÷100.",
             "245 cm in m: ÷100.", "m", 2.45),
            ("Deux étapes", "3,7 × 100, puis ÷ 1000 ?",
             "3.7 × 100, then ÷ 1000.", "", 0.37),
            ("Puissance de 10", "0,5 m en mm : ×1000.",
             "0.5 m in mm: ×1000.", "mm", 500.0),
            ("Puissance de 10", "500 mm en m : ÷1000.",
             "500 mm in m: ÷1000.", "m", 0.5),
            ("Deux étapes", "5,25 × 1000, puis ÷ 100 ?",
             "5.25 × 1000, then ÷ 100.", "", 52.5),
            ("Puissance de 10", "0,9 L en cL : ×100.",
             "0.9 L in cL: ×100.", "cL", 90.0),
            ("Puissance de 10", "90 cL en L : ÷100.",
             "90 cL in L: ÷100.", "L", 0.9),
            ("Deux étapes", "12,5 ÷ 100, puis × 100 ?",
             "12.5 ÷ 100, then × 100.", "", 12.5),
            ("Puissance de 10", "1,45 m en cm : ×100.",
             "1.45 m in cm: ×100.", "cm", 145.0),
        ]
        assert round(0.5 * 1000, 6) == 500.0
        assert round(500 / 1000, 6) == 0.5
        assert round(5.25 * 1000 / 100, 6) == 52.5
        assert round(0.9 * 100, 6) == 90.0
        assert round(90 / 100, 6) == 0.9
        assert round(12.5 / 100 * 100, 6) == 12.5
        assert round(1.45 * 100, 6) == 145.0
        sp["f"] = None
        sp["f_tag"] = "Puissances de 10 · Powers of 10 · 1 pt each"
        sp["eval"] = [("2,45 × 100", 245.0), ("245 ÷ 100", 2.45),
                      ("3,7 × 10", 37.0), ("58 ÷ 1000", 0.058),
                      ("0,9 × 100", 90.0), ("1250 ÷ 10", 125.0),
                      ("1,2 × 1000", 1200.0), ("1200 ÷ 1000", 1.2)]
    elif S == 18:
        sp["tag"] = "Module 7 · Fractions et décimaux"
        sp["titre"] = ("Fractions et décimaux",
                       "Fractions and decimals")
        sp["a_en"] = ("Tenths in two outfits: 1/10 = 0.1. Same number, "
                      "two ways to write it.")
        sp["a_fr"] = ("Les dixièmes ont deux tenues : 1/10 = 0,1. Même "
                      "nombre, deux écritures.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("1/10 = 0,1 ; 1/100 = 0,01 ; 1/2 = 0,5.",
                       "1/10 = 0.1; 1/100 = 0.01; 1/2 = 0.5.")
        sp["a_chips"] = ["3/10", "= 0,3"]
        sp["demo_cap"] = ("3 dixièmes : la même quantité, deux écritures",
                          "3 tenths: same amount, two notations")
        sp["b_en"] = "Write each fraction as a decimal."
        sp["b_fr"] = "Écris chaque fraction en décimal."
        sp["b_div"] = [("3/10 =", 0.3), ("7/10 =", 0.7),
                       ("25/100 =", 0.25), ("5/10 =", 0.5),
                       ("1/2 =", 0.5), ("3/4 =", 0.75)]
        assert round(3 / 10, 6) == 0.3 and round(7 / 10, 6) == 0.7
        assert round(25 / 100, 6) == 0.25 and round(5 / 10, 6) == 0.5
        assert round(1 / 2, 6) == 0.5 and round(3 / 4, 6) == 0.75
        sp["mental"] = ["0,5 + 0,5", "1 − 0,25", "0,75 + 0,25",
                        "1 − 0,5", "0,5 + 0,25", "1 − 0,75"]
        sp["ans_c"] = [1.0, 0.75, 1.0, 0.5, 0.75, 0.25]
        sp["astuce"] = "1/2 = 0,5"
        sp["dictee"] = [("zero virgule trois", "Zero point three", 0.3),
                        ("zero virgule sept", "Zero point seven", 0.7),
                        ("zero virgule quatre",
                         "Zero point four", 0.4),
                        ("zero virgule un", "Zero point one", 0.1)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass is 1/4 L. How much in 4? in 2?",
                        q_fr="Chaque verre contient 1/4 L. Combien dans "
                             "4 ? dans 2 ?",
                        boxes=(0.25, 4, 2, ""), unite="L")
        sp["p1"]["rows"] = [("4 × 1/4 =", 1.0), ("2 × 1/4 =", 0.5)]
        assert round(4 * 0.25, 6) == 1.0 and round(2 * 0.25, 6) == 0.5
        sp["aide234"] = [
            "Aide · Help : 3/10 = 0,3 : trois dixièmes.",
            "Aide · Help : 1/4 = 0,25 : un quart.",
            "Aide · Help : 3/4 = 0,75 : trois quarts.",
        ]
        sp["problemes"] = [
            ("Fraction", "1/2 litre en décimal ?",
             "1/2 litre as a decimal.", "L", 0.5),
            ("Fraction", "3/4 heure en décimal ?",
             "3/4 hour as a decimal.", "h", 0.75),
            ("Deux étapes", "0,5 + 1/4 : total ?",
             "0.5 plus 1/4.", "L", 0.75),
        ]
        assert round(1 / 2, 6) == 0.5
        assert round(3 / 4, 6) == 0.75
        assert round(0.5 + 0.25, 6) == 0.75
        sp["defi"] = ("", "+ 1/2", 1.25, 0.75)
        assert round(0.75 + 0.5, 6) == 1.25
        sp["h_t1"] = "1 · Récite 1/2, 1/4, 1/10 en décimal."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3/10 =", 0.3), ("7/10 =", 0.7),
                    ("25/100 =", 0.25), ("5/10 =", 0.5),
                    ("1/2 =", 0.5), ("3/4 =", 0.75),
                    ("0,5 + 0,5", 1.0), ("1 − 0,25", 0.75),
                    ("0,75 + 0,25", 1.0), ("0,5 + 0,25", 0.75),
                    ("1 − 0,5", 0.5), ("1 − 0,75", 0.25)]
        sp["h_pb"] = [
            ("Fraction", "1/2 litre en décimal ?",
             "1/2 litre as a decimal.", "L", 0.5),
            ("Fraction", "3/4 heure en décimal ?",
             "3/4 hour as a decimal.", "h", 0.75),
            ("Deux étapes", "0,5 + 1/4 : total ?",
             "0.5 plus 1/4.", "L", 0.75),
            ("Fraction", "1/10 mètre en décimal ?",
             "1/10 meter as a decimal.", "m", 0.1),
            ("Fraction", "9/10 kg en décimal ?",
             "9/10 kg as a decimal.", "kg", 0.9),
            ("Deux étapes", "1/4 + 1/4 : total ?",
             "1/4 plus 1/4.", "L", 0.5),
            ("Fraction", "7/100 en décimal ?",
             "7/100 as a decimal.", "", 0.07),
            ("Fraction", "1/2 kg, 2 fois : total ?",
             "1/2 kg, 2 times.", "kg", 1.0),
            ("Deux étapes", "0,75 + 0,25, puis − 1/2 ?",
             "0.75 plus 0.25, minus 1/2.", "L", 0.5),
            ("Fraction", "3/4 + 1/4 : total ?",
             "3/4 plus 1/4.", "L", 1.0),
        ]
        assert round(1 / 10, 6) == 0.1 and round(9 / 10, 6) == 0.9
        assert round(0.25 + 0.25, 6) == 0.5
        assert round(7 / 100, 6) == 0.07
        assert round(0.5 + 0.5, 6) == 1.0
        assert round(0.75 + 0.25 - 0.5, 6) == 0.5
        assert round(0.75 + 0.25, 6) == 1.0
        sp["f"] = [("Je convertis les fractions.",
                    "I convert to decimals."),
                   ("Je connais 1/2 = 0,5.", "I know 1/2 = 0.5."),
                   ("Je connais 1/4 = 0,25.", "I know 1/4 = 0.25."),
                   ("Je connais 1/10 = 0,1.", "I know 1/10 = 0.1.")]
    elif S == 19:
        sp["tag"] = "Module 7 · Fractions et décimaux"
        sp["titre"] = ("Comparer fractions et décimaux",
                       "Comparing fractions and decimals")
        sp["a_en"] = ("To compare, same outfit: turn everything into "
                      "decimals, then read place by place.")
        sp["a_fr"] = ("Pour comparer, même tenue : tout en décimal, puis "
                      "on lit place par place.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("0,5 = 1/2 > 0,4 : place par place.",
                       "0.5 = 1/2 > 0.4: place by place.")
        sp["a_chips"] = ["0,45 < 0,5 = 1/2"]
        sp["demo_cap"] = ("place par place : 4 = 4, puis 5 > 0",
                          "place by place: 4 = 4, then 5 > 0")
        sp["b_en"] = "Write <, > or = ."
        sp["b_fr"] = "Écris <, > ou = ."
        sp["b_div"] = [("0,45 ... 0,5", None), ("0,6 ... 3/5", None),
                       ("0,25 ... 1/2", None), ("0,75 ... 3/4", None),
                       ("0,3 ... 0,30", None), ("0,09 ... 0,1", None)]
        assert 0.45 < 0.5 and 0.6 == 0.6 and 0.25 < 0.5
        assert 0.75 == 0.75 and 0.3 == 0.30 and 0.09 < 0.1
        sp["sym"] = ["<", "=", "<", "=", "=", "<"]
        sp["mental"] = ["0,2 + 0,8", "1 − 0,3", "0,45 + 0,55",
                        "1 − 0,45", "0,5 + 0,5", "1 − 0,09"]
        sp["ans_c"] = [1.0, 0.7, 1.0, 0.55, 1.0, 0.91]
        sp["astuce"] = "place par place"
        sp["dictee"] = [("zero virgule quatre", "Zero point four", 0.4),
                        ("zero virgule cinq", "Zero point five", 0.5),
                        ("zero virgule six", "Zero point six", 0.6),
                        ("zero virgule neuf", "Zero point nine", 0.9)]
        sp["p1"] = dict(chip="Problème 1 · Jus d'orange",
                        q_en="Fati drinks 0.5 L, Ali 1/2 L. Who drinks "
                             "more?",
                        q_fr="Fati boit 0,5 L, Ali boit 1/2 L. Qui boit "
                             "plus ?",
                        compare=("0,5 L", "1/2 L", "="),
                        unite="")
        sp["p1"]["rows"] = [("0,5 =", 0.5), ("1/2 =", 0.5)]
        assert round(0.5, 6) == 0.5 and round(1 / 2, 6) == 0.5
        sp["aide234"] = [
            "Aide · Help : 0,45 < 0,5 : place par place.",
            "Aide · Help : 3/5 = 0,6.",
            "Aide · Help : 0,09 < 0,1 : les centièmes !",
        ]
        sp["problemes"] = [
            ("Comparer", "0,8 ou 3/4 : le plus grand ?",
             "0.8 or 3/4: the bigger?", "", 0.8),
            ("Comparer", "0,25 ou 1/2 : le plus grand ?",
             "0.25 or 1/2: the bigger?", "", 0.5),
            ("Comparer", "0,09 ou 0,1 : le plus grand ?",
             "0.09 or 0.1: the bigger?", "", 0.1),
        ]
        assert 0.8 > 0.75 and 0.5 > 0.25 and 0.1 > 0.09
        sp["defi"] = ("", "− 0,05", 0.45, 0.5)
        assert round(0.5 - 0.05, 6) == 0.45
        sp["h_t1"] = "1 · Classe 0,2 ; 1/2 ; 0,45."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,2 + 0,8", 1.0), ("1 − 0,3", 0.7),
                    ("0,45 + 0,55", 1.0), ("1 − 0,45", 0.55),
                    ("0,5 + 0,5", 1.0), ("1 − 0,09", 0.91),
                    ("0,3 + 0,7", 1.0), ("1 − 0,55", 0.45),
                    ("0,25 + 0,75", 1.0), ("1 − 0,2", 0.8),
                    ("0,6 + 0,4", 1.0), ("1 − 0,8", 0.2)]
        sp["h_pb"] = [
            ("Comparer", "0,8 ou 3/4 : le plus grand ?",
             "0.8 or 3/4: the bigger?", "", 0.8),
            ("Comparer", "0,25 ou 1/2 : le plus grand ?",
             "0.25 or 1/2: the bigger?", "", 0.5),
            ("Comparer", "0,09 ou 0,1 : le plus grand ?",
             "0.09 or 0.1: the bigger?", "", 0.1),
            ("Comparer", "0,7 ou 7/10 : égal ou pas ?",
             "0.7 or 7/10: equal?", "", 0.7),
            ("Comparer", "0,35 ou 0,4 : le plus grand ?",
             "0.35 or 0.4: the bigger?", "", 0.4),
            ("Comparer", "0,05 ou 1/2 : le plus grand ?",
             "0.05 or 1/2: the bigger?", "", 0.5),
            ("Deux étapes", "0,5 + 0,45 : total ?",
             "0.5 plus 0.45.", "L", 0.95),
            ("Deux étapes", "1 − 0,25, puis − 0,25 ?",
             "1 minus 0.25, minus 0.25.", "L", 0.5),
            ("Comparer", "0,99 ou 1 : le plus grand ?",
             "0.99 or 1: the bigger?", "", 1.0),
            ("Deux étapes", "0,75 + 0,2 : total ?",
             "0.75 plus 0.2.", "L", 0.95),
        ]
        assert 0.7 == 0.7 and 0.4 > 0.35 and 0.5 > 0.05
        assert round(0.5 + 0.45, 6) == 0.95
        assert round(1 - 0.25 - 0.25, 6) == 0.5
        assert 1.0 > 0.99
        assert round(0.75 + 0.2, 6) == 0.95
        sp["f"] = [("Je compare fractions et décimaux.",
                    "I compare fractions and decimals."),
                   ("Je convertis avant de comparer.",
                    "I convert before comparing."),
                   ("Je lis place par place.", "I read place by place."),
                   ("Je range les décimaux.", "I order decimals.")]
    elif S == 20:
        sp["tag"] = "Module 7 · Fractions et décimaux"
        sp["titre"] = ("Le point — fractions et décimaux",
                       "Review — fractions and decimals")
        sp["a_en"] = ("Check-up: convert, compare, add, subtract.")
        sp["a_fr"] = ("Bilan : convertir, comparer, additionner, "
                      "soustraire.")
        sp["e_en"] = ("Draw a sketch for each problem, then write "
                      "the answer.")
        sp["e_fr"] = ("Dessine un schéma pour chaque problème, puis "
                      "écris la réponse.")
        sp["ligne"] = ("Même nombre, deux écritures : 1/2 = 0,5.",
                       "Same number, two notations: 1/2 = 0.5.")
        sp["a_chips"] = ["1/2", "= 0,5"]
        sp["demo_cap"] = ("deux écritures, un seul nombre",
                          "two notations, one number")
        sp["b_en"] = "Complete each one."
        sp["b_fr"] = "Complète chaque calcul."
        sp["b_div"] = [("1/2 =", 0.5), ("3/4 =", 0.75),
                       ("0,25 ... 1/2", None), ("0,5 + 1/4 =", 0.75),
                       ("1 − 3/4 =", 0.25), ("25/100 =", 0.25)]
        assert round(1 / 2, 6) == 0.5 and round(3 / 4, 6) == 0.75
        assert 0.25 < 0.5 and round(0.5 + 0.25, 6) == 0.75
        assert round(1 - 0.75, 6) == 0.25
        assert round(25 / 100, 6) == 0.25
        sp["sym"] = ["<"]
        sp["mental"] = ["0,5 + 0,25", "1 − 0,5", "0,25 + 0,25",
                        "1 − 0,25", "0,75 + 0,25", "1 − 0,1"]
        sp["ans_c"] = [0.75, 0.5, 0.5, 0.75, 1.0, 0.9]
        sp["astuce"] = "1/2 = 0,5"
        sp["dictee"] = [("zero virgule cinq", "Zero point five", 0.5),
                        ("zero virgule deux", "Zero point two", 0.2),
                        ("zero virgule quatre", "Zero point four", 0.4),
                        ("un virgule un", "One point one", 1.1)]
        sp["p1"] = dict(chip="Problème 1 · Verres de jus",
                        q_en="Each glass is 1/4 L. How much in 2? in 4?",
                        q_fr="Chaque verre contient 1/4 L. Combien dans "
                             "2 ? dans 4 ?",
                        boxes=(0.25, 2, 4, ""), unite="L")
        sp["p1"]["rows"] = [("2 × 1/4 =", 0.5), ("4 × 1/4 =", 1.0)]
        assert round(2 * 0.25, 6) == 0.5 and round(4 * 0.25, 6) == 1.0
        sp["aide234"] = [
            "Aide · Help : 1/2 = 0,5.",
            "Aide · Help : 1 − 3/4 = 1/4 = 0,25.",
            "Aide · Help : 4 × 1/4 = 1.",
        ]
        sp["problemes"] = [
            ("Fraction", "3/4 litre en décimal ?",
             "3/4 litre as a decimal.", "L", 0.75),
            ("Comparer", "0,4 ou 1/2 : le plus grand ?",
             "0.4 or 1/2: the bigger?", "", 0.5),
            ("Deux étapes", "0,5 + 1/4, puis − 1/2 ?",
             "0.5 plus 1/4, minus 1/2.", "L", 0.25),
        ]
        assert round(3 / 4, 6) == 0.75
        assert 0.5 > 0.4
        assert round(0.5 + 0.25 - 0.5, 6) == 0.25
        sp["defi"] = ("", "− 1/4", 0.25, 0.5)
        assert round(0.5 - 0.25, 6) == 0.25
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("0,5 + 0,25", 0.75), ("1 − 0,5", 0.5),
                    ("0,25 + 0,25", 0.5), ("1 − 0,25", 0.75),
                    ("0,75 + 0,25", 1.0), ("1 − 0,1", 0.9),
                    ("3/4 =", 0.75), ("1/2 =", 0.5),
                    ("1/4 =", 0.25), ("1/10 =", 0.1),
                    ("9/10 =", 0.9), ("7/10 =", 0.7)]
        sp["h_pb"] = [
            ("Fraction", "3/4 litre en décimal ?",
             "3/4 litre as a decimal.", "L", 0.75),
            ("Comparer", "0,4 ou 1/2 : le plus grand ?",
             "0.4 or 1/2: the bigger?", "", 0.5),
            ("Deux étapes", "0,5 + 1/4, puis − 1/2 ?",
             "0.5 plus 1/4, minus 1/2.", "L", 0.25),
            ("Fraction", "1/4 heure en décimal ?",
             "1/4 hour as a decimal.", "h", 0.25),
            ("Comparer", "0,09 ou 1/10 : le plus grand ?",
             "0.09 or 1/10: the bigger?", "", 0.1),
            ("Deux étapes", "0,25 + 0,25, puis + 0,5 ?",
             "0.25 + 0.25, then + 0.5.", "L", 1.0),
            ("Fraction", "9/10 kg en décimal ?",
             "9/10 kg as a decimal.", "kg", 0.9),
            ("Comparer", "0,85 ou 3/4 : le plus grand ?",
             "0.85 or 3/4: the bigger?", "", 0.85),
            ("Deux étapes", "1 − 1/4, puis − 1/4 ?",
             "1 minus 1/4, minus 1/4.", "L", 0.5),
            ("Fraction", "1/2 m, 2 fois : total ?",
             "1/2 m, 2 times.", "m", 1.0),
        ]
        assert round(1 / 4, 6) == 0.25
        assert 0.1 > 0.09
        assert round(0.25 + 0.25 + 0.5, 6) == 1.0
        assert round(9 / 10, 6) == 0.9
        assert 0.85 > 0.75
        assert round(1 - 0.25 - 0.25, 6) == 0.5
        assert round(0.5 + 0.5, 6) == 1.0
        sp["f"] = None
        sp["f_tag"] = "Fractions et décimaux · Fractions & decimals · 1 pt each"
        sp["eval"] = [("1/2 =", 0.5), ("3/4 =", 0.75),
                      ("1/10 =", 0.1), ("25/100 =", 0.25),
                      ("0,5 + 0,25", 0.75), ("1 − 0,75", 0.25),
                      ("0,25 + 0,25", 0.5), ("1 − 0,1", 0.9)]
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
        elif "/" in lbl and "=" in lbl:
            import re as _re
            mm_ = _re.match(r"(\d+)/(\d+)", lbl)
            assert mm_ and round(int(mm_.group(1)) / int(mm_.group(2)),
                                 6) == round(v, 6), lbl
        else:
            assert False, lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, (int, float)) and _a > 0
    return sp


SEANCES = {S: make_spec(S) for S in (15, 16, 17, 18, 19, 20)}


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
    cx = x0
    for s_ in sp["a_chips"]:
        w = tw(s_, "Nunito-ExtraBold", 13) + 6 * mm
        rrect(c, cx, y - 9.0 * mm, w, 9.0 * mm, 2, fill=ACC_P)
        text(c, cx + w / 2, y - 6.3 * mm, s_, "Nunito-ExtraBold", 13,
             INK, align="c")
        cx += w + 3 * mm
    assert cx - 3 * mm <= x1 - 4 * mm, f"chips A S{sp['S']}"
    y -= 12.6 * mm
    assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap A"
    text(c, x0 + largeur / 2, y - 4.6 * mm, sp["demo_cap"][0],
         "Nunito-Bold", 10, OAK_DARK, align="c")
    text(c, x0 + largeur / 2, y - 8.6 * mm, sp["demo_cap"][1],
         "Nunito", 8.8, MUTED, align="c")
    y -= 11.0 * mm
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
    for S in (15, 16, 17, 18, 19, 20):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
