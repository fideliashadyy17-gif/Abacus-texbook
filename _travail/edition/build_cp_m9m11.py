#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CP — Modules M9 (S24-26 : écoute / dictées + calculs oraux), M10
(S27-29 : applications +/− et monnaie) et M11 (S30-35 : révision et
bilans S33/S35). Évaluations notées /8 en S26, S29, S33, S35.
DIRECT + C5 (c5_add/c5_sub exigent la technique, dir_* l'interdisent).
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g
from build_cp_m5m8 import c5_add, c5_sub, dir_add, dir_sub

MOINS = "\u2212"

def make_spec(S):
    assert 24 <= S <= 35
    BF = {24: 11, 25: 31, 26: 51, 27: 71, 28: 91, 29: 11, 30: 31,
          31: 51, 32: 71, 33: 91, 34: 11, 35: 31}
    HOLES = {24: (1, 5, 8), 25: (2, 6, 9), 26: (0, 4, 7), 27: (1, 3, 8),
             28: (2, 5, 9), 29: (0, 6, 8), 30: (1, 4, 7), 31: (2, 5, 9),
             32: (0, 3, 8), 33: (2, 6, 9), 34: (1, 5, 8), 35: (0, 4, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)
    P1 = dict(nb=2, k=10,
              q_en="Each basket holds 10 oranges. Count all the oranges.",
              q_fr="Chaque panier contient 10 oranges. Compte toutes les "
                   "oranges.",
              rows=[("10 + 10 =", 10 + 10)], unite="oranges")

    if S == 24:
        sp["tag"] = "Module 9 · Écoute / dictation"
        sp["titre"] = ("J'entends — nombres", "I hear — numbers")
        sp["ligne_t"] = ("Écoute, montre au boulier, écris. Puis calcule "
                         "à l'oral !",
                         "Listen, show it, write it. Then work out out "
                         "loud!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [45, 87, 12]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(23, 3), c5_sub(56, 3),
                                  c5_add(24, 41)])
        sp["c_items"] = [("calc", "31 + 4", 35), ("calc", "47 " + MOINS +
                         " 3", 44), ("cmp", "52 ou 25 : + grand ?", 52),
                         ("calc", "13 + 24", 37), ("calc", "66 " + MOINS +
                         " 42", 24), ("cmp", "18 ou 81 : + petit ?", 18)]
        sp["astuce"] = "J'entends, je pose."
        sp["dictee"] = [d(45), d(87), d(12), d(29)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Écoute", "Le maître dit 38. 3 dizaines et 8 unités. "
             "Nombre ?",
             "The teacher says 38: 3 tens, 8 ones. Number?", "", 38),
            ("Monnaie", "35 FCFA et 42 FCFA. Combien en tout ?",
             "35 FCFA and 42 FCFA. How much in all?", "FCFA", 77),
            ("Deux étapes", "34 + 4, puis " + MOINS + " 30. Combien ?",
             "34 + 4, then take away 30. How many?", "perles", 8)]
        sp["aides"] = [
            "Aide · Help : 3 dizaines, puis 8 · thirty-eight.",
            "Aide · Help : 5 + 2 : pose 5, retire 3 · 77.",
            "Aide · Help : 34 + 4 = 38, puis 38 − 30 = 8 · step by "
            "step."]
        sp["defi"] = ("Écoute : 7 dizaines et 2 unités :", "", 72)
        sp["hw"] = [("calc", c5_add(22, 3)), ("calc", c5_sub(46, 4)),
                    ("calc", (31, "+", 25)), ("calc", c5_sub(68, 4)),
                    ("calc", c5_add(41, 4)), ("calc", (54, MOINS, 21)),
                    ("calc", c5_add(13, 4)), ("calc", c5_sub(87, 24))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("Écoute : 4 dizaines et 6 unités. Combien ?",
                       "Listen: 4 tens and 6 ones. How many?", "", 46)
        sp["t1"] = "Écoute et écris 5 nombres à voix haute."
        sp["selfcheck"] = [
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("Je pose au boulier.", "I can set it on the abacus."),
            ("Je calcule à l'oral.", "I can work out out loud."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 25:
        sp["tag"] = "Module 9 · Écoute / dictation"
        sp["titre"] = ("J'entends — calculs C5",
                       "I hear — C5 sums")
        sp["ligne_t"] = ("Le maître dit « 23 + 3 » : tu poses, tu "
                         "calcules, tu écris 26.",
                         "The teacher says 23 + 3: set it, work it out, "
                         "write 26.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [26, 63, 50]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(42, 3), c5_sub(67, 24),
                                  c5_add(31, 4)])
        sp["c_items"] = [("calc", "24 + 3", 27), ("calc", "38 " + MOINS +
                         " 4", 34), ("cmp", "45 ou 54 : + petit ?", 45),
                         ("calc", "55 + 22", 77), ("calc", "86 " + MOINS +
                         " 43", 43), ("cmp", "30 ou 40 : + grand ?", 40)]
        sp["astuce"] = "J'entends, je calcule."
        sp["dictee"] = [d(26), d(63), d(50), d(74)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Écoute", "Le maître dit « 12 + 3 ». Réponse ?",
             "The teacher says 12 + 3. Answer?", "", 15),
            ("Monnaie", "45 FCFA. On dépense 3 FCFA. Combien "
             "reste-t-il ?",
             "45 FCFA. Spend 3 FCFA. How much is left?", "FCFA", 42),
            ("Deux étapes", "66 − 4, puis + 30. Combien ?",
             "66 take 4, then add 30. How many?", "perles", 92)]
        sp["aides"] = [
            "Aide · Help : 2 + 3 : pose 5, retire 3 · 12 + 3 = 15.",
            "Aide · Help : 5 − 3 : terres 2 : retire 5, remets 2 · "
            "forty-two.",
            "Aide · Help : 66 − 4 = 62, puis 62 + 30 = 92 · step by "
            "step."]
        sp["defi"] = ("Écoute : 44 + 4 :", "", 48)
        sp["hw"] = [("calc", c5_add(33, 4)), ("calc", c5_sub(57, 3)),
                    ("calc", c5_add(24, 4)), ("calc", c5_sub(78, 34)),
                    ("calc", c5_add(12, 3)), ("calc", c5_sub(66, 22)),
                    ("calc", (43, "+", 34)), ("calc", c5_sub(96, 42))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("Écoute : « 34 + 4 ». Réponse ?",
                       "Listen: 34 + 4. Answer?", "", 38)
        sp["t1"] = "Écoute et calcule 5 sommes à voix haute."
        sp["selfcheck"] = [
            ("J'entends et je calcule.", "I hear and I work out."),
            ("J'utilise l'ami de 5.", "I use the friend of 5."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 26:
        sp["tag"] = "Module 9 · Écoute / dictation"
        sp["titre"] = ("Le point — l'écoute", "Check-up — listening")
        sp["ligne_t"] = ("Écoute, pose, calcule. 1 point par réponse.",
                         "Listen, set, work out. 1 point each.")
        sp["cons_A"] = ("Review listening: abacuses, then the band.",
                        "Révise l'écoute : bouliers, puis bande.")
        sp["a_sor"] = [78, 34, 91]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(34, 3), dir_sub(67, 21),
                                  c5_sub(48, 4)])
        sp["c_items"] = [("cmp", "quatre-vingt-douze", 92),
                         ("calc", "23 + 54", 77), ("cmp", "six dizaines",
                         60), ("calc", "37 " + MOINS + " 3", 34),
                         ("cmp", "neuf dizaines", 90),
                         ("calc", "44 + 33", 77)]
        sp["astuce"] = "J'entends, je pose."
        sp["dictee"] = [d(78), d(34), d(91), d(53)]
        sp["eval_items"] = [("soroban", 62), ("calc", c5_add(23, 4)),
                            ("calc", c5_sub(46, 3)),
                            ("calc", (31, "+", 25)),
                            ("soroban", 50), ("calc", c5_sub(68, 4)),
                            ("calc", c5_add(42, 3)),
                            ("soroban", 89)]
        sp["eval_ans"] = [62, 27, 43, 56, 50, 64, 45, 89]
        sp["eval_consg"] = ("Read, listen, work out. Write the answer. "
                            "1 point each.",
                            "Lis, écoute, calcule. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Écoute", "Le maître dit 56. 5 dizaines et 6 unités. "
             "Nombre ?",
             "The teacher says 56: 5 tens, 6 ones. Number?", "", 56),
            ("Monnaie", "78 FCFA. On dépense 34 FCFA. Combien "
             "reste-t-il ?",
             "78 FCFA. Spend 34 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "88 perles. On enlève 4, puis 40. Combien ?",
             "88 beads. Take away 4, then 40. How many?", "perles", 44)]
        sp["aides"] = [
            "Aide · Help : 5 dizaines, puis 6 · fifty-six.",
            "Aide · Help : 8 − 4 : retire 5, remets 1 · seventy-four.",
            "Aide · Help : 88 − 4 = 84, puis 84 − 40 = 44 · step by "
            "step."]
        sp["defi"] = ("Écoute : 6 dizaines et 5 unités :", "", 65)
        sp["hw"] = [("calc", c5_add(21, 4)), ("calc", c5_sub(55, 4)),
                    ("calc", (22, "+", 33)), ("calc", c5_sub(77, 4)),
                    ("calc", c5_add(34, 2)), ("calc", c5_sub(98, 4)),
                    ("calc", (46, MOINS, 21)), ("calc", c5_add(44, 3))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("Écoute : « 25 + 4 ». Réponse ?",
                       "Listen: 25 + 4. Answer?", "", 29)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 27:
        sp["tag"] = "Module 10 · Applications"
        sp["titre"] = ("Problèmes — plus ou moins",
                       "Problems — plus or minus")
        sp["ligne_t"] = ("Lis : tout ensemble ? Ajoute. On enlève ? "
                         "Soustrais.",
                         "Read: all together? Add. Take away? Subtract.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [57, 32, 84]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(34, 23), c5_sub(57, 23),
                                  (24, "+", 32)])
        sp["c_items"] = [("calc", "42 + 34", 76), ("calc", "85 " + MOINS +
                         " 42", 43), ("cmp", "17 ou 71 : + grand ?", 71),
                         ("calc", "31 + 44", 75), ("calc", "76 " + MOINS +
                         " 32", 44), ("cmp", "48 ou 84 : + petit ?", 48)]
        sp["astuce"] = "Choisis + ou −."
        sp["dictee"] = [d(57), d(32), d(84), d(45)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Réunion", "31 billes et 44 billes. Combien de billes ?",
             "31 marbles and 44 marbles. How many?", "billes", 75),
            ("Retrait", "86 crayons. On enlève 42 crayons. Combien "
             "restent ?",
             "86 pencils. Take away 42. How many are left?", "crayons",
             44),
            ("Deux étapes", "57 + 23, puis " + MOINS + " 30. Combien ?",
             "57 + 23, then take away 30. How many?", "perles", 50)]
        sp["aides"] = [
            "Aide · Help : 1 + 4 : pose 5, retire 4 · 31 + 44 = 75.",
            "Aide · Help : 6 − 2 : terres 4 : retire 5, remets 3 · "
            "forty-four.",
            "Aide · Help : 57 + 23 = 80, puis 80 − 30 = 50 · step by "
            "step."]
        sp["defi"] = ("35 + 44 :", "", 79)
        sp["hw"] = [("calc", c5_add(23, 34)), ("calc", c5_sub(78, 24)),
                    ("calc", (35, "+", 41)), ("calc", c5_sub(96, 42)),
                    ("calc", c5_add(44, 32)), ("calc", c5_sub(68, 4)),
                    ("calc", (52, "+", 34)), ("calc", c5_sub(87, 13))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("43 billes et 34 billes. Combien ?",
                       "43 marbles and 34 marbles. How many?", "billes",
                       77)
        sp["t1"] = "Invente 2 problèmes + et 2 problèmes −."
        sp["selfcheck"] = [
            ("Je lis le problème.", "I read the problem."),
            ("Je choisis + ou −.", "I choose + or −."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 28:
        sp["tag"] = "Module 10 · Applications"
        sp["titre"] = ("Monnaie et mesures", "Money and measures")
        sp["ligne_t"] = ("Les FCFA : on ajoute les achats, on soustrait "
                         "ce qu'on dépense.",
                         "FCFA: add purchases, subtract what you spend.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [76, 48, 95]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(31, 4), c5_sub(78, 34),
                                  (45, "+", 23)])
        sp["c_items"] = [("calc", "24 + 32", 56),
                         ("calc", "88 " + MOINS + " 43", 45),
                         ("cmp", "63 ou 36 : + grand ?", 63),
                         ("calc", "54 + 25", 79), ("calc", "97 " + MOINS +
                         " 53", 44), ("cmp", "29 ou 92 : + petit ?", 29)]
        sp["astuce"] = "FCFA : entier, sans centimes."
        sp["dictee"] = [d(76), d(48), d(95), d(23)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Monnaie", "24 FCFA + 32 FCFA. Combien en tout ?",
             "24 FCFA + 32 FCFA. How much in all?", "FCFA", 56),
            ("Monnaie", "88 FCFA. On dépense 43 FCFA. Combien "
             "reste-t-il ?",
             "88 FCFA. Spend 43 FCFA. How much is left?", "FCFA", 45),
            ("Mesures", "57 cm de ruban. On coupe 32 cm. Combien "
             "reste-t-il ?",
             "57 cm of ribbon. Cut 32 cm. How much is left?", "cm", 25)]
        sp["aides"] = [
            "Aide · Help : 4 + 2 : pose 5, retire 3 · fifty-six.",
            "Aide · Help : 8 − 3 : retire 5, remets 2 · forty-five.",
            "Aide · Help : 57 − 32 : dizaines 30, unités 5 · twenty-"
            "five."]
        sp["defi"] = ("68 " + MOINS + " 24 :", "", 44)
        sp["hw"] = [("calc", c5_add(22, 4)), ("calc", c5_sub(86, 42)),
                    ("calc", (33, "+", 45)), ("calc", c5_sub(78, 4)),
                    ("calc", c5_add(41, 4)), ("calc", c5_sub(98, 34)),
                    ("calc", (52, MOINS, 31)), ("calc", c5_add(13, 2))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("45 FCFA + 34 FCFA. Combien de FCFA ?",
                       "45 FCFA + 34 FCFA. How much?", "FCFA", 79)
        sp["t1"] = "Invente 2 problèmes de FCFA."
        sp["selfcheck"] = [
            ("Je compte les FCFA.", "I can count FCFA."),
            ("Je trouve le rendu.", "I can find the change."),
            ("Je mesure et je soustrais.", "I measure and subtract."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 29:
        sp["tag"] = "Module 10 · Applications"
        sp["titre"] = ("Le point — les applications",
                       "Check-up — uses")
        sp["ligne_t"] = ("Lis, choisis l'opération, calcule. 1 point par "
                         "réponse.",
                         "Read, choose, work out. 1 point each.")
        sp["cons_A"] = ("Review uses: abacuses, then the band.",
                        "Révise les applications : bouliers, puis bande.")
        sp["a_sor"] = [69, 25, 90]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(42, 4), c5_sub(68, 4),
                                  (31, "+", 45)])
        sp["c_items"] = [("calc", "52 + 34", 86), ("cmp", "7 dizaines",
                         70), ("calc", "96 " + MOINS + " 42", 54),
                         ("cmp", "8 dizaines", 80), ("calc", "17 + 61",
                         78), ("calc", "75 " + MOINS + " 43", 32)]
        sp["astuce"] = "Choisis + ou −."
        sp["dictee"] = [d(69), d(25), d(90), d(37)]
        sp["eval_items"] = [("calc", c5_add(23, 34)),
                            ("calc", c5_sub(57, 23)),
                            ("calc", (44, "+", 32)),
                            ("calc", c5_sub(88, 4)),
                            ("calc", c5_add(31, 4)),
                            ("calc", (56, MOINS, 21)),
                            ("calc", c5_sub(78, 24)),
                            ("calc", c5_add(42, 3))]
        sp["eval_ans"] = [g.calc_val(*p) for _k, p in sp["eval_items"]]
        sp["eval_consg"] = ("Work out. Write the answer. 1 point each.",
                            "Calcule. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Monnaie", "65 FCFA. On dépense 42 FCFA. Combien "
             "reste-t-il ?",
             "65 FCFA. Spend 42 FCFA. How much is left?", "FCFA", 23),
            ("Réunion", "24 cahiers + 33 cahiers. Combien de cahiers ?",
             "24 notebooks + 33 notebooks. How many?", "cahiers", 57),
            ("Deux étapes", "95 perles. On enlève 42, puis 31. Combien ?",
             "95 beads. Take away 42, then 31. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 5 − 2 : terres 3 : retire 5, remets 3 · "
            "twenty-three.",
            "Aide · Help : 4 + 3 : pose 5, retire 1 · fifty-seven.",
            "Aide · Help : 95 − 42 = 53, puis 53 − 31 = 22 · step by "
            "step."]
        sp["defi"] = ("83 " + MOINS + " 41 :", "", 42)
        sp["hw"] = [("calc", c5_add(34, 24)), ("calc", c5_sub(78, 34)),
                    ("calc", (45, "+", 33)), ("calc", c5_sub(96, 43)),
                    ("calc", c5_add(22, 3)), ("calc", c5_sub(87, 3)),
                    ("calc", (63, MOINS, 21)), ("calc", c5_add(44, 4))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("54 FCFA + 25 FCFA. Combien de FCFA ?",
                       "54 FCFA + 25 FCFA. How much?", "FCFA", 79)
        sp["t1"] = "Résous 2 problèmes de la maison."

    elif S == 30:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — nombres et addition",
                       "Review — numbers and addition")
        sp["ligne_t"] = ("Tout revoir : lis le boulier, décompose, "
                         "ajoute.",
                         "Review all: read, decompose, add.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [93, 46, 28]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(23, 42), c5_sub(87, 34),
                                  (52, "+", 26)])
        sp["c_items"] = [("cmp", "9 dizaines et 3 unités", 93),
                         ("calc", "34 + 45", 79), ("cmp", "4 dizaines",
                         40), ("calc", "78 " + MOINS + " 43", 35),
                         ("cmp", "26 ou 62 : + grand ?", 62),
                         ("calc", "23 + 54", 77)]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(93), d(46), d(28), d(60)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Valeur", "9 dizaines et 3 unités de billes. Combien ?",
             "9 tens and 3 ones of marbles. How many?", "billes", 93),
            ("Réunion", "41 billes et 35 billes. Combien ?",
             "41 marbles and 35 marbles. How many?", "billes", 76),
            ("Deux étapes", "99 perles. On enlève 43, puis 32. Combien ?",
             "99 beads. Take away 43, then 32. How many?", "perles", 24)]
        sp["aides"] = [
            "Aide · Help : 90, puis 91 à 93 · ninety-three.",
            "Aide · Help : 5 + 5 : 10 unités = 1 dizaine · 76.",
            "Aide · Help : 99 − 43 = 56, puis 56 − 32 = 24 · step by "
            "step."]
        sp["defi"] = ("7 dizaines et 9 unités :", "", 79)
        sp["hw"] = [("calc", c5_add(33, 24)), ("calc", c5_sub(78, 4)),
                    ("calc", (41, "+", 35)), ("calc", c5_sub(96, 42)),
                    ("calc", c5_add(24, 32)), ("calc", c5_sub(68, 24)),
                    ("calc", (54, "+", 23)), ("calc", c5_sub(88, 4))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("6 dizaines et 2 unités de perles. Combien ?",
                       "6 tens and 2 ones of beads. How many?",
                       "perles", 62)
        sp["t1"] = "Compte de 1 à 100 à voix haute."
        sp["selfcheck"] = [
            ("Je lis les bouliers 0-99.", "I read abacuses 0-99."),
            ("J'additionne avec C5.", "I add with the friend of 5."),
            ("Je décompose en dizaines.", "I can split tens."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 31:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — soustraction et C5",
                       "Review — subtraction and C5")
        sp["ligne_t"] = ("Retire 5, remets l'ami : la technique de "
                         "l'année !",
                         "Take 5 away, put the friend back: the move of "
                         "the year!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [57, 84, 12]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_sub(57, 24), c5_add(34, 23),
                                  c5_sub(88, 4)])
        sp["c_items"] = [("calc", "67 " + MOINS + " 43", 24),
                         ("calc", "23 + 45", 68), ("cmp", "38 ou 83 : "
                         "+ petit ?", 38), ("calc", "46 " + MOINS +
                         " 22", 24), ("calc", "31 + 44", 75),
                         ("cmp", "75 ou 57 : + grand ?", 75)]
        sp["astuce"] = "Retire 5, remets l'ami."
        sp["dictee"] = [d(57), d(84), d(12), d(95)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Retrait", "78 œufs. On en casse 43. Combien restent ?",
             "78 eggs. 43 break. How many are left?", "œufs", 35),
            ("Monnaie", "65 FCFA. On dépense 23 FCFA. Combien "
             "reste-t-il ?",
             "65 FCFA. Spend 23 FCFA. How much is left?", "FCFA", 42),
            ("Deux étapes", "97 perles. On enlève 43, puis 30. Combien ?",
             "97 beads. Take away 43, then 30. How many?", "perles", 24)]
        sp["aides"] = [
            "Aide · Help : 8 − 3 : retire 5, remets 2 · thirty-five.",
            "Aide · Help : 5 − 3 : terres 2 : retire 5, remets 3 · "
            "forty-two.",
            "Aide · Help : 97 − 43 = 54, puis 54 − 30 = 24 · step by "
            "step."]
        sp["defi"] = ("99 " + MOINS + " 34 :", "", 65)
        sp["hw"] = [("calc", c5_sub(78, 24)), ("calc", c5_add(32, 24)),
                    ("calc", c5_sub(66, 23)), ("calc", (45, "+", 34)),
                    ("calc", c5_sub(98, 4)), ("calc", c5_add(23, 42)),
                    ("calc", c5_sub(87, 34)), ("calc", (52, MOINS, 31))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("86 perles. On enlève 43. Combien restent ?",
                       "86 beads. Take away 43. How many are left?",
                       "perles", 43)
        sp["t1"] = "Récite 5 soustractions avec l'ami de 5."
        sp["selfcheck"] = [
            ("Je soustrais avec C5.", "I subtract with C5."),
            ("J'additionne avec C5.", "I add with C5."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 32:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — choix de la technique",
                       "Review — strategy choice")
        sp["ligne_t"] = ("DIRECT ou ami de 5 ? Les terres te répondent.",
                         "Direct or friend of 5? The earth beads answer.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [66, 39, 82]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Choose the strategy.",
                        "Ajoute ou soustrais. Choisis la technique.")
        sp["b_items"] = ("calc", [c5_add(23, 34), dir_sub(67, 21),
                                  c5_sub(48, 4)])
        sp["c_items"] = [("calc", "14 + 32", 46), ("calc", "27 " + MOINS +
                         " 3", 24), ("cmp", "63 ou 36 : + grand ?", 63),
                         ("calc", "35 + 41", 76), ("calc", "78 " + MOINS +
                         " 34", 44), ("cmp", "82 ou 28 : + petit ?", 28)]
        sp["astuce"] = "DIRECT ou ami de 5."
        sp["dictee"] = [d(66), d(39), d(82), d(47)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Choix", "44 billes + 32 billes. Combien ?",
             "44 marbles + 32 marbles. How many?", "billes", 76),
            ("Monnaie", "78 FCFA. On dépense 34 FCFA. Combien "
             "reste-t-il ?",
             "78 FCFA. Spend 34 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "86 perles. On enlève 3, puis 40. Combien ?",
             "86 beads. Take away 3, then 40. How many?", "perles", 43)]
        sp["aides"] = [
            "Aide · Help : 4 + 2 : pose 5, retire 3 · 44 + 32 = 76.",
            "Aide · Help : 8 − 4 : retire 5, remets 1 · seventy-four.",
            "Aide · Help : 86 − 3 = 83, puis 83 − 40 = 43 · step by "
            "step."]
        sp["defi"] = ("36 + 43 :", "", 79)
        sp["hw"] = [("calc", c5_add(34, 23)), ("calc", (45, "+", 32)),
                    ("calc", c5_sub(78, 34)), ("calc", c5_add(42, 4)),
                    ("calc", c5_sub(96, 42)), ("calc", (31, "+", 45)),
                    ("calc", c5_sub(57, 23)), ("calc", c5_add(22, 3))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("24 billes + 52 billes. Combien ?",
                       "24 marbles + 52 marbles. How many?", "billes",
                       76)
        sp["t1"] = "Choisis la technique : 5 calculs."
        sp["selfcheck"] = [
            ("Je choisis DIRECT ou ami de 5.",
             "I choose direct or friend of 5."),
            ("Je calcule vite et juste.", "I work out fast and right."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 33:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan 1 — tout ensemble",
                       "Check-up 1 — all together")
        sp["ligne_t"] = ("Bouliers, C5, problèmes. 1 point par réponse.",
                         "Abacuses, C5, problems. 1 point each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [71, 38, 95]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(41, 4), c5_sub(78, 34),
                                  c5_add(23, 42)])
        sp["c_items"] = [("cmp", "7 dizaines et 1 unité", 71),
                         ("calc", "34 + 42", 76), ("cmp", "6 " + MOINS +
                         " 3", 3), ("calc", "96 " + MOINS + " 42", 54),
                         ("cmp", "9 dizaines", 90), ("calc", "25 + 53",
                         78)]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(71), d(38), d(95), d(40)]
        sp["eval_items"] = [("soroban", 71), ("calc", c5_add(23, 3)),
                            ("calc", c5_sub(46, 4)),
                            ("calc", (32, "+", 45)),
                            ("soroban", 90), ("calc", c5_sub(87, 43)),
                            ("calc", c5_add(44, 3)),
                            ("calc", (56, MOINS, 31))]
        sp["eval_ans"] = [71, 26, 42, 77, 90, 44, 47, 25]
        sp["eval_consg"] = ("Read, work out. Write the answer. 1 point "
                            "each.",
                            "Lis, calcule. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Valeur", "7 dizaines et 1 unité de perles. Combien ?",
             "7 tens and 1 one of beads. How many?", "perles", 71),
            ("Monnaie", "66 FCFA. On dépense 23 FCFA. Combien "
             "reste-t-il ?",
             "66 FCFA. Spend 23 FCFA. How much is left?", "FCFA", 43),
            ("Deux étapes", "92 perles. On enlève 42, puis 30. Combien ?",
             "92 beads. Take away 42, then 30. How many?", "perles", 20)]
        sp["aides"] = [
            "Aide · Help : 70, puis 71 · seventy-one.",
            "Aide · Help : 6 − 3 : terres 2 : retire 5, remets 3 · "
            "forty-three.",
            "Aide · Help : 92 − 42 = 50, puis 50 − 30 = 20 · step by "
            "step."]
        sp["defi"] = ("8 dizaines et 5 unités :", "", 85)
        sp["hw"] = [("calc", c5_add(31, 4)), ("calc", c5_sub(76, 34)),
                    ("calc", (24, "+", 43)), ("calc", c5_sub(98, 4)),
                    ("calc", c5_add(23, 44)), ("calc", c5_sub(67, 24)),
                    ("calc", (45, MOINS, 21)), ("calc", c5_add(52, 34))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("5 dizaines et 2 unités d'œufs. Combien d'œufs ?",
                       "5 tens and 2 ones of eggs. How many eggs?",
                       "œufs", 52)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    elif S == 34:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Dictée finale", "Final listening")
        sp["ligne_t"] = ("Écoute : nombres et calculs. Dernière ligne "
                         "droite !",
                         "Listen: numbers and sums. Last stretch!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [49, 86, 27]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_add(34, 3), c5_sub(78, 4),
                                  c5_add(21, 4)])
        sp["c_items"] = [("cmp", "4 dizaines et 9 unités", 49),
                         ("calc", "31 + 34", 65), ("cmp", "8 dizaines",
                         80), ("calc", "86 " + MOINS + " 43", 43),
                         ("cmp", "2 dizaines et 7 unités", 27),
                         ("calc", "44 + 32", 76)]
        sp["astuce"] = "J'entends, je pose."
        sp["dictee"] = [d(49), d(86), d(27), d(63)]
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Écoute", "Le maître dit 48. 4 dizaines et 8 unités. "
             "Nombre ?",
             "The teacher says 48: 4 tens, 8 ones. Number?", "", 48),
            ("Monnaie", "57 FCFA. On dépense 23 FCFA. Combien "
             "reste-t-il ?",
             "57 FCFA. Spend 23 FCFA. How much is left?", "FCFA", 34),
            ("Deux étapes", "85 perles. On enlève 42, puis 21. Combien ?",
             "85 beads. Take away 42, then 21. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 40, puis 41 à 48 · forty-eight.",
            "Aide · Help : 7 − 3 : terres 4 : retire 5, remets 2 · "
            "thirty-four.",
            "Aide · Help : 85 − 42 = 43, puis 43 − 21 = 22 · step by "
            "step."]
        sp["defi"] = ("Écoute : 6 dizaines et 8 unités :", "", 68)
        sp["hw"] = [("calc", c5_add(41, 4)), ("calc", c5_sub(68, 4)),
                    ("calc", (33, "+", 42)), ("calc", c5_sub(87, 3)),
                    ("calc", c5_add(24, 31)), ("calc", c5_sub(96, 43)),
                    ("calc", (54, MOINS, 22)), ("calc", c5_add(43, 4))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("Écoute : « 45 + 4 ». Réponse ?",
                       "Listen: 45 + 4. Answer?", "", 49)
        sp["t1"] = "Écoute et écris 5 nombres à voix haute."
        sp["selfcheck"] = [
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("J'entends et je calcule.", "I hear and I work out."),
            ("Je vérifie mes réponses.", "I can check my answers."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    else:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan final — l'année CP",
                       "Final check-up — the CP year")
        sp["ligne_t"] = ("Tout l'an : DIRECT, C5, problèmes. 1 point par "
                         "réponse.",
                         "The whole year: direct, C5, problems. 1 point "
                         "each.")
        sp["cons_A"] = ("Review everything: abacuses, then the band.",
                        "Révise tout : bouliers, puis bande.")
        sp["a_sor"] = [63, 47, 91]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add or subtract. Write the answer.",
                        "Ajoute ou soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [c5_sub(68, 4), c5_add(42, 4),
                                  c5_sub(88, 4)])
        sp["c_items"] = [("cmp", "6 dizaines et 3 unités", 63),
                         ("calc", "34 + 42", 76), ("cmp", "4 " + MOINS +
                         " 3", 1), ("calc", "96 " + MOINS + " 43", 53),
                         ("cmp", "9 dizaines et 1 unité", 91),
                         ("calc", "23 + 63", 86)]
        sp["astuce"] = "Tout ensemble !"
        sp["dictee"] = [d(63), d(47), d(91), d(38)]
        sp["eval_items"] = [("soroban", 63), ("calc", c5_add(34, 3)),
                            ("calc", c5_sub(67, 23)),
                            ("calc", (45, "+", 32)),
                            ("soroban", 40), ("calc", c5_sub(96, 42)),
                            ("calc", c5_add(23, 42)),
                            ("calc", (66, MOINS, 21))]
        sp["eval_ans"] = [63, 37, 44, 77, 40, 54, 65, 45]
        sp["eval_consg"] = ("Read, work out. Write the answer. 1 point "
                            "each.",
                            "Lis, calcule. Écris la réponse. 1 point par "
                            "réponse.")
        sp["p1"] = dict(P1)
        sp["problemes"] = [
            ("Valeur", "6 dizaines et 3 unités de billes. Combien ?",
             "6 tens and 3 ones of marbles. How many?", "billes", 63),
            ("Monnaie", "78 FCFA. On dépense 34 FCFA. Combien "
             "reste-t-il ?",
             "78 FCFA. Spend 34 FCFA. How much is left?", "FCFA", 44),
            ("Deux étapes", "95 perles. On enlève 42, puis 31. Combien ?",
             "95 beads. Take away 42, then 31. How many?", "perles", 22)]
        sp["aides"] = [
            "Aide · Help : 60, puis 61 à 63 · sixty-three.",
            "Aide · Help : 8 − 4 : retire 5, remets 1 · seventy-four.",
            "Aide · Help : 95 − 42 = 53, puis 53 − 31 = 22 · step by "
            "step."]
        sp["defi"] = ("7 dizaines et 2 unités, + 20 :", "", 92)
        sp["hw"] = [("calc", c5_add(42, 4)), ("calc", c5_sub(78, 4)),
                    ("calc", (35, "+", 41)), ("calc", c5_sub(86, 42)),
                    ("calc", c5_add(31, 4)), ("calc", c5_sub(97, 43)),
                    ("calc", (24, "+", 52)), ("calc", c5_add(44, 23))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("3 dizaines et 8 unités de perles. Combien ?",
                       "3 tens and 8 ones of beads. How many?",
                       "perles", 38)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(24, 36)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CP", niv=3)

if __name__ == "__main__":
    main()
