#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Modules M7 fin (S24-25 : +/− fractions de même dénominateur via
les parts), M8 (S26-29 : longueurs/périmètre, masses/contenances,
monnaie FCFA), M9 (S30-32 : heure et durées) et M10 (S33-35 :
figures planes/symétrie, solides et données, bilan final). Évaluations
notées /8 en S25, S29, S32, S35. Chaque réponse est CALCULÉE puis
vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS, dir3_add, dir3_sub
from build_ce1_m5m8 import c10_add, c10_sub
from build_ce2_m1m4 import mul
from build_ce2_m5m8 import mul21, divq
import build_kg_m1m2 as g

g.TIGES = 3          # soroban 3 tiges : centaines, dizaines, unités
g.LIM = 999
g.C10 = True         # révisions +/− C10 ; × (tables et 2×1) et ÷
# exact restent encadrés par calc_val / mul / mul21 / divq.


def make_spec(S):
    assert 24 <= S <= 35
    BF = {24: 231, 25: 241, 26: 251, 27: 261, 28: 271, 29: 281,
          30: 291, 31: 301, 32: 311, 33: 321, 34: 331, 35: 991}
    HOLES = {24: (1, 5, 9), 25: (0, 4, 8), 26: (2, 4, 7), 27: (1, 3, 8),
             28: (0, 3, 6), 29: (1, 6, 9), 30: (2, 5, 7), 31: (0, 4, 7),
             32: (1, 3, 8), 33: (0, 5, 9), 34: (2, 4, 8), 35: (0, 3, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    X = "\u00d7"
    DIV = "\u00f7"

    if S == 24:
        sp["tag"] = "Module 7 · Fractions"
        sp["titre"] = ("Fractions — plus et moins",
                       "Fractions — add and take away")
        sp["ligne_t"] = ("2 quarts + 1 quart = 3 quarts ! On additionne "
                         "les parts — le tout reste le même.",
                         "2 quarters + 1 quarter = 3 quarters! Add the "
                         "parts — the whole stays the same.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [2, 5, 3]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add the parts. Write the answer.",
                        "Additionne les parts. Écris la réponse.")
        sp["b_items"] = ("calc", [(2, "+", 1), (3, "+", 2), (4, MOINS, 2)])
        sp["c_items"] = [("calc", "8 " + DIV + " 4", divq(8, 4)),
                         ("calc", "12 " + DIV + " 4", divq(12, 4)),
                         ("calc", "2 + 3", g.calc_val(2, "+", 3)),
                         ("calc", "3 " + X + " 4", mul(3, 4)),
                         ("cmp", "5/3 : + grand ?", 5),
                         ("calc", "16 " + DIV + " 4", divq(16, 4))]
        sp["astuce"] = "Les parts, pas le tout."
        sp["dictee"] = [d(2), d(3), d(4), d(8)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Fraction", "2 quarts + 1 quart de gâteau. Quarts au "
             "total ?",
             "2 quarters + 1 quarter of cake. Quarters in all?",
             "quarts", g.calc_val(2, "+", 1)),
            ("Fraction", "3 sixièmes − 1 sixième. Sixièmes restants ?",
             "3 sixths take 1 sixth. Sixths left?", "sixièmes",
             g.calc_val(3, MOINS, 1)),
            ("Fraction", "Le quart de 12 billes, puis + 1 part.",
             "A quarter of 12 marbles, then add 1 part.", "billes",
             g.calc_val(divq(12, 4), "+", 1))]
        sp["aides"] = [
            "Aide · Help : 2 quarts + 1 quart = 3 quarts — le "
            "dénominateur reste · three quarters.",
            "Aide · Help : 3 sixièmes − 1 sixième = 2 sixièmes · two "
            "sixths.",
            "Aide · Help : 12 " + DIV + " 4 = 3, puis 3 + 1 = 4 parts · "
            "step by step."]
        sp["defi"] = ("18 " + DIV + " 2 :", "", divq(18, 2))
        sp["hw"] = [("calc", (2, "+", 2)), ("calc", (4, "+", 1)),
                    ("calc", (5, MOINS, 2)), ("calc", (8, DIV, 4)),
                    ("calc", (12, DIV, 2)), ("calc", (3, X, 4)),
                    4, 8]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("12 billes partagées en 2. Chaque part ?",
                       "12 marbles shared into 2. Each part?", "billes",
                       divq(12, 2))
        sp["t1"] = "Dessine 2 quarts + 1 quart de pizza."
        sp["selfcheck"] = [
            ("J'additionne des parts.", "I can add parts."),
            ("Je garde le tout.", "I keep the whole."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 25:
        sp["tag"] = "Module 7 · Fractions"
        sp["titre"] = ("Le point — les fractions",
                       "Check-up — fractions")
        sp["ligne_t"] = ("Révise moitiés, tiers, quarts et parts. 1 "
                         "point par réponse.",
                         "Review halves, thirds, quarters and parts. 1 "
                         "point each.")
        sp["cons_A"] = ("Review fractions: abacuses, then the band.",
                        "Révise les fractions : bouliers, puis bande.")
        sp["a_sor"] = [4, 6, 2]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [5, 3, 12])
        sp["c_items"] = [("calc", "15 " + DIV + " 3", divq(15, 3)),
                         ("calc", "12 " + DIV + " 2", divq(12, 2)),
                         ("calc", "18 " + DIV + " 2", divq(18, 2)),
                         ("calc", "2 + 2", g.calc_val(2, "+", 2)),
                         ("cmp", "6/4 : + grand ?", 6),
                         ("calc", "9 " + DIV + " 3", divq(9, 3))]
        sp["astuce"] = "On partage, on ajoute !"
        sp["dictee"] = [d(15), d(3), d(5), d(9)]
        sp["eval_items"] = [("calc", (10, DIV, 2)),
                            ("calc", (12, DIV, 3)),
                            ("calc", (9, DIV, 3)),
                            ("soroban", 12),
                            ("calc", (8, DIV, 4)),
                            ("calc", (4, X, 3)),
                            ("pv", (1, 2, 0)),
                            ("soroban", 16)]
        sp["eval_ans"] = [5, 4, 3, 12, 2, 12, 120, 16]
        sp["eval_consg"] = ("Share, add parts or read. Write the "
                            "answer. 1 point each.",
                            "Partage, additionne des parts ou lis. "
                            "Écris la réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Fraction", "La moitié de 18 billes ?",
             "Half of 18 marbles?", "billes", divq(18, 2)),
            ("Fraction", "2 quarts + 2 quarts. Quarts au total ?",
             "2 quarters + 2 quarters. Quarters in all?", "quarts",
             g.calc_val(2, "+", 2)),
            ("Fraction", "Le tiers de 15 crayons, puis + 2 crayons.",
             "A third of 15 pencils, then add 2 pencils.", "crayons",
             g.calc_val(divq(15, 3), "+", 2))]
        sp["aides"] = [
            "Aide · Help : 18 " + DIV + " 2 = 9 · nine.",
            "Aide · Help : 2 quarts + 2 quarts = 4 quarts — le tout ! · "
            "the whole.",
            "Aide · Help : 15 " + DIV + " 3 = 5, puis 5 + 2 = 7 · step "
            "by step."]
        sp["defi"] = ("15 " + DIV + " 3 :", "", divq(15, 3))
        sp["hw"] = [("calc", (20, DIV, 4)), ("calc", (16, DIV, 2)),
                    ("calc", (21, DIV, 3)), ("calc", (2, "+", 3)),
                    ("calc", (24, DIV, 4)), ("calc", (5, X, 2)),
                    9, 6]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("20 perles partagées en 4. Chaque part ?",
                       "20 beads shared into 4. Each part?", "perles",
                       divq(20, 4))
        sp["t1"] = "Partage 18 objets en 3 parts égales."
        sp["selfcheck"] = [
            ("Je partage et j'ajoute.", "I share and add."),
            ("Je nomme la fraction.", "I name the fraction."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 26:
        sp["tag"] = "Module 8 · Mesures et monnaie"
        sp["titre"] = ("Longueurs — mm, cm, m ; périmètre",
                       "Length — mm, cm, m; perimeter")
        sp["ligne_t"] = ("1 m = 100 cm ; 1 cm = 10 mm. Le périmètre : "
                         "le tour de la figure — j'additionne les "
                         "côtés.",
                         "1 m = 100 cm; 1 cm = 10 mm. Perimeter: the "
                         "way around — add the sides.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [100, 550, 300]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract lengths. Write the answer.",
                        "Ajoute ou soustrais des longueurs. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [(250, "+", 300), (140, MOINS, 40),
                                  (10, X, 9)])
        sp["c_items"] = [("calc", "250 + 300",
                          g.calc_val(250, "+", 300)),
                         ("calc", "140 " + MOINS + " 40",
                          g.calc_val(140, MOINS, 40)),
                         ("calc", "50 + 50", g.calc_val(50, "+", 50)),
                         ("calc", "120 " + MOINS + " 20",
                          g.calc_val(120, MOINS, 20)),
                         ("cmp", "550/450 : + grand ?", 550),
                         ("calc", "10 " + X + " 9", mul(10, 9))]
        sp["astuce"] = "M, cm, mm : le rang décide."
        sp["dictee"] = [d(550), d(300), d(100), d(60)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Périmètre", "3 côtés de 100 mm. Périmètre ?",
             "3 sides of 100 mm. Perimeter?", "mm", 3 * 100),
            ("Longueur", "140 mm de ruban. On coupe 40 mm. Reste ?",
             "140 mm of ribbon. Cut 40 mm. Left?", "mm",
             g.calc_val(140, MOINS, 40)),
            ("Deux étapes", "250 + 300, puis − 100. Combien ?",
             "250 plus 300, then take 100. How many?", "mm",
             g.calc_val(g.calc_val(250, "+", 300), MOINS, 100))]
        sp["aides"] = [
            "Aide · Help : le tour — 100 + 100 + 100 = 300 mm · three "
            "hundred.",
            "Aide · Help : 140 − 40 = 100 mm · one hundred.",
            "Aide · Help : 250 + 300 = 550, puis 550 − 100 = 450 · step "
            "by step."]
        sp["defi"] = ("140 " + MOINS + " 40 :", "",
                      g.calc_val(140, MOINS, 40))
        sp["hw"] = [("calc", (150, "+", 250)),
                    ("calc", (200, MOINS, 30)),
                    ("calc", (10, X, 8)),
                    ("calc", (300, MOINS, 100)),
                    ("calc", (75, "+", 25)),
                    ("calc", (10, X, 7)),
                    100, 550]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Un triangle de 100 mm de côté. Périmètre ?",
                       "A triangle with 100 mm sides. Perimeter?",
                       "mm", 3 * 100)
        sp["t1"] = "Mesure ta règle : 10 mm = 1 cm."
        sp["selfcheck"] = [
            ("Je convertis mm, cm, m.", "I convert mm, cm, m."),
            ("Je calcule un périmètre.", "I can find a perimeter."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 27:
        sp["tag"] = "Module 8 · Mesures et monnaie"
        sp["titre"] = ("Masses et contenances — g, kg, L",
                       "Weight and capacity — g, kg, L")
        sp["ligne_t"] = ("1 kg = 1000 g. On pèse en grammes, on verse "
                         "en litres — 1 L d'eau.",
                         "1 kg = 1000 g. Weigh in grams, pour in "
                         "litres — 1 L of water.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [750, 500, 250]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract weights. Write the answer.",
                        "Ajoute ou soustrais des masses. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [(500, "+", 250), (750, MOINS, 500),
                                  (25, X, 4)])
        sp["c_items"] = [("calc", "500 + 250",
                          g.calc_val(500, "+", 250)),
                         ("calc", "750 " + MOINS + " 500",
                          g.calc_val(750, MOINS, 500)),
                         ("calc", "200 + 300",
                          g.calc_val(200, "+", 300)),
                         ("calc", "25 " + X + " 4", g.calc_val(25, X, 4)),
                         ("cmp", "750/500 : + grand ?", 750),
                         ("calc", "600 " + MOINS + " 400",
                          g.calc_val(600, MOINS, 400))]
        sp["astuce"] = "1 kg = 1000 g."
        sp["dictee"] = [d(750), d(500), d(250), d(100)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Masses", "500 g + 250 g de riz. Total ?",
             "500 g + 250 g of rice. Total?", "g",
             g.calc_val(500, "+", 250)),
            ("Masses", "750 g partagés en 3 parts égales. Chaque part ?",
             "750 g shared into 3 equal parts. Each part?", "g",
             divq(750, 3)),
            ("Deux étapes", "500 + 250, puis − 100. Combien ?",
             "500 plus 250, then take 100. How many?", "g",
             g.calc_val(g.calc_val(500, "+", 250), MOINS, 100))]
        sp["aides"] = [
            "Aide · Help : 500 + 250 = 750 g · seven hundred fifty.",
            "Aide · Help : 750 " + DIV + " 3 — 3 " + X + " 250 = 750, "
            "donc 250 g · two hundred fifty.",
            "Aide · Help : 500 + 250 = 750, puis 750 − 100 = 650 · step "
            "by step."]
        sp["defi"] = ("750 " + MOINS + " 500 :", "",
                      g.calc_val(750, MOINS, 500))
        sp["hw"] = [("calc", (400, "+", 350)),
                    ("calc", (900, MOINS, 600)),
                    ("calc", (50, X, 4)),
                    ("calc", (650, MOINS, 250)),
                    ("calc", (25, X, 2)),
                    ("calc", (100, "+", 250)),
                    500, 750]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("750 g de riz partagés en 3. Chaque part ?",
                       "750 g of rice shared into 3. Each part?", "g",
                       divq(750, 3))
        sp["t1"] = "Pèse 2 objets, compare en grammes."
        sp["selfcheck"] = [
            ("Je pèse en grammes.", "I weigh in grams."),
            ("Je connais 1 kg = 1000 g.", "I know 1 kg = 1000 g."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 28:
        sp["tag"] = "Module 8 · Mesures et monnaie"
        sp["titre"] = ("Monnaie FCFA — achats et rendu",
                       "FCFA money — buying and change")
        sp["ligne_t"] = ("J'ajoute les achats, je soustrais la dépense. "
                         "Le rendu : je compte jusqu'à la somme "
                         "donnée.",
                         "Add the purchases, subtract the spending. "
                         "Change: count up to the money given.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [350, 300, 150]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract FCFA. Write the answer.",
                        "Ajoute ou soustrais des FCFA. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [(200, "+", 150), (450, MOINS, 150),
                                  (50, X, 2)])
        sp["c_items"] = [("calc", "200 + 150",
                          g.calc_val(200, "+", 150)),
                         ("calc", "450 " + MOINS + " 150",
                          g.calc_val(450, MOINS, 150)),
                         ("calc", "50 " + X + " 2", g.calc_val(50, X, 2)),
                         ("calc", "350 " + MOINS + " 200",
                          g.calc_val(350, MOINS, 200)),
                         ("cmp", "350/300 : + grand ?", 350),
                         ("calc", "150 + 100",
                          g.calc_val(150, "+", 100))]
        sp["astuce"] = "FCFA : entier, sans centimes."
        sp["dictee"] = [d(350), d(300), d(150), d(100)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Monnaie", "200 FCFA et 150 FCFA d'achats. Total ?",
             "200 FCFA and 150 FCFA of purchases. Total?", "FCFA",
             g.calc_val(200, "+", 150)),
            ("Rendu", "500 FCFA. On dépense 100 FCFA. Rendu ?",
             "500 FCFA. Spend 100 FCFA. Change?", "FCFA",
             g.calc_val(500, MOINS, 100)),
            ("Deux étapes", "25 FCFA " + X + " 4, puis + 100. Combien ?",
             "25 FCFA " + X + " 4, then add 100. How much?", "FCFA",
             g.calc_val(g.calc_val(25, X, 4), "+", 100))]
        sp["aides"] = [
            "Aide · Help : 200 + 150 = 350 FCFA · three hundred fifty.",
            "Aide · Help : 500 − 100 = 400 FCFA de rendu · four "
            "hundred.",
            "Aide · Help : 25 " + X + " 4 = 100, puis 100 + 100 = 200 · "
            "step by step."]
        sp["defi"] = ("50 " + X + " 2 :", "", g.calc_val(50, X, 2))
        sp["hw"] = [("calc", (300, "+", 250)),
                    ("calc", (600, MOINS, 250)),
                    ("calc", (25, X, 4)),
                    ("calc", (750, MOINS, 400)),
                    ("calc", (50, X, 3)),
                    ("calc", (250, "+", 100)),
                    350, 300]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5 cahiers à 25 FCFA chacun. Combien ?",
                       "5 notebooks at 25 FCFA each. How much?", "FCFA",
                       g.calc_val(25, X, 5))
        sp["t1"] = "Joue au marchand : paie et rends."
        sp["selfcheck"] = [
            ("Je compte les FCFA.", "I can count FCFA."),
            ("Je rends la monnaie.", "I can give change."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 29:
        sp["tag"] = "Module 8 · Mesures et monnaie"
        sp["titre"] = ("Le point — mesures et monnaie",
                       "Check-up — measures and money")
        sp["ligne_t"] = ("Révise longueurs, masses et FCFA. 1 point par "
                         "réponse.",
                         "Review lengths, weights and FCFA. 1 point "
                         "each.")
        sp["cons_A"] = ("Review measures and money: abacuses, then the "
                        "band.",
                        "Révise mesures et monnaie : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [400, 200, 650]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("soroban", [500, 250, 750])
        sp["c_items"] = [("calc", "600 " + MOINS + " 400",
                          g.calc_val(600, MOINS, 400)),
                         ("calc", "50 " + X + " 2", g.calc_val(50, X, 2)),
                         ("calc", "150 + 100",
                          g.calc_val(150, "+", 100)),
                         ("calc", "750 " + MOINS + " 250",
                          g.calc_val(750, MOINS, 250)),
                         ("cmp", "650/400 : + grand ?", 650),
                         ("calc", "25 " + X + " 4", g.calc_val(25, X, 4))]
        sp["astuce"] = "Le rang décide !"
        sp["dictee"] = [d(100), d(300), d(550), d(750)]
        sp["eval_items"] = [("calc", (250, "+", 300)),
                            ("calc", (25, X, 4)),
                            ("calc", (450, MOINS, 150)),
                            ("soroban", 500),
                            ("calc", (50, X, 2)),
                            ("calc", (120, MOINS, 20)),
                            ("pv", (3, 5, 0)),
                            ("soroban", 750)]
        sp["eval_ans"] = [550, 100, 300, 500, 100, 100, 350, 750]
        sp["eval_consg"] = ("Add, subtract or read. Write the answer. "
                            "1 point each.",
                            "Ajoute, soustrais ou lis. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Masses", "600 g − 400 g de farine. Reste ?",
             "600 g take 400 g of flour. Left?", "g",
             g.calc_val(600, MOINS, 400)),
            ("Monnaie", "750 FCFA. On dépense 250 FCFA. Reste ?",
             "750 FCFA. Spend 250 FCFA. Left?", "FCFA",
             g.calc_val(750, MOINS, 250)),
            ("Deux étapes", "450 − 150, puis + 100. Combien ?",
             "450 take 150, then add 100. How many?", "FCFA",
             g.calc_val(g.calc_val(450, MOINS, 150), "+", 100))]
        sp["aides"] = [
            "Aide · Help : 600 − 400 = 200 g · two hundred.",
            "Aide · Help : 750 − 250 = 500 FCFA · five hundred.",
            "Aide · Help : 450 − 150 = 300, puis 300 + 100 = 400 · step "
            "by step."]
        sp["defi"] = ("900 " + MOINS + " 500 :", "",
                      g.calc_val(900, MOINS, 500))
        sp["hw"] = [("calc", (350, "+", 150)),
                    ("calc", (800, MOINS, 300)),
                    ("calc", (50, X, 4)),
                    ("calc", (950, MOINS, 450)),
                    ("calc", (25, X, 2)),
                    ("calc", (500, "+", 200)),
                    400, 200]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("4 billes à 50 FCFA chacune. Combien ?",
                       "4 marbles at 50 FCFA each. How much?", "FCFA",
                       g.calc_val(50, X, 4))
        sp["t1"] = "Invente 1 problème de monnaie."
        sp["selfcheck"] = [
            ("Je convertis et compare.", "I convert and compare."),
            ("Je compte FCFA et grammes.", "I count FCFA and grams."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 30:
        sp["tag"] = "Module 9 · Temps"
        sp["titre"] = ("L'heure — lecture", "Telling the time")
        sp["ligne_t"] = ("1 h = 60 min. Un quart d'heure = 15 min, "
                         "une demi-heure = 30 min.",
                         "1 h = 60 min. A quarter hour = 15 min, half "
                         "an hour = 30 min.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [60, 45, 30]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add the minutes. Write the answer.",
                        "Ajoute les minutes. Écris la réponse.")
        sp["b_items"] = ("calc", [(30, "+", 15), (60, MOINS, 15),
                                  (10, X, 6)])
        sp["c_items"] = [("calc", "30 + 15", g.calc_val(30, "+", 15)),
                         ("calc", "60 " + MOINS + " 15",
                          g.calc_val(60, MOINS, 15)),
                         ("calc", "10 " + X + " 6", mul(10, 6)),
                         ("calc", "15 + 15", c10_add(15, 15)[0]
                          + c10_add(15, 15)[2]),
                         ("cmp", "45/30 : + grand ?", 45),
                         ("calc", "24 " + DIV + " 2", divq(24, 2))]
        sp["astuce"] = "60 minutes dans 1 heure."
        sp["dictee"] = [d(60), d(45), d(30), d(15)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Temps", "3 quarts d'heure. Minutes ?",
             "3 quarter hours. How many minutes?", "min", 3 * 15),
            ("Temps", "60 minutes en 4 quarts égaux. Minutes par "
             "quart ?",
             "60 minutes into 4 equal quarters. Minutes each?", "min",
             divq(60, 4)),
            ("Deux étapes", "30 + 15, puis − 10. Combien ?",
             "30 plus 15, then take 10. How many?", "min",
             g.calc_val(g.calc_val(30, "+", 15), MOINS, 10))]
        sp["aides"] = [
            "Aide · Help : 3 " + X + " 15 = 45 min · forty-five.",
            "Aide · Help : 60 " + DIV + " 4 — 4 " + X + " 15 = 60, donc "
            "15 min · fifteen.",
            "Aide · Help : 30 + 15 = 45, puis 45 − 10 = 35 · step by "
            "step."]
        sp["defi"] = ("30 + 15 :", "", g.calc_val(30, "+", 15))
        sp["hw"] = [("calc", (15, "+", 15)),
                    ("calc", (60, MOINS, 30)),
                    ("calc", (10, X, 6)),
                    ("calc", (60, MOINS, 25)),
                    ("calc", (10, X, 5)),
                    ("calc", (30, MOINS, 15)),
                    60, 45]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3 quarts d'heure. Minutes ?", "3 quarter hours. "
                       "Minutes?", "min", 3 * 15)
        sp["t1"] = "Dis l'heure sur l'horloge de la classe."
        sp["selfcheck"] = [
            ("Je lis l'heure.", "I can tell the time."),
            ("Je connais 60 min = 1 h.", "I know 60 min = 1 h."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 31:
        sp["tag"] = "Module 9 · Temps"
        sp["titre"] = ("Durées — combien de minutes ?",
                       "Elapsed time — how many minutes?")
        sp["ligne_t"] = ("Une durée : de l'heure de début à l'heure de "
                         "fin. 45 min + 15 min = 60 min = 1 h !",
                         "Elapsed time: from start to end. 45 min + "
                         "15 min = 60 min = 1 h!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [60, 40, 25]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract minutes. Write the answer.",
                        "Ajoute ou soustrais des minutes. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [(45, "+", 15), (60, MOINS, 20),
                                  (25, "+", 35)])
        sp["c_items"] = [("calc", "45 + 15",
                          g.calc_val(45, "+", 15)),
                         ("calc", "60 " + MOINS + " 20",
                          g.calc_val(60, MOINS, 20)),
                         ("calc", "25 + 35",
                          g.calc_val(25, "+", 35)),
                         ("calc", "100 " + MOINS + " 40",
                          g.calc_val(100, MOINS, 40)),
                         ("cmp", "60/40 : + grand ?", 60),
                         ("calc", "30 + 30", g.calc_val(30, "+", 30))]
        sp["astuce"] = "J'arrive à 60 = 1 h."
        sp["dictee"] = [d(40), d(60), d(25), d(6)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Durée", "45 min de lecture, puis 15 min. Total ?",
             "45 min of reading, then 15 min. Total?", "min",
             g.calc_val(45, "+", 15)),
            ("Durée", "60 min de jeu. On enlève 20 min. Reste ?",
             "60 min of play. Take away 20 min. Left?", "min",
             g.calc_val(60, MOINS, 20)),
            ("Deux étapes", "100 − 40, puis − 20. Combien ?",
             "100 take 40, then take 20. How many?", "min",
             g.calc_val(g.calc_val(100, MOINS, 40), MOINS, 20))]
        sp["aides"] = [
            "Aide · Help : 45 + 15 = 60 min = 1 h · one hour.",
            "Aide · Help : 60 − 20 = 40 min · forty.",
            "Aide · Help : 100 − 40 = 60, puis 60 − 20 = 40 · step by "
            "step."]
        sp["defi"] = ("45 + 15 :", "", g.calc_val(45, "+", 15))
        sp["hw"] = [("calc", (35, "+", 25)),
                    ("calc", (60, MOINS, 10)),
                    ("calc", (20, "+", 40)),
                    ("calc", (50, MOINS, 30)),
                    ("calc", (10, X, 6)),
                    ("calc", (15, "+", 15)),
                    60, 40]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("60 min partagées en 2 parts égales. Minutes ?",
                       "60 min shared into 2 equal parts. Minutes?",
                       "min", divq(60, 2))
        sp["t1"] = "Compte les minutes d'une activité."
        sp["selfcheck"] = [
            ("Je calcule des durées.", "I can work out elapsed time."),
            ("Je garde 60 min = 1 h.", "I keep 60 min = 1 h."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 32:
        sp["tag"] = "Module 9 · Temps"
        sp["titre"] = ("Le point — le temps", "Check-up — time")
        sp["ligne_t"] = ("Révise heure et durées. 1 point par réponse.",
                         "Review time and elapsed time. 1 point each.")
        sp["cons_A"] = ("Review time: abacuses, then the band.",
                        "Révise le temps : bouliers, puis bande.")
        sp["a_sor"] = [15, 60, 6]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [45, 30, 60])
        sp["c_items"] = [("calc", "25 + 35",
                          g.calc_val(25, "+", 35)),
                         ("calc", "60 " + MOINS + " 20",
                          g.calc_val(60, MOINS, 20)),
                         ("calc", "10 " + X + " 6", mul(10, 6)),
                         ("calc", "45 + 15",
                          g.calc_val(45, "+", 15)),
                         ("cmp", "60/45 : + grand ?", 60),
                         ("calc", "60 " + MOINS + " 15",
                          g.calc_val(60, MOINS, 15))]
        sp["astuce"] = "60 min = 1 h !"
        sp["dictee"] = [d(45), d(60), d(15), d(30)]
        sp["eval_items"] = [("calc", (30, "+", 15)),
                            ("calc", (60, MOINS, 15)),
                            ("calc", (10, X, 6)),
                            ("soroban", 45),
                            ("calc", (25, "+", 35)),
                            ("calc", (45, "+", 15)),
                            ("calc", (12, DIV, 2)),
                            ("soroban", 60)]
        sp["eval_ans"] = [45, 45, 60, 45, 60, 60, 6, 60]
        sp["eval_consg"] = ("Add or subtract minutes. Write the "
                            "answer. 1 point each.",
                            "Ajoute ou soustrais des minutes. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Temps", "2 quarts d'heure. Minutes ?",
             "2 quarter hours. Minutes?", "min", 2 * 15),
            ("Temps", "60 min. On enlève 15 min. Reste ?",
             "60 min. Take away 15 min. Left?", "min",
             g.calc_val(60, MOINS, 15)),
            ("Deux étapes", "30 + 15, puis − 20. Combien ?",
             "30 plus 15, then take 20. How many?", "min",
             g.calc_val(g.calc_val(30, "+", 15), MOINS, 20))]
        sp["aides"] = [
            "Aide · Help : 2 " + X + " 15 = 30 min · thirty.",
            "Aide · Help : 60 − 15 = 45 min · forty-five.",
            "Aide · Help : 30 + 15 = 45, puis 45 − 20 = 25 · step by "
            "step."]
        sp["defi"] = ("Un quart d'heure, en minutes :", "", 15)
        sp["hw"] = [("calc", (20, "+", 15)),
                    ("calc", (60, MOINS, 45)),
                    ("calc", (10, X, 6)),
                    ("calc", (30, "+", 30)),
                    ("calc", (60, MOINS, 10)),
                    ("calc", (15, "+", 45)),
                    15, 60]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5 quarts d'heure. Minutes ?", "5 quarter hours. "
                       "Minutes?", "min", 5 * 15)
        sp["t1"] = "Révise : 15, 30, 45, 60 minutes."
        sp["selfcheck"] = [
            ("Je maîtrise le temps.", "I master time."),
            ("Je réponds vite.", "I answer fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 33:
        sp["tag"] = "Module 10 · Géométrie, données, bilan"
        sp["titre"] = ("Figures planes — angles, symétrie",
                       "Plane shapes — angles, symmetry")
        sp["ligne_t"] = ("Carré et losange : 4 côtés égaux. L'axe de "
                         "symétrie : le pli qui superpose.",
                         "Square and rhombus: 4 equal sides. A line of "
                         "symmetry: the fold that matches.")
        sp["cons_A"] = ("Name the shapes, then the band.",
                        "Nomme les figures, puis la bande.")
        sp["a_sor"] = [8, 5, 4]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Count the sides. Write the answer.",
                        "Compte les côtés. Écris la réponse.")
        sp["b_items"] = ("shape", ["carré", "rectangle", "étoile"])
        sp["c_items"] = [("calc", "3 + 4", g.calc_val(3, "+", 4)),
                         ("calc", "4 + 5", g.calc_val(4, "+", 5)),
                         ("calc", "8 " + MOINS + " 3",
                          g.calc_val(8, MOINS, 3)),
                         ("calc", "10 " + MOINS + " 5",
                          g.calc_val(10, MOINS, 5)),
                         ("cmp", "8/9 : + petit ?", 8),
                         ("calc", "2 + 3", g.calc_val(2, "+", 3))]
        sp["astuce"] = "Je plis pour la symétrie."
        sp["dictee"] = [d(3), d(4), d(5), d(9)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Figures", "Triangle + carré : côtés au total ?",
             "Triangle + square: sides in all?", "côtés",
             g.calc_val(3, "+", 4)),
            ("Figures", "2 carrés : côtés au total ?",
             "2 squares: sides in all?", "côtés", 2 * 4),
            ("Deux étapes", "5 + 3, puis " + X + " 2. Combien ?",
             "5 plus 3, then " + X + " 2. How many?", "côtés",
             g.calc_val(g.calc_val(5, "+", 3), X, 2))]
        sp["aides"] = [
            "Aide · Help : 3 côtés + 4 côtés = 7 · seven.",
            "Aide · Help : 2 " + X + " 4 = 8 côtés · eight.",
            "Aide · Help : 5 + 3 = 8, puis 8 " + X + " 2 = 16 · step by "
            "step."]
        sp["defi"] = ("Carré + losange, côtés :", "", 2 * 4)
        sp["hw"] = [("calc", (3, "+", 3)),
                    ("calc", (4, "+", 4)),
                    ("calc", (5, MOINS, 3)),
                    ("calc", (2, X, 5)),
                    ("calc", (9, MOINS, 4)),
                    ("calc", (10, MOINS, 6)),
                    8, 5]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("2 carrés : côtés au total ?",
                       "2 squares: sides in all?", "côtés", 2 * 4)
        sp["t1"] = "Plie une feuille : trouve 1 axe de symétrie."
        sp["selfcheck"] = [
            ("Je nomme les figures.", "I can name the shapes."),
            ("Je trouve un axe de symétrie.",
             "I can find a line of symmetry."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 34:
        sp["tag"] = "Module 10 · Géométrie, données, bilan"
        sp["titre"] = ("Solides et données",
                       "Solids and data")
        sp["ligne_t"] = ("Le cube : 6 faces, 12 arêtes, 8 sommets. Le "
                         "tableau à double entrée trie les données.",
                         "The cube: 6 faces, 12 edges, 8 corners. The "
                         "two-way table sorts the data.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [18, 14, 11]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(6, "+", 12), (12, MOINS, 8),
                                  (8, MOINS, 6)])
        sp["c_items"] = [("calc", "6 + 12", g.calc_val(6, "+", 12)),
                         ("calc", "12 " + MOINS + " 8",
                          g.calc_val(12, MOINS, 8)),
                         ("calc", "8 " + MOINS + " 6",
                          g.calc_val(8, MOINS, 6)),
                         ("calc", "6 + 5", g.calc_val(6, "+", 5)),
                         ("cmp", "18/11 : + grand ?", 18),
                         ("calc", "2 " + X + " 6", mul(2, 6))]
        sp["astuce"] = "Faces, arêtes, sommets."
        sp["dictee"] = [d(6), d(12), d(8), d(18)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Solides", "Cube : faces + sommets ?",
             "Cube: faces + corners?", "au total",
             g.calc_val(6, "+", 8)),
            ("Solides", "Pyramide : 5 faces. + faces du cube ?",
             "Pyramid: 5 faces. Add the cube's faces?", "faces",
             g.calc_val(5, "+", 6)),
            ("Données", "4 boules rouges et 3 bleues. Total ?",
             "4 red balls and 3 blue balls. Total?", "boules",
             g.calc_val(4, "+", 3))]
        sp["aides"] = [
            "Aide · Help : 6 faces + 8 sommets = 14 · fourteen.",
            "Aide · Help : 5 + 6 = 11 faces · eleven.",
            "Aide · Help : 4 + 3 = 7 boules · seven."]
        sp["defi"] = ("Faces + arêtes du cube :", "",
                      g.calc_val(6, "+", 12))
        sp["hw"] = [("calc", (6, "+", 8)),
                    ("calc", (12, MOINS, 6)),
                    ("calc", (5, "+", 5)),
                    ("calc", (2, X, 8)),
                    ("calc", (18, MOINS, 12)),
                    ("calc", (8, MOINS, 5)),
                    14, 11]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Cube : faces + arêtes ?",
                       "Cube: faces + edges?", "au total",
                       g.calc_val(6, "+", 12))
        sp["t1"] = "Compte faces et arêtes d'une boîte."
        sp["selfcheck"] = [
            ("Je compte faces, arêtes, sommets.",
             "I count faces, edges, corners."),
            ("Je trie des données.", "I can sort data."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 35:
        sp["tag"] = "Module 10 · Géométrie, données, bilan"
        sp["titre"] = ("Bilan final — l'année CE2",
                       "Final check-up — the CE2 year")
        sp["ligne_t"] = ("Bilan final : tables, " + X + " posée, " + DIV
                         + ", +, −, fractions, mesures. 1 point par "
                         "réponse.",
                         "Final check: tables, written " + X + ", " + DIV
                         + ", +, −, fractions, measures. 1 point each.")
        sp["cons_A"] = ("Review the whole year: abacuses, then the "
                        "band.",
                        "Révise l'année : bouliers, puis bande.")
        sp["a_sor"] = [999, 990, 909]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Choose the strategy. Write the answer.",
                        "Choisis la technique. Écris la réponse.")
        sp["b_items"] = ("calc", [(6, X, 7), (18, DIV, 3),
                                  (23, X, 3)])
        sp["c_items"] = [("calc", "10 " + X + " 9", mul(10, 9)),
                         ("calc", "999 " + MOINS + " 90",
                          g.calc_val(999, MOINS, 90)),
                         ("cmp", "999/990 : + grand ?", 999),
                         ("calc", "8 " + X + " 9", mul(8, 9)),
                         ("calc", "36 " + DIV + " 6", divq(36, 6)),
                         ("calc", "23 " + X + " 3",
                          mul21(23, 3, sr=True))]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(999), d(42), d(69), d(990)]
        sp["eval_items"] = [("soroban", 999),
                            ("calc", (6, X, 7)),
                            ("calc", (18, DIV, 3)),
                            ("calc", (23, X, 3)),
                            ("calc", (95, MOINS, 6)),
                            ("pv", (1, 0, 0)),
                            ("calc", (45, DIV, 9)),
                            ("soroban", 990)]
        sp["eval_ans"] = [999, 42, 6, 69, 89, 100, 5, 990]
        sp["eval_consg"] = ("Choose the strategy and write the answer. "
                            "1 point each.",
                            "Choisis la technique et écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "10 groupes de 100 billes. Combien ?",
             "10 groups of 100 marbles. How many?", "billes", 10 * 100),
            ("Monnaie", "500 FCFA. On dépense 100 FCFA. Reste ?",
             "500 FCFA. Spend 100 FCFA. Left?", "FCFA",
             g.calc_val(500, MOINS, 100)),
            ("Deux étapes", "23 " + X + " 3, puis + 100. Combien ?",
             "23 " + X + " 3, then add 100. How many?", "perles",
             g.calc_val(mul21(23, 3, sr=True), "+", 100))]
        sp["aides"] = [
            "Aide · Help : 10 " + X + " 100 = 1000 — mille · one "
            "thousand.",
            "Aide · Help : 500 − 100 = 400 FCFA · four hundred.",
            "Aide · Help : 23 " + X + " 3 = 69, puis 69 + 100 = 169 · "
            "step by step."]
        sp["defi"] = ("7 " + X + " 8 :", "", mul(7, 8))
        sp["hw"] = [("calc", (7, X, 8)),
                    ("calc", (54, DIV, 9)),
                    ("calc", (32, X, 3)),
                    ("calc", (125, MOINS, 25)),
                    ("calc", (16, DIV, 4)),
                    ("calc", (12, X, 7)),
                    999, 990]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("12 groupes de 8 billes. Combien ?",
                       "12 groups of 8 marbles. How many?", "billes",
                       mul21(12, 8))
        sp["t1"] = "Récite tes tables et tes astuces."
        sp["selfcheck"] = [
            ("Je sais toute l'année CE2.", "I know the whole CE2 year."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(24, 36)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CE2", niv=5)


if __name__ == "__main__":
    main()
