#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — Modules M9 (S24-26 : problèmes à 2-3 étapes avec les 4
opérations, reste compris), M10 (S27-29 : données — lire un tableau,
lire un graphique en barres, comparer) et M11 (S30-35 : révision
générale — ×, ÷, +/−, fractions, mesures, écoute — avec deux bilans
notés /8 en S33 et S35). Évaluations également en S26 et S29. Le
boulier reste à 4 tiges (0-9999). Chaque réponse est CALCULÉE puis
vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS
from build_ce2_m5m8 import divq
from build_cm1_m5m8 import mul3
from build_cm2_m1m4 import mul22, divr, X, DIV
from build_cm2_m5m8 import frac_de, frac_add, frac_sub
import build_kg_m1m2 as g

g.TIGES = 4          # soroban 4 tiges : 0-9999
g.LIM = 9999
g.C10 = True
g.MUL3 = True        # × posée 3 chiffres × 1 chiffre
g.MUL22 = True       # × posée 2 chiffres × 2 chiffres


def make_spec(S):
    assert 24 <= S <= 35
    BF = {24: 4611, 25: 4711, 26: 4811, 27: 4911, 28: 5011, 29: 5111,
          30: 5211, 31: 5311, 32: 5411, 33: 5511, 34: 5611, 35: 5711}
    HOLES = {24: (1, 5, 9), 25: (0, 4, 8), 26: (2, 6, 9), 27: (1, 3, 7),
             28: (0, 5, 8), 29: (2, 4, 7), 30: (1, 5, 9), 31: (0, 4, 8),
             32: (2, 6, 9), 33: (1, 3, 7), 34: (0, 5, 8), 35: (2, 4, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)

    if S == 24:
        sp["tag"] = "Module 9 · Problèmes 2 étapes"
        sp["titre"] = ("Problèmes : 2 étapes ×/÷",
                       "Problems: 2 steps with " + X + " and " + DIV)
        sp["ligne_t"] = ("3 cahiers à 250, 2 stylos à 150 : 750 + 300 "
                         "= 1050. Une étape à la fois !",
                         "3 notebooks at 250, 2 pens at 150: 750 + 300 "
                         "= 1050. One step at a time!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [1050, 60, 100]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [1050, 60, 100])
        sp["c_items"] = [("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("calc", "64 " + DIV + "r 5", divr(64, 5)),
                         ("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("cmp", "105/150 : + grand ?", 150),
                         ("calc", "moitié de 2436", 1218)]
        sp["astuce"] = "Une étape à la fois."
        sp["dictee"] = [d(1050), d(60), d(100), d(213)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Achats", "3 cahiers à 250 et 2 stylos à 150. Total ?",
             "3 notebooks at 250 and 2 pens at 150. Total?", "FCFA",
             3 * 250 + 2 * 150),
            ("Partage", "72 billes en 6 sacs, puis " + X + " 5. "
             "Combien ?",
             "72 marbles into 6 bags, then " + X + " 5. How many?",
             "perles", divq(72, 6) * 5),
            ("Deux étapes", "84 " + DIV + " 7, puis + 88. Combien ?",
             "84 " + DIV + " 7, then add 88. How many?", "perles",
             divq(84, 7) + 88)]
        sp["aides"] = [
            "Aide · Help : 3 " + X + " 250 = 750, 2 " + X + " 150 = "
            "300 : 1050 · one thousand fifty.",
            "Aide · Help : 72 " + DIV + " 6 = 12, puis 12 " + X + " 5 "
            "= 60 · sixty.",
            "Aide · Help : 84 " + DIV + " 7 = 12, puis 12 + 88 = 100 · "
            "step by step."]
        sp["defi"] = ("84 " + DIV + " 7, puis + 88 :", "", 100)
        sp["hw"] = [("calc", (250, X, 3)),
                    ("calc", (150, X, 2)),
                    ("calc", (72, DIV, 6)),
                    ("calc", (84, DIV, 7)),
                    ("calc", (45, X, 67)),
                    ("calc", (64, DIV + "r", 5)),
                    1050, 60]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("639 perles en 3 boîtes. Chaque boîte ?",
                       "639 beads into 3 boxes. Each box?", "perles",
                       divq(639, 3))
        sp["t1"] = "Résous 2 problèmes en 2 étapes."
        sp["selfcheck"] = [
            ("Je résous en 2 étapes.", "I solve in 2 steps."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 25:
        sp["tag"] = "Module 9 · Problèmes avec reste"
        sp["titre"] = ("Problèmes : le reste",
                       "Problems: the remainder")
        sp["ligne_t"] = ("85 perles en 4 sacs : 4 " + X + " 21 = 84, "
                         "reste 1. Le reste est plus petit que 4.",
                         "85 beads into 4 bags: 4 " + X + " 21 = 84, "
                         "1 left. The remainder is smaller than 4.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [1, 3, 102]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [1, 3, 102])
        sp["c_items"] = [("calc", "85 " + DIV + "r 4", divr(85, 4)),
                         ("calc", "99 " + DIV + "r 4", divr(99, 4)),
                         ("calc", "47 " + DIV + "r 6", divr(47, 6)),
                         ("calc", "73 " + DIV + "r 8", divr(73, 8)),
                         ("cmp", "85/58 : + grand ?", 85),
                         ("calc", "4 " + X + " 21 + 1", 85)]
        sp["astuce"] = "Le reste < le diviseur."
        sp["dictee"] = [d(1), d(3), d(102), d(2)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Reste", "85 perles en 4 sacs. Reste ?",
             "85 beads into 4 bags. Left?", "perles", 1),
            ("Reste", "99 billes en 4 sacs. Reste ?",
             "99 marbles into 4 bags. Left?", "billes", 3),
            ("Deux étapes", "47 " + DIV + " 6 : quotient, puis + 95.",
             "47 " + DIV + " 6: quotient, then add 95.", "perles",
             102)]
        sp["aides"] = [
            "Aide · Help : 85 " + DIV + " 4 — 4 " + X + " 21 = 84, "
            "reste 1 · one.",
            "Aide · Help : 99 " + DIV + " 4 — 4 " + X + " 24 = 96, "
            "reste 3 · three.",
            "Aide · Help : 47 " + DIV + " 6 = 7, puis 7 + 95 = 102 · "
            "step by step."]
        sp["defi"] = ("99 " + DIV + " 4. Reste :", "", 3)
        sp["hw"] = [("calc", (85, DIV + "r", 4)),
                    ("calc", (99, DIV + "r", 4)),
                    ("calc", (47, DIV + "r", 6)),
                    ("calc", (73, DIV + "r", 8)),
                    ("calc", (100, DIV + "r", 7)),
                    ("calc", (64, DIV + "r", 5)),
                    1, 3]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("100 billes en 7 sacs. Reste ?",
                       "100 marbles into 7 bags. Left?", "billes", 2)
        sp["t1"] = "Trouve le reste d'un partage."
        sp["selfcheck"] = [
            ("Je trouve quotient et reste.",
             "I find quotient and remainder."),
            ("Le reste < le diviseur.",
             "The remainder is smaller."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 26:
        sp["tag"] = "Module 9 · Problèmes 2 étapes"
        sp["titre"] = ("Le point — problèmes",
                       "Check-up — problems")
        sp["ligne_t"] = ("Résous avec les 4 opérations, 2 étapes, "
                         "reste compris. 1 point par réponse.",
                         "Solve with all 4 operations, 2 steps, "
                         "remainders included. 1 point each.")
        sp["cons_A"] = ("Review problems: abacuses, then the band.",
                        "Révise les problèmes : bouliers, puis bande.")
        sp["a_sor"] = [1500, 1900, 364]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("pv", [(1, 5, 0, 0), (1, 9, 0, 0), (0, 3, 6, 4)])
        sp["c_items"] = [("calc", "23 " + X + " 34", mul22(23, 34)),
                         ("calc", "85 " + DIV + "r 4", divr(85, 4)),
                         ("calc", "4623 + 1276",
                          g.calc_val(4623, "+", 1276)),
                         ("calc", "7000 " + MOINS + " 3500",
                          g.calc_val(7000, MOINS, 3500)),
                         ("cmp", "150/510 : + grand ?", 510),
                         ("calc", "moitié de 1900", 950)]
        sp["astuce"] = "Je lis, je pose, je calcule."
        sp["dictee"] = [d(1500), d(1900), d(364), d(782)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (23, X, 34)),
                            ("calc", (85, DIV + "r", 4)),
                            ("pv", (5, 2, 0, 4)),
                            ("calc", (4623, "+", 1276)),
                            ("calc", (7000, MOINS, 3500)),
                            ("soroban", 9009),
                            ("calc", (639, DIV, 3))]
        sp["eval_ans"] = [2435, 782, "21 r 1", 5204, 5899, 3500, 9009,
                          213]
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
            ("Achats", "2 classeurs à 450 et 3 ramettes à 200. Total ?",
             "2 files at 450 and 3 reams at 200. Total?", "FCFA",
             2 * 450 + 3 * 200),
            ("Partage", "76 billes en 4 parts, puis " + X + " 100. "
             "Combien ?",
             "76 marbles into 4 parts, then " + X + " 100. How many?",
             "perles", divq(76, 4) * 100),
            ("Deux étapes", "848 " + DIV + " 4, puis + 152. Combien ?",
             "848 " + DIV + " 4, then add 152. How many?", "perles",
             divq(848, 4) + 152)]
        sp["aides"] = [
            "Aide · Help : 900 + 600 = 1500 · one thousand five "
            "hundred.",
            "Aide · Help : 76 " + DIV + " 4 = 19, puis 19 " + X +
            " 100 = 1900 · step by step.",
            "Aide · Help : 212 + 152 = 364 · step by step."]
        sp["defi"] = ("95 " + DIV + " 5, puis " + X + " 2 :", "", 38)
        sp["hw"] = [("calc", (450, X, 2)),
                    ("calc", (200, X, 3)),
                    ("calc", (76, DIV, 4)),
                    ("calc", (848, DIV, 4)),
                    ("calc", (85, DIV + "r", 4)),
                    ("calc", (23, X, 34)),
                    1500, 1900]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("5 ramettes à 300 FCFA. Combien ?",
                       "5 reams at 300 FCFA. How much?", "FCFA", 1500)
        sp["t1"] = "Résous des problèmes."
        sp["selfcheck"] = [
            ("Je résous en 2 étapes.", "I solve in 2 steps."),
            ("Je réponds vite.", "I answer fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 27:
        sp["tag"] = "Module 10 · Tableaux"
        sp["titre"] = ("Données : lire un tableau",
                       "Data: reading a table")
        sp["ligne_t"] = ("Tableau des ventes (balles) : lundi 120, "
                         "mardi 150, mercredi 90. Total : 360 !",
                         "Sales table (balls): Monday 120, Tuesday "
                         "150, Wednesday 90. Total: 360!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [270, 360, 150]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [270, 360, 150])
        sp["c_items"] = [("calc", "120 + 150",
                          g.calc_val(120, "+", 150)),
                         ("calc", "150 " + MOINS + " 90",
                          g.calc_val(150, MOINS, 90)),
                         ("calc", "120 + 90",
                          g.calc_val(120, "+", 90)),
                         ("calc", "360 " + MOINS + " 150",
                          g.calc_val(360, MOINS, 150)),
                         ("cmp", "120/210 : + grand ?", 210),
                         ("calc", "moitié de 360", 180)]
        sp["astuce"] = "Je lis les cases."
        sp["dictee"] = [d(270), d(360), d(150), d(90)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Tableau", "Ventes : 120 + 150 balles. Total ?",
             "Sales: 120 + 150 balls. Total?", "balles",
             g.calc_val(120, "+", 150)),
            ("Tableau", "120 + 150 + 90 : total des 3 jours ?",
             "120 + 150 + 90: total of the 3 days?", "balles", 360),
            ("Tableau", "Le plus vendu : 120, 150 ou 90 ?",
             "Best seller: 120, 150 or 90?", "balles", 150)]
        sp["aides"] = [
            "Aide · Help : 120 + 150 = 270 · two hundred seventy.",
            "Aide · Help : 270 + 90 = 360 · three hundred sixty.",
            "Aide · Help : le plus grand est 150 · one hundred "
            "fifty."]
        sp["defi"] = ("120 + 150 + 90 :", "", 360)
        sp["hw"] = [("calc", (120, "+", 150)),
                    ("calc", (150, MOINS, 90)),
                    ("calc", (120, "+", 90)),
                    ("calc", (360, MOINS, 150)),
                    ("calc", (210, "+", 130)),
                    ("calc", (45, X, 67)),
                    270, 360]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Ventes du jeudi : 210 et 130. Total ?",
                       "Thursday's sales: 210 and 130. Total?",
                       "balles", g.calc_val(210, "+", 130))
        sp["t1"] = "Lis un tableau."
        sp["selfcheck"] = [
            ("Je lis un tableau.", "I read a table."),
            ("Je trouve le total.", "I find the total."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 28:
        sp["tag"] = "Module 10 · Graphiques"
        sp["titre"] = ("Données : lire un graphique",
                       "Data: reading a graph")
        sp["ligne_t"] = ("Barres des gains (FCFA) : lun 500, mar 700, "
                         "mer 300, jeu 400. La plus haute : 700 !",
                         "Earnings bars (FCFA): Mon 500, Tue 700, Wed "
                         "300, Thu 400. The tallest: 700!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [1200, 400, 1100]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [1200, 400, 1100])
        sp["c_items"] = [("calc", "500 + 700",
                          g.calc_val(500, "+", 700)),
                         ("calc", "700 " + MOINS + " 300",
                          g.calc_val(700, MOINS, 300)),
                         ("calc", "500 + 300",
                          g.calc_val(500, "+", 300)),
                         ("calc", "700 " + MOINS + " 400",
                          g.calc_val(700, MOINS, 400)),
                         ("cmp", "400/300 : + grand ?", 400),
                         ("calc", "moitié de 1500", 750)]
        sp["astuce"] = "Je compare les barres."
        sp["dictee"] = [d(1200), d(400), d(1100), d(1500)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Graphique", "Lundi 500 et mardi 700 FCFA. Total ?",
             "Monday 500 and Tuesday 700 FCFA. Total?", "FCFA",
             g.calc_val(500, "+", 700)),
            ("Graphique", "700 " + MOINS + " 300 : différence ?",
             "700 take 300: difference?", "FCFA",
             g.calc_val(700, MOINS, 300)),
            ("Deux étapes", "500 + 700 + 300, puis " + MOINS +
             " 400. Combien ?",
             "500 + 700 + 300, then take 400. How much?", "FCFA",
             1100)]
        sp["aides"] = [
            "Aide · Help : 500 + 700 = 1200 · one thousand two "
            "hundred.",
            "Aide · Help : 700 " + MOINS + " 300 = 400 · four "
            "hundred.",
            "Aide · Help : 1500 " + MOINS + " 400 = 1100 · step by "
            "step."]
        sp["defi"] = ("500 + 700 + 300 :", "", 1500)
        sp["hw"] = [("calc", (500, "+", 700)),
                    ("calc", (700, MOINS, 300)),
                    ("calc", (500, "+", 300)),
                    ("calc", (700, MOINS, 400)),
                    ("calc", (600, "+", 350)),
                    ("calc", (64, DIV + "r", 5)),
                    1200, 400]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Vendredi : 600 et 350 FCFA. Total ?",
                       "Friday: 600 and 350 FCFA. Total?", "FCFA",
                       g.calc_val(600, "+", 350))
        sp["t1"] = "Lis un graphique."
        sp["selfcheck"] = [
            ("Je lis un graphique.", "I read a graph."),
            ("Je compare les barres.", "I compare the bars."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 29:
        sp["tag"] = "Module 10 · Données"
        sp["titre"] = ("Le point — données",
                       "Check-up — data")
        sp["ligne_t"] = ("Tableaux et graphiques : total, différence, "
                         "le plus grand. 1 point par réponse.",
                         "Tables and graphs: total, difference, the "
                         "largest. 1 point each.")
        sp["cons_A"] = ("Review data: abacuses, then the band.",
                        "Révise les données : bouliers, puis bande.")
        sp["a_sor"] = [50, 200, 180]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("pv", [(0, 0, 5, 0), (0, 2, 0, 0), (0, 1, 8, 0)])
        sp["c_items"] = [("calc", "24 + 26", g.calc_val(24, "+", 26)),
                         ("calc", "500 " + MOINS + " 300",
                          g.calc_val(500, MOINS, 300)),
                         ("calc", "120 + 150",
                          g.calc_val(120, "+", 150)),
                         ("calc", "270 " + MOINS + " 90",
                          g.calc_val(270, MOINS, 90)),
                         ("cmp", "50/15 : + grand ?", 50),
                         ("calc", "moitié de 180", 90)]
        sp["astuce"] = "Les données d'abord !"
        sp["dictee"] = [d(50), d(200), d(180), d(15)]
        sp["eval_items"] = [("soroban", 5204),
                            ("calc", (500, "+", 700)),
                            ("pv", (2, 4, 3, 5)),
                            ("calc", (700, MOINS, 300)),
                            ("soroban", 9009),
                            ("calc", (45, X, 67)),
                            ("calc", (64, DIV + "r", 5)),
                            ("pv", (3, 2, 0, 5))]
        sp["eval_ans"] = [5204, 1200, 2435, 400, 9009, 3015, "12 r 4",
                          3205]
        sp["eval_consg"] = ("Read, add, subtract, multiply, divide or "
                            "decompose. Write the answer. 1 point "
                            "each.",
                            "Lis, additionne, soustrais, multiplie, "
                            "divise ou décompose. Écris la réponse. 1 "
                            "point par réponse.")
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Tableau", "Présents : 24 + 26 élèves. Total ?",
             "Present: 24 + 26 pupils. Total?", "élèves",
             g.calc_val(24, "+", 26)),
            ("Graphique", "500 " + MOINS + " 300 FCFA. Différence ?",
             "500 take 300 FCFA. Difference?", "FCFA",
             g.calc_val(500, MOINS, 300)),
            ("Deux étapes", "120 + 150, puis " + MOINS + " 90. "
             "Combien ?",
             "120 + 150, then take 90. How many?", "balles", 180)]
        sp["aides"] = [
            "Aide · Help : 24 + 26 = 50 · fifty.",
            "Aide · Help : 500 " + MOINS + " 300 = 200 · two hundred.",
            "Aide · Help : 270 " + MOINS + " 90 = 180 · step by step."]
        sp["defi"] = ("700 " + MOINS + " 300 :", "",
                      g.calc_val(700, MOINS, 300))
        sp["hw"] = [("calc", (24, "+", 26)),
                    ("calc", (500, MOINS, 300)),
                    ("calc", (120, "+", 150)),
                    ("calc", (270, MOINS, 90)),
                    ("calc", (23, X, 34)),
                    ("calc", (64, DIV + "r", 5)),
                    50, 200]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Notes : 7 et 8 sur 8. Total ?",
                       "Scores: 7 and 8 out of 8. Total?", "points", 15)
        sp["t1"] = "Compare des données."
        sp["selfcheck"] = [
            ("Je lis tableaux et graphiques.",
             "I read tables and graphs."),
            ("Je trouve totaux et différences.",
             "I find totals and differences."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 30:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : la multiplication",
                       "Review: multiplication")
        sp["ligne_t"] = ("Tout le CM2 revient : " + X + "2×2, " + X +
                         "3×1, tables. Produits partiels d'abord !",
                         "All of CM2 is back: 2-digit " + X + ", "
                         "3-digit " + X + ", tables. Partial products "
                         "first!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [820, 3000, 750]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [820, 3000, 750])
        sp["c_items"] = [("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("calc", "205 " + X + " 4", mul3(205, 4)),
                         ("calc", "8 " + X + " 9", 72),
                         ("calc", "123 " + X + " 4", mul3(123, 4)),
                         ("cmp", "820/280 : + grand ?", 820),
                         ("calc", "moitié de 3000", 1500)]
        sp["astuce"] = "Produits partiels !"
        sp["dictee"] = [d(820), d(3000), d(400), d(750)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Paquets", "23 cartons de 34 balles. Combien ?",
             "23 crates of 34 balls. How many?", "balles",
             mul22(23, 34)),
            ("Zéros", "50 sacs de 60 billes. Combien ?",
             "50 bags of 60 marbles. How many?", "billes",
             mul22(50, 60)),
            ("Deux étapes", "123 " + X + " 4, puis " + MOINS + " 92. "
             "Combien ?",
             "123 " + X + " 4, then take 92. How many?", "perles",
             mul3(123, 4) - 92)]
        sp["aides"] = [
            "Aide · Help : 23 " + X + " 34 — 23 " + X + " 30 = 690, "
            "23 " + X + " 4 = 92 : 782 · seven hundred eighty-two.",
            "Aide · Help : 50 " + X + " 60 — 5 " + X + " 6 = 30, donc "
            "3000 · three thousand.",
            "Aide · Help : 492 " + MOINS + " 92 = 400 · step by step."]
        sp["defi"] = ("205 " + X + " 4 :", "", mul3(205, 4))
        sp["hw"] = [("calc", (45, X, 67)),
                    ("calc", (205, X, 4)),
                    ("calc", (8, X, 9)),
                    ("calc", (123, X, 4)),
                    ("calc", (23, X, 34)),
                    ("calc", (50, X, 60)),
                    820, 3000]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("6 cartons de 125 craies. Combien ?",
                       "6 crates of 125 chalks. How many?", "craies",
                       750)
        sp["t1"] = "Récite tes techniques " + X + "."
        sp["selfcheck"] = [
            ("Je pose une " + X + " 2 chiffres.",
             "I write a 2-digit " + X + "."),
            ("Je garde les zéros.", "I keep the zeros."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 31:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : la division",
                       "Review: division")
        sp["ligne_t"] = ("÷ exacte et ÷ avec reste : 76 " + DIV +
                         " 4 = 19 ; 87 " + DIV + " 8 = 10 r 7.",
                         "Exact " + DIV + " and " + DIV + " with "
                         "remainder: 76 " + DIV + " 4 = 19; 87 " + DIV
                         + " 8 = 10 r 7.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [19, 7, 900]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [19, 7, 900])
        sp["c_items"] = [("calc", "639 " + DIV + " 3", divq(639, 3)),
                         ("calc", "84 " + DIV + " 7", divq(84, 7)),
                         ("calc", "64 " + DIV + "r 5", divr(64, 5)),
                         ("calc", "87 " + DIV + "r 8", divr(87, 8)),
                         ("cmp", "19/91 : + grand ?", 91),
                         ("calc", "8100 " + DIV + " 9", divq(8100, 9))]
        sp["astuce"] = "Je pense " + X + "."
        sp["dictee"] = [d(19), d(7), d(900), d(13)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Partage", "76 billes en 4 parts égales. Chaque part ?",
             "76 marbles into 4 equal parts. Each part?", "billes",
             divq(76, 4)),
            ("Reste", "87 billes en 8 sacs. Reste ?",
             "87 marbles into 8 bags. Left?", "billes", 7),
            ("Deux étapes", "72 " + DIV + " 4, puis " + X + " 50. "
             "Combien ?",
             "72 " + DIV + " 4, then " + X + " 50. How many?",
             "perles", divq(72, 4) * 50)]
        sp["aides"] = [
            "Aide · Help : 76 " + DIV + " 4 — 4 " + X + " 19 = 76, "
            "donc 19 · nineteen.",
            "Aide · Help : 87 " + DIV + " 8 — 8 " + X + " 10 = 80, "
            "reste 7 · seven.",
            "Aide · Help : 18 " + X + " 50 = 900 · nine hundred."]
        sp["defi"] = ("76 " + DIV + " 4 :", "", divq(76, 4))
        sp["hw"] = [("calc", (639, DIV, 3)),
                    ("calc", (84, DIV, 7)),
                    ("calc", (64, DIV + "r", 5)),
                    ("calc", (87, DIV + "r", 8)),
                    ("calc", (76, DIV, 4)),
                    ("calc", (8100, DIV, 9)),
                    19, 7]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("91 billes en 7 parts. Chaque part ?",
                       "91 marbles into 7 parts. Each part?", "billes",
                       divq(91, 7))
        sp["t1"] = "Récite tes techniques " + DIV + "."
        sp["selfcheck"] = [
            ("Je pose une " + DIV + " exacte.",
             "I write an exact " + DIV + "."),
            ("Je trouve quotient et reste.",
             "I find quotient and remainder."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 32:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : +, − et fractions",
                       "Review: +, " + MOINS + " and fractions")
        sp["ligne_t"] = ("+ et " + MOINS + " posés, fractions de même "
                         "dénominateur : tout revient !",
                         "Written + and " + MOINS + ", same-denominator "
                         "fractions: everything is back!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5600, 20, 1000]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("pv", [(5, 6, 0, 0), (0, 0, 2, 0), (1, 0, 0, 0)])
        sp["c_items"] = [("calc", "4250 + 1350",
                          g.calc_val(4250, "+", 1350)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("calc", "2/5 + 1/5", frac_add(2, 1, 5)),
                         ("calc", "5/8 " + MOINS + " 3/8",
                          frac_sub(5, 3, 8)),
                         ("calc", "2/3 de 18", frac_de("2/3", 18)),
                         ("cmp", "35/53 : + grand ?", 53)]
        sp["astuce"] = "Même dénominateur."
        sp["dictee"] = [d(5600), d(20), d(1000), d(270)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Total", "4250 FCFA et 1350 FCFA. En tout ?",
             "4250 FCFA and 1350 FCFA. In all?", "FCFA",
             g.calc_val(4250, "+", 1350)),
            ("Fraction", "2/6 de 60 perles. Combien ?",
             "2/6 of 60 beads. How many?", "perles",
             frac_de("2/6", 60)),
            ("Deux étapes", "Moitié de 2144, puis " + MOINS + " 72. "
             "Combien ?",
             "Half of 2144, then take 72. How many?", "perles", 1000)]
        sp["aides"] = [
            "Aide · Help : 4250 + 1350 = 5600 · five thousand six "
            "hundred.",
            "Aide · Help : 2/6 de 60 — 60 " + DIV + " 6 = 10, puis 2 "
            + X + " 10 = 20 · twenty.",
            "Aide · Help : 1072 " + MOINS + " 72 = 1000 · step by "
            "step."]
        sp["defi"] = ("3/4 de 400 :", "", frac_de("3/4", 400))
        sp["hw"] = [("calc", (4250, "+", 1350)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (450, DIV, 5)),
                    ("calc", (60, DIV, 6)),
                    ("calc", (960, DIV, 3)),
                    ("calc", (2144, DIV, 2)),
                    5600, 20]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3/5 de 450 billes. Combien ?",
                       "3/5 of 450 marbles. How many?", "billes", 270)
        sp["t1"] = "Révise +, " + MOINS + " et fractions."
        sp["selfcheck"] = [
            ("Je pose + et " + MOINS + ".", "I write + and " + MOINS +
             "."),
            ("Je calcule des fractions.", "I work with fractions."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 33:
        sp["tag"] = "Module 11 · Bilan"
        sp["titre"] = ("Bilan 1 — tout le CM2",
                       "Check 1 — all of CM2")
        sp["ligne_t"] = ("Bilan : ×, ÷, reste, +, " + MOINS + ". "
                         "1 point par réponse, bravo !",
                         "Check: " + X + ", " + DIV + ", remainder, +, "
                         + MOINS + ". 1 point each, well done!")
        sp["cons_A"] = ("Show everything: abacuses, then the band.",
                        "Montre tout : bouliers, puis bande.")
        sp["a_sor"] = [1000, 1200, 2450]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [1000, 1200, 2450])
        sp["c_items"] = [("calc", "45 " + X + " 67", mul22(45, 67)),
                         ("calc", "64 " + DIV + "r 5", divr(64, 5)),
                         ("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("cmp", "100/110 : + grand ?", 110),
                         ("calc", "moitié de 2450", 1225)]
        sp["astuce"] = "Tout ce que je sais !"
        sp["dictee"] = [d(1000), d(1200), d(2450), d(640)]
        sp["eval_items"] = [("soroban", 3007),
                            ("calc", (45, X, 67)),
                            ("calc", (5000, MOINS, 1850)),
                            ("pv", (2, 4, 3, 5)),
                            ("calc", (64, DIV + "r", 5)),
                            ("calc", (4623, "+", 1276)),
                            ("soroban", 9009),
                            ("calc", (639, DIV, 3))]
        sp["eval_ans"] = [3007, 3015, 3150, 2435, "12 r 4", 5899, 9009,
                          213]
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
            ("Révision", "45 " + X + " 67, puis " + MOINS + " 2015. "
             "Combien ?",
             "45 " + X + " 67, then take 2015. How many?", "perles",
             mul22(45, 67) - 2015),
            ("Révision", "84 " + DIV + " 7, puis " + X + " 100. "
             "Combien ?",
             "84 " + DIV + " 7, then " + X + " 100. How many?",
             "perles", divq(84, 7) * 100),
            ("Révision", "3450 + 1850, puis " + MOINS + " 2850. "
             "Combien ?",
             "3450 + 1850, then take 2850. How many?", "perles",
             g.calc_val(3450, "+", 1850) - 2850)]
        sp["aides"] = [
            "Aide · Help : 3015 " + MOINS + " 2015 = 1000 · one "
            "thousand.",
            "Aide · Help : 12 " + X + " 100 = 1200 · one thousand two "
            "hundred.",
            "Aide · Help : 5300 " + MOINS + " 2850 = 2450 · step by "
            "step."]
        sp["defi"] = ("45 " + X + " 67, puis " + MOINS + " 2015 :", "",
                      1000)
        sp["hw"] = [("calc", (45, X, 67)),
                    ("calc", (84, DIV, 7)),
                    ("calc", (64, DIV + "r", 5)),
                    ("calc", (3450, "+", 1850)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (4623, "+", 1276)),
                    1000, 1200]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("2/3 de 960 billes. Combien ?",
                       "2/3 of 960 marbles. How many?", "billes", 640)
        sp["t1"] = "Bilan : tout revoir !"
        sp["selfcheck"] = [
            ("Je révise tout le CM2.", "I review all of CM2."),
            ("Je réponds vite.", "I answer fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 34:
        sp["tag"] = "Module 11 · Révision"
        sp["titre"] = ("Révision : mesures et écoute",
                       "Review: measures and listening")
        sp["ligne_t"] = ("Périmètres, masses, FCFA — et j'écoute les "
                         "opérations. Dernière ligne droite !",
                         "Perimeters, masses, FCFA — and I listen to "
                         "operations. Last stretch!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [140, 375, 782]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [140, 375, 782])
        sp["c_items"] = [("calc", "35 " + X + " 4", 140),
                         ("calc", "5 " + X + " 3", 15),
                         ("calc", "1000 " + MOINS + " 350",
                          g.calc_val(1000, MOINS, 350)),
                         ("calc", "150 " + X + " 3", 450),
                         ("cmp", "140/410 : + grand ?", 410),
                         ("calc", "moitié de 850", 425)]
        sp["astuce"] = "Je convertis, j'écoute."
        sp["dictee"] = [d(140), d(375), d(782), d(75)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Périmètre", "Un carré de 35 m de côté. Périmètre ?",
             "A square with 35 m sides. Perimeter?", "m", 140),
            ("Rendu", "Tu paies 5000, achat 4625. Rendu ?",
             "You pay 5000, purchase 4625. Change?", "FCFA",
             g.calc_val(5000, MOINS, 4625)),
            ("Écoute", "J'entends « 23 " + X + " 34 ». Combien ?",
             "I hear \"23 " + X + " 34\". How many?", "balles",
             mul22(23, 34))]
        sp["aides"] = [
            "Aide · Help : carré — 35 " + X + " 4 = 140 · one hundred "
            "forty.",
            "Aide · Help : 5000 " + MOINS + " 4625 = 375 · three "
            "hundred seventy-five.",
            "Aide · Help : 23 " + X + " 34 — produits partiels : 782 · "
            "seven hundred eighty-two."]
        sp["defi"] = ("Périmètre d'un carré de 35 m :", "", 140)
        sp["hw"] = [("calc", (35, X, 4)),
                    ("calc", (5000, MOINS, 4625)),
                    ("calc", (23, X, 34)),
                    ("calc", (1000, MOINS, 350)),
                    ("calc", (150, X, 3)),
                    ("calc", (64, DIV + "r", 5)),
                    140, 375]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Un ruban de 120 cm ; on coupe 45. Reste ?",
                       "A 120 cm ribbon; cut 45. Left?", "cm",
                       g.calc_val(120, MOINS, 45))
        sp["t1"] = "Révise mesures et écoute."
        sp["selfcheck"] = [
            ("Je convertis m, kg, L.", "I convert m, kg, L."),
            ("J'écoute une opération.", "I listen to an operation."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 35:
        sp["tag"] = "Module 11 · Bilan"
        sp["titre"] = ("Bilan 2 — vers la 6e",
                       "Check 2 — towards Grade 6")
        sp["ligne_t"] = ("Grand bilan : tout le CM2 en 8 réponses. "
                         "Bravo — la 6e t'attend !",
                         "Big check: all of CM2 in 8 answers. Well done "
                         "— Grade 6 awaits!")
        sp["cons_A"] = ("Show everything: abacuses, then the band.",
                        "Montre tout : bouliers, puis bande.")
        sp["a_sor"] = [100, 900, 333]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [100, 900, 333])
        sp["c_items"] = [("calc", "99 " + X + " 99", mul22(99, 99)),
                         ("calc", "64 " + DIV + "r 5", divr(64, 5)),
                         ("calc", "3450 + 1850",
                          g.calc_val(3450, "+", 1850)),
                         ("calc", "5000 " + MOINS + " 1850",
                          g.calc_val(5000, MOINS, 1850)),
                         ("cmp", "333/313 : + grand ?", 333),
                         ("calc", "999 " + DIV + " 3", divq(999, 3))]
        sp["astuce"] = "Je suis prêt pour la 6e !"
        sp["dictee"] = [d(100), d(900), d(333), d(2435)]
        sp["eval_items"] = [("soroban", 2435),
                            ("calc", (45, X, 67)),
                            ("calc", (64, DIV + "r", 5)),
                            ("calc", (5000, MOINS, 1850)),
                            ("pv", (2, 1, 3, 0)),
                            ("calc", (4623, "+", 1276)),
                            ("soroban", 9009),
                            ("calc", (8, X, 9))]
        sp["eval_ans"] = [2435, 3015, "12 r 4", 3150, 2130, 5899,
                          9009, 72]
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
            ("Vers la 6e", "99 " + X + " 99, puis " + MOINS +
             " 9701. Combien ?",
             "99 " + X + " 99, then take 9701. How many?", "perles",
             mul22(99, 99) - 9701),
            ("Vers la 6e", "64 " + DIV + " 5 : le quotient.",
             "64 " + DIV + " 5: the quotient.", "billes",
             divr(64, 5) and 12),
            ("Vers la 6e", "4623 + 1276, puis " + MOINS + " 4999. "
             "Combien ?",
             "4623 + 1276, then take 4999. How many?", "perles",
             g.calc_val(4623, "+", 1276) - 4999)]
        sp["aides"] = [
            "Aide · Help : 9801 " + MOINS + " 9701 = 100 · one "
            "hundred.",
            "Aide · Help : 5 " + X + " 12 = 60, reste 4 — quotient "
            "12 · twelve.",
            "Aide · Help : 5899 " + MOINS + " 4999 = 900 · step by "
            "step."]
        sp["defi"] = ("99 " + X + " 99, puis " + MOINS + " 9701 :", "",
                      100)
        sp["hw"] = [("calc", (64, DIV + "r", 5)),
                    ("calc", (45, X, 67)),
                    ("calc", (3450, "+", 1850)),
                    ("calc", (5000, MOINS, 1850)),
                    ("calc", (639, DIV, 3)),
                    ("calc", (213, X, 4)),
                    3015, 9009]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("Le tiers de 999 billes. Combien ?",
                       "The third of 999 marbles. How many?", "billes",
                       333)
        sp["t1"] = "Bilan final : bravo !"
        sp["selfcheck"] = [
            ("Je révise tout le CM2.", "I review all of CM2."),
            ("Je suis prêt pour la 6e.", "I am ready for Grade 6."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(24, 36)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CM2", niv=7)


if __name__ == "__main__":
    main()
