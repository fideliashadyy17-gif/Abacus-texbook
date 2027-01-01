#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Modules M3 fin (S12-13 : tables ×8, ×9 + point), M4 (S14-16 :
multiplication posée 2 chiffres × 1 chiffre — sans retenue puis avec
échanges C10 via la distributivité), M5 (S17-19 : grands nombres
0-1000, mille = 10 centaines), M6 (S20-21 : sens de ÷ — inverse de ×,
pas de ÷ au boulier) et M7 début (S22-23 : fractions moitié/tiers/
quart via ÷). Évaluations notées /8 en S13, S16, S19, S21. Chaque
réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_ce1_m1m4 import MOINS, dir3_add, dir3_sub
from build_ce1_m5m8 import c10_add, c10_sub
from build_ce2_m1m4 import mul
import build_kg_m1m2 as g

g.TIGES = 3          # soroban 3 tiges : centaines, dizaines, unités
g.LIM = 999
g.C10 = True         # × posée avec échanges (distributivité) ; ÷
# reste un partage exact « classe » (pas de ÷ au boulier).


def mul21(a, k, sr=False):
    """× posée 2 chiffres × 1 chiffre (≤ 999). sr : sans retenue —
    le produit des unités reste < 10."""
    assert 10 <= a <= 99 and 2 <= k <= 9 and a * k <= 999, (a, k)
    if sr:
        assert (a % 10) * k <= 9, (a, k)
    return a * k


def divq(a, b):
    """÷ = inverse exact de × : a en b parts égales (quotient ≤ 999)."""
    assert 2 <= b <= 9 and a % b == 0 and 1 <= a // b <= 999, (a, b)
    return a // b


