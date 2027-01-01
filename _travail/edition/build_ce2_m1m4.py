#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Modules M1 (S1-2 : passerelle révisions 3 tiges, DIRECT + C5 +
C10), M2 (S3-5 : sens de la multiplication, groupes égaux ×2-×4) et
M3 (S6-11 : tables ×2 à ×7, une table par séance + révisions).
Évaluations notées /8 en S2 et S5. La multiplication reste ≤ 999
(cible calc_val « × » : multiplicateur 2-9, multiplicande ≤ 99) ; le
÷ n'arrive qu'en M6. Chaque réponse est CALCULÉE puis vérifiée par
assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS, dir3_add, dir3_sub
from build_ce1_m5m8 import c10_add, c10_sub
from build_cp_m5m8 import c5_add, c5_sub
import build_kg_m1m2 as g

g.TIGES = 3          # soroban 3 tiges : centaines, dizaines, unités
g.LIM = 999
g.C10 = True         # révisions C10 autorisées ; la discipline × est
# portée par calc_val (tables 2-9, × posée 2×1 ≤ 999) et par mul().


def mul(a, k):
    """Table ×2-9 : a groupes de k (a ≤ 10 en pratique)."""
    assert 1 <= a <= 10 and 2 <= k <= 9, (a, k)
    return a * k


