#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M5 (S12-14 : addition et soustraction posées sur les
grands nombres, retenues et emprunts), M6 (S15-17 : fractions d ≤ 12 —
prendre « N/D de M », additionner et soustraire des fractions de même
dénominateur), M7 (S18-20 : longueurs et périmètre, masses et
contenances, monnaie FCFA) et M8 (S21-23 : j'écoute — nombres à 3-4
chiffres et opérations dictées, reste compris). Évaluations notées /8
en S14, S17, S20, S23. Le boulier reste à 4 tiges (0-9999). Chaque
réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS
from build_ce2_m5m8 import divq
from build_cm1_m5m8 import mul3
from build_cm2_m1m4 import mul22, divr, X, DIV
import build_kg_m1m2 as g

g.TIGES = 4          # soroban 4 tiges : 0-9999
g.LIM = 9999
g.C10 = True
g.MUL3 = True        # × posée 3 chiffres × 1 chiffre (révision CM1)
g.MUL22 = True       # × posée 2 chiffres × 2 chiffres (révision CM2)


def frac_de(nd, m):
    """« N/D de M » — d ≤ 12, M multiple de d."""
    n_s, d_s = nd.split("/")
    n_i, d_i = int(n_s), int(d_s)
    assert 1 <= n_i < d_i <= 12 and m % d_i == 0 and m > 0, (nd, m)
    return m * n_i // d_i


def frac_add(a, b, d):
    """N/D + N'/D (même dénominateur) — renvoie « s/D »."""
    assert 1 <= a <= d and 1 <= b <= d and a + b <= d and d <= 12, \
        (a, b, d)
    return f"{a + b}/{d}"


def frac_sub(a, b, d):
    """N/D − N'/D (même dénominateur) — renvoie « s/D »."""
    assert 1 <= b < a <= d and d <= 12, (a, b, d)
    return f"{a - b}/{d}"


