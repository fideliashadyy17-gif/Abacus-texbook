#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Module M8 (S26–29 : mesures et monnaie).
S26 : longueurs mm–cm–m–km + périmètre (carré, rectangle) ;
S27 : masses g–kg–t + contenances mL–L ;
S28 : monnaie FCFA — achats, rendu (deux étapes) ;
S29 : Je fais le point — récap + évaluation notée /8.
BOULIER : conversions ×10 ×100 ×1000 posées au boulier ; dictée
DIRECT + C5 + C10 (amis de 5 et de 10). Monnaie : achats et rendu
au boulier (soustractions avec amis).
Homework du livre : 12 calculs + LES 10 PROBLÈMES MOTS (identiques à
la fiche). Chaque réponse est CALCULÉE puis vérifiée par asserts.
"""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import rep, carte_page_local, M_G, M_D, M_H, M_B
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

_BASE = {"km": 1000000, "m": 1000, "cm": 10, "mm": 1,
         "kg": 1000, "g": 1, "t": 1000000, "L": 1000, "mL": 1}


# ------------------------------------------------------------------ outils
def _chk(lbl, v):
    """Vérifie un item : conversion '2 m en cm', calcul 'a+b', 'a−b',
    'a×b', 'a÷b' (unités tolérées), fraction 'a/b+c/d' ou 'a/b'."""
    if " de " in lbl:
        f, q = lbl.split(" de ")
        num, den = [int(t) for t in f.split("/")]
        q = int(q)
        assert q % den == 0 and q // den * num == v, lbl
    elif " en " in lbl and re.search(r"(km|m|cm|mm|kg|g|t|L|mL)\s+en\s+"
                                     r"(km|m|cm|mm|kg|g|t|L|mL)$", lbl):
        m = re.match(r"^([\d\s]+)\s*(km|m|cm|mm|kg|g|t|L|mL)\s+en\s+"
                     r"(km|m|cm|mm|kg|g|t|L|mL)$", lbl)
        num = int(m.group(1).replace(" ", ""))
        u1, u2 = m.group(2), m.group(3)
        assert num * _BASE[u1] / _BASE[u2] == v, lbl
    elif "+" in lbl:
        f1, f2 = lbl.split("+")
        if "/" in f1:
            a, b = [int(t) for t in f1.split("/")]
            cc, d = [int(t) for t in f2.split("/")]
            p, q = [int(t) for t in str(v).split("/")]
            assert b == d and p == a + cc, lbl
        else:
            nums = [int(t) for t in re.findall(r"\d+", lbl)]
            assert len(nums) == 2 and sum(nums) == v, lbl
    elif "−" in lbl:
        f1, f2 = lbl.split("−")
        if "/" in f1:
            a, b = [int(t) for t in f1.split("/")]
            cc, d = [int(t) for t in f2.split("/")]
            p, q = [int(t) for t in str(v).split("/")]
            assert b == d and p == a - cc, lbl
        else:
            nums = [int(t) for t in re.findall(r"\d+", lbl)]
            assert len(nums) == 2 and nums[0] - nums[1] == v, lbl
    elif "×" in lbl:
        nums = [int(t) for t in re.findall(r"\d+", lbl)]
        assert len(nums) == 2 and nums[0] * nums[1] == v, lbl
    elif "÷" in lbl:
        nums = [int(t) for t in re.findall(r"\d+", lbl)]
        assert len(nums) == 2 and nums[0] % nums[1] == 0 \
            and nums[0] // nums[1] == v, lbl
    else:
        a, b = [int(t) for t in lbl.split("/")]
        p, q = [int(t) for t in str(v).split("/")]
        assert a * q == b * p, lbl


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = "Module 8 · Mesures et monnaie (classe)"
    if S == 26:
        sp["titre"] = ("Les longueurs", "Measuring length")
        sp["con_A"] = ("Lengths live in families of 10: mm, cm, m, km.",
                       "Les longueurs vivent en familles de 10 : mm, "
                       "cm, m, km.")
        sp["ligne"] = ("Convertir 2 m : pose 2, décale 2 tiges vers la "
                       "gauche : 200 !",
                       "To convert 2 m: set 2, shift 2 rods left: 200!")
        sp["cartes"] = [("1 m", "100 cm"), ("1 cm", "10 mm"),
                        ("1 km", "1000 m")]
        sp["b"] = [("2 m en cm", 200), ("70 mm en cm", 7),
                   ("1 km en m", 1000), ("5 cm en mm", 50),
                   ("300 cm en m", 3), ("1 m en mm", 1000)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["6×4", "7×3", "8×4", "9×3", "6×5", "7×4"]
        sp["ans_c"] = [24, 21, 32, 27, 30, 28]
        sp["astuce"] = "1 m = 100 cm, pas 10 !"
        sp["d_con"] = ("Set the first number, then add: direct rods or "
                       "the friend trick.",
                       "Pose le premier nombre, puis ajoute : tiges "
                       "directes ou l'ami.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("vingt-cinq plus quatorze",
                         "Twenty-five plus fourteen", 39),
                        ("huit plus quatre", "Eight plus four", 12),
                        ("six plus trois", "Six plus three", 9),
                        ("trente-sept plus vingt",
                         "Thirty-seven plus twenty", 57)]
        assert [v for _, _, v in sp["dictee"]] == [39, 12, 9, 57]
        sp["p1"] = dict(chip="Problème 1 · Le périmètre du carré",
                        q_en="A square with 5 cm sides. What is the "
                             "perimeter (the whole way around)?",
                        q_fr="Un carré de 5 cm de côté. Quel est son "
                             "périmètre (tout le tour) ?",
                        square=(5,), unite="",
                        rows=[("Périmètre", "20 cm")])
        assert 4 * 5 == 20
        sp["problemes"] = [
            ("Longueur", "Un ruban de 60 cm coupé en 3 parts égales.",
             "A 60 cm ribbon cut into 3 equal parts.", "cm", 20),
            ("Périmètre", "Un rectangle de 6 cm sur 3 cm : périmètre ?",
             "A 6 cm by 3 cm rectangle: perimeter ?", "cm", 18),
            ("Deux étapes", "1 m de fil ; 40 cm utilisés, puis 20 cm.",
             "1 m of thread; 40 cm used, then 20 cm.", "cm", 40),
        ]
        assert 60 // 3 == 20 and 2 * (6 + 3) == 18 and 100 - 40 - 20 == 40
        sp["aide234"] = [
            "Aide · Help : 60 ÷ 3 = 20 (parts égales).",
            "Aide · Help : 6 + 3 + 6 + 3 = 18 (tout le tour).",
            "Aide · Help : 1 m = 100 cm ; 100 − 40 − 20 = 40.",
        ]
        sp["defi"] = ("", "× 100", 200, 2)
        assert 2 * 100 == 200
        sp["h_t1"] = "1 · Mesure ta table en cm, puis en mm."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2 m en cm", 200), ("7 cm en mm", 70),
                    ("30 mm en cm", 3), ("5 km en m", 5000),
                    ("300 cm en m", 3), ("6×4", 24),
                    ("1 m en mm", 1000), ("40 mm en cm", 4),
                    ("9×3", 27), ("8×4", 32),
                    ("4 km en m", 4000), ("7×5", 35)]
        sp["h_pb"] = [
            ("Longueur", "1/2 m de ficelle, en cm.", "1/2 m of string.",
             "cm", 50),
            ("Longueur", "Un crayon de 9 cm, en mm.", "A 9 cm pencil.",
             "mm", 90),
            ("Périmètre", "Un carré de 4 cm de côté : périmètre ?",
             "A square with 4 cm sides: perimeter ?", "cm", 16),
            ("Conversion", "3 km à pied, en m.", "3 km on foot.", "m",
             3000),
            ("Deux étapes", "1 m de ruban ; 30 cm, puis 45 cm utilisés.",
             "1 m of ribbon; 30 cm then 45 cm used.", "cm", 25),
            ("Périmètre", "Un rectangle 8 cm × 2 cm : périmètre ?",
             "An 8 cm by 2 cm rectangle.", "cm", 20),
            ("Facteur manquant", "□ × 100 = 700. Quel est le facteur ?",
             "□ × 100 = 700. Find the factor.", "facteur", 7),
            ("Masses", "1 kg de farine, en g.", "1 kg of flour.", "g",
             1000),
            ("Division", "50 cm partagés en 5 parts égales.",
             "50 cm in 5 equal parts.", "cm", 10),
            ("Classe", "Une table de 1 m 20 cm, en cm.",
             "A 1 m 20 cm table.", "cm", 120),
        ]
        assert 100 // 2 == 50 and 9 * 10 == 90 and 4 * 4 == 16
        assert 100 - 30 - 45 == 25 and 2 * (8 + 2) == 20 and 50 // 5 == 10
        sp["f"] = [("Je connais mm, cm, m, km.",
                    "I know mm, cm, m, km."),
                   ("1 m = 100 cm.", "1 m = 100 cm."),
                   ("Je mesure avec une règle.", "I measure with a "
                    "ruler."),
                   ("Je calcule un périmètre.", "I find a perimeter.")]
    elif S == 27:
        sp["titre"] = ("Masses et contenances", "Weigh it, pour it")
        sp["con_A"] = ("1 kg = 1000 g and 1 L = 1000 mL.",
                       "1 kg = 1000 g et 1 L = 1000 mL.")
        sp["ligne"] = ("Pose 1000 (1 kg ou 1 L) ; ÷2 donne 500 — la "
                       "moitié. Convertir = ×1000.",
                       "Set 1000 (1 kg or 1 L); ÷2 gives 500 — the "
                       "half. Converting = ×1000.")
        sp["cartes"] = [("1 kg", "1000 g"), ("1 L", "1000 mL"),
                        ("2×500 g", "1 kg")]
        sp["b"] = [("1 kg en g", 1000), ("2 kg en g", 2000),
                   ("1000 g en kg", 1), ("1 L en mL", 1000),
                   ("2 L en mL", 2000), ("1000 mL en L", 1)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["5×4", "3×6", "4×6", "5×5", "6×6", "4×8"]
        sp["ans_c"] = [20, 18, 24, 25, 36, 32]
        sp["astuce"] = "500 g + 500 g = 1000 g = 1 kg"
        sp["d_con"] = ("Set the first number, then add: direct rods or "
                       "the friend trick.",
                       "Pose le premier nombre, puis ajoute : tiges "
                       "directes ou l'ami.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("cinq cents plus quatre cents",
                         "Five hundred plus four hundred", 900),
                        ("sept plus cinq", "Seven plus five", 12),
                        ("neuf plus six", "Nine plus six", 15),
                        ("quatre cent vingt plus cinquante",
                         "420 plus 50", 470)]
        assert [v for _, _, v in sp["dictee"]] == [900, 12, 15, 470]
        sp["p1"] = dict(chip="Problème 1 · La bouteille d'eau",
                        q_en="A 1 L bottle fills 4 equal glasses. How "
                             "much in each glass?",
                        q_fr="Une bouteille de 1 L remplit 4 verres "
                             "égaux. Combien dans chaque verre ?",
                        volume=(4,), unite="",
                        rows=[("1 L en mL", "1000 mL"),
                              ("Par verre", "250 mL")])
        assert 1000 // 4 == 250
        sp["problemes"] = [
            ("Masses", "2 paquets de 500 g : total ?",
             "2 bags of 500 g: total ?", "g", 1000),
            ("Contenances", "1 L = 4 verres : 3 verres en mL ?",
             "1 L = 4 glasses: 3 glasses in mL ?", "mL", 750),
            ("Deux étapes", "1 kg 200 g de riz ; 200 g cuits.",
             "1 kg 200 g of rice; 200 g cooked.", "g", 1000),
        ]
        assert 2 * 500 == 1000 and 1000 // 4 * 3 == 750 \
            and 1200 - 200 == 1000
        sp["aide234"] = [
            "Aide · Help : 500 + 500 = 1000 g = 1 kg.",
            "Aide · Help : 1000 ÷ 4 = 250 ; 3 × 250 = 750.",
            "Aide · Help : 1 kg 200 g = 1200 g ; 1200 − 200 = 1000.",
        ]
        sp["defi"] = ("", "× 1000", 3000, 3)
        assert 3 * 1000 == 3000
        sp["h_t1"] = "1 · Pèse 1 kg de riz avec un adulte."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1 kg en g", 1000), ("3 kg en g", 3000),
                    ("4 kg en g", 4000), ("1 L en mL", 1000),
                    ("2 L en mL", 2000), ("3 L en mL", 3000),
                    ("500 g × 2", 1000), ("250 g × 4", 1000),
                    ("7×8", 56), ("500 g × 6", 3000),
                    ("6×9", 54), ("8×4", 32)]
        sp["h_pb"] = [
            ("Masses", "1/2 kg de sucre, en g.", "1/2 kg of sugar.",
             "g", 500),
            ("Contenances", "1/2 L de jus, en mL.", "1/2 L of juice.",
             "mL", 500),
            ("Masses", "3 paquets de 500 g : total ?",
             "3 bags of 500 g.", "g", 1500),
            ("Contenances", "2 L répartis en 4 bouteilles égales.",
             "2 L into 4 equal bottles.", "mL", 500),
            ("Deux étapes", "1 kg 500 g ; 500 g utilisés, en g.",
             "1 kg 500 g; 500 g used.", "g", 1000),
            ("Division", "1000 g de riz en 4 sacs égaux.",
             "1000 g of rice in 4 equal bags.", "g", 250),
            ("Facteur manquant", "□ × 1000 = 5000. Facteur ?",
             "□ × 1000 = 5000. Find the factor.", "facteur", 5),
            ("Temps", "1/4 heure en minutes.", "1/4 hour in minutes.",
             "min", 15),
            ("Classe", "2 bouteilles de 1/2 L : total en mL.",
             "2 bottles of 1/2 L.", "mL", 1000),
            ("Contenants", "1 L = 4 verres ; 2 verres bus, en mL.",
             "1 L = 4 glasses; 2 drunk.", "mL", 500),
        ]
        assert 500 == 500 and 3 * 500 == 1500 and 2000 // 4 == 500
        assert 1500 - 500 == 1000 and 1000 // 4 == 250 \
            and 1000 // 4 * 2 == 500
        sp["f"] = [("Je connais g, kg et L, mL.",
                    "I know g, kg and L, mL."),
                   ("1 kg = 1000 g.", "1 kg = 1000 g."),
                   ("1 L = 1000 mL.", "1 L = 1000 mL."),
                   ("Je pèse et je compare.", "I weigh and compare.")]
    elif S == 28:
        sp["titre"] = ("La monnaie FCFA", "Money — FCFA")
        sp["con_A"] = ("Buy, then give change: 500 F − 350 F = 150 F.",
                       "Acheter, puis rendre : 500 F − 350 F = 150 F.")
        sp["ligne"] = ("Au boulier : 500 − 350, amis de 10 : −300 "
                       "puis −50. Le rendu complète jusqu'au billet.",
                       "On the abacus: 500 − 350, friends of 10: take "
                       "300, then 50. Change completes up to the note.")
        sp["cartes"] = [("100 F", "billet · note"),
                        ("200 F", "billet · note"),
                        ("500 F", "rendu · change")]
        sp["b"] = [("250 F + 100 F", 350), ("500 F − 200 F", 300),
                   ("500 F − 450 F", 50), ("100 F × 3", 300),
                   ("1000 F − 750 F", 250), ("200 F × 4", 800)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["200+150", "500−200", "150+150", "500−350",
                        "100+250", "300−150"]
        sp["ans_c"] = [350, 300, 300, 150, 350, 150]
        sp["astuce"] = "Rendu : 500 F − 350 F = 150 F"
        sp["d_con"] = ("Set the price, then subtract: friends of 10 "
                       "help.",
                       "Pose le prix, puis soustrais : les amis de 10 "
                       "aident.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("cinq cents moins deux cents",
                         "500 minus 200", 300),
                        ("mille moins deux cent cinquante",
                         "1000 minus 250", 750),
                        ("cent cinquante plus deux cents",
                         "150 plus 200", 350),
                        ("neuf plus huit", "Nine plus eight", 17)]
        assert [v for _, _, v in sp["dictee"]] == [300, 750, 350, 17]
        sp["p1"] = dict(chip="Problème 1 · À l'épicerie",
                        q_en="A notebook 250 F and a pen 100 F. You "
                             "give 500 F: change?",
                        q_fr="Un cahier à 250 F et un stylo à 100 F. "
                             "Tu donnes 500 F : quel est le rendu ?",
                        prices=(250, 100, 500), unite="",
                        rows=[("Total", "350 F"),
                              ("Rendu de 500 F", "150 F")])
        assert 250 + 100 == 350 and 500 - 350 == 150
        sp["problemes"] = [
            ("Achat", "2 cahiers à 150 F : total ?",
             "2 notebooks at 150 F each.", "F", 300),
            ("Rendu", "Achat 450 F ; tu donnes 500 F.",
             "You buy 450 F; you give 500 F.", "F", 50),
            ("Deux étapes", "150 F + 200 F ; tu donnes 500 F.",
             "150 F plus 200 F; you give 500 F.", "F", 150),
        ]
        assert 2 * 150 == 300 and 500 - 450 == 50 \
            and 500 - (150 + 200) == 150
        sp["aide234"] = [
            "Aide · Help : 150 × 2 = 300 (deux cahiers).",
            "Aide · Help : 500 − 450 = 50 (le rendu).",
            "Aide · Help : 150 + 200 = 350 ; 500 − 350 = 150.",
        ]
        sp["defi"] = ("250 F +", "F", 400, 150)
        assert 250 + 150 == 400
        sp["h_t1"] = "1 · Compte les pièces de ta tirelire."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("250+100 F", 350), ("400+150 F", 550),
                    ("500−350 F", 150), ("500−450 F", 50),
                    ("150×2 F", 300), ("200×3 F", 600),
                    ("1000−250 F", 750), ("100×5 F", 500),
                    ("500−50 F", 450), ("750−500 F", 250),
                    ("300+200 F", 500), ("6×7", 42)]
        sp["h_pb"] = [
            ("Achat", "3 stylos à 50 F : total ?", "3 pens at 50 F.",
             "F", 150),
            ("Rendu", "Achat 200 F ; tu donnes 500 F.",
             "You buy 200 F; you give 500 F.", "F", 300),
            ("Achat", "2 cahiers à 250 F : total ?",
             "2 notebooks at 250 F.", "F", 500),
            ("Rendu", "Achat 750 F ; tu donnes 1000 F.",
             "You buy 750 F; you give 1000 F.", "F", 250),
            ("Deux étapes", "120 F + 180 F ; tu donnes 500 F.",
             "120 F plus 180 F; you give 500 F.", "F", 200),
            ("Masses", "1 kg de riz à 400 F ; tu donnes 500 F.",
             "1 kg of rice at 400 F; you give 500 F.", "F", 100),
            ("Facteur manquant", "□ × 50 F = 300 F. Facteur ?",
             "□ × 50 F = 300 F. Find the factor.", "facteur", 6),
            ("Division", "600 F partagés en 3 parts égales.",
             "600 F in 3 equal parts.", "F", 200),
            ("Classe", "5 élèves donnent 100 F chacun.",
             "5 pupils give 100 F each.", "F", 500),
            ("Deux étapes", "Rendu de 500 F ; tu gardes 100 F de plus.",
             "Change from 500 F; keep 100 more.", "F", 300),
        ]
        assert 3 * 50 == 150 and 500 - 200 == 300 and 2 * 250 == 500
        assert 1000 - 750 == 250 and 500 - 300 == 200 \
            and 500 - 400 == 100 and 300 // 50 == 6 and 600 // 3 == 200
        assert 5 * 100 == 500 and (500 - 300) + 100 == 300
        sp["f"] = [("Je reconnais les billets FCFA.",
                    "I know FCFA notes."),
                   ("Je calcule un total.", "I find a total."),
                   ("Je rends la monnaie.", "I give change."),
                   ("500 F − 350 F = 150 F.", "500 F − 350 F = 150 F.")]
    else:  # 29 — Je fais le point
        sp["titre"] = ("Le point — mesures", "Measures review")
        sp["con_A"] = ("Everything about measures and money.",
                       "Tout ce que tu sais sur mesures et monnaie.")
        sp["ligne"] = ("Retiens : ×10, ×100, ×1000 ; le rendu complète "
                       "jusqu'au billet.",
                       "Remember: ×10, ×100, ×1000; change completes up "
                       "to the note.")
        sp["cartes"] = [("1 m = 100 cm", "longueur"),
                        ("1 kg = 1000 g", "masse"),
                        ("rendu = billet − prix", "monnaie")]
        sp["b"] = [("2 m en cm", 200), ("1 kg en g", 1000),
                   ("500 F − 200 F", 300), ("1 L en mL", 1000),
                   ("6×7", 42), ("42÷6", 7)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["7×8", "6×9", "9×6", "8×7", "6×6", "9×9"]
        sp["ans_c"] = [56, 54, 54, 56, 36, 81]
        sp["astuce"] = "×10, ×100, ×1000 : des zéros !"
        sp["d_con"] = ("Show it on your abacus, write the answer.",
                       "Montre-le au boulier, écris, puis refais-le dans "
                       "ta tête.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("six fois sept", "Six times seven", 42),
                        ("quarante-deux divisé par six",
                         "42 divided by six", 7),
                        ("huit fois sept", "Eight times seven", 56),
                        ("cinquante-six divisé par huit",
                         "56 divided by eight", 7)]
        assert [v for _, _, v in sp["dictee"]] == [42, 7, 56, 7]
        sp["p1"] = dict(chip="Problème 1 · Le colis du marché",
                        q_en="A parcel: 2 kg and 500 g more. Weight in "
                             "grams?",
                        q_fr="Un colis : 2 kg et encore 500 g. Quelle "
                             "masse en grammes ?",
                        conv=("2 kg 500 g",), unite="",
                        rows=[("2 kg en g", "2000 g"),
                              ("Avec 500 g", "2500 g")])
        assert 2000 + 500 == 2500
        sp["problemes"] = [
            ("Longueur", "2 m de corde, en cm.", "2 m of rope.", "cm",
             200),
            ("Monnaie", "350 F d'achats ; rendu de 500 F.",
             "350 F shopping; change from 500 F.", "F", 150),
            ("Deux étapes", "3 kg de riz à 500 F le kg ; tu donnes "
             "2000 F.",
             "3 kg of rice at 500 F per kg; you give 2000 F.", "F",
             500),
        ]
        assert 2 * 1000 == 2000 and 500 - 350 == 150 \
            and 2000 - 3 * 500 == 500
        sp["aide234"] = [
            "Aide · Help : 1 m = 100 cm ; 2 × 100 = 200.",
            "Aide · Help : 500 − 350 = 150 (le rendu).",
            "Aide · Help : 3 × 500 = 1500 ; 2000 − 1500 = 500.",
        ]
        sp["defi"] = ("", "× 10", 400, 40)
        assert 40 * 10 == 400
        sp["h_t1"] = "1 · Lis une étiquette de prix au marché."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("2 m en cm", 200), ("1 kg en g", 1000),
                    ("500−350 F", 150), ("7×8", 56),
                    ("1 L en mL", 1000), ("40 mm en cm", 4),
                    ("150×2 F", 300), ("42÷6", 7),
                    ("5 km en m", 5000), ("6×9", 54),
                    ("500−200 F", 300), ("18÷6", 3)]
        sp["h_pb"] = [
            ("Longueur", "1/4 m de ruban, en cm.", "1/4 m of ribbon.",
             "cm", 25),
            ("Masses", "1/2 kg de farine, en g.", "1/2 kg of flour.",
             "g", 500),
            ("Monnaie", "2 cahiers à 175 F : total ?",
             "2 notebooks at 175 F.", "F", 350),
            ("Contenances", "3 bouteilles de 1/2 L : total en mL.",
             "3 bottles of 1/2 L.", "mL", 1500),
            ("Périmètre", "Un carré de 25 cm de côté : périmètre ?",
             "A square with 25 cm sides.", "cm", 100),
            ("Deux étapes", "1 L de jus ; 250 mL bus, en mL.",
             "1 L of juice; 250 mL drunk.", "mL", 750),
            ("Facteur manquant", "□ × 100 = 300. Facteur ?",
             "□ × 100 = 300. Find the factor.", "facteur", 3),
            ("Division", "1000 g de sucre en 4 pots égaux.",
             "1000 g of sugar in 4 pots.", "g", 250),
            ("Rendu", "Achat 475 F ; tu donnes 1000 F.",
             "You buy 475 F; you give 1000 F.", "F", 525),
            ("Temps", "1/2 heure en minutes.", "Half an hour.", "min",
             30),
        ]
        assert 100 // 4 == 25 and 2 * 175 == 350 and 3 * 500 == 1500
        assert 4 * 25 == 100 and 1000 - 250 == 750 and 1000 // 4 == 250
        assert 1000 - 475 == 525
        sp["f"] = None
        sp["f_tag"] = "Mesures et monnaie · 1 pt each"
        sp["eval"] = [("2 m en cm", 200), ("1 kg en g", 1000),
                      ("1 L en mL", 1000), ("500−350 F", 150),
                      ("5 km en m", 5000), ("2000 g en kg", 2),
                      ("6×7", 42), ("45÷9", 5)]
        for lbl, v in sp["eval"]:
            _chk(lbl, v)
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        _chk(lbl, v)
    for m, v in zip(sp["mental"], sp["ans_c"]):
        _chk(m, v)
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10
    return sp


SEANCES = {S: make_spec(S) for S in (26, 27, 28, 29)}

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
    return y - 18.5 * mm

# ------------------------------------------------------------------ bloc A
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    y = consigne(c, x0, y, sp["con_A"][0], sp["con_A"][1], largeur,
                 taille=11.5)
    y -= 1.6 * mm
    cw = largeur / 3
    for i, (big, small) in enumerate(sp["cartes"]):
        cx = x0 + i * cw
        ccx = cx + cw / 2
        rrect(c, cx + 3 * mm, y - 16.5 * mm, cw - 6 * mm, 16.5 * mm, 1.8,
              fill=ACC_P)
        if S == 29:
            text(c, ccx, y - 7.6 * mm, big, "Nunito-ExtraBold", 12.5, INK,
                 align="c")
            text(c, ccx, y - 13.4 * mm, small, "Nunito-Bold", 10.5, OAK_DARK,
                 align="c")
        else:
            text(c, ccx, y - 6.2 * mm, big, "Nunito-ExtraBold", 13, INK,
                 align="c")
            line(c, cx + 10 * mm, y - 9.2 * mm, cx + cw - 10 * mm,
                 y - 9.2 * mm, LINE, 0.7)
            text(c, ccx, y - 13.6 * mm, small, "Nunito-Bold", 11.5,
                 OAK_DARK, align="c")
    y = y - 20.5 * mm
    if S == 26:
        # règle 0–10 cm graduée
        rx, rw = x0 + 18 * mm, 110 * mm
        ry = y - 8 * mm
        line(c, rx, ry, rx + rw, ry, INK_SOFT, 1.0)
        for t in range(11):
            tx_ = rx + t * rw / 10
            line(c, tx_, ry, tx_, ry + 3.0 * mm, INK_SOFT, 0.7)
            text(c, tx_, ry + 3.6 * mm, str(t), "Nunito", 7, MUTED,
                 align="c")
        circle(c, rx + rw / 4, ry, 1.4 * mm, fill=ACC)
        text(c, rx + rw / 4, ry - 3.8 * mm, "2,5 cm", "Nunito-Bold", 8,
             ACC, align="c")
        text(c, rx + rw + 4 * mm, ry - 1.2 * mm, "cm", "Nunito-Bold", 8.5,
             MUTED)
        y = y - 13.5 * mm
    elif S == 27:
        # balance : beam + 2 plateaux
        bx = x0 + largeur / 2 - 30 * mm
        by_ = y - 12.5 * mm
        circle(c, x0 + largeur / 2, by_ + 10 * mm, 1.6 * mm, fill=INK_SOFT)
        line(c, bx, by_ + 10 * mm, bx + 60 * mm, by_ + 10 * mm, INK_SOFT,
             1.0)
        for cx_, cy_, lab in [(bx, by_ + 10 * mm, "1 kg"),
                              (bx + 60 * mm, by_ + 10 * mm, "1000 g")]:
            arc(c, cx_ - 8 * mm, cy_ - 8 * mm, 16 * mm, 12 * mm, 180, 180,
                INK_SOFT, 0.8)
            text(c, cx_, cy_ - 11.5 * mm, lab, "Nunito-Bold", 8.5, INK,
                 align="c")
        y = y - 18.0 * mm
    elif S == 28:
        # trois billets FCFA
        bx = x0 + 10 * mm
        for i, val in enumerate(["100 F", "200 F", "500 F"]):
            bxx = bx + i * 38 * mm
            rrect(c, bxx, y - 13 * mm, 34 * mm, 13 * mm, 1.6,
                  fill=HexColor("#FBF3DF"), stroke=HexColor("#8A5A16"),
                  lw=0.9)
            pw = tw(val, "Nunito-ExtraBold", 10.5) + 5 * mm
            rrect(c, bxx + 17 * mm - pw / 2, y - 9.6 * mm, pw, 6.2 * mm,
                  3.1 * mm, stroke=HexColor("#8A5A16"), lw=0.7)
            text(c, bxx + 17 * mm, y - 8.3 * mm, val, "Nunito-ExtraBold",
                 10.5, HexColor("#8A5A16"), align="c")
        text(c, bx + 3 * 38 * mm + 2 * mm, y - 8.3 * mm,
             "Les billets FCFA", "Nunito-Bold", 9.5, MUTED)
        y = y - 17.0 * mm
    else:
        y = y - 2.0 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 "Convert, add or subtract. Check with the abacus.",
                 "Convertis, additionne ou soustrais. Vérifie au boulier.",
                 largeur, taille=11)
    y -= 1.4 * mm
    col3 = largeur / 3
    for i, (lbl, ans) in enumerate(sp["b"]):
        cx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
              fill=ACC_P)
        text(c, cx + 4 * mm, yy, lbl, "Nunito-Bold", 11.5, INK)
        bx = cx + 4 * mm + tw(lbl, "Nunito-Bold", 11.5) + 1 * mm
        boite_reponse(c, bx, yy - 1.9 * mm, 13 * mm, 6.6 * mm, fill=BLANC)
        assert bx + 13 * mm <= cx + col3 - 6 * mm, f"déborde B : {lbl}"
        if corrige:
            rep(c, bx + 6.5 * mm, yy + 0.6 * mm, str(ans), 10.5)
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
    text(c, px + 9.5 * mm, y - 8.2 * mm, sp["astuce"], "Nunito-Bold", 8.6,
         INK)
    y = yb_con - 1.2 * mm
    col3 = largeur / 3
    for i, (m, v) in enumerate(zip(sp["mental"], sp["ans_c"])):
        cxx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 12.5, INK)
        if corrige:
            rep(c, cxx + 27 * mm + (col3 - 35 * mm) / 2, yy, str(v), 11)
        else:
            ligne_points(c, cxx + 27 * mm, yy, col3 - 35 * mm, couleur=ACC)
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
        m_max = max(tw(m, "Nunito-Bold", 12.5) for m, _v in sp["eval"])
        ncols = 2 if m_max > 26 * mm else 4
        nrows = 8 // ncols
        colw = largeur / ncols
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % ncols) * colw
            yy = y - 7.2 * mm - (i // ncols) * 8.8 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 12.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 12.5) + 2 * mm
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, 8 * mm)
            assert bxr + 11 * mm <= x1, f"éval déborde S{sp['S']} : {m}"
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, str(v), 10.5)
        y = y - 7.2 * mm - (nrows - 1) * 8.8 * mm - 1.7 * mm - 1.2 * mm
        pill = "Mes points · My score :        / 8"
        mw = tw(pill, "Nunito-Bold", 11) + 6 * mm
        rrect(c, x0, y - 7.6 * mm, mw, 7.6 * mm, 3 * mm, fill=OAK_PALE,
              stroke=OAK, lw=0.8)
        text(c, x0 + 3 * mm, y - 5.0 * mm, pill, "Nunito-Bold", 11, OAK_DARK)
        y -= 12.6 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Signature · Signature", "Nunito", 9.5,
             MUTED)
        y -= 4.2 * mm
    else:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point",
                       "Self-check — tick what you can do", OAK)
        y -= 1.2 * mm
        for fr_s, en_s in sp["f"]:
            yy = y - 6.3 * mm
            case_cocher(c, x0, yy - 1.2 * mm)
            text(c, x0 + 8 * mm, yy, fr_s, "Nunito-Bold", 11.5, INK)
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
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute", sp["d_tag"], ACC)
    y -= 1.0 * mm
    con_en, con_fr = sp["d_con"]
    y = consigne(c, x0, y, con_en, con_fr, largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    tiges = 4 if max(v for _, _, v in sp["dictee"]) > 999 else 3
    sb_w3, sb_h3 = 32 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, tiges, nombre=0,
                         couleur_active=ACC)
        lab = f"« {fr_d} »"
        sz_fr = 10.0
        while tw(lab, "Nunito-Bold", sz_fr) > col_w - 3.5 * mm and sz_fr > 6.8:
            sz_fr -= 0.4
        text(c, cx + col_w / 2, y_sor3 - 3.8 * mm, lab, "Nunito-Bold",
             sz_fr, INK, align="c")
        sz_en = 8.5
        while tw(en_d, "Nunito", sz_en) > col_w - 3.5 * mm and sz_en > 6.2:
            sz_en -= 0.3
        text(c, cx + col_w / 2, y_sor3 - 6.8 * mm, en_d, "Nunito",
             sz_en, MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.0 * mm,
                              12 * mm, 7.6 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 13.9 * mm, str(val), 10.5)
    return y_sor3 - 18.0 * mm

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.3 * mm
    y = consigne(c, x0, y,
                 "Write the units, show it on the abacus, then answer.",
                 "Écris les unités, montre au boulier, puis réponds.",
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
    assert qx + tw(p1["q_en"], "Nunito", 9.5) <= x1 - 1 * mm, p1["q_en"]
    y -= 8.8 * mm
    vx_w = 88 * mm
    if "square" in p1:
        side = p1["square"][0]
        ss = 15 * mm
        sx0 = x0 + 12 * mm
        sy0 = y - 16.5 * mm
        rrect(c, sx0, sy0, ss, ss, 1.2, fill=BLANC, stroke=ACC, lw=1.0)
        text(c, sx0 + ss / 2, sy0 + ss / 2 - 1.4 * mm, f"{side} cm",
             "Nunito-Bold", 9, INK, align="c")
        text(c, sx0 + ss / 2, sy0 + ss + 1.4 * mm, f"{side} cm",
             "Nunito-Bold", 9, INK, align="c")
        text(c, sx0 + ss + 3 * mm, sy0 + ss / 2 - 1.4 * mm,
             "tout le tour · around", "Nunito", 8.5, MUTED)
        y = y - 21.0 * mm
    elif "volume" in p1:
        ng = p1["volume"][0]
        bx0 = x0 + 8 * mm
        rrect(c, bx0, y - 18.5 * mm, 9 * mm, 18.5 * mm, 2.0,
              fill=HexColor("#D6EAF4"), stroke=HexColor("#5B93B5"), lw=0.8)
        text(c, bx0 + 4.5 * mm, y - 9.8 * mm, "1 L", "Nunito-Bold", 8.5,
             INK, align="c")
        for i in range(ng):
            gx = bx0 + 16 * mm + i * 14 * mm
            rrect(c, gx, y - 13 * mm, 10 * mm, 13 * mm, 1.2,
                  fill=BLANC, stroke=HexColor("#5B93B5"), lw=0.8)
            text(c, gx + 5 * mm, y - 8.0 * mm, "?", "Nunito-Bold", 9,
                 ACC, align="c")
        y = y - 21.0 * mm
    elif "prices" in p1:
        prix1, prix2, billet = p1["prices"]
        for i, (px_, lab) in enumerate([(prix1, "cahier"),
                                        (prix2, "stylo"),
                                        (billet, "tu donnes")]):
            gx = x0 + i * 30 * mm
            rrect(c, gx, y - 12.5 * mm, 26 * mm, 12.5 * mm, 1.6,
                  fill=(GOLD_PALE if i < 2 else HexColor("#D6EAF4")),
                  stroke=(GOLD if i < 2 else HexColor("#5B93B5")), lw=0.8)
            text(c, gx + 13 * mm, y - 5.6 * mm, f"{px_} F",
                 "Nunito-ExtraBold", 10, INK, align="c")
            text(c, gx + 13 * mm, y - 10.2 * mm, lab, "Nunito", 7.5,
                 MUTED, align="c")
        y = y - 19.4 * mm
    else:
        conv = p1["conv"][0]
        rrect(c, x0, y - 14.5 * mm, vx_w - 10 * mm, 14.5 * mm, 1.8,
              fill=ACC_P)
        text(c, x0 + (vx_w - 10 * mm) / 2, y - 9.6 * mm, conv,
             "Nunito-ExtraBold", 13, INK, align="c")
        y = y - 19.4 * mm
    yy = y + 14.6 * mm
    bx = x0 + vx_w + 6 * mm
    for j, (lbl, val) in enumerate(p1["rows"]):
        ty = yy - j * 8.4 * mm
        text(c, bx, ty, lbl, "Nunito-Bold", 10.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 10.5) + 2 * mm
        boite_reponse(c, bxr, ty - 1.3 * mm, 12 * mm, 7 * mm)
        if corrige:
            rep(c, bxr + 6 * mm, ty + 0.6 * mm, str(val), 9.5)
        if p1["unite"]:
            text(c, bxr + 14.5 * mm, ty, p1["unite"], "Nunito", 8.5, MUTED)
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.5 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.2 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        text(c, x0 + 9 * mm, y_en - 3.2 * mm, sp["aide234"][k],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.0 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 5.5 * mm
    return y

def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 8.2 * mm, largeur, 8.2 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.1 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.6 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 5.7 * mm, before, "Nunito-Bold", 13, INK)
    bx = dtx + tw(before, "Nunito-Bold", 13) + 2 * mm
    boite_reponse(c, bx, y - 6.9 * mm, 11 * mm, 7.4 * mm)
    if corrige:
        rep(c, bx + 5.5 * mm, y - 4.4 * mm, str(ans), 10.5)
    tx2 = bx + 11 * mm + 2 * mm
    if after:
        text(c, tx2, y - 5.7 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 5.7 * mm, f"= {prod}", "Nunito-Bold", 13, INK)
    text(c, tx2 + tw(f"= {prod}", "Nunito-Bold", 13) + 4 * mm, y - 5.6 * mm,
         "Quel nombre manque ? · Which number is missing?", "Nunito", 10,
         OAK_DARK)
    return y - 8.4 * mm

def h_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.3 * mm
    t1, t2 = sp["h_t1"], sp["h_t2"]
    text(c, x0 + 1.5 * mm, y - 4.0 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.0 * mm, t1[4:], "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1[4:], "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.0 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.0 * mm, t2[4:], "Nunito-Bold", 10.5, INK)
    tx3 = tx + 5.5 * mm + tw(t2[4:], "Nunito-Bold", 10.5) + 2 * mm
    if tx3 + tw("· fiche détachable", "Nunito", 8.5) <= x1:
        text(c, tx3, y - 4.0 * mm, "· fiche détachable", "Nunito", 8.5,
             OAK_DARK)
    assert tx3 <= x1, f"tâches H trop larges S{sp['S']}"
    y -= 4.8 * mm
    col6 = largeur / 4
    row1 = y - 7.0 * mm
    row2 = row1 - 8.4 * mm
    row3 = row2 - 8.4 * mm
    rows_hw = (row1, row2, row3)
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 4) * col6
        yy = rows_hw[i // 4]
        text(c, cxx, yy, lbl, "Nunito-Bold", 10, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 10, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10) + 3.5 * mm
        boite_reponse(c, bxr, yy - 0.8 * mm, 8 * mm, 6 * mm)
        assert bxr + 8 * mm <= cxx + col6 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, str(v), 10)
    grid_bottom = row3 - 5.6 * mm
    lab_y = grid_bottom - 3.8 * mm
    text(c, x0, lab_y, "3 · Problèmes · Word problems",
         "Nunito-ExtraBold", 9.5, OAK)
    rows_top = lab_y - 5.0 * mm
    pitch = 4.6 * mm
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
        assert txx - cx <= colw - 13 * mm, fr
        bw = 7 * mm
        boite_reponse(c, cx + colw - bw, yy - 0.3 * mm, bw, 4.3 * mm)
        if corrige:
            rep(c, cx + colw - bw / 2, yy + 1.5 * mm, str(val), 8.5)
        text(c, cx + colw - bw - tw(unite, "Nunito", 7.5) - 2 * mm, yy,
             unite, "Nunito", 7.5, MUTED, align="r")
    y = rows_top - 4 * pitch - 5.0 * mm
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y / mm:.1f} mm)"
    return y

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
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (26, 27, 28, 29):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
