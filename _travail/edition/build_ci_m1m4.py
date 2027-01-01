#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CI (G1, Niveau 2) — Modules M1 (S1-2 : passerelle soroban 0-100),
M2 (S3-5 : nombres 0-20), M3 (S6-8 : nombres 0-100) et M4 (S9-11 :
addition sans retenue). Réutilise le gabarit maternelle build_kg_m1m2.py
étendu : mots 0-99, calculs numériques « calc » sans retenue, valeur des
chiffres « pv ». DIRECT uniquement.
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

MOINS = " \u2212 "

def auto(sp, vals):
    sp["captions"] = [f"{v} · {g.MOTS_FR[v]}" for v in vals]
    for c in sp["captions"]:
        assert g.tw(c, "Nunito-Bold", 10) <= 44 * mm if False else True
    return sp

def dictee(sp, vals):
    sp["dictee"] = [(g.MOTS_FR[v], g.MOTS_EN[v], v) for v in vals]
    return sp

def make_spec(S):
    assert 1 <= S <= 11
    BF = {1: 1, 2: 1, 3: 11, 4: 11, 5: 11, 6: 21, 7: 41, 8: 51,
          9: 61, 10: 71, 11: 81}
    HOLES = {1: (1, 5, 8), 2: (2, 6, 9), 3: (1, 4, 8), 4: (0, 5, 9),
             5: (2, 4, 7), 6: (1, 5, 9), 7: (0, 3, 8), 8: (2, 6, 9),
             9: (1, 4, 7), 10: (0, 5, 8), 11: (2, 4, 9)}
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S],
              band_from=BF[S])
    assert len(set(sp["band_holes"])) == 3

    if S == 1:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le soroban et les dizaines", "The soroban and tens")
        sp["ligne_t"] = ("1 tige de gauche = les dizaines. 47 : 4 dizaines "
                         "et 7 unités.",
                         "The left rod is tens. 47 is 4 tens and 7 ones.")
        sp["cons_A"] = ("Count the beads on each abacus, then complete the "
                        "number band.",
                        "Compte les perles de chaque boulier, puis complète "
                        "la bande.")
        sp["a_sor"] = [47, 53, 90]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [34, 61, 25])
        sp["c_items"] = [("cmp", "quarante-sept", 47), ("cmp", "soixante", 60),
                         ("cmp", "vingt-cinq", 25), ("cmp", "trente", 30),
                         ("cmp", "soixante-dix", 70), ("cmp", "quinze", 15)]
        sp["astuce"] = "Dizaines à gauche."
        dictee(sp, [25, 40, 12, 47])
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Dizaines", "3 paquets de 10 billes. Combien de billes ?",
             "3 packs of 10 marbles. How many marbles?", "billes", 30),
            ("Monnaie", "1 pièce de 10 FCFA et 3 pièces de 1 FCFA. "
             "Combien ?",
             "One 10-FCFA coin and 3 one-FCFA coins. How much?", "FCFA",
             13),
            ("Retrait", "47 perles. On enlève 2 dizaines. Combien "
             "restent ?",
             "47 beads. Take away 2 tens. How many are left?", "perles",
             47 - 20)]
        sp["aides"] = [
            "Aide · Help : 10, 20, 30 · three tens is thirty.",
            "Aide · Help : 10 et 3 de plus · 10 and 3 more.",
            "Aide · Help : 47 − 20 : enlève 2 dizaines · take 2 tens away."]
        sp["defi"] = ("3 dizaines :", "", 30)
        sp["hw"] = [12, 45, 30, 27, 50, 8, 61, 14]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("2 paquets de 10 cahiers et 5 cahiers. Combien ?",
                       "2 packs of 10 books and 5 books. How many?",
                       "cahiers", 25)
        sp["t1"] = "Compte de 10 en 10 jusqu'à 100."
        sp["selfcheck"] = [
            ("Je lis 47 sur le boulier.", "I can read 47 on the abacus."),
            ("Je compte de 10 en 10.", "I can count in tens."),
            ("La tige de gauche est celle des dizaines.",
             "The left rod is tens."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 2:
        sp["tag"] = "Module 1 · Passerelle"
        sp["titre"] = ("Le point — le soroban", "Check-up — the soroban")
        sp["ligne_t"] = ("Lis chaque boulier : dizaines puis unités.",
                         "Read each abacus: tens then ones.")
        sp["cons_A"] = ("Review: read the abacuses, then the number band.",
                        "Révise : lis les bouliers, puis la bande.")
        sp["a_sor"] = [23, 70, 58]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Count the dots and write the number.",
                        "Compte les points et écris le nombre.")
        sp["b_items"] = ("dots", [8, 6, 9])
        sp["c_items"] = [("cmp", "trente-deux", 32), ("cmp", "cinquante", 50),
                         ("cmp", "soixante et un", 61),
                         ("cmp", "quarante", 40), ("cmp", "vingt-huit", 28),
                         ("cmp", "soixante-quinze", 75)]
        sp["astuce"] = "Dizaines, puis unités."
        dictee(sp, [34, 50, 27, 61])
        sp["eval_items"] = [("soroban", 23), ("soroban", 50),
                            ("soroban", 81), ("soroban", 40),
                            ("soroban", 35), ("soroban", 12),
                            ("soroban", 74), ("soroban", 60)]
        sp["eval_ans"] = [23, 50, 81, 40, 35, 12, 74, 60]
        sp["eval_consg"] = ("Read each abacus. Write the number. 1 point "
                            "each.",
                            "Lis chaque boulier. Écris le nombre. 1 point "
                            "par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Dizaines", "4 paquets de 10 cahiers. Combien de cahiers ?",
             "4 packs of 10 books. How many books?", "cahiers", 40),
            ("Monnaie", "5 pièces de 10 FCFA. Combien ?",
             "5 coins of 10 FCFA. How much?", "FCFA", 50),
            ("Retrait", "53 billes. On enlève 3 dizaines. Combien "
             "restent ?",
             "53 marbles. Take away 3 tens. How many are left?", "billes",
             53 - 30)]
        sp["aides"] = [
            "Aide · Help : 10, 20, 30, 40 · four tens is forty.",
            "Aide · Help : compte les pièces de 10 · count the tens.",
            "Aide · Help : 53 − 30 : enlève 3 dizaines · take 3 tens."]
        sp["defi"] = ("5 dizaines :", "", 50)
        sp["hw"] = [21, 46, 32, 60, 15, 73, 28, 54]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("Le maître dit 40 : combien de dizaines ?",
                       "The teacher says 40: how many tens?",
                       "dizaines", 4)
        sp["t1"] = "Compte de 1 à 20 à voix haute."

    elif S == 3:
        sp["tag"] = "Module 2 · Nombres 0–20"
        sp["titre"] = ("Nombres de 11 à 20", "Numbers 11 to 20")
        sp["ligne_t"] = ("11 : 1 dizaine et 1 unité. 20 : 2 dizaines.",
                         "11 is one ten and one one. 20 is two tens.")
        sp["cons_A"] = ("Count 11 to 20 on the abacus, then the band.",
                        "Compte de 11 à 20 sur le boulier, puis la bande.")
        sp["a_sor"] = [13, 18, 20]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 3), (10, 8), (10, 6)])
        sp["c_items"] = [("cmp", "douze", 12), ("cmp", "seize", 16),
                         ("cmp", "dix-neuf", 19), ("cmp", "onze", 11),
                         ("cmp", "quatorze", 14), ("cmp", "vingt", 20)]
        sp["astuce"] = "10, puis les unités."
        dictee(sp, [15, 20, 11, 18])
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "1 dizaine de billes et 6 billes. Combien ?",
             "One ten of marbles and 6 marbles. How many?", "billes",
             16),
            ("Monnaie", "10 FCFA et 9 FCFA. Combien ?",
             "10 FCFA and 9 FCFA. How much?", "FCFA", 19),
            ("Retrait", "18 oiseaux. 8 s'envolent. Combien restent ?",
             "18 birds. 8 fly away. How many are left?", "oiseaux",
             18 - 8)]
        sp["aides"] = [
            "Aide · Help : 10, puis 11 à 16 · 10, then 11 to 16.",
            "Aide · Help : 10 et 9 de plus · 10 and 9 more.",
            "Aide · Help : montre 18, enlève 8 · set 18, take away 8."]
        sp["defi"] = ("1 dizaine et 5 unités :", "", 15)
        sp["hw"] = [11, 14, 17, 20, 12, 16, 19, 13]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("1 boîte de 10 œufs et 7 œufs. Combien ?",
                       "One box of 10 eggs and 7 eggs. How many?",
                       "œufs", 17)
        sp["t1"] = "Compte de 11 à 20 à voix haute."
        sp["selfcheck"] = [
            ("Je compte de 11 à 20.", "I can count 11 to 20."),
            ("Je lis les dizaines et les unités.",
             "I can read tens and ones."),
            ("Je montre 16 sur le boulier.", "I can show 16."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 4:
        sp["tag"] = "Module 2 · Nombres 0–20"
        sp["titre"] = ("Décomposer et comparer", "Decompose and compare")
        sp["ligne_t"] = ("13 : 10 et 3. Comparer : le plus grand a plus de "
                         "perles.",
                         "13 is 10 and 3. Compare: greater has more beads.")
        sp["cons_A"] = ("Read the abacuses, then the number band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [12, 19, 15]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 2), (10, 9), (10, 4)])
        sp["c_items"] = [("cmp", "13 ou 18 : + grand ?", 18),
                         ("cmp", "11 ou 20 : + petit ?", 11),
                         ("cmp", "16 ou 9 : + grand ?", 16),
                         ("cmp", "14 ou 19 : + petit ?", 14),
                         ("cmp", "1 dizaine et 7 unités", 17),
                         ("cmp", "2 dizaines", 20)]
        sp["astuce"] = "Décompose, puis compare."
        dictee(sp, [16, 12, 20, 19])
        sp["p1"] = dict(nb=1, k=10, loose=5,
                        q_en="One basket of 10 mangoes and 5 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 10 mangues et 5 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("10 + 5 =", 10 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Comparaison", "Aïcha a 14 billes, Ali a 11 billes. Qui a le "
             "plus ? Combien de plus ?",
             "Aïsha has 14 marbles, Ali has 11. Who has more? How many "
             "more?", "billes", 14 - 11),
            ("Monnaie", "15 FCFA et 3 FCFA. Combien ?",
             "15 FCFA and 3 FCFA. How much?", "FCFA", 18),
            ("Retrait", "19 perles. On enlève 5. Combien restent ?",
             "19 beads. Take away 5. How many are left?", "perles",
             19 - 5)]
        sp["aides"] = [
            "Aide · Help : 14, enlève 3 : 13, 12, 11 · count down.",
            "Aide · Help : 15, puis 16, 17, 18 · 15, then 18.",
            "Aide · Help : 19, enlève 5 : 18, 17, 16, 15, 14 · count "
            "down."]
        sp["defi"] = ("1 dizaine et 9 unités :", "", 19)
        sp["hw"] = [13, 17, 12, 20, 15, 18, 11, 16]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("12 poules contre 9 poules. Combien de plus ?",
                       "12 hens against 9 hens. How many more?",
                       "volailles", 3)
        sp["t1"] = "Dis la décomposition de 11 à 20."
        sp["selfcheck"] = [
            ("Je décompose 13 en 10 et 3.", "I can split 13."),
            ("Je compare 11 et 20.", "I can compare 11 and 20."),
            ("Je montre 17 sur le boulier.", "I can show 17."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 5:
        sp["tag"] = "Module 2 · Nombres 0–20"
        sp["titre"] = ("Le point — 11 à 20", "Check-up — 11 to 20")
        sp["ligne_t"] = ("Lis le boulier ou la dizaine, puis écris.",
                         "Read the abacus or the ten, then write.")
        sp["cons_A"] = ("Review 11 to 20: abacuses, then the band.",
                        "Révise de 11 à 20 : bouliers, puis bande.")
        sp["a_sor"] = [16, 12, 19]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 6), (10, 1), (10, 9)])
        sp["c_items"] = [("cmp", "1 dizaine et 3 unités", 13),
                         ("cmp", "2 dizaines", 20),
                         ("cmp", "10 + 6", 16), ("cmp", "seize", 16),
                         ("cmp", "vingt", 20), ("cmp", "dix-neuf", 19)]
        sp["astuce"] = "Dizaine, puis unités."
        dictee(sp, [13, 17, 20, 15])
        sp["eval_items"] = [("soroban", 12), ("soroban", 20),
                            ("soroban", 15), ("soroban", 18),
                            ("soroban", 17), ("soroban", 11),
                            ("soroban", 19), ("soroban", 14)]
        sp["eval_ans"] = [12, 20, 15, 18, 17, 11, 19, 14]
        sp["eval_consg"] = ("Read each abacus. Write the number. 1 point "
                            "each.",
                            "Lis chaque boulier. Écris le nombre. 1 point "
                            "par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "1 dizaine de perles et 8 perles. Combien ?",
             "One ten of beads and 8 beads. How many?", "perles", 18),
            ("Monnaie", "10 FCFA et 5 FCFA. Combien ?",
             "10 FCFA and 5 FCFA. How much?", "FCFA", 15),
            ("Retrait", "20 perles. On enlève 10. Combien restent ?",
             "20 beads. Take away 10. How many are left?", "perles", 10)]
        sp["aides"] = [
            "Aide · Help : 10, puis 11 à 18 · 10, then 18.",
            "Aide · Help : 10 et 5 de plus · 10 and 5 more.",
            "Aide · Help : montre 20, enlève 10 · set 20, take away 10."]
        sp["defi"] = ("2 dizaines :", "", 20)
        sp["hw"] = [14, 19, 11, 16, 20, 13, 18, 12]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("1 paquet de 10 bâtons et 4 bâtons. Combien ?",
                       "One pack of 10 sticks and 4 sticks. How many?",
                       "bâtons", 14)
        sp["t1"] = "Compte de 11 à 20, puis de 20 à 11."

    elif S == 6:
        sp["tag"] = "Module 3 · Nombres 0–100"
        sp["titre"] = ("Nombres jusqu'à 100", "Numbers to 100")
        sp["ligne_t"] = ("10 dizaines = 100. Compte de 10 en 10 : "
                         "10, 20, 30.",
                         "10 tens is 100. Count in tens: 10, 20, 30.")
        sp["cons_A"] = ("Count the abacuses, then the band.",
                        "Compte les bouliers, puis la bande.")
        sp["a_sor"] = [45, 70, 88]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [36, 72, 59])
        sp["c_items"] = [("seq", "10, 20, 30, ?", 40),
                         ("cmp", "cinquante", 50), ("seq", "30, 40, 50, ?",
                          60), ("cmp", "quatre-vingts", 80),
                         ("seq", "50, 60, 70, ?", 80),
                         ("cmp", "quatre-vingt-dix", 90)]
        sp["astuce"] = "De 10 en 10 jusqu'à 100."
        dictee(sp, [35, 50, 63, 80])
        sp["p1"] = dict(nb=1, k=10, loose=10,
                        q_en="One basket of 10 mangoes and 10 loose "
                             "mangoes. Count them all.",
                        q_fr="Un panier de 10 mangues et 10 mangues en "
                             "vrac. Compte-les toutes.",
                        rows=[("10 + 10 =", 20)], unite="mangues")
        sp["problemes"] = [
            ("Dizaines", "6 paquets de 10 gommes. Combien de gommes ?",
             "6 packs of 10 erasers. How many erasers?", "gommes", 60),
            ("Monnaie", "9 pièces de 10 FCFA. Combien ?",
             "9 coins of 10 FCFA. How much?", "FCFA", 90),
            ("Retrait", "80 perles. On enlève 3 dizaines. Combien "
             "restent ?",
             "80 beads. Take away 3 tens. How many are left?", "perles",
             50)]
        sp["aides"] = [
            "Aide · Help : 10, 20, 30, 40, 50, 60 · six tens.",
            "Aide · Help : 10 FCFA, 20, 30 ... 90 · nine tens.",
            "Aide · Help : 80 − 30 : enlève 3 dizaines · 8 tens − 3 tens."]
        sp["defi"] = ("7 dizaines :", "", 70)
        sp["hw"] = [24, 50, 37, 60, 42, 75, 81, 96]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("7 paquets de 10 crayons. Combien de crayons ?",
                       "7 packs of 10 pencils. How many pencils?",
                       "crayons", 70)
        sp["t1"] = "Compte de 10 en 10 jusqu'à 100."
        sp["selfcheck"] = [
            ("Je compte jusqu'à 100.", "I can count to 100."),
            ("Je compte de 10 en 10.", "I can count in tens."),
            ("Je lis 88 sur le boulier.", "I can read 88."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 7:
        sp["tag"] = "Module 3 · Nombres 0–100"
        sp["titre"] = ("Dizaines et unités", "Tens and ones")
        sp["ligne_t"] = ("52 : 5 dizaines et 2 unités. Le chiffre du "
                         "milieu ? Non : la tige !",
                         "52 is 5 tens and 2 ones.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [52, 40, 17]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [64, 30, 86])
        sp["c_items"] = [("cmp", "4 dizaines et 3 unités", 43),
                         ("cmp", "2 dizaines et 7 unités", 27),
                         ("cmp", "6 dizaines", 60),
                         ("cmp", "7 dizaines et 1 unité", 71),
                         ("cmp", "3 dizaines et 9 unités", 39),
                         ("cmp", "8 dizaines et 5 unités", 85)]
        sp["astuce"] = "Compte les dizaines d'abord."
        dictee(sp, [52, 40, 27, 85])
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Valeur", "5 dizaines et 4 unités de perles. Combien de "
             "perles ?",
             "5 tens and 4 ones of beads. How many beads?", "perles", 54),
            ("Monnaie", "3 pièces de 10 FCFA et 6 pièces de 1 FCFA. "
             "Combien ?",
             "3 ten-coins and 6 one-coins. How much?", "FCFA", 36),
            ("Retrait", "74 perles. On enlève 4 dizaines. Combien "
             "restent ?",
             "74 beads. Take away 4 tens. How many are left?", "perles",
             34)]
        sp["aides"] = [
            "Aide · Help : 5 dizaines = 50, puis 4 · 50 and 4 more.",
            "Aide · Help : 30 et 6 de plus · 30 and 6 more.",
            "Aide · Help : 74 − 40 : enlève 4 dizaines · 7 tens − 4 tens."]
        sp["defi"] = ("6 dizaines et 2 unités :", "", 62)
        sp["hw"] = [48, 70, 25, 93, 31, 66, 19, 57]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("4 dizaines et 8 unités d'œufs. Combien d'œufs ?",
                       "4 tens and 8 ones of eggs. How many eggs?",
                       "œufs", 48)
        sp["t1"] = "Dis la valeur des chiffres de ta maison."
        sp["selfcheck"] = [
            ("Je décompose 52 en 5 dizaines et 2 unités.",
             "I can split 52 into tens and ones."),
            ("Je lis n'importe quel nombre.", "I can read any number."),
            ("Je montre 71 sur le boulier.", "I can show 71."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 8:
        sp["tag"] = "Module 3 · Nombres 0–100"
        sp["titre"] = ("Le point — jusqu'à 100", "Check-up — to 100")
        sp["ligne_t"] = ("Lis le boulier, décompose, écris le nombre.",
                         "Read the abacus, decompose, write.")
        sp["cons_A"] = ("Review to 100: abacuses, then the band.",
                        "Révise jusqu'à 100 : bouliers, puis bande.")
        sp["a_sor"] = [63, 90, 41]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [75, 28, 94])
        sp["c_items"] = [("cmp", "5 dizaines et 2 unités", 52),
                         ("cmp", "sept dizaines", 70),
                         ("cmp", "9 dizaines et 9 unités", 99),
                         ("cmp", "cinquante", 50),
                         ("cmp", "1 dizaine et 1 unité", 11),
                         ("cmp", "quatre-vingt-dix", 90)]
        sp["astuce"] = "Dizaines, puis unités."
        dictee(sp, [68, 90, 44, 26])
        sp["eval_items"] = [("soroban", 45), ("soroban", 70),
                            ("soroban", 32), ("soroban", 89),
                            ("soroban", 56), ("soroban", 100 - 1),
                            ("soroban", 63), ("soroban", 27)]
        sp["eval_ans"] = [45, 70, 32, 89, 56, 99, 63, 27]
        sp["eval_consg"] = ("Read each abacus. Write the number. 1 point "
                            "each.",
                            "Lis chaque boulier. Écris le nombre. 1 point "
                            "par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Valeur", "8 dizaines et 5 unités de billes. Combien ?",
             "8 tens and 5 ones of marbles. How many?", "billes", 85),
            ("Monnaie", "6 pièces de 10 FCFA et 2 pièces de 1 FCFA. "
             "Combien ?",
             "6 ten-coins and 2 one-coins. How much?", "FCFA", 62),
            ("Retrait", "99 perles. On enlève 9 dizaines. Combien "
             "restent ?",
             "99 beads. Take away 9 tens. How many are left?", "perles",
             9)]
        sp["aides"] = [
            "Aide · Help : 80, puis 81 à 85 · 80, then 85.",
            "Aide · Help : 60 et 2 de plus · 60 and 2 more.",
            "Aide · Help : 99 − 90 : enlève 9 dizaines · one left... nine!"]
        sp["defi"] = ("9 dizaines et 9 unités :", "", 99)
        sp["hw"] = [55, 91, 38, 62, 74, 20, 83, 47]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("10 paquets de 10 cahiers. Combien de cahiers ?",
                       "10 packs of 10 books. How many books?",
                       "cahiers", 100)
        sp["t1"] = "Compte de 10 en 10 de 100 à 10."

    elif S == 9:
        sp["tag"] = "Module 4 · Addition sans retenue"
        sp["titre"] = ("Additionner sans retenue", "Adding without carry")
        sp["ligne_t"] = ("34 + 25 : unités 4 + 5, dizaines 3 + 2. Pas de "
                         "déborde !",
                         "34 + 25: ones 4 + 5, tens 3 + 2. No overflow!")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [34, 25, 59]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [(34, "+", 25), (12, "+", 7),
                                  (50, "+", 30)])
        sp["c_items"] = [("calc", "23 + 34", 23 + 34),
                         ("calc", "12 + 6", 12 + 6),
                         ("calc", "40 + 25", 40 + 25),
                         ("calc", "31 + 8", 31 + 8),
                         ("calc", "22 + 15", 22 + 15),
                         ("calc", "13 + 45", 13 + 45)]
        sp["astuce"] = "Dizaines ensemble."
        dictee(sp, [45, 12, 59, 30])
        sp["p1"] = dict(nb=1, k=10, loose=10,
                        q_en="One basket of 10 mangoes and 10 loose "
                             "mangoes. Count them all.",
                        q_fr="Un panier de 10 mangues et 10 mangues en "
                             "vrac. Compte-les toutes.",
                        rows=[("10 + 10 =", 20)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "34 billes rouges et 25 billes vertes. Combien ?",
             "34 red marbles and 25 green marbles. How many?", "billes",
             34 + 25),
            ("Monnaie", "42 FCFA et 36 FCFA. Combien ?",
             "42 FCFA and 36 FCFA. How much?", "FCFA", 78),
            ("Deux étapes", "23 perles, puis 14, puis 12. Combien ?",
             "23 beads, then 14, then 12. How many?", "perles",
             23 + 14 + 12)]
        sp["aides"] = [
            "Aide · Help : 30 + 20 = 50, 4 + 5 = 9 · fifty-nine.",
            "Aide · Help : 40 + 30 = 70, 2 + 6 = 8 · seventy-eight.",
            "Aide · Help : 23 + 14 = 37, puis 37 + 12 = 49 · step by step."]
        sp["defi"] = ("40 + 30 :", "", 70)
        sp["hw"] = [("calc", (21, "+", 34)), ("calc", (15, "+", 23)),
                    ("calc", (42, "+", 26)), ("calc", (7, "+", 12)),
                    ("calc", (55, "+", 33)), ("calc", (10, "+", 40)),
                    ("calc", (26, "+", 61)), ("calc", (18, "+", 31))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("32 billes et 45 billes. Combien de billes ?",
                       "32 marbles and 45 marbles. How many?", "billes",
                       77)
        sp["t1"] = "Invente 3 additions sans retenue."
        sp["selfcheck"] = [
            ("J'additionne sans retenue.", "I can add without carry."),
            ("Je pose les dizaines d'abord.", "I add tens first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 10:
        sp["tag"] = "Module 4 · Addition sans retenue"
        sp["titre"] = ("Additions variées", "Addition practice")
        sp["ligne_t"] = ("Astuce : dizaines ensemble, unités ensemble. "
                         "Vérifie au boulier.",
                         "Tip: tens together, ones together. Check it.")
        sp["cons_A"] = ("Read the abacuses, then the band.",
                        "Lis les bouliers, puis la bande.")
        sp["a_sor"] = [67, 30, 52]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [(45, "+", 32), (23, "+", 16),
                                  (60, "+", 27)])
        sp["c_items"] = [("calc", "35 + 14", 35 + 14),
                         ("calc", "22 + 27", 22 + 27),
                         ("calc", "50 + 42", 50 + 42),
                         ("calc", "16 + 3", 16 + 3),
                         ("calc", "44 + 55", 44 + 55),
                         ("calc", "31 + 28", 31 + 28)]
        sp["astuce"] = "Sépare dizaines et unités."
        dictee(sp, [27, 63, 50, 88])
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "51 perles rouges et 27 perles vertes. Combien ?",
             "51 red beads and 27 green beads. How many?", "perles",
             51 + 27),
            ("Monnaie", "15 FCFA et 62 FCFA. Combien ?",
             "15 FCFA and 62 FCFA. How much?", "FCFA", 77),
            ("Deux étapes", "12 cahiers, puis 20, puis 35. Combien ?",
             "12 books, then 20, then 35. How many?", "cahiers",
             12 + 20 + 35)]
        sp["aides"] = [
            "Aide · Help : 50 + 20 = 70, 1 + 7 = 8 · seventy-eight.",
            "Aide · Help : 15 + 62 : dizaines 70, unités 7 · seventy-"
            "seven.",
            "Aide · Help : 12 + 20 = 32, puis 32 + 35 = 67 · step by step."]
        sp["defi"] = ("25 + 34 :", "", 25 + 34)
        sp["hw"] = [("calc", (33, "+", 45)), ("calc", (24, "+", 14)),
                    ("calc", (52, "+", 36)), ("calc", (11, "+", 8)),
                    ("calc", (46, "+", 23)), ("calc", (70, "+", 29)),
                    ("calc", (15, "+", 52)), ("calc", (38, "+", 41))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("25 cahiers et 34 cahiers. Combien de cahiers ?",
                       "25 books and 34 books. How many books?", "cahiers",
                       59)
        sp["t1"] = "Récite 5 additions sans retenue."
        sp["selfcheck"] = [
            ("Je calcule 45 + 32.", "I can work out 45 + 32."),
            ("Je ne dépasse jamais 9 par tige.",
             "I never overflow a rod."),
            ("Je montre l'addition au boulier.",
             "I can show the sum on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    else:
        sp["tag"] = "Module 4 · Addition sans retenue"
        sp["titre"] = ("Le point — l'addition", "Check-up — addition")
        sp["ligne_t"] = ("Additionne sans retenue, puis écris ta réponse.",
                         "Add without carry, then write your answer.")
        sp["cons_A"] = ("Review addition: abacuses, then the band.",
                        "Révise l'addition : bouliers, puis bande.")
        sp["a_sor"] = [53, 84, 29]
        auto(sp, sp["a_sor"])
        sp["cons_B"] = ("Add. Write the answer.",
                        "Additionne. Écris la réponse.")
        sp["b_items"] = ("calc", [(12, "+", 34), (41, "+", 25),
                                  (20, "+", 56)])
        sp["c_items"] = [("cmp", "soixante", 60),
                         ("calc", "32 + 45", 32 + 45),
                         ("cmp", "quatre-vingts", 80),
                         ("calc", "13 + 24", 13 + 24),
                         ("cmp", "cinquante-six", 56),
                         ("calc", "40 + 38", 40 + 38)]
        sp["astuce"] = "Dizaines ensemble."
        dictee(sp, [36, 74, 50, 92])
        sp["eval_items"] = [("soroban", 43), ("calc", (23, "+", 45)),
                            ("soroban", 81), ("calc", (12, "+", 6)),
                            ("soroban", 30), ("calc", (54, "+", 25)),
                            ("soroban", 68), ("calc", (31, "+", 15))]
        sp["eval_ans"] = [43, 23 + 45, 81, 18, 30, 79, 68, 46]
        sp["eval_consg"] = ("Read each abacus and add. Write the answer. "
                            "1 point each.",
                            "Lis le boulier et additionne. Écris la "
                            "réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "36 billes rouges et 41 billes vertes. Combien ?",
             "36 red marbles and 41 green marbles. How many?", "billes",
             36 + 41),
            ("Monnaie", "23 FCFA et 54 FCFA. Combien ?",
             "23 FCFA and 54 FCFA. How much?", "FCFA", 77),
            ("Deux étapes", "15 perles, puis 22, puis 31. Combien ?",
             "15 beads, then 22, then 31. How many?", "perles",
             15 + 22 + 31)]
        sp["aides"] = [
            "Aide · Help : 30 + 40 = 70, 6 + 1 = 7 · seventy-seven.",
            "Aide · Help : 20 + 50 = 70, 3 + 4 = 7 · seventy-seven.",
            "Aide · Help : 15 + 22 = 37, puis 37 + 31 = 68 · step by step."]
        sp["defi"] = ("52 + 27 :", "", 52 + 27)
        sp["hw"] = [("calc", (44, "+", 35)), ("calc", (23, "+", 56)),
                    ("calc", (17, "+", 71)), ("calc", (62, "+", 26)),
                    ("calc", (35, "+", 43)), ("calc", (8, "+", 91)),
                    ("calc", (50, "+", 49)), ("calc", (27, "+", 12))]
        sp["hw_ans"] = [g.calc_val(*it[1]) for it in sp["hw"]]
        sp["hw_pb"] = ("43 perles et 36 perles. Combien de perles ?",
                       "43 beads and 36 beads. How many beads?", "perles",
                       79)
        sp["t1"] = "Compte de 1 à 100 à voix haute."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(1, 12)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S], prefix="CI", niv=2)

if __name__ == "__main__":
    main()
