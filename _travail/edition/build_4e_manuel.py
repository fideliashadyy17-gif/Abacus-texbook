#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 8 tiges, déroulé minuté 45 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 6 builders de séances 4e
(page_gauche/page_droite avec corrige=True), en miroir du livre.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_4e_m1m2 as m12
import build_4e_m3m4 as m34
import build_4e_m5m6 as m45
import build_4e_m7m8 as m67
import build_4e_m9m10 as m89
import build_4e_m11 as m1011
from build_4e_m1m2 import fmt, W, H
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "4e")
NIV = 10
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m12.SEANCES, m34.SEANCES, m45.SEANCES,
            m67.SEANCES, m89.SEANCES,
            m1011.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

PAGE_FN = {}
for mod in (m12, m34, m45, m67, m89, m1011):
    for S, sp in mod.SEANCES.items():
        PAGE_FN[S] = (mod.page_gauche, mod.page_droite)

# ---------------------------------------------------------------- pédagogie par module
# moves : 3 lignes « Perles : … » affichées à côté du soroban du geste
# phases : (minute, min, descriptif, geste de perles) — A..F fixes
# erreurs : (fr, en, remède)
PED = {
    "M1": dict(
        matos=["Bouliers 8 tiges", "Cartes nombres", "Tableau",
               "Ardoises"],
        moves=[("Perles : 2,5 × 3 — pose 25 × 3 = 75, puis la "
                "virgule.",
                "2.5 × 3 — set 25 × 3 = 75, then the comma."),
               ("Perles : 875 ÷ 25 — la table de 25 pilote.",
                "875 ÷ 25 — the 25 table drives."),
               ("Perles : 0,35 + 0,65 = 1 — amis des centièmes.",
                "0.35 + 0.65 = 1 — hundredths friends.")],
        phases=[("8 min", 8, "Révision : × et ÷ posés au boulier · "
                 "Review: × and ÷",
                 "Perles : 3467 × 2 en DIRECT ; 875 ÷ 25 avec la "
                 "table."),
                ("12 min", 12, "Décimaux : ×, ÷ et virgule · Decimals: "
                 "×, ÷, comma",
                 "Perles : 2,5 × 3 = 7,5 — 75 puis la virgule."),
                ("6 min", 6, "Millièmes : 0,125 · Thousandths: 0,125",
                 "Perles : 0,125 = 125 millièmes — 1 d, 2 c, 5 m."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes révisions · Review problems",
                 "Perles : 0,35 + 0,65 — montre 35 + 65 = 100."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : amis des centièmes 0,5 + 0,5 = 1.")],
        erreurs=[("Virgule oubliée dans 2,5 × 3.",
                  "Missing comma in 2.5 × 3.",
                  "Pose 25 × 3 = 75, puis compte le cran : 7,5."),
                 ("875 ÷ 25 : mauvaise table.",
                  "Wrong table for 875 ÷ 25.",
                  "Réciter la table de 25 avant de poser."),
                 ("0,125 lu « cent vingt-cinq ».",
                  "0,125 read as one hundred twenty-five.",
                  "Dire « 125 millièmes » : 1 dixième, 2 "
                  "centièmes, 5 millièmes.")]),
    "M2": dict(
        matos=["Bouliers 8 tiges", "Étiquettes d c m", "Tableau",
               "Cartes nombres"],
        moves=[("Perles : 0,125 = 1 dixième, 2 centièmes, 5 "
                "millièmes.",
                "0.125 = 1 tenth, 2 hundredths, 5 thousandths."),
               ("Perles : 0,875 + 0,125 = 1 — amis des millièmes.",
                "0.875 + 0.125 = 1 — thousandths friends."),
               ("Perles : la virgule sépare l'unité des dixièmes.",
                "The comma separates ones from tenths.")],
        phases=[("8 min", 8, "La place des millièmes · The "
                 "thousandths place",
                 "Perles : poser 0,125 tige par tige — d, c, m."),
                ("12 min", 12, "Additionner et soustraire les "
                 "millièmes · + and −",
                 "Perles : 0,875 + 0,125 — 875 + 125 = 1000 millièmes."),
                ("6 min", 6, "Lire et écrire les millièmes · Read and "
                 "write",
                 "Perles : 2,045 — 2 unités, 4 centièmes, 5 "
                 "millièmes."),
                ("9 min", 9, "Dictée décimaux · Decimal dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes millièmes · Thousandth "
                 "problems",
                 "Perles : 0,125 L par verre — 8 verres = 1 L."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : amis des millièmes — tout fait 1000.")],
        erreurs=[("0,125 écrit 0,0125.",
                  "0,125 written as 0,0125.",
                  "Une tige = un rang : pointer d, c, m avant "
                  "d'écrire."),
                 ("Lire 2,045 « deux virgule quarante-cinq ».",
                  "Reading 2,045 as 2,45.",
                  "Le zéro est une tige vide : on le dit."),
                 ("Amis : répondre 0,875 pour 0,125.",
                  "Answering 0,875 for 0,125.",
                  "Dessine : 125 millièmes pleines, 875 vides.")]),
    "M3": dict(
        matos=["Bouliers 8 tiges", "Cartes tables de ×", "Tableau",
               "Ardoises"],
        moves=[("Perles : 2,5 × 3 = 7,5 — 25 × 3 = 75, la virgule "
                "saute 1 cran.",
                "2.5 × 3 = 7.5 — 25 × 3 = 75, one comma step."),
               ("Perles : 7,5 ÷ 3 = 2,5 — 75 ÷ 3 = 25 puis la "
                "virgule.",
                "7.5 ÷ 3 = 2.5 — 75 ÷ 3 = 25 then the comma."),
               ("Perles : vérifier par × : 2,5 × 3 = 7,5.",
                "Check by ×: 2.5 × 3 = 7.5.")],
        phases=[("8 min", 8, "× décimaux en produits partiels · "
                 "Decimal ×",
                 "Perles : 2,5 × 3 — pose 75, compte les crans de "
                 "virgule."),
                ("12 min", 12, "÷ décimaux tige par tige · Decimal ÷",
                 "Perles : 7,5 ÷ 3 — 75 ÷ 3 = 25, la virgule revient."),
                ("6 min", 6, "Vérification par × · Check by ×",
                 "Perles : la × démasque la ÷ — 2,5 × 3 = 7,5."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes ×/÷ décimaux · Decimal "
                 "problems",
                 "Perles : 0,25 × 12 — 25 × 12 = 300, la virgule."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : compter les crans de virgule à voix "
                 "haute.")],
        erreurs=[("Virgule mal comptée : 2,5 × 3 = 75.",
                  "Miscounted comma: 2.5 × 3 = 75.",
                  "Un facteur décimal = 1 cran : 75 devient 7,5."),
                 ("Oublier le zéro du quotient.",
                  "Forgetting a zero in the quotient.",
                  "Une tige vide = un zéro : pointer avant de "
                  "continuer."),
                 ("Poser la virgule avant de calculer.",
                  "Setting the comma before computing.",
                  "D'abord les entiers, la virgule à la fin.")]),
    "M4": dict(
        matos=["Bouliers 8 tiges", "Cartes priorités", "Tableau",
               "Ardoises"],
        moves=[("Perles : × et ÷ d'abord, puis + et −.",
                "× and ÷ first, then + and −."),
               ("Perles : (15 000 ÷ 3) × 5 — la parenthèse d'abord.",
                "(15 000 ÷ 3) × 5 — parentheses first."),
               ("Perles : chaque étape se vérifie au boulier.",
                "Every step is checked on the abacus.")],
        phases=[("8 min", 8, "Les 4 opérations et les priorités · "
                 "Four ops, priorities",
                 "Perles : 346 × 27 + 35 — la × d'abord."),
                ("12 min", 12, "Calculs mixtes au boulier · Mixed on "
                 "the abacus",
                 "Perles : garder le résultat sur les tiges entre "
                 "deux étapes."),
                ("6 min", 6, "Multi-étapes · Multi-step",
                 "Perles : (15 000 ÷ 3) × 5 — noter chaque étape."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes en étapes · Step problems",
                 "Perles : 45 × 24 − 300 — × puis −."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : nommer l'étape avant de calculer.")],
        erreurs=[("Additionner avant de multiplier.",
                  "Adding before multiplying.",
                  "Rappel : × et ÷ d'abord — souligner la 1re "
                  "étape."),
                 ("Effacer les tiges entre deux étapes.",
                  "Clearing rods between steps.",
                  "Le résultat reste au boulier : ne rien "
                  "démaquer."),
                 ("Réponse sans unité.",
                  "Answer without a unit.",
                  "L'unité fait partie de la réponse.")]),
    "M5": dict(
        matos=["Bouliers 8 tiges", "Cartes bonds de 10", "Tableau",
               "Ardoises"],
        moves=[("Perles : × 10 = un cran à gauche — un zéro.",
                "× 10 = one rod left — one zero."),
               ("Perles : 0,45 × 100 — la virgule saute 2 crans.",
                "0.45 × 100 — the comma jumps 2 steps."),
               ("Perles : 60M + 340 = 60 000 340 — 8 tiges.",
                "60M + 340 = 60 000 340 — 8 rods.")],
        phases=[("8 min", 8, "×10, ×100, ×1000 · Bonds of 10",
                 "Perles : 346 × 100 — chaque cran ajoute un zéro."),
                ("12 min", 12, "÷ par 10, 100 et virgule décalée · "
                 "Comma shifts",
                 "Perles : 0,45 × 100 = 45 ; 45 ÷ 100 = 0,45."),
                ("6 min", 6, "Grands nombres 8 tiges · 8-rod large "
                 "numbers",
                 "Perles : 60M + 340 — 6 sur la tige des dizaines de "
                 "millions."),
                ("9 min", 9, "Dictée grands nombres · Large-number "
                 "dictation",
                 "Perles : lire 2 fois, poser, écrire, vérifier tige "
                 "par tige."),
                ("7 min", 7, "Problèmes ×/÷ 10 · Powers problems",
                 "Perles : 25 × 1000 — des zéros, pas de calcul."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : compter les crans sur les doigts.")],
        erreurs=[("× 100 : un seul zéro ajouté.",
                  "× 100 with only one zero.",
                  "Compter les crans : 100 = 2 crans = 2 zéros."),
                 ("0,45 × 100 = 0,45.",
                  "0.45 × 100 = 0.45.",
                  "La virgule SAUTE : elle sort du nombre."),
                 ("Confondre 9 DM et 90 M.",
                  "Confusing 9 ten-millions and 90 millions.",
                  "Étiquettes Dm C D U sous les tiges.")]),
    "M6": dict(
        matos=["Bouliers 8 tiges", "Barres de fractions", "Tableau",
               "Ardoises"],
        moves=[("Perles : 3/4 = 0,75 — la barre en 4 parts, 3 "
                "pleines.",
                "3/4 = 0.75 — the bar in 4 parts, 3 filled."),
               ("Perles : 3/8 + 2/8 = 5/8 — même dénominateur.",
                "3/8 + 2/8 = 5/8 — same denominator."),
               ("Perles : 1/4 de 12 = 12 ÷ 4 = 3.",
                "1/4 of 12 = 12 ÷ 4 = 3.")],
        phases=[("8 min", 8, "Fractions = partages équitables · "
                 "Fair shares",
                 "Perles : 3/4 — partager en 4, prendre 3."),
                ("12 min", 12, "Équivalences fractions-décimaux · "
                 "Equivalents",
                 "Perles : 1/2 = 0,5 · 3/4 = 0,75 · 1/4 = 0,25."),
                ("6 min", 6, "Fractions d'un nombre · Fraction of a "
                 "number",
                 "Perles : 3/4 de 12 — ÷ 4 puis × 3."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes de partages · Sharing "
                 "problems",
                 "Perles : 3/8 + 2/8 — compter les huitièmes."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : le dénominateur ne change jamais.")],
        erreurs=[("3/8 + 2/8 = 5/16.",
                  "3/8 + 2/8 = 5/16.",
                  "Le dénominateur est le nom de la part : il ne "
                  "bouge pas."),
                 ("1/4 de 12 = 3, puis oublier × 3 pour 3/4.",
                  "Taking 1/4 but not × 3 for 3/4.",
                  "÷ le dénominateur, × le numérateur."),
                 ("3/4 écrit 0,34.",
                  "3/4 written 0,34.",
                  "La barre en 4 parts : 3 pleines = 75 "
                  "centièmes.")]),
    "M7": dict(
        matos=["Bouliers 8 tiges", "Cartes lettres n a b", "Tableau",
               "Ardoises"],
        moves=[("Perles : a = 5 — remplace, puis calcule 2 × a.",
                "a = 5 — substitute, then compute 2 × a."),
               ("Perles : n × 5 = 45 — n = 45 ÷ 5 = 9.",
                "n × 5 = 45 — n = 45 ÷ 5 = 9."),
               ("Perles : vérifie en remplaçant n.",
                "Check by substituting n.")],
        phases=[("8 min", 8, "Une lettre cache un nombre · A letter "
                 "hides a number",
                 "Perles : poser a = 5 sur les tiges, calculer 2 × a."),
                ("12 min", 12, "Expressions au boulier · Expressions",
                 "Perles : a × b avec a = 7, b = 2 — remplacer "
                 "d'abord."),
                ("6 min", 6, "Équations : opération contraire · "
                 "Inverse operation",
                 "Perles : n × 5 = 45 — ÷ 5 pour trouver n."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes « nombre caché » · Hidden-"
                 "number problems",
                 "Perles : 6 × ? = 3 000 — 3 000 ÷ 6 = 500."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : vérifier en remplaçant n.")],
        erreurs=[("Confondre n × 5 et 5n + 5.",
                  "Confusing n × 5 and 5n + 5.",
                  "Souligner l'opération qui relie n."),
                 ("n + 25 = 50 : répondre 75.",
                  "n + 25 = 50 answered 75.",
                  "L'opération contraire : 50 − 25 = 25."),
                 ("Ne pas vérifier en remplaçant.",
                  "Not checking by substitution.",
                  "Remplacer n : 9 × 5 = 45 — toujours.")]),
    "M8": dict(
        matos=["Bouliers 8 tiges", "Cartes nombres", "Tableau",
               "Ardoises"],
        moves=[("Perles : j'entends, je pose, j'écris.",
                "I hear, I set, I write."),
               ("Perles : 45 000 + 55 000 — deux étapes.",
                "45 000 + 55 000 — two steps."),
               ("Perles : 1 − 0,25 — amis des centièmes.",
                "1 − 0,25 — hundredths friends.")],
        phases=[("8 min", 8, "Écoute : décimaux et grands nombres · "
                 "Listen: decimals, large",
                 "Perles : 340 000 et 0,45 — poser ce qu'on "
                 "entend."),
                ("12 min", 12, "Calculs oral ×/÷ · Oral × and ÷",
                 "Perles : 45 × 24 = 1 080 — produits partiels à "
                 "l'oreille."),
                ("6 min", 6, "Anzan : les yeux fermés · Anzan: eyes "
                 "closed",
                 "Perles : cacher le boulier — refais dans la tête."),
                ("9 min", 9, "Dictée complète · Full dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes écoutés · Spoken problems",
                 "Perles : 340 000 puis + 25 000 — étapes "
                 "écoutées."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : refaire chaque item les yeux fermés.")],
        erreurs=[("Poser avant la fin de l'énoncé.",
                  "Setting before the item ends.",
                  "Attendre le mot « total » ou « reste »."),
                 ("Écrire sans montrer au boulier.",
                  "Writing without showing the abacus.",
                  "Boulier d'abord, stylo ensuite."),
                 ("Sauter la re-vérification dans la tête.",
                  "Skipping the mental re-check.",
                  "Yeux fermés : refais l'image du boulier.")]),
    "M9": dict(
        matos=["Bouliers 8 tiges", "Cartes étapes", "Tableau",
               "Ardoises"],
        moves=[("Perles : 0,25 × 12 — 25 × 12 = 300, la virgule.",
                "0.25 × 12 — 25 × 12 = 300, then the comma."),
               ("Perles : chaque étape se pose, rien de tête.",
                "Every step is set, nothing in the head."),
               ("Perles : l'unité dans la réponse.",
                "The unit belongs in the answer.")],
        phases=[("8 min", 8, "Étapes décimales · Decimal steps",
                 "Perles : 0,25 × 12 + 0,5 — deux étapes au "
                 "boulier."),
                ("12 min", 12, "Deux-trois étapes · Two-three steps",
                 "Perles : 96 000 ÷ 8, − 800, ÷ 4 — noter chaque "
                 "étape."),
                ("6 min", 6, "Règle de trois · Rule of three",
                 "Perles : 15 000 ÷ 3 × 5 — le prix d'un d'abord."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes complexes · Complex "
                 "problems",
                 "Perles : lire deux fois, noter les étapes."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : vérifier la réponse à la question.")],
        erreurs=[("Répondre à une autre question.",
                  "Answering a different question.",
                  "Relire la question avant d'écrire."),
                 ("Sauter une étape.",
                  "Skipping a step.",
                  "Numéroter les étapes 1, 2, 3 au brouillon."),
                 ("Oublier l'unité.",
                  "Forgetting the unit.",
                  "L : L, FCFA : FCFA — l'unité à la fin.")]),
    "M10": dict(
        matos=["Bouliers 8 tiges", "Billets factices FCFA",
               "Tableau", "Ardoises"],
        moves=[("Perles : 13 000 = 2 × 5 000 + 3 × 1 000 — "
                "billets.",
                "13 000 = 2 × 5 000 + 3 × 1 000 — notes."),
               ("Perles : le rendu = payé − achats.",
                "Change = paid − spent."),
               ("Perles : 50 % = ÷ 2 · 25 % = ÷ 4 · 10 % = ÷ 10.",
                "50% = ÷ 2 · 25% = ÷ 4 · 10% = ÷ 10.")],
        phases=[("8 min", 8, "Achats et billets FCFA · Purchases, "
                 "FCFA notes",
                 "Perles : 2 × 5 000 + 3 × 1 000 — tige par "
                 "tige."),
                ("12 min", 12, "Rendu de monnaie · Making change",
                 "Perles : 10 000 − 4 × 2 500 — soustraction au "
                 "boulier."),
                ("6 min", 6, "Pourcentages 50/25/10 · Percentages "
                 "50/25/10",
                 "Perles : 50 % de 8 000 — ÷ 2."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Données et ventes · Data and sales",
                 "Perles : 2 000 + 3 000 + 1 000 — total au "
                 "boulier."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : répondre en FCFA.")],
        erreurs=[("Écrire 2 500 FCFA « virgule ».",
                  "Writing 2 500 FCFA with a comma.",
                  "Le FCFA n'a pas de centimes : entier, espaces "
                  "uniquement."),
                 ("Rendu = achats − payé.",
                  "Change = spent − paid.",
                  "Le rendu est toujours positif : payé − "
                  "achats."),
                 ("25 % = ÷ 2.",
                  "25% as ÷ 2.",
                  "50 % la moitié, 25 % un quart — réciter.")]),
    "M11": dict(
        matos=["Bouliers 8 tiges", "Fiches bilan", "Tableau",
               "Ardoises"],
        moves=[("Perles : produits partiels et warizan.",
                "Partial products and warizan."),
               ("Perles : n = l'opération contraire.",
                "n = the inverse operation."),
               ("Perles : tout l'année tient sur 8 tiges.",
                "The whole year fits on 8 rods.")],
        phases=[("8 min", 8, "Révision ×/÷ décimaux · Review: decimal "
                 "×/÷",
                 "Perles : 2,5 × 3 = 7,5 — la virgule au bon "
                 "cran."),
                ("12 min", 12, "Révision mixtes et algèbre · Review: "
                 "mixed, algebra",
                 "Perles : 45 × 24 − 300 ; n × 5 = 45 donc n = 9."),
                ("6 min", 6, "Révision monnaie et données · Review: "
                 "money, data",
                 "Perles : 13 000 ; 50 % de 8 000 — ÷ 2."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes de l'année · Year problems",
                 "Perles : règles de trois, étapes, unités."),
                ("3 min", 3, "Bilan noté /8 · Scored check-up",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Mélanger les techniques.",
                  "Mixing up the techniques.",
                  "Nommer la technique avant de calculer."),
                 ("Virgule oubliée.",
                  "Missing comma.",
                  "Compter les crans de virgule à voix haute."),
                 ("Bilan : répondre sans montrer le boulier.",
                  "Answering without showing the abacus.",
                  "Chaque réponse se montre au boulier.")]),
}

OBJ = {
    1: ("Revise ÷ and × of whole numbers and decimals: friends of "
        "hundredths.",
        "Réviser ÷ et × des entiers et décimaux : amis des "
        "centièmes.",
        "DIRECT · warizan · amis des centièmes"),
    2: ("First self-check: ÷, × and decimal complements — /8.",
        "Premier « Je fais le point » : ÷, × et compléments "
        "décimaux — noté /8.", "révisions + éval /8"),
    3: ("Discover thousandths: 0,125 = 1 tenth, 2 hundredths, "
        "5 thousandths.",
        "Découvrir les millièmes : 0,125 = 1 dixième, 2 "
        "centièmes, 5 millièmes.", "millièmes · lecture"),
    4: ("Add and subtract thousandths: 0,875 + 0,125 = 1.",
        "Additionner et soustraire les millièmes : 0,875 + 0,125 "
        "= 1.", "amis des millièmes"),
    5: ("Self-check: thousandths read, set, computed — /8.",
        "Bilan : les millièmes lus, posés, calculés — noté /8.",
        "millièmes + éval /8"),
    6: ("Multiply decimals: 2,5 × 3 = 7,5 — partial products, then "
        "the comma.",
        "Multiplier les décimaux : 2,5 × 3 = 7,5 — produits "
        "partiels, puis la virgule.", "produits partiels + virgule"),
    7: ("Divide decimals: 7,5 ÷ 3 = 2,5 — 75 ÷ 3 = 25, then the "
        "comma.",
        "Diviser les décimaux : 7,5 ÷ 3 = 2,5 — 75 ÷ 3 = 25, puis "
        "la virgule.", "warizan + virgule"),
    8: ("Self-check: decimal × and ÷ — /8.",
        "Bilan : × et ÷ décimaux — noté /8.",
        "virgule + vérification ×"),
    9: ("Mixed operations with priorities: 346 × 27 + 35 = 9 377.",
        "Opérations mixtes avec priorités : 346 × 27 + 35 = "
        "9 377.", "priorités × ÷ puis + −"),
    10: ("Multi-step: (15 000 ÷ 3) × 5 = 25 000 — one step at a "
         "time.",
         "Multi-étapes : (15 000 ÷ 3) × 5 = 25 000 — une étape à la "
         "fois.", "parenthèses d'abord"),
    11: ("Self-check: mixed operations and steps — /8.",
         "Bilan : opérations mixtes et étapes — noté /8.",
         "mixtes + éval /8"),
    12: ("Multiply by 10, 100, 1000: each step is one rod (one "
         "zero).",
         "Multiplier par 10, 100, 1000 : chaque cran = une tige (un "
         "zéro).", "bonds de 10"),
    13: ("Large numbers to 99 999 999: 60M + 340 = 60 000 340.",
         "Grands nombres jusqu'à 99 999 999 : 60M + 340 = "
         "60 000 340.", "8 tiges · ordres"),
    14: ("Self-check: powers of 10 and large numbers — /8.",
         "Bilan : puissances de 10 et grands nombres — noté /8.",
         "bonds + 8 tiges"),
    15: ("Fractions to decimals: 3/4 = 0,75 — the bar in 4 parts.",
         "Fractions en décimaux : 3/4 = 0,75 — la barre en 4 "
         "parts.", "barres de fractions"),
    16: ("Add fractions, same denominator: 3/8 + 2/8 = 5/8.",
         "Ajouter des fractions de même dénominateur : 3/8 + 2/8 = "
         "5/8.", "même dénominateur"),
    17: ("Self-check: fractions, equivalents and shares — /8.",
         "Bilan : fractions, équivalences et partages — noté /8.",
         "fractions + éval /8"),
    18: ("A letter hides a number: a = 5, so 2 × a = 10.",
         "Une lettre cache un nombre : a = 5, donc 2 × a = 10.",
         "substitution"),
    19: ("Equations: n × 5 = 45, so n = 45 ÷ 5 = 9.",
         "Équations : n × 5 = 45, donc n = 45 ÷ 5 = 9.",
         "opération contraire"),
    20: ("Self-check: hidden numbers and equations — /8.",
         "Bilan : nombres cachés et équations — noté /8.",
         "équations + éval /8"),
    21: ("Listen and set decimals and large numbers: 340 000, "
         "0,45.",
         "Écouter et poser décimaux et grands nombres : 340 000, "
         "0,45.", "j'entends · je pose"),
    22: ("Listen and compute ×/÷ orally: 45 × 24 = 1 080.",
         "Écouter et calculer ×/÷ à l'oral : 45 × 24 = 1 080.",
         "oral + anzan"),
    23: ("Self-check: listening, everything together — /8.",
         "Bilan : l'écoute, tout ensemble — noté /8.",
         "anzan + éval /8"),
    24: ("Complex decimal problems: 0,25 × 12 + 0,5 = 3,5.",
         "Problèmes décimaux complexes : 0,25 × 12 + 0,5 = 3,5.",
         "étapes décimales"),
    25: ("Mixed 2–3 step problems: 45 × 24 − 300 = 780.",
         "Problèmes mixtes 2–3 étapes : 45 × 24 − 300 = 780.",
         "deux-trois étapes"),
    26: ("Self-check: complex problems — /8.",
         "Bilan : les problèmes complexes — noté /8.",
         "étapes + éval /8"),
    27: ("FCFA money and purchases: 2 × 5 000 + 3 × 1 000 = 13 000.",
         "Monnaie FCFA et achats : 2 × 5 000 + 3 × 1 000 = 13 000.",
         "billets · rendu"),
    28: ("Data and percentages intro: 50 % of 8 000 = 4 000.",
         "Données et pourcentages : 50 % de 8 000 = 4 000.",
         "50 = ÷ 2 · 25 = ÷ 4"),
    29: ("Self-check: money and data — /8.",
         "Bilan : monnaie et données — noté /8.",
         "monnaie + éval /8"),
    30: ("Review decimal ×/÷: comma steps.",
         "Réviser ×/÷ décimaux : les crans de virgule.",
         "virgule + warizan"),
    31: ("Review mixed operations: priorities on the abacus.",
         "Réviser les opérations mixtes : priorités au boulier.",
         "priorités"),
    32: ("Review algebra and data: n hidden, 50 % halves.",
         "Réviser algèbre et données : n caché, 50 % la moitié.",
         "équations + %"),
    33: ("Check-up 1: decimals, steps, equations — /8.",
         "Le bilan 1 : décimaux, étapes, équations — noté /8.",
         "tout mélangé"),
    34: ("Final dictation: hear, set, write — rod by rod.",
         "Dictée finale : entendre, poser, écrire — tige par tige.",
         "j'entends · je pose"),
    35: ("Final review: the whole year on the abacus — /8.",
         "Bilan final : l'année entière au boulier — noté /8.",
         "tout l'année"),
}

MODULE_OF = {}
for mid, sl in [("M1", (1, 2)), ("M2", (3, 4, 5)), ("M3", (6, 7, 8)),
                ("M4", (9, 10, 11)), ("M5", (12, 13, 14)),
                ("M6", (15, 16, 17)), ("M7", (18, 19, 20)),
                ("M8", (21, 22, 23)), ("M9", (24, 25, 26)),
                ("M10", (27, 28, 29)),
                ("M11", (30, 31, 32, 33, 34, 35))]:
    for S in sl:
        MODULE_OF[S] = mid
assert len(MODULE_OF) == 35

# ---------------------------------------------------------------- geste : nombre + légende
GESTE_OVR = {
    1: (3467000, "3 467 000 : révision × et ÷"),
    2: (100, "0,35 + 0,65 = 1 : le point"),
    3: (125, "0,125 = 125 millièmes"),
    4: (875, "0,875 + 0,125 = 1 : 875 + 125"),
    5: (125, "0,125 : le point millièmes"),
    6: (75, "2,5 × 3 = 7,5 : pose 25 × 3 = 75"),
    7: (25, "7,5 ÷ 3 = 2,5 : 75 ÷ 3 = 25"),
    8: (75, "2,5 × 3 = 7,5 : le point"),
    9: (9377, "346 × 27 + 35 = 9 377"),
    10: (25000, "15 000 ÷ 3 × 5 = 25 000"),
    11: (9377, "346 × 27 + 35 : le point"),
    12: (34600, "346 × 100 = 34 600"),
    13: (60000340, "60M + 340 = 60 000 340"),
    14: (34670370, "34 670 370 : le point"),
    15: (75, "3/4 = 0,75 : la barre en 4 parts"),
    16: (5, "3/8 + 2/8 = 5/8"),
    17: (9, "3/4 de 12 = 9 : le point"),
    18: (10, "a = 5 : 2 × a = 10"),
    19: (9, "n × 5 = 45 : n = 9"),
    20: (9, "n × 5 = 45 : le point algèbre"),
    21: (340000, "340 000 : j'entends, je pose"),
    22: (1080, "45 × 24 = 1 080 : à l'oral"),
    23: (12800, "12 000 + 800 = 12 800"),
    24: (3500, "0,25 × 12 + 0,5 = 3,5"),
    25: (780, "45 × 24 − 300 = 780"),
    26: (780, "45 × 24 − 300 : le point"),
    27: (13000, "13 000 = 2 × 5 000 + 3 × 1 000"),
    28: (4000, "50 % de 8 000 = 4 000"),
    29: (4000, "50 % de 8 000 : le point"),
    30: (750, "2,5 × 3 = 7,5 : révision"),
    31: (25000, "15 000 ÷ 3 × 5 : révision"),
    32: (9, "n × 5 = 45 : révision"),
    33: (780, "45 × 24 − 300 : le bilan 1"),
    34: (90000009, "90 000 009 : dictée finale"),
    35: (12000, "9 600 ÷ 8 = 1 200 : l'année"),
}

def geste_val(sp):
    if sp["S"] in GESTE_OVR:
        return GESTE_OVR[sp["S"]]
    if "demo" in sp:
        d = sp["demo"]
        if isinstance(d, int):
            cap = sp["demo_cap"][0] if "demo_cap" in sp else fmt(d)
            return d, cap
        if len(d) == 4 and isinstance(d[1], str):
            a, op, b, res = d
            return res, f"{fmt(a)} {op} {fmt(b)} = {fmt(res)}"
        a, b, t = d
        if a * b == t:
            return t, f"{fmt(a)} × {b} = {fmt(t)}"
        return t, f"{fmt(a)} ÷ {b} = {fmt(t)}"
    if sp.get("eval"):
        lbl, ans = sp["eval"][0]
        return ans, f"{lbl} = {fmt(ans)}"
    lbl, ans = sp["mental"][0], sp["ans_c"][0]
    return ans, f"{lbl} = {fmt(ans)}"


def geste_affiche(sp):
    val, cap = geste_val(sp)
    assert isinstance(val, int) and 0 <= val <= 99999999, val
    tiges = 8 if val >= 10000000 else (7 if val >= 1000000 else
                                       (6 if val >= 10000 else 4))
    return val, cap, tiges


# ---------------------------------------------------------------- pages
def entete_manuel(c, S, sous_fr, sous_en):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{S}", "Baloo2-ExtraBold",
         13, BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    text(c, tx, y - 7.2 * mm, sous_fr, "Baloo2-ExtraBold", 18, INK)
    text(c, tx, y - 12.4 * mm, sous_en, "Nunito-Bold", 10.5, OAK_DARK)
    x1 = W - M_D
    label = "Manuel · Teacher's Guide"
    lw_ = tw(label, "Nunito-Bold", 9) + 8 * mm
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, label, OAK,
              couleur_texte=BLANC, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm


def pied_manuel(c):
    yb = M_B - 6 * mm
    line(c, M_G, yb + 6 * mm, W - M_D, yb + 6 * mm, LINE, 0.7)
    text(c, (M_G + W - M_D) / 2, yb,
         "Abacus · Manuel de l'enseignant · 4e — AICB · Oak "
         "International School", "Nunito", 8.2, MUTED, align="c")


def croix(c, x, y, s=3.2 * mm):
    line(c, x, y, x + s, y + s, RED, 1.5)
    line(c, x, y + s, x + s, y, RED, 1.5)


def page_vue(c, S):
    sp = ALL[S]
    ped = PED[MODULE_OF[S]]
    obj_en, obj_fr, tech = OBJ[S]
    evalue = sp.get("f") is None
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_manuel(c, S, f"Guide — {sp['titre'][0]}",
                      f"Teacher's Guide — {sp['titre'][1]}")

    # ---------------- O · Objectif
    y = bande_bloc(c, x0, y, largeur, "O", "Objectif de la séance",
                   "Learning objective", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y, obj_en, obj_fr, largeur, taille=10.5)
    y -= 1.5 * mm
    text(c, x0, y, "Matériel · Materials :", "Nunito-Bold", 9.5,
         INK_SOFT)
    cxp = x0 + 30 * mm
    for ch in ped["matos"]:
        cwp = tw(ch, "Nunito", 8.5) + 5 * mm
        if cxp + cwp > x1:
            break
        rrect(c, cxp, y - 2.2 * mm, cwp, 5.6 * mm, 2.8 * mm, fill=ACC_P)
        text(c, cxp + cwp / 2, y - 0.3 * mm, ch, "Nunito", 8.5, INK,
             align="c")
        cxp += cwp + 2.5 * mm
    y -= 5.4 * mm
    y = ligne_technique(c, x0, y, largeur,
                        f"Gestes visés : {tech}.",
                        f"Bead moves: {tech}.", ACC,
                        chip="OBJECTIFS BOULIER · BEAD GOALS", taille=9)
    y -= 0.5 * mm

    # ---------------- G · Le geste du boulier
    y = bande_bloc(c, x0, y, largeur, "G", "Le geste du boulier",
                   "The abacus gesture — teacher demonstration", ACC)
    y -= 1.5 * mm
    val, cap, tiges = geste_affiche(sp)
    sb_w, sb_h = 62 * mm, 22 * mm
    y_sor = y - sb_h
    dessiner_soroban(c, x0, y_sor, sb_w, sb_h, tiges, nombre=val,
                     fleches=False)
    tc = 9.5
    while tw(cap, "Nunito-Bold", tc) > 64 * mm and tc > 6.8:
        tc -= 0.5
    assert tw(cap, "Nunito-Bold", tc) <= 64 * mm, f"cap geste S{S}"
    text(c, x0 + sb_w / 2, y_sor - 3.8 * mm, cap, "Nunito-Bold", tc,
         INK, align="c")
    lx = x0 + sb_w + 8 * mm
    lw_ = x1 - lx
    yy = y - 3.4 * mm
    for fr_m, en_m in ped["moves"]:
        puce(c, lx + 1.2 * mm, yy - 1.2 * mm, 1.3 * mm, ACC)
        yy = para(c, lx + 4.6 * mm, yy, fr_m, "Nunito-Bold", 9, INK,
                  lw_, 1.24)
        yy = para(c, lx + 4.6 * mm, yy - 0.3 * mm, en_m, "Nunito", 7.8,
                  MUTED, lw_, 1.22)
        yy -= 1.8 * mm
    y = min(y_sor - 6.4 * mm, yy)
    text(c, x0, y, "Pouce : terre vers le haut · Index : terre vers le "
         "bas et perle du ciel · 6–9 : une pincée.",
         "Nunito-SemiBold", 9, INK_SOFT)
    y -= 7.2 * mm

    # ---------------- P · Déroulé de 45 minutes
    y = bande_bloc(c, x0, y, largeur, "P", "Déroulé de 45 minutes",
                   "45-minute lesson plan — exact bead moves per block",
                   ACC)
    y -= 1.5 * mm
    row_h = 10.4 * mm
    noms = ["Je découvre", "Je m'entraîne", "Je calcule de tête",
            "J'écoute", "Je résous", "Je fais le point"]
    # bandes zébra d'abord (hauteur ≤ pitch, contenu recalé dedans)
    for i in range(len(ped["phases"])):
        if i % 2 == 0:
            ry = y - 2 * mm - i * row_h
            rect(c, x0, ry - 8.9 * mm, largeur, 9.5 * mm, fill=ACC_P)
    for i, (minute, _m, desc, perles) in enumerate(ped["phases"]):
        lettre = "ABCDEF"[i]
        ry = y - 2 * mm - i * row_h
        num_item(c, x0 + 1.5 * mm, ry - 4.2 * mm, lettre, ACC,
                 r=2.9 * mm)
        nom = f"{lettre} · {noms[i]}"
        text(c, x0 + 10 * mm, ry - 3.0 * mm, nom, "Nunito-Bold", 9.6,
             INK)
        mw = tw(minute, "Nunito-Bold", 9) + 6 * mm
        rrect(c, x1 - mw - 2 * mm, ry - 5.2 * mm, mw, 5.2 * mm,
              2.6 * mm, fill=BLANC, stroke=ACC, lw=0.7)
        text(c, x1 - 2 * mm - mw / 2, ry - 3.5 * mm, minute,
             "Nunito-Bold", 9, ACC, align="c")
        text(c, x0 + 10 * mm, ry - 5.4 * mm, desc, "Nunito", 7.2,
             INK_SOFT)
        if evalue and lettre == "F":
            perles = "Perles : /8 noté — chaque réponse se montre au " \
                     "boulier · Scored /8, every answer shown."
        text(c, x0 + 10 * mm, ry - 8.6 * mm, perles, "Nunito-SemiBold",
             7.2, OAK_DARK)
    y = y - 2 * mm - 6 * row_h
    pill = "Total : 45 min"
    mw = tw(pill, "Nunito-Bold", 9.5) + 8 * mm
    rrect(c, x0, y - 6.4 * mm, mw, 6 * mm, 3 * mm, fill=OAK)
    text(c, x0 + mw / 2, y - 4.7 * mm, pill, "Nunito-Bold", 9.5, BLANC,
         align="c")
    y -= 8.4 * mm

    # ---------------- X · Erreurs fréquentes
    y = bande_bloc(c, x0, y, largeur, "X", "Erreurs fréquentes",
                   "Common errors", ACC)
    y -= 2 * mm
    for i, (fr_e, en_e, fix) in enumerate(ped["erreurs"]):
        yy = y - 4.8 * mm - i * 9.4 * mm
        croix(c, x0 + 0.5 * mm, yy - 0.4 * mm)
        text(c, x0 + 7 * mm, yy, fr_e, "Nunito-Bold", 9.2, INK)
        text(c, x0 + 7 * mm, yy - 3.2 * mm, en_e, "Nunito", 7.2, MUTED)
        text(c, x0 + 7 * mm, yy - 6.2 * mm, f"Remède · Fix : {fix}",
             "Nunito", 8.0, OAK_DARK)
    y = y - 4.8 * mm - 3 * 9.4 * mm
    pied_manuel(c)
    assert y > 16 * mm, f"manuel S{S} p1 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def page_miroir(c, S):
    sp = ALL[S]
    pg, pd = PAGE_FN[S]
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_manuel(c, S, "Pages élève — réponses en rouge",
                      "Pupil pages — answers in red")
    red_pill = "Réponses en rouge · Answers in red"
    pw = tw(red_pill, "Nunito-Bold", 8.5) + 8 * mm
    rrect(c, x1 - pw, y - 2.5 * mm, pw, 5.6 * mm, 2.8 * mm, fill=RED)
    text(c, x1 - pw / 2, y - 0.7 * mm, red_pill, "Nunito-Bold", 8.5,
         BLANC, align="c")
    y -= 5 * mm
    carte_w = 88 * mm
    carte_h = carte_w * H / W
    gap = largeur - 2 * carte_w
    y_carte = y - carte_h
    for i, fn in enumerate((pg, pd)):
        cx = x0 + i * (carte_w + gap)
        rrect(c, cx - 0.8 * mm, y_carte - 0.8 * mm, carte_w + 1.6 * mm,
              carte_h + 1.6 * mm, 2, fill=BLANC, stroke=LINE, lw=0.8)
        c.saveState()
        c.translate(cx, y_carte)
        c.scale(carte_w / W, carte_w / W)
        fn(c, sp, corrige=True)
        c.restoreState()
        cap = f"page {sp['pages'][i]}"
        cw_ = tw(cap, "Nunito-Bold", 9) + 7 * mm
        rrect(c, cx + carte_w / 2 - cw_ / 2, y_carte - 6.2 * mm, cw_,
              5 * mm, 2.5 * mm, fill=ACC)
        text(c, cx + carte_w / 2, y_carte - 4.5 * mm, cap,
             "Nunito-Bold", 9, BLANC, align="c")
    y = y_carte - 11 * mm

    # ---------------- D · Texte de la dictée
    y = bande_bloc(c, x0, y, largeur, "D", "Texte de la dictée",
                   "Dictation script — read each item twice", ACC)
    y -= 2.5 * mm
    intro_en = ("Take out your abacus. Listen, show it, then write the "
                "answer.")
    intro_fr = ("« Sortez votre boulier. Écoutez, montrez-le, puis "
                "écrivez la réponse. »")
    y = consigne(c, x0, y, intro_en, intro_fr, largeur, taille=10)
    y -= 1.2 * mm
    for i, (fr_d, en_d, a) in enumerate(sp["dictee"]):
        yy = y - 5.6 * mm - i * 7.2 * mm
        if i % 2 == 0:
            rect(c, x0, yy - 3.0 * mm, largeur, 6.8 * mm, fill=ACC_P)
        num_item(c, x0 + 1.5 * mm, yy - 1.8 * mm, str(i + 1), ACC,
                 r=2.5 * mm)
        fr_s = fr_d if fr_d.startswith("«") else f"« {fr_d} »"
        text(c, x0 + 9.5 * mm, yy, fr_s, "Nunito-Bold", 10, INK)
        text(c, x0 + 9.5 * mm + tw(fr_s, "Nunito-Bold", 10) + 3 * mm,
             yy, en_d, "Nunito", 9, MUTED)
        fleche_droite(c, x1 - 16.5 * mm, yy - 0.8 * mm, 4.2 * mm,
                      2.0 * mm, ACC, 1.0)
        rep_w = 11 * mm
        boite_reponse(c, x1 - rep_w, yy - 1.9 * mm, rep_w, 6.2 * mm)
        a_s = fmt(a)
        text(c, x1 - rep_w / 2, yy + 0.2 * mm, a_s,
             "Nunito-ExtraBold", 10, RED, align="c")
        assert tw(fr_s, "Nunito-Bold", 10) + tw(en_d, "Nunito", 9) + \
            16 * mm < x1 - 18 * mm - x0, f"dictée S{S} trop large"
    y = y - 5.6 * mm - 4 * 7.2 * mm
    note = ("Vérification collective au boulier après chaque item · "
            "Check together after each item.")
    text(c, x0, y + 0.8 * mm, note, "Nunito", 8.8, OAK_DARK)
    y -= 5.6 * mm

    # ---------------- évaluation de fin de séance
    h_ev = 12.5 * mm
    rrect(c, x0, y - h_ev, largeur, h_ev, 2.5, fill=PAPER_2,
          stroke=LINE, lw=0.7)
    if sp.get("eval"):
        def _fs(v):
            return fmt(v)
        items = " · ".join(f"{lbl} = {_fs(a)}"
                           for lbl, a in sp["eval"][:4])
        items2 = " · ".join(f"{lbl} = {_fs(a)}"
                            for lbl, a in sp["eval"][4:])
        text(c, x0 + 4 * mm, y - 5.0 * mm, "Éval /8 · Assessment",
             "Baloo2-Bold", 9.5, INK)
        text(c, x0 + 36 * mm, y - 5.0 * mm, items, "Nunito", 8.2,
             INK_SOFT)
        text(c, x0 + 4 * mm, y - 9.6 * mm, items2, "Nunito", 8.2,
             INK_SOFT)
    else:
        text(c, x0 + 4 * mm, y - 5.0 * mm, "Éval · Assessment",
             "Baloo2-Bold", 9.5, INK)
        text(c, x0 + 34 * mm, y - 5.0 * mm,
             "« Montre le résultat au boulier. » · « Quelle technique "
             "as-tu utilisée ? »", "Nunito", 8.2, INK_SOFT)
        text(c, x0 + 4 * mm, y - 9.6 * mm,
             f"Objectif atteint : {OBJ[S][2]} — réponses en rouge "
             "ci-contre.", "Nunito", 8.2, OAK_DARK)
    y -= h_ev + 2.5 * mm

    # ---------------- références
    h_ref = 15 * mm
    rrect(c, x0, y - h_ref, largeur, h_ref, 2.5, fill=PAPER_2,
          stroke=LINE, lw=0.7)
    text(c, x0 + 4 * mm, y - 5.0 * mm, "Références · References",
         "Baloo2-Bold", 10, INK)
    text(c, x0 + 4 * mm, y - 9.8 * mm,
         "FR (provisoire) : collège 4e, adaptations de l'arrêté du 22 "
         "octobre 2024 (BO n°41) — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : IB MYP 4 — Mathematics (Year 4) — "
         f"{sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"4e_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · 4e · Manuel S{S} — {sp['titre'][0]} "
               "(guide + pages corrigées)")
    c.setAuthor("Abacus International Center of Benin")
    page_vue(c, S)
    page_miroir(c, S)
    c.save()
    print("->", os.path.basename(path))


def main():
    for S in range(1, 36):
        generer_seance(S)


if __name__ == "__main__":
    main()
