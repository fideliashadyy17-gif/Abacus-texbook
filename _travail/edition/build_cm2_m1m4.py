#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M1 (S1-2 : passerelle — révision ×/÷ et DIRECT/C5/C10),
M2 (S3-5 : grands nombres — 0-9999 au boulier, le million à voix
haute, valeur des chiffres, ordres), M3 (S6-8 : × posée 2 chiffres ×
2 chiffres — produits partiels, zéros) et M4 (S9-11 : ÷ posée —
2 chiffres ÷ 1 chiffre en révision, ÷ AVEC reste). Évaluations notées
/8 en S2, S5, S8, S11. Le boulier reste à 4 tiges (0-9999) ; le
million se dit, se lit et s'écrit — hors boulier. Chaque réponse est
CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS, dir3_sub
from build_ce1_m5m8 import c10_add, c10_sub
from build_ce2_m5m8 import divq
from build_cm1_m5m8 import mul3
import build_kg_m1m2 as g

g.TIGES = 4          # soroban 4 tiges : 0-9999 (le million à l'oral)
g.LIM = 9999
g.C10 = True
g.MUL3 = True        # × posée 3 chiffres × 1 chiffre (révision CM1)
g.MUL22 = True       # × posée 2 chiffres × 2 chiffres (nouveauté CM2)

X = "\u00d7"
DIV = "\u00f7"


def mul22(a, b):
    """× posée 2 chiffres × 2 chiffres (≤ 9999)."""
    assert 10 <= a <= 99 and 10 <= b <= 99 and a * b <= 9999, (a, b)
    return g.calc_val(a, X, b)


def divr(a, b):
    """÷ avec reste — renvoie « q r r » (texte)."""
    assert 10 <= a <= 9999 and 2 <= b <= 9 and a % b != 0, (a, b)
    return g.calc_val(a, DIV + "r", b)


