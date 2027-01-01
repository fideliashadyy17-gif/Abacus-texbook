#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Modules M5 (S12-14 : × posée 3 chiffres × 1 chiffre, zéros S13),
M6 (S15-17 : ÷ posée 2 chiffres ÷ 1 puis 3 chiffres ÷ 1, exacte),
M7 (S18-20 : + et − sur les grands nombres, retenues/emprunts) et
M8 (S21-23 : j'écoute — dictée de grands nombres et d'opérations).
Évaluations notées /8 en S14, S17, S20, S23. Chaque réponse est
CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS, dir3_sub
from build_ce1_m5m8 import c10_add, c10_sub
from build_ce2_m1m4 import mul as mul21, mul as _mul
from build_ce2_m5m8 import divq
import build_kg_m1m2 as g

g.TIGES = 4          # soroban 4 tiges : 0-9999
g.LIM = 9999
g.C10 = True
g.MUL3 = True        # × posée 3 chiffres × 1 chiffre


def mul3(a, k):
    """× posée 3 chiffres × 1 chiffre (≤ 9999)."""
    assert 100 <= a <= 999 and 2 <= k <= 9 and a * k <= 9999, (a, k)
    return a * k


def make_spec(S):
    assert 12 <= S <= 23
    BF = {12: 811, 13: 911, 14: 1011, 15: 1111, 16: 1211, 17: 1311,
          18: 1411, 19: 1511, 20: 1611, 21: 1711, 22: 1811, 23: 1911}
    HOLES = {12: (1, 5, 9), 13: (0, 4, 8), 14: (2, 6, 9), 15: (1, 3, 7),
             16: (0, 5, 8), 17: (2, 4, 7), 18: (1, 5, 9), 19: (0, 4, 8),
             20: (2, 6, 9), 21: (1, 3, 7), 22: (0, 5, 8), 23: (2, 4, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    X = "\u00d7"
    DIV = "\u00f7"

    if S == 12:
        sp["tag"] = "Module 5 · ×3×1"
        sp["titre"] = ("× posée : 3 chiffres × 1 chiffre",
                       "Written ×: 3 digits × 1 digit")
        sp["ligne_t"] = ("123 " + X + " 4 : 3 " + X + " 4 = 12, je pose "
                         "2, je retiens 1 ; puis 492.",
                         "123 " + X + " 4: 3 " + X + " 4 = 12, write 2, "
                         "carry 1; then 492.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [492, 820, 963]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [3050, 4920, 707])
        sp["c_items"] = [("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("calc", "214 " + X + " 3", mul3(214, 3)),
                         ("calc", "112 " + X + " 8", mul3(112, 8)),
                         ("calc", "245 " + X + " 2", mul3(245, 2)),
                         ("cmp", "492/429 : + grand ?", 492),
                         ("calc", "3200 + 940",
                          g.calc_val(3200, "+", 940))]
        sp["astuce"] = "Unités d'abord !"
        sp["dictee"] = [d(492), d(820), d(3050), d(4920)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Paquets", "123 paquets de 4 billes. Combien ?",
             "123 packs of 4 marbles. How many?", "billes",
             mul3(123, 4)),
            ("Paquets", "214 paniers de 3 mangues. Combien ?",
             "214 baskets of 3 mangoes. How many?", "mangues",
             mul3(214, 3)),
            ("Deux étapes", "112 " + X + " 8, puis " + MOINS + " 100. "
             "Combien ?",
             "112 " + X + " 8, then take 100. How many?", "perles",
             mul3(112, 8) - 100)]
        sp["aides"] = [
            "Aide · Help : 123 " + X + " 4 — 3 " + X + " 4 = 12, pose 2, "
            "retiens 1 : 492 · four hundred ninety-two.",
            "Aide · Help : 214 " + X + " 3 — 4 " + X + " 3 = 12, pose 2, "
            "retiens 1 : 642 · six hundred forty-two.",
            "Aide · Help : 112 " + X + " 8 = 896, puis 896 " + MOINS +
            " 100 = 796 · step by step."]
        sp["defi"] = ("999 " + X + " 9 :", "", mul3(999, 9))
        sp["hw"] = [("calc", mul3(132, 3) and (132, X, 3)),
                    ("calc", (213, X, 4)),
                    ("calc", (3450, "+", 1850)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (151, X, 6)),
                    ("calc", (4000, MOINS, 1999)),
                    492, 820]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("123 paquets de 4 billes. Combien ?",
                       "123 packs of 4 marbles. How many?", "billes",
                       mul3(123, 4))
        sp["t1"] = "Pose et calcule 3 " + X + " 3 chiffres."
        sp["selfcheck"] = [
            ("Je pose une " + X + " 3 chiffres.",
             "I write a 3-digit " + X + "."),
            ("Je pose 2, je retiens 1.", "I write 2, I carry 1."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 13:
        sp["tag"] = "Module 5 · ×3×1"
        sp["titre"] = ("× posée — le zéro garde la place",
                       "Written × — zero keeps the spot")
        sp["ligne_t"] = ("205 " + X + " 4 = 820 : 5 " + X + " 4 = 20, "
                         "je pose 0, je retiens 2 ; 0 " + X + " 4 = 0.",
                         "205 " + X + " 4 = 820: 5 " + X + " 4 = 20, "
                         "write 0, carry 2; 0 " + X + " 4 = 0.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [820, 3080, 680]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [820, 3080, 500])
        sp["c_items"] = [("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("calc", "340 " + X + " 2", mul3(340, 2)),
                         ("calc", "507 " + X + " 3", mul3(507, 3)),
                         ("calc", "630 " + X + " 5", mul3(630, 5)),
                         ("cmp", "820/280 : + grand ?", 820),
                         ("calc", "3080 " + MOINS + " 80",
                          g.calc_val(3080, MOINS, 80))]
        sp["astuce"] = "Le zéro garde la place."
        sp["dictee"] = [d(820), d(3080), d(500), d(9990)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Zéros", "205 paniers de 4 mangues. Combien ?",
             "205 baskets of 4 mangoes. How many?", "mangues",
             mul3(205, 4)),
            ("Zéros", "340 classes de 2 drapeaux. Combien ?",
             "340 classes with 2 flags. How many?", "drapeaux",
             mul3(340, 2)),
            ("Deux étapes", "507 " + X + " 3, puis + 1000. Combien ?",
             "507 " + X + " 3, then add 1000. How many?", "perles",
             mul3(507, 3) + 1000)]
        sp["aides"] = [
            "Aide · Help : 205 " + X + " 4 — le zéro garde la place : "
            "820 · eight hundred twenty.",
            "Aide · Help : 340 " + X + " 2 — 34 " + X + " 2 = 68, donc "
            "680 · six hundred eighty.",
            "Aide · Help : 507 " + X + " 3 = 1521, puis 1521 + 1000 = "
            "2521 · step by step."]
        sp["defi"] = ("900 " + X + " 9 :", "", mul3(900, 9))
        sp["hw"] = [("calc", (306, X, 3)),
                    ("calc", (450, X, 4)),
                    ("calc", (4623, "+", 1276)),
                    ("calc", (7000, MOINS, 3500)),
                    ("calc", (209, X, 7)),
                    ("calc", (9990, MOINS, 90)),
                    820, 3080]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("205 paniers de 4 mangues. Combien ?",
                       "205 baskets of 4 mangoes. How many?", "mangues",
                       mul3(205, 4))
        sp["t1"] = "Calcule 5 " + X + " avec des zéros."
        sp["selfcheck"] = [
            ("Je garde le zéro à sa place.", "I keep zero in place."),
            ("Je pose 2, je retiens 1.", "I write 2, I carry 1."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 14:
        sp["tag"] = "Module 5 · ×3×1"
        sp["titre"] = ("Le point — ×3×1",
                       "Check-up — 3 digits × 1 digit")
        sp["ligne_t"] = ("Révise la " + X + " posée 3 chiffres " + X +
                         " 1 chiffre, zéros compris. 1 point par "
                         "réponse.",
                         "Review written 3 digits " + X + " 1 digit, "
                         "zeros included. 1 point each.")
        sp["cons_A"] = ("Review written " + X + ": abacuses, then the "
                        "band.",
                        "Révise la " + X + " posée : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [1521, 680, 3150]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 820, 5070])
        sp["c_items"] = [("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("calc", "340 " + X + " 2", mul3(340, 2)),
                         ("calc", "112 " + X + " 8", mul3(112, 8)),
                         ("cmp", "315/351 : + petit ?", 315),
                         ("calc", "5000 " + MOINS + " 1521",
                          g.calc_val(5000, MOINS, 1521))]
        sp["astuce"] = "Unités d'abord !"
        sp["dictee"] = [d(1521), d(5070), d(3150), d(700)]
        sp["eval_items"] = [("calc", (123, X, 4)),
                            ("calc", (205, X, 4)),
                            ("soroban", 3050),
                            ("pv", (4, 0, 7, 0)),
                            ("calc", (340, X, 2)),
                            ("calc", (112, X, 8)),
                            ("calc", (507, X, 3)),
                            ("soroban", 2435)]
        sp["eval_ans"] = [mul3(123, 4), mul3(205, 4), 3050, 4070,
                          mul3(340, 2), mul3(112, 8), mul3(507, 3), 2435]
        sp["eval_consg"] = ("Multiply, read or decompose. Write the "
                            "answer. 1 point each.",
                            "Multiplie, lis ou décompose. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Paquets", "156 paquets de 5 billes. Combien ?",
             "156 packs of 5 marbles. How many?", "billes",
             mul3(156, 5)),
            ("Zéros", "408 tables de 3 chaises. Combien ?",
             "408 tables with 3 chairs. How many?", "chaises",
             mul3(408, 3)),
            ("Deux étapes", "245 " + X + " 2, puis " + MOINS + " 90. "
             "Combien ?",
             "245 " + X + " 2, then take 90. How many?", "perles",
             mul3(245, 2) - 90)]
        sp["aides"] = [
            "Aide · Help : 156 " + X + " 5 — 6 " + X + " 5 = 30, pose "
            "0, retiens 3 : 780 · seven hundred eighty.",
            "Aide · Help : 408 " + X + " 3 — le zéro garde la place : "
            "1224 · one thousand two hundred twenty-four.",
            "Aide · Help : 245 " + X + " 2 = 490, puis 490 " + MOINS +
            " 90 = 400 · step by step."]
        sp["defi"] = ("Le plus petit ×3×1 avec 999 :", "", 1998)
        sp["hw"] = [("calc", (156, X, 5)),
                    ("calc", (403, X, 6)),
                    ("calc", (6070, "+", 830)),
                    ("calc", (8900, MOINS, 3150)),
                    ("calc", (720, X, 9)),
                    ("calc", (6000, MOINS, 4999)),
                    1521, 5070]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("450 classes de 2 drapeaux. Combien ?",
                       "450 classes with 2 flags. How many?", "drapeaux",
                       mul3(450, 2))
        sp["t1"] = "Récite ta technique de " + X + " posée."
        sp["selfcheck"] = [
            ("Je pose une " + X + " 3 chiffres.",
             "I write a 3-digit " + X + "."),
            ("Je garde les zéros.", "I keep the zeros."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 15:
        sp["tag"] = "Module 6 · ÷ posée (÷2×1)"
        sp["titre"] = ("÷ posée : 2 chiffres ÷ 1 chiffre",
                       "Written ÷: 2 digits ÷ 1 digit")
        sp["ligne_t"] = ("84 " + DIV + " 7 = 12 : 7 " + X + " 12 = 84 — "
                         "je teste les tables.",
                         "84 " + DIV + " 7 = 12: 7 " + X + " 12 = 84 — "
                         "I test the facts.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [12, 13, 18]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Divide. Write the answer.",
                        "Divise. Écris la réponse.")
        sp["b_items"] = ("calc", [(84, DIV, 7), (96, DIV, 8),
                                  (51, DIV, 3)])
        sp["c_items"] = [("calc", "65 " + DIV + " 5", divq(65, 5)),
                         ("calc", "90 " + DIV + " 6", divq(90, 6)),
                         ("calc", "72 " + DIV + " 4", divq(72, 4)),
                         ("calc", "78 " + DIV + " 6", divq(78, 6)),
                         ("cmp", "12/13 : + grand ?", 13),
                         ("calc", "12 " + X + " 7", 84)]
        sp["astuce"] = "Je pense " + X + "."
        sp["dictee"] = [d(12), d(84), d(13), d(51)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Division", "84 billes en 7 parts égales. Chaque part ?",
             "84 marbles into 7 equal parts. Each part?", "billes",
             divq(84, 7)),
            ("Division", "96 billes en 8 parts égales. Chaque part ?",
             "96 marbles into 8 equal parts. Each part?", "billes",
             divq(96, 8)),
            ("Deux étapes", "51 " + DIV + " 3, puis " + X + " 5. "
             "Combien ?",
             "51 " + DIV + " 3, then " + X + " 5. How many?", "perles",
             divq(51, 3) * 5)]
        sp["aides"] = [
            "Aide · Help : 84 " + DIV + " 7 — 7 " + X + " 12 = 84, donc "
            "12 · twelve.",
            "Aide · Help : 96 " + DIV + " 8 — 8 " + X + " 12 = 96, donc "
            "12 · twelve.",
            "Aide · Help : 51 " + DIV + " 3 = 17, puis 17 " + X + " 5 = "
            "85 · step by step."]
        sp["defi"] = ("95 " + DIV + " 5 :", "", divq(95, 5))
        sp["hw"] = [("calc", (84, DIV, 6)),
                    ("calc", (91, DIV, 7)),
                    ("calc", (3450, "+", 1850)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (75, DIV, 5)),
                    ("calc", (68, DIV, 4)),
                    12, 13]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("84 billes en 7 parts égales. Chaque part ?",
                       "84 marbles into 7 equal parts. Each part?",
                       "billes", divq(84, 7))
        sp["t1"] = "Partage 2 nombres à 2 chiffres."
        sp["selfcheck"] = [
            ("Je pose une " + DIV + " 2 chiffres.",
             "I write a 2-digit " + DIV + "."),
            ("Je pense à la table de " + X + ".",
             "I think of the " + X + " fact."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 16:
        sp["tag"] = "Module 6 · ÷ posée (÷3×1)"
        sp["titre"] = ("÷ posée : 3 chiffres ÷ 1 chiffre",
                       "Written ÷: 3 digits ÷ 1 digit")
        sp["ligne_t"] = ("639 " + DIV + " 3 = 213 : centaines d'abord, "
                         "tige par tige.",
                         "639 " + DIV + " 3 = 213: hundreds first, rod "
                         "by rod.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [213, 101, 212]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Divide. Write the answer.",
                        "Divise. Écris la réponse.")
        sp["b_items"] = ("calc", [(639, DIV, 3), (808, DIV, 8),
                                  (848, DIV, 4)])
        sp["c_items"] = [("calc", "729 " + DIV + " 9", divq(729, 9)),
                         ("calc", "456 " + DIV + " 6", divq(456, 6)),
                         ("calc", "999 " + DIV + " 9", divq(999, 9)),
                         ("calc", "750 " + DIV + " 2", divq(750, 2)),
                         ("cmp", "101/110 : + petit ?", 101),
                         ("calc", "213 " + X + " 3", 639)]
        sp["astuce"] = "Centaines d'abord !"
        sp["dictee"] = [d(213), d(639), d(101), d(848)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Division", "639 billes en 3 parts égales. Chaque part ?",
             "639 marbles into 3 equal parts. Each part?", "billes",
             divq(639, 3)),
            ("Division", "456 billes en 6 parts égales. Chaque part ?",
             "456 marbles into 6 equal parts. Each part?", "billes",
             divq(456, 6)),
            ("Deux étapes", "808 " + DIV + " 8, puis + 1000. Combien ?",
             "808 " + DIV + " 8, then add 1000. How many?", "perles",
             divq(808, 8) + 1000)]
        sp["aides"] = [
            "Aide · Help : 639 " + DIV + " 3 — 3 " + X + " 213 = 639, "
            "donc 213 · two hundred thirteen.",
            "Aide · Help : 456 " + DIV + " 6 — 6 " + X + " 76 = 456, "
            "donc 76 · seventy-six.",
            "Aide · Help : 808 " + DIV + " 8 = 101, puis 101 + 1000 = "
            "1101 · step by step."]
        sp["defi"] = ("7200 " + DIV + " 8 :", "", divq(7200, 8))
        sp["hw"] = [("calc", (639, DIV, 3)),
                    ("calc", (848, DIV, 4)),
                    ("calc", (4623, "+", 1276)),
                    ("calc", (6320, MOINS, 1480)),
                    ("calc", (936, DIV, 9)),
                    ("calc", (608, DIV, 8)),
                    213, 101]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("639 billes en 3 parts égales. Chaque part ?",
                       "639 marbles into 3 equal parts. Each part?",
                       "billes", divq(639, 3))
        sp["t1"] = "Partage 3 nombres à 3 chiffres."
        sp["selfcheck"] = [
            ("Je pose une " + DIV + " 3 chiffres.",
             "I write a 3-digit " + DIV + "."),
            ("Je vais tige par tige.", "I go rod by rod."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 17:
        sp["tag"] = "Module 6 · ÷ posée (÷2×1, ÷3×1)"
        sp["titre"] = ("Le point — ÷ posée",
                       "Check-up — written " + DIV)
        sp["ligne_t"] = ("Révise la " + DIV + " posée : 2 chiffres et 3 "
                         "chiffres ÷ 1 chiffre. 1 point par réponse.",
                         "Review written " + DIV + ": 2 and 3 digits "
                         + DIV + " 1 digit. 1 point each.")
        sp["cons_A"] = ("Review written " + DIV + ": abacuses, then the "
                        "band.",
                        "Révise la " + DIV + " posée : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [252, 900, 76]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 213, 5040])
        sp["c_items"] = [("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "84 " + DIV + " 7", divq(84, 7)),
                         ("calc", "848 " + DIV + " 4", divq(848, 4)),
                         ("calc", "90 " + DIV + " 6", divq(90, 6)),
                         ("cmp", "252/225 : + grand ?", 252),
                         ("calc", "5000 " + MOINS + " 900",
                          g.calc_val(5000, MOINS, 900))]
        sp["astuce"] = "Je pense " + X + " !"
        sp["dictee"] = [d(252), d(900), d(76), d(5040)]
        sp["eval_items"] = [("calc", (84, DIV, 7)),
                            ("calc", (639, DIV, 3)),
                            ("soroban", 3050),
                            ("calc", (96, DIV, 8)),
                            ("pv", (2, 1, 3)),
                            ("calc", (848, DIV, 4)),
                            ("calc", (51, DIV, 3)),
                            ("soroban", 2435)]
        sp["eval_ans"] = [12, 213, 3050, 12, 213, 212, 17, 2435]
        sp["eval_consg"] = ("Divide, read or decompose. Write the "
                            "answer. 1 point each.",
                            "Divise, lis ou décompose. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Division", "51 billes en 3 parts égales. Chaque part ?",
             "51 marbles into 3 equal parts. Each part?", "billes",
             divq(51, 3)),
            ("Division", "848 billes en 4 parts égales. Chaque part ?",
             "848 marbles into 4 equal parts. Each part?", "billes",
             divq(848, 4)),
            ("Deux étapes", "456 " + DIV + " 6, puis " + X + " 10. "
             "Combien ?",
             "456 " + DIV + " 6, then " + X + " 10. How many?", "perles",
             divq(456, 6) * 10)]
        sp["aides"] = [
            "Aide · Help : 51 " + DIV + " 3 — 3 " + X + " 17 = 51, "
            "donc 17 · seventeen.",
            "Aide · Help : 848 " + DIV + " 4 — 4 " + X + " 212 = 848, "
            "donc 212 · two hundred twelve.",
            "Aide · Help : 456 " + DIV + " 6 = 76, puis 76 " + X +
            " 10 = 760 · step by step."]
        sp["defi"] = ("8100 " + DIV + " 9 :", "", divq(8100, 9))
        sp["hw"] = [("calc", (729, DIV, 9)),
                    ("calc", (95, DIV, 5)),
                    ("calc", (3450, "+", 1850)),
                    ("calc", (9999, MOINS, 999)),
                    ("calc", (608, DIV, 8)),
                    ("calc", (72, DIV, 4)),
                    252, 900]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("78 billes en 6 parts égales. Chaque part ?",
                       "78 marbles into 6 equal parts. Each part?",
                       "billes", divq(78, 6))
        sp["t1"] = "Récite ta technique de " + DIV + " posée."
        sp["selfcheck"] = [
            ("Je pose une " + DIV + " 2 chiffres.",
             "I write a 2-digit " + DIV + "."),
            ("Je pose une " + DIV + " 3 chiffres.",
             "I write a 3-digit " + DIV + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 18:
        sp["tag"] = "Module 7 · + / − grands"
        sp["titre"] = ("Additionner les grands nombres",
                       "Adding big numbers")
        sp["ligne_t"] = ("3450 + 1850 = 5300 : dizaines — 5 + 5 = 10, "
                         "je retiens.",
                         "3450 + 1850 = 5300: tens — 5 + 5 = 10, I "
                         "carry.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5300, 5899, 5555]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [(3450, "+", 1850), (4623, "+", 1276),
                                  (1234, "+", 4321)])
        sp["c_items"] = [("calc", "2500 + 2500",
                          g.calc_val(2500, "+", 2500)),
                         ("calc", "6070 + 830",
                          g.calc_val(6070, "+", 830)),
                         ("calc", "5000 + 4999",
                          g.calc_val(5000, "+", 4999)),
                         ("calc", "1230 + 2450",
                          g.calc_val(1230, "+", 2450)),
                         ("cmp", "530/503 : + grand ?", 530),
                         ("calc", "9999 " + MOINS + " 4999",
                          g.calc_val(9999, MOINS, 4999))]
        sp["astuce"] = "Tige par tige !"
        sp["dictee"] = [d(5300), d(3450), d(5899), d(1234)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "3450 billes et 1850 billes. Combien ?",
             "3450 marbles and 1850 marbles. How many?", "billes",
             g.calc_val(3450, "+", 1850)),
            ("Réunion", "4623 billes et 1276 billes. Combien ?",
             "4623 marbles and 1276 marbles. How many?", "billes",
             g.calc_val(4623, "+", 1276)),
            ("Deux étapes", "1234 + 4321, puis " + MOINS + " 1000. "
             "Combien ?",
             "1234 + 4321, then take 1000. How many?", "perles",
             4555)]
        sp["aides"] = [
            "Aide · Help : 3450 + 1850 — 5 + 5 = 10, je retiens : 5300 · "
            "five thousand three hundred.",
            "Aide · Help : 4623 + 1276 — tige par tige : 5899 · five "
            "thousand eight hundred ninety-nine.",
            "Aide · Help : 1234 + 4321 = 5555, puis 5555 " + MOINS +
            " 1000 = 4555 · step by step."]
        sp["defi"] = ("6320 + 1480 :", "", g.calc_val(6320, "+", 1480))
        sp["hw"] = [("calc", (2560, "+", 1730)),
                    ("calc", (4211, "+", 1000)),
                    ("calc", (9000, MOINS, 4999)),
                    ("calc", (500, "+", 4999)),
                    ("calc", (3141, "+", 2718)),
                    ("calc", (8000, MOINS, 2718)),
                    5300, 5899]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3450 billes et 1850 billes. Combien ?",
                       "3450 marbles and 1850 marbles. How many?",
                       "billes", g.calc_val(3450, "+", 1850))
        sp["t1"] = "Calcule 4 additions à 4 chiffres."
        sp["selfcheck"] = [
            ("J'additionne les grands nombres.", "I add big numbers."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 19:
        sp["tag"] = "Module 7 · + / − grands"
        sp["titre"] = ("Soustraire les grands nombres",
                       "Subtracting big numbers")
        sp["ligne_t"] = ("5000 " + MOINS + " 1850 = 3150 : j'emprunte "
                         "tige par tige.",
                         "5000 " + MOINS + " 1850 = 3150: I borrow rod "
                         "by rod.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [3150, 4840, 8000]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [(5000, MOINS, 1850),
                                  (6320, MOINS, 1480),
                                  (8205, MOINS, 205)])
        sp["c_items"] = [("calc", "9999 " + MOINS + " 999",
                          g.calc_val(9999, MOINS, 999)),
                         ("calc", "7000 " + MOINS + " 3500",
                          g.calc_val(7000, MOINS, 3500)),
                         ("calc", "4500 " + MOINS + " 1999",
                          g.calc_val(4500, MOINS, 1999)),
                         ("calc", "6320 " + MOINS + " 320",
                          g.calc_val(6320, MOINS, 320)),
                         ("cmp", "484/448 : + grand ?", 484),
                         ("calc", "3150 + 1850",
                          g.calc_val(3150, "+", 1850))]
        sp["astuce"] = "J'emprunte tige par tige."
        sp["dictee"] = [d(3150), d(5000), d(4840), d(1999)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Monnaie", "5000 FCFA. On dépense 1850 FCFA. Combien ?",
             "5000 FCFA. Spend 1850 FCFA. How much is left?", "FCFA",
             g.calc_val(5000, MOINS, 1850)),
            ("Retrait", "6320 billes. On enlève 1480. Combien ?",
             "6320 marbles. Take away 1480. How many?", "billes",
             g.calc_val(6320, MOINS, 1480)),
            ("Deux étapes", "9999 " + MOINS + " 999, puis " + MOINS +
             " 3000. Combien ?",
             "9999 take 999, then take 3000. How many?", "perles",
             6000)]
        sp["aides"] = [
            "Aide · Help : 5000 " + MOINS + " 1850 — j'emprunte : 3150 · "
            "three thousand one hundred fifty.",
            "Aide · Help : 6320 " + MOINS + " 1480 — tige par tige : "
            "4840 · four thousand eight hundred forty.",
            "Aide · Help : 9999 " + MOINS + " 999 = 9000, puis 9000 " +
            MOINS + " 3000 = 6000 · step by step."]
        sp["defi"] = ("10000 " + MOINS + " 1850 :", "", 8150)
        sp["hw"] = [("calc", (7000, MOINS, 4250)),
                    ("calc", (8000, MOINS, 2718)),
                    ("calc", (5300, "+", 1850)),
                    ("calc", (9990, MOINS, 9000)),
                    ("calc", (9000, MOINS, 1999)),
                    ("calc", (4500, MOINS, 1999)),
                    3150, 4840]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5000 FCFA. On dépense 1850 FCFA. Combien ?",
                       "5000 FCFA. Spend 1850 FCFA. How much is left?",
                       "FCFA", g.calc_val(5000, MOINS, 1850))
        sp["t1"] = "Calcule 4 soustractions à 4 chiffres."
        sp["selfcheck"] = [
            ("Je soustrais les grands nombres.",
             "I subtract big numbers."),
            ("J'emprunte tige par tige.", "I borrow rod by rod."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 20:
        sp["tag"] = "Module 7 · + / − grands"
        sp["titre"] = ("Le point — + et − grands",
                       "Check-up — adding and subtracting big numbers")
        sp["ligne_t"] = ("Révise + et − sur 0-9999, retenues et "
                         "emprunts. 1 point par réponse.",
                         "Review + and − within 0-9999, carries and "
                         "borrows. 1 point each.")
        sp["cons_A"] = ("Review + and " + MOINS + ": abacuses, then the "
                        "band.",
                        "Révise + et " + MOINS + " : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [7800, 6000, 2501]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 7800, 1234])
        sp["c_items"] = [("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("calc", "1234 + 4321",
                          g.calc_val(1234, "+", 4321)),
                         ("calc", "6320 " + MOINS + " 1480",
                          g.calc_val(6320, MOINS, 1480)),
                         ("cmp", "780/708 : + petit ?", 708),
                         ("calc", "4500 " + MOINS + " 1999",
                          g.calc_val(4500, MOINS, 1999))]
        sp["astuce"] = "Tige par tige !"
        sp["dictee"] = [d(7800), d(2501), d(1234), d(9000)]
        sp["eval_items"] = [("calc", (3450, "+", 1850)),
                            ("calc", (5000, MOINS, 1850)),
                            ("soroban", 1234),
                            ("calc", (1234, "+", 4321)),
                            ("calc", (6320, MOINS, 1480)),
                            ("pv", (7, 8, 0, 0)),
                            ("calc", (9999, MOINS, 999)),
                            ("soroban", 2435)]
        sp["eval_ans"] = [5300, 3150, 1234, 5555, 4840, 7800, 9000, 2435]
        sp["eval_consg"] = ("Add, subtract, read or decompose. Write "
                            "the answer. 1 point each.",
                            "Additionne, soustrais, lis ou décompose. "
                            "Écris la réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "2560 billes et 1730 billes. Combien ?",
             "2560 marbles and 1730 marbles. How many?", "billes",
             g.calc_val(2560, "+", 1730)),
            ("Monnaie", "9000 FCFA. On dépense 2718 FCFA. Combien ?",
             "9000 FCFA. Spend 2718 FCFA. How much is left?", "FCFA",
             g.calc_val(9000, MOINS, 2718)),
            ("Deux étapes", "3450 + 1850, puis " + MOINS + " 3000. "
             "Combien ?",
             "3450 + 1850, then take 3000. How many?", "perles", 2300)]
        sp["aides"] = [
            "Aide · Help : 2560 + 1730 — tige par tige : 4290 · four "
            "thousand two hundred ninety.",
            "Aide · Help : 9000 " + MOINS + " 2718 — j'emprunte : 6282 · "
            "six thousand two hundred eighty-two.",
            "Aide · Help : 3450 + 1850 = 5300, puis 5300 " + MOINS +
            " 3000 = 2300 · step by step."]
        sp["defi"] = ("10000 " + MOINS + " 1480 :", "", 8520)
        sp["hw"] = [("calc", (5300, MOINS, 1850)),
                    ("calc", (2560, "+", 1730)),
                    ("calc", (8000, MOINS, 4250)),
                    ("calc", (4211, "+", 1000)),
                    ("calc", (9000, MOINS, 2718)),
                    ("calc", (6320, MOINS, 1480)),
                    7800, 2501]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3141 billes et 2718 billes. Combien ?",
                       "3141 marbles and 2718 marbles. How many?",
                       "billes", g.calc_val(3141, "+", 2718))
        sp["t1"] = "Calcule un + et un − à 4 chiffres."
        sp["selfcheck"] = [
            ("J'additionne et je soustrais.", "I add and subtract."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 21:
        sp["tag"] = "Module 8 · J'écoute"
        sp["titre"] = ("J'écoute — les grands nombres",
                       "I listen — the big numbers")
        sp["ligne_t"] = ("Le maître dit 9009, 8070, 5005 : le zéro "
                         "garde la place.",
                         "The teacher says 9009, 8070, 5005: zero "
                         "keeps the spot.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [9009, 8070, 5005]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [9009, 8070, 4040])
        sp["c_items"] = [("calc", "9009 " + MOINS + " 9000",
                          g.calc_val(9009, MOINS, 9000)),
                         ("calc", "8070 " + MOINS + " 70",
                          g.calc_val(8070, MOINS, 70)),
                         ("calc", "5005 + 995",
                          g.calc_val(5005, "+", 995)),
                         ("calc", "4040 " + MOINS + " 4000",
                          g.calc_val(4040, MOINS, 4000)),
                         ("cmp", "807/870 : + petit ?", 807),
                         ("calc", "3007 + 1993",
                          g.calc_val(3007, "+", 1993))]
        sp["astuce"] = "Le zéro garde la place."
        sp["dictee"] = [d(9009), d(8070), d(4040), d(3007)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "J'entends « 9009 ». Je décompose. Combien ?",
             "I hear \"9009\". I decompose it. How many?", "perles",
             9009),
            ("Écoute", "J'entends « 8070 ». J'enlève 70. Combien ?",
             "I hear \"8070\". I take away 70. How many?", "perles",
             g.calc_val(8070, MOINS, 70)),
            ("Deux étapes", "5005 + 995, puis " + MOINS + " 1000. "
             "Combien ?",
             "5005 + 995, then take 1000. How many?", "perles",
             5000)]
        sp["aides"] = [
            "Aide · Help : 9009 = 9000 + 9 — le zéro garde la place · "
            "nine thousand nine.",
            "Aide · Help : 8070 " + MOINS + " 70 = 8000 · eight "
            "thousand.",
            "Aide · Help : 5005 + 995 = 6000, puis 6000 " + MOINS +
            " 1000 = 5000 · step by step."]
        sp["defi"] = ("9009 + 991 :", "", 10000)
        sp["hw"] = [("calc", (9009, MOINS, 9000)),
                    ("calc", (8070, "+", 930)),
                    ("calc", (5005, MOINS, 995)),
                    ("calc", (4040, MOINS, 40)),
                    ("calc", (3007, "+", 1993)),
                    ("calc", (9990, MOINS, 9950)),
                    9009, 8070]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("J'entends « 9009 ». J'enlève 9000. Combien ?",
                       "I hear \"9009\". I take away 9000. How many?",
                       "perles", 9)
        sp["t1"] = "Écoute et écris 5 nombres à 4 chiffres."
        sp["selfcheck"] = [
            ("J'écoute les grands nombres.", "I listen to big numbers."),
            ("Je garde le zéro à sa place.", "I keep zero in place."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 22:
        sp["tag"] = "Module 8 · J'écoute"
        sp["titre"] = ("J'écoute — les opérations",
                       "I listen — the operations")
        sp["ligne_t"] = ("J'entends « 6 " + X + " 7 », « 84 " + DIV +
                         " 7 », « 5000 " + MOINS + " 1850 » : je "
                         "calcule.",
                         "I hear \"6 " + X + " 7\", \"84 " + DIV +
                         " 7\", \"5000 " + MOINS + " 1850\": I "
                         "calculate.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [42, 12, 3150]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Calculate. Write the answer.",
                        "Calcule. Écris la réponse.")
        sp["b_items"] = ("calc", [(6, X, 7), (84, DIV, 7),
                                  (5000, MOINS, 1850)])
        sp["c_items"] = [("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("cmp", "42/24 : + grand ?", 42),
                         ("calc", "848 " + DIV + " 4", divq(848, 4))]
        sp["astuce"] = "J'écoute, puis je calcule."
        sp["dictee"] = [d(42), d(12), d(3150), d(213)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "J'entends « 123 " + X + " 4 ». Combien ?",
             "I hear \"123 " + X + " 4\". How many?", "billes",
             mul3(123, 4)),
            ("Écoute", "J'entends « 639 " + DIV + " 3 ». Combien ?",
             "I hear \"639 " + DIV + " 3\". How many?", "billes",
             divq(639, 3)),
            ("Deux étapes", "42 " + DIV + " 6, puis " + X + " 100. "
             "Combien ?",
             "42 " + DIV + " 6, then " + X + " 100. How many?", "perles",
             700)]
        sp["aides"] = [
            "Aide · Help : 123 " + X + " 4 — pose 2, retiens 1 : 492 · "
            "four hundred ninety-two.",
            "Aide · Help : 639 " + DIV + " 3 — 3 " + X + " 213 = 639, "
            "donc 213 · two hundred thirteen.",
            "Aide · Help : 42 " + DIV + " 6 = 7, puis 7 " + X + " 100 = "
            "700 · step by step."]
        sp["defi"] = ("999 " + X + " 9, puis " + MOINS + " 8991 :",
                      "", 0)
        sp["hw"] = [("calc", (214, X, 3)),
                    ("calc", (84, DIV, 7)),
                    ("calc", (3450, "+", 1850)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (848, DIV, 4)),
                    ("calc", (306, X, 3)),
                    42, 3150]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("J'entends « 84 " + DIV + " 7 ». Combien ?",
                       "I hear \"84 " + DIV + " 7\". How many?",
                       "billes", divq(84, 7))
        sp["t1"] = "Écoute et calcule 5 opérations."
        sp["selfcheck"] = [
            ("J'écoute une opération.", "I listen to an operation."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 23:
        sp["tag"] = "Module 8 · J'écoute"
        sp["titre"] = ("Le point — j'écoute",
                       "Check-up — I listen")
        sp["ligne_t"] = ("Révise écouter et calculer : grands nombres, "
                         + X + ", " + DIV + ", +, " + MOINS + ". 1 point "
                         "par réponse.",
                         "Review listening and calculating: big "
                         "numbers, " + X + ", " + DIV + ", +, " + MOINS +
                         ". 1 point each.")
        sp["cons_A"] = ("Review listening: abacuses, then the band.",
                        "Révise l'écoute : bouliers, puis bande.")
        sp["a_sor"] = [492, 213, 9009]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 492, 8070])
        sp["c_items"] = [("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("calc", "8070 " + MOINS + " 70",
                          g.calc_val(8070, MOINS, 70)),
                         ("cmp", "492/294 : + grand ?", 492),
                         ("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850))]
        sp["astuce"] = "J'écoute, puis je calcule !"
        sp["dictee"] = [d(492), d(213), d(9009), d(5000)]
        sp["eval_items"] = [("calc", (123, X, 4)),
                            ("calc", (639, DIV, 3)),
                            ("calc", (5000, MOINS, 1850)),
                            ("soroban", 9009),
                            ("calc", (205, X, 4)),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (848, DIV, 4)),
                            ("soroban", 2435)]
        sp["eval_ans"] = [mul3(123, 4), 213, 3150, 9009, mul3(205, 4),
                          5300, 212, 2435]
        sp["eval_consg"] = ("Listen, calculate and read. Write the "
                            "answer. 1 point each.",
                            "Écoute, calcule et lis. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "J'entends « 205 " + X + " 4 ». Combien ?",
             "I hear \"205 " + X + " 4\". How many?", "billes",
             mul3(205, 4)),
            ("Écoute", "J'entends « 5000 " + MOINS + " 1850 ». Combien ?",
             "I hear \"5000 take 1850\". How many?", "FCFA",
             g.calc_val(5000, MOINS, 1850)),
            ("Deux étapes", "639 " + DIV + " 3, puis " + X + " 10. "
             "Combien ?",
             "639 " + DIV + " 3, then " + X + " 10. How many?", "perles",
             2130)]
        sp["aides"] = [
            "Aide · Help : 123 " + X + " 4 — pose 2, retiens 1 : 492 · "
            "four hundred ninety-two.",
            "Aide · Help : 5000 " + MOINS + " 1850 — j'emprunte : 3150 · "
            "three thousand one hundred fifty.",
            "Aide · Help : 639 " + DIV + " 3 = 213, puis 213 " + X +
            " 10 = 2130 · step by step."]
        sp["defi"] = ("Dix mille " + MOINS + " un :", "", 9999)
        sp["hw"] = [("calc", (123, X, 4)),
                    ("calc", (639, DIV, 3)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (8070, MOINS, 70)),
                    ("calc", (5005, "+", 995)),
                    ("calc", (848, DIV, 4)),
                    492, 9009]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("J'entends « 808 " + DIV + " 8 ». Combien ?",
                       "I hear \"808 " + DIV + " 8\". How many?",
                       "billes", divq(808, 8))
        sp["t1"] = "Écoute et montre sur le boulier."
        sp["selfcheck"] = [
            ("J'écoute et je calcule.", "I listen and calculate."),
            ("Je réponds vite.", "I answer fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(12, 24)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CM1", niv=6)


if __name__ == "__main__":
    main()
