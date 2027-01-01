#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KG — Modules M7 (S18-20 : motifs et suites) et M8 (S21-23 : formes et
images, observation). Réutilise le gabarit maternelle build_kg_m1m2.py :
cartes suites (« 2, 4, 6, ? »), cartes formes (côtés à compter),
évaluations notées /8 en S20 (suites) et S23 (formes + révision).
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

HOLES = {18: (1, 5, 7), 19: (2, 6, 9), 20: (0, 4, 8),
         21: (2, 5, 8), 22: (1, 4, 9), 23: (0, 3, 8)}

def make_spec(S):
    assert 18 <= S <= 23
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S])
    assert len(set(sp["band_holes"])) == 3

    if S == 18:
        sp["tag"] = "Module 7 · Motifs et suites"
        sp["titre"] = ("Suites de nombres", "Number patterns")
        sp["ligne_t"] = ("Une suite fait toujours le même saut : "
                         "2, 4, 6 : +2.",
                         "A pattern always makes the same jump: "
                         "2, 4, 6: plus 2.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [2, 5, 9]
        sp["captions"] = ["2 · deux", "5 · cinq", "9 · neuf"]
        sp["cons_B"] = ("Each row makes the same jump. Write the next "
                        "number.",
                        "Chaque suite fait le même saut. Écris le nombre "
                        "suivant.")
        sp["b_items"] = ("seq", ["1, 2, 3, 4, ?", "2, 4, 6, 8, ?",
                                 "5, 10, 15, ?"])
        sp["c_items"] = [("seq", "10, 11, 12, ?", 13),
                         ("seq", "20, 19, 18, ?", 17),
                         ("seq", "12, 14, 16, ?", 18),
                         ("seq", "11, 13, 15, ?", 17),
                         ("seq", "3, 6, 9, ?", 12),
                         ("seq", "6, 8, 10, ?", 12)]
        sp["astuce"] = "Le même saut à chaque fois."
        sp["dictee"] = [("dix", "Ten", 10), ("quinze", "Fifteen", 15),
                        ("vingt", "Twenty", 20), ("onze", "Eleven", 11)]
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Motif", "Aïcha aligne 2 perles rouges puis 2 vertes, 2 "
             "rouges puis 2 vertes. 8 perles : combien de vertes ?",
             "Aïsha lines up 2 red beads then 2 green, 2 red then 2 "
             "green. 8 beads: how many green?", "perles", 4),
            ("Monnaie", "Une sucette coûte 5 FCFA et l'autre 10 FCFA. "
             "Combien pour les deux ?",
             "One lollipop costs 5 FCFA, the other 10 FCFA. How much "
             "for both?", "FCFA", 5 + 10),
            ("Deux étapes", "10 billes. On enlève 2, puis 2 encore. "
             "Combien ?",
             "10 marbles. Take away 2, then 2 again. How many?",
             "billes", 10 - 2 - 2)]
        sp["aides"] = [
            "Aide · Help : rouge, rouge, vert, vert, rouge, rouge, vert, "
            "vert · count the green.",
            "Aide · Help : 5 et 10, compte tout · 5 and 10, count them "
            "all.",
            "Aide · Help : 10, puis 8, puis 6 · 10, then 8, then 6."]
        sp["defi"] = ("6, 8, 10, ?", "", 12)
        sp["hw"] = [11, ("add", (2, 2)), 15, ("add", (3, 3)),
                    20, ("add", (4, 4)), 14, ("add", (5, 5))]
        sp["hw_ans"] = [11, 4, 15, 6, 20, 8, 14, 10]
        sp["hw_pb"] = ("Motif 2 rouges, 2 bleues : 8 billes. Combien de "
                       "bleues ?",
                       "2 red, 2 blue: how many blue?", "billes", 4)
        sp["t1"] = "Compte de 2 en 2 jusqu'à 20."
        sp["selfcheck"] = [
            ("Je continue une suite.", "I can continue a pattern."),
            ("Je trouve le même saut.", "I can find the same jump."),
            ("Je compte de 2 en 2.", "I can count in twos."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 19:
        sp["tag"] = "Module 7 · Motifs et suites"
        sp["titre"] = ("Suites à trous", "Pattern completion")
        sp["ligne_t"] = ("Le saut peut reculer : 20, 19, 18 : −1.",
                         "The jump can go backwards: 20, 19, 18: minus 1.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [11, 15, 20]
        sp["captions"] = ["11 · onze", "15 · quinze", "20 · vingt"]
        sp["cons_B"] = ("Each row makes the same jump. Write the next "
                        "number.",
                        "Chaque suite fait le même saut. Écris le nombre "
                        "suivant.")
        sp["b_items"] = ("seq", ["1, 3, 5, 7, ?", "20, 18, 16, ?",
                                 "3, 6, 9, 12, ?"])
        sp["c_items"] = [("seq", "2, 4, 6, 8, ?", 10),
                         ("seq", "13, 14, 15, ?", 16),
                         ("seq", "16, 15, 14, ?", 13),
                         ("seq", "5, 10, 15, ?", 20),
                         ("seq", "11, 12, 13, ?", 14),
                         ("seq", "18, 16, 14, ?", 12)]
        sp["astuce"] = "Regarde le saut d'abord."
        sp["dictee"] = [("sept", "Seven", 7), ("treize", "Thirteen", 13),
                        ("seize", "Sixteen", 16), ("dix", "Ten", 10)]
        sp["p1"] = dict(nb=1, k=10, loose=2,
                        q_en="One basket of 10 mangoes and 2 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 10 mangues et 2 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("10 + 2 =", 10 + 2)], unite="mangues")
        sp["problemes"] = [
            ("Motif", "Les perles vont rouge, bleu, rouge, bleu. "
             "10 perles : combien de bleues ?",
             "The beads go red, blue, red, blue. 10 beads: how many "
             "blue?", "perles", 5),
            ("Monnaie", "Une craie coûte 2 FCFA. Yao achète 5 craies. "
             "Combien ?",
             "One chalk costs 2 FCFA. Yao buys 5 chalks. How much?",
             "FCFA", 2 * 5),
            ("Deux étapes", "15 perles. On enlève 3, puis 3. Combien ?",
             "15 beads. Take away 3, then 3. How many?", "perles",
             15 - 3 - 3)]
        sp["aides"] = [
            "Aide · Help : rouge, bleu, rouge, bleu · count the blue.",
            "Aide · Help : 2, puis 4, 6, 8, 10 · 2, then 4, 6, 8, 10.",
            "Aide · Help : 15, puis 12, puis 9 · 15, then 12, then 9."]
        sp["defi"] = ("4, 8, 12, ?", "", 16)
        sp["hw"] = [12, ("add", (3, 3)), 16, ("add", (2, 4)),
                    20, ("add", (5, 5)), 18, ("add", (1, 6))]
        sp["hw_ans"] = [12, 6, 16, 6, 20, 10, 18, 7]
        sp["hw_pb"] = ("Une suite : 2, 4, 6, 8. Quel est le suivant ?",
                       "A pattern: 2, 4, 6, 8. What comes next?",
                       "", 10)
        sp["t1"] = "Récite ta suite de 5 en 5 : 5, 10, 15, 20."
        sp["selfcheck"] = [
            ("Je complète une suite à trous.",
             "I can complete a pattern."),
            ("Je recule dans une suite.", "I can count backwards."),
            ("Je trouve le saut d'une suite.", "I can find the jump."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 20:
        sp["tag"] = "Module 7 · Motifs et suites"
        sp["titre"] = ("Le point — les suites", "Check-up — patterns")
        sp["ligne_t"] = ("Trouve le saut, puis écris le nombre suivant.",
                         "Find the jump, then write the next number.")
        sp["cons_A"] = ("Review patterns: abacuses, then the number band.",
                        "Révise les suites : bouliers, puis bande.")
        sp["a_sor"] = [4, 10, 13]
        sp["captions"] = ["4 · quatre", "10 · dix", "13 · treize"]
        sp["cons_B"] = ("Each row makes the same jump. Write the next "
                        "number.",
                        "Chaque suite fait le même saut. Écris le nombre "
                        "suivant.")
        sp["b_items"] = ("seq", ["2, 4, 6, 8, ?", "12, 13, 14, ?",
                                 "16, 15, 14, ?"])
        sp["c_items"] = [("seq", "1, 3, 5, 7, ?", 9),
                         ("cmp", "cinq", 5),
                         ("seq", "20, 18, 16, ?", 14),
                         ("cmp", "dix", 10),
                         ("seq", "6, 9, 12, ?", 15),
                         ("cmp", "quinze", 15)]
        sp["astuce"] = "Trouve le saut, puis saute."
        sp["dictee"] = [("neuf", "Nine", 9), ("quatorze", "Fourteen", 14),
                        ("vingt", "Twenty", 20), ("six", "Six", 6)]
        sp["eval_items"] = [("soroban", 4), ("seq", "2, 4, 6, ?"),
                            ("soroban", 9), ("seq", "5, 10, 15, ?"),
                            ("soroban", 2), ("seq", "1, 3, 5, ?"),
                            ("soroban", 10), ("seq", "20, 19, 18, ?")]
        sp["eval_ans"] = [4, 8, 9, 20, 2, 7, 10, 17]
        sp["eval_consg"] = ("Read each abacus and continue each pattern. "
                            "1 point each.",
                            "Lis le boulier et continue chaque suite. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=4,
                        q_en="Each basket holds 4 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 4 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("4 + 4 =", 4 + 4)], unite="mangues")
        sp["problemes"] = [
            ("Motif", "Une craie coûte 2 FCFA. Ali achète 5 craies. "
             "Combien ?",
             "One chalk costs 2 FCFA. Ali buys 5 chalks. How much?",
             "FCFA", 2 * 5),
            ("Monnaie", "Une gomme coûte 10 FCFA et un crayon 5 FCFA. "
             "Combien ?",
             "An eraser costs 10 FCFA, a pencil 5 FCFA. How much?",
             "FCFA", 10 + 5),
            ("Deux étapes", "10 perles. On enlève 2, puis 2. Combien ?",
             "10 beads. Take away 2, then 2. How many?", "perles",
             10 - 2 - 2)]
        sp["aides"] = [
            "Aide · Help : 2, puis 4, 6, 8, 10 · 2, then 4, 6, 8, 10.",
            "Aide · Help : 10 et 5 de plus · 10 and 5 more.",
            "Aide · Help : 10, puis 8, puis 6 · 10, then 8, then 6."]
        sp["defi"] = ("3, 6, 9, ?", "", 12)
        sp["hw"] = [13, ("add", (2, 3)), 17, ("add", (4, 2)),
                    20, ("add", (3, 4)), 15, ("add", (6, 2))]
        sp["hw_ans"] = [13, 5, 17, 6, 20, 7, 15, 8]
        sp["hw_pb"] = ("Une suite : 5, 10, 15. Quel est le suivant ?",
                       "A pattern: 5, 10, 15. What comes next?",
                       "", 20)
        sp["t1"] = "Récite tes suites : +1, +2, +5."

    elif S == 21:
        sp["tag"] = "Module 8 · Formes et images"
        sp["titre"] = ("Les figures", "Shapes")
        sp["ligne_t"] = ("Le triangle a 3 côtés, le carré en a 4, "
                         "l'étoile en a 5.",
                         "A triangle has 3 sides, a square 4, a star 5.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [3, 5, 10]
        sp["captions"] = ["3 · trois", "5 · cinq", "10 · dix"]
        sp["cons_B"] = ("Count the sides of each shape. Write the number.",
                        "Compte les côtés de chaque figure. Écris le "
                        "nombre.")
        sp["b_items"] = ("shape", ["triangle", "carré", "étoile"])
        sp["c_items"] = [("cmp", "triangle", 3), ("cmp", "carré", 4),
                         ("cmp", "étoile", 5), ("cmp", "2 + 2", 4),
                         ("cmp", "rectangle", 4), ("cmp", "1 + 3", 4)]
        sp["astuce"] = "Compte les côtés."
        sp["dictee"] = [("trois", "Three", 3), ("cinq", "Five", 5),
                        ("sept", "Seven", 7), ("dix", "Ten", 10)]
        sp["p1"] = dict(nb=2, k=3,
                        q_en="Each basket holds 3 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 3 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("3 + 3 =", 3 + 3)], unite="mangues")
        sp["problemes"] = [
            ("Figures", "Le panneau est un triangle. Combien de côtés ?",
             "The sign is a triangle. How many sides?", "côtés", 3),
            ("Monnaie", "Une règle coûte 4 FCFA et une gomme 3 FCFA. "
             "Combien ?",
             "A ruler costs 4 FCFA, an eraser 3 FCFA. How much?",
             "FCFA", 4 + 3),
            ("Deux étapes", "10 perles. On enlève 3, puis 2. Combien ?",
             "10 beads. Take away 3, then 2. How many?", "perles",
             10 - 3 - 2)]
        sp["aides"] = [
            "Aide · Help : compte les pointes du triangle · count the "
            "sides.",
            "Aide · Help : 4 et 3, compte tout · 4 and 3, count them all.",
            "Aide · Help : 10, puis 7, puis 5 · 10, then 7, then 5."]
        sp["defi"] = ("Triangle + carré :", "", 3 + 4)
        sp["hw"] = [3, 4, 5, ("add", (3, 4)), 10, ("add", (2, 3)),
                    7, ("add", (1, 4))]
        sp["hw_ans"] = [3, 4, 5, 7, 10, 5, 7, 5]
        sp["hw_pb"] = ("Un triangle et un carré : combien de côtés ?",
                       "A triangle and a square: how many sides?",
                       "côtés", 3 + 4)
        sp["t1"] = "Trouve des ronds et des carrés à la maison."
        sp["selfcheck"] = [
            ("Je nomme le triangle, le carré.",
             "I can name triangle and square."),
            ("Je compte les côtés.", "I can count the sides."),
            ("Je dessine un carré.", "I can draw a square."),
            ("Je vois les formes dans ma tête.",
             "I can see the shapes in my head.")]

    elif S == 22:
        sp["tag"] = "Module 8 · Formes et images"
        sp["titre"] = ("Classer les formes", "Sorting shapes")
        sp["ligne_t"] = ("Classe : ronds, triangles, carrés, étoiles. "
                         "Compte chaque tas.",
                         "Sort: circles, triangles, squares, stars. Count "
                         "each pile.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [4, 8, 12]
        sp["captions"] = ["4 · quatre", "8 · huit", "12 · douze"]
        sp["cons_B"] = ("Count the sides of each shape. Write the number.",
                        "Compte les côtés de chaque figure. Écris le "
                        "nombre.")
        sp["b_items"] = ("shape", ["rectangle", "carré", "triangle"])
        sp["c_items"] = [("cmp", "étoile", 5), ("cmp", "4" + " \u2212 " + "1", 3),
                         ("cmp", "carré", 4), ("cmp", "3 + 2", 5),
                         ("cmp", "triangle", 3), ("cmp", "2 + 2", 4)]
        sp["astuce"] = "Un tas par forme."
        sp["dictee"] = [("quatre", "Four", 4), ("trois", "Three", 3),
                        ("cinq", "Five", 5), ("huit", "Eight", 8)]
        sp["p1"] = dict(nb=1, k=10, loose=2,
                        q_en="One basket of 10 mangoes and 2 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 10 mangues et 2 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("10 + 2 =", 10 + 2)], unite="mangues")
        sp["problemes"] = [
            ("Classement", "5 formes rondes et 4 formes à côtés. Combien "
             "de formes ?",
             "5 round shapes and 4 shapes with sides. How many shapes?",
             "formes", 5 + 4),
            ("Monnaie", "Un ballon coûte 6 FCFA et une balle 4 FCFA. "
             "Combien ?",
             "A ball costs 6 FCFA, a small ball 4 FCFA. How much?",
             "FCFA", 6 + 4),
            ("Deux étapes", "12 perles. On enlève 4, puis 2. Combien ?",
             "12 beads. Take away 4, then 2. How many?", "perles",
             12 - 4 - 2)]
        sp["aides"] = [
            "Aide · Help : compte chaque tas, puis tout · count each pile, "
            "then all.",
            "Aide · Help : 6 et 4 : 6, puis 7, 8, 9, 10 · 6 then 10.",
            "Aide · Help : 12, puis 8, puis 6 · 12, then 8, then 6."]
        sp["defi"] = ("Étoile + triangle :", "", 5 + 3)
        sp["hw"] = [("add", (2, 2)), 5, ("add", (1, 3)), 9,
                    ("add", (4, 1)), 10, ("add", (3, 3)), 8]
        sp["hw_ans"] = [4, 5, 4, 9, 5, 10, 6, 8]
        sp["hw_pb"] = ("Deux triangles et un carré : combien de côtés ?",
                       "Two triangles and a square: how many sides?",
                       "côtés", 3 + 3 + 4)
        sp["t1"] = "Classe les boutons : ronds, carrés."
        sp["selfcheck"] = [
            ("Je classe les formes.", "I can sort the shapes."),
            ("Je compte chaque tas.", "I can count each pile."),
            ("Je trouve les formes égales.", "I can find equal shapes."),
            ("Je vois les formes dans ma tête.",
             "I can see the shapes in my head.")]

    else:
        sp["tag"] = "Module 8 · Formes et images"
        sp["titre"] = ("Le point — les formes", "Check-up — shapes")
        sp["ligne_t"] = ("Compte les côtés, lis le boulier, écris.",
                         "Count the sides, read the abacus, write.")
        sp["cons_A"] = ("Review shapes: abacuses, then the number band.",
                        "Révise les formes : bouliers, puis bande.")
        sp["a_sor"] = [5, 10, 15]
        sp["captions"] = ["5 · cinq", "10 · dix", "15 · quinze"]
        sp["cons_B"] = ("Count the sides of each shape. Write the number.",
                        "Compte les côtés de chaque figure. Écris le "
                        "nombre.")
        sp["b_items"] = ("shape", ["étoile", "triangle", "carré"])
        sp["c_items"] = [("cmp", "sept", 7), ("cmp", "étoile", 5),
                         ("cmp", "triangle", 3), ("cmp", "6" + " \u2212 " + "2", 4),
                         ("cmp", "carré", 4), ("cmp", "3 + 3", 6)]
        sp["astuce"] = "Côtés, perles, tout se compte."
        sp["dictee"] = [("six", "Six", 6), ("neuf", "Nine", 9),
                        ("dix", "Ten", 10), ("cinq", "Five", 5)]
        sp["eval_items"] = [("shape", "triangle"), ("soroban", 7),
                            ("shape", "carré"), ("sub", (9, 3)),
                            ("shape", "étoile"), ("soroban", 2),
                            ("add", (5, 4)), ("soroban", 10)]
        sp["eval_ans"] = [3, 7, 4, 6, 5, 2, 9, 10]
        sp["eval_consg"] = ("Count the sides or read the abacus. Write the "
                            "answer. 1 point each.",
                            "Compte les côtés ou lis le boulier. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Figures", "Une fenêtre est un carré. Combien de côtés ?",
             "A window is a square. How many sides?", "côtés", 4),
            ("Monnaie", "Une étoile coûte 5 FCFA et une autre 4 FCFA. "
             "Combien ?",
             "One star costs 5 FCFA, another 4 FCFA. How much?",
             "FCFA", 5 + 4),
            ("Deux étapes", "15 perles. On enlève 5, puis 2. Combien ?",
             "15 beads. Take away 5, then 2. How many?", "perles",
             15 - 5 - 2)]
        sp["aides"] = [
            "Aide · Help : le carré a 4 côtés · a square has 4 sides.",
            "Aide · Help : 5 et 4, compte tout · 5 and 4, count them all.",
            "Aide · Help : 15, puis 10, puis 8 · 15, then 10, then 8."]
        sp["defi"] = ("Carré + étoile :", "", 4 + 5)
        sp["hw"] = [4, ("add", (3, 3)), 5, ("add", (2, 4)),
                    9, ("add", (1, 5)), 10, ("add", (4, 4))]
        sp["hw_ans"] = [4, 6, 5, 6, 9, 6, 10, 8]
        sp["hw_pb"] = ("Un carré et une étoile : combien de côtés ?",
                       "A square and a star: how many sides?",
                       "côtés", 4 + 5)
        sp["t1"] = "Nomme les formes de la maison."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(18, 24)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