def make_spec(S):
    assert 1 <= S <= 11
    BF = {1: 3211, 2: 3221, 3: 3231, 4: 3241, 5: 3251, 6: 3261,
          7: 3271, 8: 3281, 9: 3291, 10: 3301, 11: 3311}
    HOLES = {1: (1, 4, 7), 2: (0, 5, 9), 3: (2, 6, 8), 4: (1, 3, 8),
             5: (0, 4, 7), 6: (2, 5, 9), 7: (1, 6, 8), 8: (0, 3, 7),
             9: (2, 4, 9), 10: (1, 5, 8), 11: (0, 6, 9)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)

    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le soroban — révision ×/÷",
                       "The soroban — ×/÷ review")
        sp["ligne_t"] = ("Tout le CM1 revient : " + X + "3×1, " + DIV +
                         " posée, +, " + MOINS + " — la technique "
                         "d'abord.",
                         "All of CM1 is back: 3-digit " + X + ", written "
                         + DIV + ", +, " + MOINS + " — method first.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [3140, 5002, 920]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [5020, 830, 1405])
        sp["c_items"] = [("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("cmp", "415/451 : + grand ?", 451),
                         ("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("cmp", "680/860 : + petit ?", 680),
                         ("calc", "5020 " + MOINS + " 2000",
                          g.calc_val(5020, MOINS, 2000))]
        sp["astuce"] = "La technique d'abord !"
        sp["dictee"] = [d(3140), d(5020), d(920), d(1405)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "123 paquets de 4 billes. Combien en tout ?",
             "123 packs of 4 marbles. How many in all?", "billes",
             mul3(123, 4)),
            ("Partage", "639 billes en 3 sacs égaux. Chaque sac ?",
             "639 marbles into 3 equal bags. Each bag?", "billes",
             divq(639, 3)),
            ("Deux étapes", "3450 + 1850, puis " + MOINS + " 3000. "
             "Combien ?",
             "3450 + 1850, then take 3000. How many?", "perles", 2300)]
        sp["aides"] = [
            "Aide · Help : 123 " + X + " 4 — 3 " + X + " 4 = 12, pose "
            "2, retiens 1 : 492 · four hundred ninety-two.",
            "Aide · Help : 639 " + DIV + " 3 — centaines d'abord : 213 · "
            "two hundred thirteen.",
            "Aide · Help : 3450 + 1850 = 5300, puis 5300 " + MOINS +
            " 3000 = 2300 · step by step."]
        sp["defi"] = ("999 " + X + " 9 :", "", mul3(999, 9))
        sp["hw"] = [("calc", (213, X, 4)),
                    ("calc", (848, DIV, 4)),
                    ("calc", (2560, "+", 1730)),
                    ("calc", (9000, MOINS, 2718)),
                    ("calc", (306, X, 3)),
                    ("calc", (6320, MOINS, 1480)),
                    3140, 5020]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("144 paquets de 5 gommes. Combien en tout ?",
                       "144 packs of 5 erasers. How many in all?",
                       "gommes", mul3(144, 5))
        sp["t1"] = "Révise une " + X + " posée et une " + DIV + " posée."
        sp["selfcheck"] = [
            ("Je révise × et ÷ posées.", "I review written × and ÷."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le point — révisions", "Check-up — review")
        sp["ligne_t"] = ("Révise × posée, ÷ posée, +, " + MOINS +
                         ", les grands nombres. 1 point par réponse.",
                         "Review written " + X + " and " + DIV + ", +, "
                         + MOINS + ", big numbers. 1 point each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [9009, 8070, 213]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 9009, 492])
        sp["c_items"] = [("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("cmp", "213/312 : + petit ?", 213),
                         ("calc", "moitié de 2144", 1072)]
        sp["astuce"] = "Tout ce que je sais !"
        sp["dictee"] = [d(9009), d(8070), d(213), d(492)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (123, X, 4)),
                            ("calc", (639, DIV, 3)),
                            ("pv", (2, 4, 3, 5)),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (5000, MOINS, 1850)),
                            ("calc", (8, X, 9)),
                            ("soroban", 9009)]
        sp["eval_ans"] = [2435, 492, 213, 2435, 5300, 3150, 72, 9009]
        sp["eval_consg"] = ("Read, multiply, divide, decompose or add. "
                            "Write the answer. 1 point each.",
                            "Lis, multiplie, divise, décompose ou "
                            "additionne. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "234 boîtes de 5 craies. Combien en tout ?",
             "234 boxes of 5 chalks. How many in all?", "craies",
             mul3(234, 5)),
            ("Partage", "848 billes en 4 sacs égaux. Chaque sac ?",
             "848 marbles into 4 equal bags. Each bag?", "billes",
             divq(848, 4)),
            ("Deux étapes", "2560 + 1730, puis " + MOINS + " 2000. "
             "Combien ?",
             "2560 + 1730, then take 2000. How many?", "perles", 2290)]
        sp["aides"] = [
            "Aide · Help : 234 " + X + " 5 — pose 0, retiens 2 : 1170 · "
            "one thousand one hundred seventy.",
            "Aide · Help : 848 " + DIV + " 4 — 4 " + X + " 212 = 848, "
            "donc 212 · two hundred twelve.",
            "Aide · Help : 2560 + 1730 = 4290, puis 4290 " + MOINS +
            " 2000 = 2290 · step by step."]
        sp["defi"] = ("Moitié de 9010 :", "", 4555)
        sp["hw"] = [("calc", (156, X, 5)),
                    ("calc", (95, DIV, 5)),
                    ("calc", (4623, "+", 1276)),
                    ("calc", (7000, MOINS, 3500)),
                    ("calc", (2144, DIV, 2)),
                    ("calc", (8070, MOINS, 70)),
                    9009, 8070]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("345 billes en 5 sacs égaux. Chaque sac ?",
                       "345 marbles into 5 equal bags. Each bag?",
                       "billes", divq(345, 5))
        sp["t1"] = "Récite tes techniques du CM1."
        sp["selfcheck"] = [
            ("Je révise tout le CM1.", "I review all of CM1."),
            ("Je réponds vite.", "I answer fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 3:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Les grands nombres — vers le million",
                       "Big numbers — towards one million")
        sp["ligne_t"] = ("10 000 = dix mille. Au-delà, à voix haute : "
                         "100 000 ; 1 000 000 — le million !",
                         "10,000 = ten thousand. Beyond, out loud: "
                         "100,000; 1,000,000 — one million!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5000, 10000 - 10000, 6320]
        sp["a_sor"] = [5000, 3007, 6320]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [5000, 3007, 6320])
        sp["c_items"] = [("calc", "3007 + 1993",
                          g.calc_val(3007, "+", 1993)),
                         ("calc", "5000 " + MOINS + " 1999",
                          g.calc_val(5000, MOINS, 1999)),
                         ("cmp", "300/400 : + grand ?", 400),
                         ("calc", "9009 " + MOINS + " 9000",
                          g.calc_val(9009, MOINS, 9000)),
                         ("calc", "1230 + 2450",
                          g.calc_val(1230, "+", 2450)),
                         ("calc", "9999 " + MOINS + " 999",
                          g.calc_val(9999, MOINS, 999))]
        sp["astuce"] = "Milliers d'abord !"
        sp["dictee"] = [d(5000), d(3007), d(6320), d(9999)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Millions", "10 groupes de 1000 billes. Combien ?",
             "10 groups of 1000 marbles. How many?", "billes", 10000),
            ("Millions", "10 dizaines de mille FCFA. Combien ?",
             "10 ten-thousands of FCFA. How much?", "FCFA", 10000),
            ("Deux étapes", "9999 " + MOINS + " 999, puis " + MOINS +
             " 1000. Combien ?",
             "9999 take 999, then take 1000. How many?", "perles", 8000)]
        sp["aides"] = [
            "Aide · Help : 10 " + X + " 1000 = 10 000 — dix mille · ten "
            "thousand. Plus loin à voix haute : 100 000, 1 000 000.",
            "Aide · Help : 10 dizaines de mille = 100 000 — cent mille · "
            "one hundred thousand.",
            "Aide · Help : 9999 " + MOINS + " 999 = 9000, puis 9000 " +
            MOINS + " 1000 = 8000 · step by step."]
        sp["defi"] = ("Le nombre après 9999 :", "", 10000)
        sp["hw"] = [("calc", (5000, "+", 3000)),
                    ("calc", (9009, MOINS, 9000)),
                    ("calc", (6320, MOINS, 320)),
                    ("calc", (3007, "+", 1993)),
                    ("calc", (9999, MOINS, 999)),
                    ("calc", (8900, MOINS, 1000)),
                    5000, 3007]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("10 paquets de 1000 feuilles. Combien ?",
                       "10 packs of 1000 sheets. How many?",
                       "feuilles", 10000)
        sp["t1"] = "Compte de 1000 en 1000 jusqu'à 10 000."
        sp["selfcheck"] = [
            ("Je lis les grands nombres.", "I can read big numbers."),
            ("Je dis « dix mille », « cent mille », « un million ».",
             "I say ten thousand, hundred thousand, one million."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 4:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Valeur des chiffres, ordres",
                       "Place value, ordering")
        sp["ligne_t"] = ("5204 = 5m + 2c + 0d + 4u. Pour ordonner : "
                         "milliers d'abord, tige par tige.",
                         "5204 = 5t + 2h + 0t + 4o. To order: thousands "
                         "first, rod by rod.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5204, 3050, 7408]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Decompose: thousands, hundreds, tens, ones.",
                        "Décompose : milliers, centaines, dizaines, "
                        "unités.")
        sp["b_items"] = ("pv", [(5, 2, 0, 4), (3, 0, 5, 0), (7, 4, 0, 8)])
        sp["c_items"] = [("calc", "5000 + 204", g.calc_val(5000, "+", 204)),
                         ("calc", "7408 " + MOINS + " 400",
                          g.calc_val(7408, MOINS, 400)),
                         ("cmp", "305/350 : + petit ?", 305),
                         ("calc", "2000 + 408", g.calc_val(2000, "+", 408)),
                         ("calc", "5204 " + MOINS + " 5000",
                          g.calc_val(5204, MOINS, 5000)),
                         ("calc", "moitié de 7408", 3704)]
        sp["astuce"] = "Le rang décide."
        sp["dictee"] = [d(5204), d(3050), d(7408), d(9009)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "5 milliers et 2 dizaines de billes. Combien ?",
             "5 thousands and 2 tens of marbles. How many?", "billes",
             5020),
            ("Ordre", "Range 3050, 3500, 3005 : le plus grand ?",
             "Order 3050, 3500, 3005: the largest?", "billes", 3500),
            ("Deux étapes", "7408 " + MOINS + " 4000, puis + 1000. "
             "Combien ?",
             "7408 take 4000, then add 1000. How many?", "perles", 4408)]
        sp["aides"] = [
            "Aide · Help : 5 milliers = 5000, 2 dizaines = 20 — 5020 · "
            "five thousand twenty.",
            "Aide · Help : milliers d'abord — 3500 bat 3050 et 3005 · "
            "thousands first.",
            "Aide · Help : 7408 " + MOINS + " 4000 = 3408, puis 3408 + "
            " 1000 = 4408 · step by step."]
        sp["defi"] = ("5 milliers, 4 unités :", "", 5004)
        sp["hw"] = [("calc", (5204, MOINS, 5000)),
                    ("calc", (5000, "+", 204)),
                    ("calc", (3050, MOINS, 3000)),
                    ("calc", (7408, MOINS, 7000)),
                    ("calc", (2000, "+", 408)),
                    ("calc", (9999, MOINS, 9009)),
                    5204, 3050]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5 milliers et 2 dizaines de perles. Combien ?",
                       "5 thousands and 2 tens of beads. How many?",
                       "perles", 5020)
        sp["t1"] = "Décompose 4 grands nombres."
        sp["selfcheck"] = [
            ("Je décompose 0-9999.", "I can decompose 0-9999."),
            ("J'ordonne les grands nombres.", "I can order big numbers."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 5:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Le point — les grands nombres",
                       "Check-up — the big numbers")
        sp["ligne_t"] = ("Révise lire, décomposer, ordonner — et dire "
                         "« un million ». 1 point par réponse.",
                         "Review reading, decomposing, ordering — and "
                         "saying \"one million\". 1 point each.")
        sp["cons_A"] = ("Review the big numbers: abacuses, then the "
                        "band.",
                        "Révise les grands nombres : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [7050, 6092, 5004]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [9009, 6092, 9900])
        sp["c_items"] = [("calc", "9900 " + MOINS + " 900",
                          g.calc_val(9900, MOINS, 900)),
                         ("calc", "8900 " + MOINS + " 1000",
                          g.calc_val(8900, MOINS, 1000)),
                         ("cmp", "705/750 : + petit ?", 705),
                         ("calc", "5000 + 600", g.calc_val(5000, "+", 600)),
                         ("calc", "moitié de 6092", 3046),
                         ("calc", "9999 " + MOINS + " 900",
                          g.calc_val(9999, MOINS, 900))]
        sp["astuce"] = "Le rang décide !"
        sp["dictee"] = [d(9009), d(7050), d(6092), d(5004)]
        sp["eval_items"] = [("soroban", 9009),
                            ("calc", (9900, MOINS, 900)),
                            ("pv", (7, 0, 5)),
                            ("soroban", 6092),
                            ("calc", (8900, MOINS, 1000)),
                            ("pv", (5, 6, 0)),
                            ("calc", (5000, "+", 600)),
                            ("soroban", 9900)]
        sp["eval_ans"] = [9009, 9000, 705, 6092, 7900, 560, 5600, 9900]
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
            ("Valeur", "8 milliers et 9 dizaines de billes. Combien ?",
             "8 thousands and 9 tens of marbles. How many?", "billes",
             8090),
            ("Ordre", "Range 7050, 7500, 7005 : le plus petit ?",
             "Order 7050, 7500, 7005: the smallest?", "billes", 7005),
            ("Deux étapes", "7050 " + MOINS + " 7000, puis + 1000. "
             "Combien ?",
             "7050 take 7000, then add 1000. How many?", "perles", 1050)]
        sp["aides"] = [
            "Aide · Help : 8 milliers = 8000, 9 dizaines = 90 — 8090 · "
            "eight thousand ninety.",
            "Aide · Help : milliers d'abord — 7005 est le plus petit · "
            "thousands first.",
            "Aide · Help : 7050 " + MOINS + " 7000 = 50, puis 50 + 1000 "
            "= 1050 · step by step."]
        sp["defi"] = ("Dix mille :", "", 10000)
        sp["hw"] = [("calc", (7600, "+", 1300)),
                    ("calc", (9999, MOINS, 999)),
                    ("calc", (2000, "+", 4000)),
                    ("calc", (8000, MOINS, 7000)),
                    ("calc", (5000, "+", 3800)),
                    ("calc", (6092, MOINS, 6000)),
                    7050, 8090]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("8 milliers et 9 dizaines de perles. Combien ?",
                       "8 thousands and 9 tens of beads. How many?",
                       "perles", 8090)
        sp["t1"] = "Compare 3 grands nombres."
        sp["selfcheck"] = [
            ("Je lis 0-9999.", "I can read 0-9999."),
            ("Je décompose et j'ordonne.", "I decompose and order."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 6:
        sp["tag"] = "Module 3 · ×2×2 posée"
        sp["titre"] = ("× posée : 2 chiffres × 2 chiffres",
                       "Written ×: 2 digits × 2 digits")
        sp["ligne_t"] = ("45 " + X + " 67 : 45 " + X + " 60 = 2700, 45 "
                         + X + " 7 = 315 — 2700 + 315 = 3015.",
                         "45 " + X + " 67: 45 " + X + " 60 = 2700, 45 "
                         + X + " 7 = 315 — 2700 + 315 = 3015.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [3015, 2700, 315]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("calc", [(45, X, 67), (23, X, 34),
                                  (56, X, 21)])
        sp["c_items"] = [("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("calc", "23 " + X + " 34", mul22(23, 34)),
                         ("calc", "56 " + X + " 21", mul22(56, 21)),
                         ("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("cmp", "315/351 : + grand ?", 351),
                         ("calc", "3015 " + MOINS + " 2000",
                          g.calc_val(3015, MOINS, 2000))]
        sp["astuce"] = "Produits partiels, puis j'ajoute."
        sp["dictee"] = [d(3015), d(2700), d(315), d(67)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Paquets", "45 cartons de 67 balles. Combien en tout ?",
             "45 crates of 67 balls. How many in all?", "balles",
             mul22(45, 67)),
            ("Paquets", "23 classes de 34 chaises. Combien ?",
             "23 classes with 34 chairs. How many?", "chaises",
             mul22(23, 34)),
            ("Deux étapes", "45 " + X + " 67, puis " + MOINS + " 1000. "
             "Combien ?",
             "45 " + X + " 67, then take 1000. How many?", "perles",
             mul22(45, 67) - 1000)]
        sp["aides"] = [
            "Aide · Help : 45 " + X + " 67 — 45 " + X + " 60 = 2700, "
            "45 " + X + " 7 = 315 : 3015 · three thousand fifteen.",
            "Aide · Help : 23 " + X + " 34 — 23 " + X + " 30 = 690, "
            "23 " + X + " 4 = 92 : 782 · seven hundred eighty-two.",
            "Aide · Help : 3015 " + MOINS + " 1000 = 2015 · step by "
            "step."]
        sp["defi"] = ("99 " + X + " 99 :", "", mul22(99, 99))
        sp["hw"] = [("calc", (45, X, 67)),
                    ("calc", (23, X, 34)),
                    ("calc", (32, X, 43)),
                    ("calc", (123, X, 4)),
                    ("calc", (56, X, 21)),
                    ("calc", (5000, MOINS, 3015)),
                    3015, 2700]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("34 cartons de 52 balles. Combien ?",
                       "34 crates of 52 balls. How many?", "balles",
                       mul22(34, 52))
        sp["t1"] = "Pose une " + X + " 2 chiffres " + X + " 2 chiffres."
        sp["selfcheck"] = [
            ("Je pose une " + X + " 2 chiffres.",
             "I write a 2-digit " + X + "."),
            ("Je fais les produits partiels.",
             "I make partial products."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 7:
        sp["tag"] = "Module 3 · ×2×2 posée"
        sp["titre"] = ("×2×2 — produits partiels et zéros",
                       "2×2 — partial products and zeros")
        sp["ligne_t"] = ("40 " + X + " 23 : 40 " + X + " 20 = 800, 40 "
                         + X + " 3 = 120 — 920. Le zéro aide !",
                         "40 " + X + " 23: 40 " + X + " 20 = 800, 40 "
                         + X + " 3 = 120 — 920. Zero helps!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [920, 1700, 3080]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [920, 1700, 3080])
        sp["c_items"] = [("calc", "40 " + X + " 23", mul22(40, 23)),
                         ("calc", "50 " + X + " 34", mul22(50, 34)),
                         ("calc", "60 " + X + " 45", mul22(60, 45)),
                         ("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("cmp", "920/290 : + grand ?", 920),
                         ("calc", "3080 " + MOINS + " 80",
                          g.calc_val(3080, MOINS, 80))]
        sp["astuce"] = "Le zéro aide !"
        sp["dictee"] = [d(920), d(1700), d(3080), d(45)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Zéros", "40 cartons de 23 balles. Combien en tout ?",
             "40 crates of 23 balls. How many in all?", "balles",
             mul22(40, 23)),
            ("Zéros", "50 classes de 34 chaises. Combien ?",
             "50 classes with 34 chairs. How many?", "chaises",
             mul22(50, 34)),
            ("Deux étapes", "60 " + X + " 45, puis + 380. Combien ?",
             "60 " + X + " 45, then add 380. How many?", "perles",
             mul22(60, 45) + 380)]
        sp["aides"] = [
            "Aide · Help : 40 " + X + " 23 — 4 " + X + " 23 = 92, donc "
            "920 · nine hundred twenty.",
            "Aide · Help : 50 " + X + " 34 — 5 " + X + " 34 = 170, donc "
            "1700 · one thousand seven hundred.",
            "Aide · Help : 2700 + 380 = 3080 · step by step."]
        sp["defi"] = ("90 " + X + " 90 :", "", mul22(90, 90))
        sp["hw"] = [("calc", (40, X, 23)),
                    ("calc", (50, X, 34)),
                    ("calc", (70, X, 12)),
                    ("calc", (306, X, 3)),
                    ("calc", (30, X, 56)),
                    ("calc", (1700, MOINS, 700)),
                    920, 1700]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("50 sacs de 23 billes. Combien ?",
                       "50 bags of 23 marbles. How many?", "billes",
                       mul22(50, 23))
        sp["t1"] = "Calcule 4 " + X + "2×2 avec des zéros."
        sp["selfcheck"] = [
            ("Je garde les zéros.", "I keep the zeros."),
            ("Je fais les produits partiels.",
             "I make partial products."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 8:
        sp["tag"] = "Module 3 · ×2×2 posée"
        sp["titre"] = ("Le point — ×2×2",
                       "Check-up — 2 digits × 2 digits")
        sp["ligne_t"] = ("Révise la " + X + " posée 2 chiffres " + X +
                         " 2 chiffres, zéros compris. 1 point par "
                         "réponse.",
                         "Review written 2-digit " + X + " 2-digit, "
                         "zeros included. 1 point each.")
        sp["cons_A"] = ("Review written " + X + ": abacuses, then the "
                        "band.",
                        "Révise la " + X + " posée : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [782, 920, 3015]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 920, 1700])
        sp["c_items"] = [("calc", "23 " + X + " 34", mul22(23, 34)),
                         ("calc", "40 " + X + " 23", mul22(40, 23)),
                         ("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("calc", "56 " + X + " 21", mul22(56, 21)),
                         ("cmp", "782/728 : + grand ?", 782),
                         ("calc", "5000 " + MOINS + " 920",
                          g.calc_val(5000, MOINS, 920))]
        sp["astuce"] = "Produits partiels !"
        sp["dictee"] = [d(782), d(920), d(3015), d(1700)]
        sp["eval_items"] = [("calc", (23, X, 34)),
                            ("calc", (45, X, 67)),
                            ("calc", (40, X, 23)),
                            ("soroban", 2435),
                            ("calc", (56, X, 21)),
                            ("calc", (205, X, 4)),
                            ("pv", (2, 4, 3, 5)),
                            ("calc", (123, X, 4))]
        sp["eval_ans"] = [mul22(23, 34), mul22(45, 67), mul22(40, 23),
                          2435, mul22(56, 21), 820, 2435, 492]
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
            ("Paquets", "32 classes de 43 chaises. Combien ?",
             "32 classes with 43 chairs. How many?", "chaises",
             mul22(32, 43)),
            ("Zéros", "30 cartons de 56 balles. Combien ?",
             "30 crates of 56 balls. How many?", "balles",
             mul22(30, 56)),
            ("Deux étapes", "23 " + X + " 34, puis " + MOINS + " 82. "
             "Combien ?",
             "23 " + X + " 34, then take 82. How many?", "perles",
             mul22(23, 34) - 82)]
        sp["aides"] = [
            "Aide · Help : 32 " + X + " 43 — 32 " + X + " 40 = 1280, "
            "32 " + X + " 3 = 96 : 1376 · one thousand three hundred "
            "seventy-six.",
            "Aide · Help : 30 " + X + " 56 — 3 " + X + " 56 = 168, "
            "donc 1680 · one thousand six hundred eighty.",
            "Aide · Help : 782 " + MOINS + " 82 = 700 · step by step."]
        sp["defi"] = ("Le plus petit ×2×2 avec 45 et 67 :", "", 2335)
        sp["hw"] = [("calc", (32, X, 43)),
                    ("calc", (60, X, 45)),
                    ("calc", (4623, "+", 1276)),
                    ("calc", (8900, MOINS, 3015)),
                    ("calc", (24, X, 52)),
                    ("calc", (6320, MOINS, 1480)),
                    782, 920]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("60 cartons de 45 balles. Combien ?",
                       "60 crates of 45 balls. How many?", "balles",
                       mul22(60, 45))
        sp["t1"] = "Récite ta technique " + X + "2×2."
        sp["selfcheck"] = [
            ("Je pose une " + X + "2×2.", "I write a 2×2 " + X + "."),
            ("Je garde les zéros.", "I keep the zeros."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 9:
        sp["tag"] = "Module 4 · ÷ posée avancée"
        sp["titre"] = ("÷ posée : 2 chiffres ÷ 1 chiffre",
                       "Written ÷: 2 digits ÷ 1 digit")
        sp["ligne_t"] = ("Révision CM1 : 84 " + DIV + " 7 = 12 — 7 "
                         + X + " 12 = 84. Je pense " + X + ".",
                         "CM1 review: 84 " + DIV + " 7 = 12 — 7 "
                         + X + " 12 = 84. I think " + X + ".")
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
                         ("calc", "95 " + DIV + " 5", divq(95, 5)),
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
            ("Division", "96 mangues en 8 paniers égaux. Chaque panier ?",
             "96 mangoes into 8 equal baskets. Each basket?", "mangues",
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
        sp["hw_pb"] = ("51 billes en 3 parts égales. Chaque part ?",
                       "51 marbles into 3 equal parts. Each part?",
                       "billes", divq(51, 3))
        sp["t1"] = "Partage 2 nombres à 2 chiffres."
        sp["selfcheck"] = [
            ("Je pose une " + DIV + " 2 chiffres.",
             "I write a 2-digit " + DIV + "."),
            ("Je pense à la table de " + X + ".",
             "I think of the " + X + " fact."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 10:
        sp["tag"] = "Module 4 · ÷ posée avancée"
        sp["titre"] = ("÷ avec reste", DIV + " with a remainder")
        sp["ligne_t"] = ("64 " + DIV + " 5 : 5 " + X + " 12 = 60, il "
                         "reste 4 — « 12 r 4 ». Le reste est plus petit "
                         "que 5.",
                         "64 " + DIV + " 5: 5 " + X + " 12 = 60, 4 left "
                         "— \"12 r 4\". The remainder is smaller than "
                         "5.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [12, 4, 64]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Divide. Write quotient and remainder.",
                        "Divise. Écris quotient et reste.")
        sp["b_items"] = ("calc", [(64, DIV + "r", 5),
                                  (47, DIV + "r", 6),
                                  (85, DIV + "r", 4)])
        sp["c_items"] = [("calc", "quotient de 64 " + DIV + " 5", 12),
                         ("calc", "reste de 64 " + DIV + " 5", 4),
                         ("calc", "quotient de 47 " + DIV + " 6", 7),
                         ("calc", "reste de 47 " + DIV + " 6", 5),
                         ("cmp", "64/46 : + grand ?", 64),
                         ("calc", "5 " + X + " 12 + 4", 64)]
        sp["astuce"] = "Le reste < le diviseur."
        sp["dictee"] = [d(12), d(4), d(64), d(7)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Reste", "64 billes en 5 sacs. Combien par sac ? "
             "Combien reste-t-il ?",
             "64 marbles into 5 bags. How many per bag? How many are "
             "left?", "billes", 4),
            ("Reste", "47 mangues en 6 paniers. Combien par panier ? "
             "Et le reste ?",
             "47 mangoes into 6 baskets. How many per basket? And the "
             "leftover?", "mangues", 5),
            ("Deux étapes", "85 " + DIV + " 4 : quotient, puis reste. "
             "Quel reste ?",
             "85 " + DIV + " 4: quotient, then remainder. What is the "
             "remainder?", "perles", 1)]
        sp["aides"] = [
            "Aide · Help : 64 " + DIV + " 5 — 5 " + X + " 12 = 60, reste "
            "4 · four left.",
            "Aide · Help : 47 " + DIV + " 6 — 6 " + X + " 7 = 42, reste "
            "5 · five left.",
            "Aide · Help : 85 " + DIV + " 4 — 4 " + X + " 21 = 84, reste "
            "1 · one left."]
        sp["defi"] = ("Reste de 100 " + DIV + " 7 :", "", 2)
        sp["hw"] = [("calc", (64, DIV + "r", 5)),
                    ("calc", (47, DIV + "r", 6)),
                    ("calc", (85, DIV + "r", 4)),
                    ("calc", (73, DIV + "r", 8)),
                    ("calc", (3450, "+", 1850)),
                    ("calc", (99, DIV + "r", 4)),
                    12, 4]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("64 billes en 5 sacs. Par sac ? Reste ?",
                       "64 marbles into 5 bags. Per bag? Left?",
                       "billes", 4)
        sp["t1"] = "Partage 12 objets en 5 — que reste-t-il ?"
        sp["selfcheck"] = [
            ("Je trouve quotient et reste.",
             "I find quotient and remainder."),
            ("Le reste < le diviseur.",
             "The remainder is smaller."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 11:
        sp["tag"] = "Module 4 · ÷ posée avancée"
        sp["titre"] = ("Le point — ÷ posée et reste",
                       "Check-up — written ÷ and remainders")
        sp["ligne_t"] = ("Révise " + DIV + " posée exacte et " + DIV +
                         " avec reste. 1 point par réponse.",
                         "Review exact written " + DIV + " and " + DIV +
                         " with remainders. 1 point each.")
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
                         ("calc", "reste de 64 " + DIV + " 5", 4),
                         ("calc", "quotient de 47 " + DIV + " 6", 7),
                         ("cmp", "252/225 : + grand ?", 252),
                         ("calc", "5000 " + MOINS + " 900",
                          g.calc_val(5000, MOINS, 900))]
        sp["astuce"] = "Je pense " + X + " !"
        sp["dictee"] = [d(252), d(900), d(76), d(5040)]
        sp["eval_items"] = [("calc", (84, DIV, 7)),
                            ("calc", (639, DIV, 3)),
                            ("calc", (64, DIV + "r", 5)),
                            ("soroban", 2435),
                            ("calc", (96, DIV, 8)),
                            ("calc", (47, DIV + "r", 6)),
                            ("pv", (2, 1, 3)),
                            ("calc", (85, DIV + "r", 4))]
        sp["eval_ans"] = [12, 213, "12 r 4", 2435, 12, "7 r 5", 213,
                          "21 r 1"]
        sp["eval_consg"] = ("Divide (with the remainder where needed) "
                            "or read. Write the answer. 1 point each.",
                            "Divise (avec le reste quand il faut) ou "
                            "lis. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Division", "95 billes en 5 parts égales. Chaque part ?",
             "95 marbles into 5 equal parts. Each part?", "billes",
             divq(95, 5)),
            ("Reste", "73 billes en 8 sacs. Combien par sac ? Et le "
             "reste ?",
             "73 marbles into 8 bags. How many per bag? And the "
             "leftover?", "billes", 1),
            ("Deux étapes", "95 " + DIV + " 5, puis " + X + " 10. "
             "Combien ?",
             "95 " + DIV + " 5, then " + X + " 10. How many?", "perles",
             190)]
        sp["aides"] = [
            "Aide · Help : 84 " + DIV + " 7 — 7 " + X + " 12 = 84, donc "
            "12 · twelve.",
            "Aide · Help : 73 " + DIV + " 8 — 8 " + X + " 9 = 72, reste "
            "1 · one left.",
            "Aide · Help : 95 " + DIV + " 5 = 19, puis 19 " + X +
            " 10 = 190 · step by step."]
        sp["defi"] = ("8100 " + DIV + " 9 :", "", divq(8100, 9))
        sp["hw"] = [("calc", (729, DIV, 9)),
                    ("calc", (95, DIV, 5)),
                    ("calc", (73, DIV + "r", 8)),
                    ("calc", (9999, MOINS, 999)),
                    ("calc", (608, DIV, 8)),
                    ("calc", (99, DIV + "r", 4)),
                    252, 900]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("73 billes en 8 sacs. Par sac ? Reste ?",
                       "73 marbles into 8 bags. Per bag? Left?",
                       "billes", 1)
        sp["t1"] = "Récite ta technique de " + DIV + " posée."
        sp["selfcheck"] = [
            ("Je pose une " + DIV + " exacte.",
             "I write an exact " + DIV + "."),
            ("Je trouve quotient et reste.",
             "I find quotient and remainder."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(1, 12)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CM2", niv=7)


if __name__ == "__main__":
    main()