def make_spec(S):
    assert 12 <= S <= 23
    BF = {12: 3411, 13: 3511, 14: 3611, 15: 3711, 16: 3811, 17: 3911,
          18: 4011, 19: 4111, 20: 4211, 21: 4311, 22: 4411, 23: 4511}
    HOLES = {12: (1, 5, 9), 13: (0, 4, 8), 14: (2, 6, 9), 15: (1, 3, 7),
             16: (0, 5, 8), 17: (2, 4, 7), 18: (1, 5, 9), 19: (0, 4, 8),
             20: (2, 6, 9), 21: (1, 3, 7), 22: (0, 5, 8), 23: (2, 4, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)

    if S == 12:
        sp["tag"] = "Module 5 · + grands nombres"
        sp["titre"] = ("Addition posée : grands nombres",
                       "Written +: big numbers")
        sp["ligne_t"] = ("3450 + 1850 : unités d'abord, je retiens — "
                         "5300. Le boulier vérifie.",
                         "3450 + 1850: ones first, carry — 5300. The "
                         "abacus checks.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5300, 5899, 6600]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [5300, 5899, 6600])
        sp["c_items"] = [("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("calc", "4623 + 1276",
                          g.calc_val(4623, "+", 1276)),
                         ("calc", "2605 + 3995",
                          g.calc_val(2605, "+", 3995)),
                         ("calc", "1230 + 2450",
                          g.calc_val(1230, "+", 2450)),
                         ("cmp", "415/451 : + grand ?", 451),
                         ("calc", "moitié de 5300", 2650)]
        sp["astuce"] = "Unités d'abord, je retiens."
        sp["dictee"] = [d(5300), d(1850), d(5899), d(2450)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Total", "1250 FCFA et 2300 FCFA. En tout ?",
             "1250 FCFA and 2300 FCFA. In all?", "FCFA",
             g.calc_val(1250, "+", 2300)),
            ("Total", "2605 billes et 3995 billes. Combien ?",
             "2605 marbles and 3995 marbles. How many?", "billes",
             g.calc_val(2605, "+", 3995)),
            ("Deux étapes", "4623 + 1276, puis " + MOINS + " 1000. "
             "Combien ?",
             "4623 + 1276, then take 1000. How many?", "perles",
             g.calc_val(4623, "+", 1276) - 1000)]
        sp["aides"] = [
            "Aide · Help : 1250 + 2300 — 5 unités, 5 dizaines, 5 "
            "centaines, 3 milliers : 3550 · three thousand five "
            "hundred fifty.",
            "Aide · Help : 2605 + 3995 — unités d'abord : 6600 · six "
            "thousand six hundred.",
            "Aide · Help : 4623 + 1276 = 5899, puis 5899 " + MOINS +
            " 1000 = 4899 · step by step."]
        sp["defi"] = ("9999 " + MOINS + " 1850 :", "",
                      g.calc_val(9999, MOINS, 1850))
        sp["hw"] = [("calc", (1250, "+", 2300)),
                    ("calc", (4623, "+", 1276)),
                    ("calc", (2605, "+", 3995)),
                    ("calc", (9999, MOINS, 1850)),
                    ("calc", (1230, "+", 2450)),
                    ("calc", (6320, "+", 1480)),
                    5300, 5899]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Un sac à 3450 FCFA, un à 1850. En tout ?",
                       "A bag at 3450 FCFA, one at 1850. In all?",
                       "FCFA", g.calc_val(3450, "+", 1850))
        sp["t1"] = "Pose une addition à retenue."
        sp["selfcheck"] = [
            ("Je pose une addition à retenue.",
             "I write an addition with a carry."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 13:
        sp["tag"] = "Module 5 · − grands nombres"
        sp["titre"] = ("Soustraction posée : grands nombres",
                       "Written " + MOINS + ": big numbers")
        sp["ligne_t"] = ("5000 " + MOINS + " 1850 : j'emprunte, tige par "
                         "tige — 3150. Le boulier vérifie.",
                         "5000 " + MOINS + " 1850: borrow, rod by rod — "
                         "3150. The abacus checks.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [3150, 5525, 3950]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [3150, 5525, 3950])
        sp["c_items"] = [("calc", "7000 " + MOINS + " 3500",
                          g.calc_val(7000, MOINS, 3500)),
                         ("calc", "9000 " + MOINS + " 2718",
                          g.calc_val(9000, MOINS, 2718)),
                         ("calc", "8070 " + MOINS + " 70",
                          g.calc_val(8070, MOINS, 70)),
                         ("calc", "9009 " + MOINS + " 9000",
                          g.calc_val(9009, MOINS, 9000)),
                         ("cmp", "347/374 : + grand ?", 374),
                         ("calc", "moitié de 4556", 2278)]
        sp["astuce"] = "J'emprunte tige par tige."
        sp["dictee"] = [d(3150), d(920), d(8109), d(2718)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Rendu", "Tu paies 5000 FCFA, achat 1850. Rendu ?",
             "You pay 5000 FCFA, purchase 1850. Change?", "FCFA",
             g.calc_val(5000, MOINS, 1850)),
            ("Reste", "9000 perles, on retire 3475. Combien ?",
             "9000 beads, take away 3475. How many?", "perles",
             g.calc_val(9000, MOINS, 3475)),
            ("Deux étapes", "7000 " + MOINS + " 3500, puis + 450. "
             "Combien ?",
             "7000 take 3500, then add 450. How many?", "perles",
             g.calc_val(7000, MOINS, 3500) + 450)]
        sp["aides"] = [
            "Aide · Help : 5000 " + MOINS + " 1850 — emprunts : "
            "3150 · three thousand one hundred fifty.",
            "Aide · Help : 9000 " + MOINS + " 3475 — 5525 · five "
            "thousand five hundred twenty-five.",
            "Aide · Help : 3500 + 450 = 3950 · step by step."]
        sp["defi"] = ("9009 " + MOINS + " 900 :", "",
                      g.calc_val(9009, MOINS, 900))
        sp["hw"] = [("calc", (5000, MOINS, 1850)),
                    ("calc", (9000, MOINS, 3475)),
                    ("calc", (7000, MOINS, 3500)),
                    ("calc", (8070, MOINS, 70)),
                    ("calc", (6320, MOINS, 1480)),
                    ("calc", (9009, MOINS, 900)),
                    3150, 5525]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Un trousseau de 6320 perles ; on retire 1480. "
                       "Combien ?",
                       "A set of 6320 beads; take away 1480. How many?",
                       "perles", g.calc_val(6320, MOINS, 1480))
        sp["t1"] = "Pose une soustraction à emprunt."
        sp["selfcheck"] = [
            ("Je pose une soustraction à emprunt.",
             "I write a subtraction with a borrow."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 14:
        sp["tag"] = "Module 5 · +/− grands nombres"
        sp["titre"] = ("Le point — + et − posés",
                       "Check-up — written + and " + MOINS)
        sp["ligne_t"] = ("Révise + et " + MOINS + " posés, retenues et "
                         "emprunts. 1 point par réponse.",
                         "Review written + and " + MOINS + ", carries "
                         "and borrows. 1 point each.")
        sp["cons_A"] = ("Review + and " + MOINS + ": abacuses, then the "
                        "band.",
                        "Révise + et " + MOINS + " : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [3710, 535, 3000]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("pv", [(3, 7, 1, 0), (0, 5, 3, 5), (3, 0, 0, 0)])
        sp["c_items"] = [("calc", "2130 + 1580",
                          g.calc_val(2130, "+", 1580)),
                         ("calc", "2000 " + MOINS + " 1465",
                          g.calc_val(2000, MOINS, 1465)),
                         ("calc", "1230 + 2450",
                          g.calc_val(1230, "+", 2450)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("cmp", "530/350 : + grand ?", 530),
                         ("calc", "moitié de 5300", 2650)]
        sp["astuce"] = "Retenue, emprunt — je sais !"
        sp["dictee"] = [d(3710), d(535), d(3000), d(6600)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (5000, MOINS, 1850)),
                            ("pv", (2, 4, 3, 5)),
                            ("soroban", 9009),
                            ("calc", (4623, "+", 1276)),
                            ("calc", (9000, MOINS, 2718)),
                            ("calc", (64, DIV + "r", 5))]
        sp["eval_ans"] = [2435, 5300, 3150, 2435, 9009, 5899, 6282,
                          "12 r 4"]
        sp["eval_consg"] = ("Read, add, subtract or divide. Write the "
                            "answer. 1 point each.",
                            "Lis, additionne, soustrais ou divise. Écris "
                            "la réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Total", "2130 FCFA et 1580 FCFA. En tout ?",
             "2130 FCFA and 1580 FCFA. In all?", "FCFA",
             g.calc_val(2130, "+", 1580)),
            ("Rendu", "Tu paies 2000 FCFA, achat 1465. Rendu ?",
             "You pay 2000 FCFA, purchase 1465. Change?", "FCFA",
             g.calc_val(2000, MOINS, 1465)),
            ("Deux étapes", "1230 + 2450, puis " + MOINS + " 680. "
             "Combien ?",
             "1230 + 2450, then take 680. How many?", "perles",
             g.calc_val(1230, "+", 2450) - 680)]
        sp["aides"] = [
            "Aide · Help : 2130 + 1580 — 3710 · three thousand seven "
            "hundred ten.",
            "Aide · Help : 2000 " + MOINS + " 1465 — 535 · five "
            "hundred thirty-five.",
            "Aide · Help : 3680 " + MOINS + " 680 = 3000 · step by "
            "step."]
        sp["defi"] = ("4623 + 1276 :", "", g.calc_val(4623, "+", 1276))
        sp["hw"] = [("calc", (2130, "+", 1580)),
                    ("calc", (2000, MOINS, 1465)),
                    ("calc", (1230, "+", 2450)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (9999, MOINS, 1850)),
                    ("calc", (9000, MOINS, 3475)),
                    3710, 535]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Un maître a 5300 perles et retire 1850. "
                       "Combien ?",
                       "A teacher has 5300 beads and takes 1850. How "
                       "many?", "perles", g.calc_val(5300, MOINS, 1850))
        sp["t1"] = "Récite + et " + MOINS + " posés."
        sp["selfcheck"] = [
            ("Je pose + et " + MOINS + " à retenue.",
             "I write + and " + MOINS + " with carries."),
            ("Je réponds vite.", "I answer fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 15:
        sp["tag"] = "Module 6 · Fractions"
        sp["titre"] = ("Fractions : prendre une part",
                       "Fractions: taking a part")
        sp["ligne_t"] = ("2/3 de 18 : je partage en 3, je prends 2 "
                         "parts — 12. Les tiers, quarts, cinquièmes…",
                         "2/3 of 18: share into 3, take 2 parts — 12. "
                         "Thirds, quarters, fifths…")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [12, 15, 25]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [12, 15, 25])
        sp["c_items"] = [("calc", "2/3 de 18", frac_de("2/3", 18)),
                         ("calc", "3/4 de 20", frac_de("3/4", 20)),
                         ("calc", "moitié de 2144", 1072),
                         ("calc", "tiers de 213", 71),
                         ("calc", "quart de 100", 25),
                         ("cmp", "12/21 : + grand ?", 21)]
        sp["astuce"] = "Je partage, puis je prends."
        sp["dictee"] = [d(2144), d(71), d(25), d(1072)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Fraction", "2/3 de 18 mangues. Combien ?",
             "2/3 of 18 mangoes. How many?", "mangues",
             frac_de("2/3", 18)),
            ("Fraction", "3/4 de 20 perles. Combien ?",
             "3/4 of 20 beads. How many?", "perles",
             frac_de("3/4", 20)),
            ("Deux étapes", "Moitié de 2144, puis + 28. Combien ?",
             "Half of 2144, then add 28. How many?", "perles",
             1100)]
        sp["aides"] = [
            "Aide · Help : 2/3 de 18 — 18 " + DIV + " 3 = 6, puis 2 "
            + X + " 6 = 12 · twelve.",
            "Aide · Help : 3/4 de 20 — 20 " + DIV + " 4 = 5, puis 3 "
            + X + " 5 = 15 · fifteen.",
            "Aide · Help : 2144 " + DIV + " 2 = 1072, puis 1072 + 28 = "
            "1100 · step by step."]
        sp["defi"] = ("3/5 de 300 :", "", frac_de("3/5", 300))
        sp["hw"] = [("calc", (18, DIV, 3)),
                    ("calc", (20, DIV, 4)),
                    ("calc", (2144, DIV, 2)),
                    ("calc", (213, DIV, 3)),
                    ("calc", (100, DIV, 4)),
                    ("calc", (300, DIV, 5)),
                    12, 15]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Le quart de 100 FCFA. Combien ?",
                       "The quarter of 100 FCFA. How much?", "FCFA", 25)
        sp["t1"] = "Prends 2/3 d'un nombre."
        sp["selfcheck"] = [
            ("Je prends une fraction d'un nombre.",
             "I take a fraction of a number."),
            ("Je partage d'abord.", "I share first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 16:
        sp["tag"] = "Module 6 · Fractions"
        sp["titre"] = ("Fractions : + et − même dénominateur",
                       "Fractions: + and " + MOINS + ", same "
                       "denominator")
        sp["ligne_t"] = ("2/5 + 1/5 = 3/5 : je compte les parts — "
                         "même dénominateur, je n'y touche pas.",
                         "2/5 + 1/5 = 3/5: count the parts — same "
                         "denominator, don't touch it.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5, 8, 6]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [5, 8, 6])
        sp["c_items"] = [("calc", "2/5 + 1/5", frac_add(2, 1, 5)),
                         ("calc", "5/8 " + MOINS + " 3/8",
                          frac_sub(5, 3, 8)),
                         ("calc", "3/6 + 2/6", frac_add(3, 2, 6)),
                         ("calc", "7/10 " + MOINS + " 4/10",
                          frac_sub(7, 4, 10)),
                         ("calc", "4/9 + 3/9", frac_add(4, 3, 9)),
                         ("cmp", "3/8 : + grand ?", 8)]
        sp["astuce"] = "Je compte les parts."
        sp["dictee"] = [d(213), d(450), d(60), d(100)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Fraction", "1/5 de 450 billes. Combien ?",
             "1/5 of 450 marbles. How many?", "billes",
             frac_de("1/5", 450)),
            ("Fraction", "2/6 de 60 craies. Combien ?",
             "2/6 of 60 chalks. How many?", "craies",
             frac_de("2/6", 60)),
            ("Deux étapes", "3/4 de 20, puis + 15. Combien ?",
             "3/4 of 20, then add 15. How many?", "perles", 30)]
        sp["aides"] = [
            "Aide · Help : 1/5 de 450 — 450 " + DIV + " 5 = 90 · "
            "ninety.",
            "Aide · Help : 2/6 de 60 — 60 " + DIV + " 6 = 10, puis 2 "
            + X + " 10 = 20 · twenty.",
            "Aide · Help : 3/4 de 20 = 15, puis 15 + 15 = 30 · step "
            "by step."]
        sp["defi"] = ("7/10 de 400 :", "", frac_de("7/10", 400))
        sp["hw"] = [("calc", (450, DIV, 5)),
                    ("calc", (60, DIV, 6)),
                    ("calc", (20, DIV, 4)),
                    ("calc", (400, DIV, 5)),
                    ("calc", (213, DIV, 3)),
                    ("calc", (100, DIV, 4)),
                    90, 20]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Le tiers de 213 perles. Combien ?",
                       "The third of 213 beads. How many?", "perles", 71)
        sp["t1"] = "Additionne des fractions."
        sp["selfcheck"] = [
            ("J'additionne des fractions de même dénominateur.",
             "I add fractions with the same denominator."),
            ("Je compte les parts.", "I count the parts."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 17:
        sp["tag"] = "Module 6 · Fractions"
        sp["titre"] = ("Le point — fractions",
                       "Check-up — fractions")
        sp["ligne_t"] = ("Révise « N/D de M » et +/− de même "
                         "dénominateur. 1 point par réponse.",
                         "Review \"N/D of M\" and +/" + MOINS + " with "
                         "the same denominator. 1 point each.")
        sp["cons_A"] = ("Review fractions: abacuses, then the band.",
                        "Révise les fractions : bouliers, puis bande.")
        sp["a_sor"] = [270, 50, 90]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [270, 50, 90])
        sp["c_items"] = [("calc", "3/5 de 450", frac_de("3/5", 450)),
                         ("calc", "5/6 de 60", frac_de("5/6", 60)),
                         ("calc", "2/5 + 1/5", frac_add(2, 1, 5)),
                         ("calc", "5/8 " + MOINS + " 3/8",
                          frac_sub(5, 3, 8)),
                         ("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("calc", "64 " + DIV + "r 5", divr(64, 5))]
        sp["astuce"] = "Je partage, je compte."
        sp["dictee"] = [d(270), d(50), d(213), d(640)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (45, X, 67)),
                            ("calc", (64, DIV + "r", 5)),
                            ("pv", (3, 2, 0, 5)),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (5000, MOINS, 1850)),
                            ("soroban", 9009),
                            ("calc", (8, X, 9))]
        sp["eval_ans"] = [2435, 3015, "12 r 4", 3205, 5300, 3150, 9009,
                          72]
        sp["eval_consg"] = ("Read, multiply, divide, add or subtract. "
                            "Write the answer. 1 point each.",
                            "Lis, multiplie, divise, additionne ou "
                            "soustrais. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Fraction", "3/5 de 450 FCFA. Combien ?",
             "3/5 of 450 FCFA. How much?", "FCFA",
             frac_de("3/5", 450)),
            ("Fraction", "5/6 de 60 perles. Combien ?",
             "5/6 of 60 beads. How many?", "perles",
             frac_de("5/6", 60)),
            ("Deux étapes", "2/5 de 450, puis " + MOINS + " 90. "
             "Combien ?",
             "2/5 of 450, then take 90. How many?", "billes", 90)]
        sp["aides"] = [
            "Aide · Help : 3/5 de 450 — 450 " + DIV + " 5 = 90, puis 3 "
            + X + " 90 = 270 · two hundred seventy.",
            "Aide · Help : 5/6 de 60 — 60 " + DIV + " 6 = 10, puis 5 "
            + X + " 10 = 50 · fifty.",
            "Aide · Help : 2/5 de 450 = 180, puis 180 " + MOINS +
            " 90 = 90 · step by step."]
        sp["defi"] = ("2/3 de 960 :", "", frac_de("2/3", 960))
        sp["hw"] = [("calc", (450, DIV, 5)),
                    ("calc", (60, DIV, 6)),
                    ("calc", (960, DIV, 3)),
                    ("calc", (45, X, 67)),
                    ("calc", (64, DIV + "r", 5)),
                    ("calc", (3450, "+", 1850)),
                    270, 50]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Le quart de 640 FCFA. Combien ?",
                       "The quarter of 640 FCFA. How much?", "FCFA",
                       160)
        sp["t1"] = "Récite tes fractions."
        sp["selfcheck"] = [
            ("Je prends une fraction d'un nombre.",
             "I take a fraction of a number."),
            ("J'additionne des fractions de même dénominateur.",
             "I add fractions with the same denominator."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 18:
        sp["tag"] = "Module 7 · Longueurs"
        sp["titre"] = ("Longueurs et périmètre",
                       "Lengths and perimeter")
        sp["ligne_t"] = ("1 m = 100 cm. Le périmètre du carré : 4 "
                         "côtés égaux — 25 m " + X + " 4 = 100 m.",
                         "1 m = 100 cm. The square's perimeter: 4 "
                         "equal sides — 25 m " + X + " 4 = 100 m.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [100, 300, 225]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [100, 300, 225])
        sp["c_items"] = [("calc", "25 " + X + " 4", 100),
                         ("calc", "125 + 175",
                          g.calc_val(125, "+", 175)),
                         ("calc", "90 " + MOINS + " 45",
                          g.calc_val(90, MOINS, 45)),
                         ("calc", "100 " + MOINS + " 25",
                          g.calc_val(100, MOINS, 25)),
                         ("cmp", "125/152 : + grand ?", 152),
                         ("calc", "moitié de 300", 150)]
        sp["astuce"] = "4 côtés égaux : " + X + " 4."
        sp["dictee"] = [d(300), d(100), d(225), d(45)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Longueur", "Un cordon de 125 cm et un de 175 cm. En "
             "tout ?", "A 125 cm cord and a 175 cm one. In all?",
             "cm", g.calc_val(125, "+", 175)),
            ("Périmètre", "Un carré de 25 m de côté. Périmètre ?",
             "A square with 25 m sides. Perimeter?", "m",
             25 * 4),
            ("Deux étapes", "300 " + MOINS + " 125, puis + 50 cm. "
             "Combien ?",
             "300 take 125, then add 50 cm. How many?", "cm", 225)]
        sp["aides"] = [
            "Aide · Help : 125 + 175 = 300 · three hundred.",
            "Aide · Help : carré — 25 " + X + " 4 = 100 · one "
            "hundred.",
            "Aide · Help : 300 " + MOINS + " 125 = 175, puis 175 + 50 "
            "= 225 · step by step."]
        sp["defi"] = ("Périmètre d'un carré de 125 m :", "", 500)
        sp["hw"] = [("calc", (25, X, 4)),
                    ("calc", (125, "+", 175)),
                    ("calc", (90, MOINS, 45)),
                    ("calc", (125, X, 4)),
                    ("calc", (300, MOINS, 125)),
                    ("calc", (100, MOINS, 25)),
                    100, 300]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Un ruban de 90 cm ; on coupe 45. Reste ?",
                       "A 90 cm ribbon; cut 45. Left?", "cm",
                       g.calc_val(90, MOINS, 45))
        sp["t1"] = "Calcule 2 périmètres."
        sp["selfcheck"] = [
            ("Je convertis m et cm.", "I convert m and cm."),
            ("Je calcule un périmètre.", "I find a perimeter."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 19:
        sp["tag"] = "Module 7 · Masses et contenances"
        sp["titre"] = ("Masses et contenances",
                       "Masses and capacity")
        sp["ligne_t"] = ("1 kg = 1000 g. 3 sacs de 5 kg : 5 " + X +
                         " 3 = 15 kg. Le bidon, le seau, la bouteille…",
                         "1 kg = 1000 g. 3 bags of 5 kg: 5 " + X +
                         " 3 = 15 kg. The drum, the bucket, the "
                         "bottle…")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [15, 10, 12]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [15, 10, 12])
        sp["c_items"] = [("calc", "5 " + X + " 3", 15),
                         ("calc", "5 " + X + " 2", 10),
                         ("calc", "15 " + MOINS + " 5",
                          g.calc_val(15, MOINS, 5)),
                         ("calc", "10 " + MOINS + " 4",
                          g.calc_val(10, MOINS, 4)),
                         ("cmp", "10/12 : + grand ?", 12),
                         ("calc", "moitié de 16", 8)]
        sp["astuce"] = "kg, g, L — je convertis."
        sp["dictee"] = [d(15), d(10), d(12), d(6)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Masse", "3 sacs de 5 kg. Combien ?",
             "3 bags of 5 kg. How much?", "kg", 15),
            ("Contenance", "2 bidons de 5 L. Combien ?",
             "2 drums of 5 L. How much?", "L", 10),
            ("Deux étapes", "15 " + MOINS + " 5, puis + 2 kg. "
             "Combien ?",
             "15 take 5, then add 2 kg. How much?", "kg", 12)]
        sp["aides"] = [
            "Aide · Help : 5 " + X + " 3 = 15 · fifteen.",
            "Aide · Help : 5 " + X + " 2 = 10 · ten.",
            "Aide · Help : 10 + 2 = 12 · step by step."]
        sp["defi"] = ("2 bidons de 25 L :", "", 50)
        sp["hw"] = [("calc", (5, X, 3)),
                    ("calc", (5, X, 2)),
                    ("calc", (15, MOINS, 5)),
                    ("calc", (10, MOINS, 4)),
                    ("calc", (25, X, 2)),
                    ("calc", (1000, MOINS, 250)),
                    15, 10]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Un seau de 10 L ; on verse 4 L. Reste ?",
                       "A 10 L bucket; pour 4 L. Left?", "L",
                       g.calc_val(10, MOINS, 4))
        sp["t1"] = "Compare masses et contenances."
        sp["selfcheck"] = [
            ("Je convertis kg et g.", "I convert kg and g."),
            ("Je compare des contenances.", "I compare capacities."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 20:
        sp["tag"] = "Module 7 · Monnaie FCFA"
        sp["titre"] = ("Le point — mesures et FCFA",
                       "Check-up — measures and FCFA")
        sp["ligne_t"] = ("Achats, rendu de monnaie : tu paies 1000, "
                         "achat 350 — rendu 650. 1 point par réponse.",
                         "Purchases and change: you pay 1000, purchase "
                         "350 — change 650. 1 point each.")
        sp["cons_A"] = ("Review measures and FCFA: abacuses, then the "
                        "band.",
                        "Révise mesures et FCFA : bouliers, puis bande.")
        sp["a_sor"] = [500, 650, 850]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("pv", [(0, 5, 0, 0), (0, 6, 5, 0), (0, 8, 5, 0)])
        sp["c_items"] = [("calc", "2 " + X + " 250", 500),
                         ("calc", "1000 " + MOINS + " 350",
                          g.calc_val(1000, MOINS, 350)),
                         ("calc", "500 + 350",
                          g.calc_val(500, "+", 350)),
                         ("calc", "3 " + X + " 150", 450),
                         ("cmp", "250/520 : + grand ?", 520),
                         ("calc", "moitié de 850", 425)]
        sp["astuce"] = "Total, puis rendu."
        sp["dictee"] = [d(500), d(650), d(850), d(450)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (7000, MOINS, 3500)),
                            ("pv", (3, 2, 0, 5)),
                            ("soroban", 9009),
                            ("calc", (6320, MOINS, 1480)),
                            ("calc", (8, X, 9)),
                            ("calc", (64, DIV + "r", 5))]
        sp["eval_ans"] = [2435, 5300, 3500, 3205, 9009, 4840, 72,
                          "12 r 4"]
        sp["eval_consg"] = ("Read, add, subtract, multiply or divide. "
                            "Write the answer. 1 point each.",
                            "Lis, additionne, soustrais, multiplie ou "
                            "divise. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Achat", "2 cahiers à 250 FCFA. Combien ?",
             "2 notebooks at 250 FCFA. How much?", "FCFA", 500),
            ("Rendu", "Tu paies 1000, achat 350. Rendu ?",
             "You pay 1000, purchase 350. Change?", "FCFA",
             g.calc_val(1000, MOINS, 350)),
            ("Deux étapes", "2 " + X + " 250, puis + 350. Combien ?",
             "2 " + X + " 250, then add 350. How much?", "FCFA", 850)]
        sp["aides"] = [
            "Aide · Help : 2 " + X + " 250 = 500 · five hundred.",
            "Aide · Help : 1000 " + MOINS + " 350 = 650 · six hundred "
            "fifty.",
            "Aide · Help : 500 + 350 = 850 · step by step."]
        sp["defi"] = ("4 cahiers à 275 FCFA :", "", 1100)
        sp["hw"] = [("calc", (250, X, 2)),
                    ("calc", (1000, MOINS, 350)),
                    ("calc", (500, "+", 350)),
                    ("calc", (150, X, 3)),
                    ("calc", (275, X, 4)),
                    ("calc", (2000, MOINS, 1465)),
                    500, 650]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3 stylos à 150 FCFA. Combien ?",
                       "3 pens at 150 FCFA. How much?", "FCFA", 450)
        sp["t1"] = "Joue au marchand : total et rendu."
        sp["selfcheck"] = [
            ("Je calcule un total en FCFA.",
             "I find a total in FCFA."),
            ("Je rends la monnaie.", "I give change."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 21:
        sp["tag"] = "Module 8 · J'écoute"
        sp["titre"] = ("J'écoute : nombres à 3-4 chiffres",
                       "I listen: 3-4 digit numbers")
        sp["ligne_t"] = ("J'entends « 2435 » — je l'écris : 2m, 4c, "
                         "3d, 5u. J'écoute les milliers d'abord.",
                         "I hear \"2435\" — I write it: 2t, 4h, 3t, "
                         "5o. I listen for thousands first.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [2435, 9009, 3680]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 9009, 3680])
        sp["c_items"] = [("calc", "1230 + 2450",
                          g.calc_val(1230, "+", 2450)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("calc", "213 " + X + " 4", mul3(213, 4)),
                         ("calc", "848 " + DIV + " 4", divq(848, 4)),
                         ("cmp", "243/245 : + grand ?", 245),
                         ("calc", "moitié de 3680", 1840)]
        sp["astuce"] = "Milliers d'abord, j'écris."
        sp["dictee"] = [d(2435), d(9009), d(3680), d(5204)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "J'entends « 2435 ». Combien ?",
             "I hear \"2435\". How many?", "billes", 2435),
            ("Écoute", "J'entends « 9009 ». Combien ?",
             "I hear \"9009\". How many?", "perles", 9009),
            ("Deux étapes", "J'entends « 1230 + 2450 ». Combien ?",
             "I hear \"1230 + 2450\". How many?", "perles",
             g.calc_val(1230, "+", 2450))]
        sp["aides"] = [
            "Aide · Help : 2435 — 2 milliers, 4 centaines, 3 dizaines, "
            "5 unités · two thousand four hundred thirty-five.",
            "Aide · Help : 9009 — 9 milliers, 0, 0, 9 · nine thousand "
            "nine.",
            "Aide · Help : 1230 + 2450 = 3680 · step by step."]
        sp["defi"] = ("J'entends « 9009 ». Combien :", "", 9009)
        sp["hw"] = [("calc", (1230, "+", 2450)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (213, X, 4)),
                    ("calc", (848, DIV, 4)),
                    ("calc", (64, DIV + "r", 5)),
                    ("calc", (45, X, 67)),
                    2435, 9009]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("J'entends « 5204 ». Combien ?",
                       "I hear \"5204\". How many?", "billes", 5204)
        sp["t1"] = "Écris 5 nombres dictés."
        sp["selfcheck"] = [
            ("J'écris un nombre dicté.", "I write a dictated number."),
            ("Milliers d'abord.", "Thousands first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 22:
        sp["tag"] = "Module 8 · J'écoute"
        sp["titre"] = ("J'écoute : opérations",
                       "I listen: operations")
        sp["ligne_t"] = ("J'entends « 45 " + X + " 67 » — je calcule "
                         "3015. Et « 64 " + DIV + " 5 » : reste 4 !",
                         "I hear \"45 " + X + " 67\" — I compute 3015. "
                         "And \"64 " + DIV + " 5\": remainder 4!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [3015, 4, 700]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [3015, 700, 920])
        sp["c_items"] = [("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("calc", "64 " + DIV + "r 5", divr(64, 5)),
                         ("calc", "23 " + X + " 34", mul22(23, 34)),
                         ("calc", "47 " + DIV + "r 6", divr(47, 6)),
                         ("cmp", "301/310 : + grand ?", 310),
                         ("calc", "5 " + X + " 12 + 4", 64)]
        sp["astuce"] = "J'écoute, puis je pose."
        sp["dictee"] = [d(3015), d(4), d(700), d(920)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "J'entends « 45 " + X + " 67 ». Combien ?",
             "I hear \"45 " + X + " 67\". How many?", "balles",
             mul22(45, 67)),
            ("Écoute", "J'entends « 64 " + DIV + " 5 ». Quel reste ?",
             "I hear \"64 " + DIV + " 5\". What remainder?", "billes",
             4),
            ("Deux étapes", "J'entends « 23 " + X + " 34 », puis "
             + MOINS + " 82.",
             "I hear \"23 " + X + " 34\", then take 82.", "perles",
             mul22(23, 34) - 82)]
        sp["aides"] = [
            "Aide · Help : 45 " + X + " 67 — produits partiels : 3015 "
            "· three thousand fifteen.",
            "Aide · Help : 64 " + DIV + " 5 — 5 " + X + " 12 = 60, "
            "reste 4 · four.",
            "Aide · Help : 782 " + MOINS + " 82 = 700 · step by step."]
        sp["defi"] = ("45 " + X + " 67, puis " + MOINS + " 1015 :", "",
                      2000)
        sp["hw"] = [("calc", (45, X, 67)),
                    ("calc", (64, DIV + "r", 5)),
                    ("calc", (23, X, 34)),
                    ("calc", (47, DIV + "r", 6)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (848, DIV, 4)),
                    3015, 4]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("J'entends « 40 " + X + " 23 ». Combien ?",
                       "I hear \"40 " + X + " 23\". How many?", "balles",
                       mul22(40, 23))
        sp["t1"] = "Écoute et calcule 5 opérations."
        sp["selfcheck"] = [
            ("J'écoute une opération.", "I listen to an operation."),
            ("Je pose, puis je calcule.", "I write, then compute."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 23:
        sp["tag"] = "Module 8 · J'écoute"
        sp["titre"] = ("Le point — j'écoute",
                       "Check-up — I listen")
        sp["ligne_t"] = ("Révise écouter : nombres et opérations, "
                         "reste compris. 1 point par réponse.",
                         "Review listening: numbers and operations, "
                         "remainders included. 1 point each.")
        sp["cons_A"] = ("Review listening: abacuses, then the band.",
                        "Révise l'écoute : bouliers, puis bande.")
        sp["a_sor"] = [213, 112, 2435]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("pv", [(2, 1, 3, 0), (0, 1, 1, 2), (2, 4, 3, 5)])
        sp["c_items"] = [("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "84 " + DIV + " 7", divq(84, 7)),
                         ("calc", "64 " + DIV + "r 5", divr(64, 5)),
                         ("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("cmp", "213/231 : + grand ?", 231),
                         ("calc", "moitié de 2436", 1218)]
        sp["astuce"] = "J'écoute et je calcule !"
        sp["dictee"] = [d(213), d(1), d(112), d(2435)]
        sp["eval_items"] = [("soroban", 3015),
                            ("calc", (45, X, 67)),
                            ("calc", (64, DIV + "r", 5)),
                            ("pv", (3, 0, 1, 5)),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (5000, MOINS, 1850)),
                            ("soroban", 2435),
                            ("calc", (639, DIV, 3))]
        sp["eval_ans"] = [3015, 3015, "12 r 4", 3015, 5300, 3150, 2435,
                          213]
        sp["eval_consg"] = ("Listen, read or calculate. Write the "
                            "answer. 1 point each.",
                            "Écoute, lis ou calcule. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "J'entends « 639 " + DIV + " 3 ». Combien ?",
             "I hear \"639 " + DIV + " 3\". How many?", "billes",
             divq(639, 3)),
            ("Écoute", "J'entends « 73 " + DIV + " 8 ». Quel reste ?",
             "I hear \"73 " + DIV + " 8\". What remainder?", "billes",
             1),
            ("Deux étapes", "J'entends « 84 " + DIV + " 7 », puis + "
             "100.",
             "I hear \"84 " + DIV + " 7\", then add 100.", "perles",
             112)]
        sp["aides"] = [
            "Aide · Help : 639 " + DIV + " 3 — 213 · two hundred "
            "thirteen.",
            "Aide · Help : 73 " + DIV + " 8 — 8 " + X + " 9 = 72, "
            "reste 1 · one.",
            "Aide · Help : 12 + 100 = 112 · step by step."]
        sp["defi"] = ("73 " + DIV + " 8. Reste :", "", 1)
        sp["hw"] = [("calc", (639, DIV, 3)),
                    ("calc", (84, DIV, 7)),
                    ("calc", (64, DIV + "r", 5)),
                    ("calc", (45, X, 67)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (3450, "+", 1850)),
                    213, 1]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("J'entends « 84 " + DIV + " 7 ». Combien ?",
                       "I hear \"84 " + DIV + " 7\". How many?",
                       "billes", divq(84, 7))
        sp["t1"] = "Récite : j'écoute et je calcule."
        sp["selfcheck"] = [
            ("J'écris un nombre dicté.", "I write a dictated number."),
            ("J'écoute une opération.", "I listen to an operation."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(12, 24)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CM2", niv=7)


if __name__ == "__main__":
    main()
