#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CP — Modules M5 (S12-14 : amis de 5), M6 (S15-17 : addition +1…+4
avec C5), M7 (S18-20 : soustraction −1…−4 avec C5) et M8 (S21-23 :
choix de la technique, fluidité). Évaluations notées /8 en S14, S17,
S20, S23. DIRECT + C5 : les tuples marqués c5_add/c5_sub EXIGENT la
technique du petit ami de 5 (perle du ciel). Chaque réponse est
CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

MOINS = "\u2212"

def c5_add(a, b):
    """Addition avec C5 exigé sur les unités (pas assez de terres libres)."""
    bu = b % 10
    assert 1 <= bu <= 4
    assert a % 10 <= 4 and 5 <= a % 10 + bu <= 9, (a, b)
    assert a // 10 + b // 10 <= 9
    return (a, "+", b)

def c5_sub(a, b):
    """Soustraction avec C5 exigé sur les unités (ciel posé, terres manquantes)."""
    bu = b % 10
    assert 1 <= bu <= 4
    assert a % 10 >= 5 and bu > a % 10 - 5, (a, b)
    assert a > b and a // 10 >= b // 10
    return (a, MOINS, b)

def dir_add(a, b):
    """Addition DIRECTE (terres libres suffisantes)."""
    bu = b % 10
    assert 1 <= bu <= 4 and a % 10 + bu <= 4, (a, b)
    return (a, "+", b)

def dir_sub(a, b):
    """Soustraction DIRECTE (terres posées suffisantes)."""
    bu = b % 10
    assert 1 <= bu <= 4 and (a % 10 <= 4 and bu <= a % 10
                             or a % 10 >= 5 and bu <= a % 10 - 5), (a, b)
    assert a > b and a // 10 >= b // 10
    return (a, MOINS, b)

