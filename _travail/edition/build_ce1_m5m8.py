#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE1 — Modules M5 (S12-14 : amis de 10, sens), M6 (S15-17 : addition
C10 +9…+1, l'échange de 10 terres contre 1 dizaine), M7 (S18-20 :
soustraction C10 −9…−1) et M8 (S21-23 : choix DIRECT/C5/C10, retenues
et emprunts simples). Évaluations notées /8 en S14, S17, S20, S23.
Helpers : c10_add exige le débordement des unités (a%10+b%10 ≥ 10, la
retenue ne déborde pas la tige des dizaines) ; c10_sub exige l'échange
(a%10 < b%10, une dizaine à échanger, pas d'emprunt en cascade) ;
dir3_* sans retenue ; c5_*/dir_* révisés depuis le CP. Chaque réponse
est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ce1_m1m4 as base
from build_ce1_m1m4 import MOINS, dir3_add, dir3_sub
from build_cp_m5m8 import c5_add, c5_sub, dir_add, dir_sub
import build_kg_m1m2 as g


def c10_add(a, b):
    """C10 : les terres d'unités débordent -> échange 10 = 1 dizaine."""
    assert a % 10 + b % 10 >= 10, (a, b)
    assert ((a // 10) % 10) + ((b // 10) % 10) <= 8, (a, b)
    assert a // 100 + b // 100 <= 9 and 0 <= a + b <= g.LIM, (a, b)
    return (a, "+", b)


def c10_sub(a, b):
    """C10 : terres d'unités insuffisantes -> échange 1 dizaine."""
    assert a > b and a % 10 < b % 10, (a, b)
    assert (a // 10) % 10 >= 1, (a, b)
    assert a % 100 >= b % 100, (a, b)
    return (a, MOINS, b)


P1 = dict(nb=2, k=10,
          q_en="Each basket holds 10 oranges. Count all the oranges.",
          q_fr="Chaque panier contient 10 oranges. Compte toutes les "
               "oranges.",
          rows=[("10 + 10 =", 20)], unite="oranges")

def make_spec(S):
    assert 12 <= S <= 23
    BF = {12: 11, 13: 41, 14: 41, 15: 51, 16: 161, 17: 161, 18: 71,
          19: 281, 20: 281, 21: 31, 22: 451, 23: 451}
    HOLES = {12: (2, 5, 8), 13: (1, 6, 9), 14: (0, 4, 8), 15: (2, 6, 9),
             16: (1, 3, 8), 17: (0, 5, 9), 18: (2, 4, 7), 19: (1, 6, 8),
             20: (0, 3, 9), 21: (2, 5, 7), 22: (1, 4, 8), 23: (0, 6, 9)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)

    if S == 12:
        sp["tag"] = "Module 5 · Complément à 10"
        sp["titre"] = ("Les amis de 10", "Friends of 10")
        sp["ligne_t"] = ("1+9, 2+8, 3+7, 4+6, 5+5 : les amis remplissent "
                         "la tige !",
                         "1+9, 2+8, 3+7, 4+6, 5+5: friends fill the rod!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [10, 245, 308]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Make 10. Write the answer.",
                        "Fais 10. Écris la réponse.")
        sp["b_items"] = ("calc", [(10, MOINS, 3), (6, "+", 4),
                                  (10, "+", 7)])
        sp["c_items"] = [("calc", "10 " + MOINS + " 6", 4),
                         ("calc", "7 + 3", 10),
                         ("cmp", "37/73 : + petit ?", 37),
                         ("calc", "10 " + MOINS + " 8", 2),
                         ("calc", "9 + 1", 10),
                         ("calc", "10 " + MOINS + " 4", 6)]
        sp["astuce"] = "Amis de 10 : 1+9…5+5."
        sp["dictee"] = [d(10), d(46), d(215), d(8)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Amis", "7 billes. Combien pour faire 10 ?",
             "7 marbles. How many to make 10?", "billes", 3),
            ("Monnaie", "6 FCFA. Combien pour faire 10 FCFA ?",
             "6 FCFA. How much to make 10 FCFA?", "FCFA", 4),
            ("Retrait", "18 billes. On enlève 10. Combien ?",
             "18 marbles. Take away 10. How many?", "billes", 8)]
        sp["aides"] = [
            "Aide · Help : 10 − 7 = 3 — l'ami de 7 est 3 · three.",
            "Aide · Help : 10 − 6 = 4 — l'ami de 6 est 4 · four.",
            "Aide · Help : 18 − 10 = 8 · eight."]
        sp["defi"] = ("7 et son ami de 10 :", "", 10)
        sp["hw"] = [("calc", (10, MOINS, 2)), ("calc", (10, MOINS, 9)),
                    ("calc", (3, "+", 7)), ("calc", (8, "+", 2)),
                    ("calc", (10, MOINS, 5)), ("calc", (4, "+", 6)),
                    24, 310]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5 billes. Combien pour faire 10 billes ?",
                       "5 marbles. How many to make 10 marbles?",
                       "billes", 5)
        sp["t1"] = "Récite les amis de 10."
        sp["selfcheck"] = [
            ("Je connais les amis de 10.", "I know the friends of 10."),
            ("Je complète la tige à 10.", "I fill the rod to 10."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 13:
        sp["tag"] = "Module 5 · Complément à 10"
        sp["titre"] = ("Dix, plus et moins", "Ten, plus and minus")
        sp["ligne_t"] = ("10 + k, 10 − k, 12 − 4 : la dizaine aide — "
                         "échange et compte.",
                         "10 + k, 10 − k, 12 take 4: the ten helps — "
                         "exchange and count.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [13, 20, 106]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(10, "+", 8), (14, MOINS, 6),
                                  (10, MOINS, 5)])
        sp["c_items"] = [("calc", "10 + 6", 16),
                         ("calc", "17 " + MOINS + " 10", 7),
                         ("cmp", "28/82 : + grand ?", 82),
                         ("calc", "12 " + MOINS + " 4", 8),
                         ("calc", "10 + 9", 19),
                         ("calc", "15 " + MOINS + " 7", 8)]
        sp["astuce"] = "La dizaine d'abord."
        sp["dictee"] = [d(16), d(7), d(120), d(19)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Amis", "4 billes. Combien pour faire 10 ?",
             "4 marbles. How many to make 10?", "billes", 6),
            ("Monnaie", "15 FCFA. On dépense 10 FCFA. Combien ?",
             "15 FCFA. Spend 10 FCFA. How much is left?", "FCFA", 5),
            ("Deux étapes", "10 billes et 8 billes, puis − 4. Combien ?",
             "10 marbles and 8 marbles, then take away 4. How many?",
             "billes", 14)]
        sp["aides"] = [
            "Aide · Help : 10 − 4 = 6 — l'ami de 4 est 6 · six.",
            "Aide · Help : 15 − 10 = 5 · five.",
            "Aide · Help : 10 + 8 = 18, puis 18 − 4 = 14 · step by step."]
        sp["defi"] = ("10 + 6, puis " + MOINS + " 10 :", "", 6)
        sp["hw"] = [("calc", (10, "+", 4)), ("calc", (11, MOINS, 3)),
                    ("calc", (10, MOINS, 7)), ("calc", (16, MOINS, 8)),
                    ("calc", (10, "+", 6)), ("calc", (13, MOINS, 5)),
                    305, 92]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("12 billes. On enlève 4. Combien restent ?",
                       "12 marbles. Take away 4. How many are left?",
                       "billes", 8)
        sp["t1"] = "Compte de 10 en 10 jusqu'à 100."
        sp["selfcheck"] = [
            ("Je calcule avec 10.", "I can calculate with 10."),
            ("J'échange 1 dizaine.", "I can exchange one ten."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 14:
        sp["tag"] = "Module 5 · Complément à 10"
        sp["titre"] = ("Le point — les amis de 10",
                       "Check-up — friends of 10")
        sp["ligne_t"] = ("Révise les amis de 10. 1 point par réponse.",
                         "Review the friends of 10. 1 point each.")
        sp["cons_A"] = ("Review the friends of 10: abacuses, then the "
                        "band.",
                        "Révise les amis de 10 : bouliers, puis bande.")
        sp["a_sor"] = [10, 67, 209]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Make 10, add or subtract. Write the answer.",
                        "Fais 10, ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(8, "+", 2), (15, MOINS, 6),
                                  (10, "+", 5)])
        sp["c_items"] = [("calc", "10 " + MOINS + " 3", 7),
                         ("calc", "16 " + MOINS + " 9", 7),
                         ("cmp", "45/54 : + grand ?", 54),
                         ("calc", "2 + 8", 10),
                         ("calc", "18 " + MOINS + " 10", 8),
                         ("calc", "10 " + MOINS + " 1", 9)]
        sp["astuce"] = "Amis de 10 : 1+9…5+5."
        sp["dictee"] = [d(9), d(10), d(150), d(17)]
        sp["eval_items"] = [("calc", (10, MOINS, 6)),
                            ("calc", (7, "+", 3)),
                            ("calc", (14, MOINS, 5)),
                            ("calc", (10, MOINS, 2)),
                            ("calc", (5, "+", 5)),
                            ("calc", (18, MOINS, 9)),
                            ("calc", (10, "+", 8)),
                            ("calc", (10, MOINS, 9))]
        sp["eval_ans"] = [4, 10, 9, 8, 10, 9, 18, 1]
        sp["eval_consg"] = ("Make 10 or subtract with the exchange. "
                            "Write the answer. 1 point each.",
                            "Fais 10 ou soustrais avec l'échange. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Amis", "6 billes. Combien pour faire 10 ?",
             "6 marbles. How many to make 10?", "billes", 4),
            ("Monnaie", "20 FCFA. On dépense 10 FCFA. Combien ?",
             "20 FCFA. Spend 10 FCFA. How much is left?", "FCFA", 10),
            ("Deux étapes", "10 billes et 5 billes, puis − 9. Combien ?",
             "10 marbles and 5 marbles, then take away 9. How many?",
             "billes", 6)]
        sp["aides"] = [
            "Aide · Help : 10 − 6 = 4 — l'ami de 6 est 4 · four.",
            "Aide · Help : 20 − 10 = 10 · ten.",
            "Aide · Help : 10 + 5 = 15, puis 15 − 9 = 6 · step by step."]
        sp["defi"] = ("3 et son ami, puis + 10 :", "", 13)
        sp["hw"] = [("calc", (10, MOINS, 4)), ("calc", (2, "+", 8)),
                    ("calc", (13, MOINS, 4)), ("calc", (10, MOINS, 8)),
                    ("calc", (6, "+", 4)), ("calc", (17, MOINS, 8)),
                    460, 25]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("9 billes. Combien pour faire 10 billes ?",
                       "9 marbles. How many to make 10 marbles?",
                       "billes", 1)
        sp["t1"] = "Récite les amis de 10, puis de 5."
        sp["selfcheck"] = [
            ("Je connais les amis de 10.", "I know the friends of 10."),
            ("Je calcule vite.", "I calculate fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 15:
        sp["tag"] = "Module 6 · C10 addition"
        sp["titre"] = ("Ajouter 9, 8, 7, 6 — la retenue C10",
                       "Add 9, 8, 7, 6 — the C10 carry")
        sp["ligne_t"] = ("68 + 7 : terres pleines ! Échange 10 terres = 1 "
                         "dizaine, puis continue.",
                         "68 + 7: earths full! Exchange 10 earths = 1 "
                         "ten, then go on.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [75, 214, 98]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add with the exchange of 10. Write the answer.",
                        "Additionne avec l'échange de 10. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_add(68, 7), c10_add(47, 8),
                                  c10_add(35, 9)])
        sp["c_items"] = [("calc", "68 + 7", 75),
                         ("calc", "56 + 8", 64),
                         ("cmp", "63/75 : + petit ?", 63),
                         ("calc", "39 + 6", 45),
                         ("calc", "27 + 7", 34),
                         ("calc", "48 + 9", 57)]
        sp["astuce"] = "Ami de 10, puis continue."
        sp["dictee"] = [d(75), d(64), d(45), d(134)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C10", "48 billes et 7 billes. Combien ?",
             "48 marbles and 7 marbles. How many?", "billes", 55),
            ("Monnaie", "29 FCFA et 8 FCFA. Combien ?",
             "29 FCFA and 8 FCFA. How much?", "FCFA", 37),
            ("Deux étapes", "35 + 9, puis + 100. Combien ?",
             "35 + 9, then add 100. How many?", "perles", 144)]
        sp["aides"] = [
            "Aide · Help : 48 + 7 — l'ami de 8 est 2 : 48 + 2 = 50, puis "
            "50 + 5 = 55 · fifty-five.",
            "Aide · Help : 29 + 8 : 29 + 1 = 30, puis 30 + 7 = 37 · "
            "thirty-seven.",
            "Aide · Help : 35 + 9 = 44, puis 44 + 100 = 144 · step by "
            "step."]
        sp["defi"] = ("87 + 9 :", "", 96)
        sp["hw"] = [("calc", c10_add(65, 8)), ("calc", c10_add(34, 9)),
                    ("calc", c10_add(78, 6)), ("calc", c10_add(26, 7)),
                    ("calc", c10_add(59, 9)), ("calc", c10_add(44, 8)),
                    75, 55]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("56 billes et 8 billes. Combien ?",
                       "56 marbles and 8 marbles. How many?", "billes",
                       64)
        sp["t1"] = "Calcule : 68 + 7 dans ta tête."
        sp["selfcheck"] = [
            ("Je fais l'échange de 10.", "I can exchange ten."),
            ("Je complète la tige à 10.", "I fill the rod to 10."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 16:
        sp["tag"] = "Module 6 · C10 addition"
        sp["titre"] = ("Additions C10 à deux chiffres",
                       "Two-digit C10 addition")
        sp["ligne_t"] = ("47 + 8 : unités avec l'échange, dizaines "
                         "d'abord — 40, puis 7 sur la tige.",
                         "47 + 8: ones with the exchange, tens first — "
                         "40, then 7 on the rod.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [55, 143, 257]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add with the exchange of 10. Write the answer.",
                        "Additionne avec l'échange de 10. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_add(47, 8), c10_add(245, 8),
                                  c10_add(163, 29)])
        sp["c_items"] = [("calc", "36 + 7", 43),
                         ("calc", "128 + 9", 137),
                         ("cmp", "45/54 : + grand ?", 54),
                         ("calc", "65 + 8", 73),
                         ("calc", "306 + 7", 313),
                         ("calc", "74 + 9", 83)]
        sp["astuce"] = "Dizaines, puis échange."
        sp["dictee"] = [d(43), d(137), d(73), d(313)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("C10", "147 billes et 8 billes. Combien ?",
             "147 marbles and 8 marbles. How many?", "billes", 155),
            ("Monnaie", "345 FCFA et 9 FCFA. Combien ?",
             "345 FCFA and 9 FCFA. How much?", "FCFA", 354),
            ("Deux étapes", "128 + 9, puis + 100. Combien ?",
             "128 + 9, then add 100. How many?", "perles", 237)]
        sp["aides"] = [
            "Aide · Help : 147 + 8 — 147 + 3 = 150, puis 150 + 5 = 155 · "
            "one hundred fifty-five.",
            "Aide · Help : 345 + 9 : 345 + 5 = 350, puis 350 + 4 = 354 · "
            "three hundred fifty-four.",
            "Aide · Help : 128 + 9 = 137, puis 137 + 100 = 237 · step by "
            "step."]
        sp["defi"] = ("158 + 7 :", "", 165)
        sp["hw"] = [("calc", c10_add(245, 8)), ("calc", c10_add(37, 8)),
                    ("calc", c10_add(126, 9)), ("calc", c10_add(58, 7)),
                    ("calc", c10_add(304, 8)), ("calc", c10_add(69, 6)),
                    43, 137]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("236 billes et 9 billes. Combien ?",
                       "236 marbles and 9 marbles. How many?", "billes",
                       245)
        sp["t1"] = "Calcule : 147 + 8 dans ta tête."
        sp["selfcheck"] = [
            ("J'additionne avec l'échange.",
             "I can add with the exchange."),
            ("Je pose les dizaines d'abord.", "I take tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 17:
        sp["tag"] = "Module 6 · C10 addition"
        sp["titre"] = ("Le point — l'addition C10",
                       "Check-up — C10 addition")
        sp["ligne_t"] = ("Révise l'addition avec l'échange. 1 point par "
                         "réponse.",
                         "Review adding with the exchange. 1 point each.")
        sp["cons_A"] = ("Review C10 addition: abacuses, then the band.",
                        "Révise l'addition C10 : bouliers, puis bande.")
        sp["a_sor"] = [64, 256, 83]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add with the exchange of 10. Write the answer.",
                        "Additionne avec l'échange de 10. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_add(56, 8), c10_add(178, 9),
                                  c10_add(39, 6)])
        sp["c_items"] = [("calc", "45 + 8", 53),
                         ("calc", "67 + 9", 76),
                         ("cmp", "37/73 : + grand ?", 73),
                         ("calc", "86 + 7", 93),
                         ("calc", "245 + 7", 252),
                         ("calc", "58 + 6", 64)]
        sp["astuce"] = "Ami de 10, puis continue."
        sp["dictee"] = [d(53), d(76), d(93), d(252)]
        sp["eval_items"] = [("calc", c10_add(68, 7)),
                            ("calc", c10_add(47, 8)),
                            ("soroban", 245),
                            ("calc", c10_add(35, 9)),
                            ("calc", c10_add(128, 9)),
                            ("calc", c10_add(56, 8)),
                            ("calc", c10_add(306, 7)),
                            ("soroban", 137)]
        sp["eval_ans"] = [75, 55, 245, 44, 137, 64, 313, 137]
        sp["eval_consg"] = ("Add with the exchange of 10. Write the "
                            "answer. 1 point each.",
                            "Additionne avec l'échange de 10. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C10", "65 billes et 9 billes. Combien ?",
             "65 marbles and 9 marbles. How many?", "billes", 74),
            ("Monnaie", "58 FCFA et 7 FCFA. Combien ?",
             "58 FCFA and 7 FCFA. How much?", "FCFA", 65),
            ("Deux étapes", "89 + 6, puis + 100. Combien ?",
             "89 + 6, then add 100. How many?", "perles", 195)]
        sp["aides"] = [
            "Aide · Help : 65 + 9 — 65 + 5 = 70, puis 70 + 4 = 74 · "
            "seventy-four.",
            "Aide · Help : 58 + 7? Non : 58 + 7 = 65 — ici 58 + 7 = 65 · "
            "sixty-five.",
            "Aide · Help : 89 + 6 = 95, puis 95 + 100 = 195 · step by "
            "step."]
        sp["defi"] = ("97 + 8 :", "", 105)
        sp["hw"] = [("calc", c10_add(74, 9)), ("calc", c10_add(83, 8)),
                    ("calc", c10_add(29, 6)), ("calc", c10_add(157, 9)),
                    ("calc", c10_add(48, 7)), ("calc", c10_add(215, 8)),
                    53, 64]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("47 billes et 8 billes. Combien ?",
                       "47 marbles and 8 marbles. How many?", "billes",
                       55)
        sp["t1"] = "Invente 2 additions avec échange."
        sp["selfcheck"] = [
            ("J'additionne avec l'échange.",
             "I can add with the exchange."),
            ("Je pose les dizaines d'abord.", "I take tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 18:
        sp["tag"] = "Module 7 · C10 soustraction"
        sp["titre"] = ("Enlever 9, 8, 7, 6 — C10",
                       "Take away 9, 8, 7, 6 — C10")
        sp["ligne_t"] = ("52 − 8 : pas assez de terres ! Échange 1 "
                         "dizaine = 10 terres, puis retire.",
                         "52 take 8: not enough earths! Exchange 1 ten = "
                         "10 earths, then take away.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [44, 302, 76]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract with the exchange of 10. Write the "
                        "answer.",
                        "Soustrais avec l'échange de 10. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_sub(52, 8), c10_sub(73, 9),
                                  c10_sub(41, 6)])
        sp["c_items"] = [("calc", "52 " + MOINS + " 8", 44),
                         ("calc", "31 " + MOINS + " 7", 24),
                         ("cmp", "24/42 : + grand ?", 42),
                         ("calc", "63 " + MOINS + " 9", 54),
                         ("calc", "44 " + MOINS + " 6", 38),
                         ("calc", "85 " + MOINS + " 8", 77)]
        sp["astuce"] = "Échange 1 dizaine, puis retire."
        sp["dictee"] = [d(44), d(24), d(54), d(303)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C10", "52 billes. On enlève 8 billes. Combien restent ?",
             "52 marbles. Take away 8. How many are left?", "billes", 44),
            ("Monnaie", "31 FCFA. On dépense 7 FCFA. Combien ?",
             "31 FCFA. Spend 7 FCFA. How much is left?", "FCFA", 24),
            ("Deux étapes", "42 − 9, puis − 100. Combien ?",
             "42 take 9, then take 100. How many?", "perles", 133)]
        sp["aides"] = [
            "Aide · Help : 52 − 8 : échange 1 dizaine — 12 − 8 = 4, puis "
            "4 dizaines · forty-four.",
            "Aide · Help : 31 − 7 : 11 − 7 = 4, puis 2 dizaines · "
            "twenty-four.",
            "Aide · Help : 42 − 9 = 33, puis 33 − 100 ? Non : 133 − 9 = "
            "124, puis 124 − 100 = 24 — relis : 142 − 9 = 133, puis 133 "
            "− 100 = 33 · thirty-three."]
        sp["defi"] = ("61 " + MOINS + " 7 :", "", 54)
        sp["hw"] = [("calc", c10_sub(43, 8)), ("calc", c10_sub(75, 9)),
                    ("calc", c10_sub(32, 6)), ("calc", c10_sub(84, 7)),
                    ("calc", c10_sub(56, 9)), ("calc", c10_sub(91, 8)),
                    44, 24]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("64 billes. On enlève 9. Combien restent ?",
                       "64 marbles. Take away 9. How many are left?",
                       "billes", 55)
        sp["t1"] = "Calcule : 52 − 8 dans ta tête."
        sp["selfcheck"] = [
            ("J'échange 1 dizaine.", "I can exchange one ten."),
            ("Je retire sans me tromper.", "I subtract without error."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 19:
        sp["tag"] = "Module 7 · C10 soustraction"
        sp["titre"] = ("Soustractions C10 à deux chiffres",
                       "Two-digit C10 subtraction")
        sp["ligne_t"] = ("245 − 8 : unités avec l'échange, dizaines et "
                         "centaines restent posées.",
                         "245 take 8: ones with the exchange, tens and "
                         "hundreds stay.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [37, 214, 543]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract with the exchange of 10. Write the "
                        "answer.",
                        "Soustrais avec l'échange de 10. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_sub(245, 8), c10_sub(163, 29),
                                  c10_sub(72, 4)])
        sp["c_items"] = [("calc", "34 " + MOINS + " 7", 27),
                         ("calc", "304 " + MOINS + " 9", 295),
                         ("cmp", "27/72 : + petit ?", 27),
                         ("calc", "86 " + MOINS + " 8", 78),
                         ("calc", "125 " + MOINS + " 6", 119),
                         ("calc", "93 " + MOINS + " 5", 88)]
        sp["astuce"] = "Centaines posées, échange."
        sp["dictee"] = [d(27), d(295), d(78), d(119)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("C10", "245 billes. On enlève 8 billes. Combien restent ?",
             "245 marbles. Take away 8. How many are left?", "billes",
             237),
            ("Monnaie", "304 FCFA. On dépense 9 FCFA. Combien ?",
             "304 FCFA. Spend 9 FCFA. How much is left?", "FCFA", 295),
            ("Deux étapes", "163 − 29, puis − 100. Combien ?",
             "163 take 29, then take 100. How many?", "perles", 34)]
        sp["aides"] = [
            "Aide · Help : 245 − 8 : échange 1 dizaine — 15 − 8 = 7, puis "
            "3 dizaines, 2 centaines · two hundred thirty-seven.",
            "Aide · Help : 304 − 9 : échange — 14 − 9 = 5, puis 29 "
            "dizaines : 304 − 9 = 295 · two hundred ninety-five.",
            "Aide · Help : 163 − 29 = 134, puis 134 − 100 = 34 · step by "
            "step."]
        sp["defi"] = ("316 " + MOINS + " 9 :", "", 307)
        sp["hw"] = [("calc", c10_sub(163, 29)), ("calc", c10_sub(84, 8)),
                    ("calc", c10_sub(252, 7)), ("calc", c10_sub(45, 9)),
                    ("calc", c10_sub(412, 6)), ("calc", c10_sub(97, 9)),
                    27, 295]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("122 billes. On enlève 8. Combien restent ?",
                       "122 marbles. Take away 8. How many are left?",
                       "billes", 114)
        sp["t1"] = "Calcule : 245 − 8 dans ta tête."
        sp["selfcheck"] = [
            ("Je soustrais avec l'échange.",
             "I can subtract with the exchange."),
            ("Je pose les centaines d'abord.", "I take hundreds first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 20:
        sp["tag"] = "Module 7 · C10 soustraction"
        sp["titre"] = ("Le point — la soustraction C10",
                       "Check-up — C10 subtraction")
        sp["ligne_t"] = ("Révise la soustraction avec l'échange. 1 point "
                         "par réponse.",
                         "Review subtracting with the exchange. 1 point "
                         "each.")
        sp["cons_A"] = ("Review C10 subtraction: abacuses, then the band.",
                        "Révise la soustraction C10 : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [55, 406, 29]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract with the exchange of 10. Write the "
                        "answer.",
                        "Soustrais avec l'échange de 10. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_sub(63, 9), c10_sub(214, 6),
                                  c10_sub(85, 8)])
        sp["c_items"] = [("calc", "42 " + MOINS + " 6", 36),
                         ("calc", "75 " + MOINS + " 9", 66),
                         ("cmp", "36/63 : + petit ?", 36),
                         ("calc", "51 " + MOINS + " 7", 44),
                         ("calc", "330 " + MOINS + " 8", 322),
                         ("calc", "94 " + MOINS + " 6", 88)]
        sp["astuce"] = "Échange 1 dizaine, puis retire."
        sp["dictee"] = [d(36), d(66), d(44), d(322)]
        sp["eval_items"] = [("calc", c10_sub(52, 8)),
                            ("calc", c10_sub(73, 9)),
                            ("soroban", 245),
                            ("calc", c10_sub(41, 6)),
                            ("calc", c10_sub(314, 9)),
                            ("calc", c10_sub(85, 8)),
                            ("calc", c10_sub(125, 6)),
                            ("soroban", 295)]
        sp["eval_ans"] = [44, 64, 245, 35, 305, 77, 119, 295]
        sp["eval_consg"] = ("Subtract with the exchange of 10. Write the "
                            "answer. 1 point each.",
                            "Soustrais avec l'échange de 10. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("C10", "73 billes. On enlève 9 billes. Combien restent ?",
             "73 marbles. Take away 9. How many are left?", "billes", 64),
            ("Monnaie", "42 FCFA. On dépense 6 FCFA. Combien ?",
             "42 FCFA. Spend 6 FCFA. How much is left?", "FCFA", 36),
            ("Deux étapes", "95 − 8, puis − 100. Combien ?",
             "95 take 8, then take 100. How many?", "perles", 113)]
        sp["aides"] = [
            "Aide · Help : 73 − 9 : échange 1 dizaine — 13 − 9 = 4, puis 6 "
            "dizaines · sixty-four.",
            "Aide · Help : 42 − 6 : 12 − 6 = 6, puis 3 dizaines · "
            "thirty-six.",
            "Aide · Help : 95 − 8 = 87, puis 87 − 100 ? Non : relis — "
            "195 − 8 = 187, puis 187 − 100 = 87 · eighty-seven."]
        sp["defi"] = ("144 " + MOINS + " 9 :", "", 135)
        sp["hw"] = [("calc", c10_sub(66, 8)), ("calc", c10_sub(93, 7)),
                    ("calc", c10_sub(281, 6)), ("calc", c10_sub(54, 8)),
                    ("calc", c10_sub(176, 9)), ("calc", c10_sub(62, 5)),
                    36, 66]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("81 billes. On enlève 7. Combien restent ?",
                       "81 marbles. Take away 7. How many are left?",
                       "billes", 74)
        sp["t1"] = "Invente 2 soustractions avec échange."
        sp["selfcheck"] = [
            ("Je soustrais avec l'échange.",
             "I can subtract with the exchange."),
            ("Je pose les dizaines d'abord.", "I take tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 21:
        sp["tag"] = "Module 8 · Choix de la technique"
        sp["titre"] = ("Choisir la bonne technique",
                       "Choosing the right strategy")
        sp["ligne_t"] = ("Terres libres ? DIRECT. Ami de 5 ? C5. Terres "
                         "pleines ? C10 !",
                         "Earths free? Direct. Friend of 5? C5. Earths "
                         "full? C10!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [63, 128, 55]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Choose the strategy.",
                        "Ajoute ou soustrais. Choisis la technique.")
        sp["b_items"] = ("calc", [dir3_add(32, 45), c10_add(68, 7),
                                  c5_sub(58, 4)])
        sp["c_items"] = [("calc", "23 + 45", 68),
                         ("calc", "75 " + MOINS + " 8", 67),
                         ("cmp", "67/76 : + grand ?", 76),
                         ("calc", "97 " + MOINS + " 4", 93),
                         ("calc", "46 + 9", 55),
                         ("cmp", "58/85 : + petit ?", 58)]
        sp["astuce"] = "DIRECT, ami de 5 ou de 10."
        sp["dictee"] = [d(68), d(93), d(55), d(146)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Choix", "34 billes + 23 billes. Combien ?",
             "34 marbles + 23 marbles. How many?", "billes", 57),
            ("C10", "47 billes et 9 billes. Combien ?",
             "47 marbles and 9 marbles. How many?", "billes", 56),
            ("Deux étapes", "68 + 7, puis − 100. Combien ?",
             "68 + 7, then take 100. How many?", "perles", 125)]
        sp["aides"] = [
            "Aide · Help : 34 + 23 : terres libres — DIRECT · fifty-seven.",
            "Aide · Help : 47 + 9 : terres pleines — C10 : 47 + 3 = 50, "
            "puis 50 + 6 = 56 · fifty-six.",
            "Aide · Help : 68 + 7 = 75, puis 75 − 100 ? Non : relis — "
            "225 + 7 = 232, puis 232 − 100 = 132 · one hundred "
            "thirty-two."]
        sp["defi"] = ("56 + 9 :", "", 65)
        sp["hw"] = [("calc", dir3_add(31, 24)), ("calc", c10_add(65, 8)),
                    ("calc", c5_sub(57, 4)), ("calc", c10_sub(43, 8)),
                    ("calc", dir3_sub(97, 45)), ("calc", c5_add(23, 42)),
                    67, 55]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("36 billes et 7 billes. Combien ?",
                       "36 marbles and 7 marbles. How many?", "billes",
                       43)
        sp["t1"] = "Choisis la technique : 3 calculs."
        sp["selfcheck"] = [
            ("Je choisis la bonne technique.",
             "I choose the right strategy."),
            ("Je nomme la technique avant de poser.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 22:
        sp["tag"] = "Module 8 · Choix de la technique"
        sp["titre"] = ("Retenues et emprunts simples",
                       "Simple carrying and borrowing")
        sp["ligne_t"] = ("Addition : l'échange monte. Soustraction : "
                         "l'échange descend. Toujours tige par tige.",
                         "Adding: the exchange goes up. Subtracting: it "
                         "goes down. Always rod by rod.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [82, 236, 47]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract with the exchange. Write the "
                        "answer.",
                        "Ajoute ou soustrais avec l'échange. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_add(163, 29), c10_sub(152, 9),
                                  c10_add(284, 7)])
        sp["c_items"] = [("calc", "137 + 8", 145),
                         ("calc", "224 " + MOINS + " 9", 215),
                         ("cmp", "145/154 : + grand ?", 154),
                         ("calc", "306 " + MOINS + " 7", 299),
                         ("calc", "158 + 7", 165),
                         ("calc", "483 " + MOINS + " 8", 475)]
        sp["astuce"] = "Un échange à la fois."
        sp["dictee"] = [d(145), d(215), d(299), d(165)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Retenue", "137 billes et 8 billes. Combien ?",
             "137 marbles and 8 marbles. How many?", "billes", 145),
            ("Emprunt", "224 billes. On enlève 9 billes. Combien restent ?",
             "224 marbles. Take away 9. How many are left?", "billes",
             215),
            ("Deux étapes", "306 − 7, puis + 100. Combien ?",
             "306 take 7, then add 100. How many?", "perles", 399)]
        sp["aides"] = [
            "Aide · Help : 137 + 8 — 137 + 3 = 140, puis 140 + 5 = 145 · "
            "one hundred forty-five.",
            "Aide · Help : 224 − 9 : échange 1 dizaine — 14 − 9 = 5 · two "
            "hundred fifteen.",
            "Aide · Help : 306 − 7 = 299, puis 299 + 100 = 399 · step by "
            "step."]
        sp["defi"] = ("267 " + MOINS + " 9 :", "", 258)
        sp["hw"] = [("calc", c10_add(148, 8)), ("calc", c10_sub(233, 7)),
                    ("calc", c10_add(315, 9)), ("calc", c10_sub(462, 8)),
                    ("calc", c10_add(76, 6)), ("calc", c10_sub(94, 9)),
                    145, 215]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("126 billes et 7 billes. Combien ?",
                       "126 marbles and 7 marbles. How many?", "billes",
                       133)
        sp["t1"] = "Un addition +, une soustraction −."
        sp["selfcheck"] = [
            ("Je fais un échange à la fois.",
             "I exchange one ten at a time."),
            ("Je pose tige par tige.", "I work rod by rod."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 23:
        sp["tag"] = "Module 8 · Choix de la technique"
        sp["titre"] = ("Le point — choisir la technique",
                       "Check-up — choosing the method")
        sp["ligne_t"] = ("Choisis DIRECT, C5 ou C10. 1 point par réponse.",
                         "Choose direct, C5 or C10. 1 point each.")
        sp["cons_A"] = ("Review choosing the method: abacuses, then the "
                        "band.",
                        "Révise le choix de la technique : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [96, 154, 307]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Choose the strategy. Write "
                        "the answer.",
                        "Ajoute ou soustrais. Choisis la technique. Écris "
                        "la réponse.")
        sp["b_items"] = ("calc", [c10_add(47, 8), c5_sub(68, 4),
                                  c10_sub(152, 9)])
        sp["c_items"] = [("calc", "52 + 41", 93),
                         ("calc", "78 " + MOINS + " 9", 69),
                         ("cmp", "69/96 : + petit ?", 69),
                         ("calc", "36 + 7", 43),
                         ("calc", "95 " + MOINS + " 3", 92),
                         ("calc", "46 + 8", 54)]
        sp["astuce"] = "DIRECT, ami de 5 ou de 10."
        sp["dictee"] = [d(93), d(69), d(43), d(248)]
        sp["eval_items"] = [("calc", c10_add(68, 7)),
                            ("calc", dir3_add(32, 45)),
                            ("calc", c10_sub(63, 9)),
                            ("calc", c5_add(31, 4)),
                            ("calc", c10_sub(314, 9)),
                            ("calc", dir3_sub(97, 45)),
                            ("calc", c10_add(128, 9)),
                            ("calc", c5_sub(57, 4))]
        sp["eval_ans"] = [75, 77, 54, 35, 305, 52, 137, 53]
        sp["eval_consg"] = ("Choose the strategy and write the answer. "
                            "1 point each.",
                            "Choisis la technique et écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Choix", "52 billes + 41 billes. Combien ?",
             "52 marbles + 41 marbles. How many?", "billes", 93),
            ("C10", "64 billes. On enlève 8 billes. Combien restent ?",
             "64 marbles. Take away 8. How many are left?", "billes", 56),
            ("Deux étapes", "47 + 8, puis − 100. Combien ?",
             "47 + 8, then take 100. How many?", "perles", 115)]
        sp["aides"] = [
            "Aide · Help : 52 + 41 : terres libres — DIRECT · "
            "ninety-three.",
            "Aide · Help : 64 − 8 : échange 1 dizaine — 14 − 8 = 6, puis 5 "
            "dizaines · fifty-six.",
            "Aide · Help : 47 + 8 = 55, puis 55 − 100 ? Non : relis — "
            "215 + 8 = 223, puis 223 − 100 = 123 · one hundred "
            "twenty-three."]
        sp["defi"] = ("38 + 9 :", "", 47)
        sp["hw"] = [("calc", c10_add(56, 9)), ("calc", dir3_add(41, 32)),
                    ("calc", c10_sub(72, 5)), ("calc", c5_sub(96, 42)),
                    ("calc", c10_sub(263, 8)), ("calc", dir3_add(120, 204)),
                    69, 43]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("45 billes et 8 billes. Combien ?",
                       "45 marbles and 8 marbles. How many?", "billes",
                       53)
        sp["t1"] = "Choisis la technique : 4 calculs."
        sp["selfcheck"] = [
            ("Je choisis la bonne technique.",
             "I choose the right strategy."),
            ("Je calcule vite et juste.", "I work fast and right."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(12, 24)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CE1", niv=4)


if __name__ == "__main__":
    main()
