#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KG — Modules M9 (S24-26 : applications), M10 (S27-29 : écoute/dictée)
et M11 (S30-35 : révision et bilan, évals notées en S33 et S35).
Réutilise le gabarit maternelle build_kg_m1m2.py : cartes mixtes
(add/sub/soroban/seq/shape), dictées calculées « a et b ».
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_kg_m1m2 as g

MOINS = " \u2212 "
HOLES = {24: (1, 5, 8), 25: (2, 6, 9), 26: (0, 4, 7),
         27: (2, 5, 9), 28: (1, 6, 8), 29: (0, 3, 9),
         30: (1, 4, 8), 31: (2, 5, 7), 32: (0, 6, 9),
         33: (2, 4, 8), 34: (1, 5, 9), 35: (0, 3, 7)}

def make_spec(S):
    assert 24 <= S <= 35
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7), band_holes=HOLES[S])
    assert len(set(sp["band_holes"])) == 3

    if S == 24:
        sp["tag"] = "Module 9 · Applications"
        sp["titre"] = ("Situations : réunion", "Word problems: put together")
        sp["ligne_t"] = ("Réunir deux tas : 4 et 5 font 9. Montre-le au "
                         "boulier.",
                         "Put two piles together: 4 and 5 make 9. Show it "
                         "on the abacus.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [4, 9, 12]
        sp["captions"] = ["4 · quatre", "9 · neuf", "12 · douze"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("add", [(3, 4), (5, 5), (2, 6)])
        sp["c_items"] = [("cmp", "3 + 4", 7), ("cmp", "5 + 5", 10),
                         ("cmp", "2 + 6", 8), ("cmp", "4 + 4", 8),
                         ("cmp", "1 + 9", 10), ("cmp", "6 + 3", 9)]
        sp["astuce"] = "Montre, puis compte tout."
        sp["dictee"] = [("neuf", "Nine", 9), ("dix", "Ten", 10),
                        ("sept", "Seven", 7), ("dix-huit", "Eighteen", 18)]
        sp["p1"] = dict(nb=2, k=4,
                        q_en="Each basket holds 4 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 4 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("4 + 4 =", 4 + 4)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "5 billes rouges et 4 billes vertes. Combien de "
             "billes ?",
             "5 red marbles and 4 green marbles. How many marbles?",
             "billes", 5 + 4),
            ("Monnaie", "Une craie coûte 4 FCFA et une gomme 5 FCFA. "
             "Combien ?",
             "A chalk costs 4 FCFA, an eraser 5 FCFA. How much?",
             "FCFA", 4 + 5),
            ("Deux étapes", "3 billes, puis 4, puis 2. Combien ?",
             "3 marbles, then 4, then 2. How many?", "billes", 3 + 4 + 2)]
        sp["aides"] = [
            "Aide · Help : montre 5, puis +4 · set 5, then add 4.",
            "Aide · Help : 4 et 5, compte tout · 4 and 5, count them all.",
            "Aide · Help : 3, puis 7, puis 9 · 3, then 7, then 9."]
        sp["defi"] = ("2 et 3 et 4 :", "", 2 + 3 + 4)
        sp["hw"] = [("add", (2, 5)), ("add", (4, 4)), ("add", (3, 6)),
                    ("add", (1, 8)), ("add", (5, 5)), ("add", (2, 7)),
                    ("add", (4, 3)), ("add", (6, 4))]
        sp["hw_ans"] = [a + b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("6 cahiers et 3 cahiers. Combien ?",
                       "6 books and 3 books. How many?", "cahiers", 6 + 3)
        sp["t1"] = "Raconte une histoire d'addition."
        sp["selfcheck"] = [
            ("Je résous une situation.", "I can solve a word problem."),
            ("Je montre la situation au boulier.",
             "I can show it on the abacus."),
            ("J'écris la réponse.", "I can write the answer."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 25:
        sp["tag"] = "Module 9 · Applications"
        sp["titre"] = ("Situations : retrait", "Word problems: take away")
        sp["ligne_t"] = ("Retirer : 9 billes, on enlève 4, il en reste 5.",
                         "Take away: 9 marbles, remove 4, 5 are left.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [6, 10, 14]
        sp["captions"] = ["6 · six", "10 · dix", "14 · quatorze"]
        sp["cons_B"] = ("Count the group, take away, write what is left.",
                        "Compte le groupe, enlève, écris ce qui reste.")
        sp["b_items"] = ("sub", [(8, 3), (10, 5), (6, 2)])
        sp["c_items"] = [("cmp", "8" + MOINS + "3", 5),
                         ("cmp", "10" + MOINS + "5", 5),
                         ("cmp", "6" + MOINS + "2", 4),
                         ("cmp", "9" + MOINS + "4", 5),
                         ("cmp", "7" + MOINS + "7", 0),
                         ("cmp", "10" + MOINS + "2", 8)]
        sp["astuce"] = "Enlève, puis compte le reste."
        sp["dictee"] = [("cinq", "Five", 5), ("huit", "Eight", 8),
                        ("vingt", "Twenty", 20), ("trois", "Three", 3)]
        sp["p1"] = dict(nb=1, k=10, loose=4,
                        q_en="One basket of 10 mangoes and 4 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 10 mangues et 4 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("10 + 4 =", 10 + 4)], unite="mangues")
        sp["problemes"] = [
            ("Retrait", "10 œufs. On en casse 4. Combien restent ?",
             "10 eggs. 4 break. How many are left?", "œufs", 10 - 4),
            ("Monnaie", "9 FCFA. On achète pour 6 FCFA. Combien "
             "reste-t-il ?",
             "9 FCFA. Buy for 6 FCFA. How much is left?", "FCFA", 9 - 6),
            ("Deux étapes", "12 perles. On enlève 4, puis 3. Combien ?",
             "12 beads. Take away 4, then 3. How many?", "perles",
             12 - 4 - 3)]
        sp["aides"] = [
            "Aide · Help : montre 10, enlève 4 · set 10, take away 4.",
            "Aide · Help : 9 moins 6 : 8, 7, 6, 5, 4, 3 · count down.",
            "Aide · Help : 12, puis 8, puis 5 · 12, then 8, then 5."]
        sp["defi"] = ("15" + MOINS + "10 :", "", 15 - 10)
        sp["hw"] = [("sub", (7, 2)), ("sub", (9, 5)), ("sub", (10, 8)),
                    ("sub", (6, 4)), ("sub", (8, 6)), ("sub", (5, 1)),
                    ("sub", (10, 7)), ("sub", (9, 3))]
        sp["hw_ans"] = [a - b for _, (a, b) in sp["hw"]]
        sp["hw_pb"] = ("8 poules. 3 s'en vont. Combien restent ?",
                       "8 hens. 3 leave. How many are left?", "volailles",
                       8 - 3)
        sp["t1"] = "Raconte une histoire de retrait."
        sp["selfcheck"] = [
            ("Je résous une situation de retrait.",
             "I can solve a take-away problem."),
            ("J'enlève au boulier.", "I can take away on the abacus."),
            ("J'écris ce qui reste.", "I can write what is left."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 26:
        sp["tag"] = "Module 9 · Applications"
        sp["titre"] = ("Le point — les applications",
                       "Check-up — word problems")
        sp["ligne_t"] = ("Montre la situation au boulier, puis écris.",
                         "Show the problem on the abacus, then write.")
        sp["cons_A"] = ("Review word problems: abacuses, then the band.",
                        "Révise les situations : bouliers, puis bande.")
        sp["a_sor"] = [5, 8, 13]
        sp["captions"] = ["5 · cinq", "8 · huit", "13 · treize"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("add", [(4, 3), (2, 5), (6, 4)])
        sp["c_items"] = [("cmp", "six", 6), ("cmp", "5 + 3", 8),
                         ("cmp", "dix", 10), ("cmp", "10" + MOINS + "4", 6),
                         ("cmp", "7 + 2", 9), ("cmp", "neuf", 9)]
        sp["astuce"] = "Une étape à la fois."
        sp["dictee"] = [("sept", "Seven", 7), ("six", "Six", 6),
                        ("dix", "Ten", 10), ("neuf", "Nine", 9)]
        sp["eval_items"] = [("add", (5, 4)), ("soroban", 6),
                            ("sub", (8, 3)), ("add", (2, 7)),
                            ("soroban", 10), ("sub", (9, 5)),
                            ("add", (4, 6)), ("dots", 5)]
        sp["eval_ans"] = [9, 6, 5, 9, 10, 4, 10, 5]
        sp["eval_consg"] = ("Count or take away. Write the answer. "
                            "1 point each.",
                            "Compte ou enlève. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "6 billes rouges et 3 billes vertes. Combien ?",
             "6 red marbles and 3 green marbles. How many?", "billes",
             6 + 3),
            ("Retrait", "10 FCFA. On dépense 6 FCFA. Combien "
             "reste-t-il ?",
             "10 FCFA. Spend 6 FCFA. How much is left?", "FCFA", 10 - 6),
            ("Deux étapes", "2 billes, puis 5, puis 3. Combien ?",
             "2 marbles, then 5, then 3. How many?", "billes",
             2 + 5 + 3)]
        sp["aides"] = [
            "Aide · Help : 6, puis 7, 8, 9 · 6, then 7, 8, 9.",
            "Aide · Help : 10 moins 6 : 9, 8, 7, 6, 5, 4 · count down.",
            "Aide · Help : 2, puis 7, puis 10 · 2, then 7, then 10."]
        sp["defi"] = ("1 et 2 et 8 :", "", 1 + 2 + 8)
        sp["hw"] = [("add", (3, 5)), ("sub", (9, 4)), ("add", (4, 6)),
                    ("sub", (10, 3)), ("add", (2, 8)), ("sub", (7, 5)),
                    ("add", (5, 5)), ("sub", (8, 2))]
        sp["hw_ans"] = [8, 5, 10, 7, 10, 2, 10, 6]
        sp["hw_pb"] = ("5 mangues et 5 mangues. Combien ?",
                       "5 mangoes and 5 mangoes. How many?", "mangues",
                       5 + 5)
        sp["t1"] = "Compte de 1 à 20 à voix haute."

    elif S == 27:
        sp["tag"] = "Module 10 · Écoute"
        sp["titre"] = ("J'entends — nombres 0 à 20",
                       "I hear it — numbers 0 to 20")
        sp["ligne_t"] = ("J'entends, je pose : le maître dit le nombre, "
                         "je le montre au boulier.",
                         "I hear it, I set it: the teacher says the number, "
                         "I show it.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [3, 10, 17]
        sp["captions"] = ["3 · trois", "10 · dix", "17 · dix-sept"]
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 2), (10, 7), (10, 10)])
        sp["c_items"] = [("cmp", "douze", 12), ("cmp", "vingt", 20),
                         ("cmp", "seize", 16), ("cmp", "onze", 11),
                         ("cmp", "dix-neuf", 19), ("cmp", "quatorze", 14)]
        sp["astuce"] = "J'entends, je pose, je vérifie."
        sp["dictee"] = [("treize", "Thirteen", 13), ("vingt", "Twenty", 20),
                        ("onze", "Eleven", 11),
                        ("dix-sept", "Seventeen", 17)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Écoute", "Le maître dit 15, puis ajoute 2. Quel nombre ?",
             "The teacher says 15, then adds 2. Which number?", "",
             15 + 2),
            ("Monnaie", "Une pomme coûte 8 FCFA et une autre 7 FCFA. "
             "Combien ?",
             "One apple costs 8 FCFA, another 7 FCFA. How much?",
             "FCFA", 8 + 7),
            ("Deux étapes", "16 perles. On enlève 5, puis 3. Combien ?",
             "16 beads. Take away 5, then 3. How many?", "perles",
             16 - 5 - 3)]
        sp["aides"] = [
            "Aide · Help : 15, puis 16, 17 · 15, then 16, 17.",
            "Aide · Help : 8 et 7, compte tout · 8 and 7, count them all.",
            "Aide · Help : 16, puis 11, puis 8 · 16, then 11, then 8."]
        sp["defi"] = ("9 et 10 :", "", 9 + 10)
        sp["hw"] = [14, 19, 12, 20, 16, 11, 18, 13]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("Le maître dit 12, puis ajoute 4. Quel nombre ?",
                       "The teacher says 12, then adds 4. Which number?",
                       "", 12 + 4)
        sp["t1"] = "J'entends : pose les nombres dictés."
        sp["selfcheck"] = [
            ("J'entends et je pose le nombre.",
             "I hear it and set the number."),
            ("Je pose les dizaines d'abord.", "I set the ten first."),
            ("Je vérifie au boulier.", "I check on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 28:
        sp["tag"] = "Module 10 · Écoute"
        sp["titre"] = ("J'entends — calculs oraux",
                       "I hear it — mental sums")
        sp["ligne_t"] = ("« Deux et trois » : je pose 2, puis +3, "
                         "j'écris 5.",
                         "Two and three: set 2, add 3, write 5.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [7, 12, 20]
        sp["captions"] = ["7 · sept", "12 · douze", "20 · vingt"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("mix", [("add", (3, 4)), ("sub", (9, 4)),
                                 ("soroban", 15)])
        sp["c_items"] = [("cmp", "deux et trois", 5),
                         ("cmp", "cinq et cinq", 10),
                         ("cmp", "dix et un", 11),
                         ("cmp", "quatre et deux", 6),
                         ("cmp", "six et trois", 9),
                         ("cmp", "sept et un", 8)]
        sp["astuce"] = "J'entends, je pose, j'écris."
        sp["dictee"] = [("deux et trois", "Two and three", 2 + 3),
                        ("cinq et quatre", "Five and four", 5 + 4),
                        ("six et un", "Six and one", 6 + 1),
                        ("dix et dix", "Ten and ten", 10 + 10)]
        sp["p1"] = dict(nb=1, k=10, loose=5,
                        q_en="One basket of 10 mangoes and 5 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 10 mangues et 5 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("10 + 5 =", 10 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Écoute", "Le maître dit « quatre et cinq ». Quel total ?",
             "The teacher says four and five. What total?", "",
             4 + 5),
            ("Monnaie", "Un crayon coûte 5 FCFA et un autre 6 FCFA. "
             "Combien ?",
             "One pencil costs 5 FCFA, another 6 FCFA. How much?",
             "FCFA", 5 + 6),
            ("Deux étapes", "10 FCFA. On dépense 4, puis 3. Combien "
             "reste-t-il ?",
             "10 FCFA. Spend 4, then 3. How much is left?", "FCFA",
             10 - 4 - 3)]
        sp["aides"] = [
            "Aide · Help : 4, puis 5, 6, 7, 8, 9 · 4, then 5 to 9.",
            "Aide · Help : 5, puis 10, puis 11 · 5, then 10, then 11.",
            "Aide · Help : 10, puis 6, puis 3 · 10, then 6, then 3."]
        sp["defi"] = ("10 et 10 :", "", 10 + 10)
        sp["hw"] = [("add", (4, 4)), ("sub", (10, 6)), ("add", (3, 3)),
                    ("sub", (8, 5)), ("add", (6, 3)), ("sub", (9, 7)),
                    ("add", (5, 4)), ("sub", (7, 2))]
        sp["hw_ans"] = [8, 4, 6, 3, 9, 2, 9, 5]
        sp["hw_pb"] = ("Le maître dit « six et trois ». Quel total ?",
                       "The teacher says six and three. What total?",
                       "", 6 + 3)
        sp["t1"] = "Joue aux dictées avec un camarade."
        sp["selfcheck"] = [
            ("J'entends un calcul et je le pose.",
             "I hear a sum and set it."),
            ("Je pose le premier nombre.", "I set the first number."),
            ("J'écris le total.", "I write the total."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 29:
        sp["tag"] = "Module 10 · Écoute"
        sp["titre"] = ("Le point — l'écoute", "Check-up — listening")
        sp["ligne_t"] = ("Écoute bien : un nombre ou un calcul, puis "
                         "écris.",
                         "Listen well: a number or a sum, then write.")
        sp["cons_A"] = ("Review listening: abacuses, then the band.",
                        "Révise l'écoute : bouliers, puis bande.")
        sp["a_sor"] = [5, 14, 20]
        sp["captions"] = ["5 · cinq", "14 · quatorze", "20 · vingt"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("mix", [("soroban", 12), ("add", (4, 4)),
                                 ("sub", (10, 6))])
        sp["c_items"] = [("cmp", "trois et cinq", 8),
                         ("cmp", "quatre et quatre", 8),
                         ("cmp", "dix et deux", 12),
                         ("cmp", "neuf et un", 10),
                         ("cmp", "cinq et deux", 7),
                         ("cmp", "six et six", 12)]
        sp["astuce"] = "J'entends, je pose, j'écris."
        sp["dictee"] = [("quatre et trois", "Four and three", 4 + 3),
                        ("cinq et cinq", "Five and five", 5 + 5),
                        ("dix et trois", "Ten and three", 10 + 3),
                        ("sept et deux", "Seven and two", 7 + 2)]
        sp["eval_items"] = [("soroban", 3), ("soroban", 9),
                            ("soroban", 15), ("soroban", 20),
                            ("add", (5, 3)), ("sub", (8, 4)),
                            ("add", (8, 6)), ("dots", 6)]
        sp["eval_ans"] = [3, 9, 15, 20, 8, 4, 14, 6]
        sp["eval_consg"] = ("Read each abacus or count. Write the answer. "
                            "1 point each.",
                            "Lis le boulier ou compte. Écris la réponse. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=3,
                        q_en="Each basket holds 3 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 3 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("3 + 3 =", 3 + 3)], unite="mangues")
        sp["problemes"] = [
            ("Écoute", "Le maître dit « dix et six ». Quel total ?",
             "The teacher says ten and six. What total?", "", 10 + 6),
            ("Monnaie", "Une gomme coûte 7 FCFA et une règle 8 FCFA. "
             "Combien ?",
             "An eraser costs 7 FCFA, a ruler 8 FCFA. How much?",
             "FCFA", 7 + 8),
            ("Deux étapes", "15 perles. On enlève 6, puis 4. Combien ?",
             "15 beads. Take away 6, then 4. How many?", "perles",
             15 - 6 - 4)]
        sp["aides"] = [
            "Aide · Help : 10, puis 11, 12, 13, 14, 15, 16 · 10 then 16.",
            "Aide · Help : 7 et 8, compte tout · 7 and 8, count them all.",
            "Aide · Help : 15, puis 9, puis 5 · 15, then 9, then 5."]
        sp["defi"] = ("10 et 6 :", "", 10 + 6)
        sp["hw"] = [("add", (3, 4)), ("sub", (9, 6)), ("add", (5, 5)),
                    ("sub", (10, 4)), ("add", (2, 6)), ("sub", (7, 3)),
                    ("add", (4, 4)), ("sub", (6, 5))]
        sp["hw_ans"] = [7, 3, 10, 6, 8, 4, 8, 1]
        sp["hw_pb"] = ("Le maître dit « sept et trois ». Quel total ?",
                       "The teacher says seven and three. What total?",
                       "", 7 + 3)
        sp["t1"] = "Pose 5 dictées de calculs."
        sp["selfcheck"] = [
            ("J'entends et je pose le calcul.",
             "I hear it and set the sum."),
            ("Je pose les nombres dictés.",
             "I can set the dictated numbers."),
            ("J'écris chaque réponse.", "I can write every answer."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 30:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — nombres 0 à 20",
                       "Review — numbers 0 to 20")
        sp["ligne_t"] = ("Tout revoir : les perles, les dizaines, les "
                         "nombres.",
                         "Review it all: beads, tens, numbers.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [8, 12, 20]
        sp["captions"] = ["8 · huit", "12 · douze", "20 · vingt"]
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 8), (10, 2), (10, 5)])
        sp["c_items"] = [("cmp", "quinze", 15), ("cmp", "vingt", 20),
                         ("cmp", "onze", 11), ("cmp", "dix-huit", 18),
                         ("cmp", "treize", 13), ("cmp", "dix", 10)]
        sp["astuce"] = "Dizaine, puis unités."
        sp["dictee"] = [("neuf", "Nine", 9), ("dix-sept", "Seventeen", 17),
                        ("vingt", "Twenty", 20), ("onze", "Eleven", 11)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Comptage", "1 dizaine de billes et 9 billes. Combien ?",
             "One ten of marbles and 9 marbles. How many?", "billes",
             10 + 9),
            ("Monnaie", "10 FCFA et 10 FCFA. Combien ?",
             "10 FCFA and 10 FCFA. How much?", "FCFA", 20),
            ("Retrait", "20 perles. On enlève 10. Combien restent ?",
             "20 beads. Take away 10. How many are left?", "perles",
             20 - 10)]
        sp["aides"] = [
            "Aide · Help : 10, puis 11, 12, 13, 14, 15, 16, 17, 18, 19.",
            "Aide · Help : 10 et 10, ça fait vingt · ten and ten is "
            "twenty.",
            "Aide · Help : montre 20, enlève 10 · set 20, take away 10."]
        sp["defi"] = ("10 et 9 :", "", 10 + 9)
        sp["hw"] = [11, 14, 17, 20, 13, 16, 19, 12]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("1 paquet de 10 bâtons et 8 bâtons. Combien ?",
                       "One pack of 10 sticks and 8 sticks. How many?",
                       "bâtons", 10 + 8)
        sp["t1"] = "Compte de 0 à 20 à voix haute."
        sp["selfcheck"] = [
            ("Je compte de 0 à 20.", "I can count from 0 to 20."),
            ("Je lis les dizaines et les unités.",
             "I can read tens and ones."),
            ("Je montre tous les nombres au boulier.",
             "I can show every number on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 31:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — + et −", "Review — + and −")
        sp["ligne_t"] = ("Ajouter ou enlever : montre toujours au boulier "
                         "d'abord.",
                         "Add or take away: always show it on the abacus "
                         "first.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [6, 10, 15]
        sp["captions"] = ["6 · six", "10 · dix", "15 · quinze"]
        sp["cons_B"] = ("Add or take away. Write the answer.",
                        "Ajoute ou enlève. Écris la réponse.")
        sp["b_items"] = ("mix", [("add", (5, 3)), ("sub", (9, 6)),
                                 ("add", (10, 10))])
        sp["c_items"] = [("cmp", "4 + 4", 8), ("cmp", "10" + MOINS + "3", 7),
                         ("cmp", "5 + 5", 10), ("cmp", "9" + MOINS + "2", 7),
                         ("cmp", "6 + 4", 10), ("cmp", "8" + MOINS + "8", 0)]
        sp["astuce"] = "+ ou − ? Regarde bien."
        sp["dictee"] = [("cinq et trois", "Five and three", 5 + 3),
                        ("neuf", "Nine", 9),
                        ("six et quatre", "Six and four", 6 + 4),
                        ("dix-sept", "Seventeen", 17)]
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "7 billes rouges et 3 billes vertes. Combien ?",
             "7 red marbles and 3 green marbles. How many?", "billes",
             7 + 3),
            ("Retrait", "10 œufs. On en casse 6. Combien restent ?",
             "10 eggs. 6 break. How many are left?", "œufs", 10 - 6),
            ("Deux étapes", "20 FCFA. On dépense 8, puis 5. Combien "
             "reste-t-il ?",
             "20 FCFA. Spend 8, then 5. How much is left?", "FCFA",
             20 - 8 - 5)]
        sp["aides"] = [
            "Aide · Help : 7, puis 8, 9, 10 · 7, then 8, 9, 10.",
            "Aide · Help : 10 moins 6 : 9, 8, 7, 6, 5, 4 · count down.",
            "Aide · Help : 20, puis 12, puis 7 · 20, then 12, then 7."]
        sp["defi"] = ("10 et 8 :", "", 10 + 8)
        sp["hw"] = [("add", (4, 5)), ("sub", (10, 7)), ("add", (3, 3)),
                    ("sub", (8, 3)), ("add", (6, 4)), ("sub", (9, 1)),
                    ("add", (2, 8)), ("sub", (7, 6))]
        sp["hw_ans"] = [9, 3, 6, 5, 10, 8, 10, 1]
        sp["hw_pb"] = ("9 mangues. On en mange 4. Combien restent ?",
                       "9 mangoes. Eat 4. How many are left?", "mangues",
                       9 - 4)
        sp["t1"] = "Récite 5 additions et 5 soustractions."
        sp["selfcheck"] = [
            ("Je sais ajouter et enlever.",
             "I can add and take away."),
            ("Je montre chaque opération au boulier.",
             "I can show each one on the abacus."),
            ("J'écris toutes mes réponses.", "I can write my answers."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 32:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Révision — suites et formes",
                       "Review — patterns and shapes")
        sp["ligne_t"] = ("Les suites sautent pareil ; les formes ont des "
                         "côtés.",
                         "Patterns jump the same; shapes have sides.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [2, 11, 18]
        sp["captions"] = ["2 · deux", "11 · onze", "18 · dix-huit"]
        sp["cons_B"] = ("Pattern or shape: write the answer.",
                        "Suite ou forme : écris la réponse.")
        sp["b_items"] = ("mix", [("seq", "2, 4, 6, ?"), ("shape", "carré"),
                                 ("seq", "5, 10, 15, ?")])
        sp["c_items"] = [("cmp", "triangle", 3), ("seq", "1, 2, 3, ?", 4),
                         ("cmp", "étoile", 5), ("seq", "20, 18, 16, ?", 14),
                         ("cmp", "rectangle", 4), ("seq", "3, 6, 9, ?", 12)]
        sp["astuce"] = "Saut pareil, ou côtés."
        sp["dictee"] = [("six", "Six", 6), ("seize", "Sixteen", 16),
                        ("dix", "Ten", 10), ("vingt", "Twenty", 20)]
        sp["p1"] = dict(nb=1, k=10, loose=5,
                        q_en="One basket of 10 mangoes and 5 loose mangoes. "
                             "Count them all.",
                        q_fr="Un panier de 10 mangues et 5 mangues en vrac. "
                             "Compte-les toutes.",
                        rows=[("10 + 5 =", 10 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Motif", "Rouge, bleu, rouge, bleu : 10 perles. Combien de "
             "rouges ?",
             "Red, blue, red, blue: 10 beads. How many red?", "perles", 5),
            ("Figures", "Deux carrés : combien de côtés ?",
             "Two squares: how many sides?", "côtés", 4 + 4),
            ("Deux étapes", "Suite : 2, 4, 6, 8. Puis encore +2 : quel "
             "nombre ?",
             "Pattern: 2, 4, 6, 8. Then 2 more: which number?", "",
             10)]
        sp["aides"] = [
            "Aide · Help : rouge, bleu, rouge, bleu · count the red.",
            "Aide · Help : un carré a 4 côtés : 4 et 4 · a square has 4.",
            "Aide · Help : 8, puis 10 · 8, then 10."]
        sp["defi"] = ("Carré + étoile + triangle :", "", 4 + 5 + 3)
        sp["hw"] = [("add", (2, 2)), ("sub", (8, 4)), ("add", (2, 3)),
                    ("sub", (9, 4)), ("add", (4, 1)), ("sub", (6, 1)),
                    ("add", (5, 5)), ("sub", (10, 5))]
        sp["hw_ans"] = [4, 4, 5, 5, 5, 5, 10, 5]
        sp["hw_pb"] = ("Suite : 10, 12, 14. Quel est le suivant ?",
                       "Pattern: 10, 12, 14. What comes next?", "", 16)
        sp["t1"] = "Récite tes suites et nomme tes formes."
        sp["selfcheck"] = [
            ("Je continue les suites.", "I can continue patterns."),
            ("Je compte les côtés.", "I can count the sides."),
            ("Je fais des suites au boulier.",
             "I can make patterns on the abacus."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    elif S == 33:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan 1 — Je fais le point",
                       "Check-up 1 — I check myself")
        sp["ligne_t"] = ("Bilan : nombres, calculs, suites. 1 point par "
                         "réponse.",
                         "Check-up: numbers, sums, patterns. 1 point each.")
        sp["cons_A"] = ("Big review: abacuses, then the number band.",
                        "Grande révision : bouliers, puis bande.")
        sp["a_sor"] = [4, 13, 20]
        sp["captions"] = ["4 · quatre", "13 · treize", "20 · vingt"]
        sp["cons_B"] = ("Count the two groups and write the total.",
                        "Compte les deux groupes et écris le total.")
        sp["b_items"] = ("mix", [("soroban", 16), ("add", (3, 6)),
                                 ("sub", (10, 4))])
        sp["c_items"] = [("cmp", "dix-sept", 17), ("cmp", "5 + 4", 9),
                         ("cmp", "vingt", 20),
                         ("cmp", "10" + MOINS + "6", 4),
                         ("cmp", "trois et six", 9), ("cmp", "2 + 9", 11)]
        sp["astuce"] = "Tout ce que je sais !"
        sp["dictee"] = [("huit et deux", "Eight and two", 8 + 2),
                        ("quinze", "Fifteen", 15),
                        ("dix et cinq", "Ten and five", 10 + 5),
                        ("vingt", "Twenty", 20)]
        sp["eval_items"] = [("soroban", 11), ("soroban", 7),
                            ("add", (4, 4)), ("sub", (9, 3)),
                            ("soroban", 20), ("seq", "5, 10, 15, ?"),
                            ("shape", "triangle"), ("add", (6, 6))]
        sp["eval_ans"] = [11, 7, 8, 6, 20, 20, 3, 12]
        sp["eval_consg"] = ("Everything I know: read, count, continue. "
                            "1 point each.",
                            "Tout ce que je sais : lire, compter, "
                            "continuer. 1 point par réponse.")
        sp["p1"] = dict(nb=2, k=4,
                        q_en="Each basket holds 4 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 4 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("4 + 4 =", 4 + 4)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "8 billes rouges et 5 billes vertes. Combien ?",
             "8 red marbles and 5 green marbles. How many?", "billes",
             8 + 5),
            ("Retrait", "15 perles. On enlève 6. Combien restent ?",
             "15 beads. Take away 6. How many are left?", "perles",
             15 - 6),
            ("Deux étapes", "20 FCFA. On dépense 10, puis 6. Combien "
             "reste-t-il ?",
             "20 FCFA. Spend 10, then 6. How much is left?", "FCFA",
             20 - 10 - 6)]
        sp["aides"] = [
            "Aide · Help : 8, puis 9, 10, 11, 12, 13 · 8, then 9 to 13.",
            "Aide · Help : 15 moins 6 : 14, 13, 12, 11, 10, 9 · count "
            "down.",
            "Aide · Help : 20, puis 10, puis 4 · 20, then 10, then 4."]
        sp["defi"] = ("10 et 7 :", "", 10 + 7)
        sp["hw"] = [("add", (5, 4)), ("sub", (10, 5)), ("add", (3, 9)),
                    ("sub", (8, 4)), ("add", (7, 3)), ("sub", (6, 2)),
                    ("add", (9, 9)), ("sub", (10, 8))]
        sp["hw_ans"] = [9, 5, 12, 4, 10, 4, 18, 2]
        sp["hw_pb"] = ("12 billes. On enlève 5. Combien restent ?",
                       "12 marbles. Take away 5. How many are left?",
                       "billes", 12 - 5)
        sp["t1"] = "Compte de 0 à 20, puis de 20 à 0."

    elif S == 34:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Dictée finale 0 à 20", "Final dictation 0 to 20")
        sp["ligne_t"] = ("J'entends, je pose, j'écris : de 0 à 20.",
                         "I hear it, I set it, I write it: 0 to 20.")
        sp["cons_A"] = ("Read the abacuses, then complete the number band.",
                        "Lis les bouliers, puis complète la bande.")
        sp["a_sor"] = [9, 16, 20]
        sp["captions"] = ["9 · neuf", "16 · seize", "20 · vingt"]
        sp["cons_B"] = ("Count the ten and the ones. Write the number.",
                        "Compte la dizaine et les unités. Écris le nombre.")
        sp["b_items"] = ("dec", [(10, 9), (10, 4), (10, 8)])
        sp["c_items"] = [("cmp", "zéro", 0), ("cmp", "dix-neuf", 19),
                         ("cmp", "sept", 7), ("cmp", "quatorze", 14),
                         ("cmp", "un", 1), ("cmp", "dix-huit", 18)]
        sp["astuce"] = "Une perle par chiffre."
        sp["dictee"] = [("zéro", "Zero", 0), ("vingt", "Twenty", 20),
                        ("sept", "Seven", 7), ("quatorze", "Fourteen", 14)]
        sp["p1"] = dict(nb=2, k=10,
                        q_en="Each basket holds 10 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 10 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("10 + 10 =", 10 + 10)], unite="mangues")
        sp["problemes"] = [
            ("Écoute", "Le maître dit 18. Tu ajoutes 2. Quel nombre ?",
             "The teacher says 18. You add 2. Which number?", "",
             18 + 2),
            ("Monnaie", "10 FCFA et 9 FCFA. Combien ?",
             "10 FCFA and 9 FCFA. How much?", "FCFA", 10 + 9),
            ("Deux étapes", "20 perles. On enlève 10, puis 5. Combien ?",
             "20 beads. Take away 10, then 5. How many?", "perles",
             20 - 10 - 5)]
        sp["aides"] = [
            "Aide · Help : 18, puis 19, 20 · 18, then 19, 20.",
            "Aide · Help : 10 et 9 de plus · 10 and 9 more.",
            "Aide · Help : 20, puis 10, puis 5 · 20, then 10, then 5."]
        sp["defi"] = ("18 et 2 :", "", 18 + 2)
        sp["hw"] = [15, 8, 19, 2, 20, 11, 17, 1]
        sp["hw_ans"] = list(sp["hw"])
        sp["hw_pb"] = ("Le maître dit 14. Tu ajoutes 6. Quel nombre ?",
                       "The teacher says 14. You add 6. Which number?",
                       "", 14 + 6)
        sp["t1"] = "Dictée finale : 10 nombres de 0 à 20."
        sp["selfcheck"] = [
            ("J'écris les nombres dictés.", "I can write dictated "
             "numbers."),
            ("Je pose chaque nombre au boulier.",
             "I can set each number."),
            ("Je vais de 0 à 20 sans me tromper.",
             "I can go 0 to 20 without mistakes."),
            ("Je vois les perles dans ma tête.",
             "I can see the beads in my head.")]

    else:
        sp["tag"] = "Module 11 · Révision et bilan"
        sp["titre"] = ("Bilan final — Je fais le point",
                       "Final check-up — I check myself")
        sp["ligne_t"] = ("Le grand bilan de l'année : tout ce que je sais "
                         "faire !",
                         "The big check-up of the year: everything I can "
                         "do!")
        sp["cons_A"] = ("Final review: abacuses, then the number band.",
                        "Révision finale : bouliers, puis bande.")
        sp["a_sor"] = [10, 15, 20]
        sp["captions"] = ["10 · dix", "15 · quinze", "20 · vingt"]
        sp["cons_B"] = ("Add or take away. Write the answer.",
                        "Ajoute ou enlève. Écris la réponse.")
        sp["b_items"] = ("mix", [("add", (6, 4)), ("sub", (10, 7)),
                                 ("soroban", 18)])
        sp["c_items"] = [("cmp", "dix et dix", 20),
                         ("cmp", "9" + MOINS + "5", 4),
                         ("cmp", "5 + 4", 9),
                         ("cmp", "vingt", 20),
                         ("cmp", "six et six", 12),
                         ("cmp", "7" + MOINS + "2", 5)]
        sp["astuce"] = "Je suis prêt !"
        sp["dictee"] = [("dix et six", "Ten and six", 10 + 6),
                        ("neuf et un", "Nine and one", 9 + 1),
                        ("cinq et huit", "Five and eight", 5 + 8),
                        ("vingt", "Twenty", 20)]
        sp["eval_items"] = [("soroban", 5), ("soroban", 12),
                            ("add", (5, 5)), ("sub", (9, 4)),
                            ("soroban", 20), ("seq", "2, 4, 6, ?"),
                            ("shape", "étoile"), ("add", (8, 6))]
        sp["eval_ans"] = [5, 12, 10, 5, 20, 8, 5, 14]
        sp["eval_consg"] = ("Everything of the year: read, count, take "
                            "away. 1 point each.",
                            "Tout de l'année : lire, compter, enlever. "
                            "1 point par réponse.")
        sp["p1"] = dict(nb=2, k=5,
                        q_en="Each basket holds 5 mangoes. Count all the "
                             "mangoes.",
                        q_fr="Chaque panier contient 5 mangues. Compte "
                             "toutes les mangues.",
                        rows=[("5 + 5 =", 5 + 5)], unite="mangues")
        sp["problemes"] = [
            ("Réunion", "9 billes rouges et 9 billes vertes. Combien ?",
             "9 red marbles and 9 green marbles. How many?", "billes",
             9 + 9),
            ("Retrait", "20 perles. On enlève 12. Combien restent ?",
             "20 beads. Take away 12. How many are left?", "perles",
             20 - 12),
            ("Deux étapes", "20 FCFA. On dépense 12, puis 5. Combien "
             "reste-t-il ?",
             "20 FCFA. Spend 12, then 5. How much is left?", "FCFA",
             20 - 12 - 5)]
        sp["aides"] = [
            "Aide · Help : 9, puis 10, 11, 12, 13, 14, 15, 16, 17, 18.",
            "Aide · Help : 20 moins 12 : 19, 18, ... 8 · count down.",
            "Aide · Help : 20, puis 8, puis 3 · 20, then 8, then 3."]
        sp["defi"] = ("10 et 10 :", "", 10 + 10)
        sp["hw"] = [("add", (7, 7)), ("sub", (10, 9)), ("add", (8, 8)),
                    ("sub", (9, 6)), ("add", (9, 9)), ("sub", (7, 4)),
                    ("add", (9, 2)), ("sub", (8, 5))]
        sp["hw_ans"] = [14, 1, 16, 3, 18, 3, 11, 3]
        sp["hw_pb"] = ("15 perles. On enlève 8. Combien restent ?",
                       "15 beads. Take away 8. How many are left?",
                       "perles", 15 - 8)
        sp["t1"] = "Raconte tout ce que tu sais faire au boulier."

    return g.verifier(sp)

SEANCES = {S: make_spec(S) for S in range(24, 36)}

def main():
    for S in sorted(SEANCES):
        g.generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
