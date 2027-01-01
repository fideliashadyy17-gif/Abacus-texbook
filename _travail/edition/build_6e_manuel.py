#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
6e — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 7 tiges, déroulé minuté 45 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 6 builders de séances 6e
(page_gauche/page_droite avec corrige=True), en miroir du livre.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_6e_m1m2 as m12
import build_6e_m3m4 as m34
import build_6e_m4m5 as m45
import build_6e_m6m7 as m67
import build_6e_m8m9 as m89
import build_6e_m10m11 as m1011
from build_6e_m1m2 import fmt, W, H
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "6e")
NIV = 8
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
        matos=["Bouliers 7 tiges", "Cartes nombres", "Tableau",
               "Ardoises"],
        moves=[("Perles : 3 467 — 4 tiges, je lis de gauche à droite.",
                "3 467 — 4 rods, read left to right."),
               ("Perles : 3467 × 2 = 6934 — DIRECT, tige par tige.",
                "3 467 × 2 = 6 934 — DIRECT, rod by rod."),
               ("Perles : 9 + 4 = +10 − 1 = 13 — la dizaine part au "
                "voisin.", "9 + 4 = +10 − 1 = 13 — the ten goes next "
                "door.")],
        phases=[("8 min", 8, "Révision : poser et lire · Reading "
                 "review",
                 "Perles : poser 3 467 puis 4 070 — dire chaque tige."),
                ("12 min", 12, "Calculs × et ÷ au boulier · × and ÷ "
                 "on the abacus",
                 "Perles : 3467 × 2 en DIRECT ; 846 ÷ 2 tige par "
                 "tige."),
                ("6 min", 6, "Questions orales rapides · Fast oral "
                 "questions",
                 "Perles : 2 s pour voir, on cache, on dit (anzan)."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris, "
                 "refais dans la tête."),
                ("7 min", 7, "Problèmes × et ÷ · × and ÷ problems",
                 "Perles : boîtes égales · × ; partager · ÷."),
                ("3 min", 3, "Auto-évaluation · Compléments 5/10 · "
                 "Self-check",
                 "Perles : + 4 = + 10 − 6 ; 9 + 4 = 13 — la dizaine "
                 "part au voisin.")],
        erreurs=[("Lecture : sauter une tige vide.",
                  "Skipping an empty rod while reading.",
                  "Une tige = un rang : pointer chaque tige en "
                  "lisant."),
                 ("+ 9 fait glisser 9 perles de terre.",
                  "Pushing 9 earth beads for +9.",
                  "+ 9 = + 10 − 1 (C10) : la perle du ciel et le "
                  "voisin."),
                 ("× 2 : doubler tige par tige sans report.",
                  "Doubling rod by rod without carrying.",
                  "Le report part au voisin de gauche, comme "
                  "+ 10.")]),
    "M2": dict(
        matos=["Bouliers 7 tiges", "Étiquettes M Cm Dm C D U",
               "Tableau", "Cartes nombres"],
        moves=[("Perles : 7 tiges — la tige de gauche compte les "
                "millions.",
                "7 rods — the left rod counts millions."),
               ("Perles : 3 467 000 — 3 millions, 4 centaines de "
                "mille, 6 dizaines de mille.",
                "3 467 000 — 3 millions, 4 hundred-thousands, 6 "
                "ten-thousands."),
               ("Perles : décomposer = lire tige par tige.",
                "Decompose = read rod by rod.")],
        phases=[("8 min", 8, "La nouvelle tige : les millions · The "
                 "new rod: millions",
                 "Perles : poser 1 000 000 puis 3 467 000 — compter "
                 "les 7 tiges."),
                ("12 min", 12, "Lecture et décompositions · Reading "
                 "and decomposing",
                 "Perles : 3 467 070 = 3 M + 400 000 + 60 000 + "
                 "7 000 + 70."),
                ("6 min", 6, "Valeur des chiffres · Place value",
                 "Perles : « Que vaut le 4 ? » — pointer la tige."),
                ("9 min", 9, "Dictée jusqu'au million · Dictation to "
                 "the million",
                 "Perles : lire 2 fois, poser, écrire, vérifier tige "
                 "par tige."),
                ("7 min", 7, "Comparaisons et problèmes · Compare "
                 "and solve",
                 "Perles : comparer la tige de gauche d'abord."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S5 se montre au "
                 "boulier.")],
        erreurs=[("9 999 999 + 1 : perles « pas assez ».",
                  "9 999 999 + 1: not enough beads.",
                  "Échange en cascade tige par tige."),
                 ("Confusion millions / centaines de mille.",
                  "Mixing millions and hundred-thousands.",
                  "Étiquettes M Cm Dm C D U sous le soroban du "
                  "tableau."),
                 ("Décomposition : oublier un zéro.",
                  "Dropping a zero in decomposition.",
                  "Chaque tige vide reste écrite : 0 centaine.")]),
    "M3": dict(
        matos=["Bouliers 7 tiges", "Fiches warizan", "Ardoises",
               "Tableau"],
        moves=[("Perles : 846 ÷ 2 — tige par tige, de gauche à "
                "droite.",
                "846 ÷ 2 — rod by rod, left to right."),
               ("Perles : 936 ÷ 78 — « combien de fois » avec la "
                "table de 78.",
                "936 ÷ 78 — how many times, via the 78 table."),
               ("Perles : vérifier avec × : 78 × 12 = 936.",
                "Check by multiplying: 78 × 12 = 936.")],
        phases=[("8 min", 8, "Diviser, c'est partager · Division "
                 "means sharing",
                 "Perles : 846 ÷ 2 — 4, 2, 3 tige par tige."),
                ("12 min", 12, "÷ par 1 chiffre puis 2 chiffres · ÷ "
                 "by 1 then 2 digits",
                 "Perles : 936 ÷ 78 = 12 — 78 × 12 vérifie."),
                ("6 min", 6, "Calcul de tête : tables · Mental maths: "
                 "tables",
                 "Perles : les mental servent la division du jour."),
                ("9 min", 9, "Dictée de divisions · Division "
                 "dictation",
                 "Perles : chaque item lu 2 fois — poser, résoudre, "
                 "vérifier."),
                ("7 min", 7, "Problèmes de partage · Sharing "
                 "problems",
                 "Perles : partages équitables — le reste reste "
                 "visible."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S8 — 4 032 ÷ 6 se montre au "
                 "boulier.")],
        erreurs=[("Oublier le zéro du quotient (4032 ÷ 6).",
                  "Forgetting the zero in the quotient.",
                  "Tige vide = zéro écrit : 672 se lit tige par "
                  "tige."),
                 ("936 ÷ 78 : essayer au hasard.",
                  "Guessing 936 ÷ 78 at random.",
                  "Table de 78 : 78 × 10 = 780, reste 156, donc "
                  "× 2."),
                 ("Vérification sautée.",
                  "Check skipped.",
                  "× le diviseur par le quotient : on retrouve le "
                  "dividende.")]),
    "M4": dict(
        matos=["Bouliers 7 tiges", "Cartes virgule",
               "Droites graduées", "Ardoises"],
        moves=[("Perles : 2,45 = 2 + 4 dixièmes + 5 centièmes.",
                "2.45 = 2 + 4 tenths + 5 hundredths."),
               ("Perles : 1,25 + 2,4 — j'aligne les virgules, tige "
                "par tige.",
                "1.25 + 2.4 — line up the commas, rod by rod."),
               ("Perles : la virgule ne bouge jamais pendant "
                "l'addition.",
                "The comma never moves while adding.")],
        phases=[("8 min", 8, "Lire et écrire les décimaux · Reading "
                 "decimals",
                 "Perles : 2,45 — 2 unités, 4 dixièmes, 5 "
                 "centièmes."),
                ("12 min", 12, "Additionner et soustraire · Adding "
                 "and subtracting",
                 "Perles : virgules alignées, puis addition tige par "
                 "tige."),
                ("6 min", 6, "Calcul de tête décimal · Decimal mental "
                 "maths",
                 "Perles : 0,5 + 0,45 = 0,95 — dixièmes puis "
                 "centièmes."),
                ("9 min", 9, "Dictée de décimaux · Decimal dictation",
                 "Perles : « deux virgule quatre » — poser puis "
                 "écrire."),
                ("7 min", 7, "Problèmes décimaux · Decimal problems",
                 "Perles : FCFA et mesures — la virgule suit "
                 "l'unité."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S11 — lire, écrire, additionner.")],
        erreurs=[("Aligner les chiffres sans la virgule.",
                  "Lining up digits without the comma.",
                  "Virgule sous virgule d'abord, chiffres ensuite."),
                 ("Lire 2,45 « deux virgule quarante-cinq ».",
                  "Reading 2.45 as two point forty-five.",
                  "Dixièmes puis centièmes : deux virgule quatre "
                  "cinq."),
                 ("Oublier 10 centièmes = 1 dixième.",
                  "Forgetting 10 hundredths = 1 tenth.",
                  "L'échange : 10 centièmes = 1 dixième, comme "
                  "au boulier.")]),
    "M5": dict(
        matos=["Droites graduées murales", "Cartes −/+",
               "Bouliers 7 tiges", "Ardoises"],
        moves=[("Perles : −3 : 3 pas à gauche de zéro.",
                "−3: 3 steps left of zero."),
               ("Perles : −3 + 5 : partir de −3, marcher +5, arrivée "
                "à +2.",
                "−3 + 5: start at −3, walk +5, land on +2."),
               ("Perles : |−8| = 8 : la distance à zéro.",
                "|−8| = 8: the distance to zero.")],
        phases=[("8 min", 8, "À gauche de zéro · Left of zero",
                 "Perles : températures et dettes — montrer −3 sur la "
                 "droite."),
                ("12 min", 12, "Additionner des relatifs · Adding "
                 "signed numbers",
                 "Perles : marches sur la droite — le signe donne la "
                 "direction."),
                ("6 min", 6, "Calcul de tête relatif · Signed mental "
                 "maths",
                 "Perles : −8 + 16 = 8 — 16 − 8 d'abord, puis le "
                 "signe du plus fort."),
                ("9 min", 9, "Dictée de relatifs · Signed dictation",
                 "Perles : « moins quatre » — montrer sur la droite, "
                 "écrire."),
                ("7 min", 7, "Problèmes : ascenseurs, températures · "
                 "Lifts, temperatures",
                 "Perles : monter = +, descendre = −."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S14 — tout se lit depuis zéro.")],
        erreurs=[("Écrire −3 comme « 3− ».",
                  "Writing −3 as « 3− ».",
                  "Le signe se lit avant le nombre : moins trois."),
                 ("−3 + 5 = −8.",
                  "−3 + 5 = −8.",
                  "Marche sur la droite : partir de −3, avancer de "
                  "5."),
                 ("Confondre opposé et valeur absolue.",
                  "Mixing opposite and absolute value.",
                  "Opposé = signe changé ; |·| = distance, toujours "
                  "+.")]),
    "M6": dict(
        matos=["Bouliers 7 tiges", "Cartes virgule",
               "Tableau puissances", "Ardoises"],
        moves=[("Perles : 245 × 10 = 2450 — chaque perle monte d'une "
                "tige.",
                "245 × 10 = 2 450 — every bead moves up one rod."),
               ("Perles : 2450 ÷ 10 = 245 — chaque perle descend "
                "d'une tige.",
                "2 450 ÷ 10 = 245 — every bead moves down one rod."),
               ("Perles : la virgule saute 1 place à droite pour "
                "×10.",
                "The comma jumps 1 place right for ×10.")],
        phases=[("8 min", 8, "La virgule saute à droite · The comma "
                 "jumps right",
                 "Perles : 245 × 10 au boulier — observer les "
                 "tiges."),
                ("12 min", 12, "×10 ×100 ×1000 · Powers of 10",
                 "Perles : 2,45 × 100 = 245 — deux bonds de 10."),
                ("6 min", 6, "Calcul de tête ×10 · Mental ×10",
                 "Perles : 3,5 × 10 = 35 — la virgule sort."),
                ("9 min", 9, "Dictée de puissances · Powers "
                 "dictation",
                 "Perles : « 245 fois dix » — répondre avant de "
                 "poser."),
                ("7 min", 7, "Problèmes ×10 · ×10 problems",
                 "Perles : paquets de 10 — compter les bonds."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S17 — droite pour ×, gauche pour "
                 "÷.")],
        erreurs=[("Ajouter un zéro « à la fin » sans réfléchir.",
                  "Just appending a zero.",
                  "La virgule saute : 2,45 × 10 = 24,5, pas "
                  "245."),
                 ("×100 : ajouter deux zéros à 2,45.",
                  "Adding two zeros to 2.45 for ×100.",
                  "Deux bonds : la virgule arrive après le 5 — "
                  "245."),
                 ("Confondre gauche et droite.",
                  "Mixing left and right.",
                  "× : vers la droite ; ÷ : vers la gauche — geste "
                  "du bras.")]),
    "M7": dict(
        matos=["Cartes fractions", "Droites graduées",
               "Bouliers 7 tiges", "Ardoises"],
        moves=[("Perles : 3/10 = 3 dixièmes = 0,3 — même quantité.",
                "3/10 = 3 tenths = 0.3 — same amount."),
               ("Perles : 1/2 = 5/10 = 0,5 sur la droite graduée.",
                "1/2 = 5/10 = 0.5 on the number line."),
               ("Perles : comparer les unités, puis les dixièmes.",
                "Compare ones first, then tenths.")],
        phases=[("8 min", 8, "Fractions dixièmes et centièmes · "
                 "Tenths and hundredths",
                 "Perles : 7/10 sur la droite — écrire 0,7."),
                ("12 min", 12, "Fractions en décimaux · Fractions to "
                 "decimals",
                 "Perles : 1/2, 1/4, 3/4 — partages équitables au "
                 "boulier."),
                ("6 min", 6, "Calcul de tête fractionné · Fraction "
                 "mental maths",
                 "Perles : 0,5 = 1/2 — dire les deux écritures."),
                ("9 min", 9, "Dictée fractions et décimaux · Fraction "
                 "dictation",
                 "Perles : « trois quarts » — dessiner puis écrire "
                 "0,75."),
                ("7 min", 7, "Comparaisons · Comparisons",
                 "Perles : 0,45 < 0,5 — dixièmes d'abord."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S20 — deux écritures, un seul "
                 "nombre.")],
        erreurs=[("Lire 0,5 « cinq centièmes ».",
                  "Reading 0.5 as five hundredths.",
                  "5 dixièmes : la 1re place après la virgule."),
                 ("1/4 = 0,14.",
                  "1/4 = 0.14.",
                  "1/4 = 25/100 = 0,25 — dessiner le quart."),
                 ("Comparer 0,45 et 0,5 par la longueur.",
                  "Comparing 0.45 and 0.5 by digit count.",
                  "0,5 = 0,50 — égaliser les décimales, puis "
                  "comparer.")]),
    "M8": dict(
        matos=["Bouliers 7 tiges", "Chrono anzan", "Ardoises",
               "Cartes décimaux"],
        moves=[("Perles : 3,5 — je montre 35 sur la tige ×10, je dis "
                "3,5.",
                "3.5 — show 35 on the ×10 rod, say 3.5."),
               ("Perles : 0,35 + 0,65 = 1 — montre 35 + 65 = 100.",
                "0.35 + 0.65 = 1 — show 35 + 65 = 100."),
               ("Perles : j'entends, je pose, le boulier calcule, "
                "je refais dans ma tête.",
                "I hear, I set, the abacus computes, I redo it in my "
                "head.")],
        phases=[("8 min", 8, "J'entends — je pose · I hear — I set",
                 "Perles : dictée décimaux — montrer 35 = 3,5 × "
                 "10."),
                ("12 min", 12, "Entraînement anzan · Anzan practise",
                 "Perles : les mental préparent la dictée du "
                 "jour."),
                ("6 min", 6, "Calcul de tête chronométré · Timed "
                 "mental maths",
                 "Perles : 1,25 + 2,4 — virgules alignées dans la "
                 "tête."),
                ("9 min", 9, "Dictée d'écoute · Listening dictation",
                 "Perles : chaque item 2 fois — montre, écris, "
                 "anzan."),
                ("7 min", 7, "Calculs écrits courts · Short written "
                 "drills",
                 "Perles : appliquer la technique du jour sans "
                 "boulier."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S23 — tout se vérifie au "
                 "boulier.")],
        erreurs=[("Montrer 3,5 comme 35 sans dire la virgule.",
                  "Showing 3.5 as 35 without saying the comma.",
                  "D'abord 35, puis « la virgule sort » : 3,5."),
                 ("Anzan : répéter les chiffres à voix basse.",
                  "Whispering digits during anzan.",
                  "Yeux fermés, image du boulier — silence."),
                 ("0,35 + 0,65 = 0,100.",
                  "0.35 + 0.65 = 0.100.",
                  "100 centièmes = 1 — l'échange fait sortir le "
                  "1.")]),
    "M9": dict(
        matos=["Cartes problèmes", "Fiches marché FCFA",
               "Bouliers 7 tiges", "Ardoises"],
        moves=[("Perles : 2,35 × 3 — montre 235 × 3 = 705, puis "
                "7,05.",
                "2.35 × 3 — show 235 × 3 = 705, then 7.05."),
               ("Perles : 875 ÷ 25 — warizan, puis 8,75.",
                "875 ÷ 25 — warizan, then 8.75."),
               ("Perles : lis, schématise, pose au boulier, écris.",
                "Read, sketch, set on the abacus, write.")],
        phases=[("8 min", 8, "Problème modèle en 4 temps · Model "
                 "problem, 4 steps",
                 "Perles : lire · boîtes · boulier · phrase "
                 "réponse."),
                ("12 min", 12, "Entraînement × et ÷ décimaux · "
                 "Decimal × and ÷ practise",
                 "Perles : 2,35 × 3 ; 12,6 ÷ 3 = 4,2."),
                ("6 min", 6, "Calcul de tête lié · Linked mental "
                 "maths",
                 "Perles : les mental reflètent le problème du "
                 "jour."),
                ("9 min", 9, "Dictée : calculs des problèmes · "
                 "Problem dictation",
                 "Perles : les items = les calculs du problème "
                 "modèle."),
                ("7 min", 7, "Problèmes à 2 étapes · Two-step "
                 "problems",
                 "Perles : étape 1 sur l'ardoise, puis étape 2."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S26 — /8 noté, tout se montre au "
                 "boulier.")],
        erreurs=[("Virgule perdue dans le produit.",
                  "Comma lost in the product.",
                  "Compter les décimales : 2,35 × 3 a 2 "
                  "décimales."),
                 ("Répondre sans relire la question.",
                  "Answering without re-reading.",
                  "« Combien… ? » ou « par… ? » — entourer la "
                  "question."),
                 ("Étape 2 avant l'étape 1.",
                  "Step 2 before step 1.",
                  "Une étape à la fois : écrire le résultat "
                  "d'étape.")]),
    "M10": dict(
        matos=["Mètre ruban", "Règles", "Double-décimètres",
               "Bouliers 7 tiges"],
        moves=[("Perles : 2,5 m = 250 cm — deux bonds de 100.",
                "2.5 m = 250 cm — two jumps of 100."),
               ("Perles : P = le tour ; A = la surface.",
                "P = around; A = the surface."),
               ("Perles : 1 km = 1000 m — bonds de 10, 100, 1000.",
                "1 km = 1 000 m — jumps of 10, 100, 1000.")],
        phases=[("8 min", 8, "Longueurs : m, cm, mm · Lengths: m, cm, "
                 "mm",
                 "Perles : 2,5 m = 250 cm — conversions au "
                 "boulier."),
                ("12 min", 12, "Périmètre et aire · Perimeter and "
                 "area",
                 "Perles : P = 2 × (L + l) ; A = L × l."),
                ("6 min", 6, "Conversions de tête · Mental "
                 "conversions",
                 "Perles : 1 km = 1000 m — bonds de 10, 100, "
                 "1000."),
                ("9 min", 9, "Dictée de mesures · Measures dictation",
                 "Perles : « deux virgule cinq mètres » — écrire "
                 "2,5 m."),
                ("7 min", 7, "Problèmes de mesures · Measure "
                 "problems",
                 "Perles : mesurer la classe, calculer P et A."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : l'éval S29 — /8 noté, conversions et "
                 "P/A.")],
        erreurs=[("1 m = 100 cm répondu « 10 ».",
                  "1 m = 100 cm answered as 10.",
                  "Bonds de 100 : de m en cm, deux tiges à droite."),
                 ("Aire = le tour.",
                  "Area confused with perimeter.",
                  "P = le tour complet ; A = tout l'intérieur."),
                 ("Écrire 2,5 m sans unité.",
                  "Writing 2.5 without the unit.",
                  "L'unité fait partie de la réponse : 2,5 m.")]),
    "M11": dict(
        matos=["Tout le matériel de l'année", "Bouliers 7 tiges",
               "Fiches bilan", "Chrono"],
        moves=[("Perles : revoir chaque geste — DIRECT, C5/C10, "
                "warizan, virgule.",
                "Revisit every move — DIRECT, C5/C10, warizan, "
                "comma."),
               ("Perles : relatifs = droite ; mesures = bonds de "
                "10/100/1000.",
                "Signed = number line; measures = jumps of "
                "10/100/1000."),
               ("Perles : pose, calcule, vérifie — le boulier calcule "
                "avec toi.",
                "Set, compute, check — the abacus computes with "
                "you.")],
        phases=[("8 min", 8, "Révision guidée de la famille · Guided "
                 "family review",
                 "Perles : refaire le geste clé de la famille."),
                ("12 min", 12, "Entraînement mixte · Mixed practise",
                 "Perles : 4 exercices du jour au boulier."),
                ("6 min", 6, "Calcul de tête toutes techniques · All "
                 "techniques",
                 "Perles : 6 items — dire la technique utilisée."),
                ("9 min", 9, "Dictée de révision · Review dictation",
                 "Perles : mélange millions, décimaux, relatifs, "
                 "mesures."),
                ("7 min", 7, "Problèmes de révision · Review "
                 "problems",
                 "Perles : choisir la technique avant de "
                 "calculer."),
                ("3 min", 3, "Évaluation notée · Scored assessment",
                 "Perles : /8 noté — bilan final en S35.")],
        erreurs=[("Mélanger les techniques.",
                  "Mixing techniques.",
                  "Nommer la technique AVANT de calculer."),
                 ("Virgule oubliée dans le bilan.",
                  "Comma dropped in the final test.",
                  "Lire la réponse à voix haute : « virgule » "
                  "s'entend."),
                 ("Bilan : réponses sans unité.",
                  "Final test: answers without units.",
                  "L'unité fait partie de la phrase réponse.")]),
}

# ---- objectifs par séance
OBJ = {
    1: ("Read and set 4-digit numbers; revise the × tables 2–9 on the "
        "abacus.", "Lire et poser des nombres à 4 chiffres ; réviser "
        "les tables de ×2 à ×9.", "DIRECT · amis de 5/10 · tables "
        "×2–9"),
    2: ("Add and subtract with friends of 5 and 10; first « Je fais "
        "le point ».", "Additionner et soustraire avec les amis de 5 "
        "et de 10 ; premier « Je fais le point ».", "C5 · C10 · "
        "échange"),
    3: ("Read, say and set numbers up to 3 467 000 — the new millions "
        "rod.", "Lire, dire et poser jusqu'à 3 467 000 — la nouvelle "
        "tige des millions.", "lecture millions"),
    4: ("Decompose numbers up to the million, rod by rod.",
        "Décomposer jusqu'au million, tige par tige.",
        "décomposition · valeur des chiffres"),
    5: ("Self-check: read, decompose and compute up to the million.",
        "Bilan : lire, décomposer et calculer jusqu'au million.",
        "DIRECT + C5 + C10"),
    6: ("Divide by 1 digit, rod by rod from the left: 846 ÷ 2.",
        "Diviser par 1 chiffre, tige par tige depuis la gauche : "
        "846 ÷ 2.", "warizan tige par tige"),
    7: ("Divide by 2 digits with the divisor's table: 936 ÷ 78.",
        "Diviser par 2 chiffres avec la table du diviseur : "
        "936 ÷ 78.", "table du diviseur"),
    8: ("Self-check: divide and check by multiplying.",
        "Bilan : diviser et vérifier en multipliant.",
        "warizan + vérification ×"),
    9: ("Read and write decimals: 2,45 = 2 + 4 tenths + 5 "
        "hundredths.", "Lire et écrire les décimaux : 2,45 = 2 + "
        "4 dixièmes + 5 centièmes.", "dixièmes · centièmes"),
    10: ("Add and subtract decimals: line up the commas.",
         "Additionner et soustraire des décimaux : aligner les "
         "virgules.", "virgules alignées"),
    11: ("Self-check: read, write and add decimals.",
         "Bilan : lire, écrire et additionner les décimaux.",
         "DIRECT décimal"),
    12: ("Discover numbers left of zero: −3 on the number line.",
         "Découvrir les nombres à gauche de zéro : −3 sur la droite "
         "graduée.", "droite graduée"),
    13: ("Absolute value and opposite: |−8| = 8, opp(−5) = +5.",
         "Valeur absolue et opposé : |−8| = 8, opp(−5) = +5.",
         "distance à zéro"),
    14: ("Self-check: signed numbers all read from zero.",
         "Bilan : les relatifs, tout se lit depuis zéro.",
         "marches + et −"),
    15: ("Multiply by 10, 100, 1000: the comma jumps right.",
         "Multiplier par 10, 100, 1000 : la virgule saute à droite.",
         "bonds à droite"),
    16: ("Divide by 10, 100, 1000: the comma jumps left.",
         "Diviser par 10, 100, 1000 : la virgule saute à gauche.",
         "bonds à gauche"),
    17: ("Self-check: right for ×, left for ÷.",
         "Bilan : à droite pour ×, à gauche pour ÷.",
         "× et ÷ 10/100/1000"),
    18: ("Read fractions as decimals: 3/10 = 0,3, 1/2 = 0,5.",
         "Lire les fractions comme décimaux : 3/10 = 0,3, "
         "1/2 = 0,5.", "fractions dixièmes"),
    19: ("Compare fractions and decimals place by place.",
         "Comparer fractions et décimaux place par place.",
         "comparaison décimale"),
    20: ("Self-check: two notations, one number.",
         "Bilan : deux écritures, un seul nombre.",
         "fraction et décimal"),
    21: ("Listening: hear 3,5, show 35 = 3,5 × 10 on the abacus.",
         "Écoute : entendre 3,5, montrer 35 = 3,5 × 10 au boulier.",
         "j'entends · je pose"),
    22: ("Complements to 1: 0,35 + 0,65 = 1 (show 35 + 65 = 100).",
         "Compléments à 1 : 0,35 + 0,65 = 1 (montre 35 + 65 = "
         "100).", "compléments décimaux"),
    23: ("Mental maths with 1,25: hundreds, tens, ones — then "
         "convert.", "Calcul mental avec 1,25 : centaines, dizaines, "
         "unités — puis convertir.", "anzan 1,25"),
    24: ("Decimal × : 2,35 × 3 — show 235 × 3, then place the "
         "comma.", "× décimal : 2,35 × 3 — montre 235 × 3, puis "
         "place la virgule.", "produits partiels décimaux"),
    25: ("Decimal ÷ : 875 ÷ 25 = 8,75 — warizan then place.",
         "÷ décimal : 875 ÷ 25 = 8,75 — warizan puis virgule.",
         "warizan décimale"),
    26: ("Self-check: decimal problems, /8.",
         "Bilan : problèmes décimaux, noté /8.",
         "× ÷ décimaux"),
    27: ("Convert lengths: 2,5 m = 250 cm, jumps of 100.",
         "Convertir les longueurs : 2,5 m = 250 cm, bonds de 100.",
         "m · cm · mm"),
    28: ("Perimeter and area: P = the way around, A = L × l.",
         "Périmètre et aire : P = le tour, A = L × l.",
         "P · A rectangle"),
    29: ("Scored check-up: conversions, P and A — /8.",
         "Le point noté : conversions, P et A — noté /8.",
         "conversions + P/A"),
    30: ("Review million and division: read, decompose, warizan.",
         "Réviser million et division : lire, décomposer, warizan.",
         "lecture + warizan"),
    31: ("Review decimals and signed numbers: commas and the line.",
         "Réviser décimaux et relatifs : virgules et droite "
         "graduée.", "virgule + droite"),
    32: ("Review ×10 and fractions: comma jumps, 1/2 = 0,5.",
         "Réviser ×10 et fractions : bonds de virgule, "
         "1/2 = 0,5.", "bonds + fractions"),
    33: ("Review check-up: million, decimals, signed, measures — "
         "/8.", "Bilan de révision : million, décimaux, relatifs, "
         "mesures — noté /8.", "tout mélangé"),
    34: ("Final listening: the longest dictation of the year.",
         "Grande écoute : la plus longue dictée de l'année.",
         "anzan · tout"),
    35: ("Final review: set, compute, check — /8.",
         "Bilan final : poser, calculer, vérifier — noté /8.",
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
    1: (3467, "3 467 : je pose tige par tige"),
    2: (13, "9 + 4 = 13 : C10"),
    3: (3467000, "3 467 000 : 3 millions"),
    4: (3467070, "3 467 070 : décomposition"),
    5: (7000090, "7M + 90 = 7 000 090"),
    6: (846, "846 ÷ 2 = 423"),
    7: (936, "936 ÷ 78 = 12"),
    8: (4032, "4 032 ÷ 6 = 672"),
    9: (245, "2,45 : je montre 245"),
    10: (125, "1,25 + 2,4 : virgules alignées"),
    11: (245, "récap : 2,45 × 100 = 245"),
    12: (3, "−3 : 3 pas à gauche de zéro"),
    13: (8, "|−8| = 8 : distance à zéro"),
    14: (2, "−3 + 5 = +2 : je montre 2"),
    15: (245, "245 × 10 : chaque perle monte"),
    16: (245, "2450 ÷ 10 : chaque perle descend"),
    17: (245, "×10 à droite, ÷10 à gauche"),
    18: (7, "7/10 = 0,7 : 7 dixièmes"),
    19: (45, "0,45 < 0,5 : 45 et 50 dixièmes"),
    20: (25, "1/4 = 0,25 : je montre 25"),
    21: (35, "3,5 : je montre 35"),
    22: (465, "0,35 + 0,65 = 1 : 35 + 65 = 100"),
    23: (125, "1,25 : je montre 125"),
    24: (235, "2,35 × 3 : je montre 235 × 3"),
    25: (875, "8,75 : je montre 875"),
    26: (1130, "11,3 = 1130 dixièmes"),
    27: (250, "2,5 m = 250 cm"),
    28: (620, "6 × 2 : périmètre 16, aire 12"),
    29: (455, "4,5 m = 450 cm"),
    30: (3467030, "3 467 030 : 3 millions"),
    31: (245, "2,45 : je montre 245"),
    32: (2450, "2,45 × 100 = 245"),
    33: (625, "6,25 : je montre 625"),
    34: (3467030, "3 467 030 : tige par tige"),
    35: (3467030, "3 467 030 : l'année entière"),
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
    assert 0 <= val <= 9999999, val
    tiges = 7 if val >= 1000000 else (6 if val >= 10000 else 4)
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
         "Abacus · Manuel de l'enseignant · 6e — AICB · Oak "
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
    sb_w, sb_h = 56 * mm, 22 * mm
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
         "FR (provisoire) : cycle 3 6e, adaptations de l'arrêté du 22 "
         "octobre 2024 (BO n°41) — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : IB MYP 2 — Mathematics (Year 2) — "
         f"{sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"6e_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · 6e · Manuel S{S} — {sp['titre'][0]} "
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
