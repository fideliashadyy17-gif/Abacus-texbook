#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Modules M1 (S1-2 : passerelle 4 tiges, révision ×2-9 + +/−),
M2 (S3-5 : grands nombres 0-9999, décompositions m/c/d/u, mille) et
M3-M4 (S6-11 : ÷ au boulier — sens du partage, inverse de ×, tables de
division 2-9). Évaluations notées /8 en S2, S5, S8, S11. Le ÷ est
exact (pas de reste avant CM2) ; × posée reste ≤ 2×1 ici, ×3×1 arrive
en M5. Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS, dir3_add, dir3_sub
from build_ce1_m5m8 import c10_add, c10_sub
from build_ce2_m5m8 import divq
import build_kg_m1m2 as g

g.TIGES = 4          # soroban 4 tiges : milliers, centaines, dizaines,
g.LIM = 9999         # unités — grands nombres 0-9999
g.C10 = True         # +/− avec retenues/emprunts visibles tige par tige
g.MUL3 = True        # × posée 3 chiffres × 1 chiffre (M5)


def mul3(a, k):
    """× posée 3 chiffres × 1 chiffre (≤ 9999)."""
    assert 100 <= a <= 999 and 2 <= k <= 9 and a * k <= 9999, (a, k)
    return a * k


def make_spec(S):
    assert 1 <= S <= 11
    BF = {1: 211, 2: 311, 3: 4211, 4: 6311, 5: 5411, 6: 21, 7: 31,
          8: 41, 9: 51, 10: 61, 11: 71}
    HOLES = {1: (2, 5, 8), 2: (1, 6, 9), 3: (0, 4, 7), 4: (2, 6, 9),
             5: (1, 3, 8), 6: (0, 5, 8), 7: (2, 4, 7), 8: (1, 5, 9),
             9: (0, 4, 8), 10: (2, 6, 9), 11: (1, 3, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    X = "\u00d7"
    DIV = "\u00f7"

    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le soroban à quatre tiges",
                       "The four-rod soroban")
        sp["ligne_t"] = ("4 tiges : milliers, centaines, dizaines, "
                         "unités — 2435 = 2000 + 400 + 30 + 5. Et on "
                         "révise " + X + "2-9 !",
                         "4 rods: thousands, hundreds, tens, ones — "
                         "2435 = 2000 + 400 + 30 + 5. And review "
                         + X + "2-9!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [2435, 3050, 1216]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [3200, 741, 506])
        sp["c_items"] = [("calc", "6 " + X + " 7", 42),
                         ("calc", "1230 + 2450", 3680),
                         ("cmp", "680/860 : + grand ?", 860),
                         ("calc", "3050 " + MOINS + " 50",
                          g.calc_val(3050, MOINS, 50)),
                         ("calc", "8 " + X + " 9", 72),
                         ("calc", "1216 " + MOINS + " 1000",
                          g.calc_val(1216, MOINS, 1000))]
        sp["astuce"] = "Milliers d'abord."
        sp["dictee"] = [d(2435), d(3050), d(1216), d(987)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "1230 billes et 2450 billes. Combien ?",
             "1230 marbles and 2450 marbles. How many?", "billes",
             g.calc_val(1230, "+", 2450)),
            ("Monnaie", "5000 FCFA. On dépense 4500 FCFA. Combien "
             "reste-t-il ?",
             "5000 FCFA. Spend 4500 FCFA. How much is left?", "FCFA",
             g.calc_val(5000, MOINS, 4500)),
            ("Retrait", "3050 billes. On enlève 1000. Combien ?",
             "3050 marbles. Take away 1000. How many?", "billes",
             g.calc_val(3050, MOINS, 1000))]
        sp["aides"] = [
            "Aide · Help : 1230 + 2450 — tige par tige : 3000, puis "
            "600, puis 80 · three thousand six hundred eighty.",
            "Aide · Help : 5000 − 4500 = 500 FCFA · five hundred.",
            "Aide · Help : 3050 − 1000 — le millier s'en va : 2050 · "
            "two thousand fifty."]
        sp["defi"] = ("6 " + X + " 7, puis " + X + " 10 :", "", 420)
        sp["hw"] = [("calc", (7, X, 8)), ("calc", (9, X, 6)),
                    ("calc", (1230, "+", 2000)),
                    ("calc", (3500, MOINS, 500)),
                    ("calc", (6, X, 9)),
                    ("calc", (2100, MOINS, 100)),
                    2435, 1216]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("1230 billes et 2000 billes. Combien ?",
                       "1230 marbles and 2000 marbles. How many?",
                       "billes", g.calc_val(1230, "+", 2000))
        sp["t1"] = "Compte de 1000 à 2000, de 100 en 100."
        sp["selfcheck"] = [
            ("Je lis un nombre à 4 chiffres.",
             "I can read a 4-digit number."),
            ("Je nomme milliers, centaines, dizaines, unités.",
             "I name thousands, hundreds, tens, ones."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le point — révisions", "Check-up — review")
        sp["ligne_t"] = ("Révise lecture 0-9999, +, −, ×2-9, ÷. 1 "
                         "point par réponse.",
                         "Review reading 0-9999, +, −, ×2-9, ÷. 1 "
                         "point each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [1430, 2007, 680]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [4075, 2650, 91])
        sp["c_items"] = [("calc", "3000 + 600", g.calc_val(3000, "+", 600)),
                         ("cmp", "940/890 : + grand ?", 940),
                         ("calc", "7 " + X + " 8", 56),
                         ("calc", "1000 + 80", g.calc_val(1000, "+", 80)),
                         ("cmp", "209/290 : + petit ?", 209),
                         ("calc", "4000 " + MOINS + " 1000",
                          g.calc_val(4000, MOINS, 1000))]
        sp["astuce"] = "Tout ce que je sais !"
        sp["dictee"] = [d(4830), d(2600), d(91), d(7008)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (1230, "+", 2450)),
                            ("calc", (7, X, 8)),
                            ("pv", (1, 4, 2)),
                            ("soroban", 3050),
                            ("calc", (3000, MOINS, 1000)),
                            ("calc", (6, X, 9)),
                            ("soroban", 1216)]
        sp["eval_ans"] = [2435, 3680, 56, 142, 3050, 2000, 54, 1216]
        sp["eval_consg"] = ("Read, calculate or decompose. Write the "
                            "answer. 1 point each.",
                            "Lis, calcule ou décompose. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "1320 billes et 2040 billes. Combien ?",
             "1320 marbles and 2040 marbles. How many?", "billes",
             g.calc_val(1320, "+", 2040)),
            ("Monnaie", "95 FCFA. On dépense 6 FCFA. Combien reste-t-il "
             "?",
             "95 FCFA. Spend 6 FCFA. How much is left?", "FCFA",
             g.calc_val(95, MOINS, 6)),
            ("Deux étapes", "3400 − 400, puis − 1000. Combien ?",
             "3400 take 400, then take 1000. How many?", "perles",
             2000)]
        sp["aides"] = [
            "Aide · Help : 1320 + 2040 — tige par tige · three thousand "
            "three hundred sixty.",
            "Aide · Help : 95 − 6 : échange 1 dizaine — 89 · "
            "eighty-nine.",
            "Aide · Help : 3400 − 400 = 3000, puis 3000 − 1000 = 2000 · "
            "step by step."]
        sp["defi"] = ("8 milliers et 5 unités :", "", 8005)
        sp["hw"] = [("calc", c10_add(65, 8)),
                    ("calc", dir3_sub(569, 235)),
                    ("calc", (9, X, 7)),
                    ("calc", c10_sub(63, 9)),
                    ("calc", (2400, "+", 1300)),
                    ("calc", (88, MOINS, 42)),
                    4830, 2600]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3 milliers et 2 dizaines de perles. Combien ?",
                       "3 thousands and 2 tens of beads. How many?",
                       "perles", 3020)
        sp["t1"] = "Récite les tables ×2 à ×9."
        sp["selfcheck"] = [
            ("Je sais tout réviser.", "I can review it all."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 3:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Les grands nombres", "The big numbers")
        sp["ligne_t"] = ("Jusqu'à 9999 au boulier — et au-delà à voix "
                         "haute : 10 000 = dix mille ! La bande "
                         "continue.",
                         "Up to 9999 on the abacus — and beyond out "
                         "loud: 10,000 = ten thousand! The band goes "
                         "on.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [4215, 5000, 6320]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [4211, 5006, 6320])
        sp["c_items"] = [("calc", "4000 + 215", g.calc_val(4000, "+", 215)),
                         ("calc", "6320 " + MOINS + " 320",
                          g.calc_val(6320, MOINS, 320)),
                         ("cmp", "415/451 : + petit ?", 415),
                         ("calc", "10 " + X + " 1000", 10000),
                         ("cmp", "500/600 : + grand ?", 600),
                         ("calc", "9990 + 9", g.calc_val(9990, "+", 9))]
        sp["astuce"] = "Milliers, puis centaines."
        sp["dictee"] = [d(4215), d(5000), d(6320), d(10000)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Grands nombres", "10 groupes de 1000 billes. Combien ?",
             "10 groups of 1000 marbles. How many?", "billes", 10000),
            ("Monnaie", "5000 FCFA et 1320 FCFA. Combien ?",
             "5000 FCFA and 1320 FCFA. How much?", "FCFA",
             g.calc_val(5000, "+", 1320)),
            ("Deux étapes", "4215 − 4000, puis + 1000. Combien ?",
             "4215 take 4000, then add 1000. How many?", "perles",
             1215)]
        sp["aides"] = [
            "Aide · Help : 10 " + X + " 1000 = 10 000 — dix mille · ten "
            "thousand.",
            "Aide · Help : 5000 + 1320 = 6320 · six thousand three "
            "hundred twenty.",
            "Aide · Help : 4215 − 4000 = 215, puis 215 + 1000 = 1215 · "
            "step by step."]
        sp["defi"] = ("Le nombre après 9999 :", "", 10000)
        sp["hw"] = [("calc", (4211, "+", 100)),
                    ("calc", (6320, MOINS, 300)),
                    ("calc", (3000, "+", 6000)),
                    ("calc", (5000, MOINS, 4000)),
                    ("calc", (2450, "+", 2350)),
                    ("calc", (9990, MOINS, 90)),
                    4215, 6320]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("6 groupes de 500 billes. Combien ?",
                       "6 groups of 500 marbles. How many?", "billes",
                       3000)
        sp["t1"] = "Compte de 1000 en 1000 jusqu'à 10 000."
        sp["selfcheck"] = [
            ("Je lis les grands nombres.", "I can read big numbers."),
            ("Je compte jusqu'à 10 000.", "I can count to 10,000."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 4:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Valeur des chiffres", "Place value")
        sp["ligne_t"] = ("2435 = 2m + 4c + 3d + 5u. Le rang décide : le "
                         "zéro garde la place (3050).",
                         "2435 = 2t + 4h + 3t + 5o. Place decides: zero "
                         "keeps the spot (3050).")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [2435, 3050, 7408]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Decompose: thousands, hundreds, tens, ones.",
                        "Décompose : milliers, centaines, dizaines, "
                        "unités.")
        sp["b_items"] = ("pv", [(2, 4, 3, 5), (3, 0, 5, 0), (7, 4, 0, 8)])
        sp["c_items"] = [("calc", "2000 + 400", g.calc_val(2000, "+", 400)),
                         ("calc", "2400 + 35", g.calc_val(2400, "+", 35)),
                         ("calc", "7408 " + MOINS + " 7000",
                          g.calc_val(7408, MOINS, 7000)),
                         ("cmp", "305/350 : + petit ?", 305),
                         ("calc", "6000 + 408", g.calc_val(6000, "+", 408)),
                         ("calc", "9999 " + MOINS + " 9000",
                          g.calc_val(9999, MOINS, 9000))]
        sp["astuce"] = "Le rang décide."
        sp["dictee"] = [d(2435), d(3050), d(7408), d(9009)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "4 milliers et 5 dizaines de billes. Combien ?",
             "4 thousands and 5 tens of marbles. How many?", "billes",
             4050),
            ("Valeur", "2 milliers + 3 milliers de perles. Combien ?",
             "2 thousands + 3 thousands of beads. How many?", "perles",
             5000),
            ("Deux étapes", "9999 − 9000, puis + 50. Combien ?",
             "9999 take 9000, then add 50. How many?", "perles", 1049)]
        sp["aides"] = [
            "Aide · Help : 4 milliers = 4000, 5 dizaines = 50 — 4050 · "
            "four thousand fifty.",
            "Aide · Help : 2 milliers + 3 milliers = 5 milliers = 5000 · "
            "five thousand.",
            "Aide · Help : 9999 − 9000 = 999, puis 999 + 50 = 1049 · "
            "step by step."]
        sp["defi"] = ("5 milliers, 2 centaines et 3 unités :", "", 5203)
        sp["hw"] = [("calc", (6000, "+", 350)),
                    ("calc", (7408, MOINS, 7000)),
                    ("pv", (3, 5, 0, 2)) if False else
                    ("calc", (3050, MOINS, 3000)),
                    ("calc", (4211, MOINS, 4000)),
                    ("calc", (9999, MOINS, 999)),
                    ("calc", (2500, "+", 149)),
                    2435, 7408]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("4 milliers et 5 dizaines de perles. Combien ?",
                       "4 thousands and 5 tens of beads. How many?",
                       "perles", 4050)
        sp["t1"] = "Décompose 4 grands nombres."
        sp["selfcheck"] = [
            ("Je décompose 0-9999.", "I can decompose 0-9999."),
            ("Je garde le zéro à sa place.", "I keep zero in place."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 5:
        sp["tag"] = "Module 2 · Grands nombres"
        sp["titre"] = ("Le point — les grands nombres",
                       "Check-up — the big numbers")
        sp["ligne_t"] = ("Révise lire, comparer et décomposer 0-9999. 1 "
                         "point par réponse.",
                         "Review reading, comparing and decomposing "
                         "0-9999. 1 point each.")
        sp["cons_A"] = ("Review the big numbers: abacuses, then the "
                        "band.",
                        "Révise les grands nombres : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [7050, 6092, 5600]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [9999, 6092, 9900])
        sp["c_items"] = [("calc", "9900 " + MOINS + " 900",
                          g.calc_val(9900, MOINS, 900)),
                         ("calc", "8900 " + MOINS + " 1000",
                          g.calc_val(8900, MOINS, 1000)),
                         ("calc", "10 " + X + " 900", 9000),
                         ("cmp", "705/750 : + petit ?", 705),
                         ("calc", "5000 + 600", g.calc_val(5000, "+", 600)),
                         ("calc", "9999 " + MOINS + " 900",
                          g.calc_val(9999, MOINS, 900))]
        sp["astuce"] = "Le rang décide !"
        sp["dictee"] = [d(5005), d(7050), d(6092), d(9900)]
        sp["eval_items"] = [("soroban", 9999),
                            ("calc", (9900, MOINS, 900)),
                            ("pv", (7, 0, 5)),
                            ("soroban", 6092),
                            ("calc", (8900, MOINS, 1000)),
                            ("pv", (5, 6, 0)),
                            ("calc", (5000, "+", 600)),
                            ("soroban", 9900)]
        sp["eval_ans"] = [9999, 9000, 705, 6092, 7900, 560, 5600, 9900]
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
            ("Monnaie", "9999 FCFA. On dépense 9000 FCFA. Combien ?",
             "9999 FCFA. Spend 9000 FCFA. How much is left?", "FCFA",
             g.calc_val(9999, MOINS, 9000)),
            ("Deux étapes", "7050 − 7000, puis + 1000. Combien ?",
             "7050 take 7000, then add 1000. How many?", "perles",
             1050)]
        sp["aides"] = [
            "Aide · Help : 8 milliers = 8000, 9 dizaines = 90 — 8090 · "
            "eight thousand ninety.",
            "Aide · Help : 9999 − 9000 = 999 · nine hundred ninety-nine.",
            "Aide · Help : 7050 − 7000 = 50, puis 50 + 1000 = 1050 · "
            "step by step."]
        sp["defi"] = ("10 milliers :", "", 10000)
        sp["hw"] = [("calc", (7600, "+", 1300)),
                    ("calc", (9999, MOINS, 999)),
                    ("calc", (2000, "+", 4000)),
                    ("calc", (8000, MOINS, 7000)),
                    ("calc", (5000, "+", 3800)),
                    ("calc", (9999, MOINS, 5000)),
                    7050, 8090]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("8 milliers et 9 dizaines de perles. Combien ?",
                       "8 thousands and 9 tens of beads. How many?",
                       "perles", 8090)
        sp["t1"] = "Compare 3 grands nombres."
        sp["selfcheck"] = [
            ("Je lis 0-9999.", "I can read 0-9999."),
            ("Je décompose et compare.", "I decompose and compare."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 6:
        sp["tag"] = "Module 3 · Division ÷2-9 (sens)"
        sp["titre"] = ("Le sens de " + DIV + " — partage égal",
                       "The meaning of " + DIV + " — equal sharing")
        sp["ligne_t"] = ("Au boulier : 12 en 2 parts — je distribue 1 "
                         "par 1 : 6. Le " + DIV + " partage.",
                         "On the abacus: 12 into 2 parts — share 1 by "
                         "1: 6. " + DIV + " shares.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [6, 4, 3]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Share equally. Write the answer.",
                        "Partage également. Écris la réponse.")
        sp["b_items"] = ("calc", [(12, DIV, 2), (20, DIV, 5),
                                  (15, DIV, 3)])
        sp["c_items"] = [("calc", "8 " + DIV + " 2", divq(8, 2)),
                         ("calc", "18 " + DIV + " 3", divq(18, 3)),
                         ("calc", "14 " + DIV + " 2", divq(14, 2)),
                         ("calc", "25 " + DIV + " 5", divq(25, 5)),
                         ("cmp", "6/3 : + grand ?", 6),
                         ("calc", "3 " + X + " 7", 21)]
        sp["astuce"] = "Le " + DIV + " partage."
        sp["dictee"] = [d(12), d(6), d(20), d(5)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Partage", "12 billes en 2 parts égales. Chaque part ?",
             "12 marbles into 2 equal parts. Each part?", "billes",
             divq(12, 2)),
            ("Partage", "20 billes en 5 parts égales. Chaque part ?",
             "20 marbles into 5 equal parts. Each part?", "billes",
             divq(20, 5)),
            ("Deux étapes", "18 " + DIV + " 3, puis + 1000. Combien ?",
             "18 " + DIV + " 3, then add 1000. How many?", "perles",
             1006)]
        sp["aides"] = [
            "Aide · Help : 12 en 2 parts — distribue 1 par 1 : 6 et 6 · "
            "six.",
            "Aide · Help : 20 en 5 parts — 5 " + X + " 4 = 20, donc 4 · "
            "four.",
            "Aide · Help : 18 " + DIV + " 3 = 6, puis 6 + 1000 = 1006 · "
            "step by step."]
        sp["defi"] = ("20 " + DIV + " 4 :", "", divq(20, 4))
        sp["hw"] = [("calc", (10, DIV, 2)), ("calc", (15, DIV, 3)),
                    ("calc", (16, DIV, 2)), ("calc", (20, DIV, 4)),
                    ("calc", (2, X, 9)), ("calc", (9, DIV, 3)),
                    12, 6]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("18 billes en 3 parts égales. Chaque part ?",
                       "18 marbles into 3 equal parts. Each part?",
                       "billes", divq(18, 3))
        sp["t1"] = "Partage 12 objets en 2, puis en 3."
        sp["selfcheck"] = [
            ("Je partage en parts égales.", "I share equally."),
            ("Je distribue 1 par 1.", "I share 1 by 1."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 7:
        sp["tag"] = "Module 3 · Division ÷2-9 (sens)"
        sp["titre"] = (DIV + " — l'inverse de " + X,
                       DIV + " — the inverse of " + X)
        sp["ligne_t"] = ("6 " + X + " 2 = 12, donc 12 " + DIV + " 2 = "
                         "6 ! Chaque division cache une multiplication.",
                         "6 " + X + " 2 = 12, so 12 " + DIV + " 2 = 6! "
                         "Every division hides a multiplication.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [9, 5, 8]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Share equally. Write the answer.",
                        "Partage également. Écris la réponse.")
        sp["b_items"] = ("calc", [(42, DIV, 6), (56, DIV, 8),
                                  (63, DIV, 9)])
        sp["c_items"] = [("calc", "27 " + DIV + " 3", divq(27, 3)),
                         ("calc", "45 " + DIV + " 9", divq(45, 9)),
                         ("calc", "16 " + DIV + " 4", divq(16, 4)),
                         ("calc", "6 " + X + " 4", 24),
                         ("cmp", "9/8 : + grand ?", 9),
                         ("calc", "5 " + X + " 8", 40)]
        sp["astuce"] = "Le " + DIV + " pense " + X + "."
        sp["dictee"] = [d(42), d(7), d(56), d(8)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Partage", "42 billes en 6 parts égales. Chaque part ?",
             "42 marbles into 6 equal parts. Each part?", "billes",
             divq(42, 6)),
            ("Partage", "56 billes en 8 parts égales. Chaque part ?",
             "56 marbles into 8 equal parts. Each part?", "billes",
             divq(56, 8)),
            ("Deux étapes", "63 " + DIV + " 9, puis " + X + " 3. "
             "Combien ?",
             "63 " + DIV + " 9, then " + X + " 3. How many?", "perles",
             21)]
        sp["aides"] = [
            "Aide · Help : 42 " + DIV + " 6 — 6 " + X + " 7 = 42, donc "
            "7 · seven.",
            "Aide · Help : 56 " + DIV + " 8 — 8 " + X + " 7 = 56, donc "
            "7 · seven.",
            "Aide · Help : 63 " + DIV + " 9 = 7, puis 7 " + X + " 3 = "
            "21 · step by step."]
        sp["defi"] = ("72 " + DIV + " 8 :", "", divq(72, 8))
        sp["hw"] = [("calc", (36, DIV, 6)), ("calc", (14, DIV, 7)),
                    ("calc", (18, DIV, 2)), ("calc", (25, DIV, 5)),
                    ("calc", (3, X, 9)), ("calc", (50, DIV, 5)),
                    42, 7]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("54 billes en 9 parts égales. Chaque part ?",
                       "54 marbles into 9 equal parts. Each part?",
                       "billes", divq(54, 9))
        sp["t1"] = "Récite un " + X + " et son " + DIV + "."
        sp["selfcheck"] = [
            ("Je passe de " + X + " à " + DIV + ".",
             "I switch between " + X + " and " + DIV + "."),
            ("Je nomme l'inverse.", "I name the inverse."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 8:
        sp["tag"] = "Module 3 · Division ÷2-9 (sens)"
        sp["titre"] = ("Le point — le sens de " + DIV,
                       "Check-up — the meaning of " + DIV)
        sp["ligne_t"] = ("Révise partages et inverses ÷2-9. 1 point par "
                         "réponse.",
                         "Review sharing and inverses ÷2-9. 1 point "
                         "each.")
        sp["cons_A"] = ("Review sharing: abacuses, then the band.",
                        "Révise les partages : bouliers, puis bande.")
        sp["a_sor"] = [24, 12, 40]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 12, 3400])
        sp["c_items"] = [("calc", "27 " + DIV + " 3", divq(27, 3)),
                         ("calc", "45 " + DIV + " 9", divq(45, 9)),
                         ("calc", "16 " + DIV + " 4", divq(16, 4)),
                         ("calc", "6 " + X + " 4", 24),
                         ("cmp", "24/12 : + grand ?", 24),
                         ("calc", "5 " + X + " 8", 40)]
        sp["astuce"] = "Le " + DIV + " partage !"
        sp["dictee"] = [d(24), d(6), d(9), d(40)]
        sp["eval_items"] = [("calc", (12, DIV, 2)),
                            ("calc", (6, X, 4)),
                            ("calc", (27, DIV, 3)),
                            ("soroban", 2435),
                            ("calc", (45, DIV, 9)),
                            ("pv", (2, 4, 0)),
                            ("calc", (56, DIV, 8)),
                            ("calc", (5, X, 8))]
        sp["eval_ans"] = [6, 24, 9, 2435, 5, 240, 7, 40]
        sp["eval_consg"] = ("Share, multiply or read. Write the "
                            "answer. 1 point each.",
                            "Partage, multiplie ou lis. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Partage", "24 billes en 6 parts égales. Chaque part ?",
             "24 marbles into 6 equal parts. Each part?", "billes",
             divq(24, 6)),
            ("Partage", "40 billes en 5 parts égales. Chaque part ?",
             "40 marbles into 5 equal parts. Each part?", "billes",
             divq(40, 5)),
            ("Deux étapes", "45 " + DIV + " 9, puis + 1000. Combien ?",
             "45 " + DIV + " 9, then add 1000. How many?", "perles",
             1005)]
        sp["aides"] = [
            "Aide · Help : 24 " + DIV + " 6 — 6 " + X + " 4 = 24, donc "
            "4 · four.",
            "Aide · Help : 40 " + DIV + " 5 — 5 " + X + " 8 = 40, donc "
            "8 · eight.",
            "Aide · Help : 45 " + DIV + " 9 = 5, puis 5 + 1000 = 1005 · "
            "step by step."]
        sp["defi"] = ("18 " + DIV + " 6 :", "", divq(18, 6))
        sp["hw"] = [("calc", (36, DIV, 6)), ("calc", (14, DIV, 7)),
                    ("calc", (18, DIV, 2)), ("calc", (25, DIV, 5)),
                    ("calc", (3, X, 9)), ("calc", (50, DIV, 5)),
                    24, 12]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("27 billes en 9 parts égales. Chaque part ?",
                       "27 marbles into 9 equal parts. Each part?",
                       "billes", divq(27, 9))
        sp["t1"] = "Partage 24 objets en 6 parts."
        sp["selfcheck"] = [
            ("Je partage en parts égales.", "I share equally."),
            ("Je pense à l'inverse " + X + ".",
             "I think of the inverse " + X + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 9:
        sp["tag"] = "Module 4 · ÷2-9 tables"
        sp["titre"] = ("Tables de division 2-5",
                       "Division facts 2-5")
        sp["ligne_t"] = ("Tables de ÷ : 10 " + DIV + " 2 = 5, 15 "
                         + DIV + " 3 = 5… Je connais " + X + ", je "
                         "connais " + DIV + ".",
                         "Division facts: 10 " + DIV + " 2 = 5, 15 "
                         + DIV + " 3 = 5… I know " + X + ", I know "
                         + DIV + ".")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5, 4, 25]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Divide. Write the answer.",
                        "Divise. Écris la réponse.")
        sp["b_items"] = ("calc", [(10, DIV, 2), (15, DIV, 3),
                                  (20, DIV, 5)])
        sp["c_items"] = [("calc", "12 " + DIV + " 2", divq(12, 2)),
                         ("calc", "15 " + DIV + " 5", divq(15, 5)),
                         ("calc", "14 " + DIV + " 2", divq(14, 2)),
                         ("calc", "18 " + DIV + " 3", divq(18, 3)),
                         ("cmp", "5/4 : + grand ?", 5),
                         ("calc", "4 " + X + " 5", 20)]
        sp["astuce"] = "De 2 en 2, de 5 en 5."
        sp["dictee"] = [d(5), d(10), d(4), d(20)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Division", "10 billes en 2 parts égales. Chaque part ?",
             "10 marbles into 2 equal parts. Each part?", "billes",
             divq(10, 2)),
            ("Division", "20 billes en 4 parts égales. Chaque part ?",
             "20 marbles into 4 equal parts. Each part?", "billes",
             divq(20, 4)),
            ("Deux étapes", "15 " + DIV + " 3, puis " + X + " 10. "
             "Combien ?",
             "15 " + DIV + " 3, then " + X + " 10. How many?", "perles",
             50)]
        sp["aides"] = [
            "Aide · Help : 10 " + DIV + " 2 — 2 " + X + " 5 = 10, donc "
            "5 · five.",
            "Aide · Help : 20 " + DIV + " 4 — 4 " + X + " 5 = 20, donc "
            "5 · five.",
            "Aide · Help : 15 " + DIV + " 3 = 5, puis 5 " + X + " 10 = "
            "50 · step by step."]
        sp["defi"] = ("25 " + DIV + " 5 :", "", divq(25, 5))
        sp["hw"] = [("calc", (10, DIV, 5)), ("calc", (12, DIV, 3)),
                    ("calc", (16, DIV, 4)), ("calc", (14, DIV, 2)),
                    ("calc", (5, X, 4)), ("calc", (18, DIV, 2)),
                    5, 4]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("30 billes en 5 parts égales. Chaque part ?",
                       "30 marbles into 5 equal parts. Each part?",
                       "billes", divq(30, 5))
        sp["t1"] = "Récite les tables de ÷2 à ÷5."
        sp["selfcheck"] = [
            ("Je connais les tables de ÷2-5.",
             "I know division facts 2-5."),
            ("Je passe de " + X + " à " + DIV + ".",
             "I switch between " + X + " and " + DIV + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 10:
        sp["tag"] = "Module 4 · ÷2-9 tables"
        sp["titre"] = ("Tables de division 6-9",
                       "Division facts 6-9")
        sp["ligne_t"] = ("Tables de ÷ : 42 " + DIV + " 6 = 7, 56 "
                         + DIV + " 8 = 7, 63 " + DIV + " 9 = 7… + "
                         "révision ÷2-5.",
                         "Division facts: 42 " + DIV + " 6 = 7, 56 "
                         + DIV + " 8 = 7, 63 " + DIV + " 9 = 7… plus "
                         "÷2-5 in review.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [7, 6, 42]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Divide. Write the answer.",
                        "Divise. Écris la réponse.")
        sp["b_items"] = ("calc", [(42, DIV, 6), (56, DIV, 8),
                                  (63, DIV, 9)])
        sp["c_items"] = [("calc", "54 " + DIV + " 6", divq(54, 6)),
                         ("calc", "49 " + DIV + " 7", divq(49, 7)),
                         ("calc", "72 " + DIV + " 8", divq(72, 8)),
                         ("calc", "36 " + DIV + " 9", divq(36, 9)),
                         ("cmp", "7/6 : + grand ?", 7),
                         ("calc", "7 " + X + " 6", 42)]
        sp["astuce"] = "De 6 en 6, de 9 en 9."
        sp["dictee"] = [d(7), d(42), d(8), d(56)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Division", "54 billes en 6 parts égales. Chaque part ?",
             "54 marbles into 6 equal parts. Each part?", "billes",
             divq(54, 6)),
            ("Division", "72 billes en 8 parts égales. Chaque part ?",
             "72 marbles into 8 equal parts. Each part?", "billes",
             divq(72, 8)),
            ("Deux étapes", "63 " + DIV + " 9, puis " + X + " 100. "
             "Combien ?",
             "63 " + DIV + " 9, then " + X + " 100. How many?", "perles",
             700)]
        sp["aides"] = [
            "Aide · Help : 54 " + DIV + " 6 — 6 " + X + " 9 = 54, donc "
            "9 · nine.",
            "Aide · Help : 72 " + DIV + " 8 — 8 " + X + " 9 = 72, donc "
            "9 · nine.",
            "Aide · Help : 63 " + DIV + " 9 = 7, puis 7 " + X + " 100 = "
            "700 · step by step."]
        sp["defi"] = ("81 " + DIV + " 9 :", "", divq(81, 9))
        sp["hw"] = [("calc", (42, DIV, 7)), ("calc", (54, DIV, 9)),
                    ("calc", (64, DIV, 8)), ("calc", (45, DIV, 9)),
                    ("calc", (8, X, 7)), ("calc", (28, DIV, 4)),
                    7, 6]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("63 billes en 9 parts égales. Chaque part ?",
                       "63 marbles into 9 equal parts. Each part?",
                       "billes", divq(63, 9))
        sp["t1"] = "Récite les tables de ÷6 à ÷9."
        sp["selfcheck"] = [
            ("Je connais les tables de ÷6-9.",
             "I know division facts 6-9."),
            ("Je garde ÷2-5.", "I keep ÷2-5."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 11:
        sp["tag"] = "Module 4 · ÷2-9 tables"
        sp["titre"] = ("Le point — les tables de " + DIV,
                       "Check-up — division facts")
        sp["ligne_t"] = ("Révise les tables de ÷2 à ÷9. 1 point par "
                         "réponse.",
                         "Review division facts ÷2 to ÷9. 1 point "
                         "each.")
        sp["cons_A"] = ("Review division facts: abacuses, then the "
                        "band.",
                        "Révise les tables de division : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [36, 72, 3400]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 36, 5040])
        sp["c_items"] = [("calc", "54 " + DIV + " 6", divq(54, 6)),
                         ("calc", "49 " + DIV + " 7", divq(49, 7)),
                         ("calc", "72 " + DIV + " 8", divq(72, 8)),
                         ("calc", "36 " + DIV + " 4", divq(36, 4)),
                         ("cmp", "72/49 : + grand ?", 72),
                         ("calc", "8 " + X + " 9", 72)]
        sp["astuce"] = "Toutes les tables de " + DIV + " !"
        sp["dictee"] = [d(36), d(9), d(72), d(8)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (12, DIV, 2)),
                            ("calc", (15, DIV, 3)),
                            ("calc", (42, DIV, 6)),
                            ("soroban", 3050),
                            ("calc", (56, DIV, 8)),
                            ("calc", (63, DIV, 9)),
                            ("calc", (6, X, 7))]
        sp["eval_ans"] = [2435, 6, 5, 7, 3050, 7, 7, 42]
        sp["eval_consg"] = ("Divide, multiply or read. Write the "
                            "answer. 1 point each.",
                            "Divise, multiplie ou lis. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Division", "36 billes en 4 parts égales. Chaque part ?",
             "36 marbles into 4 equal parts. Each part?", "billes",
             divq(36, 4)),
            ("Division", "54 billes en 9 parts égales. Chaque part ?",
             "54 marbles into 9 equal parts. Each part?", "billes",
             divq(54, 9)),
            ("Deux étapes", "81 " + DIV + " 9, puis " + X + " 100. "
             "Combien ?",
             "81 " + DIV + " 9, then " + X + " 100. How many?", "perles",
             900)]
        sp["aides"] = [
            "Aide · Help : 36 " + DIV + " 4 — 4 " + X + " 9 = 36, donc "
            "9 · nine.",
            "Aide · Help : 54 " + DIV + " 9 — 9 " + X + " 6 = 54, donc "
            "6 · six.",
            "Aide · Help : 81 " + DIV + " 9 = 9, puis 9 " + X + " 100 = "
            "900 · step by step."]
        sp["defi"] = ("96 " + DIV + " 8 :", "", divq(96, 8))
        sp["hw"] = [("calc", (48, DIV, 6)), ("calc", (27, DIV, 3)),
                    ("calc", (64, DIV, 8)), ("calc", (35, DIV, 5)),
                    ("calc", (7, X, 8)), ("calc", (54, DIV, 6)),
                    36, 72]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("96 billes en 8 parts égales. Chaque part ?",
                       "96 marbles into 8 equal parts. Each part?",
                       "billes", divq(96, 8))
        sp["t1"] = "Récite toutes les tables de " + DIV + "."
        sp["selfcheck"] = [
            ("Je connais toutes les tables de " + DIV + ".",
             "I know all the division facts."),
            ("Je réponds vite.", "I answer fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(1, 12)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CM1", niv=6)


if __name__ == "__main__":
    main()
