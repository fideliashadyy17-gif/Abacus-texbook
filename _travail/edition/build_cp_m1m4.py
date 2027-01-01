#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CP — Modules M1 (S1-2 : passerelle soroban 0-99), M2 (S3-5 : nombres
0-100), M3 (S6-8 : addition sans retenue) et M4 (S9-11 : soustraction
sans emprunt). Évaluations notées /8 en S2, S5, S8, S11. DIRECT
uniquement (jamais d'emprunt : calc_val l'interdit). Chaque réponse est
CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

MOINS = "\u2212"

def make_spec(S):
    assert 1 <= S <= 11
    BF = {1: 1, 2: 1, 3: 11, 4: 11, 5: 11, 6: 21, 7: 41, 8: 51,
          9: 61, 10: 71, 11: 81}
    HOLES = {1: (2, 5, 8), 2: (1, 6, 9), 3: (0, 4, 7), 4: (2, 6, 9),
             5: (1, 3, 8), 6: (0, 5, 8), 7: (2, 4, 7), 8: (1, 5, 9),
             9: (0, 4, 8), 10: (2, 6, 9), 11: (1, 3, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)

    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le soroban et les dizaines",
                       "The soroban and tens")
        sp["ligne_t"] = ("1 tige de gauche = les dizaines. 52 : 5 "
                         "dizaines et 2 unités.",
                         "The left rod is tens. 52 is 5 tens and 2 ones.")
        sp["cons_A"] = ("Count the beads on each abacus, then complete "
                        "the number band.",
                        "Compte les perles de chaque boulier, puis "
                        "complète la bande.")
        sp["a_sor"] = [52, 34, 80]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [41, 26, 70])
        sp["c_items"] = [("cmp", "trente-deux", 32), ("calc", "20 + 30",
                         50), ("cmp", "soixante", 60), ("calc", "70 " +
                         MOINS + " 20", 50), ("cmp", "quarante-cinq", 45),
                         ("cmp", "80 ou 8 : + grand ?", 80)]
        sp["astuce"] = "Dizaines à gauche."
        sp["dictee"] = [d(31), d(46), d(24), d(90)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Dizaines", "5 dizaines de billes. Combien de billes ?",
             "5 tens of marbles. How many marbles?", "billes", 50),
            ("Monnaie", "8 pièces de 10 FCFA. Combien de FCFA ?",
             "8 ten-coins. How many FCFA?", "FCFA", 80),
            ("Retrait", "63 billes. On enlève 3 billes. Combien ?",
             "63 marbles. Take away 3. How many?", "billes", 60)]
        sp["aides"] = [
            "Aide · Help : 10, 20, 30, 40, 50 · count by tens.",
            "Aide · Help : 10, 20, 30, 40, 50, 60, 70, 80 · tens.",
            "Aide · Help : 63 − 3 : enlève les unités · 60."]
        sp["defi"] = ("6 dizaines et 4 unités :", "", 64)
        sp["hw"] = [35, 62, 17, 80, 44, 91, 23, 50]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("7 dizaines de perles. Combien de perles ?",
                       "7 tens of beads. How many beads?", "perles", 70)
        sp["t1"] = "Compte de 1 à 20 à voix haute."
        sp["selfcheck"] = [
            ("Je lis 52 sur le boulier.", "I can read 52 on the abacus."),
            ("Je compte de 10 en 10.", "I can count in tens."),
            ("La tige de gauche est celle des dizaines.",
             "The left rod is tens."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le point — le soroban", "Check-up — the soroban")
        sp["ligne_t"] = ("Lis le boulier : dizaines, puis unités. 1 "
                         "point par réponse.",
                         "Read the abacus: tens, then ones. 1 point "
                         "each.")
        sp["cons_A"] = ("Review the soroban: read, then the band.",
                        "Révise le soroban : lis, puis la bande.")
        sp["a_sor"] = [43, 27, 65]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [55, 18, 92])
        sp["c_items"] = [("cmp", "vingt-huit", 28), ("calc", "30 + 40",
                         70), ("cmp", "dix-neuf", 19), ("calc", "60 " +
                         MOINS + " 10", 50), ("cmp", "cinquante-quatre",
                         54), ("cmp", "9 ou 90 : + petit ?", 9)]
        sp["astuce"] = "Dizaines, puis unités."
        sp["dictee"] = [d(38), d(57), d(12), d(75)]
        sp["eval_items"] = [("soroban", 32), ("soroban", 71),
                            ("soroban", 40), ("soroban", 26),
                            ("soroban", 85), ("soroban", 14),
                            ("soroban", 60), ("soroban", 98)]
        sp["eval_ans"] = [32, 71, 40, 26, 85, 14, 60, 98]
        sp["eval_consg"] = ("Read each abacus. Write the number. 1 point "
                            "each.",
                            "Lis chaque boulier. Écris le nombre. 1 point "
                            "par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Dizaines", "6 dizaines d'œufs. Combien d'œufs ?",
             "6 tens of eggs. How many eggs?", "œufs", 60),
            ("Monnaie", "3 pièces de 10 FCFA. Combien de FCFA ?",
             "3 ten-coins. How many FCFA?", "FCFA", 30),
            ("Retrait", "88 billes. On enlève 8 billes. Combien ?",
             "88 marbles. Take away 8. How many?", "billes", 80)]
        sp["aides"] = [
            "Aide · Help : 10, 20… 60 · count by tens.",
            "Aide · Help : 10, 20, 30 · tens.",
            "Aide · Help : 88 − 8 : la tige des unités vide · 80."]
        sp["defi"] = ("8 dizaines et 1 unité :", "", 81)
        sp["hw"] = [26, 71, 40, 15, 93, 58, 30, 84]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("2 dizaines et 5 unités de billes. Combien ?",
                       "2 tens and 5 ones of marbles. How many?",
                       "billes", 25)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 3:
        sp["tag"] = "Module 2 · Nombres 0-100"
        sp["titre"] = ("La suite jusqu'à 100", "The number track to 100")
        sp["ligne_t"] = ("La suite : 97, 98, 99, 100 ! Compte de 10 en "
                         "10 : 10, 20… 100.",
                         "The track: 97, 98, 99, 100! Count in tens.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [33, 96, 58]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [47, 12, 99])
        sp["c_items"] = [("cmp", "vingt-trois", 23), ("calc", "40 + 10",
                         50), ("cmp", "soixante et onze", 71),
                         ("calc", "80 " + MOINS + " 30", 50),
                         ("cmp", "quatre-vingt-dix", 90),
                         ("cmp", "45 ou 54 : + grand ?", 54)]
        sp["astuce"] = "De 10 en 10 jusqu'à 100."
        sp["dictee"] = [d(41), d(29), d(66), d(84)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Suite", "Après 69, avant 71 : quel nombre ?",
             "After 69, before 71: which number?", "", 70),
            ("Monnaie", "6 pièces de 10 FCFA et 4 pièces de 1 FCFA. "
             "Combien ?",
             "6 ten-coins and 4 one-coins. How much?", "FCFA", 64),
            ("Retrait", "45 billes. On enlève 20 billes. Combien ?",
             "45 marbles. Take away 20. How many?", "billes", 25)]
        sp["aides"] = [
            "Aide · Help : 69, puis… · 70.",
            "Aide · Help : 60 et 4 de plus · 60 and 4 more.",
            "Aide · Help : 45 − 20 : enlève 2 dizaines · 25."]
        sp["defi"] = ("10, 20, 30, puis :", "", 40)
        sp["hw"] = [58, 12, 97, 30, 74, 20, 66, 89]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("Suite : 34, 35, puis 37. Manque ?",
                       "Track: 34, 35, then 37. What is missing?", "", 36)
        sp["t1"] = "Compte de 10 en 10 jusqu'à 100."
        sp["selfcheck"] = [
            ("Je compte jusqu'à 100.", "I can count to 100."),
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("Je connais 99, 100.", "I know 99, 100."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 4:
        sp["tag"] = "Module 2 · Nombres 0-100"
        sp["titre"] = ("Dizaines et unités", "Tens and ones")
        sp["ligne_t"] = ("Dans 63 : le 6 vaut 60, le 3 vaut 3. "
                         "Décompose !",
                         "In 63: 6 is 60, 3 is 3. Decompose!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [63, 17, 70]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read the tens and the ones. Write the number.",
                        "Lis les dizaines et les unités. Écris le nombre.")
        sp["b_items"] = ("pv", [(5, 8), (2, 4), (7, 0)])
        sp["c_items"] = [("cmp", "3 dizaines et 6 unités", 36),
                         ("calc", "30 + 5", 35), ("cmp", "8 dizaines",
                         80), ("calc", "64 " + MOINS + " 60", 4),
                         ("cmp", "2 dizaines et 9 unités", 29),
                         ("cmp", "70 ou 17 : + grand ?", 70)]
        sp["astuce"] = "Dizaines, puis unités."
        sp["dictee"] = [d(63), d(17), d(80), d(45)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "7 dizaines et 2 unités de perles. Combien ?",
             "7 tens and 2 ones of beads. How many?", "perles", 72),
            ("Monnaie", "4 pièces de 10 FCFA et 6 pièces de 1 FCFA. "
             "Combien ?",
             "4 ten-coins and 6 one-coins. How much?", "FCFA", 46),
            ("Retrait", "58 billes. On enlève 50 billes. Combien ?",
             "58 marbles. Take away 50. How many?", "billes", 8)]
        sp["aides"] = [
            "Aide · Help : 70, puis 71, 72 · seventy-two.",
            "Aide · Help : 40 et 6 de plus · 40 and 6 more.",
            "Aide · Help : 58 − 50 : enlève 5 dizaines · 8."]
        sp["defi"] = ("9 dizaines et 3 unités :", "", 93)
        sp["hw"] = [36, 54, 72, 18, 90, 27, 45, 81]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("3 dizaines et 8 unités d'œufs. Combien d'œufs ?",
                       "3 tens and 8 ones of eggs. How many eggs?",
                       "œufs", 38)
        sp["t1"] = "Dis la valeur des chiffres de 36."
        sp["selfcheck"] = [
            ("Je décompose 63 en 60 et 3.", "I can split 63 into 60 "
             "and 3."),
            ("Le 6 de 63 vaut 60.", "The 6 of 63 is 60."),
            ("Je montre 70 sur le boulier.", "I can show 70."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 5:
        sp["tag"] = "Module 2 · Nombres 0-100"
        sp["titre"] = ("Le point — jusqu'à 100", "Check-up — to 100")
        sp["ligne_t"] = ("Lis, décompose, écris. 1 point par réponse.",
                         "Read, decompose, write. 1 point each.")
        sp["cons_A"] = ("Review numbers to 100: abacuses, then the band.",
                        "Révise les nombres : bouliers, puis bande.")
        sp["a_sor"] = [26, 84, 51]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read the tens and the ones. Write the number.",
                        "Lis les dizaines et les unités. Écris le nombre.")
        sp["b_items"] = ("pv", [(4, 6), (8, 2), (3, 9)])
        sp["c_items"] = [("cmp", "6 dizaines", 60), ("calc", "50 + 7",
                         57), ("cmp", "9 dizaines et 1 unité", 91),
                         ("calc", "78 " + MOINS + " 70", 8),
                         ("cmp", "34 ou 43 : + petit ?", 34),
                         ("cmp", "2 dizaines et 5 unités", 25)]
        sp["astuce"] = "Dizaines, puis unités."
        sp["dictee"] = [d(46), d(29), d(82), d(55)]
        sp["eval_items"] = [("soroban", 15), ("pv", (6, 3)),
                            ("soroban", 40), ("calc", (29, MOINS, 20)),
                            ("pv", (9, 0)), ("soroban", 74),
                            ("calc", (30, "+", 8)), ("pv", (2, 7))]
        sp["eval_ans"] = [15, 63, 40, 9, 90, 74, 38, 27]
        sp["eval_consg"] = ("Read, decompose or subtract. Write the answer. "
                            "1 point each.",
                            "Lis, décompose ou soustrais. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "5 dizaines et 4 unités de billes. Combien ?",
             "5 tens and 4 ones of marbles. How many?", "billes", 54),
            ("Comparaison", "Aïcha a 32 billes, Ali a 23 billes. Qui a le "
             "plus ?",
             "Aïsha has 32 marbles, Ali has 23. Who has more?", "", 32),
            ("Retrait", "96 FCFA. On dépense 90 FCFA. Combien "
             "reste-t-il ?",
             "96 FCFA. Spend 90 FCFA. How much is left?", "FCFA", 6)]
        sp["aides"] = [
            "Aide · Help : 50, puis 51 à 54 · fifty-four.",
            "Aide · Help : 3 dizaines > 2 dizaines · 32 wins.",
            "Aide · Help : 96 − 90 : enlève 9 dizaines · 6."]
        sp["defi"] = ("8 dizaines et 6 unités :", "", 86)
        sp["hw"] = [63, 15, 90, 48, 27, 72, 34, 96]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("7 dizaines et 1 unité de perles. Combien ?",
                       "7 tens and 1 one of beads. How many?",
                       "perles", 71)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 6:
        sp["tag"] = "Module 3 · Addition sans retenue"
        sp["titre"] = ("Additionner sans retenue", "Adding without carry")
        sp["ligne_t"] = ("23 + 45 : unités 3 + 5, dizaines 2 + 4. Pas de "
                         "déborde !",
                         "23 + 45: ones 3 + 5, tens 2 + 4. No overflow!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [23, 45, 68]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [(23, "+", 45), (12, "+", 62),
                                  (31, "+", 24)])
        sp["c_items"] = [("calc", "14 + 32", 46), ("calc", "52 + 6",
                         58), ("cmp", "13 ou 31 : + grand ?", 31),
                         ("calc", "60 + 27", 87), ("calc", "25 + 14",
                         39), ("calc", "43 " + MOINS + " 21", 22)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [d(68), d(34), d(52), d(16)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "32 billes rouges et 24 billes bleues. Combien ?",
             "32 red marbles and 24 blue marbles. How many?", "billes",
             56),
            ("Monnaie", "41 FCFA et 35 FCFA. Combien en tout ?",
             "41 FCFA and 35 FCFA. How much in all?", "FCFA", 76),
            ("Deux étapes", "13 perles, puis 22, puis 31. Combien ?",
             "13 beads, then 22, then 31. How many?", "perles", 66)]
        sp["aides"] = [
            "Aide · Help : 30 + 20 = 50, 2 + 4 = 6 · fifty-six.",
            "Aide · Help : 40 + 30 = 70, 1 + 5 = 6 · seventy-six.",
            "Aide · Help : 13 + 22 = 35, puis 35 + 31 = 66 · step by "
            "step."]
        sp["defi"] = ("36 + 53 :", "", 89)
        sp["hw"] = [("calc", (24, "+", 35)), ("calc", (52, "+", 16)),
                    ("calc", (41, "+", 23)), ("calc", (13, "+", 45)),
                    ("calc", (62, "+", 27)), ("calc", (30, "+", 44)),
                    ("calc", (15, "+", 52)), ("calc", (71, "+", 8))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("25 billes et 33 billes. Combien ?",
                       "25 marbles and 33 marbles. How many?", "billes",
                       58)
        sp["t1"] = "Récite 3 additions sans retenue."
        sp["selfcheck"] = [
            ("J'additionne sans retenue.", "I can add without carry."),
            ("Je pose les dizaines d'abord.", "I add tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 7:
        sp["tag"] = "Module 3 · Addition sans retenue"
        sp["titre"] = ("Additions variées", "Addition practice")
        sp["ligne_t"] = ("Astuce : dizaines ensemble, unités ensemble. "
                         "Vérifie au boulier.",
                         "Tip: tens together, ones together. Check it.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [56, 38, 71]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [(45, "+", 34), (26, "+", 51),
                                  (60, "+", 27)])
        sp["c_items"] = [("calc", "35 + 42", 77), ("calc", "23 + 65",
                         88), ("cmp", "48 ou 84 : + petit ?", 48),
                         ("calc", "54 + 25", 79), ("calc", "17 + 31",
                         48), ("calc", "86 " + MOINS + " 43", 43)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [d(77), d(45), d(29), d(88)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "27 crayons et 41 crayons. Combien de crayons ?",
             "27 pencils and 41 pencils. How many?", "crayons", 68),
            ("Monnaie", "34 FCFA et 52 FCFA. Combien en tout ?",
             "34 FCFA and 52 FCFA. How much in all?", "FCFA", 86),
            ("Deux étapes", "42 perles, puis 25, puis 12. Combien ?",
             "42 beads, then 25, then 12. How many?", "perles", 79)]
        sp["aides"] = [
            "Aide · Help : 20 + 40 = 60, 7 + 1 = 8 · sixty-eight.",
            "Aide · Help : 30 + 50 = 80, 4 + 2 = 6 · eighty-six.",
            "Aide · Help : 42 + 25 = 67, puis 67 + 12 = 79 · step by "
            "step."]
        sp["defi"] = ("47 + 32 :", "", 79)
        sp["hw"] = [("calc", (36, "+", 21)), ("calc", (44, "+", 33)),
                    ("calc", (53, "+", 25)), ("calc", (12, "+", 64)),
                    ("calc", (70, "+", 18)), ("calc", (27, "+", 42)),
                    ("calc", (65, "+", 24)), ("calc", (31, "+", 36))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("38 crayons et 51 crayons. Combien ?",
                       "38 pencils and 51 pencils. How many?", "crayons",
                       89)
        sp["t1"] = "Récite 5 additions sans retenue."
        sp["selfcheck"] = [
            ("Je calcule 45 + 34.", "I can work out 45 + 34."),
            ("Je ne déborde jamais.", "I never overflow."),
            ("Je montre l'addition au boulier.",
             "I can show it on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 8:
        sp["tag"] = "Module 3 · Addition sans retenue"
        sp["titre"] = ("Le point — l'addition", "Check-up — addition")
        sp["ligne_t"] = ("Additionne sans retenue, puis écris ta réponse.",
                         "Add without carry, then write your answer.")
        sp["cons_A"] = ("Review addition: abacuses, then the band.",
                        "Révise l'addition : bouliers, puis bande.")
        sp["a_sor"] = [64, 39, 82]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [(35, "+", 42), (53, "+", 26),
                                  (17, "+", 61)])
        sp["c_items"] = [("cmp", "soixante-cinq", 65), ("calc", "24 + 53",
                         77), ("cmp", "quatre-vingts", 80),
                         ("calc", "46 " + MOINS + " 23", 23),
                         ("cmp", "trente-neuf", 39), ("calc", "31 + 48",
                         79)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [d(64), d(39), d(82), d(17)]
        sp["eval_items"] = [("calc", (23, "+", 45)),
                            ("soroban", 56), ("calc", (41, "+", 32)),
                            ("calc", (14, "+", 24)),
                            ("soroban", 70), ("calc", (33, "+", 54)),
                            ("calc", (52, "+", 16)),
                            ("soroban", 28)]
        sp["eval_ans"] = [68, 56, 73, 38, 70, 87, 68, 28]
        sp["eval_consg"] = ("Read each abacus and add. Write the answer. "
                            "1 point each.",
                            "Lis le boulier et additionne. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "43 billes et 26 billes. Combien de billes ?",
             "43 marbles and 26 marbles. How many?", "billes", 69),
            ("Monnaie", "55 FCFA et 24 FCFA. Combien en tout ?",
             "55 FCFA and 24 FCFA. How much in all?", "FCFA", 79),
            ("Deux étapes", "21 perles, puis 34, puis 23. Combien ?",
             "21 beads, then 34, then 23. How many?", "perles", 78)]
        sp["aides"] = [
            "Aide · Help : 40 + 20 = 60, 3 + 6 = 9 · sixty-nine.",
            "Aide · Help : 50 + 20 = 70, 5 + 4 = 9 · seventy-nine.",
            "Aide · Help : 21 + 34 = 55, puis 55 + 23 = 78 · step by "
            "step."]
        sp["defi"] = ("28 + 61 :", "", 89)
        sp["hw"] = [("calc", (35, "+", 24)), ("calc", (62, "+", 17)),
                    ("calc", (46, "+", 23)), ("calc", (11, "+", 56)),
                    ("calc", (74, "+", 15)), ("calc", (23, "+", 63)),
                    ("calc", (51, "+", 38)), ("calc", (40, "+", 29))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("34 billes et 45 billes. Combien ?",
                       "34 marbles and 45 marbles. How many?", "billes",
                       79)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 9:
        sp["tag"] = "Module 4 · Soustraction sans retenue"
        sp["titre"] = ("Soustraire sans emprunt",
                       "Subtracting without borrow")
        sp["ligne_t"] = ("68" + MOINS + "24 : unités 8" + MOINS + "4, "
                         "dizaines 6" + MOINS + "2. Jamais en dessous de "
                         "zéro !",
                         "68 take 24: ones 8 take 4, tens 6 take 2. Never "
                         "below zero!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [68, 45, 89]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(68, MOINS, 24), (57, MOINS, 13),
                                  (90, MOINS, 40)])
        sp["c_items"] = [("calc", "75 " + MOINS + " 42", 33),
                         ("calc", "49 " + MOINS + " 8", 41),
                         ("cmp", "38 ou 83 : + petit ?", 38),
                         ("calc", "86 " + MOINS + " 50", 36),
                         ("calc", "97 " + MOINS + " 65", 32),
                         ("calc", "24 + 52", 76)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [d(59), d(27), d(83), d(45)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Retrait", "78 billes rouges. On enlève 34 billes. Combien "
             "restent ?",
             "78 red marbles. Take away 34. How many are left?", "billes",
             44),
            ("Monnaie", "95 FCFA. On dépense 43 FCFA. Combien "
             "reste-t-il ?",
             "95 FCFA. Spend 43 FCFA. How much is left?", "FCFA", 52),
            ("Deux étapes", "97 perles. On enlève 25, puis 31. Combien ?",
             "97 beads. Take away 25, then 31. How many?", "perles", 41)]
        sp["aides"] = [
            "Aide · Help : 70 − 30 = 40, 8 − 4 = 4 · forty-four.",
            "Aide · Help : 90 − 40 = 50, 5 − 3 = 2 · fifty-two.",
            "Aide · Help : 97 − 25 = 72, puis 72 − 31 = 41 · step by "
            "step."]
        sp["defi"] = ("99" + MOINS + "57 :", "", 42)
        sp["hw"] = [("calc", (66, MOINS, 32)), ("calc", (98, MOINS, 56)),
                    ("calc", (75, MOINS, 41)), ("calc", (60, MOINS, 20)),
                    ("calc", (87, MOINS, 35)), ("calc", (49, MOINS, 27)),
                    ("calc", (93, MOINS, 61)), ("calc", (84, MOINS, 62))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("85 perles. On enlève 42. Combien restent ?",
                       "85 beads. Take away 42. How many are left?",
                       "perles", 43)
        sp["t1"] = "Invente 3 soustractions sans emprunt."
        sp["selfcheck"] = [
            ("Je soustrais sans emprunt.", "I can subtract without "
             "borrow."),
            ("Je pose les dizaines d'abord.", "I take tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 10:
        sp["tag"] = "Module 4 · Soustraction sans retenue"
        sp["titre"] = ("Soustractions variées",
                       "Subtracting practice")
        sp["ligne_t"] = ("96" + MOINS + "42 : unités 6" + MOINS + "2, "
                         "dizaines 9" + MOINS + "4. Sépare dizaines et "
                         "unités !",
                         "96 take 42: ones 6 take 2, tens 9 take 4. "
                         "Separate tens and ones!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [76, 95, 89]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(76, MOINS, 23), (95, MOINS, 41),
                                  (89, MOINS, 45)])
        sp["c_items"] = [("calc", "96 " + MOINS + " 42", 54),
                         ("calc", "38 " + MOINS + " 6", 32),
                         ("cmp", "45 ou 54 : + grand ?", 54),
                         ("calc", "70 " + MOINS + " 30", 40),
                         ("calc", "84 " + MOINS + " 52", 32),
                         ("cmp", "29 ou 92 : + petit ?", 29)]
        sp["astuce"] = "Sépare dizaines et unités."
        sp["dictee"] = [d(78), d(52), d(19), d(96)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Retrait", "96 crayons. On enlève 42 crayons. Combien "
             "restent ?",
             "96 pencils. Take away 42. How many are left?", "crayons",
             54),
            ("Monnaie", "78 FCFA. On dépense 34 FCFA. Combien "
             "reste-t-il ?",
             "78 FCFA. Spend 34 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "85 perles. On enlève 31, puis 20. Combien ?",
             "85 beads. Take away 31, then 20. How many?", "perles", 34)]
        sp["aides"] = [
            "Aide · Help : 70 − 20 = 50, 6 − 3 = 3 · fifty-three.",
            "Aide · Help : 90 − 40 = 50, 5 − 1 = 4 · fifty-four.",
            "Aide · Help : 85 − 31 = 54, puis 54 − 20 = 34 · step by "
            "step."]
        sp["defi"] = ("76 " + MOINS + " 32 :", "", 44)
        sp["hw"] = [("calc", (86, MOINS, 41)), ("calc", (97, MOINS, 35)),
                    ("calc", (64, MOINS, 23)), ("calc", (58, MOINS, 14)),
                    ("calc", (95, MOINS, 52)), ("calc", (76, MOINS, 34)),
                    ("calc", (89, MOINS, 27)), ("calc", (68, MOINS, 15))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("78 FCFA. On dépense 24 FCFA. Combien reste-t-il ?",
                       "78 FCFA. Spend 24 FCFA. How much is left?",
                       "FCFA", 54)
        sp["t1"] = "Invente 3 soustractions sans emprunt."
        sp["selfcheck"] = [
            ("Je soustrais sans emprunt.", "I can subtract without "
             "borrow."),
            ("Je sépare dizaines et unités.", "I separate tens and "
             "ones."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 11:
        sp["tag"] = "Module 4 · Soustraction sans retenue"
        sp["titre"] = ("Le point — la soustraction",
                       "Check-up — subtracting")
        sp["ligne_t"] = ("Révise la soustraction sans emprunt. 1 point "
                         "par réponse.",
                         "Review subtraction without borrow. 1 point "
                         "each.")
        sp["cons_A"] = ("Review subtraction: abacuses, then the band.",
                        "Révise la soustraction : bouliers, puis bande.")
        sp["a_sor"] = [54, 78, 23]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(78, MOINS, 24), (96, MOINS, 51),
                                  (45, MOINS, 12)])
        sp["c_items"] = [("calc", "88 " + MOINS + " 42", 46),
                         ("cmp", "36 ou 63 : + petit ?", 36),
                         ("calc", "97 " + MOINS + " 34", 63),
                         ("calc", "59 " + MOINS + " 27", 32),
                         ("cmp", "48 ou 84 : + grand ?", 84),
                         ("calc", "66 " + MOINS + " 14", 52)]
        sp["astuce"] = "Dizaines ensemble."
        sp["dictee"] = [d(54), d(88), d(23), d(97)]
        sp["eval_items"] = [("soroban", 45),
                            ("calc", (78, MOINS, 24)),
                            ("soroban", 96), ("calc", (88, MOINS, 42)),
                            ("soroban", 23), ("calc", (97, MOINS, 34)),
                            ("calc", (59, MOINS, 27)),
                            ("calc", (76, MOINS, 31))]
        sp["eval_ans"] = [45, 54, 96, 46, 23, 63, 32, 45]
        sp["eval_consg"] = ("Read each abacus and subtract. Write the "
                            "answer. 1 point each.",
                            "Lis le boulier et soustrais. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Retrait", "69 perles. On enlève 37 perles. Combien "
             "restent ?",
             "69 beads. Take away 37. How many are left?", "perles", 32),
            ("Monnaie", "95 FCFA. On dépense 43 FCFA. Combien "
             "reste-t-il ?",
             "95 FCFA. Spend 43 FCFA. How much is left?", "FCFA", 52),
            ("Deux étapes", "97 perles. On enlève 25, puis 31. Combien ?",
             "97 beads. Take away 25, then 31. How many?", "perles", 41)]
        sp["aides"] = [
            "Aide · Help : 60 − 30 = 30, 9 − 7 = 2 · thirty-two.",
            "Aide · Help : 90 − 40 = 50, 5 − 3 = 2 · fifty-two.",
            "Aide · Help : 97 − 25 = 72, puis 72 − 31 = 41 · step by "
            "step."]
        sp["defi"] = ("85 " + MOINS + " 42 :", "", 43)
        sp["hw"] = [("calc", (78, MOINS, 24)), ("calc", (96, MOINS, 51)),
                    ("calc", (67, MOINS, 23)), ("calc", (88, MOINS, 42)),
                    ("calc", (95, MOINS, 43)), ("calc", (59, MOINS, 27)),
                    ("calc", (76, MOINS, 31)), ("calc", (99, MOINS, 57))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("69 perles. On enlève 37. Combien restent ?",
                       "69 beads. Take away 37. How many are left?",
                       "perles", 32)
        sp["t1"] = "Invente 3 soustractions sans emprunt."
        sp["selfcheck"] = [
            ("Je soustrais sans emprunt.", "I can subtract without "
             "borrow."),
            ("Je pose les dizaines d'abord.", "I take tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(1, 12)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CP", niv=3)

if __name__ == "__main__":
    main()
