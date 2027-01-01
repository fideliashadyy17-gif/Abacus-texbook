#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KG — Modules M3 (S6-8 : nombres 11-20) et M4 (S9-11 : addition 0-10).
Réutilise le gabarit maternelle de build_kg_m1m2.py : bande paramétrable
11-20, dizaines pleines (rangée de 10), groupes +/− picturaux, mangues
en vrac, évaluations notées /8 en S8 et S11. DIRECT uniquement.
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

HOLES = {6: (2, 5, 8), 7: (1, 6, 9), 8: (0, 4, 9),
         9: (2, 5, 8), 10: (0, 5, 9), 11: (1, 4, 7)}

def make_spec(S):
    assert 6 <= S <= 11
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7),
              band_holes=HOLES[S], band_from=11 if S <= 8 else 1)
    assert len(set(sp["band_holes"])) == 3

    if S == 6:
        sp["tag"] = "Module 3 · Nombres 11–20"
        sp["titre"] = ("Nombres 11 à 20", "Numbers 11 to 20")
        sp["ligne_t"] = ("11 : 1 dizaine et 1 unité. 20 : 2 dizaines.",
                         "11 is one ten and one one. 20 is two tens.")
        sp["cons_A"] = ("Count 11 to 20 on the abacus, then complete the "
                        "number band.",
                        "Compte de 11 à 20 sur le boulier, puis complète la "
                        "bande.")
        sp["a_sor"] = [11, 15, 20]
        sp["captions"] = ["11 · onze", "15 · quinze", "20 · vingt"]
        sp["cons_B"] = ("Read each abacus and write the number.",
                        "Lis chaque boulier et écris le nombre.")
        sp["b_items"] = ("soroban", [13, 17, 12])
        sp["c_items"] = [("cmp", "onze", 11), ("cmp", "quatorze", 14),
                         ("cmp", "dix-sept", 17), ("cmp", "vingt", 20),
                         ("cmp", "treize", 13), ("cmp", "seize", 16)]
        sp["astuce"] = "10 et les unités."
        sp["dictee"] = [("quinze", "Fifteen", 15), ("vingt", "Twenty", 20),
                        ("onze", "Eleven", 11), ("dix-huit", "Eighteen", 18)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "10 billes rouges et 4 billes vertes. Compte les "
             "billes.",
             "10 red marbles and 4 green marbles. Count the marbles.",
             "billes", 10 + 4),
            ("Monnaie", "1 pièce de 10 FCFA et 5 pièces de 1 FCFA. "
             "Combien ?",
             "One 10-FCFA coin and 5 one-FCFA coins. How much?",
             "FCFA", 10 + 5),
            ("Retrait", "18 oiseaux sur l'arbre. 8 s'envolent. Combien "
             "restent ?",
             "18 birds on the tree. 8 fly away. How many are left?",
             "oiseaux", 18 - 8)]
        sp["aides"] = [
            "Aide · Help : 10, puis 11, 12, 13, 14 · 10, then 11, 12, 13, "
            "14.",
            "Aide · Help : 10 et 5 de plus · 10 and 5 more.",
            "Aide · Help : montre 18, enlève 8 · set 18, take 8 away."]
        sp["defi"] = ("2 dizaines :", "", 20)
        sp["hw"] = [11, 14, 17, 20, 12, 15, 18, 13]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("10 poules et 5 poussins. Combien ?",
                       "10 hens and 5 chicks. How many?",
                       "volailles", 10 + 5)
        sp["t1"] = "Compte de 11 à 20 à voix haute."
        sp["selfcheck"] = [
            ("Je compte de 11 à 20.", "I can count from 11 to 20."),
            ("Je lis 1 dizaine et des unités.",
             "I can read one ten and some ones."),
            ("Je montre 15 sur le boulier.", "I can show 15 on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 7:
        sp["tag"] = "Module 3 · Nombres 11–20"
        sp["titre"] = ("Décomposer 11 à 20", "Decomposing 11 to 20")
        sp["ligne_t"] = ("1 dizaine pleine = 10. Puis les unités : "
                         "10 et 4 = 14.",
                         "One full ten is 10. Then ones: 10 and 4 is 14.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [14, 20, 11]
        sp["captions"] = ["14 · quatorze", "20 · vingt", "11 · onze"]
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 3), (10, 8), (10, 10)])
        sp["c_items"] = [("cmp", "10 + 4", 10 + 4), ("cmp", "10 + 7", 10 + 7),
                         ("cmp", "10 + 2", 10 + 2), ("cmp", "10 + 9", 10 + 9),
                         ("cmp", "10 + 5", 10 + 5),
                         ("cmp", "10 + 10", 10 + 10)]
        sp["astuce"] = "10 et quelques unités."
        sp["dictee"] = [("treize", "Thirteen", 13), ("vingt", "Twenty", 20),
                        ("onze", "Eleven", 11),
                        ("dix-sept", "Seventeen", 17)]
        sp["p1"] = dict(nb=1, k=10, loose=5,
                        q_en="One basket of 10 mangoes and 5 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 10 mangues et 5 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("10 + 5 =", 10 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Décomposition", "1 dizaine de perles et 4 perles. Combien de "
             "perles ?",
             "One ten of beads and 4 beads. How many beads?", "perles",
             10 + 4),
            ("Monnaie", "10 FCFA et 5 FCFA. Combien en tout ?",
             "10 FCFA and 5 FCFA. How much in all?", "FCFA", 10 + 5),
            ("Deux étapes", "10 billes, puis 5, puis 3. Combien ?",
             "10 marbles, then 5, then 3. How many?", "billes",
             10 + 5 + 3)]
        sp["aides"] = [
            "Aide · Help : 1 dizaine = 10, puis 4 · one ten is 10, then 4.",
            "Aide · Help : 10, puis 11, 12, 13, 14, 15 · 10, then 15.",
            "Aide · Help : 10, puis 15, puis 16, 17, 18 · 10, then 15, "
            "then 18."]
        sp["defi"] = ("1 dizaine et 6 unités :", "", 10 + 6)
        sp["hw"] = [12, 15, 19, 11, 17, 14, 20, 16]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("1 paquet de 10 cahiers et 7 cahiers. Combien ?",
                       "One pack of 10 books and 7 books. How many?",
                       "cahiers", 10 + 7)
        sp["t1"] = "Dis la décomposition de 11 à 20."
        sp["selfcheck"] = [
            ("Je décompose 13 en 10 et 3.", "I can split 13 into 10 and 3."),
            ("Je compte une dizaine pleine.", "I can count one full ten."),
            ("Je montre 18 sur le boulier.", "I can show 18 on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 8:
        sp["tag"] = "Module 3 · Nombres 11–20"
        sp["titre"] = ("Le point — 11 à 20", "Check-up — 11 to 20")
        sp["ligne_t"] = ("Lis le boulier ou la dizaine, puis écris le "
                         "nombre.",
                         "Read the abacus or the ten, then write the "
                         "number.")
        sp["cons_A"] = ("Review 11 to 20: abacuses, then the number band.",
                        "Révise de 11 à 20 : bouliers, puis bande.")
        sp["a_sor"] = [16, 12, 19]
        sp["captions"] = ["16 · seize", "12 · douze", "19 · dix-neuf"]
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 6), (10, 1), (10, 9)])
        sp["c_items"] = [("cmp", "10 + 8", 18), ("cmp", "quatorze", 14),
                         ("cmp", "10 + 3", 13), ("cmp", "seize", 16),
                         ("cmp", "10 + 1", 11), ("cmp", "vingt", 20)]
        sp["astuce"] = "Dizaine, puis unités."
        sp["dictee"] = [("douze", "Twelve", 12),
                        ("dix-neuf", "Nineteen", 19),
                        ("quinze", "Fifteen", 15), ("vingt", "Twenty", 20)]
        sp["eval_items"] = [("soroban", 12), ("soroban", 20),
                            ("soroban", 15), ("soroban", 18),
                            ("dots", 14), ("dots", 17), ("dots", 19),
                            ("dots", 11)]
        sp["eval_ans"] = [v for _, v in sp["eval_items"]]
        sp["eval_consg"] = ("Read each abacus or count the beads. Write the "
                            "number. 1 point each.",
                            "Lis le boulier ou compte les perles. Écris le "
                            "nombre. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "1 dizaine de billes et 6 billes. Combien ?",
             "One ten of marbles and 6 marbles. How many?", "billes",
             10 + 6),
            ("Monnaie", "10 FCFA et 8 FCFA. Combien ?",
             "10 FCFA and 8 FCFA. How much?", "FCFA", 10 + 8),
            ("Retrait", "19 perles. On enlève 9. Combien restent ?",
             "19 beads. Take away 9. How many are left?", "perles",
             19 - 9)]
        sp["aides"] = [
            "Aide · Help : 10, puis 11, 12, 13, 14, 15, 16 · 10, then 16.",
            "Aide · Help : 10 et 8 de plus · 10 and 8 more.",
            "Aide · Help : montre 19, enlève 9 · set 19, take 9 away."]
        sp["defi"] = ("1 dizaine et 9 unités :", "", 19)
        sp["hw"] = [13, 16, 19, 12, 20, 15, 18, 11]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("1 boîte de 10 œufs et 8 œufs. Combien ?",
                       "One box of 10 eggs and 8 eggs. How many?",
                       "œufs", 10 + 8)
        sp["t1"] = "Compte de 11 à 20, puis de 20 à 11."

    elif S == 9:
        sp["tag"] = "Module 4 · Addition"
        sp["titre"] = ("Additionner jusqu'à 10", "Adding within 10")
        sp["ligne_t"] = ("Réunir : 2 et 3 font 5. Au boulier : montre 2, "
                         "puis +3.",
                         "Put together: 2 and 3 make 5. On the abacus: set "
                         "2, then add 3.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [4, 7, 10]
        sp["captions"] = ["4 · quatre", "7 · sept", "10 · dix"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("add", [(2, 3), (6, 1), (5, 5)])
        sp["c_items"] = [("cmp", "2 + 3", 2 + 3), ("cmp", "4 + 4", 4 + 4),
                         ("cmp", "1 + 6", 1 + 6), ("cmp", "5 + 2", 5 + 2),
                         ("cmp", "3 + 3", 3 + 3), ("cmp", "3 + 6", 3 + 6)]
        sp["astuce"] = "Grand d'abord : 6, puis 7, 8, 9."
        sp["dictee"] = [("cinq", "Five", 5), ("dix", "Ten", 10),
                        ("sept", "Seven", 7), ("deux", "Two", 2)]
        sp["p1"] = dict(nb=2, k=3,
                        q_en="Each basket holds 3 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 3 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("3 + 3 =", 3 + 3)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "4 billes rouges et 5 billes vertes. Combien de "
             "billes ?",
             "4 red marbles and 5 green marbles. How many marbles?",
             "billes", 4 + 5),
            ("Monnaie", "2 FCFA et 3 FCFA. Combien en tout ?",
             "2 FCFA and 3 FCFA. How much in all?", "FCFA", 2 + 3),
            ("Deux étapes", "3 billes, puis 2, puis 1. Combien ?",
             "3 marbles, then 2, then 1. How many?", "billes", 3 + 2 + 1)]
        sp["aides"] = [
            "Aide · Help : montre 4, puis +5 · set 4, then add 5.",
            "Aide · Help : 2 et 3, compte tout · 2 and 3, count them all.",
            "Aide · Help : 3, puis 5, puis 6 · 3, then 5, then 6."]
        sp["defi"] = ("2 et 3 et 5 :", "", 2 + 3 + 5)
        sp["hw"] = [("add", (2, 3)), ("add", (4, 1)), ("add", (3, 3)),
                    ("add", (5, 4)), ("add", (1, 6)), ("add", (2, 2)),
                    ("add", (4, 4)), ("add", (5, 5))]
        sp["hw_ans"] = [a + b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("5 mangues et 4 mangues. Combien ?",
                       "5 mangoes and 4 mangoes. How many?",
                       "mangues", 5 + 4)
        sp["t1"] = "Récite des additions jusqu'à 10."
        sp["selfcheck"] = [
            ("Je réunit deux groupes.", "I can put two groups together."),
            ("Je calcule 2 + 3.", "I can work out 2 + 3."),
            ("Je montre 5 + 5 au boulier.",
             "I can show 5 + 5 on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 10:
        sp["tag"] = "Module 4 · Addition"
        sp["titre"] = ("Additions variées", "Addition practice")
        sp["ligne_t"] = ("Astuce : commence par le plus grand. "
                         "6 + 3 : 6, puis 7, 8, 9.",
                         "Tip: start from the greater. 6 + 3: 6, then 7, "
                         "8, 9.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [6, 9, 10]
        sp["captions"] = ["6 · six", "9 · neuf", "10 · dix"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("add", [(3, 4), (2, 2), (6, 4)])
        sp["c_items"] = [("cmp", "4 + 5", 4 + 5), ("cmp", "2 + 7", 2 + 7),
                         ("cmp", "3 + 6", 3 + 6), ("cmp", "1 + 8", 1 + 8),
                         ("cmp", "5 + 5", 5 + 5), ("cmp", "6 + 3", 6 + 3)]
        sp["astuce"] = "Grand d'abord, puis compte."
        sp["dictee"] = [("six", "Six", 6), ("un", "One", 1),
                        ("dix", "Ten", 10), ("quatre", "Four", 4)]
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "7 perles rouges et 2 perles vertes. Combien de "
             "perles ?",
             "7 red beads and 2 green beads. How many beads?", "perles",
             7 + 2),
            ("Monnaie", "5 FCFA et 3 FCFA. Combien en tout ?",
             "5 FCFA and 3 FCFA. How much in all?", "FCFA", 5 + 3),
            ("Deux étapes", "2 billes, puis 3, puis 4. Combien ?",
             "2 marbles, then 3, then 4. How many?", "billes", 2 + 3 + 4)]
        sp["aides"] = [
            "Aide · Help : montre 7, puis +2 · set 7, then add 2.",
            "Aide · Help : 5, puis 6, 7, 8 · 5, then 6, 7, 8.",
            "Aide · Help : 2, puis 5, puis 9 · 2, then 5, then 9."]
        sp["defi"] = ("1 et 9 :", "", 1 + 9)
        sp["hw"] = [("add", (4, 4)), ("add", (3, 5)), ("add", (2, 6)),
                    ("add", (1, 8)), ("add", (5, 4)), ("add", (6, 2)),
                    ("add", (3, 3)), ("add", (7, 2))]
        sp["hw_ans"] = [a + b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("6 poules et 3 poussins. Combien ?",
                       "6 hens and 3 chicks. How many?",
                       "volailles", 6 + 3)
        sp["t1"] = "Invente 5 additions qui font 10."
        sp["selfcheck"] = [
            ("Je calcule 4 + 5.", "I can work out 4 + 5."),
            ("Je commence par le plus grand.",
             "I start from the greater number."),
            ("Je montre 6 + 4 au boulier.",
             "I can show 6 + 4 on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    else:
        sp["tag"] = "Module 4 · Addition"
        sp["titre"] = ("Le point — l'addition", "Check-up — addition")
        sp["ligne_t"] = ("Compte les groupes, puis écris le total.",
                         "Count the groups, then write the total.")
        sp["cons_A"] = ("Review addition: abacuses, then the number band.",
                        "Révise l'addition : bouliers, puis bande.")
        sp["a_sor"] = [5, 8, 10]
        sp["captions"] = ["5 · cinq", "8 · huit", "10 · dix"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("add", [(1, 4), (3, 3), (2, 5)])
        sp["c_items"] = [("cmp", "3 + 4", 7), ("cmp", "sept", 7),
                         ("cmp", "2 + 6", 8), ("cmp", "cinq", 5),
                         ("cmp", "4 + 4", 8), ("cmp", "dix", 10)]
        sp["astuce"] = "Compte tout, calmement."
        sp["dictee"] = [("huit", "Eight", 8), ("trois", "Three", 3),
                        ("dix", "Ten", 10), ("cinq", "Five", 5)]
        sp["eval_items"] = [("soroban", 3), ("soroban", 5), ("soroban", 6),
                            ("soroban", 4), ("add", (3, 4)), ("add", (2, 6)),
                            ("add", (5, 4)), ("add", (5, 5))]
        sp["eval_ans"] = [v if kind in ("soroban", "dots")
                          else v[0] + v[1]
                          for kind, v in sp["eval_items"]]
        sp["eval_consg"] = ("Read each abacus and count each group. Write "
                            "the answer. 1 point each.",
                            "Lis le boulier et compte chaque groupe. Écris "
                            "la réponse. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=4,
                        q_en="Each basket holds 4 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 4 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("4 + 4 =", 4 + 4)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "3 billes rouges et 6 billes vertes. Combien ?",
             "3 red marbles and 6 green marbles. How many?", "billes",
             3 + 6),
            ("Monnaie", "6 FCFA et 4 FCFA. Combien en tout ?",
             "6 FCFA and 4 FCFA. How much in all?", "FCFA", 6 + 4),
            ("Deux étapes", "1 bille, puis 4, puis 5. Combien ?",
             "1 marble, then 4, then 5. How many?", "billes", 1 + 4 + 5)]
        sp["aides"] = [
            "Aide · Help : 3, puis 4, 5, 6, 7, 8, 9 · 3, then 4 to 9.",
            "Aide · Help : 6 et 4 : 6, puis 7, 8, 9, 10 · 6 then 10.",
            "Aide · Help : 1, puis 5, puis 10 · 1, then 5, then 10."]
        sp["defi"] = ("3 et 4 et 3 :", "", 3 + 4 + 3)
        sp["hw"] = [("add", (2, 4)), ("add", (3, 5)), ("add", (1, 7)),
                    ("add", (5, 5)), ("add", (4, 3)), ("add", (6, 2)),
                    ("add", (2, 2)), ("add", (4, 6))]
        sp["hw_ans"] = [a + b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("4 mangues et 6 mangues. Combien ?",
                       "4 mangoes and 6 mangoes. How many?",
                       "mangues", 4 + 6)
        sp["t1"] = "Compte de 1 à 20 à voix haute."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(6, 12)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
