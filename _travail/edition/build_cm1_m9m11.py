#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — Modules M9 (S24-26 : problèmes × et ÷ — tu mènes le raisonnement),
M10 (S27-29 : fractions — moitiés, tiers, quarts d'un nombre) et
M11 (S30-35 : révision — grands nombres, ×3×1, ÷ posée, +/−, écoute,
fractions). Évaluations notées /8 en S26, S29, S33 (bilan 1) et S35
(bilan final). Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS
from build_ce2_m1m4 import mul
from build_ce2_m5m8 import divq
from build_cm1_m5m8 import mul3
import build_kg_m1m2 as g

g.TIGES = 4          # soroban 4 tiges : 0-9999
g.LIM = 9999
g.C10 = True
g.MUL3 = True


def make_spec(S):
    assert 24 <= S <= 35
    BF = {24: 2011, 25: 2111, 26: 2211, 27: 2311, 28: 2411, 29: 2511,
          30: 2611, 31: 2711, 32: 2811, 33: 2911, 34: 3011, 35: 3111}
    HOLES = {24: (2, 6, 9), 25: (1, 4, 8), 26: (0, 3, 7), 27: (2, 5, 9),
             28: (1, 4, 8), 29: (0, 3, 7), 30: (2, 6, 9), 31: (1, 5, 8),
             32: (0, 4, 7), 33: (2, 5, 9), 34: (1, 4, 8), 35: (0, 3, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    X = "\u00d7"
    DIV = "\u00f7"

    if S == 24:
        sp["tag"] = "Module 9 · Problèmes ×/÷"
        sp["titre"] = ("Problèmes — tout multiplier",
                       "Problems — multiply it all")
        sp["ligne_t"] = ("123 " + X + " 4 paquets, 340 " + X + " 2 "
                         "classes : je cherche le « en tout ».",
                         "123 " + X + " 4 packs, 340 " + X + " 2 "
                         "classes: I look for \"in all\".")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [492, 680, 3150]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [492, 680, 9200])
        sp["c_items"] = [("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("calc", "340 " + X + " 2", mul3(340, 2)),
                         ("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("calc", "moitié de 680", 340),
                         ("cmp", "492/294 : + grand ?", 492),
                         ("calc", "680 " + MOINS + " 188",
                          g.calc_val(680, MOINS, 188))]
        sp["astuce"] = "Cherche le « en tout »."
        sp["dictee"] = [d(492), d(680), d(9200), d(340)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "123 paquets de 4 cahiers. Combien en tout ?",
             "123 packs of 4 notebooks. How many in all?", "cahiers",
             mul3(123, 4)),
            ("En tout", "152 boîtes de 5 craies. Combien en tout ?",
             "152 boxes of 5 chalks. How many in all?", "craies",
             mul3(152, 5)),
            ("Deux étapes", "132 " + X + " 3, puis + 400. Combien ?",
             "132 " + X + " 3, then add 400. How many?", "perles",
             mul3(132, 3) + 400)]
        sp["aides"] = [
            "Aide · Help : 123 " + X + " 4 — 3 " + X + " 4 = 12, pose 2, "
            "retiens 1 : 492 · four hundred ninety-two.",
            "Aide · Help : 152 " + X + " 5 — 2 " + X + " 5 = 10, pose 0, "
            "retiens 1 : 760 · seven hundred sixty.",
            "Aide · Help : 132 " + X + " 3 = 396, puis 396 + 400 = 796 · "
            "step by step."]
        sp["defi"] = ("213 " + X + " 4 :", "", mul3(213, 4))
        sp["hw"] = [("calc", (123, X, 6)),
                    ("calc", (231, X, 3)),
                    ("calc", (4920, MOINS, 2000)),
                    ("calc", (150, X, 6)),
                    ("calc", (6050, MOINS, 50)),
                    ("calc", (312, X, 3)),
                    492, 680]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("408 cartons de 3 balles. Combien en tout ?",
                       "408 crates of 3 balls. How many in all?",
                       "balles", mul3(408, 3))
        sp["t1"] = "Invente un problème « en tout »."
        sp["selfcheck"] = [
            ("Je trouve le « en tout ».", "I find \"in all\"."),
            ("Je choisis la " + X + ".", "I choose " + X + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 25:
        sp["tag"] = "Module 9 · Problèmes ×/÷"
        sp["titre"] = ("Problèmes — tout partager",
                       "Problems — share it all")
        sp["ligne_t"] = ("639 " + DIV + " 3 tables, 96 " + DIV + " 8 "
                         "sacs : je cherche la « part ».",
                         "639 " + DIV + " 3 tables, 96 " + DIV + " 8 "
                         "bags: I look for the \"share\".")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [213, 12, 4290]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Divide. Write the answer.",
                        "Divise. Écris la réponse.")
        sp["b_items"] = ("calc", [(639, DIV, 3), (96, DIV, 8),
                                  (848, DIV, 4)])
        sp["c_items"] = [("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "96 " + DIV + " 8", divq(96, 8)),
                         ("calc", "moitié de 4290", 2145),
                         ("calc", "85 " + DIV + " 5", divq(85, 5)),
                         ("cmp", "213/312 : + petit ?", 213),
                         ("calc", "213 " + X + " 3", 639)]
        sp["astuce"] = "Cherche la « part »."
        sp["dictee"] = [d(213), d(12), d(4290), d(17)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Partage", "639 billes en 3 sacs égaux. Chaque sac ?",
             "639 marbles into 3 equal bags. Each bag?", "billes",
             divq(639, 3)),
            ("Partage", "96 mangues en 8 paniers égaux. Chaque panier ?",
             "96 mangoes into 8 equal baskets. Each basket?", "mangues",
             divq(96, 8)),
            ("Deux étapes", "848 " + DIV + " 4, puis " + X + " 2. "
             "Combien ?",
             "848 " + DIV + " 4, then " + X + " 2. How many?", "perles",
             divq(848, 4) * 2)]
        sp["aides"] = [
            "Aide · Help : 639 " + DIV + " 3 — 3 " + X + " 213 = 639, "
            "donc 213 · two hundred thirteen.",
            "Aide · Help : 96 " + DIV + " 8 — 8 " + X + " 12 = 96, donc "
            "12 · twelve.",
            "Aide · Help : 848 " + DIV + " 4 = 212, puis 212 " + X +
            " 2 = 424 · step by step."]
        sp["defi"] = ("76 " + DIV + " 4 :", "", divq(76, 4))
        sp["hw"] = [("calc", (756, DIV, 6)),
                    ("calc", (64, DIV, 4)),
                    ("calc", (4290, MOINS, 2000)),
                    ("calc", (126, DIV, 9)),
                    ("calc", (2145, "+", 780)),
                    ("calc", (720, DIV, 8)),
                    213, 12]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("60 cahiers en 4 piles égales. Chaque pile ?",
                       "60 notebooks into 4 equal piles. Each pile?",
                       "cahiers", divq(60, 4))
        sp["t1"] = "Invente un problème « part »."
        sp["selfcheck"] = [
            ("Je trouve la « part ».", "I find the \"share\"."),
            ("Je choisis le " + DIV + ".", "I choose " + DIV + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 26:
        sp["tag"] = "Module 9 · Problèmes ×/÷"
        sp["titre"] = ("Le point — problèmes",
                       "Check-up — problems")
        sp["ligne_t"] = ("Révise « en tout » et « part », " + X +
                         " et " + DIV + ". 1 point par réponse.",
                         "Review \"in all\" and \"share\", " + X +
                         " and " + DIV + ". 1 point each.")
        sp["cons_A"] = ("Review problems: abacuses, then the band.",
                        "Révise les problèmes : bouliers, puis bande.")
        sp["a_sor"] = [760, 213, 424]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 213, 760])
        sp["c_items"] = [("calc", "152 " + X + " 5", mul3(152, 5)),
                         ("calc", "96 " + DIV + " 8", divq(96, 8)),
                         ("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "moitié de 760", 380),
                         ("cmp", "760/670 : + grand ?", 760),
                         ("calc", "4920 " + MOINS + " 2920",
                          g.calc_val(4920, MOINS, 2920))]
        sp["astuce"] = "« En tout » ou « part » ?"
        sp["dictee"] = [d(760), d(213), d(424), d(2435)]
        sp["eval_items"] = [("calc", (123, X, 4)),
                            ("calc", (639, DIV, 3)),
                            ("calc", (305, X, 3)),
                            ("soroban", 424),
                            ("calc", (96, DIV, 8)),
                            ("calc", (213, X, 4)),
                            ("pv", (2, 4, 3, 5)),
                            ("calc", (848, DIV, 4))]
        sp["eval_ans"] = [mul3(123, 4), 213, mul3(305, 3), 424, 12,
                          mul3(213, 4), 2435, 212]
        sp["eval_consg"] = ("Multiply, share or read. Write the "
                            "answer. 1 point each.",
                            "Multiplie, partage ou lis. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "144 paquets de 5 gommes. Combien en tout ?",
             "144 packs of 5 erasers. How many in all?", "gommes",
             mul3(144, 5)),
            ("Partage", "848 billes en 4 sacs égaux. Chaque sac ?",
             "848 marbles into 4 equal bags. Each bag?", "billes",
             divq(848, 4)),
            ("Deux étapes", "152 " + X + " 5, puis " + MOINS + " 60. "
             "Combien ?",
             "152 " + X + " 5, then take 60. How many?", "perles",
             mul3(152, 5) - 60)]
        sp["aides"] = [
            "Aide · Help : 144 " + X + " 5 — 4 " + X + " 5 = 20, pose 0, "
            "retiens 2 : 720 · seven hundred twenty.",
            "Aide · Help : 848 " + DIV + " 4 — 4 " + X + " 212 = 848, "
            "donc 212 · two hundred twelve.",
            "Aide · Help : 152 " + X + " 5 = 760, puis 760 " + MOINS +
            " 60 = 700 · step by step."]
        sp["defi"] = ("Moitié de 2436 :", "", 1218)
        sp["hw"] = [("calc", (144, X, 5)),
                    ("calc", (848, DIV, 4)),
                    ("calc", (5000, MOINS, 720)),
                    ("calc", (60, DIV, 4)),
                    ("calc", (720, MOINS, 60)),
                    ("calc", (252, X, 3)),
                    760, 213]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("256 paniers de 3 mangues. Combien en tout ?",
                       "256 baskets of 3 mangoes. How many in all?",
                       "mangues", mul3(256, 3))
        sp["t1"] = "Choisis " + X + " ou " + DIV + ", puis calcule."
        sp["selfcheck"] = [
            ("Je choisis la bonne opération.",
             "I choose the right operation."),
            ("Je réponds à la question.", "I answer the question."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 27:
        sp["tag"] = "Module 10 · Fractions"
        sp["titre"] = ("La moitié", "The half")
        sp["ligne_t"] = ("La moitié de 24, c'est 12 : je partage en 2 "
                         "parts égales — 24 " + DIV + " 2.",
                         "The half of 24 is 12: I share into 2 equal "
                         "parts — 24 " + DIV + " 2.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [12, 24, 2145]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Take the half. Write the answer.",
                        "Prends la moitié. Écris la réponse.")
        sp["b_items"] = ("calc", [(24, DIV, 2), (480, DIV, 2),
                                  (4290, DIV, 2)])
        sp["c_items"] = [("calc", "moitié de 48", 24),
                         ("calc", "moitié de 900", 450),
                         ("calc", "moitié de 1200", 600),
                         ("calc", "moitié de 66", 33),
                         ("cmp", "12/24 : + petit ?", 12),
                         ("calc", "450 + 450", g.calc_val(450, "+", 450))]
        sp["astuce"] = "Partage en 2 parts égales."
        sp["dictee"] = [d(12), d(24), d(2145), d(450)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Moitié", "La moitié de 96 billes. Combien ?",
             "The half of 96 marbles. How many?", "billes",
             divq(96, 2)),
            ("Moitié", "La moitié de 240 mangues. Combien ?",
             "The half of 240 mangoes. How many?", "mangues",
             divq(240, 2)),
            ("Deux étapes", "La moitié de 1200, puis + 49. Combien ?",
             "The half of 1200, then add 49. How many?", "perles",
             649)]
        sp["aides"] = [
            "Aide · Help : la moitié de 96 — 96 " + DIV + " 2 = 48 · "
            "forty-eight.",
            "Aide · Help : la moitié de 240 — 240 " + DIV + " 2 = 120 · "
            "one hundred twenty.",
            "Aide · Help : moitié de 1200 = 600, puis 600 + 49 = 649 · "
            "step by step."]
        sp["defi"] = ("Moitié de 9998 :", "", 4999)
        sp["hw"] = [("calc", (64, DIV, 2)),
                    ("calc", (960, DIV, 2)),
                    ("calc", (450, "+", 450)),
                    ("calc", (1200, DIV, 2)),
                    ("calc", (33, "+", 33)),
                    ("calc", (6000, DIV, 2)),
                    12, 24]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("La moitié de 640 billes. Combien ?",
                       "The half of 640 marbles. How many?", "billes",
                       divq(640, 2))
        sp["t1"] = "Donne la moitié de 5 nombres."
        sp["selfcheck"] = [
            ("Je donne la moitié.", "I can give the half."),
            ("Je partage en 2 parts égales.", "I share in 2 equal parts."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 28:
        sp["tag"] = "Module 10 · Fractions"
        sp["titre"] = ("Tiers et quarts", "Thirds and quarters")
        sp["ligne_t"] = ("Le tiers de 18 = 6, le quart de 20 = 5 : je "
                         "partage en 3 ou en 4 parts égales.",
                         "The third of 18 is 6, the quarter of 20 is "
                         "5: I share into 3 or 4 equal parts.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [6, 5, 18]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Take a third or a quarter. Write the answer.",
                        "Prends un tiers ou un quart. Écris la réponse.")
        sp["b_items"] = ("calc", [(18, DIV, 3), (20, DIV, 4),
                                  (96, DIV, 3)])
        sp["c_items"] = [("calc", "tiers de 639", 213),
                         ("calc", "quart de 848", 212),
                         ("calc", "tiers de 750", 250),
                         ("calc", "quart de 900", 225),
                         ("cmp", "6/5 : + grand ?", 6),
                         ("calc", "213 " + X + " 3", 639)]
        sp["astuce"] = "En 3 ou en 4 parts égales."
        sp["dictee"] = [d(6), d(5), d(18), d(20)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Tiers", "Le tiers de 96 billes. Combien ?",
             "The third of 96 marbles. How many?", "billes",
             divq(96, 3)),
            ("Quart", "Le quart de 64 mangues. Combien ?",
             "The quarter of 64 mangoes. How many?", "mangues",
             divq(64, 4)),
            ("Deux étapes", "Le quart de 848, puis " + X + " 4. "
             "Combien ?",
             "The quarter of 848, then " + X + " 4. How many?", "perles",
             848)]
        sp["aides"] = [
            "Aide · Help : le tiers de 96 — 96 " + DIV + " 3 = 32 · "
            "thirty-two.",
            "Aide · Help : le quart de 64 — 64 " + DIV + " 4 = 16 · "
            "sixteen.",
            "Aide · Help : quart de 848 = 212, puis 212 " + X + " 4 = "
            "848 · step by step."]
        sp["defi"] = ("Tiers de 9009 :", "", 3003)
        sp["hw"] = [("calc", (36, DIV, 3)),
                    ("calc", (48, DIV, 4)),
                    ("calc", (750, DIV, 3)),
                    ("calc", (600, DIV, 4)),
                    ("calc", (225, "+", 225)),
                    ("calc", (6900, DIV, 3)),
                    6, 5]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Le tiers de 720 cahiers. Combien ?",
                       "The third of 720 notebooks. How many?",
                       "cahiers", divq(720, 3))
        sp["t1"] = "Tiers et quarts de 4 nombres."
        sp["selfcheck"] = [
            ("Je donne tiers et quarts.", "I give thirds and quarters."),
            ("Je partage en parts égales.", "I share in equal parts."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 29:
        sp["tag"] = "Module 10 · Fractions"
        sp["titre"] = ("Le point — fractions",
                       "Check-up — fractions")
        sp["ligne_t"] = ("Révise moitiés, tiers et quarts. 1 point par "
                         "réponse.",
                         "Review halves, thirds and quarters. 1 point "
                         "each.")
        sp["cons_A"] = ("Review fractions: abacuses, then the band.",
                        "Révise les fractions : bouliers, puis bande.")
        sp["a_sor"] = [213, 225, 24]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 213, 450])
        sp["c_items"] = [("calc", "moitié de 96", 48),
                         ("calc", "tiers de 639", 213),
                         ("calc", "quart de 848", 212),
                         ("calc", "moitié de 2140", 1070),
                         ("cmp", "213/231 : + petit ?", 213),
                         ("calc", "450 " + MOINS + " 213",
                          g.calc_val(450, MOINS, 213))]
        sp["astuce"] = "Parts égales !"
        sp["dictee"] = [d(213), d(225), d(24), d(450)]
        sp["eval_items"] = [("calc", (24, DIV, 2)),
                            ("calc", (96, DIV, 3)),
                            ("calc", (848, DIV, 4)),
                            ("soroban", 213),
                            ("calc", (480, DIV, 2)),
                            ("calc", (639, DIV, 3)),
                            ("pv", (2, 2, 5)),
                            ("calc", (900, DIV, 4))]
        sp["eval_ans"] = [12, 32, 212, 213, 240, 213, 225, 225]
        sp["eval_consg"] = ("Take a half, a third, a quarter or read. "
                            "Write the answer. 1 point each.",
                            "Prends une moitié, un tiers, un quart ou "
                            "lis. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Moitié", "La moitié de 240 FCFA. Combien ?",
             "The half of 240 FCFA. How much?", "FCFA", divq(240, 2)),
            ("Quart", "Le quart de 96 oranges. Combien ?",
             "The quarter of 96 oranges. How many?", "oranges",
             divq(96, 4)),
            ("Deux étapes", "La moitié de 480, puis " + MOINS + " 60. "
             "Combien ?",
             "The half of 480, then take 60. How many?", "perles",
             180)]
        sp["aides"] = [
            "Aide · Help : la moitié de 240 — 240 " + DIV + " 2 = 120 · "
            "one hundred twenty.",
            "Aide · Help : le quart de 96 — 96 " + DIV + " 4 = 24 · "
            "twenty-four.",
            "Aide · Help : moitié de 480 = 240, puis 240 " + MOINS +
            " 60 = 180 · step by step."]
        sp["defi"] = ("Moitié de 6000 + quart de 800 :", "", 3200)
        sp["hw"] = [("calc", (960, DIV, 2)),
                    ("calc", (96, DIV, 3)),
                    ("calc", (900, DIV, 4)),
                    ("calc", (240, DIV, 2)),
                    ("calc", (180, "+", 60)),
                    ("calc", (2140, DIV, 2)),
                    213, 225]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Le tiers de 963 billes. Combien ?",
                       "The third of 963 marbles. How many?", "billes",
                       divq(963, 3))
        sp["t1"] = "Récite moitié, tiers, quart."
        sp["selfcheck"] = [
            ("Je connais moitié, tiers, quart.",
             "I know half, third, quarter."),
            ("Je partage en parts égales.", "I share in equal parts."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 30:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — grands nombres",
                       "Review — big numbers")
        sp["ligne_t"] = ("Tout revoir : lire, décomposer, comparer, "
                         "grande bande.",
                         "Review it all: read, decompose, compare, the "
                         "big band.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [2435, 9009, 5005]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 9009, 8070])
        sp["c_items"] = [("calc", "3007 + 1993",
                          g.calc_val(3007, "+", 1993)),
                         ("calc", "9009 " + MOINS + " 9000",
                          g.calc_val(9009, MOINS, 9000)),
                         ("calc", "4000 + 70", 4070),
                         ("cmp", "407/470 : + petit ?", 407),
                         ("calc", "moitié de 5702", 2851),
                         ("calc", "9999 " + MOINS + " 999",
                          g.calc_val(9999, MOINS, 999))]
        sp["astuce"] = "Tout ce que je sais !"
        sp["dictee"] = [d(2435), d(9009), d(5005), d(8070)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "2 milliers, 4 centaines, 3 dizaines et 5 "
             "unités. Combien ?",
             "2 thousands, 4 hundreds, 3 tens and 5 ones. How many?",
             "perles", 2435),
            ("Écoute", "J'entends « 9009 ». J'enlève 9. Combien ?",
             "I hear \"9009\". I take away 9. How many?", "perles",
             9000),
            ("Deux étapes", "La moitié de 5702, puis + 49. Combien ?",
             "The half of 5702, then add 49. How many?", "perles",
             2900)]
        sp["aides"] = [
            "Aide · Help : 2m + 4c + 3d + 5u = 2435 · two thousand four "
            "hundred thirty-five.",
            "Aide · Help : 9009 " + MOINS + " 9 = 9000 — le zéro garde "
            "la place · nine thousand.",
            "Aide · Help : moitié de 5702 = 2851, puis 2851 + 49 = 2900 · "
            "step by step."]
        sp["defi"] = ("Le plus grand nombre à 4 chiffres :", "", 9999)
        sp["hw"] = [("calc", (3007, "+", 1993)),
                    ("calc", (9009, MOINS, 9000)),
                    ("calc", (4070, MOINS, 70)),
                    ("calc", (5702, DIV, 2)),
                    ("calc", (2851, "+", 49)),
                    ("calc", (8070, MOINS, 4000)),
                    2435, 9009]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5 milliers, 5 dizaines et 5 unités. Combien ?",
                       "5 thousands, 5 tens and 5 ones. How many?",
                       "perles", 5055)
        sp["t1"] = "Décompose 4 grands nombres."
        sp["selfcheck"] = [
            ("Je lis et décompose.", "I read and decompose."),
            ("Je compare les grands nombres.", "I compare big numbers."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 31:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — toutes les opérations",
                       "Review — all the operations")
        sp["ligne_t"] = ("×3×1, ÷ posée, + et " + MOINS + " : la "
                         "technique d'abord, puis le calcul.",
                         "3-digit " + X + ", written " + DIV + ", + and "
                         + MOINS + ": method first, then calculate.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [492, 213, 5300]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Calculate. Write the answer.",
                        "Calcule. Écris la réponse.")
        sp["b_items"] = ("calc", [(123, X, 4), (639, DIV, 3),
                                  (3450, "+", 1850)])
        sp["c_items"] = [("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("calc", "848 " + DIV + " 4", divq(848, 4)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("calc", "tiers de 963", 321),
                         ("cmp", "213/231 : + petit ?", 213),
                         ("calc", "321 " + X + " 3", 963)]
        sp["astuce"] = "La technique d'abord !"
        sp["dictee"] = [d(492), d(213), d(5300), d(321)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "234 boîtes de 5 craies. Combien en tout ?",
             "234 boxes of 5 chalks. How many in all?", "craies",
             mul3(234, 5)),
            ("Partage", "75 cahiers en 5 piles égales. Chaque pile ?",
             "75 notebooks into 5 equal piles. Each pile?", "cahiers",
             divq(75, 5)),
            ("Deux étapes", "123 " + X + " 4, puis " + MOINS + " 92. "
             "Combien ?",
             "123 " + X + " 4, then take 92. How many?", "perles", 400)]
        sp["aides"] = [
            "Aide · Help : 234 " + X + " 5 — 4 " + X + " 5 = 20, pose "
            "0, retiens 2 : 1170 · one thousand one hundred seventy.",
            "Aide · Help : 75 " + DIV + " 5 — 5 " + X + " 15 = 75, donc "
            "15 · fifteen.",
            "Aide · Help : 123 " + X + " 4 = 492, puis 492 " + MOINS +
            " 92 = 400 · step by step."]
        sp["defi"] = ("5000 " + MOINS + " 4999 :", "", 1)
        sp["hw"] = [("calc", (213, X, 4)),
                    ("calc", (95, DIV, 5)),
                    ("calc", (2560, "+", 1730)),
                    ("calc", (9000, MOINS, 2718)),
                    ("calc", (900, DIV, 4)),
                    ("calc", (760, MOINS, 380)),
                    492, 213]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("La moitié de 6400 perles. Combien ?",
                       "The half of 6400 beads. How many?", "perles",
                       6400 // 2)
        sp["t1"] = "Pose une " + X + " et une " + DIV + "."
        sp["selfcheck"] = [
            ("Je connais toutes les techniques.",
             "I know all the methods."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 32:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — j'écoute et fractions",
                       "Review — listening and fractions")
        sp["ligne_t"] = ("J'entends, je calcule ; je partage en moitiés, "
                         "tiers, quarts.",
                         "I hear, I calculate; I share into halves, "
                         "thirds, quarters.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [9009, 48, 450]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Listen, calculate or share.",
                        "Écoute, calcule ou partage.")
        sp["b_items"] = ("calc", [(9009, MOINS, 9000), (48, DIV, 4),
                                  (639, DIV, 3)])
        sp["c_items"] = [("calc", "moitié de 2146", 1073),
                         ("calc", "tiers de 639", 213),
                         ("calc", "quart de 900", 225),
                         ("calc", "8070 " + MOINS + " 70",
                          g.calc_val(8070, MOINS, 70)),
                         ("cmp", "225/252 : + petit ?", 225),
                         ("calc", "213 " + X + " 3", 639)]
        sp["astuce"] = "J'écoute, puis je partage."
        sp["dictee"] = [d(9009), d(48), d(450), d(213)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "J'entends « 152 " + X + " 5 ». Combien ?",
             "I hear \"152 " + X + " 5\". How many?", "craies",
             mul3(152, 5)),
            ("Quart", "Le quart de 900 FCFA. Combien ?",
             "The quarter of 900 FCFA. How much?", "FCFA",
             divq(900, 4)),
            ("Deux étapes", "Le tiers de 963, puis + 79. Combien ?",
             "The third of 963, then add 79. How many?", "perles",
             400)]
        sp["aides"] = [
            "Aide · Help : 152 " + X + " 5 — pose 0, retiens 1 : 760 · "
            "seven hundred sixty.",
            "Aide · Help : le quart de 900 — 900 " + DIV + " 4 = 225 · "
            "two hundred twenty-five.",
            "Aide · Help : tiers de 963 = 321, puis 321 + 79 = 400 · "
            "step by step."]
        sp["defi"] = ("Moitié de 4998 :", "", 2499)
        sp["hw"] = [("calc", (9009, MOINS, 9000)),
                    ("calc", (48, DIV, 4)),
                    ("calc", (2146, DIV, 2)),
                    ("calc", (963, DIV, 3)),
                    ("calc", (321, "+", 79)),
                    ("calc", (8070, MOINS, 70)),
                    9009, 48]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("J'entends « 96 " + DIV + " 8 ». Combien ?",
                       "I hear \"96 divided by 8\". How many?",
                       "billes", divq(96, 8))
        sp["t1"] = "Écoute et partage en parts égales."
        sp["selfcheck"] = [
            ("J'écoute et je calcule.", "I listen and calculate."),
            ("Je donne moitiés, tiers, quarts.",
             "I give halves, thirds, quarters."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 33:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Bilan 1 — tout le CM1",
                       "Assessment 1 — all of CM1")
        sp["ligne_t"] = ("Grands nombres, ×3×1, ÷ posée, +, " + MOINS +
                         ", fractions. 1 point par réponse.",
                         "Big numbers, 3-digit " + X + ", written "
                         + DIV + ", +, " + MOINS + ", fractions. 1 "
                         "point each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [2435, 213, 5300]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 213, 9009])
        sp["c_items"] = [("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("calc", "moitié de 2144", 1072),
                         ("cmp", "492/429 : + grand ?", 492),
                         ("calc", "4000 + 70", 4070)]
        sp["astuce"] = "Tout le CM1 !"
        sp["dictee"] = [d(2435), d(213), d(5300), d(9009)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (205, X, 4)),
                            ("calc", (848, DIV, 4)),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (5000, MOINS, 1850)),
                            ("calc", (96, DIV, 3)),
                            ("calc", (213, X, 4)),
                            ("soroban", 9009)]
        sp["eval_ans"] = [2435, mul3(205, 4), 212, 5300, 3150, 32,
                          mul3(213, 4), 9009]
        sp["eval_consg"] = ("Read, multiply, share, take a fraction or "
                            "decompose. 1 point each.",
                            "Lis, multiplie, partage, prends une "
                            "fraction ou décompose. 1 point par "
                            "réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "304 paquets de 5 billes. Combien en tout ?",
             "304 packs of 5 marbles. How many in all?", "billes",
             mul3(304, 5)),
            ("Partage", "756 billes en 6 sacs égaux. Chaque sac ?",
             "756 marbles into 6 equal bags. Each bag?", "billes",
             divq(756, 6)),
            ("Deux étapes", "La moitié de 6400, puis " + MOINS + " 200. "
             "Combien ?",
             "The half of 6400, then take 200. How many?", "perles",
             3000)]
        sp["aides"] = [
            "Aide · Help : 304 " + X + " 5 — 4 " + X + " 5 = 20, pose "
            "0, retiens 2 : 1520 · one thousand five hundred twenty.",
            "Aide · Help : 756 " + DIV + " 6 — 6 " + X + " 126 = 756, "
            "donc 126 · one hundred twenty-six.",
            "Aide · Help : moitié de 6400 = 3200, puis 3200 " + MOINS +
            " 200 = 3000 · step by step."]
        sp["defi"] = ("Moitié de 9010 :", "", 4555)
        sp["hw"] = [("calc", (156, X, 5)),
                    ("calc", (848, DIV, 4)),
                    ("calc", (6400, DIV, 2)),
                    ("calc", (3200, MOINS, 200)),
                    ("calc", (9009, MOINS, 9000)),
                    ("calc", (4070, MOINS, 70)),
                    2435, 213]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Le quart de 640 FCFA. Combien ?",
                       "The quarter of 640 FCFA. How much?", "FCFA",
                       divq(640, 4))
        sp["t1"] = "Récite tout ce que je sais du CM1."
        sp["selfcheck"] = [
            ("Je révise tout le CM1.", "I review all of CM1."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 34:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision — problèmes de tous les jours",
                       "Review — everyday problems")
        sp["ligne_t"] = ("« En tout », « part », moitiés, tiers, "
                         "quarts : je choisis et je calcule.",
                         "\"In all\", \"share\", halves, thirds, "
                         "quarters: I choose and calculate.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [780, 212, 3200]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Choose the operation, then calculate.",
                        "Choisis l'opération, puis calcule.")
        sp["b_items"] = ("calc", [(156, X, 5), (60, DIV, 4),
                                  (2144, DIV, 2)])
        sp["c_items"] = [("calc", "moitié de 780", 390),
                         ("calc", "tiers de 720", 240),
                         ("calc", "quart de 848", 212),
                         ("calc", "231 " + X + " 3", mul3(231, 3)),
                         ("cmp", "390/309 : + grand ?", 390),
                         ("calc", "390 + 309", g.calc_val(390, "+", 309))]
        sp["astuce"] = "Je choisis l'opération !"
        sp["dictee"] = [d(780), d(212), d(3200), d(240)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "231 classes de 3 drapeaux. Combien en tout ?",
             "231 classes with 3 flags. How many in all?", "drapeaux",
             mul3(231, 3)),
            ("Partage", "95 balles en 5 sacs égaux. Chaque sac ?",
             "95 balls into 5 equal bags. Each bag?", "balles",
             divq(95, 5)),
            ("Deux étapes", "Le quart de 848, puis + 188. Combien ?",
             "The quarter of 848, then add 188. How many?", "perles",
             400)]
        sp["aides"] = [
            "Aide · Help : 231 " + X + " 3 — 1 " + X + " 3 = 3, pose 3 : "
            "693 · six hundred ninety-three.",
            "Aide · Help : 95 " + DIV + " 5 — 5 " + X + " 19 = 95, donc "
            "19 · nineteen.",
            "Aide · Help : quart de 848 = 212, puis 212 + 188 = 400 · "
            "step by step."]
        sp["defi"] = ("Moitié de 990 + quart de 40 :", "", 505)
        sp["hw"] = [("calc", (231, X, 3)),
                    ("calc", (95, DIV, 5)),
                    ("calc", (2144, DIV, 2)),
                    ("calc", (720, DIV, 3)),
                    ("calc", (390, "+", 309)),
                    ("calc", (5000, MOINS, 699)),
                    780, 212]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("La moitié de 902 perles. Combien ?",
                       "The half of 902 beads. How many?", "perles",
                       divq(902, 2))
        sp["t1"] = "Invente un problème, puis résous-le."
        sp["selfcheck"] = [
            ("Je choisis l'opération.", "I choose the operation."),
            ("Je résous des problèmes vrais.", "I solve real problems."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 35:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Bilan final — prêt pour le CM2 !",
                       "Final check — ready for CM2!")
        sp["ligne_t"] = ("Grands nombres, " + X + "3×1, " + DIV +
                         " posée, +, " + MOINS + ", fractions : je sais "
                         "tout !",
                         "Big numbers, 3-digit " + X + ", written "
                         + DIV + ", +, " + MOINS + ", fractions: I know "
                         "it all!")
        sp["cons_A"] = ("Show everything: abacuses, then the band.",
                        "Montre tout : bouliers, puis bande.")
        sp["a_sor"] = [2435, 9009, 213]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [2435, 9009, 492])
        sp["c_items"] = [("calc", "999 " + X + " 9", mul3(999, 9)),
                         ("calc", "7200 " + DIV + " 8", divq(7200, 8)),
                         ("calc", "10000 " + MOINS + " 1850",
                          10000 - 1850),
                         ("calc", "moitié de 9998", 4999),
                         ("cmp", "9009/9900 : + petit ?", 9009),
                         ("calc", "tiers de 9009", 3003)]
        sp["astuce"] = "Je vois les perles !"
        sp["dictee"] = [d(2435), d(9009), d(492), d(3003)]
        sp["eval_items"] = [("calc", (123, X, 4)),
                            ("calc", (639, DIV, 3)),
                            ("calc", (5000, MOINS, 1850)),
                            ("calc", (3450, "+", 1850)),
                            ("calc", (96, DIV, 3)),
                            ("calc", (213, X, 4)),
                            ("calc", (848, DIV, 4)),
                            ("calc", (24, DIV, 2))]
        sp["eval_ans"] = [mul3(123, 4), 213, 3150, 5300, 32, mul3(213, 4),
                          212, 12]
        sp["eval_consg"] = ("Read, calculate or take a fraction. Write "
                            "the answer. 1 point each.",
                            "Lis, calcule ou prends une fraction. Écris "
                            "la réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("En tout", "305 cartons de 3 balles. Combien en tout ?",
             "305 crates of 3 balls. How many in all?", "balles",
             mul3(305, 3)),
            ("Partage", "78 cahiers en 6 piles égales. Chaque pile ?",
             "78 notebooks into 6 equal piles. Each pile?", "cahiers",
             divq(78, 6)),
            ("Deux étapes", "Le tiers de 963, puis " + X + " 10. "
             "Combien ?",
             "The third of 963, then " + X + " 10. How many?", "perles",
             3210)]
        sp["aides"] = [
            "Aide · Help : 305 " + X + " 3 — le zéro garde la place : "
            "915 · nine hundred fifteen.",
            "Aide · Help : 78 " + DIV + " 6 — 6 " + X + " 13 = 78, donc "
            "13 · thirteen.",
            "Aide · Help : tiers de 963 = 321, puis 321 " + X + " 10 = "
            "3210 · step by step."]
        sp["defi"] = ("Moitié de 8000 + quart de 800 :", "", 4200)
        sp["hw"] = [("calc", (305, X, 3)),
                    ("calc", (78, DIV, 6)),
                    ("calc", (963, DIV, 3)),
                    ("calc", (3003, MOINS, 1000)),
                    ("calc", (4999, "+", 4999)),
                    ("calc", (9999, MOINS, 4999)),
                    2435, 9009]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("La moitié de 4290 perles. Combien ?",
                       "The half of 4290 beads. How many?", "perles",
                       4290 // 2)
        sp["t1"] = "Montre tout ce que je sais."
        sp["selfcheck"] = [
            ("Je sais tout du CM1 !", "I know all of CM1!"),
            ("Je suis prêt pour le CM2.", "I am ready for CM2."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(24, 36)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CM1", niv=6)


if __name__ == "__main__":
    main()