def make_spec(S):
    assert 1 <= S <= 11
    BF = {1: 211, 2: 311, 3: 41, 4: 51, 5: 61, 6: 21, 7: 31, 8: 71,
          9: 81, 10: 91, 11: 101}
    HOLES = {1: (2, 5, 8), 2: (1, 6, 9), 3: (0, 4, 7), 4: (2, 6, 9),
             5: (1, 3, 8), 6: (0, 5, 8), 7: (2, 4, 7), 8: (1, 5, 9),
             9: (0, 4, 8), 10: (2, 6, 9), 11: (1, 3, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    X = "\u00d7"

    if S == 1:
        sp["tag"] = "Module 1 · Passerelle et révisions"
        sp["titre"] = ("Le soroban — révision", "The soroban — review")
        sp["ligne_t"] = ("Révision : 3 tiges, DIRECT, ami de 5 et "
                         "échange de 10 — tout ce que je sais.",
                         "Review: 3 rods, direct, the friend of 5 and "
                         "the exchange of 10 — everything I know.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [236, 450, 708]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [320, 74, 506])
        sp["c_items"] = [("calc", "123 + 245", g.calc_val(123, "+", 245)),
                         ("calc", "415 " + MOINS + " 8", g.calc_val(415, MOINS, 8)),
                         ("cmp", "320/302 : + grand ?", 320),
                         ("calc", "60 " + MOINS + " 8", g.calc_val(60, MOINS, 8)),
                         ("calc", "31 + 4", g.calc_val(31, "+", 4)),
                         ("cmp", "999/998 : + petit ?", 998)]
        sp["astuce"] = "Je révise tout !"
        sp["dictee"] = [d(236), d(450), d(708), d(89)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "214 billes et 123 billes. Combien ?",
             "214 marbles and 123 marbles. How many?", "billes",
             dir3_add(214, 123)[0] + dir3_add(214, 123)[2]),
            ("Monnaie", "450 FCFA. On dépense 210 FCFA. Combien "
             "reste-t-il ?",
             "450 FCFA. Spend 210 FCFA. How much is left?", "FCFA",
             dir3_sub(450, 210)[0] - dir3_sub(450, 210)[2]),
            ("Retrait", "380 billes. On enlève 45. Combien ?",
             "380 marbles. Take away 45. How many?", "billes",
             g.calc_val(380, MOINS, 45))]
        sp["aides"] = [
            "Aide · Help : 214 + 123 — tige par tige : 300, puis 30, "
            "puis 7 · three hundred thirty-seven.",
            "Aide · Help : 450 − 210 — tige par tige : 240 · two hundred "
            "forty.",
            "Aide · Help : 380 − 45 : échange 1 dizaine — 80 − 45 = 35 "
            "· three hundred thirty-five."]
        sp["defi"] = ("415 " + MOINS + " 8 :", "",
                      g.calc_val(415, MOINS, 8))
        sp["hw"] = [("calc", dir3_add(105, 214)),
                    ("calc", c10_sub(62, 9)),
                    ("calc", dir3_sub(879, 306)),
                    ("calc", c10_add(48, 7)),
                    ("calc", (35, "+", 44)),
                    ("calc", (96, MOINS, 42)),
                    205, 340]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("124 billes et 213 billes. Combien ?",
                       "124 marbles and 213 marbles. How many?",
                       "billes", dir3_add(124, 213)[0]
                       + dir3_add(124, 213)[2])
        sp["t1"] = "Compte de 1 à 1000, de 10 en 10."
        sp["selfcheck"] = [
            ("Je lis un nombre à 3 chiffres.",
             "I can read a 3-digit number."),
            ("Je choisis DIRECT, C5 ou C10.", "I choose direct, C5 or "
             "C10."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle et révisions"
        sp["titre"] = ("Le point — révisions", "Check-up — review")
        sp["ligne_t"] = ("Révise lecture, +, −, C5 et C10. 1 point par "
                         "réponse.",
                         "Review reading, +, −, C5 and C10. 1 point "
                         "each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [143, 520, 609]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [407, 265, 91])
        sp["c_items"] = [("calc", "300 + 60", g.calc_val(300, "+", 60)),
                         ("cmp", "420/402 : + grand ?", 420),
                         ("calc", "56 + 8", g.calc_val(56, "+", 8)),
                         ("calc", "100 + 80", g.calc_val(100, "+", 80)),
                         ("cmp", "999/998 : + petit ?", 998),
                         ("calc", "52 " + MOINS + " 8", g.calc_val(52, MOINS, 8))]
        sp["astuce"] = "Tout ce que je sais !"
        sp["dictee"] = [d(483), d(260), d(91), d(708)]
        sp["eval_items"] = [("soroban", 245),
                            ("calc", c10_add(47, 8)),
                            ("pv", (3, 2, 5)),
                            ("soroban", 50),
                            ("calc", c10_sub(56, 8)),
                            ("calc", dir3_add(120, 204)),
                            ("calc", c5_add(31, 4)),
                            ("soroban", 815)]
        sp["eval_ans"] = [245, 55, 325, 50, 48, 324, 35, 815]
        sp["eval_consg"] = ("Read, decompose or calculate. Write the "
                            "answer. 1 point each.",
                            "Lis, décompose ou calcule. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "132 billes et 204 billes. Combien ?",
             "132 marbles and 204 marbles. How many?", "billes",
             dir3_add(132, 204)[0] + dir3_add(132, 204)[2]),
            ("Monnaie", "95 FCFA. On dépense 6 FCFA. Combien reste-t-il "
             "?",
             "95 FCFA. Spend 6 FCFA. How much is left?", "FCFA",
             g.calc_val(95, MOINS, 6)),
            ("Deux étapes", "340 − 40, puis − 100. Combien ?",
             "340 take 40, then take 100. How many?", "perles", 200)]
        sp["aides"] = [
            "Aide · Help : 132 + 204 — tige par tige · three hundred "
            "thirty-six.",
            "Aide · Help : 95 − 6 : échange 1 dizaine — 15 − 6 = 9 · "
            "eighty-nine.",
            "Aide · Help : 340 − 40 = 300, puis 300 − 100 = 200 · step "
            "by step."]
        sp["defi"] = ("8 dizaines et 2 unités :", "", 82)
        sp["hw"] = [("calc", c10_add(65, 8)),
                    ("calc", dir3_sub(569, 235)),
                    ("calc", c5_sub(78, 4)),
                    ("calc", c10_sub(63, 9)),
                    ("calc", (44, "+", 3)),
                    ("calc", (88, MOINS, 42)),
                    483, 260]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3 centaines et 2 dizaines de perles. Combien ?",
                       "3 hundreds and 2 tens of beads. How many?",
                       "perles", 320)
        sp["t1"] = "Récite amis de 5 puis de 10."
        sp["selfcheck"] = [
            ("Je sais tout réviser.", "I can review it all."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 3:
        sp["tag"] = "Module 2 · Sens de la multiplication"
        sp["titre"] = ("La multiplication — groupes égaux",
                       "Multiplication — equal groups")
        sp["ligne_t"] = ("5 " + X + " 2 : 5 groupes de 2 — comme "
                         "2 + 2 + 2 + 2 + 2. Le résultat reste sur la "
                         "tige.",
                         "5 " + X + " 2: 5 groups of 2 — like 2 + 2 + 2 "
                         "+ 2 + 2. The result stays on the rod.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [12, 24, 36]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(6, X, 2), (9, X, 2), (7, X, 3)])
        sp["c_items"] = [("calc", "5 " + X + " 2", mul(5, 2)),
                         ("calc", "8 " + X + " 2", mul(8, 2)),
                         ("calc", "4 " + X + " 3", mul(4, 3)),
                         ("calc", "10 " + X + " 2", mul(10, 2)),
                         ("cmp", "12/21 : + grand ?", 21),
                         ("calc", "20 + 4", g.calc_val(20, "+", 4))]
        sp["astuce"] = "Groupes égaux."
        sp["dictee"] = [d(12), d(24), d(36), d(18)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "3 paniers de 2 balles. Combien de balles ?",
             "3 baskets of 2 balls. How many balls?", "balles",
             mul(3, 2)),
            ("Groupes", "5 groupes de 2 billes. Combien ?",
             "5 groups of 2 marbles. How many?", "billes", mul(5, 2)),
            ("Monnaie", "3 billes à 5 FCFA chacune. Combien ?",
             "3 marbles at 5 FCFA each. How much?", "FCFA", mul(3, 5))]
        sp["aides"] = [
            "Aide · Help : 3 " + X + " 2 = 2 + 2 + 2 = 6 · six.",
            "Aide · Help : 5 " + X + " 2 = 2 + 2 + 2 + 2 + 2 = 10 · "
            "ten.",
            "Aide · Help : 3 " + X + " 5 = 5 + 5 + 5 = 15 FCFA · "
            "fifteen."]
        sp["defi"] = ("6 " + X + " 3 :", "", mul(6, 3))
        sp["hw"] = [("calc", (2, X, 8)), ("calc", (4, X, 2)),
                    ("calc", (6, X, 3)), ("calc", (9, X, 2)),
                    ("calc", (5, X, 3)), ("calc", (10, X, 2)),
                    12, 24]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("4 paniers de 3 balles. Combien de balles ?",
                       "4 baskets of 3 balls. How many balls?", "balles",
                       mul(4, 3))
        sp["t1"] = "Compte de 2 en 2 jusqu'à 24."
        sp["selfcheck"] = [
            ("Je vois des groupes égaux.", "I see equal groups."),
            ("Je dis « groupes de » avant " + X + ".",
             "I say « groups of » before " + X + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 4:
        sp["tag"] = "Module 2 · Sens de la multiplication"
        sp["titre"] = ("Groupes égaux — problèmes",
                       "Equal groups — word problems")
        sp["ligne_t"] = ("Des groupes égaux partout : billes, paniers, "
                         "FCFA. Je compte les groupes, puis "
                         "j'multiplie.",
                         "Equal groups everywhere: marbles, baskets, "
                         "FCFA. Count the groups, then multiply.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [15, 28, 40]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(4, X, 2), (3, X, 3), (5, X, 3)])
        sp["c_items"] = [("calc", "6 " + X + " 4", mul(6, 4)),
                         ("calc", "8 " + X + " 3", mul(8, 3)),
                         ("calc", "9 " + X + " 2", mul(9, 2)),
                         ("calc", "5 " + X + " 4", mul(5, 4)),
                         ("cmp", "12/21 : + petit ?", 12),
                         ("calc", "12 + 3", g.calc_val(12, "+", 3))]
        sp["astuce"] = "Groupes, puis " + X + "."
        sp["dictee"] = [d(8), d(15), d(21), d(28)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "6 groupes de 4 billes. Combien ?",
             "6 groups of 4 marbles. How many?", "billes", mul(6, 4)),
            ("Monnaie", "4 cahiers à 5 FCFA chacun. Combien ?",
             "4 notebooks at 5 FCFA each. How much?", "FCFA", mul(4, 5)),
            ("Deux étapes", "3 groupes de 4, puis + 100. Combien ?",
             "3 groups of 4, then add 100. How many?", "perles", 112)]
        sp["aides"] = [
            "Aide · Help : 6 " + X + " 4 = 4 + 4 + 4 + 4 + 4 + 4 = 24 · "
            "twenty-four.",
            "Aide · Help : 4 " + X + " 5 = 5 + 5 + 5 + 5 = 20 FCFA · "
            "twenty.",
            "Aide · Help : 3 " + X + " 4 = 12, puis 12 + 100 = 112 · "
            "step by step."]
        sp["defi"] = ("7 " + X + " 4 :", "", mul(7, 4))
        sp["hw"] = [("calc", (3, X, 2)), ("calc", (7, X, 3)),
                    ("calc", (2, X, 4)), ("calc", (8, X, 2)),
                    ("calc", (6, X, 3)), ("calc", (4, X, 4)),
                    15, 40]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5 groupes de 4 billes. Combien ?",
                       "5 groups of 4 marbles. How many?", "billes",
                       mul(5, 4))
        sp["t1"] = "Compte de 3 en 3 jusqu'à 30."
        sp["selfcheck"] = [
            ("Je résous des problèmes " + X + ".",
             "I solve " + X + " word problems."),
            ("Je compte les groupes d'abord.",
             "I count the groups first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 5:
        sp["tag"] = "Module 2 · Sens de la multiplication"
        sp["titre"] = ("Le point — le sens de " + X,
                       "Check-up — the meaning of " + X)
        sp["ligne_t"] = ("Révise les groupes égaux " + X + "2, " + X +
                         "3, " + X + "4. 1 point par réponse.",
                         "Review equal groups " + X + "2, " + X + "3, "
                         + X + "4. 1 point each.")
        sp["cons_A"] = ("Review equal groups: abacuses, then the band.",
                        "Révise les groupes égaux : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [16, 30, 45]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [12, 24, 8])
        sp["c_items"] = [("calc", "3 " + X + " 3", mul(3, 3)),
                         ("calc", "8 " + X + " 2", mul(8, 2)),
                         ("calc", "5 " + X + " 3", mul(5, 3)),
                         ("calc", "2 " + X + " 4", mul(2, 4)),
                         ("cmp", "16/30 : + grand ?", 30),
                         ("calc", "10 " + X + " 2", mul(10, 2))]
        sp["astuce"] = "Groupes égaux !"
        sp["dictee"] = [d(9), d(12), d(20), d(24)]
        sp["eval_items"] = [("soroban", 12),
                            ("calc", (3, X, 3)),
                            ("calc", (8, X, 2)),
                            ("pv", (1, 2, 0)),
                            ("soroban", 30),
                            ("calc", (5, X, 4)),
                            ("calc", (20, MOINS, 6)),
                            ("soroban", 24)]
        sp["eval_ans"] = [12, 9, 16, 120, 30, 20, 14, 24]
        sp["eval_consg"] = ("Read, decompose or multiply. Write the "
                            "answer. 1 point each.",
                            "Lis, décompose ou multiplie. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "7 groupes de 2 billes. Combien ?",
             "7 groups of 2 marbles. How many?", "billes", mul(7, 2)),
            ("Monnaie", "6 billes à 4 FCFA chacune. Combien ?",
             "6 marbles at 4 FCFA each. How much?", "FCFA", mul(6, 4)),
            ("Deux étapes", "5 groupes de 3, puis + 100. Combien ?",
             "5 groups of 3, then add 100. How many?", "perles", 115)]
        sp["aides"] = [
            "Aide · Help : 7 " + X + " 2 = 2 + 2 + 2 + 2 + 2 + 2 + 2 = "
            "14 · fourteen.",
            "Aide · Help : 6 " + X + " 4 = 24 FCFA · twenty-four.",
            "Aide · Help : 5 " + X + " 3 = 15, puis 15 + 100 = 115 · "
            "step by step."]
        sp["defi"] = ("5 " + X + " 5 :", "", mul(5, 5))
        sp["hw"] = [("calc", (6, X, 2)), ("calc", (4, X, 3)),
                    ("calc", (9, X, 2)), ("calc", (3, X, 4)),
                    ("calc", (7, X, 2)), ("calc", (2, X, 2)),
                    16, 30]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("6 groupes de 5 billes. Combien ?",
                       "6 groups of 5 marbles. How many?", "billes",
                       mul(6, 5))
        sp["t1"] = "Compte de 4 en 4 jusqu'à 40."
        sp["selfcheck"] = [
            ("Je sais ce que veut dire " + X + ".",
             "I know what " + X + " means."),
            ("Je compte des groupes égaux.", "I count equal groups."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 6:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("La table de 2", "The 2 times table")
        sp["ligne_t"] = ("Table de 2 : 2, 4, 6, 8… Chaque groupe "
                         "d'1 dizaine aide : 6 " + X + " 2 — 6 groupes "
                         "de 2.",
                         "The 2 times table: 2, 4, 6, 8… Each ten-group "
                         "helps: 6 " + X + " 2 — 6 groups of 2.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [14, 18, 20]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(2, X, 2), (5, X, 2), (9, X, 2)])
        sp["c_items"] = [("calc", "3 " + X + " 2", mul(3, 2)),
                         ("calc", "7 " + X + " 2", mul(7, 2)),
                         ("calc", "10 " + X + " 2", mul(10, 2)),
                         ("calc", "6 " + X + " 2", mul(6, 2)),
                         ("cmp", "14/12 : + grand ?", 14),
                         ("calc", "24 " + MOINS + " 10",
                          g.calc_val(24, MOINS, 10))]
        sp["astuce"] = "De 2 en 2."
        sp["dictee"] = [d(2), d(4), d(6), d(8)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "9 groupes de 2 billes. Combien ?",
             "9 groups of 2 marbles. How many?", "billes", mul(9, 2)),
            ("Monnaie", "10 billes à 2 FCFA chacune. Combien ?",
             "10 marbles at 2 FCFA each. How much?", "FCFA", mul(10, 2)),
            ("Deux étapes", "10 " + X + " 2, puis − 5. Combien ?",
             "10 " + X + " 2, then take 5. How many?", "perles", 15)]
        sp["aides"] = [
            "Aide · Help : 9 " + X + " 2 = 18 · eighteen.",
            "Aide · Help : 10 " + X + " 2 = 20 FCFA · twenty.",
            "Aide · Help : 10 " + X + " 2 = 20, puis 20 − 5 = 15 · step "
            "by step."]
        sp["defi"] = ("8 " + X + " 2 :", "", mul(8, 2))
        sp["hw"] = [("calc", (2, X, 2)), ("calc", (6, X, 2)),
                    ("calc", (10, X, 2)), ("calc", (7, X, 2)),
                    ("calc", (4, X, 2)), ("calc", (9, X, 2)),
                    14, 20]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("9 groupes de 2 billes. Combien ?",
                       "9 groups of 2 marbles. How many?", "billes",
                       mul(9, 2))
        sp["t1"] = "Récite la table de 2."
        sp["selfcheck"] = [
            ("Je connais la table de 2.", "I know the 2 times table."),
            ("Je la récite vite.", "I recite it fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 7:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("La table de 3", "The 3 times table")
        sp["ligne_t"] = ("Table de 3 : 3, 6, 9, 12… + la table de 2 en "
                         "révision. 6 " + X + " 3 : 6 groupes de 3.",
                         "The 3 times table: 3, 6, 9, 12… plus the 2 "
                         "times table in review. 6 " + X + " 3: 6 "
                         "groups of 3.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [21, 27, 30]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(3, X, 3), (6, X, 3), (10, X, 3)])
        sp["c_items"] = [("calc", "4 " + X + " 3", mul(4, 3)),
                         ("calc", "8 " + X + " 3", mul(8, 3)),
                         ("calc", "9 " + X + " 3", mul(9, 3)),
                         ("calc", "2 " + X + " 3", mul(2, 3)),
                         ("cmp", "27/30 : + petit ?", 27),
                         ("calc", "7 " + X + " 2", mul(7, 2))]
        sp["astuce"] = "De 3 en 3."
        sp["dictee"] = [d(3), d(6), d(9), d(12)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "7 groupes de 3 billes. Combien ?",
             "7 groups of 3 marbles. How many?", "billes", mul(7, 3)),
            ("Monnaie", "9 billes à 3 FCFA chacune. Combien ?",
             "9 marbles at 3 FCFA each. How much?", "FCFA", mul(9, 3)),
            ("Deux étapes", "10 " + X + " 3, puis − 6. Combien ?",
             "10 " + X + " 3, then take 6. How many?", "perles", 24)]
        sp["aides"] = [
            "Aide · Help : 7 " + X + " 3 = 21 · twenty-one.",
            "Aide · Help : 9 " + X + " 3 = 27 FCFA · twenty-seven.",
            "Aide · Help : 10 " + X + " 3 = 30, puis 30 − 6 = 24 · step "
            "by step."]
        sp["defi"] = ("9 " + X + " 3 :", "", mul(9, 3))
        sp["hw"] = [("calc", (3, X, 3)), ("calc", (7, X, 3)),
                    ("calc", (10, X, 3)), ("calc", (5, X, 3)),
                    ("calc", (8, X, 2)), ("calc", (6, X, 3)),
                    21, 30]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("7 groupes de 3 billes. Combien ?",
                       "7 groups of 3 marbles. How many?", "billes",
                       mul(7, 3))
        sp["t1"] = "Récite tables de 2 et 3."
        sp["selfcheck"] = [
            ("Je connais la table de 3.", "I know the 3 times table."),
            ("Je revois la table de 2.", "I review the 2 times table."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 8:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("La table de 4", "The 4 times table")
        sp["ligne_t"] = ("Table de 4 : 4, 8, 12… le double de la table "
                         "de 2 ! 7 " + X + " 4 : 7 groupes de 4.",
                         "The 4 times table: 4, 8, 12… twice the 2 "
                         "times table! 7 " + X + " 4: 7 groups of 4.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [24, 32, 40]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(4, X, 4), (7, X, 4), (10, X, 4)])
        sp["c_items"] = [("calc", "3 " + X + " 4", mul(3, 4)),
                         ("calc", "8 " + X + " 4", mul(8, 4)),
                         ("calc", "6 " + X + " 4", mul(6, 4)),
                         ("calc", "2 " + X + " 4", mul(2, 4)),
                         ("cmp", "32/40 : + petit ?", 32),
                         ("calc", "9 " + X + " 3", mul(9, 3))]
        sp["astuce"] = "De 4 en 4."
        sp["dictee"] = [d(4), d(8), d(12), d(16)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "10 groupes de 4 billes. Combien ?",
             "10 groups of 4 marbles. How many?", "billes", mul(10, 4)),
            ("Monnaie", "8 billes à 4 FCFA chacune. Combien ?",
             "8 marbles at 4 FCFA each. How much?", "FCFA", mul(8, 4)),
            ("Deux étapes", "9 " + X + " 4, puis − 10. Combien ?",
             "9 " + X + " 4, then take 10. How many?", "perles", 26)]
        sp["aides"] = [
            "Aide · Help : 10 " + X + " 4 = 40 · forty.",
            "Aide · Help : 8 " + X + " 4 = 32 FCFA · thirty-two.",
            "Aide · Help : 9 " + X + " 4 = 36, puis 36 − 10 = 26 · step "
            "by step."]
        sp["defi"] = ("6 " + X + " 4 :", "", mul(6, 4))
        sp["hw"] = [("calc", (4, X, 4)), ("calc", (8, X, 4)),
                    ("calc", (10, X, 4)), ("calc", (5, X, 4)),
                    ("calc", (7, X, 3)), ("calc", (6, X, 2)),
                    24, 40]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("10 groupes de 4 billes. Combien ?",
                       "10 groups of 4 marbles. How many?", "billes",
                       mul(10, 4))
        sp["t1"] = "Récite tables de 3 et 4."
        sp["selfcheck"] = [
            ("Je connais la table de 4.", "I know the 4 times table."),
            ("Je vois les doubles.", "I see the doubles."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 9:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("La table de 5", "The 5 times table")
        sp["ligne_t"] = ("Table de 5 : 5, 10, 15… le ciel 5 aide : 8 "
                         + X + " 5 — le produit finit par 0 ou 5.",
                         "The 5 times table: 5, 10, 15… the 5 heaven "
                         "bead helps: 8 " + X + " 5 — products end in 0 "
                         "or 5.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [25, 35, 50]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(5, X, 5), (8, X, 5), (10, X, 5)])
        sp["c_items"] = [("calc", "3 " + X + " 5", mul(3, 5)),
                         ("calc", "7 " + X + " 5", mul(7, 5)),
                         ("calc", "9 " + X + " 5", mul(9, 5)),
                         ("calc", "2 " + X + " 5", mul(2, 5)),
                         ("cmp", "45/50 : + grand ?", 50),
                         ("calc", "6 " + X + " 4", mul(6, 4))]
        sp["astuce"] = "Finit par 0 ou 5."
        sp["dictee"] = [d(5), d(10), d(15), d(20)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "6 groupes de 5 billes. Combien ?",
             "6 groups of 5 marbles. How many?", "billes", mul(6, 5)),
            ("Monnaie", "9 billes à 5 FCFA chacune. Combien ?",
             "9 marbles at 5 FCFA each. How much?", "FCFA", mul(9, 5)),
            ("Deux étapes", "8 " + X + " 5, puis − 10. Combien ?",
             "8 " + X + " 5, then take 10. How many?", "perles", 30)]
        sp["aides"] = [
            "Aide · Help : 6 " + X + " 5 = 30 · thirty.",
            "Aide · Help : 9 " + X + " 5 = 45 FCFA · forty-five.",
            "Aide · Help : 8 " + X + " 5 = 40, puis 40 − 10 = 30 · step "
            "by step."]
        sp["defi"] = ("7 " + X + " 5 :", "", mul(7, 5))
        sp["hw"] = [("calc", (5, X, 5)), ("calc", (9, X, 5)),
                    ("calc", (10, X, 5)), ("calc", (4, X, 5)),
                    ("calc", (8, X, 2)), ("calc", (3, X, 5)),
                    25, 50]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("9 groupes de 5 billes. Combien ?",
                       "9 groups of 5 marbles. How many?", "billes",
                       mul(9, 5))
        sp["t1"] = "Récite tables de 4 et 5."
        sp["selfcheck"] = [
            ("Je connais la table de 5.", "I know the 5 times table."),
            ("Je vois 0 ou 5 à la fin.", "I see 0 or 5 at the end."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 10:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("La table de 6", "The 6 times table")
        sp["ligne_t"] = ("Table de 6 : 6, 12, 18… + révision 5. 9 "
                         + X + " 6 : 9 groupes de 6 — de 6 en 6.",
                         "The 6 times table: 6, 12, 18… plus 5 in "
                         "review. 9 " + X + " 6: 9 groups of 6 — in "
                         "steps of 6.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [36, 48, 60]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(6, X, 6), (9, X, 6), (10, X, 6)])
        sp["c_items"] = [("calc", "3 " + X + " 6", mul(3, 6)),
                         ("calc", "7 " + X + " 6", mul(7, 6)),
                         ("calc", "8 " + X + " 6", mul(8, 6)),
                         ("calc", "2 " + X + " 6", mul(2, 6)),
                         ("cmp", "48/60 : + petit ?", 48),
                         ("calc", "7 " + X + " 5", mul(7, 5))]
        sp["astuce"] = "De 6 en 6."
        sp["dictee"] = [d(6), d(12), d(18), d(24)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "8 groupes de 6 billes. Combien ?",
             "8 groups of 6 marbles. How many?", "billes", mul(8, 6)),
            ("Monnaie", "6 billes à 6 FCFA chacune. Combien ?",
             "6 marbles at 6 FCFA each. How much?", "FCFA", mul(6, 6)),
            ("Deux étapes", "10 " + X + " 6, puis − 10. Combien ?",
             "10 " + X + " 6, then take 10. How many?", "perles", 50)]
        sp["aides"] = [
            "Aide · Help : 8 " + X + " 6 = 48 · forty-eight.",
            "Aide · Help : 6 " + X + " 6 = 36 FCFA · thirty-six.",
            "Aide · Help : 10 " + X + " 6 = 60, puis 60 − 10 = 50 · "
            "step by step."]
        sp["defi"] = ("8 " + X + " 6 :", "", mul(8, 6))
        sp["hw"] = [("calc", (6, X, 6)), ("calc", (10, X, 6)),
                    ("calc", (4, X, 6)), ("calc", (9, X, 5)),
                    ("calc", (7, X, 6)), ("calc", (3, X, 6)),
                    36, 60]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("6 groupes de 6 billes. Combien ?",
                       "6 groups of 6 marbles. How many?", "billes",
                       mul(6, 6))
        sp["t1"] = "Récite tables de 5 et 6."
        sp["selfcheck"] = [
            ("Je connais la table de 6.", "I know the 6 times table."),
            ("Je garde les tables 2-5.", "I keep tables 2-5."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 11:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("La table de 7", "The 7 times table")
        sp["ligne_t"] = ("Table de 7 : 7, 14, 21… + révision 6. 10 "
                         + X + " 7 : 10 groupes de 7 = 70.",
                         "The 7 times table: 7, 14, 21… plus 6 in "
                         "review. 10 " + X + " 7: 10 groups of 7 = 70.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [42, 56, 70]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(7, X, 7), (9, X, 7), (10, X, 7)])
        sp["c_items"] = [("calc", "3 " + X + " 7", mul(3, 7)),
                         ("calc", "8 " + X + " 7", mul(8, 7)),
                         ("calc", "6 " + X + " 7", mul(6, 7)),
                         ("calc", "2 " + X + " 7", mul(2, 7)),
                         ("cmp", "56/70 : + grand ?", 70),
                         ("calc", "8 " + X + " 6", mul(8, 6))]
        sp["astuce"] = "De 7 en 7."
        sp["dictee"] = [d(7), d(14), d(21), d(28)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "6 groupes de 7 billes. Combien ?",
             "6 groups of 7 marbles. How many?", "billes", mul(6, 7)),
            ("Monnaie", "9 billes à 7 FCFA chacune. Combien ?",
             "9 marbles at 7 FCFA each. How much?", "FCFA", mul(9, 7)),
            ("Deux étapes", "9 " + X + " 7, puis − 10. Combien ?",
             "9 " + X + " 7, then take 10. How many?", "perles", 53)]
        sp["aides"] = [
            "Aide · Help : 6 " + X + " 7 = 42 · forty-two.",
            "Aide · Help : 9 " + X + " 7 = 63 FCFA · sixty-three.",
            "Aide · Help : 9 " + X + " 7 = 63, puis 63 − 10 = 53 · step "
            "by step."]
        sp["defi"] = ("6 " + X + " 7 :", "", mul(6, 7))
        sp["hw"] = [("calc", (7, X, 7)), ("calc", (10, X, 7)),
                    ("calc", (5, X, 7)), ("calc", (8, X, 6)),
                    ("calc", (6, X, 6)), ("calc", (2, X, 7)),
                    42, 70]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("10 groupes de 7 billes. Combien ?",
                       "10 groups of 7 marbles. How many?", "billes",
                       mul(10, 7))
        sp["t1"] = "Récite tables de 6 et 7."
        sp["selfcheck"] = [
            ("Je connais la table de 7.", "I know the 7 times table."),
            ("Je garde les tables 2-6.", "I keep tables 2-6."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(1, 12)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CE2", niv=5)


if __name__ == "__main__":
    main()