def make_spec(S):
    assert 12 <= S <= 23
    BF = {12: 111, 13: 121, 14: 131, 15: 141, 16: 151, 17: 991,
          18: 161, 19: 171, 20: 181, 21: 191, 22: 201, 23: 221}
    HOLES = {12: (0, 4, 9), 13: (1, 5, 8), 14: (2, 6, 9), 15: (0, 5, 8),
             16: (1, 3, 7), 17: (2, 5, 9), 18: (0, 4, 8), 19: (2, 5, 9),
             20: (0, 3, 6), 21: (1, 5, 8), 22: (2, 6, 9), 23: (1, 4, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    X = "\u00d7"
    DIV = "\u00f7"

    if S == 12:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("La table de 8", "The 8 times table")
        sp["ligne_t"] = ("Table de 8 : 8, 16, 24… + révision 7. 9 "
                         + X + " 8 : 9 groupes de 8 — de 8 en 8.",
                         "The 8 times table: 8, 16, 24… plus 7 in "
                         "review. 9 " + X + " 8: 9 groups of 8 — in "
                         "steps of 8.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [64, 72, 80]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(8, X, 8), (9, X, 8), (10, X, 8)])
        sp["c_items"] = [("calc", "3 " + X + " 8", mul(3, 8)),
                         ("calc", "7 " + X + " 8", mul(7, 8)),
                         ("calc", "6 " + X + " 8", mul(6, 8)),
                         ("calc", "2 " + X + " 8", mul(2, 8)),
                         ("cmp", "64/80 : + petit ?", 64),
                         ("calc", "7 " + X + " 7", mul(7, 7))]
        sp["astuce"] = "De 8 en 8."
        sp["dictee"] = [d(8), d(16), d(24), d(32)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "8 groupes de 8 billes. Combien ?",
             "8 groups of 8 marbles. How many?", "billes", mul(8, 8)),
            ("Monnaie", "7 billes à 8 FCFA chacune. Combien ?",
             "7 marbles at 8 FCFA each. How much?", "FCFA", mul(7, 8)),
            ("Deux étapes", "10 " + X + " 8, puis − 10. Combien ?",
             "10 " + X + " 8, then take 10. How many?", "perles", 70)]
        sp["aides"] = [
            "Aide · Help : 8 " + X + " 8 = 64 · sixty-four.",
            "Aide · Help : 7 " + X + " 8 = 56 FCFA · fifty-six.",
            "Aide · Help : 10 " + X + " 8 = 80, puis 80 − 10 = 70 · "
            "step by step."]
        sp["defi"] = ("9 " + X + " 8 :", "", mul(9, 8))
        sp["hw"] = [("calc", (8, X, 8)), ("calc", (10, X, 8)),
                    ("calc", (4, X, 8)), ("calc", (7, X, 7)),
                    ("calc", (6, X, 6)), ("calc", (2, X, 8)),
                    64, 80]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("9 groupes de 8 billes. Combien ?",
                       "9 groups of 8 marbles. How many?", "billes",
                       mul(9, 8))
        sp["t1"] = "Récite tables de 7 et 8."
        sp["selfcheck"] = [
            ("Je connais la table de 8.", "I know the 8 times table."),
            ("Je garde les tables 2-7.", "I keep tables 2-7."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 13:
        sp["tag"] = "Module 3 · Tables 2-9"
        sp["titre"] = ("Le point — les tables", "Check-up — the tables")
        sp["ligne_t"] = ("Révise les tables de 2 à 9. 1 point par "
                         "réponse.",
                         "Review the tables from 2 to 9. 1 point each.")
        sp["cons_A"] = ("Review the tables: abacuses, then the band.",
                        "Révise les tables : bouliers, puis bande.")
        sp["a_sor"] = [81, 90, 45]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [36, 54, 63])
        sp["c_items"] = [("calc", "3 " + X + " 9", mul(3, 9)),
                         ("calc", "7 " + X + " 9", mul(7, 9)),
                         ("calc", "6 " + X + " 9", mul(6, 9)),
                         ("calc", "2 " + X + " 9", mul(2, 9)),
                         ("cmp", "81/90 : + grand ?", 90),
                         ("calc", "8 " + X + " 8", mul(8, 8))]
        sp["astuce"] = "Toutes les tables !"
        sp["dictee"] = [d(9), d(18), d(27), d(36)]
        sp["eval_items"] = [("soroban", 36),
                            ("calc", (7, X, 8)),
                            ("calc", (6, X, 9)),
                            ("pv", (2, 3, 4)),
                            ("soroban", 90),
                            ("calc", (8, X, 9)),
                            ("calc", (5, X, 8)),
                            ("soroban", 72)]
        sp["eval_ans"] = [36, 56, 54, 234, 90, 72, 40, 72]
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
            ("Groupes", "9 groupes de 9 billes. Combien ?",
             "9 groups of 9 marbles. How many?", "billes", mul(9, 9)),
            ("Monnaie", "8 billes à 9 FCFA chacune. Combien ?",
             "8 marbles at 9 FCFA each. How much?", "FCFA", mul(8, 9)),
            ("Deux étapes", "6 " + X + " 9, puis − 10. Combien ?",
             "6 " + X + " 9, then take 10. How many?", "perles", 44)]
        sp["aides"] = [
            "Aide · Help : 9 " + X + " 9 = 81 · eighty-one.",
            "Aide · Help : 8 " + X + " 9 = 72 FCFA · seventy-two.",
            "Aide · Help : 6 " + X + " 9 = 54, puis 54 − 10 = 44 · step "
            "by step."]
        sp["defi"] = ("7 " + X + " 9 :", "", mul(7, 9))
        sp["hw"] = [("calc", (9, X, 9)), ("calc", (10, X, 9)),
                    ("calc", (4, X, 9)), ("calc", (8, X, 8)),
                    ("calc", (7, X, 6)), ("calc", (3, X, 9)),
                    81, 90]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("10 groupes de 9 billes. Combien ?",
                       "10 groups of 9 marbles. How many?", "billes",
                       mul(10, 9))
        sp["t1"] = "Récite les tables de 2 à 9."
        sp["selfcheck"] = [
            ("Je connais toutes les tables.",
             "I know all the tables."),
            ("Je les récite vite.", "I recite them fast."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 14:
        sp["tag"] = "Module 4 · × posée (2 × 1)"
        sp["titre"] = ("La multiplication posée — sans retenue",
                       "Written multiplication — no carry")
        sp["ligne_t"] = ("23 " + X + " 3 : dizaines d'abord — 20 "
                         + X + " 3 = 60, puis 3 " + X + " 3 = 9 : "
                         "69. Aucun échange.",
                         "23 " + X + " 3: tens first — 20 " + X + " 3 "
                         "= 60, then 3 " + X + " 3 = 9: 69. No "
                         "exchange.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [69, 88, 62]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(13, X, 3), (22, X, 4), (31, X, 2)])
        sp["c_items"] = [("calc", "20 " + X + " 3", mul21(20, 3)),
                         ("calc", "3 " + X + " 3", mul(3, 3)),
                         ("calc", "60 + 9", g.calc_val(60, "+", 9)),
                         ("calc", "30 " + X + " 2", mul21(30, 2)),
                         ("cmp", "69/88 : + grand ?", 88),
                         ("calc", "40 " + X + " 2", mul21(40, 2))]
        sp["astuce"] = "Dizaines, puis unités."
        sp["dictee"] = [d(69), d(88), d(62), d(46)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "13 groupes de 3 billes. Combien ?",
             "13 groups of 3 marbles. How many?", "billes",
             mul21(13, 3, sr=True)),
            ("Monnaie", "22 billes à 4 FCFA chacune. Combien ?",
             "22 marbles at 4 FCFA each. How much?", "FCFA",
             mul21(22, 4, sr=True)),
            ("Deux étapes", "31 " + X + " 2, puis − 10. Combien ?",
             "31 " + X + " 2, then take 10. How many?", "perles", 52)]
        sp["aides"] = [
            "Aide · Help : 13 " + X + " 3 : 10 " + X + " 3 = 30, puis 3 "
            + X + " 3 = 9 — 39 · thirty-nine.",
            "Aide · Help : 22 " + X + " 4 : 20 " + X + " 4 = 80, puis 2 "
            + X + " 4 = 8 — 88 FCFA · eighty-eight.",
            "Aide · Help : 31 " + X + " 2 = 62, puis 62 − 10 = 52 · "
            "step by step."]
        sp["defi"] = ("23 " + X + " 3 :", "", mul21(23, 3, sr=True))
        sp["hw"] = [("calc", (12, X, 3)), ("calc", (21, X, 4)),
                    ("calc", (13, X, 2)), ("calc", (32, X, 3)),
                    ("calc", (41, X, 2)), ("calc", (22, X, 2)),
                    69, 88]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("13 groupes de 3 billes. Combien ?",
                       "13 groups of 3 marbles. How many?", "billes",
                       mul21(13, 3, sr=True))
        sp["t1"] = "Pose 2 multiplications sans échange."
        sp["selfcheck"] = [
            ("Je pose dizaines puis unités.",
             "I work tens then ones."),
            ("Je pose sans échange.", "I work with no exchange."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 15:
        sp["tag"] = "Module 4 · × posée (2 × 1)"
        sp["titre"] = ("La multiplication posée — l'échange",
                       "Written multiplication — the exchange")
        sp["ligne_t"] = ("23 " + X + " 7 : 3 " + X + " 7 = 21 — pose 1, "
                         "échange 2 dizaines ; puis 20 " + X + " 7 = "
                         "140 — 14 dizaines : 161.",
                         "23 " + X + " 7: 3 " + X + " 7 = 21 — set 1, "
                         "exchange 2 tens; then 20 " + X + " 7 = 140 — "
                         "14 tens: 161.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [161, 204, 96]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Multiply. Write the answer.",
                        "Multiplie. Écris la réponse.")
        sp["b_items"] = ("calc", [(23, X, 7), (34, X, 6), (15, X, 8)])
        sp["c_items"] = [("calc", "20 " + X + " 7", mul21(20, 7)),
                         ("calc", "3 " + X + " 7", mul(3, 7)),
                         ("calc", "140 + 21", g.calc_val(140, "+", 21)),
                         ("calc", "30 " + X + " 6", mul21(30, 6)),
                         ("cmp", "161/204 : + petit ?", 161),
                         ("calc", "4 " + X + " 6", mul(4, 6))]
        sp["astuce"] = "Échange 10 terres = 1 dizaine."
        sp["dictee"] = [d(161), d(204), d(96), d(250)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "23 groupes de 7 billes. Combien ?",
             "23 groups of 7 marbles. How many?", "billes",
             mul21(23, 7)),
            ("Monnaie", "15 billes à 8 FCFA chacune. Combien ?",
             "15 marbles at 8 FCFA each. How much?", "FCFA",
             mul21(15, 8)),
            ("Deux étapes", "34 " + X + " 6, puis − 100. Combien ?",
             "34 " + X + " 6, then take 100. How many?", "perles", 104)]
        sp["aides"] = [
            "Aide · Help : 23 " + X + " 7 : 3 " + X + " 7 = 21 — échange "
            "2 dizaines ; 20 " + X + " 7 = 140 — 161 · one hundred "
            "sixty-one.",
            "Aide · Help : 15 " + X + " 8 : 5 " + X + " 8 = 40, 10 "
            + X + " 8 = 80 — 120 FCFA · one hundred twenty.",
            "Aide · Help : 34 " + X + " 6 = 204, puis 204 − 100 = 104 · "
            "step by step."]
        sp["defi"] = ("23 " + X + " 7 :", "", mul21(23, 7))
        sp["hw"] = [("calc", (12, X, 7)), ("calc", (15, X, 6)),
                    ("calc", (24, X, 8)), ("calc", (13, X, 9)),
                    ("calc", (26, X, 3)), ("calc", (17, X, 5)),
                    161, 204]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("23 groupes de 7 billes. Combien ?",
                       "23 groups of 7 marbles. How many?", "billes",
                       mul21(23, 7))
        sp["t1"] = "Pose 2 multiplications avec échange."
        sp["selfcheck"] = [
            ("Je fais l'échange de 10.", "I can exchange ten."),
            ("Je pose dizaines puis unités.",
             "I work tens then ones."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 16:
        sp["tag"] = "Module 4 · × posée (2 × 1)"
        sp["titre"] = ("Le point — la multiplication posée",
                       "Check-up — written multiplication")
        sp["ligne_t"] = ("Révise la multiplication posée 2 chiffres "
                         + X + " 1 chiffre. 1 point par réponse.",
                         "Review written multiplication 2-digit "
                         + X + " 1-digit. 1 point each.")
        sp["cons_A"] = ("Review written multiplication: abacuses, "
                        "then the band.",
                        "Révise la multiplication posée : bouliers, "
                        "puis bande.")
        sp["a_sor"] = [117, 192, 84]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [69, 161, 96])
        sp["c_items"] = [("calc", "20 " + X + " 3", mul21(20, 3)),
                         ("calc", "30 " + X + " 7", mul21(30, 7)),
                         ("calc", "9 " + X + " 8", mul(9, 8)),
                         ("calc", "60 + 9", g.calc_val(60, "+", 9)),
                         ("cmp", "161/117 : + grand ?", 161),
                         ("calc", "12 " + X + " 8", mul21(12, 8))]
        sp["astuce"] = "Dizaines, puis unités."
        sp["dictee"] = [d(69), d(161), d(204), d(93)]
        sp["eval_items"] = [("soroban", 69),
                            ("calc", (23, X, 3)),
                            ("calc", (14, X, 2)),
                            ("pv", (1, 6, 1)),
                            ("soroban", 204),
                            ("calc", (23, X, 7)),
                            ("calc", (31, X, 3)),
                            ("soroban", 96)]
        sp["eval_ans"] = [69, 69, 28, 161, 204, 161, 93, 96]
        sp["eval_consg"] = ("Read, decompose or multiply. Write the "
                            "answer. 1 point each.",
                            "Lis, décompose ou multiplie. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "12 groupes de 7 billes. Combien ?",
             "12 groups of 7 marbles. How many?", "billes",
             mul21(12, 7)),
            ("Monnaie", "31 billes à 3 FCFA chacune. Combien ?",
             "31 marbles at 3 FCFA each. How much?", "FCFA",
             mul21(31, 3, sr=True)),
            ("Deux étapes", "169 " + MOINS + " 100. Combien ?",
             "169 take 100. How many?", "perles",
             g.calc_val(169, MOINS, 100))]
        sp["aides"] = [
            "Aide · Help : 12 " + X + " 7 : 10 " + X + " 7 = 70, puis 2 "
            + X + " 7 = 14 — 84 · eighty-four.",
            "Aide · Help : 31 " + X + " 3 : 30 " + X + " 3 = 90, puis 1 "
            + X + " 3 = 3 — 93 FCFA · ninety-three.",
            "Aide · Help : 169 − 100 — la centaine s'en va : 69 · "
            "sixty-nine."]
        sp["defi"] = ("34 " + X + " 6 :", "", mul21(34, 6))
        sp["hw"] = [("calc", (22, X, 4)), ("calc", (14, X, 6)),
                    ("calc", (25, X, 3)), ("calc", (13, X, 7)),
                    ("calc", (30, X, 5)), ("calc", (16, X, 2)),
                    117, 192]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("12 groupes de 7 billes. Combien ?",
                       "12 groups of 7 marbles. How many?", "billes",
                       mul21(12, 7))
        sp["t1"] = "Pose 3 multiplications."
        sp["selfcheck"] = [
            ("Je pose sans aide.", "I work it out with no help."),
            ("Je nomme l'échange.", "I name the exchange."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 17:
        sp["tag"] = "Module 5 · Grands nombres"
        sp["titre"] = ("Mille — et au-delà", "One thousand — and beyond")
        sp["ligne_t"] = ("10 centaines = 1000 — mille. 999, puis « et "
                         "1 de plus » : 1000 ! 10 × 1000 = 10 000.",
                         "10 hundreds = 1000 — one thousand. 999, then "
                         "one more: 1000! 10 × 1000 = 10,000.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [990, 999, 900]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [991, 909, 990])
        sp["c_items"] = [("calc", "890 + 100", g.calc_val(890, "+", 100)),
                         ("calc", "999 " + MOINS + " 100",
                          g.calc_val(999, MOINS, 100)),
                         ("cmp", "998/999 : + grand ?", 999),
                         ("calc", "10 " + X + " 9", mul(10, 9)),
                         ("cmp", "990/900 : + grand ?", 990),
                         ("calc", "909 " + MOINS + " 9",
                          g.calc_val(909, MOINS, 9))]
        sp["astuce"] = "Mille = 10 centaines."
        sp["dictee"] = [d(991), d(999), d(990), d(909)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Groupes", "10 groupes de 100 billes. Combien ?",
             "10 groups of 100 marbles. How many?", "billes",
             10 * 100),
            ("Monnaie", "990 FCFA. On dépense 900 FCFA. Combien "
             "reste-t-il ?",
             "990 FCFA. Spend 900 FCFA. How much is left?", "FCFA",
             g.calc_val(990, MOINS, 900)),
            ("Deux étapes", "890 + 100, puis − 90. Combien ?",
             "890 plus 100, then take 90. How many?", "perles",
             g.calc_val(g.calc_val(890, "+", 100), MOINS, 90))]
        sp["aides"] = [
            "Aide · Help : 10 " + X + " 100 = 1000 — mille · one "
            "thousand.",
            "Aide · Help : 990 − 900 — tige par tige : 90 · ninety.",
            "Aide · Help : 890 + 100 = 990, puis 990 − 90 = 900 · step "
            "by step."]
        sp["defi"] = ("Le nombre après 999 :", "", 1000)
        sp["hw"] = [("calc", (880, "+", 100)),
                    ("calc", (999, MOINS, 90)),
                    ("calc", (10, X, 8)),
                    ("calc", (999, MOINS, 900)),
                    ("calc", (50, "+", 940)),
                    ("calc", (9, X, 9)),
                    991, 909]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("10 groupes de 100 billes. Combien ?",
                       "10 groups of 100 marbles. How many?", "billes",
                       10 * 100)
        sp["t1"] = "Compte de 100 en 100 jusqu'à 1000."
        sp["selfcheck"] = [
            ("Je sais ce qu'est mille.", "I know what a thousand is."),
            ("Je compte jusqu'à 1000.", "I can count to 1000."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 18:
        sp["tag"] = "Module 5 · Grands nombres"
        sp["titre"] = ("Décompose les grands nombres",
                       "Decompose the big numbers")
        sp["ligne_t"] = ("483 = 4c + 8d + 3u = 400 + 80 + 3. Le rang "
                         "décide : 0 garde la place.",
                         "483 = 4h + 8t + 3o = 400 + 80 + 3. Place "
                         "decides: zero keeps the spot.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [483, 206, 719]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Decompose: hundreds, tens, ones.",
                        "Décompose : centaines, dizaines, unités.")
        sp["b_items"] = ("pv", [(4, 8, 3), (2, 0, 6), (7, 1, 9)])
        sp["c_items"] = [("calc", "400 + 80", g.calc_val(400, "+", 80)),
                         ("calc", "480 + 3", g.calc_val(480, "+", 3)),
                         ("calc", "719 " + MOINS + " 700",
                          g.calc_val(719, MOINS, 700)),
                         ("calc", "999 " + MOINS + " 9",
                          g.calc_val(999, MOINS, 9)),
                         ("cmp", "206/260 : + petit ?", 206),
                         ("calc", "600 + 19", g.calc_val(600, "+", 19))]
        sp["astuce"] = "Le rang décide."
        sp["dictee"] = [d(483), d(206), d(719), d(999)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "7 centaines et 1 unité de billes. Combien ?",
             "7 hundreds and 1 one of marbles. How many?", "billes",
             701),
            ("Valeur", "5 dizaines et 9 dizaines de perles. Combien ?",
             "5 tens and 9 tens of beads. How many?", "perles", 140),
            ("Deux étapes", "999 − 900, puis + 50. Combien ?",
             "999 take 900, then add 50. How many?", "perles", 149)]
        sp["aides"] = [
            "Aide · Help : 7 centaines = 700, plus 1 — 701 · seven "
            "hundred one.",
            "Aide · Help : 5 dizaines + 9 dizaines = 14 dizaines = "
            "140 · one hundred forty.",
            "Aide · Help : 999 − 900 = 99, puis 99 + 50 = 149 · step by "
            "step."]
        sp["defi"] = ("3 centaines, 5 dizaines et 2 unités :", "", 352)
        sp["hw"] = [("calc", (600, "+", 30)), ("calc", (900, "+", 9)),
                    ("calc", (820, "+", 9)),
                    ("calc", (699, MOINS, 600)),
                    ("calc", (350, "+", 149)),
                    ("calc", (10, X, 7)),
                    483, 206]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3 centaines et 5 dizaines de perles. Combien ?",
                       "3 hundreds and 5 tens of beads. How many?",
                       "perles", 350)
        sp["t1"] = "Décompose 5 nombres à voix haute."
        sp["selfcheck"] = [
            ("Je décompose 0-999.", "I can decompose 0-999."),
            ("Je garde le zéro à sa place.", "I keep zero in place."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 19:
        sp["tag"] = "Module 5 · Grands nombres"
        sp["titre"] = ("Le point — les grands nombres",
                       "Check-up — the big numbers")
        sp["ligne_t"] = ("Révise lire, comparer et décomposer 0-1000. "
                         "1 point par réponse.",
                         "Review reading, comparing and decomposing "
                         "0-1000. 1 point each.")
        sp["cons_A"] = ("Review the big numbers: abacuses, then the "
                        "band.",
                        "Révise les grands nombres : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [705, 609, 560]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [999, 609, 990])
        sp["c_items"] = [("calc", "990 " + MOINS + " 90",
                          g.calc_val(990, MOINS, 90)),
                         ("calc", "890 " + MOINS + " 100",
                          g.calc_val(890, MOINS, 100)),
                         ("calc", "10 " + X + " 9", mul(10, 9)),
                         ("cmp", "705/750 : + petit ?", 705),
                         ("calc", "500 + 60", g.calc_val(500, "+", 60)),
                         ("calc", "999 " + MOINS + " 90",
                          g.calc_val(999, MOINS, 90))]
        sp["astuce"] = "Le rang décide !"
        sp["dictee"] = [d(999), d(705), d(609), d(990)]
        sp["eval_items"] = [("soroban", 999),
                            ("pv", (7, 0, 5)),
                            ("calc", (990, MOINS, 90)),
                            ("soroban", 609),
                            ("calc", (890, MOINS, 100)),
                            ("pv", (5, 6, 0)),
                            ("calc", (10, X, 9)),
                            ("soroban", 990)]
        sp["eval_ans"] = [999, 705, 900, 609, 790, 560, 90, 990]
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
            ("Valeur", "8 centaines et 9 dizaines de billes. Combien ?",
             "8 hundreds and 9 tens of marbles. How many?", "billes",
             890),
            ("Monnaie", "999 FCFA. On dépense 900 FCFA. Combien ?",
             "999 FCFA. Spend 900 FCFA. How much is left?", "FCFA",
             g.calc_val(999, MOINS, 900)),
            ("Deux étapes", "705 − 700, puis + 100. Combien ?",
             "705 take 700, then add 100. How many?", "perles", 105)]
        sp["aides"] = [
            "Aide · Help : 8 centaines = 800, 9 dizaines = 90 — 890 · "
            "eight hundred ninety.",
            "Aide · Help : 999 − 900 = 99 · ninety-nine.",
            "Aide · Help : 705 − 700 = 5, puis 5 + 100 = 105 · step by "
            "step."]
        sp["defi"] = ("10 centaines :", "", 1000)
        sp["hw"] = [("calc", (760, "+", 130)),
                    ("calc", (999, MOINS, 99)),
                    ("calc", (10, X, 6)),
                    ("calc", (800, "+", 90)),
                    ("calc", (500, "+", 390)),
                    ("calc", (999, MOINS, 500)),
                    705, 890]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("8 centaines et 9 dizaines de perles. Combien ?",
                       "8 hundreds and 9 tens of beads. How many?",
                       "perles", 890)
        sp["t1"] = "Compare 3 grands nombres."
        sp["selfcheck"] = [
            ("Je lis 0-1000.", "I can read 0-1000."),
            ("Je décompose et compare.", "I decompose and compare."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 20:
        sp["tag"] = "Module 6 · Division (classe)"
        sp["titre"] = ("Le sens de " + DIV + " — partage égal",
                       "The meaning of " + DIV + " — equal sharing")
        sp["ligne_t"] = ("12 " + DIV + " 2 : 12 en 2 parts égales — 6 "
                         "chacune. L'inverse de " + X + " : on pense "
                         + X + ", pas de " + DIV + " au boulier.",
                         "12 " + DIV + " 2: 12 shared into 2 equal "
                         "parts — 6 each. The inverse of " + X + ": "
                         "think " + X + ", no " + DIV + " on the "
                         "abacus.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [6, 4, 3]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Share equally. Write the answer.",
                        "Partage également. Écris la réponse.")
        sp["b_items"] = ("calc", [(12, DIV, 2), (20, DIV, 5),
                                  (18, DIV, 3)])
        sp["c_items"] = [("calc", "8 " + DIV + " 2", divq(8, 2)),
                         ("calc", "18 " + DIV + " 3", divq(18, 3)),
                         ("calc", "14 " + DIV + " 2", divq(14, 2)),
                         ("calc", "21 " + DIV + " 7", divq(21, 7)),
                         ("cmp", "6/3 : + grand ?", 6),
                         ("calc", "3 " + X + " 7", mul(3, 7))]
        sp["astuce"] = "Le " + DIV + " pense " + X + "."
        sp["dictee"] = [d(12), d(6), d(20), d(4)]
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
            ("Deux étapes", "18 " + DIV + " 3, puis + 100. Combien ?",
             "18 " + DIV + " 3, then add 100. How many?", "perles",
             106)]
        sp["aides"] = [
            "Aide · Help : 12 " + DIV + " 2 — 2 " + X + " 6 = 12, donc "
            "6 · six.",
            "Aide · Help : 20 " + DIV + " 5 — 5 " + X + " 4 = 20, donc "
            "4 · four.",
            "Aide · Help : 18 " + DIV + " 3 = 6, puis 6 + 100 = 106 · "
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
            ("Je pense à l'inverse " + X + ".",
             "I think of the inverse " + X + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 21:
        sp["tag"] = "Module 6 · Division (classe)"
        sp["titre"] = ("Le point — " + DIV + " inverse de " + X,
                       "Check-up — " + DIV + ", the inverse of " + X)
        sp["ligne_t"] = ("Révise les partages et leur inverse. 1 point "
                         "par réponse.",
                         "Review sharing and its inverse. 1 point "
                         "each.")
        sp["cons_A"] = ("Review sharing: abacuses, then the band.",
                        "Révise les partages : bouliers, puis bande.")
        sp["a_sor"] = [9, 5, 8]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [24, 12, 40])
        sp["c_items"] = [("calc", "27 " + DIV + " 3", divq(27, 3)),
                         ("calc", "45 " + DIV + " 9", divq(45, 9)),
                         ("calc", "16 " + DIV + " 4", divq(16, 4)),
                         ("calc", "6 " + X + " 4", mul(6, 4)),
                         ("cmp", "9/8 : + grand ?", 9),
                         ("calc", "5 " + X + " 8", mul(5, 8))]
        sp["astuce"] = "Le " + DIV + " pense " + X + " !"
        sp["dictee"] = [d(24), d(6), d(9), d(40)]
        sp["eval_items"] = [("soroban", 24),
                            ("calc", (12, DIV, 2)),
                            ("calc", (6, X, 4)),
                            ("calc", (27, DIV, 3)),
                            ("pv", (2, 4, 0)),
                            ("soroban", 60),
                            ("calc", (45, DIV, 9)),
                            ("calc", (5, X, 8))]
        sp["eval_ans"] = [24, 6, 24, 9, 240, 60, 5, 40]
        sp["eval_consg"] = ("Read, multiply or share. Write the "
                            "answer. 1 point each.",
                            "Lis, multiplie ou partage. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Partage", "24 billes en 6 parts égales. Chaque part ?",
             "24 marbles into 6 equal parts. Each part?", "billes",
             divq(24, 6)),
            ("Partage", "40 billes en 5 parts égales. Chaque part ?",
             "40 marbles into 5 equal parts. Each part?", "billes",
             divq(40, 5)),
            ("Deux étapes", "45 " + DIV + " 9, puis " + X + " 3. "
             "Combien ?",
             "45 " + DIV + " 9, then " + X + " 3. How many?", "perles",
             15)]
        sp["aides"] = [
            "Aide · Help : 24 " + DIV + " 6 — 6 " + X + " 4 = 24, donc "
            "4 · four.",
            "Aide · Help : 40 " + DIV + " 5 — 5 " + X + " 8 = 40, donc "
            "8 · eight.",
            "Aide · Help : 45 " + DIV + " 9 = 5, puis 5 " + X + " 3 = "
            "15 · step by step."]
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
        sp["t1"] = "Récite un " + X + " et son " + DIV + "."
        sp["selfcheck"] = [
            ("Je connais les parts égales.", "I know equal parts."),
            ("Je passe de " + X + " à " + DIV + ".",
             "I switch between " + X + " and " + DIV + "."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 22:
        sp["tag"] = "Module 7 · Fractions"
        sp["titre"] = ("Les fractions — moitié, tiers, quart",
                       "Fractions — half, third, quarter")
        sp["ligne_t"] = ("La moitié : 10 " + DIV + " 2 ; le tiers : 9 "
                         + DIV + " 3 ; le quart : 8 " + DIV + " 4. "
                         "On écrit 1/2, 1/3, 1/4 du tout.",
                         "Half: 10 " + DIV + " 2; third: 9 " + DIV +
                         " 3; quarter: 8 " + DIV + " 4. We write 1/2, "
                         "1/3, 1/4 of the whole.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [5, 3, 4]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Find the fraction. Write the answer.",
                        "Trouve la fraction. Écris la réponse.")
        sp["b_items"] = ("calc", [(10, DIV, 2), (9, DIV, 3),
                                  (8, DIV, 4)])
        sp["c_items"] = [("calc", "12 " + DIV + " 3", divq(12, 3)),
                         ("calc", "6 " + DIV + " 2", divq(6, 2)),
                         ("calc", "12 " + DIV + " 2", divq(12, 2)),
                         ("calc", "12 " + DIV + " 4", divq(12, 4)),
                         ("cmp", "4/3 : + grand ?", 4),
                         ("calc", "4 " + X + " 3", mul(4, 3))]
        sp["astuce"] = "1/2, 1/3, 1/4 : on partage."
        sp["dictee"] = [d(10), d(9), d(8), d(12)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Fraction", "La moitié de 12 billes ?",
             "Half of 12 marbles?", "billes", divq(12, 2)),
            ("Fraction", "Le tiers de 9 crayons ?",
             "A third of 9 pencils?", "crayons", divq(9, 3)),
            ("Fraction", "Le quart de 8 perles ?",
             "A quarter of 8 beads?", "perles", divq(8, 4))]
        sp["aides"] = [
            "Aide · Help : la moitié — 12 " + DIV + " 2 = 6 · six.",
            "Aide · Help : le tiers — 9 " + DIV + " 3 = 3 · three.",
            "Aide · Help : le quart — 8 " + DIV + " 4 = 2 · two."]
        sp["defi"] = ("12 " + DIV + " 4 :", "", divq(12, 4))
        sp["hw"] = [("calc", (14, DIV, 2)), ("calc", (15, DIV, 3)),
                    ("calc", (12, DIV, 4)), ("calc", (18, DIV, 2)),
                    ("calc", (16, DIV, 4)), ("calc", (4, X, 4)),
                    5, 3]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("12 billes partagées en 4. Chaque part ?",
                       "12 marbles shared into 4. Each part?", "billes",
                       divq(12, 4))
        sp["t1"] = "Plie une feuille en 2, puis en 4."
        sp["selfcheck"] = [
            ("Je connais 1/2, 1/3, 1/4.",
             "I know 1/2, 1/3, 1/4."),
            ("Je partage pour trouver.", "I share to find it."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 23:
        sp["tag"] = "Module 7 · Fractions"
        sp["titre"] = ("Fractions d'une longueur ; égalités",
                       "Fractions of a length; equivalents")
        sp["ligne_t"] = ("La moitié d'une longueur : 16 cm " + DIV +
                         " 2 = 8 cm. Et 1/2 = 2/4 : deux quarts "
                         "font une moitié !",
                         "Half of a length: 16 cm " + DIV + " 2 = "
                         "8 cm. And 1/2 = 2/4: two quarters make a "
                         "half!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [8, 3, 6]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Find the fraction. Write the answer.",
                        "Trouve la fraction. Écris la réponse.")
        sp["b_items"] = ("calc", [(16, DIV, 2), (12, DIV, 4),
                                  (20, DIV, 2)])
        sp["c_items"] = [("calc", "18 " + DIV + " 3", divq(18, 3)),
                         ("calc", "6 " + DIV + " 3", divq(6, 3)),
                         ("calc", "20 " + DIV + " 4", divq(20, 4)),
                         ("calc", "2 " + X + " 4", mul(2, 4)),
                         ("cmp", "8/6 : + grand ?", 8),
                         ("calc", "3 + 3", g.calc_val(3, "+", 3))]
        sp["astuce"] = "2 quarts = 1 moitié."
        sp["dictee"] = [d(16), d(8), d(12), d(20)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all "
                             "the oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Fraction", "La moitié de 16 perles ?",
             "Half of 16 beads?", "perles", divq(16, 2)),
            ("Fraction", "Le quart de 12 billes ?",
             "A quarter of 12 marbles?", "billes", divq(12, 4)),
            ("Deux étapes", "La moitié de 20, puis + 5. Combien ?",
             "Half of 20, then add 5. How many?", "perles", 15)]
        sp["aides"] = [
            "Aide · Help : 16 " + DIV + " 2 = 8 · eight.",
            "Aide · Help : 12 " + DIV + " 4 = 3 · three.",
            "Aide · Help : 20 " + DIV + " 2 = 10, puis 10 + 5 = 15 · "
            "step by step."]
        sp["defi"] = ("16 " + DIV + " 2 :", "", divq(16, 2))
        sp["hw"] = [("calc", (24, DIV, 2)), ("calc", (20, DIV, 4)),
                    ("calc", (18, DIV, 3)), ("calc", (2, X, 2)),
                    ("calc", (4, X, 2)), ("calc", (14, DIV, 2)),
                    8, 6]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("16 perles partagées en 2. Chaque part ?",
                       "16 beads shared into 2. Each part?", "perles",
                       divq(16, 2))
        sp["t1"] = "Mesure la moitié de 16 cm de ruban."
        sp["selfcheck"] = [
            ("Je prends une fraction d'une longueur.",
             "I take a fraction of a length."),
            ("Je connais 1/2 = 2/4.", "I know 1/2 = 2/4."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(12, 24)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CE2", niv=5)


if __name__ == "__main__":
    main()
