#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KG — Modules M5 (S12-14 : soustraction 0-10) et M6 (S15-17 : comparaison,
ordres et égalités). Réutilise le gabarit maternelle build_kg_m1m2.py :
groupes − picturaux, chips « a ou b : + grand/+ petit », évaluations
notées /8 en S14 et S17. DIRECT uniquement.
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

MOINS = " \u2212 "
HOLES = {12: (1, 4, 7), 13: (2, 6, 9), 14: (0, 3, 8),
         15: (1, 5, 9), 16: (2, 4, 9), 17: (0, 6, 8)}

def make_spec(S):
    assert 12 <= S <= 17
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S])
    assert len(set(sp["band_holes"])) == 3

    if S == 12:
        sp["tag"] = "Module 5 · Soustraction"
        sp["titre"] = ("Soustraire : le retrait", "Subtraction: take away")
        sp["ligne_t"] = ("Retirer : montre 8, puis enlève 3. "
                         "Il reste 5.",
                         "Take away: set 8, then remove 3. 5 are left.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [3, 8, 10]
        sp["captions"] = ["3 · trois", "8 · huit", "10 · dix"]
        sp["cons_B"] = ("Count the group, take away, write what is left.",
                        "Compte le groupe, enlève, écris ce qui reste.")
        sp["b_items"] = ("sub", [(5, 2), (9, 3), (6, 1)])
        sp["c_items"] = [("cmp", "5" + MOINS + "2", 5 - 2),
                         ("cmp", "8" + MOINS + "3", 8 - 3),
                         ("cmp", "10" + MOINS + "4", 10 - 4),
                         ("cmp", "7" + MOINS + "6", 7 - 6),
                         ("cmp", "9" + MOINS + "1", 9 - 1),
                         ("cmp", "4" + MOINS + "4", 4 - 4)]
        sp["astuce"] = "Enlève perle par perle."
        sp["dictee"] = [("quatre", "Four", 4), ("dix", "Ten", 10),
                        ("deux", "Two", 2), ("sept", "Seven", 7)]
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Retrait", "8 billes rouges. On enlève 3 billes. Combien "
             "restent ?",
             "8 red marbles. Take away 3. How many are left?", "billes",
             8 - 3),
            ("Monnaie", "10 FCFA. On dépense 4 FCFA. Combien reste-t-il ?",
             "10 FCFA. Spend 4 FCFA. How much is left?", "FCFA", 10 - 4),
            ("Deux étapes", "9 perles. On enlève 2, puis 1. Combien "
             "restent ?",
             "9 beads. Take away 2, then 1. How many are left?", "perles",
             9 - 2 - 1)]
        sp["aides"] = [
            "Aide · Help : montre 8, enlève 3 · set 8, take away 3.",
            "Aide · Help : 10, enlève 4 : 9, 8, 7, 6 · 10 take away 4.",
            "Aide · Help : 9, puis 7, puis 6 · 9, then 7, then 6."]
        sp["defi"] = ("9" + MOINS + "4 :", "", 9 - 4)
        sp["hw"] = [("sub", (6, 2)), ("sub", (8, 5)), ("sub", (10, 7)),
                    ("sub", (4, 1)), ("sub", (9, 6)), ("sub", (5, 4)),
                    ("sub", (7, 3)), ("sub", (10, 9))]
        sp["hw_ans"] = [a - b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("7 chèvres. 2 partent. Combien restent ?",
                       "7 goats. 2 leave. How many are left?",
                       "chèvres", 7 - 2)
        sp["t1"] = "Récite des soustractions jusqu'à 10."
        sp["selfcheck"] = [
            ("J'enlève des perles au boulier.",
             "I can take beads away on the abacus."),
            ("Je calcule 5 − 2.", "I can work out 5 − 2."),
            ("Je montre 10 − 4 au boulier.",
             "I can show 10 − 4 on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 13:
        sp["tag"] = "Module 5 · Soustraction"
        sp["titre"] = ("Soustractions variées", "Subtraction practice")
        sp["ligne_t"] = ("Astuce : compte ce qui reste, à voix haute. "
                         "9 − 4 : 5 !",
                         "Tip: count what is left out loud. 9 take away 4 "
                         "is 5!")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [6, 9, 4]
        sp["captions"] = ["6 · six", "9 · neuf", "4 · quatre"]
        sp["cons_B"] = ("Count the group, take away, write what is left.",
                        "Compte le groupe, enlève, écris ce qui reste.")
        sp["b_items"] = ("sub", [(8, 4), (10, 2), (7, 6)])
        sp["c_items"] = [("cmp", "6" + MOINS + "3", 6 - 3),
                         ("cmp", "10" + MOINS + "5", 10 - 5),
                         ("cmp", "9" + MOINS + "7", 9 - 7),
                         ("cmp", "5" + MOINS + "1", 5 - 1),
                         ("cmp", "8" + MOINS + "8", 8 - 8),
                         ("cmp", "10" + MOINS + "1", 10 - 1)]
        sp["astuce"] = "Compte ce qui reste."
        sp["dictee"] = [("cinq", "Five", 5), ("neuf", "Nine", 9),
                        ("un", "One", 1), ("dix", "Ten", 10)]
        sp["p1"] = dict(nb=1, k=8, loose=2,
                        q_en="One basket of 8 mangoes and 2 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 8 mangues et 2 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("8 + 2 =", 8 + 2)], unite="mangues")
        sp["problemes"] = [
            ("Retrait", "10 œufs. On en casse 2. Combien restent ?",
             "10 eggs. 2 break. How many are left?", "œufs", 10 - 2),
            ("Monnaie", "9 FCFA. On achète pour 5 FCFA. Combien reste-t-il ?",
             "9 FCFA. Buy for 5 FCFA. How much is left?", "FCFA", 9 - 5),
            ("Deux étapes", "10 billes. On enlève 3, puis 4. Combien ?",
             "10 marbles. Take away 3, then 4. How many?", "billes",
             10 - 3 - 4)]
        sp["aides"] = [
            "Aide · Help : montre 10, enlève 2 · set 10, take away 2.",
            "Aide · Help : 9 moins 5 : 8, 7, 6, 5, 4 · count down.",
            "Aide · Help : 10, puis 7, puis 3 · 10, then 7, then 3."]
        sp["defi"] = ("10" + MOINS + "6 :", "", 10 - 6)
        sp["hw"] = [("sub", (7, 4)), ("sub", (9, 8)), ("sub", (10, 6)),
                    ("sub", (5, 3)), ("sub", (8, 2)), ("sub", (6, 5)),
                    ("sub", (10, 6)), ("sub", (9, 2))]
        sp["hw_ans"] = [a - b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("9 oiseaux. 5 s'envolent. Combien restent ?",
                       "9 birds. 5 fly away. How many are left?",
                       "oiseaux", 9 - 5)
        sp["t1"] = "Invente 5 soustractions qui font 0."
        sp["selfcheck"] = [
            ("Je calcule 8 − 4.", "I can work out 8 − 4."),
            ("J'enlève jusqu'à zéro.", "I can take away down to zero."),
            ("Je montre 10 − 6 au boulier.",
             "I can show 10 − 6 on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 14:
        sp["tag"] = "Module 5 · Soustraction"
        sp["titre"] = ("Le point — la soustraction",
                       "Check-up — subtraction")
        sp["ligne_t"] = ("Montre la soustraction au boulier, puis écris.",
                         "Show the subtraction on the abacus, then write.")
        sp["cons_A"] = ("Review subtraction: abacuses, then the number "
                        "band.",
                        "Révise la soustraction : bouliers, puis bande.")
        sp["a_sor"] = [7, 10, 5]
        sp["captions"] = ["7 · sept", "10 · dix", "5 · cinq"]
        sp["cons_B"] = ("Count the group, take away, write what is left.",
                        "Compte le groupe, enlève, écris ce qui reste.")
        sp["b_items"] = ("sub", [(6, 3), (9, 2), (10, 8)])
        sp["c_items"] = [("cmp", "sept", 7), ("cmp", "10" + MOINS + "3", 7),
                         ("cmp", "cinq", 5), ("cmp", "8" + MOINS + "4", 4),
                         ("cmp", "neuf", 9), ("cmp", "10" + MOINS + "8", 2)]
        sp["astuce"] = "Enlève, puis compte."
        sp["dictee"] = [("huit", "Eight", 8), ("trois", "Three", 3),
                        ("dix", "Ten", 10), ("six", "Six", 6)]
        sp["eval_items"] = [("soroban", 7), ("soroban", 9),
                            ("soroban", 10), ("soroban", 2),
                            ("sub", (5, 1)), ("sub", (8, 3)),
                            ("sub", (9, 3)), ("sub", (4, 1))]
        sp["eval_ans"] = [v if kind in ("soroban", "dots") else v[0] - v[1]
                          for kind, v in sp["eval_items"]]
        sp["eval_consg"] = ("Read each abacus and take away. Write the "
                            "answer. 1 point each.",
                            "Lis le boulier et enlève. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=4,
                        q_en="Each basket holds 4 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 4 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("4 + 4 =", 4 + 4)], unite="mangues")
        sp["problemes"] = [
            ("Retrait", "6 mangues. On en mange 4. Combien restent ?",
             "6 mangoes. Eat 4. How many are left?", "mangues", 6 - 4),
            ("Monnaie", "10 FCFA. On dépense 7 FCFA. Combien reste-t-il ?",
             "10 FCFA. Spend 7 FCFA. How much is left?", "FCFA", 10 - 7),
            ("Deux étapes", "8 perles. On enlève 1, puis 3. Combien ?",
             "8 beads. Take away 1, then 3. How many?", "perles",
             8 - 1 - 3)]
        sp["aides"] = [
            "Aide · Help : montre 6, enlève 4 · set 6, take away 4.",
            "Aide · Help : 10 moins 7 : 9, 8, 7, 6, 5, 4, 3 · count down.",
            "Aide · Help : 8, puis 7, puis 4 · 8, then 7, then 4."]
        sp["defi"] = ("10" + MOINS + "10 :", "", 10 - 10)
        sp["hw"] = [("sub", (3, 1)), ("sub", (7, 5)), ("sub", (10, 4)),
                    ("sub", (9, 9)), ("sub", (6, 4)), ("sub", (8, 7)),
                    ("sub", (5, 2)), ("sub", (10, 1))]
        sp["hw_ans"] = [a - b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("5 balles. On en perd 2. Combien restent ?",
                       "5 balls. 2 are lost. How many are left?",
                       "balles", 5 - 2)
        sp["t1"] = "Compte de 20 à 1 à voix haute."

    elif S == 15:
        sp["tag"] = "Module 6 · Comparaison"
        sp["titre"] = ("Plus grand, plus petit", "Greater and smaller")
        sp["ligne_t"] = ("Comparer : celui qui a plus de perles est plus "
                         "grand.",
                         "Compare: the one with more beads is greater.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [2, 9, 6]
        sp["captions"] = ["2 · deux", "9 · neuf", "6 · six"]
        sp["cons_B"] = ("Two groups: write the greater number.",
                        "Deux groupes : écris le plus grand nombre.")
        sp["b_items"] = ("compare", [(3, 8), (10, 5), (7, 4)])
        sp["c_items"] = [("cmp", "2 ou 7 : + grand ?", max(2, 7)),
                         ("cmp", "9 ou 1 : + grand ?", max(9, 1)),
                         ("cmp", "4 ou 6 : + grand ?", max(4, 6)),
                         ("cmp", "10 ou 3 : + grand ?", max(10, 3)),
                         ("cmp", "3 ou 5 : + petit ?", min(3, 5)),
                         ("cmp", "8 ou 2 : + petit ?", min(8, 2))]
        sp["astuce"] = "Compte, puis compare."
        sp["dictee"] = [("neuf", "Nine", 9), ("deux", "Two", 2),
                        ("dix", "Ten", 10), ("cinq", "Five", 5)]
        sp["p1"] = dict(nb=2, k=3,
                        q_en="Each basket holds 3 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 3 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("3 + 3 =", 3 + 3)], unite="mangues")
        sp["problemes"] = [
            ("Comparaison", "Aïcha a 9 billes, Ali a 4 billes. Qui a le "
             "plus ? Combien de plus ?",
             "Aïsha has 9 marbles, Ali has 4. Who has more? How many "
             "more?", "billes", 9 - 4),
            ("Monnaie", "Une pomme coûte 8 FCFA, une poire 5 FCFA. "
             "Combien de plus pour la pomme ?",
             "An apple costs 8 FCFA, a pear 5 FCFA. How much more for the "
             "apple?", "FCFA", 8 - 5),
            ("Ordre", "Range du plus petit au plus grand : 7, 2, 9. "
             "Quel est le plus grand ?",
             "Order from smallest to greatest: 7, 2, 9. Which is the "
             "greatest?", "", 9)]
        sp["aides"] = [
            "Aide · Help : 9, enlève 4 : 8, 7, 6, 5 · 9 take away 4.",
            "Aide · Help : 8 moins 5, montre-le au boulier · show it.",
            "Aide · Help : 2, puis 7, puis 9 · 2, then 7, then 9."]
        sp["defi"] = ("Plus grand : 3 ou 8 :", "", 8)
        sp["hw"] = [3, 9, 6, 10, 1, 8, 4, 7]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("8 perles contre 5 perles. Combien de plus ?",
                       "8 beads against 5 beads. How many more?",
                       "perles", 8 - 5)
        sp["t1"] = "Compare deux groupes d'objets."
        sp["selfcheck"] = [
            ("Je compare deux groupes.", "I can compare two groups."),
            ("Je trouve le plus grand.", "I can find the greater one."),
            ("Je trouve le plus petit.", "I can find the smaller one."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 16:
        sp["tag"] = "Module 6 · Comparaison"
        sp["titre"] = ("Comparer et égalités", "Comparing and equalities")
        sp["ligne_t"] = ("Égal : le même nombre. 3 + 3 et 2 + 4 font tous "
                         "les deux 6.",
                         "Equal: the same number. 3 + 3 and 2 + 4 both "
                         "make 6.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [5, 8, 10]
        sp["captions"] = ["5 · cinq", "8 · huit", "10 · dix"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("add", [(3, 3), (2, 4), (5, 5)])
        sp["c_items"] = [("cmp", "4 ou 9 : + grand ?", max(4, 9)),
                         ("cmp", "6 ou 6 : + grand ?", 6),
                         ("cmp", "10 ou 1 : + grand ?", max(10, 1)),
                         ("cmp", "7 ou 5 : + petit ?", min(7, 5)),
                         ("cmp", "2 + 3", 2 + 3),
                         ("cmp", "1 + 6", 1 + 6)]
        sp["astuce"] = "Égal : le même nombre."
        sp["dictee"] = [("six", "Six", 6), ("un", "One", 1),
                        ("dix", "Ten", 10), ("quatre", "Four", 4)]
        sp["p1"] = dict(nb=2, k=2,
                        q_en="Each basket holds 2 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 2 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("2 + 2 =", 2 + 2)], unite="mangues")
        sp["problemes"] = [
            ("Égalité", "Ali a 6 billes et Aïcha a 6 billes. Qui a le "
             "plus ?",
             "Ali has 6 marbles and Aïsha has 6. Who has more?",
             "", 0),
            ("Comparaison", "5 mangues contre 8 mangues. Combien de "
             "mangues de plus ?",
             "5 mangoes against 8 mangoes. How many more?", "mangues",
             8 - 5),
            ("Deux étapes", "10 perles. On enlève 6, puis 2. Combien ?",
             "10 beads. Take away 6, then 2. How many?", "perles",
             10 - 6 - 2)]
        sp["aides"] = [
            "Aide · Help : compte les deux groupes · count both groups.",
            "Aide · Help : 8 moins 5 : 7, 6, 5, 4, 3 · count down.",
            "Aide · Help : 10, puis 4, puis 2 · 10, then 4, then 2."]
        sp["defi"] = ("2 et 4 ou 3 et 3 :", "", 2 + 4)
        sp["hw"] = [("add", (1, 5)), ("add", (3, 3)), ("add", (2, 4)),
                    ("add", (4, 4)), ("add", (5, 1)), ("add", (2, 2)),
                    ("add", (1, 6)), ("add", (3, 5))]
        sp["hw_ans"] = [a + b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("7 poules contre 3 poules. Combien de plus ?",
                       "7 hens against 3 hens. How many more?",
                       "volailles", 7 - 3)
        sp["t1"] = "Trouve 2 additions qui font le même total."
        sp["selfcheck"] = [
            ("Je trouve les groupes égaux.", "I can find equal groups."),
            ("Je compare 3 + 3 et 2 + 4.",
             "I can compare 3 + 3 and 2 + 4."),
            ("Je montre deux groupes égaux au boulier.",
             "I can show two equal groups on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    else:
        sp["tag"] = "Module 6 · Comparaison"
        sp["titre"] = ("Le point — la comparaison",
                       "Check-up — comparing")
        sp["ligne_t"] = ("Compare, enlève, écris ta réponse.",
                         "Compare, take away, write your answer.")
        sp["cons_A"] = ("Review comparing: abacuses, then the number band.",
                        "Révise la comparaison : bouliers, puis bande.")
        sp["a_sor"] = [1, 10, 7]
        sp["captions"] = ["1 · un", "10 · dix", "7 · sept"]
        sp["cons_B"] = ("Two groups: write the greater number.",
                        "Deux groupes : écris le plus grand nombre.")
        sp["b_items"] = ("compare", [(2, 6), (9, 8), (4, 10)])
        sp["c_items"] = [("cmp", "cinq", 5), ("cmp", "8 ou 3 : + grand ?", 8),
                         ("cmp", "dix", 10),
                         ("cmp", "6 ou 9 : + petit ?", 6),
                         ("cmp", "7" + MOINS + "2", 5),
                         ("cmp", "5 ou 5 : + grand ?", 5)]
        sp["astuce"] = "Compte et compare."
        sp["dictee"] = [("sept", "Seven", 7), ("quatre", "Four", 4),
                        ("dix", "Ten", 10), ("deux", "Two", 2)]
        sp["eval_items"] = [("soroban", 5), ("soroban", 8),
                            ("sub", (6, 4)), ("sub", (9, 3)),
                            ("soroban", 4), ("soroban", 7),
                            ("sub", (8, 5)), ("soroban", 10)]
        sp["eval_ans"] = [v if kind in ("soroban", "dots") else v[0] - v[1]
                          for kind, v in sp["eval_items"]]
        sp["eval_consg"] = ("Read each abacus and take away. Write the "
                            "answer. 1 point each.",
                            "Lis le boulier et enlève. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Comparaison", "6 billes rouges, 2 billes vertes. Combien de "
             "rouges de plus ?",
             "6 red marbles, 2 green marbles. How many more red?",
             "billes", 6 - 2),
            ("Égalité", "Ali a 9 perles, Aïcha a 9 perles. Qui a le plus ?",
             "Ali has 9 beads, Aïsha has 9. Who has more?", "", 0),
            ("Deux étapes", "10 FCFA. On dépense 5, puis 3. Combien "
             "reste-t-il ?",
             "10 FCFA. Spend 5, then 3. How much is left?", "FCFA",
             10 - 5 - 3)]
        sp["aides"] = [
            "Aide · Help : 6 moins 2 : 5, 4 · 6 take away 2.",
            "Aide · Help : compte les deux groupes · count both groups.",
            "Aide · Help : 10, puis 5, puis 2 · 10, then 5, then 2."]
        sp["defi"] = ("Plus petit : 6 ou 10 :", "", 6)
        sp["hw"] = [("sub", (8, 3)), ("sub", (6, 6)), ("sub", (10, 7)),
                    ("sub", (4, 2)), ("sub", (9, 4)), ("sub", (5, 5)),
                    ("sub", (7, 1)), ("sub", (10, 8))]
        sp["hw_ans"] = [a - b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("9 chèvres contre 4 chèvres. Combien de plus ?",
                       "9 goats against 4 goats. How many more?",
                       "chèvres", 9 - 4)
        sp["t1"] = "Compare et écris + grand, + petit."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(12, 18)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
