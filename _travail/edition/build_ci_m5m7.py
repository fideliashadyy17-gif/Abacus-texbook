#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CI — Modules M5 (S12-14 : soustraction sans emprunt), M6 (S15-17 :
valeur des chiffres) et M7 (S18-20 : ordre croissant/décroissant,
comparaison). Évaluations notées /8 en S14, S17, S20. DIRECT uniquement
(jamais d'emprunt : calc_val l'interdit).
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

MOINS = " \u2212 "

def make_spec(S):
    assert 12 <= S <= 20
    BF = {12: 21, 13: 41, 14: 61, 15: 81, 16: 11, 17: 31, 18: 41,
          19: 61, 20: 71}
    HOLES = {12: (1, 5, 8), 13: (2, 6, 9), 14: (0, 4, 8), 15: (1, 4, 7),
             16: (2, 5, 9), 17: (0, 3, 8), 18: (1, 6, 9), 19: (2, 4, 7),
             20: (0, 5, 8)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3

    if S == 12:
        sp["tag"] = "Module 5 · Soustraction sans emprunt"
        sp["titre"] = ("Soustraire sans emprunt",
                       "Subtracting without borrow")
        sp["ligne_t"] = ("45" + MOINS + "23 : unités 5" + MOINS +
                         "3, dizaines 4" + MOINS + "2. Jamais en dessous "
                         "de zéro !",
                         "45 take 23: ones 5 take 3, tens 4 take 2. Never "
                         "below zero!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [45, 23, 68]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(45, "\u2212", 23), (38, "\u2212", 15),
                                  (70, "\u2212", 40)])
        sp["c_items"] = [("calc", "56" + MOINS + "12", 44),
                         ("calc", "29" + MOINS + "7", 22),
                         ("calc", "60" + MOINS + "30", 30),
                         ("calc", "47" + MOINS + "21", 26),
                         ("calc", "35" + MOINS + "14", 21),
                         ("calc", "88" + MOINS + "62", 26)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [(g.MOTS_FR[55], g.MOTS_EN[55], 55),
                        (g.MOTS_FR[23], g.MOTS_EN[23], 23),
                        (g.MOTS_FR[44], g.MOTS_EN[44], 44),
                        (g.MOTS_FR[30], g.MOTS_EN[30], 30)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Retrait", "45 billes rouges. On enlève 23 billes. Combien "
             "restent ?",
             "45 red marbles. Take away 23. How many are left?", "billes",
             45 - 23),
            ("Monnaie", "88 FCFA. On dépense 35 FCFA. Combien "
             "reste-t-il ?",
             "88 FCFA. Spend 35 FCFA. How much is left?", "FCFA",
             88 - 35),
            ("Deux étapes", "58 perles. On enlève 12, puis 21. Combien ?",
             "58 beads. Take away 12, then 21. How many?", "perles",
             58 - 12 - 21)]
        sp["aides"] = [
            "Aide · Help : 40 − 20 = 20, 5 − 3 = 2 · twenty-two.",
            "Aide · Help : 80 − 30 = 50, 8 − 5 = 3 · fifty-three.",
            "Aide · Help : 58 − 12 = 46, puis 46 − 21 = 25 · step by step."]
        sp["defi"] = ("68" + MOINS + "45 :", "", 23)
        sp["hw"] = [("calc", (57, "\u2212", 24)), ("calc", (69, "\u2212", 16)),
                    ("calc", (44, "\u2212", 31)), ("calc", (75, "\u2212", 52)),
                    ("calc", (89, "\u2212", 27)), ("calc", (60, "\u2212", 50)),
                    ("calc", (36, "\u2212", 15)), ("calc", (98, "\u2212", 64))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("58 perles. On enlève 24. Combien restent ?",
                       "58 beads. Take away 24. How many are left?",
                       "perles", 34)
        sp["t1"] = "Invente 3 soustractions sans emprunt."
        sp["selfcheck"] = [
            ("Je soustrais sans emprunt.", "I can subtract without "
             "borrow."),
            ("Je pose les dizaines d'abord.", "I take tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 13:
        sp["tag"] = "Module 5 · Soustraction sans emprunt"
        sp["titre"] = ("Soustractions variées", "Subtraction practice")
        sp["ligne_t"] = ("Astuce : dizaines ensemble, unités ensemble. "
                         "Vérifie au boulier.",
                         "Tip: tens together, ones together. Check it.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [72, 40, 56]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(66, "\u2212", 32), (49, "\u2212", 8),
                                  (85, "\u2212", 40)])
        sp["c_items"] = [("calc", "74" + MOINS + "30", 44),
                         ("calc", "58" + MOINS + "25", 33),
                         ("calc", "46" + MOINS + "21", 25),
                         ("calc", "97" + MOINS + "63", 34),
                         ("calc", "39" + MOINS + "18", 21),
                         ("calc", "64" + MOINS + "4", 60)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [(g.MOTS_FR[62], g.MOTS_EN[62], 62),
                        (g.MOTS_FR[35], g.MOTS_EN[35], 35),
                        (g.MOTS_FR[47], g.MOTS_EN[47], 47),
                        (g.MOTS_FR[90], g.MOTS_EN[90], 90)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Retrait", "96 œufs. On en casse 45. Combien restent ?",
             "96 eggs. 45 break. How many are left?", "œufs", 96 - 45),
            ("Monnaie", "74 FCFA. On dépense 23 FCFA. Combien "
             "reste-t-il ?",
             "74 FCFA. Spend 23 FCFA. How much is left?", "FCFA", 51),
            ("Deux étapes", "99 perles. On enlève 34, puis 25. Combien ?",
             "99 beads. Take away 34, then 25. How many?", "perles", 40)]
        sp["aides"] = [
            "Aide · Help : 90 − 40 = 50, 6 − 5 = 1 · fifty-one.",
            "Aide · Help : 70 − 20 = 50, 4 − 3 = 1 · fifty-one.",
            "Aide · Help : 99 − 34 = 65, puis 65 − 25 = 40 · step by step."]
        sp["defi"] = ("77" + MOINS + "34 :", "", 43)
        sp["hw"] = [("calc", (48, "\u2212", 15)), ("calc", (66, "\u2212", 42)),
                    ("calc", (89, "\u2212", 56)), ("calc", (70, "\u2212", 20)),
                    ("calc", (54, "\u2212", 32)), ("calc", (96, "\u2212", 61)),
                    ("calc", (37, "\u2212", 17)), ("calc", (85, "\u2212", 43))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("76 perles. On enlève 32. Combien restent ?",
                       "76 beads. Take away 32. How many are left?",
                       "perles", 44)
        sp["t1"] = "Récite 5 soustractions sans emprunt."
        sp["selfcheck"] = [
            ("Je calcule 66 − 32.", "I can work out 66 − 32."),
            ("Je ne passe jamais sous zéro.",
             "I never go below zero."),
            ("Je montre la soustraction au boulier.",
             "I can show it on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 14:
        sp["tag"] = "Module 5 · Soustraction sans emprunt"
        sp["titre"] = ("Le point — la soustraction",
                       "Check-up — subtraction")
        sp["ligne_t"] = ("Soustrais sans emprunt, puis écris ta réponse.",
                         "Subtract without borrow, then write.")
        sp["cons_A"] = ("Review subtraction: abacuses, then the band.",
                        "Révise la soustraction : bouliers, puis bande.")
        sp["a_sor"] = [46, 78, 91]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(57, "\u2212", 23), (89, "\u2212", 45),
                                  (60, "\u2212", 30)])
        sp["c_items"] = [("cmp", "cinquante", 50),
                         ("calc", "78" + MOINS + "24", 54),
                         ("cmp", "soixante et un", 61),
                         ("calc", "36" + MOINS + "12", 24),
                         ("cmp", "quatre-vingt-neuf", 89),
                         ("calc", "75" + MOINS + "43", 32)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [(g.MOTS_FR[54], g.MOTS_EN[54], 54),
                        (g.MOTS_FR[31], g.MOTS_EN[31], 31),
                        (g.MOTS_FR[86], g.MOTS_EN[86], 86),
                        (g.MOTS_FR[70], g.MOTS_EN[70], 70)]
        sp["eval_items"] = [("soroban", 46), ("calc", (78, "\u2212", 24)),
                            ("soroban", 50), ("calc", (56, "\u2212", 31)),
                            ("soroban", 12), ("calc", (69, "\u2212", 37)),
                            ("soroban", 85), ("calc", (90, "\u2212", 60))]
        sp["eval_ans"] = [46, 54, 50, 25, 12, 32, 85, 30]
        sp["eval_consg"] = ("Read each abacus and subtract. Write the "
                            "answer. 1 point each.",
                            "Lis le boulier et soustrais. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Retrait", "84 billes. On enlève 42 billes. Combien "
             "restent ?",
             "84 marbles. Take away 42. How many are left?", "billes", 42),
            ("Monnaie", "97 FCFA. On dépense 35 FCFA. Combien "
             "reste-t-il ?",
             "97 FCFA. Spend 35 FCFA. How much is left?", "FCFA", 62),
            ("Deux étapes", "88 perles. On enlève 25, puis 31. Combien ?",
             "88 beads. Take away 25, then 31. How many?", "perles", 32)]
        sp["aides"] = [
            "Aide · Help : 80 − 40 = 40, 4 − 2 = 2 · forty-two.",
            "Aide · Help : 90 − 30 = 60, 7 − 5 = 2 · sixty-two.",
            "Aide · Help : 88 − 25 = 63, puis 63 − 31 = 32 · step by step."]
        sp["defi"] = ("79" + MOINS + "36 :", "", 43)
        sp["hw"] = [("calc", (66, "\u2212", 23)), ("calc", (98, "\u2212", 56)),
                    ("calc", (75, "\u2212", 41)), ("calc", (40, "\u2212", 20)),
                    ("calc", (87, "\u2212", 35)), ("calc", (52, "\u2212", 31)),
                    ("calc", (99, "\u2212", 78)), ("calc", (64, "\u2212", 14))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("95 perles. On enlève 52. Combien restent ?",
                       "95 beads. Take away 52. How many are left?",
                       "perles", 43)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 15:
        sp["tag"] = "Module 6 · Valeur des chiffres"
        sp["titre"] = ("Valeur des chiffres", "Place value")
        sp["ligne_t"] = ("Dans 47 : le 4 vaut 40 (dizaines), le 7 vaut 7 "
                         "(unités).",
                         "In 47: 4 is 40 (tens), 7 is 7 (ones).")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [47, 52, 90]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Read the tens and the ones. Write the number.",
                        "Lis les dizaines et les unités. Écris le nombre.")
        sp["b_items"] = ("pv", [(4, 7), (5, 0), (9, 2)])
        sp["c_items"] = [("cmp", "4 dizaines et 3 unités", 43),
                         ("cmp", "9 dizaines", 90),
                         ("cmp", "1 dizaine et 5 unités", 15),
                         ("cmp", "6 dizaines et 2 unités", 62),
                         ("cmp", "3 dizaines", 30),
                         ("cmp", "8 dizaines et 8 unités", 88)]
        sp["astuce"] = "Dizaines, puis unités."
        sp["dictee"] = [(g.MOTS_FR[47], g.MOTS_EN[47], 47),
                        (g.MOTS_FR[52], g.MOTS_EN[52], 52),
                        (g.MOTS_FR[90], g.MOTS_EN[90], 90),
                        (g.MOTS_FR[15], g.MOTS_EN[15], 15)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Valeur", "3 dizaines et 5 unités de perles. Combien de "
             "perles ?",
             "3 tens and 5 ones of beads. How many beads?", "perles", 35),
            ("Monnaie", "5 pièces de 10 FCFA et 3 pièces de 1 FCFA. "
             "Combien ?",
             "5 ten-coins and 3 one-coins. How much?", "FCFA", 53),
            ("Retrait", "82 perles. On enlève 5 dizaines. Combien "
             "restent ?",
             "82 beads. Take away 5 tens. How many are left?", "perles",
             32)]
        sp["aides"] = [
            "Aide · Help : 3 dizaines = 30, puis 5 · thirty-five.",
            "Aide · Help : 50 et 3 de plus · 50 and 3 more.",
            "Aide · Help : 82 − 50 : enlève 5 dizaines · 8 tens − 5 tens."]
        sp["defi"] = ("7 dizaines et 4 unités :", "", 74)
        sp["hw"] = [34, 56, 78, 12, 90, 45, 67, 29]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("5 dizaines et 3 unités de billes. Combien ?",
                       "5 tens and 3 ones of marbles. How many?",
                       "billes", 53)
        sp["t1"] = "Dis la valeur des chiffres de ta maison."
        sp["selfcheck"] = [
            ("Je décompose 47 en 40 et 7.", "I can split 47 into 40 and "
             "7."),
            ("Le 4 de 47 vaut 40.", "The 4 of 47 is 40."),
            ("Je montre 90 sur le boulier.", "I can show 90."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 16:
        sp["tag"] = "Module 6 · Valeur des chiffres"
        sp["titre"] = ("Écrire et comparer", "Writing and comparing")
        sp["ligne_t"] = ("Écris le nombre, puis compare : le plus grand a "
                         "plus de dizaines.",
                         "Write the number, then compare: greater has more "
                         "tens.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [38, 54, 26]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Read the tens and the ones. Write the number.",
                        "Lis les dizaines et les unités. Écris le nombre.")
        sp["b_items"] = ("pv", [(2, 8), (7, 1), (6, 4)])
        sp["c_items"] = [("cmp", "38 ou 83 : + grand ?", 83),
                         ("cmp", "45 ou 54 : + petit ?", 45),
                         ("cmp", "90 ou 9 : + grand ?", 90),
                         ("cmp", "26 ou 62 : + petit ?", 26),
                         ("cmp", "70 ou 70 : + grand ?", 70),
                         ("cmp", "17 ou 71 : + grand ?", 71)]
        sp["astuce"] = "Compte les dizaines."
        sp["dictee"] = [(g.MOTS_FR[38], g.MOTS_EN[38], 38),
                        (g.MOTS_FR[54], g.MOTS_EN[54], 54),
                        (g.MOTS_FR[26], g.MOTS_EN[26], 26),
                        (g.MOTS_FR[90], g.MOTS_EN[90], 90)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Comparaison", "Aïcha a 38 billes, Ali a 45 billes. Qui a le "
             "plus ?",
             "Aïsha has 38 marbles, Ali has 45. Who has more?", "", 45),
            ("Monnaie", "67 FCFA. On dépense 34 FCFA. Combien "
             "reste-t-il ?",
             "67 FCFA. Spend 34 FCFA. How much is left?", "FCFA", 33),
            ("Deux étapes", "85 perles. On enlève 42, puis 21. Combien ?",
             "85 beads. Take away 42, then 21. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 4 dizaines > 3 dizaines · 45 wins.",
            "Aide · Help : 60 − 30 = 30, 7 − 4 = 3 · thirty-three.",
            "Aide · Help : 85 − 42 = 43, puis 43 − 21 = 22 · step by step."]
        sp["defi"] = ("+ grand : 29 ou 92 :", "", 92)
        sp["hw"] = [21, 38, 45, 54, 62, 76, 83, 99]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("Écris le plus grand : 41 ou 14.",
                       "Write the greater: 41 or 14.", "", 41)
        sp["t1"] = "Compare les nombres de ta maison."
        sp["selfcheck"] = [
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("Je compare 38 et 83.", "I can compare 38 and 83."),
            ("Le plus grand a plus de dizaines.",
             "Greater has more tens."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 17:
        sp["tag"] = "Module 6 · Valeur des chiffres"
        sp["titre"] = ("Le point — la valeur", "Check-up — place value")
        sp["ligne_t"] = ("Décompose, écris, compare. 1 point par réponse.",
                         "Decompose, write, compare. 1 point each.")
        sp["cons_A"] = ("Review place value: abacuses, then the band.",
                        "Révise la valeur : bouliers, puis bande.")
        sp["a_sor"] = [63, 26, 81]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Read the tens and the ones. Write the number.",
                        "Lis les dizaines et les unités. Écris le nombre.")
        sp["b_items"] = ("pv", [(6, 2), (9, 0), (8, 6)])
        sp["c_items"] = [("cmp", "7 dizaines", 70),
                         ("cmp", "2 dizaines et 4 unités", 24),
                         ("cmp", "5 dizaines et 5 unités", 55),
                         ("cmp", "48 ou 84 : + petit ?", 48),
                         ("cmp", "3 dizaines et 9 unités", 39),
                         ("cmp", "91 ou 19 : + grand ?", 91)]
        sp["astuce"] = "Dizaines, puis unités."
        sp["dictee"] = [(g.MOTS_FR[74], g.MOTS_EN[74], 74),
                        (g.MOTS_FR[28], g.MOTS_EN[28], 28),
                        (g.MOTS_FR[60], g.MOTS_EN[60], 60),
                        (g.MOTS_FR[95], g.MOTS_EN[95], 95)]
        sp["eval_items"] = [("soroban", 35), ("pv", (6, 2)),
                            ("soroban", 70), ("calc", (48, "\u2212", 15)),
                            ("pv", (9, 0)), ("soroban", 24),
                            ("calc", (67, "\u2212", 23)), ("pv", (8, 6))]
        sp["eval_ans"] = [35, 62, 70, 33, 90, 24, 44, 86]
        sp["eval_consg"] = ("Read, decompose or subtract. Write the answer. "
                            "1 point each.",
                            "Lis, décompose ou soustrais. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Valeur", "4 dizaines et 7 unités de billes. Combien ?",
             "4 tens and 7 ones of marbles. How many?", "billes", 47),
            ("Comparaison", "Aïcha a 56 billes, Ali a 65 billes. Qui a le "
             "plus ?",
             "Aïsha has 56 marbles, Ali has 65. Who has more?", "", 65),
            ("Retrait", "78 FCFA. On dépense 24 FCFA. Combien "
             "reste-t-il ?",
             "78 FCFA. Spend 24 FCFA. How much is left?", "FCFA", 54)]
        sp["aides"] = [
            "Aide · Help : 40, puis 41 à 47 · 40, then 47.",
            "Aide · Help : 6 dizaines > 5 dizaines · 65 wins.",
            "Aide · Help : 70 − 20 = 50, 8 − 4 = 4 · fifty-four."]
        sp["defi"] = ("5 dizaines et 8 unités :", "", 58)
        sp["hw"] = [43, 76, 32, 80, 59, 14, 97, 25]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("6 dizaines et 5 unités d'œufs. Combien d'œufs ?",
                       "6 tens and 5 ones of eggs. How many eggs?",
                       "œufs", 65)
        sp["t1"] = "Dis la valeur des chiffres jusqu'à 99."

    elif S == 18:
        sp["tag"] = "Module 7 · Comparaison / ordres"
        sp["titre"] = ("Ordre croissant", "Ordering: smallest first")
        sp["ligne_t"] = ("Croissant : du plus petit au plus grand. "
                         "2, 5, 9.",
                         "Ascending: smallest to greatest. 2, 5, 9.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [15, 28, 82]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(13, "+", 45), (67, "\u2212", 23),
                                  (28, "+", 31)])
        sp["c_items"] = [("cmp", "2/5/9 : + grand ?", 9),
                         ("cmp", "14 ou 41 : + grand ?", 41),
                         ("cmp", "3 ou 8 : + petit ?", 3),
                         ("cmp", "25 ou 52 : + petit ?", 25),
                         ("cmp", "10/20/30 : + grand ?", 30),
                         ("cmp", "47 ou 74 : + petit ?", 47)]
        sp["astuce"] = "Petit, moyen, grand."
        sp["dictee"] = [(g.MOTS_FR[45], g.MOTS_EN[45], 45),
                        (g.MOTS_FR[54], g.MOTS_EN[54], 54),
                        (g.MOTS_FR[21], g.MOTS_EN[21], 21),
                        (g.MOTS_FR[88], g.MOTS_EN[88], 88)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Ordre", "Range 9, 2, 7 du plus petit au plus grand. Le plus "
             "grand ?",
             "Order 9, 2, 7 smallest first. Which is greatest?", "", 9),
            ("Monnaie", "36 FCFA, 63 FCFA, 44 FCFA : le plus petit ?",
             "36 FCFA, 63 FCFA, 44 FCFA: the smallest?", "FCFA", 36),
            ("Deux étapes", "62 perles. On enlève 31, puis 20. Combien ?",
             "62 beads. Take away 31, then 20. How many?", "perles", 11)]
        sp["aides"] = [
            "Aide · Help : 2, 7, 9 : le 9 gagne · nine wins.",
            "Aide · Help : 3 dizaines < 6 dizaines · 36 wins.",
            "Aide · Help : 62 − 31 = 31, puis 31 − 20 = 11 · step by step."]
        sp["defi"] = ("+ grand : 12/21/45 :", "", 45)
        sp["hw"] = [15, 51, 28, 82, 34, 43, 66, 9]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("Range 5, 25, 52 : quel est le plus grand ?",
                       "Order 5, 25, 52: which is greatest?", "", 52)
        sp["t1"] = "Range les nombres de ta maison."
        sp["selfcheck"] = [
            ("Je range du plus petit au plus grand.",
             "I can order smallest first."),
            ("Je range du plus grand au plus petit.",
             "I can order greatest first."),
            ("Je trouve le plus grand de 3 nombres.",
             "I can find the greatest of three."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 19:
        sp["tag"] = "Module 7 · Comparaison / ordres"
        sp["titre"] = ("Comparaison et égalités",
                       "Comparing and equalities")
        sp["ligne_t"] = ("Égal : le même nombre. 60 = 60. Comparer : "
                         "les dizaines d'abord.",
                         "Equal: the same number. 60 = 60. Compare tens "
                         "first.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [39, 60, 93]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(18, "+", 21), (55, "\u2212", 22),
                                  (44, "+", 35)])
        sp["c_items"] = [("cmp", "39 ou 93 : + grand ?", 93),
                         ("cmp", "60 ou 60 : + grand ?", 60),
                         ("cmp", "5 ou 50 : + petit ?", 5),
                         ("cmp", "8 ou 80 : + grand ?", 80),
                         ("cmp", "44 ou 44 : + petit ?", 44),
                         ("cmp", "27 ou 72 : + petit ?", 27)]
        sp["astuce"] = "Dizaines d'abord."
        sp["dictee"] = [(g.MOTS_FR[39], g.MOTS_EN[39], 39),
                        (g.MOTS_FR[93], g.MOTS_EN[93], 93),
                        (g.MOTS_FR[60], g.MOTS_EN[60], 60),
                        (g.MOTS_FR[27], g.MOTS_EN[27], 27)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Égalité", "Ali a 36 billes et Aïcha a 36 billes. Qui a le "
             "plus ?",
             "Ali has 36 marbles and Aïsha has 36. Who has more?", "", 0),
            ("Comparaison", "78 contre 45 : combien de plus ?",
             "78 against 45: how many more?", "billes", 33),
            ("Deux étapes", "87 perles. On enlève 45, puis 21. Combien ?",
             "87 beads. Take away 45, then 21. How many?", "perles", 21)]
        sp["aides"] = [
            "Aide · Help : 36 = 36, c'est égal · 36 = 36, equal.",
            "Aide · Help : 70 − 40 = 30, 8 − 5 = 3 · thirty-three.",
            "Aide · Help : 87 − 45 = 42, puis 42 − 21 = 21 · step by step."]
        sp["defi"] = ("+ petit : 36 ou 63 :", "", 36)
        sp["hw"] = [("calc", (24, "+", 32)), ("calc", (68, "\u2212", 25)),
                    ("calc", (37, "+", 41)), ("calc", (75, "\u2212", 14)),
                    ("calc", (12, "+", 56)), ("calc", (96, "\u2212", 53)),
                    ("calc", (45, "+", 33)), ("calc", (59, "\u2212", 27))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("Écris le plus petit : 63 ou 36.",
                       "Write the smaller: 63 or 36.", "", 36)
        sp["t1"] = "Trouve 2 paires de nombres égaux."
        sp["selfcheck"] = [
            ("Je compare les dizaines.", "I compare tens first."),
            ("Je trouve les nombres égaux.", "I can find equal numbers."),
            ("Je calcule 39 + 21.", "I can work out 39 + 21."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    else:
        sp["tag"] = "Module 7 · Comparaison / ordres"
        sp["titre"] = ("Le point — comparer", "Check-up — comparing")
        sp["ligne_t"] = ("Range, compare, calcule. 1 point par réponse.",
                         "Order, compare, work out. 1 point each.")
        sp["cons_A"] = ("Review comparing: abacuses, then the band.",
                        "Révise la comparaison : bouliers, puis bande.")
        sp["a_sor"] = [74, 47, 90]
        sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(46, "\u2212", 24), (23, "+", 55),
                                  (80, "\u2212", 50)])
        sp["c_items"] = [("cmp", "62 ou 26 : + grand ?", 62),
                         ("cmp", "30 ou 13 : + petit ?", 13),
                         ("cmp", "99 ou 90 : + grand ?", 99),
                         ("cmp", "85 ou 58 : + petit ?", 58),
                         ("cmp", "50 ou 50 : + grand ?", 50),
                         ("cmp", "16 ou 61 : + grand ?", 61)]
        sp["astuce"] = "Dizaines d'abord."
        sp["dictee"] = [(g.MOTS_FR[66], g.MOTS_EN[66], 66),
                        (g.MOTS_FR[29], g.MOTS_EN[29], 29),
                        (g.MOTS_FR[53], g.MOTS_EN[53], 53),
                        (g.MOTS_FR[97], g.MOTS_EN[97], 97)]
        sp["eval_items"] = [("soroban", 53), ("calc", (66, "\u2212", 42)),
                            ("soroban", 18), ("calc", (35, "+", 24)),
                            ("soroban", 90), ("calc", (74, "\u2212", 31)),
                            ("soroban", 42), ("calc", (20, "+", 68))]
        sp["eval_ans"] = [53, 24, 18, 59, 90, 43, 42, 88]
        sp["eval_consg"] = ("Read each abacus, compare and work out. Write "
                            "the answer. 1 point each.",
                            "Lis le boulier, compare et calcule. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Ordre", "Range 45, 54, 44. Quel est le plus petit ?",
             "Order 45, 54, 44. Which is smallest?", "", 44),
            ("Égalité", "Ali a 52 FCFA et Aïcha a 52 FCFA. Qui a le "
             "plus ?",
             "Ali has 52 FCFA and Aïsha has 52. Who has more?", "", 0),
            ("Deux étapes", "96 perles. On enlève 42, puis 31. Combien ?",
             "96 beads. Take away 42, then 31. How many?", "perles", 23)]
        sp["aides"] = [
            "Aide · Help : 44 < 45 < 54 · forty-four wins.",
            "Aide · Help : 52 = 52, c'est égal · 52 = 52, equal.",
            "Aide · Help : 96 − 42 = 54, puis 54 − 31 = 23 · step by step."]
        sp["defi"] = ("+ grand : 34/43/52 :", "", 52)
        sp["hw"] = [("calc", (35, "+", 42)), ("calc", (88, "\u2212", 56)),
                    ("calc", (14, "+", 72)), ("calc", (77, "\u2212", 23)),
                    ("calc", (26, "+", 53)), ("calc", (95, "\u2212", 64)),
                    ("calc", (48, "+", 31)), ("calc", (63, "\u2212", 41))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("Range 32, 23, 42 : quel est le plus grand ?",
                       "Order 32, 23, 42: which is greatest?", "", 42)
        sp["t1"] = "Range 5 nombres de ta maison."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(12, 21)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CI", niv=2)

if __name__ == "__main__":
    main()