def make_spec(S):
    assert 12 <= S <= 23
    BF = {12: 21, 13: 41, 14: 61, 15: 11, 16: 31, 17: 51, 18: 71,
          19: 91, 20: 11, 21: 31, 22: 51, 23: 71}
    HOLES = {12: (1, 5, 8), 13: (2, 6, 9), 14: (0, 4, 8), 15: (1, 4, 7),
             16: (2, 5, 9), 17: (0, 3, 8), 18: (1, 6, 9), 19: (2, 4, 7),
             20: (0, 5, 8), 21: (2, 6, 9), 22: (1, 5, 8), 23: (0, 4, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    P1 = dict(nb=2, k=10,
              q_en="Each basket holds 10 oranges. Count all the oranges.",
              q_fr="Chaque panier contient 10 oranges. Compte toutes les "
                   "oranges.",
              rows=[("10 + 10 =", 10 + 10)], unite="oranges")

    if S == 12:
        sp["tag"] = "Module 5 · Complément à 5"
        sp["titre"] = ("Les amis de 5", "Friendly numbers of 5")
        sp["ligne_t"] = ("1 et 4, 2 et 3, 4 et 1, 3 et 2 : ensemble ils "
                         "font 5 !",
                         "1 and 4, 2 and 3: together they make 5!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5, 23, 50]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Complete each pair of friends of 5.",
                        "Complète chaque paire d'amis de 5.")
        sp["b_items"] = ("calc", [(1, "+", 4), (2, "+", 3), (4, "+", 1)])
        sp["c_items"] = [("cmp", "deux et trois", 5), ("calc", "5 + 2",
                         7), ("cmp", "quatre et un", 5), ("calc", "5 " +
                         MOINS + " 3", 2), ("cmp", "cinq et cinq", 10),
                         ("calc", "10 " + MOINS + " 5", 5)]
        sp["astuce"] = "Amis de 5 : 1+4, 2+3."
        sp["dictee"] = [d(5), d(14), d(23), d(50)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Amis", "2 perles rouges et 3 perles bleues. Combien ?",
             "2 red beads and 3 blue beads. How many?", "perles", 5),
            ("Monnaie", "5 FCFA et 5 FCFA. Combien en tout ?",
             "5 FCFA and 5 FCFA. How much in all?", "FCFA", 10),
            ("Retrait", "5 billes. On enlève 2 billes. Combien restent ?",
             "5 marbles. Take away 2. How many are left?", "billes", 3)]
        sp["aides"] = [
            "Aide · Help : 2 et 3 sont amis de 5 · friends of 5.",
            "Aide · Help : 5 et 5 font 10 · five and five is ten.",
            "Aide · Help : 5 − 2 = 3 · l'ami de 2 est 3."]
        sp["defi"] = ("3 et son ami :", "", 5)
        sp["hw"] = [("calc", (2, "+", 3)), ("calc", (4, "+", 1)),
                    ("calc", (5, "+", 2)), ("calc", (5, MOINS, 4)),
                    ("calc", (3, "+", 2)), ("calc", (5, MOINS, 1)),
                    ("calc", (1, "+", 4)), ("calc", (6, MOINS, 3))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("4 perles et son ami de 5. Combien en tout ?",
                       "4 beads and its friend of 5. How many?",
                       "perles", 5)
        sp["t1"] = "Récite les amis de 5."
        sp["selfcheck"] = [
            ("Je connais les amis de 5.", "I know the friends of 5."),
            ("1 et 4, 2 et 3 : ça fait 5.", "1 and 4, 2 and 3 make 5."),
            ("Je montre 5 au boulier.", "I can show 5."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 13:
        sp["tag"] = "Module 5 · Complément à 5"
        sp["titre"] = ("Cinq, plus et moins", "Five, plus and minus")
        sp["ligne_t"] = ("5 + k : pose l'ami. 5 − k : retire, compte ce "
                         "qui reste.",
                         "5 + k: add the friend. 5 − k: take away.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [15, 45, 52]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract with 5. Write the answer.",
                        "Ajoute ou soustrais avec 5. Écris la réponse.")
        sp["b_items"] = ("calc", [(5, "+", 1), (5, "+", 4),
                                  (5, MOINS, 2)])
        sp["c_items"] = [("calc", "5 + 3", 8), ("calc", "5 " + MOINS +
                         " 1", 4), ("cmp", "un et quatre", 5),
                         ("calc", "15 + 4", 19), ("calc", "5 " + MOINS +
                         " 4", 1), ("calc", "25 " + MOINS + " 5", 20)]
        sp["astuce"] = "Cinq d'abord."
        sp["dictee"] = [d(15), d(52), d(40), d(27)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Amis", "5 perles, puis 4 perles. Combien ?",
             "5 beads, then 4 beads. How many?", "perles", 9),
            ("Monnaie", "15 FCFA. On dépense 5 FCFA. Combien "
             "reste-t-il ?",
             "15 FCFA. Spend 5 FCFA. How much is left?", "FCFA", 10),
            ("Deux étapes", "5 + 3, puis encore 5. Combien ?",
             "5 + 3, then 5 more. How many?", "perles", 13)]
        sp["aides"] = [
            "Aide · Help : 5 et 4 : 5, puis 6, 7, 8, 9 · nine.",
            "Aide · Help : 15 − 5 = 10 · la dizaine reste.",
            "Aide · Help : 5 + 3 = 8, puis 8 + 5 = 13 · step by step."]
        sp["defi"] = ("5 + 3, puis " + MOINS + " 4 :", "", 4)
        sp["hw"] = [("calc", (5, "+", 3)), ("calc", (5, MOINS, 2)),
                    ("calc", (5, "+", 4)), ("calc", (5, MOINS, 3)),
                    ("calc", (35, MOINS, 5)), ("calc", (45, MOINS, 5)),
                    ("calc", (5, "+", 2)), ("calc", (15, MOINS, 5))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("5 billes + 5 billes, puis on enlève 4. Combien ?",
                       "5 + 5 marbles, then take away 4. How many?",
                       "billes", 6)
        sp["t1"] = "Récite 5 + k et 5 − k."
        sp["selfcheck"] = [
            ("Je calcule 5 + k.", "I can add 5 + k."),
            ("Je calcule 5 − k.", "I can subtract 5 − k."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 14:
        sp["tag"] = "Module 5 · Complément à 5"
        sp["titre"] = ("Le point — les amis de 5",
                       "Check-up — friends of 5")
        sp["ligne_t"] = ("Amis de 5, 5 + k, 5 − k. 1 point par réponse.",
                         "Friends of 5, 5 + k, 5 − k. 1 point each.")
        sp["cons_A"] = ("Review friends of 5: abacuses, then the band.",
                        "Révise les amis de 5 : bouliers, puis bande.")
        sp["a_sor"] = [35, 20, 55]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract with 5. Write the answer.",
                        "Ajoute ou soustrais avec 5. Écris la réponse.")
        sp["b_items"] = ("calc", [(5, "+", 2), (5, MOINS, 3),
                                  (5, "+", 4)])
        sp["c_items"] = [("cmp", "trois et deux", 5), ("calc", "5 " +
                         MOINS + " 2", 3), ("cmp", "cinq et cinq", 10),
                         ("calc", "5 + 4", 9), ("cmp", "un et quatre", 5),
                         ("calc", "45 " + MOINS + " 5", 40)]
        sp["astuce"] = "Amis de 5 !"
        sp["dictee"] = [d(35), d(20), d(55), d(44)]
        sp["eval_items"] = [("calc", (2, "+", 3)), ("calc", (5, "+", 1)),
                            ("calc", (5, MOINS, 4)),
                            ("calc", (4, "+", 1)),
                            ("calc", (5, MOINS, 2)),
                            ("calc", (5, "+", 3)),
                            ("calc", (1, "+", 4)),
                            ("calc", (5, MOINS, 1))]
        sp["eval_ans"] = [g.calc_val(*p) for _k, p in sp["eval_items"]]
        sp["eval_consg"] = ("Work out. Write the answer. 1 point each.",
                            "Calcule. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Amis", "3 perles et son ami de 5. Combien ?",
             "3 beads and its friend of 5. How many?", "perles", 5),
            ("Monnaie", "25 FCFA. On dépense 5 FCFA. Combien "
             "reste-t-il ?",
             "25 FCFA. Spend 5 FCFA. How much is left?", "FCFA", 20),
            ("Deux étapes", "5 + 2, puis encore 5. Combien ?",
             "5 + 2, then 5 more. How many?", "perles", 12)]
        sp["aides"] = [
            "Aide · Help : l'ami de 3 est 2 · 3 + 2 = 5.",
            "Aide · Help : 25 − 5 = 20 · les dizaines restent.",
            "Aide · Help : 5 + 2 = 7, puis 7 + 5 = 12 · step by step."]
        sp["defi"] = ("4 + 1, puis + 5 :", "", 10)
        sp["hw"] = [("calc", (3, "+", 2)), ("calc", (5, MOINS, 4)),
                    ("calc", (5, "+", 2)), ("calc", (2, "+", 3)),
                    ("calc", (5, MOINS, 1)), ("calc", (55, MOINS, 5)),
                    ("calc", (5, "+", 4)), ("calc", (65, MOINS, 5))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("1 perle et son ami de 5, puis + 5. Combien ?",
                       "1 bead and its friend of 5, then + 5. How many?",
                       "perles", 10)
        sp["t1"] = "Récite les amis de 5, puis 5 + k."

    elif S == 15:
        sp["tag"] = "Module 6 · C5 addition"
        sp["titre"] = ("Ajouter 1, 2, 3, 4 — la perle du ciel",
                       "Adding 1-4 — the heaven bead")
        sp["ligne_t"] = ("3 + 3 : pas assez de terres ! Pose 5, retire "
                         "l'ami de 3 : 5 − 2. Ça fait 6.",
                         "3 + 3: not enough earth beads! Add 5, take the "
                         "friend of 3 away.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [26, 34, 60]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Use the friend of 5. Write the answer.",
                        "Additionne. Utilise l'ami de 5. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(23, 3), c5_add(41, 4),
                                  c5_add(13, 2)])
        sp["c_items"] = [("calc", "14 + 3", 17), ("cmp", "trois et trois",
                         6), ("calc", "32 + 4", 36), ("calc", "20 + 5",
                         25), ("cmp", "quatre et deux", 6),
                         ("calc", "43 " + MOINS + " 21", 22)]
        sp["astuce"] = "Pose 5, retire l'ami."
        sp["dictee"] = [d(26), d(38), d(41), d(17)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C5", "23 billes, puis 3 billes. Combien ?",
             "23 marbles, then 3 marbles. How many?", "billes", 26),
            ("Monnaie", "31 FCFA et 4 FCFA. Combien en tout ?",
             "31 FCFA and 4 FCFA. How much in all?", "FCFA", 35),
            ("Deux étapes", "12 + 3, puis 20. Combien ?",
             "12 + 3, then 20. How many?", "perles", 35)]
        sp["aides"] = [
            "Aide · Help : 3 + 3 : pose 5, retire 2 · six.",
            "Aide · Help : 1 + 4 : pose 5, retire 1 · five.",
            "Aide · Help : 12 + 3 = 15, puis 15 + 20 = 35 · step by "
            "step."]
        sp["defi"] = ("42 + 3 :", "", 45)
        sp["hw"] = [("calc", c5_add(21, 4)), ("calc", c5_add(33, 2)),
                    ("calc", c5_add(14, 3)), ("calc", c5_add(44, 2)),
                    ("calc", c5_add(22, 3)), ("calc", c5_add(31, 4)),
                    ("calc", c5_add(13, 3)), ("calc", c5_add(24, 4))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("34 billes, puis 4 billes. Combien ?",
                       "34 marbles, then 4 marbles. How many?", "billes",
                       38)
        sp["t1"] = "Montre 3 + 3 au boulier, deux fois."
        sp["selfcheck"] = [
            ("J'ajoute 1, 2, 3, 4 avec C5.",
             "I add 1-4 with the friend of 5."),
            ("Je pose 5, je retire l'ami.",
             "I add 5, take the friend away."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 16:
        sp["tag"] = "Module 6 · C5 addition"
        sp["titre"] = ("Additions C5 à deux chiffres",
                       "Two-digit C5 addition")
        sp["ligne_t"] = ("Dizaines ensemble, unités avec l'ami de 5. "
                         "23 + 34 = 57.",
                         "Tens together, ones with the friend of 5.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [57, 46, 68]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Use the friend of 5. Write the answer.",
                        "Additionne. Utilise l'ami de 5. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(23, 34), c5_add(42, 24),
                                  c5_add(31, 14)])
        sp["c_items"] = [("calc", "13 + 24", 37), ("calc", "35 + 42",
                         77), ("cmp", "26 ou 62 : + grand ?", 62),
                         ("calc", "21 + 38", 59), ("calc", "44 + 33",
                         77), ("calc", "67 " + MOINS + " 42", 25)]
        sp["astuce"] = "Dizaines ensemble, unités C5."
        sp["dictee"] = [d(57), d(46), d(68), d(39)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C5", "34 crayons et 23 crayons. Combien de crayons ?",
             "34 pencils and 23 pencils. How many?", "crayons", 57),
            ("Monnaie", "42 FCFA et 35 FCFA. Combien en tout ?",
             "42 FCFA and 35 FCFA. How much in all?", "FCFA", 77),
            ("Deux étapes", "21 + 34, puis 13. Combien ?",
             "21 + 34, then 13. How many?", "perles", 68)]
        sp["aides"] = [
            "Aide · Help : 4 + 3 : pose 5, retire 1 · 34 + 23 = 57.",
            "Aide · Help : 2 + 5 : 7 unités, 4 dizaines · 77.",
            "Aide · Help : 21 + 34 = 55, puis 55 + 13 = 68 · step by "
            "step."]
        sp["defi"] = ("36 + 23 :", "", 59)
        sp["hw"] = [("calc", c5_add(24, 33)), ("calc", c5_add(13, 42)),
                    ("calc", c5_add(32, 24)), ("calc", c5_add(41, 14)),
                    ("calc", c5_add(22, 43)), ("calc", c5_add(34, 32)),
                    ("calc", c5_add(12, 24)), ("calc", c5_add(43, 22))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("23 crayons et 34 crayons. Combien ?",
                       "23 pencils and 34 pencils. How many?", "crayons",
                       57)
        sp["t1"] = "Récite 3 additions C5 à deux chiffres."
        sp["selfcheck"] = [
            ("J'additionne à deux chiffres avec C5.",
             "I add two digits with C5."),
            ("Dizaines ensemble, unités C5.",
             "Tens together, ones with C5."),
            ("Je montre l'addition au boulier.",
             "I can show it on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 17:
        sp["tag"] = "Module 6 · C5 addition"
        sp["titre"] = ("Le point — l'addition C5",
                       "Check-up — C5 addition")
        sp["ligne_t"] = ("Ajoute avec l'ami de 5. 1 point par réponse.",
                         "Add with the friend of 5. 1 point each.")
        sp["cons_A"] = ("Review C5 addition: abacuses, then the band.",
                        "Révise l'addition C5 : bouliers, puis bande.")
        sp["a_sor"] = [48, 25, 79]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Use the friend of 5. Write the answer.",
                        "Additionne. Utilise l'ami de 5. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(34, 23), c5_add(52, 14),
                                  c5_add(21, 34)])
        sp["c_items"] = [("cmp", "quatre et trois", 7), ("calc", "31 + 4",
                         35), ("cmp", "cinq et cinq", 10),
                         ("calc", "23 + 34", 57), ("cmp", "deux et "
                         "quatre", 6), ("calc", "41 " + MOINS + " 20",
                         21)]
        sp["astuce"] = "Pose 5, retire l'ami."
        sp["dictee"] = [d(48), d(25), d(79), d(33)]
        sp["eval_items"] = [("calc", c5_add(23, 3)),
                            ("calc", c5_add(42, 4)),
                            ("calc", c5_add(31, 4)),
                            ("calc", c5_add(14, 2)),
                            ("calc", c5_add(22, 4)),
                            ("calc", c5_add(33, 3)),
                            ("calc", c5_add(42, 3)),
                            ("calc", c5_add(12, 3))]
        sp["eval_ans"] = [g.calc_val(*p) for _k, p in sp["eval_items"]]
        sp["eval_consg"] = ("Add with the friend of 5. Write the answer. "
                            "1 point each.",
                            "Additionne avec l'ami de 5. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C5", "42 billes, puis 4 billes. Combien ?",
             "42 marbles, then 4 marbles. How many?", "billes", 46),
            ("Monnaie", "23 FCFA et 32 FCFA. Combien en tout ?",
             "23 FCFA and 32 FCFA. How much in all?", "FCFA", 55),
            ("Deux étapes", "14 + 3, puis 40. Combien ?",
             "14 + 3, then 40. How many?", "perles", 57)]
        sp["aides"] = [
            "Aide · Help : 2 + 4 : pose 5, retire 1 · six.",
            "Aide · Help : 3 + 2 : pose 5, retire 3 · 23 + 32 = 55.",
            "Aide · Help : 14 + 3 = 17, puis 17 + 40 = 57 · step by "
            "step."]
        sp["defi"] = ("53 + 4 :", "", 57)
        sp["hw"] = [("calc", c5_add(24, 3)), ("calc", c5_add(31, 4)),
                    ("calc", c5_add(13, 4)), ("calc", c5_add(42, 3)),
                    ("calc", c5_add(22, 3)), ("calc", c5_add(34, 4)),
                    ("calc", c5_add(11, 4)), ("calc", c5_add(43, 2))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("31 billes, puis 4 billes. Combien ?",
                       "31 marbles, then 4 marbles. How many?", "billes",
                       35)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 18:
        sp["tag"] = "Module 7 · C5 soustraction"
        sp["titre"] = ("Enlever 1, 2, 3, 4 — C5",
                       "Subtracting 1-4 — C5")
        sp["ligne_t"] = ("6 " + MOINS + " 3 : les terres manquent ! "
                         "Retire 5, remets l'ami de 3 : 5 " + MOINS +
                         " 3 = 2. Ça fait 3.",
                         "6 − 3: not enough earth beads! Take 5 away, "
                         "put the friend of 3 back.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [36, 58, 40]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Use the friend of 5. Write the "
                        "answer.",
                        "Soustrais. Utilise l'ami de 5. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_sub(36, 3), c5_sub(58, 4),
                                  c5_sub(45, 2)])
        sp["c_items"] = [("calc", "27 " + MOINS + " 3", 24),
                         ("cmp", "soixante", 60), ("calc", "38 " + MOINS +
                         " 4", 34), ("calc", "40 " + MOINS + " 20", 20),
                         ("calc", "6 " + MOINS + " 3", 3),
                         ("calc", "24 + 52", 76)]
        sp["astuce"] = "Retire 5, remets l'ami."
        sp["dictee"] = [d(36), d(54), d(58), d(21)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C5", "36 billes. On enlève 3 billes. Combien restent ?",
             "36 marbles. Take away 3. How many are left?", "billes", 33),
            ("Monnaie", "58 FCFA. On dépense 4 FCFA. Combien "
             "reste-t-il ?",
             "58 FCFA. Spend 4 FCFA. How much is left?", "FCFA", 54),
            ("Deux étapes", "47 perles. On enlève 3, puis 20. Combien ?",
             "47 beads. Take away 3, then 20. How many?", "perles", 24)]
        sp["aides"] = [
            "Aide · Help : 6 − 3 : retire 5, remets 2 · three.",
            "Aide · Help : 8 − 4 : retire 5, remets 1 · four.",
            "Aide · Help : 47 − 3 = 44, puis 44 − 20 = 24 · step by "
            "step."]
        sp["defi"] = ("69 " + MOINS + " 4 :", "", 65)
        sp["hw"] = [("calc", c5_sub(37, 3)), ("calc", c5_sub(58, 4)),
                    ("calc", c5_sub(46, 4)), ("calc", c5_sub(66, 2)),
                    ("calc", c5_sub(28, 4)), ("calc", c5_sub(66, 2)),
                    ("calc", c5_sub(38, 4)), ("calc", c5_sub(57, 3))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("47 perles. On enlève 3. Combien restent ?",
                       "47 beads. Take away 3. How many are left?",
                       "perles", 44)
        sp["t1"] = "Montre 6 − 3 au boulier, deux fois."
        sp["selfcheck"] = [
            ("J'enlève 1, 2, 3, 4 avec C5.",
             "I subtract 1-4 with the friend of 5."),
            ("Je retire 5, je remets l'ami.",
             "I take 5 away, put the friend back."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 19:
        sp["tag"] = "Module 7 · C5 soustraction"
        sp["titre"] = ("Soustractions C5 à deux chiffres",
                       "Two-digit C5 subtraction")
        sp["ligne_t"] = ("Dizaines ensemble, unités avec l'ami de 5. "
                         "58 " + MOINS + " 24 = 34.",
                         "Tens together, ones with the friend of 5.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [67, 29, 83]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Use the friend of 5. Write the "
                        "answer.",
                        "Soustrais. Utilise l'ami de 5. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_sub(58, 24), c5_sub(67, 13),
                                  c5_sub(46, 22)])
        sp["c_items"] = [("calc", "78 " + MOINS + " 43", 35),
                         ("calc", "29 " + MOINS + " 4", 25),
                         ("cmp", "58 ou 85 : + petit ?", 58),
                         ("calc", "66 " + MOINS + " 41", 25),
                         ("calc", "39 " + MOINS + " 3", 36),
                         ("calc", "35 + 42", 77)]
        sp["astuce"] = "Dizaines ensemble, unités C5."
        sp["dictee"] = [d(67), d(29), d(83), d(54)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C5", "67 crayons. On enlève 13 crayons. Combien restent ?",
             "67 pencils. Take away 13. How many are left?", "crayons",
             54),
            ("Monnaie", "78 FCFA. On dépense 24 FCFA. Combien "
             "reste-t-il ?",
             "78 FCFA. Spend 24 FCFA. How much is left?", "FCFA", 54),
            ("Deux étapes", "89 perles. On enlève 4, puis 40. Combien ?",
             "89 beads. Take away 4, then 40. How many?", "perles", 45)]
        sp["aides"] = [
            "Aide · Help : 8 − 3 : retire 5, remets 2 · 67 − 13 = 54.",
            "Aide · Help : 8 − 4 : retire 5, remets 1 · 78 − 24 = 54.",
            "Aide · Help : 89 − 4 = 85, puis 85 − 40 = 45 · step by "
            "step."]
        sp["defi"] = ("97 " + MOINS + " 42 :", "", 55)
        sp["hw"] = [("calc", c5_sub(78, 34)), ("calc", c5_sub(66, 23)),
                    ("calc", c5_sub(95, 42)), ("calc", c5_sub(87, 13)),
                    ("calc", c5_sub(48, 24)), ("calc", c5_sub(96, 42)),
                    ("calc", c5_sub(58, 34)), ("calc", c5_sub(75, 24))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("86 crayons. On enlève 23. Combien restent ?",
                       "86 pencils. Take away 23. How many are left?",
                       "crayons", 63)
        sp["t1"] = "Récite 3 soustractions C5 à deux chiffres."
        sp["selfcheck"] = [
            ("Je soustrais à deux chiffres avec C5.",
             "I subtract two digits with C5."),
            ("Dizaines ensemble, unités C5.",
             "Tens together, ones with C5."),
            ("Je montre la soustraction au boulier.",
             "I can show it on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 20:
        sp["tag"] = "Module 7 · C5 soustraction"
        sp["titre"] = ("Le point — la soustraction C5",
                       "Check-up — C5 subtraction")
        sp["ligne_t"] = ("Soustrais avec l'ami de 5. 1 point par réponse.",
                         "Subtract with the friend of 5. 1 point each.")
        sp["cons_A"] = ("Review C5 subtraction: abacuses, then the band.",
                        "Révise la soustraction C5 : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [76, 49, 90]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Use the friend of 5. Write the "
                        "answer.",
                        "Soustrais. Utilise l'ami de 5. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_sub(67, 24), c5_sub(38, 14),
                                  c5_sub(96, 42)])
        sp["c_items"] = [("calc", "7 " + MOINS + " 3", 4),
                         ("calc", "36 " + MOINS + " 21", 15),
                         ("calc", "6 " + MOINS + " 4", 2),
                         ("calc", "58 " + MOINS + " 23", 35),
                         ("calc", "8 " + MOINS + " 3", 5),
                         ("calc", "24 + 52", 76)]
        sp["astuce"] = "Retire 5, remets l'ami."
        sp["dictee"] = [d(76), d(49), d(90), d(32)]
        sp["eval_items"] = [("calc", c5_sub(38, 4)),
                            ("calc", c5_sub(46, 2)),
                            ("calc", c5_sub(57, 4)),
                            ("calc", c5_sub(65, 3)),
                            ("calc", c5_sub(28, 4)),
                            ("calc", c5_sub(66, 4)),
                            ("calc", c5_sub(46, 2)),
                            ("calc", c5_sub(78, 4))]
        sp["eval_ans"] = [g.calc_val(*p) for _k, p in sp["eval_items"]]
        sp["eval_consg"] = ("Subtract with the friend of 5. Write the "
                            "answer. 1 point each.",
                            "Soustrais avec l'ami de 5. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C5", "76 billes. On enlève 23 billes. Combien restent ?",
             "76 marbles. Take away 23. How many are left?", "billes",
             53),
            ("Monnaie", "99 FCFA. On dépense 34 FCFA. Combien "
             "reste-t-il ?",
             "99 FCFA. Spend 34 FCFA. How much is left?", "FCFA", 65),
            ("Deux étapes", "88 perles. On enlève 4, puis 30. Combien ?",
             "88 beads. Take away 4, then 30. How many?", "perles", 54)]
        sp["aides"] = [
            "Aide · Help : 6 − 3 : retire 5, remets 2 · 76 − 23 = 53.",
            "Aide · Help : 9 − 4 : retire 5, remets 1 · 99 − 34 = 65.",
            "Aide · Help : 88 − 4 = 84, puis 84 − 30 = 54 · step by "
            "step."]
        sp["defi"] = ("98 " + MOINS + " 43 :", "", 55)
        sp["hw"] = [("calc", c5_sub(87, 23)), ("calc", c5_sub(96, 32)),
                    ("calc", c5_sub(68, 14)), ("calc", c5_sub(96, 42)),
                    ("calc", c5_sub(75, 24)), ("calc", c5_sub(58, 14)),
                    ("calc", c5_sub(97, 43)), ("calc", c5_sub(66, 22))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("95 perles. On enlève 42. Combien restent ?",
                       "95 beads. Take away 42. How many are left?",
                       "perles", 53)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 21:
        sp["tag"] = "Module 8 · Choix de la technique"
        sp["titre"] = ("Choisir la bonne technique",
                       "Choosing the right strategy")
        sp["ligne_t"] = ("Terres libres ? DIRECT. Terres manquantes ? "
                         "L'ami de 5 !",
                         "Earth beads free? Direct. Not enough? Friend "
                         "of 5!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [59, 82, 31]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Choose the strategy.",
                        "Ajoute ou soustrais. Choisis la technique.")
        sp["b_items"] = ("calc", [c5_add(23, 34), dir_sub(46, 21),
                                  c5_sub(58, 24)])
        sp["c_items"] = [("calc", "14 + 32", 46), ("calc", "27 " + MOINS +
                         " 3", 24), ("cmp", "63 ou 36 : + grand ?", 63),
                         ("calc", "31 + 24", 55), ("calc", "48 " + MOINS +
                         " 23", 25), ("cmp", "72 ou 27 : + petit ?", 27)]
        sp["astuce"] = "DIRECT ou ami de 5."
        sp["dictee"] = [d(59), d(82), d(31), d(46)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Choix", "34 billes + 23 billes. Combien ?",
             "34 marbles + 23 marbles. How many?", "billes", 57),
            ("Monnaie", "68 FCFA. On dépense 24 FCFA. Combien "
             "reste-t-il ?",
             "68 FCFA. Spend 24 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "76 perles. On enlève 3, puis 20. Combien ?",
             "76 beads. Take away 3, then 20. How many?", "perles", 53)]
        sp["aides"] = [
            "Aide · Help : 4 + 3 : terres manquantes — ami de 5.",
            "Aide · Help : 8 − 4 : retire 5, remets 1 · sixty-four.",
            "Aide · Help : 76 − 3 = 73, puis 73 − 20 = 53 · step by "
            "step."]
        sp["defi"] = ("36 + 52 :", "", 88)
        sp["hw"] = [("calc", c5_add(32, 24)), ("calc", c5_sub(78, 44)),
                    ("calc", (45, "+", 32)), ("calc", c5_sub(57, 3)),
                    ("calc", c5_add(24, 42)), ("calc", (66, MOINS, 42)),
                    ("calc", c5_add(43, 22)), ("calc", c5_sub(86, 34))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("33 crayons + 45 crayons. Combien ?",
                       "33 pencils + 45 pencils. How many?", "crayons",
                       78)
        sp["t1"] = "Choisis la technique : 3 additions."
        sp["selfcheck"] = [
            ("Je choisis DIRECT ou ami de 5.",
             "I choose direct or friend of 5."),
            ("Je calcule vite et juste.", "I work out fast and right."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 22:
        sp["tag"] = "Module 8 · Choix de la technique"
        sp["titre"] = ("Mélanges plus et moins",
                       "Mixed plus and minus")
        sp["ligne_t"] = ("Ajoute ou soustrais : terres libres ? DIRECT. "
                         "Sinon l'ami de 5.",
                         "Add or subtract: earths free? Direct. Else the "
                         "friend of 5.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [35, 64, 82]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Choose the strategy.",
                        "Ajoute ou soustrais. Choisis la technique.")
        sp["b_items"] = ("calc", [c5_add(31, 4), dir_add(30, 12),
                                  c5_sub(47, 13)])
        sp["c_items"] = [("calc", "31 + 4", 35),
                         ("calc", "48 " + MOINS + " 23", 25),
                         ("cmp", "45 ou 54 : + grand ?", 54),
                         ("calc", "76 " + MOINS + " 31", 45),
                         ("calc", "23 + 42", 65),
                         ("cmp", "29 ou 92 : + petit ?", 29)]
        sp["astuce"] = "DIRECT ou ami de 5."
        sp["dictee"] = [d(35), d(64), d(27), d(91)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Choix", "45 crayons + 32 crayons. Combien ?",
             "45 pencils + 32 pencils. How many?", "crayons", 77),
            ("Monnaie", "87 FCFA. On dépense 43 FCFA. Combien "
             "reste-t-il ?",
             "87 FCFA. Spend 43 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "88 perles. On enlève 24, puis 30. Combien ?",
             "88 beads. Take away 24, then 30. How many?", "perles", 34)]
        sp["aides"] = [
            "Aide · Help : 31 + 4 : terres manquantes — ami de 5 · "
            "thirty-five.",
            "Aide · Help : 80 − 40 = 40, 7 − 3 = 4 · forty-four.",
            "Aide · Help : 88 − 24 = 64, puis 64 − 30 = 34 · step by "
            "step."]
        sp["defi"] = ("62 + 3 :", "", 65)
        sp["hw"] = [("calc", c5_add(31, 4)), ("calc", (45, "+", 32)),
                    ("calc", c5_sub(78, 34)), ("calc", (66, MOINS, 21)),
                    ("calc", c5_add(23, 42)), ("calc", (95, MOINS, 52)),
                    ("calc", dir_add(30, 12)), ("calc", c5_sub(57, 3))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("45 crayons + 32 crayons. Combien ?",
                       "45 pencils + 32 pencils. How many?", "crayons",
                       77)
        sp["t1"] = "Choisis la technique : 3 calculs."
        sp["selfcheck"] = [
            ("Je choisis DIRECT ou ami de 5.",
             "I choose direct or friend of 5."),
            ("Je calcule vite et juste.", "I work out fast and right."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 23:
        sp["tag"] = "Module 8 · Choix de la technique"
        sp["titre"] = ("Le point — choisir la technique",
                       "Check-up — choosing the method")
        sp["ligne_t"] = ("Choisis DIRECT ou l'ami de 5. 1 point par "
                         "réponse.",
                         "Choose direct or the friend of 5. 1 point "
                         "each.")
        sp["cons_A"] = ("Review choosing the method: abacuses, then the "
                        "band.",
                        "Révise le choix de la technique : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [93, 52, 41]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Choose the strategy. Write "
                        "the answer.",
                        "Ajoute ou soustrais. Choisis la technique. Écris "
                        "la réponse.")
        sp["b_items"] = ("calc", [(52, "+", 41), c5_add(31, 4),
                                  c5_sub(78, 34)])
        sp["c_items"] = [("calc", "52 + 41", 93),
                         ("cmp", "36 ou 63 : + grand ?", 63),
                         ("calc", "87 " + MOINS + " 43", 44),
                         ("calc", "14 + 32", 46),
                         ("cmp", "48 ou 84 : + petit ?", 48),
                         ("calc", "68 " + MOINS + " 24", 44)]
        sp["astuce"] = "DIRECT ou ami de 5."
        sp["dictee"] = [d(93), d(44), d(27), d(85)]
        sp["eval_items"] = [("soroban", 23),
                            ("calc", (34, "+", 45)),
                            ("soroban", 93), ("calc", c5_add(31, 4)),
                            ("soroban", 60), ("calc", c5_sub(78, 34)),
                            ("calc", (87, MOINS, 43)),
                            ("calc", (66, MOINS, 21))]
        sp["eval_ans"] = [23, 79, 93, 35, 60, 44, 44, 45]
        sp["eval_consg"] = ("Read each abacus, choose the strategy and "
                            "write the answer. 1 point each.",
                            "Lis le boulier, choisis la technique et "
                            "écris la réponse. 1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Choix", "56 perles + 23 perles. Combien ?",
             "56 beads + 23 beads. How many?", "perles", 79),
            ("Monnaie", "95 FCFA. On dépense 52 FCFA. Combien "
             "reste-t-il ?",
             "95 FCFA. Spend 52 FCFA. How much is left?", "FCFA", 43),
            ("Deux étapes", "99 perles. On enlève 34, puis 20. Combien ?",
             "99 beads. Take away 34, then 20. How many?", "perles", 45)]
        sp["aides"] = [
            "Aide · Help : 52 + 41 : dizaines ensemble, unités 2 + 1 · "
            "ninety-three.",
            "Aide · Help : 90 − 50 = 40, 5 − 2 = 3 · forty-three.",
            "Aide · Help : 99 − 34 = 65, puis 65 − 20 = 45 · step by "
            "step."]
        sp["defi"] = ("42 + 34 :", "", 76)
        sp["hw"] = [("calc", (52, "+", 41)), ("calc", c5_add(23, 42)),
                    ("calc", c5_sub(96, 42)), ("calc", (78, MOINS, 34)),
                    ("calc", dir_add(40, 3)), ("calc", (87, MOINS, 43)),
                    ("calc", c5_add(14, 2)), ("calc", (95, MOINS, 41))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("52 perles + 41 perles. Combien ?",
                       "52 beads + 41 beads. How many?", "perles", 93)
        sp["t1"] = "Choisis la technique : 3 calculs."
        sp["selfcheck"] = [
            ("Je choisis DIRECT ou ami de 5.",
             "I choose direct or friend of 5."),
            ("Je calcule vite et juste.", "I work out fast and right."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(12, 24)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CP", niv=3)

if __name__ == "__main__":
    main()
