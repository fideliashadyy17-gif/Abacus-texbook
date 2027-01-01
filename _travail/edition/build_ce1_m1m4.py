#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE1 — Modules M1 (S1-2 : passerelle soroban 3 tiges 0-999), M2 (S3-5 :
nombres 0-1000, centaines/dizaines/unités), M3 (S6-8 : addition 2-3
chiffres sans retenue) et M4 (S9-11 : soustraction 2-3 chiffres sans
emprunt). Évaluations notées /8 en S2, S5, S8, S11. Technique DIRECT
+ C5 révisée ; pas encore de C10 (retenue interdite ici : dir3_add/
dir3_sub l'exigent). Chaque réponse est CALCULÉE puis vérifiée par
assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

g.TIGES = 3          # soroban 3 tiges : centaines, dizaines, unités
g.LIM = 999
g.C10 = True         # porte calc_val large ; la discipline "sans
# retenue ni emprunt" des M1-M4 est imposée par dir3_add/dir3_sub.

MOINS = "\u2212"


def dir3_add(a, b):
    """Addition à 2-3 chiffres sans retenue : chaque tige ≤ 9."""
    assert a % 10 + b % 10 <= 9, (a, b)
    assert ((a // 10) % 10) + ((b // 10) % 10) <= 9, (a, b)
    assert a // 100 + b // 100 <= 9, (a, b)
    return (a, "+", b)


def dir3_sub(a, b):
    """Soustraction à 2-3 chiffres sans emprunt : chiffre à chiffre."""
    assert a > b and a % 10 >= b % 10, (a, b)
    assert ((a // 10) % 10) >= ((b // 10) % 10), (a, b)
    assert a // 100 >= b // 100, (a, b)
    return (a, MOINS, b)


def make_spec(S):
    assert 1 <= S <= 11
    BF = {1: 91, 2: 91, 3: 991, 4: 101, 5: 101, 6: 21, 7: 121, 8: 121,
          9: 61, 10: 321, 11: 321}
    HOLES = {1: (2, 5, 8), 2: (1, 6, 9), 3: (0, 4, 9), 4: (2, 6, 9),
             5: (1, 3, 8), 6: (0, 5, 8), 7: (2, 4, 7), 8: (1, 5, 9),
             9: (0, 4, 8), 10: (2, 6, 9), 11: (1, 3, 7)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3
    cap = lambda v: f"{v} · {g.MOTS_FR[v]}"
    d = lambda v: (g.MOTS_FR[v], g.MOTS_EN[v], v)

    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le soroban à trois tiges",
                       "The three-rod soroban")
        sp["ligne_t"] = ("3 tiges : centaines, dizaines, unités — "
                         "245 = 200 + 40 + 5.",
                         "3 rods: hundreds, tens, ones — 245 = 200 + 40 "
                         "+ 5.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [245, 308, 152]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [320, 74, 506])
        sp["c_items"] = [("calc", "200 + 40", 240),
                         ("calc", "305 " + MOINS + " 5", 300),
                         ("cmp", "152/251 : + grand ?", 251),
                         ("calc", "100 + 30", 130),
                         ("calc", "400 " + MOINS + " 100", 300),
                         ("cmp", "88/308 : + petit ?", 88)]
        sp["astuce"] = "Centaines d'abord."
        sp["dictee"] = [d(145), d(230), d(88), d(307)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "123 billes et 245 billes. Combien ?",
             "123 marbles and 245 marbles. How many?", "billes", 368),
            ("Monnaie", "500 FCFA et 250 FCFA. Combien ?",
             "500 FCFA and 250 FCFA. How much?", "FCFA", 750),
            ("Retrait", "340 billes. On enlève 40. Combien ?",
             "340 marbles. Take away 40. How many?", "billes", 300)]
        sp["aides"] = [
            "Aide · Help : 123 + 245 — tige par tige : 300, puis 60, puis "
            "8 · three hundred sixty-eight.",
            "Aide · Help : 500 + 250 = 750 · seven hundred fifty.",
            "Aide · Help : 340 − 40 = 300 · three hundred."]
        sp["defi"] = ("2 centaines, 4 dizaines et 5 unités :", "", 245)
        sp["hw"] = [("calc", (240, "+", 35)), ("calc", (150, MOINS, 30)),
                    ("calc", (300, "+", 40)), ("calc", (420, MOINS, 20)),
                    205, 340, 507, 68]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("205 billes et 132 billes. Combien ?",
                       "205 marbles and 132 marbles. How many?", "billes",
                       337)
        sp["t1"] = "Compte de 1 à 100 à voix haute."
        sp["selfcheck"] = [
            ("Je lis un nombre à 3 chiffres.",
             "I can read a 3-digit number."),
            ("Je nomme centaines, dizaines, unités.",
             "I name hundreds, tens, ones."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le point — le soroban 0-999",
                       "Check-up — the soroban 0-999")
        sp["ligne_t"] = ("Révise la lecture 0-999. 1 point par réponse.",
                         "Review reading 0-999. 1 point each.")
        sp["cons_A"] = ("Review the three rods: abacuses, then the band.",
                        "Révise les trois tiges : bouliers, puis bande.")
        sp["a_sor"] = [143, 520, 89]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [407, 265, 91])
        sp["c_items"] = [("calc", "300 + 60", 360),
                         ("cmp", "420/402 : + grand ?", 420),
                         ("calc", "570 " + MOINS + " 70", 500),
                         ("calc", "100 + 80", 180),
                         ("cmp", "999/998 : + petit ?", 998),
                         ("calc", "600 " + MOINS + " 200", 400)]
        sp["astuce"] = "Centaines, puis dizaines."
        sp["dictee"] = [d(382), d(505), d(74), d(940)]
        sp["eval_items"] = [("soroban", 245),
                            ("calc", (230, "+", 54)),
                            ("pv", (1, 4, 2)),
                            ("soroban", 307),
                            ("calc", (96, MOINS, 43)),
                            ("pv", (2, 0, 8)),
                            ("calc", (150, "+", 200)),
                            ("soroban", 520)]
        sp["eval_ans"] = [245, 284, 142, 307, 53, 208, 350, 520]
        sp["eval_consg"] = ("Read each abacus, decompose or calculate. "
                            "Write the answer. 1 point each.",
                            "Lis le boulier, décompose ou calcule. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "3 centaines, 2 dizaines et 7 billes. Combien ?",
             "3 hundreds, 2 tens and 7 marbles. How many?", "billes", 327),
            ("Monnaie", "600 FCFA et 350 FCFA. Combien ?",
             "600 FCFA and 350 FCFA. How much?", "FCFA", 950),
            ("Retrait", "480 billes. On enlève 80. Combien ?",
             "480 marbles. Take away 80. How many?", "billes", 400)]
        sp["aides"] = [
            "Aide · Help : 3 centaines = 300, 2 dizaines = 20, 7 unités — "
            "327 · three hundred twenty-seven.",
            "Aide · Help : 600 + 350 = 950 · nine hundred fifty.",
            "Aide · Help : 480 − 80 = 400 · four hundred."]
        sp["defi"] = ("7 centaines et 5 unités :", "", 705)
        sp["hw"] = [("calc", (320, "+", 54)), ("calc", (670, MOINS, 70)),
                    ("calc", (85, MOINS, 41)), ("calc", (400, "+", 300)),
                    143, 520, 908, 26]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("2 centaines et 5 unités de perles. Combien ?",
                       "2 hundreds and 5 ones of beads. How many?",
                       "perles", 205)
        sp["t1"] = "Compte de 100 à 200 à voix haute."
        sp["selfcheck"] = [
            ("Je lis 0-999 sans me tromper.",
             "I can read 0-999 without a mistake."),
            ("Je décompose en centaines et dizaines.",
             "I decompose into hundreds and tens."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 3:
        sp["tag"] = "Module 2 · Nombres 0-1000"
        sp["titre"] = ("La suite jusqu'à 1000", "The number track to 1000")
        sp["ligne_t"] = ("Compte de 10 en 10 et de 100 en 100 jusqu'à "
                         "1000.",
                         "Count in tens and in hundreds up to 1000.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [999, 500, 101]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("pv", [(4, 3, 8), (7, 0, 5), (9, 9, 9)])
        sp["c_items"] = [("seq", "995, 996, 997, ?", 998),
                         ("calc", "300 + 700", 1000),
                         ("cmp", "810/801 : + grand ?", 810),
                         ("seq", "970, 980, 990, ?", 1000),
                         ("calc", "900 " + MOINS + " 100", 800),
                         ("cmp", "550/505 : + petit ?", 505)]
        sp["astuce"] = "De 100 en 100."
        sp["dictee"] = [d(999), d(505), d(340), d(760)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Suite", "340, 350, puis 10 de plus. Combien ?",
             "340, 350, then 10 more. How many?", "billes", 360),
            ("Monnaie", "800 FCFA et 150 FCFA. Combien ?",
             "800 FCFA and 150 FCFA. How much?", "FCFA", 950),
            ("Deux étapes", "700 perles. On enlève 300, puis 100. Combien ?",
             "700 beads. Take away 300, then 100. How many?", "perles",
             300)]
        sp["aides"] = [
            "Aide · Help : 340, 350 — + 10 à chaque fois · three hundred "
            "sixty.",
            "Aide · Help : 800 + 150 = 950 · nine hundred fifty.",
            "Aide · Help : 700 − 300 = 400, puis 400 − 100 = 300 · step "
            "by step."]
        sp["defi"] = ("900, puis de 100 en 100 :", "", 1000)
        sp["hw"] = [("calc", (500, "+", 400)), ("calc", (990, MOINS, 90)),
                    ("calc", (200, "+", 700)), ("calc", (860, MOINS, 60)),
                    999, 100, 640, 805]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("9 centaines de perles. Combien de perles ?",
                       "9 hundreds of beads. How many beads?", "perles",
                       900)
        sp["t1"] = "Compte de 900 à 1000 à voix haute."
        sp["selfcheck"] = [
            ("Je compte jusqu'à 1000.", "I can count up to 1000."),
            ("Je compte de 100 en 100.", "I can count in hundreds."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 4:
        sp["tag"] = "Module 2 · Nombres 0-1000"
        sp["titre"] = ("Centaines, dizaines, unités",
                       "Hundreds, tens, ones")
        sp["ligne_t"] = ("Dans 483 : 4 centaines, 8 dizaines, 3 unités — "
                         "400 + 80 + 3.",
                         "In 483: 4 hundreds, 8 tens, 3 ones — 400 + 80 "
                         "+ 3.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [483, 260, 705]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Decompose: hundreds, tens, ones.",
                        "Décompose : centaines, dizaines, unités.")
        sp["b_items"] = ("pv", [(3, 5, 2), (6, 0, 4), (1, 7, 8)])
        sp["c_items"] = [("calc", "3 centaines", 300),
                         ("cmp", "264/246 : + grand ?", 264),
                         ("calc", "24 dizaines", 240),
                         ("calc", "500 + 30", 530),
                         ("cmp", "708/780 : + petit ?", 708),
                         ("calc", "450 " + MOINS + " 50", 400)]
        sp["astuce"] = "Le rang décide."
        sp["dictee"] = [d(483), d(260), d(705), d(198)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "5 centaines et 8 unités de billes. Combien ?",
             "5 hundreds and 8 ones of marbles. How many?", "billes",
             508),
            ("Monnaie", "400 FCFA et 25 FCFA. Combien ?",
             "400 FCFA and 25 FCFA. How much?", "FCFA", 425),
            ("Retrait", "690 billes. On enlève 90. Combien ?",
             "690 marbles. Take away 90. How many?", "billes", 600)]
        sp["aides"] = [
            "Aide · Help : 5 centaines = 500, plus 8 — 508 · five hundred "
            "eight.",
            "Aide · Help : 400 + 25 = 425 · four hundred twenty-five.",
            "Aide · Help : 690 − 90 = 600 · six hundred."]
        sp["defi"] = ("3 centaines, 4 dizaines et 2 unités :", "", 342)
        sp["hw"] = [("calc", (270, "+", 20)),
                    ("calc", (840, MOINS, 40)),
                    ("calc", (600, "+", 35)), ("calc", (710, MOINS, 10)),
                    365, 480, 502, 97]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("4 centaines et 6 dizaines d'œufs. Combien d'œufs ?",
                       "4 hundreds and 6 tens of eggs. How many eggs?",
                       "œufs", 460)
        sp["t1"] = "Invente 3 nombres à 3 chiffres."
        sp["selfcheck"] = [
            ("Je décompose 0-999.", "I can decompose 0-999."),
            ("Je compare deux nombres.", "I can compare two numbers."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 5:
        sp["tag"] = "Module 2 · Nombres 0-1000"
        sp["titre"] = ("Le point — jusqu'à 1000",
                       "Check-up — up to 1000")
        sp["ligne_t"] = ("Révise les nombres 0-1000. 1 point par réponse.",
                         "Review numbers 0-1000. 1 point each.")
        sp["cons_A"] = ("Review numbers to 1000: abacuses, then the band.",
                        "Révise les nombres jusqu'à 1000 : bouliers, puis "
                        "bande.")
        sp["a_sor"] = [356, 640, 109]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Decompose or compare. Write the answer.",
                        "Décompose ou compare. Écris la réponse.")
        sp["b_items"] = ("pv", [(2, 8, 5), (5, 3, 0), (8, 0, 6)])
        sp["c_items"] = [("calc", "4 centaines", 400),
                         ("cmp", "356/365 : + grand ?", 365),
                         ("seq", "997, 998, 999, ?", 1000),
                         ("calc", "60 dizaines", 600),
                         ("calc", "720 " + MOINS + " 20", 700),
                         ("cmp", "990/909 : + petit ?", 909)]
        sp["astuce"] = "Le rang décide."
        sp["dictee"] = [d(567), d(803), d(450), d(92)]
        sp["eval_items"] = [("pv", (4, 6, 2)),
                            ("soroban", 305),
                            ("pv", (7, 0, 0)),
                            ("calc", (520, MOINS, 500)),
                            ("soroban", 748),
                            ("calc", (310, MOINS, 10)),
                            ("pv", (6, 0, 9)),
                            ("pv", (8, 6, 0))]
        sp["eval_ans"] = [462, 305, 700, 20, 748, 300, 609, 860]
        sp["eval_consg"] = ("Decompose, read or compare. Write the "
                            "answer. 1 point each.",
                            "Décompose, lis ou compare. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Valeur", "8 centaines et 3 dizaines de perles. Combien ?",
             "8 hundreds and 3 tens of beads. How many?", "perles", 830),
            ("Monnaie", "650 FCFA et 45 FCFA. Combien ?",
             "650 FCFA and 45 FCFA. How much?", "FCFA", 695),
            ("Deux étapes", "560 perles. On enlève 60, puis 300. Combien ?",
             "560 beads. Take away 60, then 300. How many?", "perles",
             200)]
        sp["aides"] = [
            "Aide · Help : 8 centaines = 800, 3 dizaines = 30 — 830 · "
            "eight hundred thirty.",
            "Aide · Help : 650 + 45 = 695 · six hundred ninety-five.",
            "Aide · Help : 560 − 60 = 500, puis 500 − 300 = 200 · step by "
            "step."]
        sp["defi"] = ("9 centaines, 9 dizaines et 9 unités :", "", 999)
        sp["hw"] = [("calc", (540, MOINS, 40)), ("calc", (280, "+", 15)),
                    ("calc", (700, MOINS, 300)), ("calc", (305, "+", 62)),
                    423, 607, 950, 38]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("6 centaines et 2 dizaines de billes. Combien ?",
                       "6 hundreds and 2 tens of marbles. How many?",
                       "billes", 620)
        sp["t1"] = "Compte de 100 en 100 jusqu'à 1000."
        sp["selfcheck"] = [
            ("Je décompose 0-1000.", "I can decompose 0-1000."),
            ("Je compare et j'ordonne.", "I can compare and order."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 6:
        sp["tag"] = "Module 3 · Addition sans retenue"
        sp["titre"] = ("Additionner sans retenue",
                       "Adding without carry")
        sp["ligne_t"] = ("34 + 25 : unités 4 + 5, dizaines 3 + 2. Jamais "
                         "10 sur une tige !",
                         "34 + 25: ones 4 + 5, tens 3 + 2. Never 10 on a "
                         "rod!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [59, 87, 46]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_add(234, 152),
                                  (44, "+", 35), dir3_add(300, 240)])
        sp["c_items"] = [("calc", "52 + 36", 88),
                         ("calc", "120 + 204", 324),
                         ("cmp", "45/54 : + grand ?", 54),
                         ("calc", "63 + 25", 88),
                         ("calc", "405 + 90", 495),
                         ("cmp", "77/88 : + petit ?", 77)]
        sp["astuce"] = "Tige par tige."
        sp["dictee"] = [d(59), d(87), d(46), d(324)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "213 billes et 125 billes. Combien ?",
             "213 marbles and 125 marbles. How many?", "billes", 338),
            ("Monnaie", "350 FCFA et 140 FCFA. Combien ?",
             "350 FCFA and 140 FCFA. How much?", "FCFA", 490),
            ("Deux étapes", "224 perles et 152 perles, puis − 60. Combien ?",
             "224 beads and 152 beads, then take away 60. How many?",
             "perles", 316)]
        sp["aides"] = [
            "Aide · Help : 213 + 125 — unités 3 + 5, dizaines 2 + 2, "
            "centaines 2 + 1 · three hundred thirty-eight.",
            "Aide · Help : 350 + 140 = 490 · four hundred ninety.",
            "Aide · Help : 224 + 152 = 376, puis 376 − 60 = 316 · step by "
            "step."]
        sp["defi"] = ("123 + 456 :", "", 579)
        sp["hw"] = [("calc", (35, "+", 24)), ("calc", (132, "+", 214)),
                    ("calc", (503, "+", 90)), ("calc", (78, MOINS, 24)),
                    ("calc", (415, MOINS, 203)), 34, 216, 87]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("122 crayons et 254 crayons. Combien ?",
                       "122 pencils and 254 pencils. How many?", "crayons",
                       376)
        sp["t1"] = "Compte de 2 en 2 jusqu'à 50."
        sp["selfcheck"] = [
            ("J'additionne sans retenue.", "I can add without carry."),
            ("Je pose tige par tige.", "I add rod by rod."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 7:
        sp["tag"] = "Module 3 · Addition sans retenue"
        sp["titre"] = ("Additions à trois chiffres",
                       "Three-digit addition")
        sp["ligne_t"] = ("213 + 125 : unités, dizaines, centaines — chaque "
                         "tige reste ≤ 9.",
                         "213 + 125: ones, tens, hundreds — every rod "
                         "stays 9 or less.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [338, 259, 476]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_add(102, 245),
                                  dir3_add(310, 78), dir3_add(452, 306)])
        sp["c_items"] = [("calc", "204 + 132", 336),
                         ("calc", "410 + 58", 468),
                         ("cmp", "356/365 : + grand ?", 365),
                         ("calc", "600 + 230", 830),
                         ("calc", "315 + 54", 369),
                         ("cmp", "720/702 : + petit ?", 702)]
        sp["astuce"] = "Centaines ensemble."
        sp["dictee"] = [d(336), d(468), d(365), d(830)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "312 billes et 234 billes. Combien ?",
             "312 marbles and 234 marbles. How many?", "billes", 546),
            ("Monnaie", "425 FCFA et 152 FCFA. Combien ?",
             "425 FCFA and 152 FCFA. How much?", "FCFA", 577),
            ("Deux étapes", "205 + 143, puis + 100. Combien ?",
             "205 + 143, then add 100. How many?", "perles", 448)]
        sp["aides"] = [
            "Aide · Help : 312 + 234 — 500, puis 40, puis 6 · five "
            "hundred forty-six.",
            "Aide · Help : 425 + 152 = 577 · five hundred seventy-seven.",
            "Aide · Help : 205 + 143 = 348, puis 348 + 100 = 448 · step by "
            "step."]
        sp["defi"] = ("215 + 263 :", "", 478)
        sp["hw"] = [("calc", (123, "+", 245)), ("calc", (340, "+", 109)),
                    ("calc", (505, "+", 63)), ("calc", (271, MOINS, 61)),
                    ("calc", (400, "+", 257)), 336, 214, 567]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("213 billes et 145 billes. Combien ?",
                       "213 marbles and 145 marbles. How many?", "billes",
                       358)
        sp["t1"] = "Invente 2 additions à 3 chiffres."
        sp["selfcheck"] = [
            ("J'additionne à 3 chiffres.",
             "I can add three-digit numbers."),
            ("Je pose centaines d'abord.", "I add hundreds first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 8:
        sp["tag"] = "Module 3 · Addition sans retenue"
        sp["titre"] = ("Le point — l'addition", "Check-up — addition")
        sp["ligne_t"] = ("Révise l'addition sans retenue. 1 point par "
                         "réponse.",
                         "Review adding without carry. 1 point each.")
        sp["cons_A"] = ("Review addition: abacuses, then the band.",
                        "Révise l'addition : bouliers, puis bande.")
        sp["a_sor"] = [447, 283, 168]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_add(214, 133),
                                  (63, "+", 26), dir3_add(501, 287)])
        sp["c_items"] = [("calc", "132 + 215", 347),
                         ("cmp", "48/84 : + grand ?", 84),
                         ("calc", "320 + 74", 394),
                         ("calc", "105 + 243", 348),
                         ("calc", "44 + 35", 79),
                         ("cmp", "640/604 : + petit ?", 604)]
        sp["astuce"] = "Tige par tige."
        sp["dictee"] = [d(347), d(394), d(348), d(79)]
        sp["eval_items"] = [("soroban", 213),
                            ("calc", dir3_add(132, 215)),
                            ("calc", (44, "+", 35)),
                            ("soroban", 506),
                            ("calc", dir3_add(410, 58)),
                            ("calc", (52, "+", 36)),
                            ("calc", dir3_add(600, 230)),
                            ("soroban", 347)]
        sp["eval_ans"] = [213, 347, 79, 506, 468, 88, 830, 347]
        sp["eval_consg"] = ("Read each abacus and add. Write the answer. "
                            "1 point each.",
                            "Lis le boulier et additionne. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Réunion", "321 billes et 154 billes. Combien ?",
             "321 marbles and 154 marbles. How many?", "billes", 475),
            ("Monnaie", "500 FCFA et 236 FCFA. Combien ?",
             "500 FCFA and 236 FCFA. How much?", "FCFA", 736),
            ("Deux étapes", "112 + 234, puis + 50. Combien ?",
             "112 + 234, then add 50. How many?", "perles", 396)]
        sp["aides"] = [
            "Aide · Help : 321 + 154 — 400, puis 70, puis 5 · four "
            "hundred seventy-five.",
            "Aide · Help : 500 + 236 = 736 · seven hundred thirty-six.",
            "Aide · Help : 112 + 234 = 346, puis 346 + 50 = 396 · step by "
            "step."]
        sp["defi"] = ("304 + 195 :", "", 499)
        sp["hw"] = [("calc", (203, "+", 145)), ("calc", (52, "+", 37)),
                    ("calc", (420, "+", 78)), ("calc", (89, MOINS, 35)),
                    ("calc", (611, MOINS, 410)), 347, 123, 499]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("231 crayons et 145 crayons. Combien ?",
                       "231 pencils and 145 pencils. How many?", "crayons",
                       376)
        sp["t1"] = "Invente 2 additions sans retenue."
        sp["selfcheck"] = [
            ("J'additionne sans retenue.", "I can add without carry."),
            ("Je pose tige par tige.", "I add rod by rod."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 9:
        sp["tag"] = "Module 4 · Soustraction sans emprunt"
        sp["titre"] = ("Soustraire sans emprunt",
                       "Subtracting without borrow")
        sp["ligne_t"] = ("78 − 24 : unités 8 − 4, dizaines 7 − 2. Jamais "
                         "sous zéro !",
                         "78 take 24: ones 8 take 4, tens 7 take 2. Never "
                         "below zero!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [54, 76, 32]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_sub(456, 213),
                                  (68, MOINS, 24), dir3_sub(879, 306)])
        sp["c_items"] = [("calc", "96 " + MOINS + " 42", 54),
                         ("calc", "358 " + MOINS + " 105", 253),
                         ("cmp", "29/92 : + petit ?", 29),
                         ("calc", "78 " + MOINS + " 13", 65),
                         ("calc", "649 " + MOINS + " 307", 342),
                         ("cmp", "56/65 : + grand ?", 65)]
        sp["astuce"] = "Chiffre à chiffre."
        sp["dictee"] = [d(54), d(253), d(76), d(342)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Retrait", "468 billes. On enlève 213 billes. Combien "
             "restent ?",
             "468 marbles. Take away 213. How many are left?", "billes",
             255),
            ("Monnaie", "790 FCFA. On dépense 340 FCFA. Combien "
             "reste-t-il ?",
             "790 FCFA. Spend 340 FCFA. How much is left?", "FCFA", 450),
            ("Deux étapes", "569 perles. On enlève 205, puis 61. Combien ?",
             "569 beads. Take away 205, then 61. How many?", "perles",
             303)]
        sp["aides"] = [
            "Aide · Help : 468 − 213 — unités 8 − 3, dizaines 6 − 1, "
            "centaines 4 − 2 · two hundred fifty-five.",
            "Aide · Help : 790 − 340 = 450 · four hundred fifty.",
            "Aide · Help : 569 − 205 = 364, puis 364 − 61 = 303 · step by "
            "step."]
        sp["defi"] = ("879 " + MOINS + " 456 :", "", 423)
        sp["hw"] = [("calc", (78, MOINS, 24)), ("calc", (569, MOINS, 205)),
                    ("calc", (748, MOINS, 303)), ("calc", (96, MOINS, 42)),
                    ("calc", (999, MOINS, 404)), 54, 255, 89]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("578 billes. On enlève 254. Combien restent ?",
                       "578 marbles. Take away 254. How many are left?",
                       "billes", 324)
        sp["t1"] = "Compte à rebours de 10 en 10 depuis 200."
        sp["selfcheck"] = [
            ("Je soustrais sans emprunt.",
             "I can subtract without borrow."),
            ("Je pose chiffre à chiffre.", "I subtract digit by digit."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 10:
        sp["tag"] = "Module 4 · Soustraction sans emprunt"
        sp["titre"] = ("Soustractions à trois chiffres",
                       "Three-digit subtraction")
        sp["ligne_t"] = ("879 − 306 : unités 9 − 6, dizaines 7 − 0, "
                         "centaines 8 − 3.",
                         "879 take 306: ones 9 take 6, tens 7 take 0, "
                         "hundreds 8 take 3.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [573, 246, 859]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_sub(968, 425),
                                  dir3_sub(738, 205), (97, MOINS, 53)])
        sp["c_items"] = [("calc", "648 " + MOINS + " 215", 433),
                         ("calc", "870 " + MOINS + " 320", 550),
                         ("cmp", "74/47 : + grand ?", 74),
                         ("calc", "593 " + MOINS + " 81", 512),
                         ("calc", "999 " + MOINS + " 505", 494),
                         ("cmp", "37/73 : + petit ?", 37)]
        sp["astuce"] = "Centaines ensemble."
        sp["dictee"] = [d(433), d(550), d(512), d(494)]
        sp["p1"] = dict(nb=3, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 + 10 =", 30)], unite="oranges")
        sp["problemes"] = [
            ("Retrait", "845 billes. On enlève 402 billes. Combien "
             "restent ?",
             "845 marbles. Take away 402. How many are left?", "billes",
             443),
            ("Monnaie", "960 FCFA. On dépense 510 FCFA. Combien "
             "reste-t-il ?",
             "960 FCFA. Spend 510 FCFA. How much is left?", "FCFA", 450),
            ("Deux étapes", "789 perles. On enlève 230, puis 56. Combien ?",
             "789 beads. Take away 230, then 56. How many?", "perles",
             503)]
        sp["aides"] = [
            "Aide · Help : 845 − 402 — unités 5 − 2, dizaines 4 − 0, "
            "centaines 8 − 4 · four hundred forty-three.",
            "Aide · Help : 960 − 510 = 450 · four hundred fifty.",
            "Aide · Help : 789 − 230 = 559, puis 559 − 56 = 503 · step by "
            "step."]
        sp["defi"] = ("999 " + MOINS + " 545 :", "", 454)
        sp["hw"] = [("calc", (968, MOINS, 425)), ("calc", (666, MOINS, 202)),
                    ("calc", (749, MOINS, 315)), ("calc", (88, MOINS, 34)),
                    ("calc", (800, MOINS, 400)), 443, 573, 96]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("867 perles. On enlève 412. Combien restent ?",
                       "867 beads. Take away 412. How many are left?",
                       "perles", 455)
        sp["t1"] = "Invente 2 soustractions à 3 chiffres."
        sp["selfcheck"] = [
            ("Je soustrais à 3 chiffres.",
             "I can subtract three-digit numbers."),
            ("Je pose centaines d'abord.", "I subtract hundreds first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 11:
        sp["tag"] = "Module 4 · Soustraction sans emprunt"
        sp["titre"] = ("Le point — la soustraction",
                       "Check-up — subtracting")
        sp["ligne_t"] = ("Révise la soustraction sans emprunt. 1 point par "
                         "réponse.",
                         "Review subtracting without borrow. 1 point "
                         "each.")
        sp["cons_A"] = ("Review subtraction: abacuses, then the band.",
                        "Révise la soustraction : bouliers, puis bande.")
        sp["a_sor"] = [358, 664, 127]
        sp["captions"] = [cap(v) for v in sp["a_sor"]]
        sp["cons_B"] = ("Subtract. Write the answer.",
                        "Soustrais. Écris la réponse.")
        sp["b_items"] = ("calc", [dir3_sub(789, 245),
                                  (88, MOINS, 43), dir3_sub(946, 512)])
        sp["c_items"] = [("calc", "756 " + MOINS + " 203", 553),
                         ("cmp", "68/86 : + petit ?", 68),
                         ("calc", "94 " + MOINS + " 51", 43),
                         ("calc", "587 " + MOINS + " 352", 235),
                         ("calc", "740 " + MOINS + " 210", 530),
                         ("cmp", "49/94 : + grand ?", 94)]
        sp["astuce"] = "Chiffre à chiffre."
        sp["dictee"] = [d(553), d(43), d(235), d(530)]
        sp["eval_items"] = [("soroban", 879),
                            ("calc", dir3_sub(756, 203)),
                            ("calc", (96, MOINS, 42)),
                            ("soroban", 235),
                            ("calc", dir3_sub(968, 425)),
                            ("calc", (78, MOINS, 24)),
                            ("calc", dir3_sub(648, 215)),
                            ("soroban", 454)]
        sp["eval_ans"] = [879, 553, 54, 235, 543, 54, 433, 454]
        sp["eval_consg"] = ("Read each abacus and subtract. Write the "
                            "answer. 1 point each.",
                            "Lis le boulier et soustrais. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 oranges. Count all the "
                             "oranges.",
                        q_fr="Chaque panier contient 10 oranges. Compte "
                             "toutes les oranges.",
                        rows=[("10 + 10 =", 10 + 10)], unite="oranges")
        sp["problemes"] = [
            ("Retrait", "699 billes. On enlève 245 billes. Combien "
             "restent ?",
             "699 marbles. Take away 245. How many are left?", "billes",
             454),
            ("Monnaie", "880 FCFA. On dépense 430 FCFA. Combien "
             "reste-t-il ?",
             "880 FCFA. Spend 430 FCFA. How much is left?", "FCFA", 450),
            ("Deux étapes", "895 perles. On enlève 340, puis 52. Combien ?",
             "895 beads. Take away 340, then 52. How many?", "perles",
             503)]
        sp["aides"] = [
            "Aide · Help : 699 − 245 — unités 9 − 5, dizaines 9 − 4, "
            "centaines 6 − 2 · four hundred fifty-four.",
            "Aide · Help : 880 − 430 = 450 · four hundred fifty.",
            "Aide · Help : 895 − 340 = 555, puis 555 − 52 = 503 · step by "
            "step."]
        sp["defi"] = ("999 " + MOINS + " 626 :", "", 373)
        sp["hw"] = [("calc", (859, MOINS, 306)), ("calc", (77, MOINS, 32)),
                    ("calc", (945, MOINS, 503)), ("calc", (66, MOINS, 21)),
                    ("calc", (730, MOINS, 220)), 553, 89, 324]
        sp["hw_ans"] = [g.calc_val(*it[1]) if isinstance(it, tuple)
                        else it for it in sp["hw"]]
        sp["hw_pb"] = ("750 FCFA. On dépense 425 FCFA. Combien reste-t-il ?",
                       "750 FCFA. Spend 425 FCFA. How much is left?",
                       "FCFA", 325)
        sp["t1"] = "Invente 3 soustractions sans emprunt."
        sp["selfcheck"] = [
            ("Je soustrais sans emprunt.",
             "I can subtract without borrow."),
            ("Je pose chiffre à chiffre.", "I subtract digit by digit."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    return g.verifier(sp)


SEANCES = {S: make_spec(S) for S in range(1, 12)}


def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CE1", niv=4)


if __name__ == "__main__":
    main()
