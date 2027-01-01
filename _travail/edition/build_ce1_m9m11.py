#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE1 — Modules M9 (S24-26 : écoute/dictation nombres 2-3 chiffres et
calculs C10), M10 (S27-29 : problèmes +/−, mesures, monnaie FCFA) et
M11 (S30-35 : révision C5/C10/retenues + bilans). Évaluations notées
/8 en S26, S29, S33, S35. Helpers réutilisés : c10_add/c10_sub
(exigent l'échange de 10), c5_*/dir_* (CP), dir3_* (sans retenue).
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_ce1_m1m4 as base
from build_ce1_m1m4 import MOINS, dir3_add, dir3_sub
from build_ce1_m5m8 import c10_add, c10_sub, P1
from build_cp_m5m8 import c5_add, c5_sub
import build_kg_m1m2 as g


def make_spec(S):
    assert 24 <= S <= 35
    BF = {24: 501, 25: 611, 26: 611, 27: 721, 28: 831, 29: 831, 30: 91,
          31: 201, 32: 561, 33: 901, 34: 671, 35: 991}
    HOLES = {24: (2, 5, 8), 25: (1, 6, 9), 26: (0, 4, 7), 27: (2, 6, 9),
             28: (1, 3, 8), 29: (0, 5, 9), 30: (2, 4, 7), 31: (1, 6, 8),
             32: (0, 3, 9), 33: (2, 5, 7), 34: (1, 4, 8), 35: (0, 6, 9)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)

    if S == 24:
        sp["tag"] = "Module 9 · Écoute / dictation"
        sp["titre"] = ("J'entends — nombres", "I hear — numbers")
        sp["ligne_t"] = ("J'entends, je pose, j'écris : centaines, "
                         "dizaines, unités.",
                         "I hear, I set, I write: hundreds, tens, ones.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [62, 305, 748]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [52, 340, 617])
        sp["c_items"] = [("calc", "400 + 50", 450),
                         ("cmp", "62/26 : + grand ?", 62),
                         ("calc", "300 + 8", 308),
                         ("calc", "620 " + MOINS + " 20", 600),
                         ("cmp", "748/784 : + petit ?", 748),
                         ("calc", "90 + 9", 99)]
        sp["astuce"] = "J'entends, je pose."
        sp["dictee"] = [d(62), d(305), d(748), d(89)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Écoute", "3 centaines et 5 unités de billes. Combien ?",
             "3 hundreds and 5 ones of marbles. How many?", "billes",
             305),
            ("Monnaie", "740 FCFA et 8 FCFA. Combien ?",
             "740 FCFA and 8 FCFA. How much?", "FCFA", 748),
            ("Deux étapes", "500 − 20, puis − 100. Combien ?",
             "500 take 20, then take 100. How many?", "perles", 380)]
        sp["aides"] = [
            "Aide · Help : 3 centaines = 300, plus 5 — 305 · three "
            "hundred five.",
            "Aide · Help : 740 + 8 = 748 · seven hundred forty-eight.",
            "Aide · Help : 500 − 20 = 480, puis 480 − 100 = 380 · step by "
            "step."]
        sp["defi"] = ("Écoute : 6 centaines et 2 unités :", "", 602)
        sp["hw"] = [215, 340, 6, 508, 97, 620, 403, 75]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("5 centaines et 2 dizaines de perles. Combien ?",
                       "5 hundreds and 2 tens of beads. How many?",
                       "perles", 520)
        sp["t1"] = "Dictée : 3 nombres à 3 chiffres."
        sp["selfcheck"] = [
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("Je pose au boulier d'abord.", "I set on the abacus first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 25:
        sp["tag"] = "Module 9 · Écoute / dictation"
        sp["titre"] = ("J'entends — calculs C10", "I hear — C10 sums")
        sp["ligne_t"] = ("J'entends le calcul, je le pose, je le "
                         "calcule : DIRECT ou échange de 10.",
                         "I hear the sum, I set it, I solve it: direct or "
                         "the exchange of 10.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [75, 314, 96]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract with the exchange. Write the "
                        "answer.",
                        "Ajoute ou soustrais avec l'échange. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_add(245, 8), c10_sub(163, 29),
                                  c10_add(68, 7)])
        sp["c_items"] = [("calc", "56 + 8", 64),
                         ("calc", "42 " + MOINS + " 6", 36),
                         ("cmp", "36/63 : + grand ?", 63),
                         ("calc", "137 + 9", 146),
                         ("calc", "305 " + MOINS + " 7", 298),
                         ("calc", "47 + 9", 56)]
        sp["astuce"] = "J'entends, je calcule."
        sp["dictee"] = [d(64), d(36), d(146), d(298)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Écoute", "48 billes et 7 billes. Combien ?",
             "48 marbles and 7 marbles. How many?", "billes", 55),
            ("Monnaie", "84 FCFA. On dépense 9 FCFA. Combien ?",
             "84 FCFA. Spend 9 FCFA. How much is left?", "FCFA", 75),
            ("Deux étapes", "56 + 8, puis − 100 ? Non : + 100. Combien ?",
             "56 + 8, then add 100. How many?", "perles", 164)]
        sp["aides"] = [
            "Aide · Help : 48 + 7 — écoute, échange : 48 + 2 = 50, puis "
            "50 + 5 = 55 · fifty-five.",
            "Aide · Help : 84 − 9 : échange 1 dizaine — 14 − 9 = 5, puis 7 "
            "dizaines · seventy-five.",
            "Aide · Help : 56 + 8 = 64, puis 64 + 100 = 164 · step by "
            "step."]
        sp["defi"] = ("Écoute : 125 + 9 :", "", 134)
        sp["hw"] = [("calc", c10_add(35, 9)), ("calc", c10_sub(52, 8)),
                    ("calc", c10_add(267, 8)), ("calc", c10_sub(94, 7)),
                    ("calc", c10_add(73, 9)), ("calc", c10_sub(216, 9)),
                    64, 146]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("75 billes. On enlève 8. Combien restent ?",
                       "75 marbles. Take away 8. How many are left?",
                       "billes", 67)
        sp["t1"] = "Dictée : 2 calculs avec échange."
        sp["selfcheck"] = [
            ("Je calcule en écoutant.", "I can calculate by listening."),
            ("Je fais l'échange de 10.", "I can exchange ten."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 26:
        sp["tag"] = "Module 9 · Écoute / dictation"
        sp["titre"] = ("Le point — l'écoute", "Check-up — listening")
        sp["ligne_t"] = ("Révise l'écoute 0-999. 1 point par réponse.",
                         "Review listening 0-999. 1 point each.")
        sp["cons_A"] = ("Review listening: abacuses, then the band.",
                        "Révise l'écoute : bouliers, puis bande.")
        sp["a_sor"] = [50, 346, 618]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [93, 407, 260])
        sp["c_items"] = [("calc", "500 + 40", 540),
                         ("cmp", "93/39 : + grand ?", 93),
                         ("calc", "260 " + MOINS + " 60", 200),
                         ("calc", "8 + 7", 15),
                         ("cmp", "618/681 : + petit ?", 618),
                         ("calc", "400 + 30", 430)]
        sp["astuce"] = "J'entends, je pose."
        sp["dictee"] = [d(93), d(407), d(260), d(68)]
        sp["eval_items"] = [("soroban", 62),
                            ("calc", (23, "+", 4)),
                            ("calc", (46, MOINS, 3)),
                            ("pv", (3, 1, 5)),
                            ("soroban", 50),
                            ("calc", c10_add(56, 8)),
                            ("calc", (42, "+", 3)),
                            ("soroban", 815)]
        sp["eval_ans"] = [62, 27, 43, 315, 50, 64, 45, 815]
        sp["eval_consg"] = ("Listen, read or calculate. Write the "
                            "answer. 1 point each.",
                            "Écoute, lis ou calcule. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Écoute", "2 centaines et 6 unités de billes. Combien ?",
             "2 hundreds and 6 ones of marbles. How many?", "billes",
             206),
            ("Monnaie", "450 FCFA et 6 FCFA. Combien ?",
             "450 FCFA and 6 FCFA. How much?", "FCFA", 456),
            ("Deux étapes", "340 − 40, puis − 100. Combien ?",
             "340 take 40, then take 100. How many?", "perles", 200)]
        sp["aides"] = [
            "Aide · Help : 2 centaines = 200, plus 6 — 206 · two hundred "
            "six.",
            "Aide · Help : 450 + 6 = 456 · four hundred fifty-six.",
            "Aide · Help : 340 − 40 = 300, puis 300 − 100 = 200 · step by "
            "step."]
        sp["defi"] = ("Écoute : 9 centaines, 1 dizaine :", "", 910)
        sp["hw"] = [68, 305, 9, 47, 152, 86, 340, 7]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("7 centaines et 5 unités de perles. Combien ?",
                       "7 hundreds and 5 ones of beads. How many?",
                       "perles", 705)
        sp["t1"] = "Dictée : 4 nombres à 3 chiffres."
        sp["selfcheck"] = [
            ("J'écris tout ce que j'entends.",
             "I write everything I hear."),
            ("Je pose au boulier d'abord.", "I set on the abacus first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 27:
        sp["tag"] = "Module 10 · Applications"
        sp["titre"] = ("Problèmes — plus ou moins",
                       "Word problems — plus or minus")
        sp["ligne_t"] = ("« Ensemble » = +. « Reste » = −. Choisis, "
                         "pose, résous.",
                         "« Together » means +. « Left » means −. Choose, "
                         "set, solve.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [57, 298, 145]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_add(132, 214), c10_add(59, 8),
                                  dir3_sub(456, 213)])
        sp["c_items"] = [("calc", "35 + 44", 79),
                         ("calc", "68 " + MOINS + " 24", 44),
                         ("cmp", "44/79 : + grand ?", 79),
                         ("calc", "123 + 245", 368),
                         ("calc", "87 " + MOINS + " 9", 78),
                         ("cmp", "36/63 : + petit ?", 36)]
        sp["astuce"] = "Choisis + ou −."
        sp["dictee"] = [d(79), d(44), d(368), d(78)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Réunion", "123 billes et 245 billes. Combien ?",
             "123 marbles and 245 marbles. How many?", "billes", 368),
            ("Retrait", "456 billes. On enlève 213 billes. Combien "
             "restent ?",
             "456 marbles. Take away 213. How many are left?", "billes",
             243),
            ("Deux étapes", "59 + 8, puis − 100 ? Non : relis — 159 + 8 = "
             "167. Combien ?",
             "159 and 8 more. How many?", "perles", 167)]
        sp["aides"] = [
            "Aide · Help : 123 + 245 — ensemble = + : tige par tige · "
            "three hundred sixty-eight.",
            "Aide · Help : 456 − 213 — reste = − : chiffre à chiffre · "
            "two hundred forty-three.",
            "Aide · Help : 159 + 8 : 159 + 1 = 160, puis 160 + 7 = 167 · "
            "one hundred sixty-seven."]
        sp["defi"] = ("134 + 58 ?", "", 192)
        sp["hw"] = [("calc", dir3_add(213, 125)), ("calc", c10_add(48, 7)),
                    ("calc", dir3_sub(789, 245)), ("calc", c10_sub(73, 9)),
                    ("calc", (35, "+", 44)), ("calc", (88, MOINS, 42)),
                    79, 44]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("137 billes et 8 billes. Combien ?",
                       "137 marbles and 8 marbles. How many?", "billes",
                       145)
        sp["t1"] = "Invente 1 problème avec +."
        sp["selfcheck"] = [
            ("Je choisis + ou −.", "I choose + or −."),
            ("Je résous au boulier.", "I solve on the abacus."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 28:
        sp["tag"] = "Module 10 · Applications"
        sp["titre"] = ("Mesures et monnaie", "Measures and money")
        sp["ligne_t"] = ("FCFA : on ajoute les achats, on soustrait ce "
                         "qu'on dépense. Mesures : comparer, puis −.",
                         "FCFA: add purchases, subtract spending. "
                         "Measures: compare, then take away.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [44, 350, 219]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c10_sub(78, 9), dir3_add(305, 62),
                                  c10_add(163, 29)])
        sp["c_items"] = [("calc", "68 " + MOINS + " 24", 44),
                         ("calc", "230 " + MOINS + " 120", 110),
                         ("cmp", "44/110 : + grand ?", 110),
                         ("calc", "45 + 32", 77),
                         ("calc", "99 " + MOINS + " 8", 91),
                         ("cmp", "91/19 : + petit ?", 19)]
        sp["astuce"] = "FCFA : entier, sans centimes."
        sp["dictee"] = [d(44), d(110), d(77), d(91)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 20)], unite="oranges")
        sp["problemes"] = [
            ("Monnaie", "78 FCFA. On dépense 9 FCFA. Combien reste-t-il ?",
             "78 FCFA. Spend 9 FCFA. How much is left?", "FCFA", 69),
            ("Monnaie", "305 FCFA et 62 FCFA. Combien ?",
             "305 FCFA and 62 FCFA. How much?", "FCFA", 367),
            ("Mesures", "230 pas ce matin, 120 pas ensuite. Combien de "
             "pas ?",
             "230 steps this morning, 120 steps after. How many steps?",
             "pas", 350)]
        sp["aides"] = [
            "Aide · Help : 78 − 9 : échange 1 dizaine — 18 − 9 = 9, puis 6 "
            "dizaines · sixty-nine.",
            "Aide · Help : 305 + 62 = 367 · three hundred sixty-seven.",
            "Aide · Help : 230 + 120 — tige par tige · three hundred "
            "fifty."]
        sp["defi"] = ("250 FCFA " + MOINS + " 40 FCFA :", "", 210)
        sp["hw"] = [("calc", c10_sub(95, 8)), ("calc", dir3_add(140, 230)),
                    ("calc", (68, MOINS, 24)), ("calc", c10_add(234, 8)),
                    ("calc", (99, MOINS, 9)), ("calc", dir3_sub(650, 210)),
                    69, 367]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("56 FCFA. On dépense 8 FCFA. Combien reste-t-il ?",
                       "56 FCFA. Spend 8 FCFA. How much is left?", "FCFA",
                       48)
        sp["t1"] = "Compte tes pas jusqu'à 100."
        sp["selfcheck"] = [
            ("Je compte les FCFA.", "I can count FCFA."),
            ("Je mesure et je soustrais.", "I measure and subtract."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 29:
        sp["tag"] = "Module 10 · Applications"
        sp["titre"] = ("Le point — les applications",
                       "Check-up — uses and money")
        sp["ligne_t"] = ("Révise problèmes, mesures et monnaie. 1 point "
                         "par réponse.",
                         "Review problems, measures and money. 1 point "
                         "each.")
        sp["cons_A"] = ("Review uses and money: abacuses, then the band.",
                        "Révise applications et monnaie : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [67, 294, 168]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c10_add(48, 7), dir3_sub(969, 425),
                                  c10_sub(87, 9)])
        sp["c_items"] = [("calc", "23 + 34", 57),
                         ("calc", "57 " + MOINS + " 23", 34),
                         ("cmp", "34/57 : + grand ?", 57),
                         ("calc", "78 " + MOINS + " 9", 69),
                         ("calc", "150 + 240", 390),
                         ("cmp", "69/96 : + petit ?", 69)]
        sp["astuce"] = "Choisis + ou −."
        sp["dictee"] = [d(57), d(34), d(69), d(390)]
        sp["eval_items"] = [("calc", dir3_add(132, 214)),
                            ("calc", dir3_sub(756, 203)),
                            ("calc", c10_add(59, 8)),
                            ("calc", (23, "+", 34)),
                            ("calc", c10_sub(78, 9)),
                            ("calc", (57, MOINS, 23)),
                            ("calc", dir3_add(305, 62)),
                            ("calc", (88, MOINS, 42))]
        sp["eval_ans"] = [346, 553, 67, 57, 69, 34, 367, 46]
        sp["eval_consg"] = ("Solve. Write the answer. 1 point each.",
                            "Résous. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Monnaie", "59 FCFA et 8 FCFA. Combien ?",
             "59 FCFA and 8 FCFA. How much?", "FCFA", 67),
            ("Retrait", "456 billes. On enlève 213 billes. Combien "
             "restent ?",
             "456 marbles. Take away 213. How many are left?", "billes",
             243),
            ("Deux étapes", "87 − 9, puis − 100 ? Non : relis — 187 − 9 = "
             "178. Combien ?",
             "187 take 9. How many?", "perles", 178)]
        sp["aides"] = [
            "Aide · Help : 59 + 8 : 59 + 1 = 60, puis 60 + 7 = 67 · "
            "sixty-seven.",
            "Aide · Help : 456 − 213 — chiffre à chiffre · two hundred "
            "forty-three.",
            "Aide · Help : 187 − 9 : échange 1 dizaine — 17 − 9 = 8, puis "
            "17 dizaines : 178 · one hundred seventy-eight."]
        sp["defi"] = ("66 FCFA " + MOINS + " 8 FCFA :", "", 58)
        sp["hw"] = [("calc", dir3_add(123, 245)), ("calc", c10_sub(64, 8)),
                    ("calc", (45, "+", 32)), ("calc", c10_add(137, 8)),
                    ("calc", dir3_sub(879, 306)), ("calc", (66, MOINS, 21)),
                    67, 58]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("95 FCFA. On dépense 6 FCFA. Combien reste-t-il ?",
                       "95 FCFA. Spend 6 FCFA. How much is left?", "FCFA",
                       89)
        sp["t1"] = "Invente 1 problème avec −."
        sp["selfcheck"] = [
            ("Je résous des problèmes.", "I can solve word problems."),
            ("Je compte les FCFA.", "I can count FCFA."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 30:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — amis de 5 et de 10",
                       "Review — friends of 5 and 10")
        sp["ligne_t"] = ("Amis de 5 : 1+4, 2+3. Amis de 10 : 1+9…5+5.",
                         "Friends of 5: 1+4, 2+3. Friends of 10: "
                         "1+9…5+5.")
        sp["cons_A"] = ("Review: abacuses, then the band.",
                        "Révise : bouliers, puis bande.")
        sp["a_sor"] = [92, 145, 307]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract with friends. Write the answer.",
                        "Ajoute ou soustrais avec les amis. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c5_add(31, 4), c5_sub(57, 4),
                                  (8, "+", 2)])
        sp["c_items"] = [("calc", "10 " + MOINS + " 7", 3),
                         ("calc", "4 + 3", 7),
                         ("cmp", "3/7 : + grand ?", 7),
                         ("calc", "10 " + MOINS + " 2", 8),
                         ("calc", "47 + 4", 51),
                         ("cmp", "8/10 : + petit ?", 8)]
        sp["astuce"] = "Ami de 5, ami de 10."
        sp["dictee"] = [d(92), d(145), d(7), d(308)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Amis", "3 billes. Combien pour faire 10 ?",
             "3 marbles. How many to make 10?", "billes", 7),
            ("C5", "68 billes. On enlève 4 billes. Combien restent ?",
             "68 marbles. Take away 4. How many are left?", "billes", 64),
            ("Deux étapes", "31 + 4, puis + 100. Combien ?",
             "31 + 4, then add 100. How many?", "perles", 135)]
        sp["aides"] = [
            "Aide · Help : 10 − 3 = 7 — l'ami de 3 est 7 · seven.",
            "Aide · Help : 68 − 4 : terres 4, ciel 5 — retire 5, remets "
            "l'ami 1 · sixty-four.",
            "Aide · Help : 31 + 4 = 35, puis 35 + 100 = 135 · step by "
            "step."]
        sp["defi"] = ("9 et son ami de 10 :", "", 10)
        sp["hw"] = [("calc", c5_add(23, 42)), ("calc", c5_sub(46, 2)),
                    ("calc", (6, "+", 4)), ("calc", c5_sub(78, 4)),
                    ("calc", (10, MOINS, 6)), ("calc", c5_add(52, 3)),
                    7, 8]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("8 billes. Combien pour faire 10 billes ?",
                       "8 marbles. How many to make 10 marbles?",
                       "billes", 2)
        sp["t1"] = "Récite amis de 5 puis de 10."
        sp["selfcheck"] = [
            ("Je connais les amis de 5 et 10.",
             "I know friends of 5 and 10."),
            ("Je choisis l'ami qui aide.", "I pick the helpful friend."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 31:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — C10", "Review — C10")
        sp["ligne_t"] = ("Terres pleines ? Échange 10 terres = 1 "
                         "dizaine, dans les deux sens.",
                         "Earths full? Exchange 10 earths = 1 ten, both "
                         "ways.")
        sp["cons_A"] = ("Review: abacuses, then the band.",
                        "Révise : bouliers, puis bande.")
        sp["a_sor"] = [205, 67, 418]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract with the exchange. Write the "
                        "answer.",
                        "Ajoute ou soustrais avec l'échange. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_add(68, 7), c10_sub(245, 8),
                                  c10_add(148, 8)])
        sp["c_items"] = [("calc", "75 " + MOINS + " 8", 67),
                         ("calc", "56 + 8", 64),
                         ("cmp", "64/67 : + grand ?", 67),
                         ("calc", "304 " + MOINS + " 8", 296),
                         ("calc", "39 + 6", 45),
                         ("cmp", "45/54 : + petit ?", 45)]
        sp["astuce"] = "Échange 1 dizaine."
        sp["dictee"] = [d(67), d(64), d(296), d(45)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("C10", "56 billes et 8 billes. Combien ?",
             "56 marbles and 8 marbles. How many?", "billes", 64),
            ("C10", "245 billes. On enlève 8 billes. Combien restent ?",
             "245 marbles. Take away 8. How many are left?", "billes",
             237),
            ("Deux étapes", "68 + 7, puis + 100. Combien ?",
             "68 + 7, then add 100. How many?", "perles", 175)]
        sp["aides"] = [
            "Aide · Help : 56 + 8 : 56 + 4 = 60, puis 60 + 4 = 64 · "
            "sixty-four.",
            "Aide · Help : 245 − 8 : échange 1 dizaine — 15 − 8 = 7 · two "
            "hundred thirty-seven.",
            "Aide · Help : 68 + 7 = 75, puis 75 + 100 = 175 · step by "
            "step."]
        sp["defi"] = ("156 " + MOINS + " 9 :", "", 147)
        sp["hw"] = [("calc", c10_add(47, 8)), ("calc", c10_sub(63, 9)),
                    ("calc", c10_add(184, 9)), ("calc", c10_sub(92, 6)),
                    ("calc", c10_add(253, 8)), ("calc", c10_sub(414, 7)),
                    64, 67]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("48 billes et 9 billes. Combien ?",
                       "48 marbles and 9 marbles. How many?", "billes",
                       57)
        sp["t1"] = "Calcule 2 échanges dans ta tête."
        sp["selfcheck"] = [
            ("Je fais l'échange dans les deux sens.",
             "I exchange both ways."),
            ("Je pose tige par tige.", "I work rod by rod."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 32:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — retenues et sans retenue",
                       "Review — carry and no carry")
        sp["ligne_t"] = ("DIRECT, C5 ou C10 ? Nomme la technique, puis "
                         "pose.",
                         "Direct, C5 or C10? Name the method, then set "
                         "it.")
        sp["cons_A"] = ("Review: abacuses, then the band.",
                        "Révise : bouliers, puis bande.")
        sp["a_sor"] = [56, 340, 209]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Choose the strategy. Write the answer.",
                        "Choisis la technique. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_add(120, 204), c10_add(65, 8),
                                  c5_sub(96, 42)])
        sp["c_items"] = [("calc", "23 + 45", 68),
                         ("calc", "31 + 9", 40),
                         ("cmp", "40/68 : + grand ?", 68),
                         ("calc", "68 " + MOINS + " 3", 65),
                         ("calc", "86 " + MOINS + " 8", 78),
                         ("cmp", "65/78 : + petit ?", 65)]
        sp["astuce"] = "DIRECT, ami de 5 ou de 10."
        sp["dictee"] = [d(68), d(40), d(65), d(78)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Choix", "120 billes et 204 billes. Combien ?",
             "120 marbles and 204 marbles. How many?", "billes", 324),
            ("C10", "65 billes et 8 billes. Combien ?",
             "65 marbles and 8 marbles. How many?", "billes", 73),
            ("Deux étapes", "31 + 9, puis − 100 ? Non : relis — 131 + 9 = "
             "140. Combien ?",
             "131 and 9 more. How many?", "perles", 140)]
        sp["aides"] = [
            "Aide · Help : 120 + 204 — terres libres, tige par tige · "
            "three hundred twenty-four.",
            "Aide · Help : 65 + 8 : 65 + 5 = 70, puis 70 + 3 = 73 · "
            "seventy-three.",
            "Aide · Help : 131 + 9 : 131 + 9 = 140 · one hundred forty."]
        sp["defi"] = ("44 + 9 :", "", 53)
        sp["hw"] = [("calc", dir3_add(231, 145)), ("calc", c10_sub(52, 8)),
                    ("calc", c5_add(14, 42)), ("calc", c10_add(36, 7)),
                    ("calc", dir3_sub(969, 425)), ("calc", c5_sub(68, 4)),
                    73, 324]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("213 billes et 125 billes. Combien ?",
                       "213 marbles and 125 marbles. How many?", "billes",
                       338)
        sp["t1"] = "Nomme la technique : 4 calculs."
        sp["selfcheck"] = [
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je pose tige par tige.", "I work rod by rod."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 33:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan 1 — tout ensemble",
                       "Check-up 1 — all together")
        sp["ligne_t"] = ("Révision générale : nombres, +, −, C5, C10. "
                         "1 point par réponse.",
                         "General review: numbers, +, −, C5, C10. 1 "
                         "point each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [71, 845, 236]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Choose the strategy. Write the answer.",
                        "Choisis la technique. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_add(213, 125), c10_sub(52, 8),
                                  c10_add(305, 8)])
        sp["c_items"] = [("calc", "43 + 36", 79),
                         ("calc", "87 " + MOINS + " 9", 78),
                         ("cmp", "78/87 : + grand ?", 87),
                         ("calc", "68 " + MOINS + " 24", 44),
                         ("calc", "313 + 9", 322),
                         ("cmp", "44/322 : + petit ?", 44)]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(71), d(845), d(236), d(78)]
        sp["eval_items"] = [("soroban", 71),
                            ("calc", (23, "+", 3)),
                            ("calc", (46, MOINS, 4)),
                            ("calc", dir3_add(32, 45)),
                            ("soroban", 90),
                            ("calc", c10_sub(87, 9)),
                            ("calc", (44, "+", 3)),
                            ("calc", c10_add(68, 7))]
        sp["eval_ans"] = [71, 26, 42, 77, 90, 78, 47, 75]
        sp["eval_consg"] = ("Choose the strategy and write the answer. "
                            "1 point each.",
                            "Choisis la technique et écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Valeur", "7 centaines et 1 unité de billes. Combien ?",
             "7 hundreds and 1 one of marbles. How many?", "billes", 701),
            ("Monnaie", "86 FCFA. On dépense 9 FCFA. Combien ?",
             "86 FCFA. Spend 9 FCFA. How much is left?", "FCFA", 77),
            ("Deux étapes", "52 + 41, puis − 100 ? Non : relis — 152 + 41 "
             "= 193. Combien ?",
             "152 and 41 more. How many?", "perles", 193)]
        sp["aides"] = [
            "Aide · Help : 7 centaines = 700, plus 1 — 701 · seven "
            "hundred one.",
            "Aide · Help : 86 − 9 : échange 1 dizaine — 16 − 9 = 7, puis 7 "
            "dizaines · seventy-seven.",
            "Aide · Help : 152 + 41 — tige par tige · one hundred "
            "ninety-three."]
        sp["defi"] = ("8 centaines et 5 unités :", "", 805)
        sp["hw"] = [("calc", dir3_add(123, 245)), ("calc", c10_sub(75, 8)),
                    ("calc", c5_add(31, 4)), ("calc", c10_add(148, 8)),
                    ("calc", dir3_sub(968, 425)), ("calc", (66, MOINS, 21)),
                    79, 78]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("3 centaines et 2 unités d'œufs. Combien d'œufs ?",
                       "3 hundreds and 2 ones of eggs. How many eggs?",
                       "œufs", 302)
        sp["t1"] = "Révise tes 4 astuces."
        sp["selfcheck"] = [
            ("Je sais tout faire !", "I can do it all!"),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 34:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Dictée finale", "Final dictation")
        sp["ligne_t"] = ("Dictée : nombres à 3 chiffres et calculs avec "
                         "échange.",
                         "Dictation: 3-digit numbers and sums with the "
                         "exchange.")
        sp["cons_A"] = ("Listen and write: abacuses, then the band.",
                        "Écoute et écris : bouliers, puis bande.")
        sp["a_sor"] = [38, 619, 250]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract with the exchange. Write the "
                        "answer.",
                        "Ajoute ou soustrais avec l'échange. Écris la "
                        "réponse.")
        sp["b_items"] = ("calc", [c10_add(137, 8), c10_sub(224, 9),
                                  dir3_add(310, 78)])
        sp["c_items"] = [("calc", "29 + 6", 35),
                         ("calc", "41 " + MOINS + " 7", 34),
                         ("cmp", "34/35 : + grand ?", 35),
                         ("calc", "245 + 8", 253),
                         ("calc", "84 " + MOINS + " 8", 76),
                         ("cmp", "253/235 : + petit ?", 235)]
        sp["astuce"] = "J'entends, je pose."
        sp["dictee"] = [d(38), d(619), d(250), d(35)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Écoute", "5 centaines et 2 dizaines de billes. Combien ?",
             "5 hundreds and 2 tens of marbles. How many?", "billes",
             520),
            ("C10", "137 billes et 8 billes. Combien ?",
             "137 marbles and 8 marbles. How many?", "billes", 145),
            ("Deux étapes", "29 + 6, puis + 100. Combien ?",
             "29 + 6, then add 100. How many?", "perles", 135)]
        sp["aides"] = [
            "Aide · Help : 5 centaines = 500, 2 dizaines = 20 — 520 · five "
            "hundred twenty.",
            "Aide · Help : 137 + 8 : 137 + 3 = 140, puis 140 + 5 = 145 · "
            "one hundred forty-five.",
            "Aide · Help : 29 + 6 = 35, puis 35 + 100 = 135 · step by "
            "step."]
        sp["defi"] = ("Écoute : 4 centaines et 8 unités :", "", 408)
        sp["hw"] = [("calc", c10_add(67, 8)), ("calc", c10_sub(93, 7)),
                    ("calc", dir3_add(214, 133)), ("calc", c10_sub(152, 9)),
                    ("calc", c10_add(306, 7)), ("calc", c10_sub(281, 6)),
                    35, 253]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("316 billes. On enlève 9. Combien restent ?",
                       "316 marbles. Take away 9. How many are left?",
                       "billes", 307)
        sp["t1"] = "Dictée : 5 nombres en tout."
        sp["selfcheck"] = [
            ("J'écris les dictées sans erreur.",
             "I write dictations without error."),
            ("Je pose au boulier d'abord.", "I set on the abacus first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 35:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan final — l'année CE1",
                       "Final check-up — the CE1 year")
        sp["ligne_t"] = ("Bilan final : nombres 0-1000, +, −, C5, C10. "
                         "1 point par réponse.",
                         "Final check: numbers 0-1000, +, −, C5, C10. 1 "
                         "point each.")
        sp["cons_A"] = ("Review the whole year: abacuses, then the band.",
                        "Révise l'année : bouliers, puis bande.")
        sp["a_sor"] = [63, 408, 907]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Choose the strategy. Write the answer.",
                        "Choisis la technique. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_add(123, 245), c10_sub(316, 9),
                                  c5_add(23, 42)])
        sp["c_items"] = [("calc", "63 + 24", 87),
                         ("calc", "45 + 9", 54),
                         ("cmp", "87/54 : + grand ?", 87),
                         ("calc", "68 " + MOINS + " 24", 44),
                         ("calc", "36 " + MOINS + " 9", 27),
                         ("cmp", "27/44 : + petit ?", 27)]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(63), d(408), d(907), d(27)]
        sp["eval_items"] = [("soroban", 63),
                            ("calc", c5_add(31, 4)),
                            ("calc", dir3_add(213, 125)),
                            ("calc", (45, "+", 32)),
                            ("soroban", 40),
                            ("calc", c10_sub(74, 9)),
                            ("calc", dir3_add(120, 204)),
                            ("calc", (66, MOINS, 21))]
        sp["eval_ans"] = [63, 35, 338, 77, 40, 65, 324, 45]
        sp["eval_consg"] = ("Choose the strategy and write the answer. "
                            "1 point each.",
                            "Choisis la technique et écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "6 centaines et 3 unités de billes. Combien ?",
             "6 hundreds and 3 ones of marbles. How many?", "billes",
             603),
            ("Monnaie", "78 FCFA. On dépense 4 FCFA. Combien reste-t-il ?",
             "78 FCFA. Spend 4 FCFA. How much is left?", "FCFA", 74),
            ("Deux étapes", "63 + 24, puis + 100. Combien ?",
             "63 + 24, then add 100. How many?", "perles", 187)]
        sp["aides"] = [
            "Aide · Help : 6 centaines = 600, plus 3 — 603 · six hundred "
            "three.",
            "Aide · Help : 78 − 4 : terres 4, ciel 5 — retire 5, remets "
            "l'ami 1 · seventy-four.",
            "Aide · Help : 63 + 24 = 87, puis 87 + 100 = 187 · step by "
            "step."]
        sp["defi"] = ("7 dizaines et 2 unités, + 20 :", "", 92)
        sp["hw"] = [("calc", dir3_add(340, 109)), ("calc", c10_sub(85, 8)),
                    ("calc", c5_sub(57, 4)), ("calc", c10_add(163, 29)),
                    ("calc", dir3_sub(789, 245)), ("calc", (52, "+", 41)),
                    87, 27]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("6 centaines et 3 dizaines de billes. Combien ?",
                       "6 hundreds and 3 tens of marbles. How many?",
                       "billes", 630)
        sp["t1"] = "Compte de 1 à 1000, de 10 en 10."
        sp["selfcheck"] = [
            ("Je sais toute l'année CE1.", "I know the whole CE1 year."),
            ("Je nomme la technique d'abord.",
             "I name the method first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(24, 36)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CE1", niv=4)


if __name__ == "__main__":
    main()
