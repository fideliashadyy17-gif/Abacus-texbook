#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CI — Modules M8 (S21-23 : écoute 0-100), M9 (S24-26 : formes/symétrie
observation), M10 (S27-29 : applications/monnaie) et M11 (S30-35 :
révision + bilans S33/S35). Évaluations notées /8 en S23, S26, S29,
S33, S35. DIRECT uniquement. Chaque réponse est CALCULÉE puis
vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

MOINS = "\u2212"
P1 = dict(nb=2, k=10,
          q_en="Each basket holds 10 mangoes. Count all the mangoes.",
          q_fr="Chaque panier contient 10 mangues. Compte toutes les "
               "mangues.",
          rows=[("10 + 10 =", 10 + 10)], unite="mangues")
AST_D = "Dizaines d'abord."
AST_DZ = "Dizaines ensemble."
AST_COTE = "Compte les côtés."
AST_ECOUTE = "Écoute, puis écris."

def make_spec(S):
    assert 21 <= S <= 35
    BF = {21: 91, 22: 21, 23: 51, 24: 11, 25: 61, 26: 31, 27: 41,
          28: 71, 29: 21, 30: 81, 31: 11, 32: 51, 33: 91, 34: 21,
          35: 41}
    HOLES = {21: (1, 5, 8), 22: (2, 6, 9), 23: (0, 4, 7), 24: (1, 4, 8),
             25: (2, 5, 9), 26: (0, 3, 8), 27: (2, 6, 9), 28: (1, 5, 8),
             29: (0, 4, 7), 30: (2, 5, 9), 31: (1, 6, 9), 32: (0, 3, 8),
             33: (2, 4, 7), 34: (1, 5, 9), 35: (0, 6, 8)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S], p1=dict(P1))
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    ansc = lambda items: [g.calc_val(*p) if k == "calc" else
                          (10 * p[0] + p[1] if k == "pv" else
                           (g.COTES[p] if k == "shape" else p))
                          for k, p in items]

    if S == 21:
        sp["tag"] = "Module 8 · Écoute 0-100"
        sp["titre"] = ("J'écoute les dizaines", "Listening: tens")
        sp["ligne_t"] = ("Écoute le nombre, montre-le au boulier, écris-le.",
                         "Hear the number, show it, write it.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [30, 70, 90]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [20, 50, 80])
        sp["c_items"] = [("calc", "30 + 20", 50), ("calc", "60 " + MOINS +
                         " 30", 30), ("cmp", "40 ou 80 : + grand ?", 80),
                         ("calc", "50 + 40", 90), ("calc", "70 " + MOINS +
                         " 10", 60), ("cmp", "20 ou 90 : + petit ?", 20)]
        sp["astuce"] = AST_ECOUTE
        sp["dictee"] = [d(10), d(30), d(50), d(90)]
        sp["problemes"] = [
            ("Dizaines", "4 dizaines de billes. Combien de billes ?",
             "4 tens of marbles. How many marbles?", "billes", 40),
            ("Monnaie", "9 pièces de 10 FCFA. Combien de FCFA ?",
             "9 ten-coins. How many FCFA?", "FCFA", 90),
            ("Deux étapes", "3 dizaines, puis 2 dizaines de plus. "
             "Combien ?",
             "3 tens, then 2 tens more. How many?", "billes", 50)]
        sp["aides"] = [
            "Aide · Help : 4 dizaines = 40 · count by tens.",
            "Aide · Help : 9 dizaines = 90 · count by tens.",
            "Aide · Help : 30 + 20 = 50 · tens together."]
        sp["defi"] = ("6 dizaines + 3 dizaines :", "", 90)
        sp["hw"] = [30, 12, 70, 25, 90, 41, 60, 88]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("7 dizaines de perles. Combien de perles ?",
                       "7 tens of beads. How many beads?", "perles", 70)
        sp["t1"] = "Écoute et écris 5 nombres à voix haute."
        sp["selfcheck"] = [
            ("J'écoute les dizaines.", "I can listen for tens."),
            ("Je montre le nombre au boulier.",
             "I can show it on the abacus."),
            ("J'écris 10, 20… 100.", "I can write 10, 20… 100."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 22:
        sp["tag"] = "Module 8 · Écoute 0-100"
        sp["titre"] = ("Écoute et écris", "Listen and write")
        sp["ligne_t"] = ("Le maître dit 47 : 4 dizaines, 7 unités. "
                         "Écris 47.",
                         "The teacher says 47: 4 tens, 7 ones. Write 47.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [47, 25, 63]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(34, "+", 25), (58, MOINS, 23),
                                  (41, "+", 36)])
        sp["c_items"] = [("cmp", "45 ou 54 : + grand ?", 54),
                         ("calc", "23 + 45", 68), ("cmp", "19 ou 91 : "
                         "+ petit ?", 19),
                         ("calc", "66 " + MOINS + " 32", 34),
                         ("cmp", "38 ou 83 : + grand ?", 83),
                         ("calc", "52 " + MOINS + " 21", 31)]
        sp["astuce"] = AST_D
        sp["dictee"] = [d(47), d(25), d(63), d(88)]
        sp["problemes"] = [
            ("Écoute", "Le maître dit 35. Écris 3 dizaines et 5 unités. "
             "Nombre ?",
             "The teacher says 35. Write it: 3 tens, 5 ones. Number?",
             "", 35),
            ("Monnaie", "68 FCFA. On dépense 24 FCFA. Combien "
             "reste-t-il ?",
             "68 FCFA. Spend 24 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "75 perles. On enlève 31, puis 22. Combien ?",
             "75 beads. Take away 31, then 22. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 3 dizaines, puis 5 · thirty-five.",
            "Aide · Help : 60 − 20 = 40, 8 − 4 = 4 · forty-four.",
            "Aide · Help : 75 − 31 = 44, puis 44 − 22 = 22 · step by step."]
        sp["defi"] = ("Écoute : 5 dizaines et 9 unités :", "", 59)
        sp["hw"] = [("calc", (43, "+", 26)), ("calc", (67, MOINS, 24)),
                    ("calc", (52, "+", 35)), ("calc", (89, MOINS, 56)),
                    ("calc", (25, "+", 14)), ("calc", (96, MOINS, 62)),
                    ("calc", (61, "+", 28)), ("calc", (78, MOINS, 45))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("Écoute : 4 dizaines et 6 unités. Combien ?",
                       "Listen: 4 tens and 6 ones. How many?", "", 46)
        sp["t1"] = "Écoute et écris 5 nombres entre 20 et 99."
        sp["selfcheck"] = [
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("Je décompose en dizaines et unités.",
             "I can split tens and ones."),
            ("Je calcule 34 + 25.", "I can work out 34 + 25."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 23:
        sp["tag"] = "Module 8 · Écoute 0-100"
        sp["titre"] = ("Le point — écouter", "Check-up — listening")
        sp["ligne_t"] = ("Écoute, montre au boulier, écris. 1 point par "
                         "réponse.",
                         "Listen, show, write. 1 point each.")
        sp["cons_A"] = ("Review listening: abacuses, then the band.",
                        "Révise l'écoute : bouliers, puis bande.")
        sp["a_sor"] = [51, 84, 16]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(53, "+", 24), (77, MOINS, 42),
                                  (35, "+", 41)])
        sp["c_items"] = [("cmp", "6 dizaines", 60), ("calc", "44 + 33", 77),
                         ("cmp", "2 dizaines et 8 unités", 28),
                         ("calc", "85 " + MOINS + " 51", 34),
                         ("cmp", "7 dizaines", 70),
                         ("calc", "29 " + MOINS + " 14", 15)]
        sp["astuce"] = AST_ECOUTE
        sp["dictee"] = [d(51), d(84), d(16), d(93)]
        sp["eval_items"] = [("soroban", 91), ("soroban", 40),
                            ("soroban", 17), ("soroban", 85),
                            ("soroban", 32), ("soroban", 60),
                            ("soroban", 78), ("soroban", 24)]
        sp["eval_ans"] = [91, 40, 17, 85, 32, 60, 78, 24]
        sp["eval_consg"] = ("Listen, read the abacus, write the number. "
                            "1 point each.",
                            "Écoute, lis le boulier, écris le nombre. "
                            "1 point par réponse.")
        sp["problemes"] = [
            ("Écoute", "Le maître dit 62. 6 dizaines et 2 unités. "
             "Nombre ?",
             "The teacher says 62: 6 tens, 2 ones. Number?", "", 62),
            ("Monnaie", "76 FCFA. On dépense 32 FCFA. Combien "
             "reste-t-il ?",
             "76 FCFA. Spend 32 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "98 perles. On enlève 45, puis 31. Combien ?",
             "98 beads. Take away 45, then 31. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 6 dizaines, puis 2 · sixty-two.",
            "Aide · Help : 70 − 30 = 40, 6 − 2 = 4 · forty-four.",
            "Aide · Help : 98 − 45 = 53, puis 53 − 31 = 22 · step by step."]
        sp["defi"] = ("Écoute : 8 dizaines et 1 unité :", "", 81)
        sp["hw"] = [44, 19, 73, 55, 91, 28, 60, 37]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("Écoute : 3 dizaines et 7 unités. Combien ?",
                       "Listen: 3 tens and 7 ones. How many?", "", 37)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 24:
        sp["tag"] = "Module 9 · Formes et symétrie"
        sp["titre"] = ("Formes et côtés", "Shapes and sides")
        sp["ligne_t"] = ("Le triangle a 3 côtés, le carré 4, l'étoile 5.",
                         "Triangle 3 sides, square 4, star 5.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [33, 44, 55]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Count the sides. Write the answer.",
                        "Compte les côtés. Écris la réponse.")
        sp["b_items"] = ("shape", ["triangle", "carré", "étoile"])
        sp["c_items"] = [("cmp", "triangle", 3), ("calc", "33 + 44", 77),
                         ("cmp", "carré", 4), ("calc", "55 " + MOINS +
                         " 33", 22),
                         ("cmp", "étoile", 5), ("calc", "44 + 55", 99)]
        sp["astuce"] = AST_COTE
        sp["dictee"] = [d(33), d(44), d(55), d(45)]
        sp["problemes"] = [
            ("Côtés", "Une feuille a 4 côtés. Deux feuilles ? Combien de "
             "côtés ?",
             "A sheet has 4 sides. Two sheets: how many sides?", "côtés",
             8),
            ("Formes", "3 triangles : combien de côtés en tout ?",
             "3 triangles: how many sides in all?", "côtés", 9),
            ("Deux étapes", "2 carrés et 1 étoile : combien de côtés ?",
             "2 squares and 1 star: how many sides?", "côtés", 13)]
        sp["aides"] = [
            "Aide · Help : 4 + 4 = 8 · two squares.",
            "Aide · Help : 3 côtés, 3 fois · 3 + 3 + 3 = 9.",
            "Aide · Help : 4 + 4 = 8, puis 8 + 5 = 13 · sides."]
        sp["defi"] = ("Triangle + carré, côtés :", "", 7)
        sp["hw"] = [3, 4, 5, 4, 3, 5, 4, 3]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("1 carré et 1 triangle : combien de côtés ?",
                       "1 square and 1 triangle: how many sides?",
                       "côtés", 7)
        sp["t1"] = "Montre 3 objets et compte leurs côtés."
        sp["selfcheck"] = [
            ("Je reconnais triangle, carré, étoile.",
             "I know triangle, square, star."),
            ("Je compte les côtés.", "I can count the sides."),
            ("Je montre les formes autour de moi.",
             "I can find shapes around me."),
            ("Je vois les formes dans ma tête.",
             "I can see the shapes in my head.")]

    elif S == 25:
        sp["tag"] = "Module 9 · Formes et symétrie"
        sp["titre"] = ("Symétrie — observation", "Symmetry — looking")
        sp["ligne_t"] = ("Plie en deux : les deux moitiés sont pareilles. "
                         "C'est symétrique !",
                         "Fold in two: both halves match. Symmetric!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [64, 46, 82]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Count the sides. Write the answer.",
                        "Compte les côtés. Écris la réponse.")
        sp["b_items"] = ("shape", ["carré", "rectangle", "triangle"])
        sp["c_items"] = [("cmp", "rectangle", 4), ("calc", "46 + 24", 70),
                         ("cmp", "carré", 4), ("calc", "82 " + MOINS +
                         " 41", 41),
                         ("cmp", "étoile", 5), ("calc", "64 " + MOINS +
                         " 32", 32)]
        sp["astuce"] = AST_COTE
        sp["dictee"] = [d(64), d(46), d(82), d(28)]
        sp["problemes"] = [
            ("Symétrie", "Une feuille pliée en deux : 2 moitiés pareilles. "
             "1 moitié = combien de carrés, si 8 en tout ?",
             "A folded sheet: 2 equal halves. One half = how many squares "
             "of 8?", "carrés", 4),
            ("Côtés", "2 rectangles : combien de côtés en tout ?",
             "2 rectangles: how many sides in all?", "côtés", 8),
            ("Deux étapes", "3 étoiles et 1 triangle : combien de côtés ?",
             "3 stars and 1 triangle: how many sides?", "côtés", 18)]
        sp["aides"] = [
            "Aide · Help : 8 = 4 + 4 · two equal halves.",
            "Aide · Help : 4 + 4 = 8 · two rectangles.",
            "Aide · Help : 5 + 5 + 5 = 15, puis 15 + 3 = 18 · sides."]
        sp["defi"] = ("Carré + rectangle, côtés :", "", 8)
        sp["hw"] = [("calc", (23, "+", 14)), 5,
                    ("calc", (44, MOINS, 21)), 3,
                    ("calc", (32, "+", 25)), 4,
                    ("calc", (70, MOINS, 30)), 5]
        sp["hw_ans"] = [g.calc_val(*it[1]) if not isinstance(it, int)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("1 étoile et 1 triangle : combien de côtés ?",
                       "1 star and 1 triangle: how many sides?",
                       "côtés", 8)
        sp["t1"] = "Trouve 2 objets symétriques autour de toi."
        sp["selfcheck"] = [
            ("Je sais ce qu'est la symétrie.", "I know what symmetry is."),
            ("Je plie en deux dans ma tête.", "I can fold in my head."),
            ("Je compte les côtés.", "I can count the sides."),
            ("Je vois les formes dans ma tête.",
             "I can see the shapes in my head.")]

    elif S == 26:
        sp["tag"] = "Module 9 · Formes et symétrie"
        sp["titre"] = ("Le point — formes", "Check-up — shapes")
        sp["ligne_t"] = ("Formes, côtés, symétrie. 1 point par réponse.",
                         "Shapes, sides, symmetry. 1 point each.")
        sp["cons_A"] = ("Review shapes: abacuses, then the band.",
                        "Révise les formes : bouliers, puis bande.")
        sp["a_sor"] = [36, 63, 29]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Count the sides. Write the answer.",
                        "Compte les côtés. Écris la réponse.")
        sp["b_items"] = ("shape", ["étoile", "triangle", "carré"])
        sp["c_items"] = [("cmp", "carré", 4), ("calc", "36 + 63", 99),
                         ("cmp", "rectangle", 4), ("calc", "63 " + MOINS +
                         " 30", 33),
                         ("cmp", "triangle", 3), ("calc", "29 + 70", 99)]
        sp["astuce"] = AST_COTE
        sp["dictee"] = [d(36), d(63), d(29), d(92)]
        sp["eval_items"] = [("shape", "triangle"), ("soroban", 45),
                            ("shape", "carré"), ("calc", (56, MOINS, 21)),
                            ("shape", "étoile"), ("soroban", 80),
                            ("calc", (34, "+", 25)),
                            ("shape", "rectangle")]
        sp["eval_ans"] = ansc(sp["eval_items"])
        sp["eval_consg"] = ("Count the sides or read the abacus. Write the "
                            "answer. 1 point each.",
                            "Compte les côtés ou lis le boulier. Écris la "
                            "réponse. 1 point par réponse.")
        sp["problemes"] = [
            ("Côtés", "1 triangle et 1 étoile : combien de côtés ?",
             "1 triangle and 1 star: how many sides?", "côtés", 8),
            ("Symétrie", "10 carrés en 2 moitiés pareilles. 1 moitié ?",
             "10 squares in 2 equal halves. One half?", "carrés", 5),
            ("Deux étapes", "4 triangles et 2 étoiles : combien de "
             "côtés ?",
             "4 triangles and 2 stars: how many sides?", "côtés", 22)]
        sp["aides"] = [
            "Aide · Help : 3 + 5 = 8 · sides.",
            "Aide · Help : 10 = 5 + 5 · two equal halves.",
            "Aide · Help : 3 + 3 + 3 + 3 = 12, puis 12 + 10 = 22 · sides."]
        sp["defi"] = ("2 carrés + 1 triangle, côtés :", "", 11)
        sp["hw"] = [("calc", (45, MOINS, 23)), ("calc", (34, "+", 41)),
                    ("calc", (66, MOINS, 42)), ("calc", (25, "+", 53)),
                    ("calc", (87, MOINS, 35)), ("calc", (18, "+", 61)),
                    ("calc", (90, MOINS, 60)), ("calc", (47, "+", 32))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("3 triangles : combien de côtés en tout ?",
                       "3 triangles: how many sides in all?", "côtés", 9)
        sp["t1"] = "Dessine une forme et compte les côtés."

    elif S == 27:
        sp["tag"] = "Module 10 · Applications et monnaie"
        sp["titre"] = ("La monnaie — FCFA", "Money — FCFA")
        sp["ligne_t"] = ("Les pièces de 10 FCFA : 6 pièces = 60 FCFA.",
                         "Ten-FCFA coins: 6 coins = 60 FCFA.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [60, 30, 50]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(30, "+", 20), (60, MOINS, 40),
                                  (40, "+", 50)])
        sp["c_items"] = [("calc", "20 + 30", 50), ("calc", "90 " + MOINS +
                         " 40", 50), ("cmp", "50 ou 70 : + grand ?", 70),
                         ("calc", "60 + 30", 90), ("calc", "80 " + MOINS +
                         " 50", 30), ("cmp", "60 ou 90 : + petit ?", 60)]
        sp["astuce"] = AST_DZ
        sp["dictee"] = [d(60), d(30), d(50), d(20)]
        sp["problemes"] = [
            ("Monnaie", "6 pièces de 10 FCFA. Combien de FCFA ?",
             "6 ten-coins. How many FCFA?", "FCFA", 60),
            ("Monnaie", "80 FCFA. On dépense 30 FCFA. Combien "
             "reste-t-il ?",
             "80 FCFA. Spend 30 FCFA. How much is left?", "FCFA", 50),
            ("Deux étapes", "50 FCFA + 20 FCFA, puis on dépense 10 FCFA. "
             "Reste ?",
             "50 FCFA + 20 FCFA, then spend 10 FCFA. Left?", "FCFA", 60)]
        sp["aides"] = [
            "Aide · Help : 10, 20, 30, 40, 50, 60 · count by tens.",
            "Aide · Help : 80 − 30 = 50 · tens together.",
            "Aide · Help : 50 + 20 = 70, puis 70 − 10 = 60 · step by step."]
        sp["defi"] = ("7 pièces de 10 FCFA :", "", 70)
        sp["hw"] = [("calc", (20, "+", 40)), ("calc", (90, MOINS, 30)),
                    ("calc", (30, "+", 50)), ("calc", (70, MOINS, 20)),
                    ("calc", (60, "+", 30)), ("calc", (80, MOINS, 60)),
                    ("calc", (40, "+", 40)), ("calc", (100, MOINS, 50))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("8 pièces de 10 FCFA. Combien de FCFA ?",
                       "8 ten-coins. How many FCFA?", "FCFA", 80)
        sp["t1"] = "Compte tes pièces de 10 en 10."
        sp["selfcheck"] = [
            ("Je compte les pièces de 10.", "I count ten-coins."),
            ("Je calcule l'argent qui reste.", "I can work out change."),
            ("Je montre 60 FCFA au boulier.", "I can show 60 FCFA."),
            ("Je vois les pièces dans ma tête.",
             "I can see the coins in my head.")]

    elif S == 28:
        sp["tag"] = "Module 10 · Applications et monnaie"
        sp["titre"] = ("Applications — la classe", "Uses — the classroom")
        sp["ligne_t"] = ("Les maths sont partout : crayons, perles, "
                         "mangues, FCFA.",
                         "Math is everywhere: pencils, beads, FCFA.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [72, 45, 18]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(45, "+", 32), (78, MOINS, 54),
                                  (23, "+", 56)])
        sp["c_items"] = [("calc", "34 + 45", 79), ("calc", "89 " + MOINS +
                         " 56", 33), ("cmp", "67 ou 76 : + grand ?", 76),
                         ("calc", "52 + 36", 88), ("calc", "94 " + MOINS +
                         " 62", 32), ("cmp", "48 ou 84 : + petit ?", 48)]
        sp["astuce"] = AST_DZ
        sp["dictee"] = [d(72), d(45), d(18), d(39)]
        sp["problemes"] = [
            ("Classe", "34 crayons + 23 crayons. Combien de crayons ?",
             "34 pencils + 23 pencils. How many?", "crayons", 57),
            ("Monnaie", "66 FCFA. On dépense 25 FCFA. Combien "
             "reste-t-il ?",
             "66 FCFA. Spend 25 FCFA. How much is left?", "FCFA", 41),
            ("Deux étapes", "86 perles. On enlève 32, puis 41. Combien ?",
             "86 beads. Take away 32, then 41. How many?", "perles", 13)]
        sp["aides"] = [
            "Aide · Help : 30 + 20 = 50, 4 + 3 = 7 · fifty-seven.",
            "Aide · Help : 60 − 20 = 40, 6 − 5 = 1 · forty-one.",
            "Aide · Help : 86 − 32 = 54, puis 54 − 41 = 13 · step by step."]
        sp["defi"] = ("27 crayons + 45 crayons :", "", 72)
        sp["hw"] = [24, ("calc", (56, MOINS, 23)), 47,
                    ("calc", (33, "+", 45)), 91,
                    ("calc", (78, MOINS, 34)), 16,
                    ("calc", (62, "+", 27))]
        sp["hw_ans"] = [it if isinstance(it, int) else g.calc_val(*it[1])
                        for it in sp["hw"]]
        sp["hw_pb"] = ("42 crayons + 36 crayons. Combien ?",
                       "42 pencils + 36 pencils. How many?", "crayons", 78)
        sp["t1"] = "Trouve 2 additions dans la classe."
        sp["selfcheck"] = [
            ("Je résous des problèmes vrais.", "I solve real problems."),
            ("Je choisis + ou −.", "I choose + or −."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 29:
        sp["tag"] = "Module 10 · Applications et monnaie"
        sp["titre"] = ("Le point — applications", "Check-up — uses")
        sp["ligne_t"] = ("Problèmes : lis, calcule, écris. 1 point par "
                         "réponse.",
                         "Problems: read, work out, write. 1 point each.")
        sp["cons_A"] = ("Review uses: abacuses, then the band.",
                        "Révise les applications : bouliers, puis bande.")
        sp["a_sor"] = [55, 90, 27]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(36, "+", 41), (85, MOINS, 52),
                                  (44, "+", 33)])
        sp["c_items"] = [("calc", "45 + 23", 68), ("cmp", "5 dizaines",
                         50), ("calc", "78 " + MOINS + " 45", 33),
                         ("cmp", "8 dizaines", 80), ("calc", "26 + 62", 88),
                         ("calc", "99 " + MOINS + " 34", 65)]
        sp["astuce"] = AST_DZ
        sp["dictee"] = [d(55), d(90), d(27), d(82)]
        sp["eval_items"] = [("calc", (45, MOINS, 12)),
                            ("calc", (23, "+", 34)),
                            ("calc", (60, MOINS, 40)),
                            ("calc", (17, "+", 22)),
                            ("calc", (88, MOINS, 35)),
                            ("calc", (40, "+", 28)),
                            ("calc", (75, MOINS, 42)),
                            ("calc", (51, "+", 26))]
        sp["eval_ans"] = ansc(sp["eval_items"])
        sp["eval_consg"] = ("Work out. Write the answer. 1 point each.",
                            "Calcule. Écris la réponse. 1 point par "
                            "réponse.")
        sp["problemes"] = [
            ("Monnaie", "95 FCFA. On dépense 43 FCFA. Combien "
             "reste-t-il ?",
             "95 FCFA. Spend 43 FCFA. How much is left?", "FCFA", 52),
            ("Classe", "27 cahiers + 41 cahiers. Combien de cahiers ?",
             "27 notebooks + 41 notebooks. How many?", "cahiers", 68),
            ("Deux étapes", "97 perles. On enlève 34, puis 42. Combien ?",
             "97 beads. Take away 34, then 42. How many?", "perles", 21)]
        sp["aides"] = [
            "Aide · Help : 90 − 40 = 50, 5 − 3 = 2 · fifty-two.",
            "Aide · Help : 20 + 40 = 60, 7 + 1 = 8 · sixty-eight.",
            "Aide · Help : 97 − 34 = 63, puis 63 − 42 = 21 · step by step."]
        sp["defi"] = ("63 FCFA − 31 FCFA :", "", 32)
        sp["hw"] = [("calc", (54, "+", 24)), ("calc", (88, MOINS, 45)),
                    ("calc", (37, "+", 42)), ("calc", (96, MOINS, 63)),
                    ("calc", (45, "+", 54)), ("calc", (77, MOINS, 26)),
                    ("calc", (12, "+", 66)), ("calc", (99, MOINS, 58))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("34 FCFA + 25 FCFA. Combien de FCFA ?",
                       "34 FCFA + 25 FCFA. How many FCFA?", "FCFA", 59)
        sp["t1"] = "Invente 2 problèmes avec des FCFA."

    elif S == 30:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — bouliers et bandes",
                       "Review — abacuses and bands")
        sp["ligne_t"] = ("Tout revoir : lis le boulier, complète la "
                         "bande, écris.",
                         "Review all: read, complete, write.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [83, 56, 92]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(53, "+", 34), (87, MOINS, 45),
                                  (26, "+", 61)])
        sp["c_items"] = [("cmp", "9 dizaines et 2 unités", 92),
                         ("calc", "45 + 34", 79), ("cmp", "29 ou 92 : "
                         "+ grand ?", 92),
                         ("calc", "76 " + MOINS + " 42", 34),
                         ("cmp", "3 dizaines et 7 unités", 37),
                         ("calc", "55 + 44", 99)]
        sp["astuce"] = AST_D
        sp["dictee"] = [d(83), d(56), d(92), d(30)]
        sp["problemes"] = [
            ("Valeur", "9 dizaines et 2 unités de perles. Combien ?",
             "9 tens and 2 ones of beads. How many?", "perles", 92),
            ("Monnaie", "84 FCFA. On dépense 42 FCFA. Combien "
             "reste-t-il ?",
             "84 FCFA. Spend 42 FCFA. How much is left?", "FCFA", 42),
            ("Deux étapes", "99 perles. On enlève 45, puis 32. Combien ?",
             "99 beads. Take away 45, then 32. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 90, puis 91 à 92 · ninety-two.",
            "Aide · Help : 80 − 40 = 40, 4 − 2 = 2 · forty-two.",
            "Aide · Help : 99 − 45 = 54, puis 54 − 32 = 22 · step by step."]
        sp["defi"] = ("8 dizaines et 5 unités :", "", 85)
        sp["hw"] = [58, ("calc", (45, "+", 34)), 76,
                    ("calc", (89, MOINS, 56)), 23,
                    ("calc", (67, MOINS, 32)), 90,
                    ("calc", (54, "+", 35))]
        sp["hw_ans"] = [it if isinstance(it, int) else g.calc_val(*it[1])
                        for it in sp["hw"]]
        sp["hw_pb"] = ("6 dizaines et 3 unités de billes. Combien ?",
                       "6 tens and 3 ones of marbles. How many?",
                       "billes", 63)
        sp["t1"] = "Compte de 1 à 100 à voix haute."
        sp["selfcheck"] = [
            ("Je lis les bouliers 0-99.", "I read abacuses 0-99."),
            ("Je complète les bandes.", "I can complete the bands."),
            ("Je décompose en dizaines.", "I can split tens."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 31:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — calculs", "Review — working out")
        sp["ligne_t"] = ("Additions et soustractions, sans retenue ni "
                         "emprunt.",
                         "Add and subtract, no carry, no borrow.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [48, 71, 14]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(42, "+", 36), (68, MOINS, 25),
                                  (54, "+", 23)])
        sp["c_items"] = [("calc", "35 + 24", 59), ("calc", "96 " + MOINS +
                         " 62", 34), ("cmp", "47 ou 74 : + petit ?", 47),
                         ("calc", "23 + 56", 79), ("calc", "87 " + MOINS +
                         " 45", 42), ("cmp", "38 ou 83 : + petit ?", 38)]
        sp["astuce"] = AST_DZ
        sp["dictee"] = [d(48), d(71), d(14), d(86)]
        sp["problemes"] = [
            ("Addition", "43 billes + 36 billes. Combien de billes ?",
             "43 marbles + 36 marbles. How many?", "billes", 79),
            ("Retrait", "78 œufs. On en casse 24. Combien restent ?",
             "78 eggs. 24 break. How many are left?", "œufs", 54),
            ("Deux étapes", "94 perles. On enlève 43, puis 21. Combien ?",
             "94 beads. Take away 43, then 21. How many?", "perles", 30)]
        sp["aides"] = [
            "Aide · Help : 40 + 30 = 70, 3 + 6 = 9 · seventy-nine.",
            "Aide · Help : 70 − 20 = 50, 8 − 4 = 4 · fifty-four.",
            "Aide · Help : 94 − 43 = 51, puis 51 − 21 = 30 · step by step."]
        sp["defi"] = ("52 + 36, puis − 20 :", "", 68)
        sp["hw"] = [("calc", (33, "+", 45)), ("calc", (87, MOINS, 42)),
                    ("calc", (26, "+", 52)), ("calc", (95, MOINS, 64)),
                    ("calc", (17, "+", 61)), ("calc", (76, MOINS, 34)),
                    ("calc", (45, "+", 54)), ("calc", (99, MOINS, 78))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("53 billes + 36 billes. Combien ?",
                       "53 marbles + 36 marbles. How many?", "billes", 89)
        sp["t1"] = "Récite 5 additions sans retenue."
        sp["selfcheck"] = [
            ("J'additionne sans retenue.", "I add without carry."),
            ("Je soustrais sans emprunt.", "I subtract without borrow."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 32:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — formes et monnaie",
                       "Review — shapes and money")
        sp["ligne_t"] = ("Côtés et FCFA : compte, ajoute, soustrais.",
                         "Sides and FCFA: count, add, subtract.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [65, 37, 80]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Shapes or money. Write the answer.",
                        "Formes ou monnaie. Écris la réponse.")
        sp["b_items"] = ("mix", [("shape", "carré"), ("calc", (30, "+", 40)),
                                 ("shape", "étoile")])
        sp["c_items"] = [("cmp", "triangle", 3), ("calc", "20 + 60", 80),
                         ("cmp", "rectangle", 4), ("calc", "90 " + MOINS +
                         " 50", 40), ("cmp", "étoile", 5),
                         ("calc", "45 " + MOINS + " 21", 24)]
        sp["astuce"] = AST_COTE
        sp["dictee"] = [d(65), d(37), d(80), d(19)]
        sp["problemes"] = [
            ("Côtés", "2 triangles et 1 carré : combien de côtés ?",
             "2 triangles and 1 square: how many sides?", "côtés", 10),
            ("Monnaie", "70 FCFA. On dépense 25 FCFA. Combien "
             "reste-t-il ?",
             "70 FCFA. Spend 25 FCFA. How much is left?", "FCFA", 45),
            ("Deux étapes", "88 perles. On enlève 34, puis 42. Combien ?",
             "88 beads. Take away 34, then 42. How many?", "perles", 12)]
        sp["aides"] = [
            "Aide · Help : 3 + 3 = 6, puis 6 + 4 = 10 · sides.",
            "Aide · Help : 70 − 20 = 50, 0 − 5 : prends dans les "
            "dizaines · 45.",
            "Aide · Help : 88 − 34 = 54, puis 54 − 42 = 12 · step by step."]
        sp["defi"] = ("2 étoiles + 1 triangle, côtés :", "", 13)
        sp["hw"] = [4, ("calc", (40, "+", 30)), 3,
                    ("calc", (80, MOINS, 40)), 5,
                    ("calc", (25, "+", 53)), 4,
                    ("calc", (95, MOINS, 62))]
        sp["hw_ans"] = [it if isinstance(it, int) else g.calc_val(*it[1])
                        for it in sp["hw"]]
        sp["hw_pb"] = ("1 étoile et 1 carré : combien de côtés ?",
                       "1 star and 1 square: how many sides?", "côtés", 9)
        sp["t1"] = "Compte les côtés de 4 objets."
        sp["selfcheck"] = [
            ("Je compte les côtés.", "I can count the sides."),
            ("Je calcule des FCFA.", "I can work out FCFA."),
            ("Je choisis la bonne opération.", "I choose the operation."),
            ("Je vois les formes dans ma tête.",
             "I can see the shapes in my head.")]

    elif S == 33:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan 1 — tout ensemble",
                       "Check-up 1 — all together")
        sp["ligne_t"] = ("Bouliers, calculs, valeur, formes. 1 point par "
                         "réponse.",
                         "Abacuses, sums, value, shapes. 1 point each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [62, 35, 94]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(62, MOINS, 40), (35, "+", 24),
                                  (74, MOINS, 51)])
        sp["c_items"] = [("cmp", "6 dizaines et 2 unités", 62),
                         ("calc", "43 + 45", 88), ("cmp", "carré", 4),
                         ("calc", "86 " + MOINS + " 53", 33),
                         ("cmp", "9 dizaines", 90),
                         ("calc", "18 + 71", 89)]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(62), d(35), d(94), d(47)]
        sp["eval_items"] = [("soroban", 62), ("calc", (45, MOINS, 23)),
                            ("pv", (7, 4)), ("shape", "carré"),
                            ("soroban", 90), ("calc", (36, "+", 41)),
                            ("pv", (5, 8)), ("calc", (74, MOINS, 50))]
        sp["eval_ans"] = ansc(sp["eval_items"])
        sp["eval_consg"] = ("Read, work out, decompose, count sides. Write "
                            "the answer. 1 point each.",
                            "Lis, calcule, décompose, compte les côtés. "
                            "Écris la réponse. 1 point par réponse.")
        sp["problemes"] = [
            ("Valeur", "7 dizaines et 4 unités de perles. Combien ?",
             "7 tens and 4 ones of beads. How many?", "perles", 74),
            ("Monnaie", "66 FCFA. On dépense 24 FCFA. Combien "
             "reste-t-il ?",
             "66 FCFA. Spend 24 FCFA. How much is left?", "FCFA", 42),
            ("Deux étapes", "92 perles. On enlève 41, puis 30. Combien ?",
             "92 beads. Take away 41, then 30. How many?", "perles", 21)]
        sp["aides"] = [
            "Aide · Help : 70, puis 71 à 74 · seventy-four.",
            "Aide · Help : 60 − 20 = 40, 6 − 4 = 2 · forty-two.",
            "Aide · Help : 92 − 41 = 51, puis 51 − 30 = 21 · step by step."]
        sp["defi"] = ("3 dizaines et 6 unités, + 40 :", "", 76)
        sp["hw"] = [("calc", (35, "+", 42)), ("calc", (78, MOINS, 45)),
                    ("calc", (27, "+", 51)), ("calc", (96, MOINS, 64)),
                    ("calc", (54, "+", 23)), ("calc", (87, MOINS, 35)),
                    ("calc", (46, "+", 32)), ("calc", (99, MOINS, 57))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("5 dizaines et 2 unités d'œufs. Combien d'œufs ?",
                       "5 tens and 2 ones of eggs. How many eggs?",
                       "œufs", 52)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 34:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — problèmes et dictées",
                       "Review — problems and dictation")
        sp["ligne_t"] = ("Écoute, résous, vérifie. Dernière ligne droite !",
                         "Listen, solve, check. Last stretch!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [29, 76, 50]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(31, "+", 45), (66, MOINS, 34),
                                  (53, "+", 25)])
        sp["c_items"] = [("cmp", "2 dizaines et 9 unités", 29),
                         ("calc", "34 + 42", 76), ("cmp", "5 dizaines",
                         50), ("calc", "75 " + MOINS + " 43", 32),
                         ("cmp", "70 ou 90 : + petit ?", 70),
                         ("calc", "63 " + MOINS + " 21", 42)]
        sp["astuce"] = AST_D
        sp["dictee"] = [d(29), d(76), d(50), d(93)]
        sp["problemes"] = [
            ("Écoute", "Le maître dit 38. 3 dizaines et 8 unités. "
             "Nombre ?",
             "The teacher says 38: 3 tens, 8 ones. Number?", "", 38),
            ("Monnaie", "57 FCFA. On dépense 23 FCFA. Combien "
             "reste-t-il ?",
             "57 FCFA. Spend 23 FCFA. How much is left?", "FCFA", 34),
            ("Deux étapes", "86 perles. On enlève 32, puis 43. Combien ?",
             "86 beads. Take away 32, then 43. How many?", "perles", 11)]
        sp["aides"] = [
            "Aide · Help : 30, puis 31 à 38 · thirty-eight.",
            "Aide · Help : 50 − 20 = 30, 7 − 3 = 4 · thirty-four.",
            "Aide · Help : 86 − 32 = 54, puis 54 − 43 = 11 · step by step."]
        sp["defi"] = ("Écoute : 6 dizaines et 8 unités :", "", 68)
        sp["hw"] = [39, ("calc", (44, "+", 35)), 58,
                    ("calc", (92, MOINS, 61)), 71,
                    ("calc", (26, "+", 43)), 84,
                    ("calc", (75, MOINS, 52))]
        sp["hw_ans"] = [it if isinstance(it, int) else g.calc_val(*it[1])
                        for it in sp["hw"]]
        sp["hw_pb"] = ("Écoute : 2 dizaines et 4 unités. Combien ?",
                       "Listen: 2 tens and 4 ones. How many?", "", 24)
        sp["t1"] = "Écoute et écris 5 nombres à voix haute."
        sp["selfcheck"] = [
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("Je résous les problèmes.", "I can solve the problems."),
            ("Je vérifie mes réponses.", "I can check my answers."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    else:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan 2 — l'année CI", "Check-up 2 — the CI year")
        sp["ligne_t"] = ("De 0 à 100 : tout ce que tu sais ! 1 point par "
                         "réponse.",
                         "0 to 100: all you know! 1 point each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [47, 93, 58]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(58, MOINS, 34), (27, "+", 52),
                                  (96, MOINS, 54)])
        sp["c_items"] = [("cmp", "4 dizaines et 7 unités", 47),
                         ("calc", "35 + 42", 77), ("cmp", "étoile", 5),
                         ("calc", "89 " + MOINS + " 56", 33),
                         ("cmp", "9 dizaines et 3 unités", 93),
                         ("calc", "24 + 63", 87)]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(47), d(93), d(58), d(81)]
        sp["eval_items"] = [("soroban", 47), ("calc", (58, MOINS, 34)),
                            ("pv", (9, 3)), ("calc", (27, "+", 52)),
                            ("soroban", 70), ("shape", "triangle"),
                            ("calc", (96, MOINS, 54)), ("pv", (1, 9))]
        sp["eval_ans"] = ansc(sp["eval_items"])
        sp["eval_consg"] = ("Read, work out, decompose, count sides. Write "
                            "the answer. 1 point each.",
                            "Lis, calcule, décompose, compte les côtés. "
                            "Écris la réponse. 1 point par réponse.")
        sp["problemes"] = [
            ("Valeur", "4 dizaines et 7 unités de billes. Combien ?",
             "4 tens and 7 ones of marbles. How many?", "billes", 47),
            ("Monnaie", "78 FCFA. On dépense 34 FCFA. Combien "
             "reste-t-il ?",
             "78 FCFA. Spend 34 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "95 perles. On enlève 42, puis 31. Combien ?",
             "95 beads. Take away 42, then 31. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 40, puis 41 à 47 · forty-seven.",
            "Aide · Help : 70 − 30 = 40, 8 − 4 = 4 · forty-four.",
            "Aide · Help : 95 − 42 = 53, puis 53 − 31 = 22 · step by step."]
        sp["defi"] = ("7 dizaines et 2 unités, + 20 :", "", 92)
        sp["hw"] = [("calc", (46, "+", 33)), ("calc", (79, MOINS, 45)),
                    ("calc", (52, "+", 27)), ("calc", (94, MOINS, 62)),
                    ("calc", ("35", "+", "41") if False else (35, "+", 41)),
                    ("calc", (88, MOINS, 36)), ("calc", (23, "+", 56)),
                    ("calc", (97, MOINS, 45))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("3 dizaines et 8 unités de perles. Combien ?",
                       "3 tens and 8 ones of beads. How many?",
                       "perles", 38)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(21, 36)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CI", niv=2)

if __name__ == "__main__":
    main()
