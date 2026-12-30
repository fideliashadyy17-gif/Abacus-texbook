#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban, déroulé minuté 45 min avec gestes de perles,
erreurs fréquentes). Page 2 = pages élève en réduction avec réponses
en rouge + texte de la dictée + évaluation + références. Les pages
élève sont rendues par les 6 builders de séances (page_gauche/
page_droite avec corrige=True), en miroir du livre de l'élève.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_cm2_m1m2 as m12
import build_cm2_m3m4 as m34
import build_cm2_m5m6 as m56
import build_cm2_m7m8 as m78
import build_cm2_m9m10 as m9m10
import build_cm2_m11 as m11
from build_cm1_m1m2 import fmt, W, H
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")
NIV = 7
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m12.SEANCES, m34.SEANCES, m56.SEANCES, m78.SEANCES,
            m9m10.SEANCES, m11.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

PAGE_FN = {}
for mod in (m12, m34, m56, m78, m9m10, m11):
    for S, sp in mod.SEANCES.items():
        PAGE_FN[S] = (mod.page_gauche, mod.page_droite)

# ---------------------------------------------------------------- pédagogie par module
# moves : 3 lignes « Perles : … » affichées à côté du soroban du geste
# phases : (minute, min, descriptif, geste de perles) — A..F fixes
# erreurs : (fr, en, remède)
PED = {
    "M1": dict(
        matos=["Boulier 1:4 par élève", "Tableau", "Cartes nombres",
               "Ardoises"],
        moves=[("Perles : 2 037 — 4 tiges, je lis de gauche à droite.",
                "2 037 — 4 rods, read left to right."),
               ("Perles : 305 × 4 — produits partiels, le zéro reste sur "
                "sa tige.",
                "305 × 4 — partial products, the zero stays on its rod."),
               ("Perles : 512 ÷ 8 — la table de 8 donne 64.",
                "512 ÷ 8 — the 8 table gives 64.")],
        phases=[("8 min", 8, "Révision lecture et pose au boulier · "
                 "Reading and setting review",
                 "Perles : poser 2 037, 6 030, 4 070 — dire chaque tige "
                 "à haute voix."),
                ("12 min", 12, "Calculs × et ÷ au boulier · × and ÷ on "
                 "the abacus",
                 "Perles : 305 × 4 en produits partiels ; 512 ÷ 8 avec "
                 "la table de 8."),
                ("6 min", 6, "Questions orales rapides · Fast oral "
                 "questions",
                 "Perles : 2 s pour voir, on cache, on dit (anzan)."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris, "
                 "refais dans la tête."),
                ("7 min", 7, "Problèmes × et ÷ · × and ÷ problems",
                 "Perles : boîtes égales · × ; partager · ÷."),
                ("3 min", 3, "Auto-évaluation · Compléments C5/C10 · "
                 "Self-check, C5/C10",
                 "Perles : + 4 = + 10 − 6 ; 9 + 4 = 13 — la dizaine "
                 "part au voisin.")],
        erreurs=[("Lecture : « 6 030 » lu « 630 ».",
                  "Reading 6 030 as 630 (zero rod skipped).",
                  "Une tige = un rang : pointer chaque tige en lisant."),
                 ("+ 9 fait glisser 9 perles de terre.",
                  "Pushing 9 earth beads for +9.",
                  "+ 9 = + 10 − 1 (C10) : la perle du ciel et le "
                  "voisin."),
                 ("512 ÷ 8 = 64 écrit « 604 ».",
                  "512 ÷ 8 miswritten 604.",
                  "Table du diviseur : chercher « combien de fois » "
                  "tige par tige.")]),
    "M2": dict(
        matos=["Bouliers 6 tiges", "Étiquettes Cm Dm M C D U", "Tableau",
               "Cartes nombres"],
        moves=[("Perles : 6 tiges — la tige de gauche compte les "
                "centaines de mille.",
                "6 rods — the left rod counts hundred-thousands."),
               ("Perles : 456 030 = 4 Cm, 5 Dm, 6 M, 3 D — dix "
                "centaines de mille = 1 million.",
                "456 030: 4 HTh, 5 TTh, 6 Th, 3 T — ten "
                "hundred-thousands = 1 million."),
               ("Perles : décomposer = lire tige par tige.",
                "Decompose = read rod by rod.")],
        phases=[("8 min", 8, "La nouvelle tige : centaines de mille · "
                 "The new rod: hundred-thousands",
                 "Perles : poser 100 000 puis 456 030 — compter les "
                 "tiges de gauche à droite."),
                ("12 min", 12, "Lecture et décompositions · Reading "
                 "and decomposing",
                 "Perles : 456 070 = 400 000 + 50 000 + 6 000 + 70 — "
                 "tige par tige."),
                ("6 min", 6, "Valeur des chiffres · Place value",
                 "Perles : « Que vaut le 5 ? » — pointer la tige."),
                ("9 min", 9, "Dictée de grands nombres · Large-number "
                 "dictation",
                 "Perles : lire 2 fois, poser, écrire, vérifier tige "
                 "par tige."),
                ("7 min", 7, "Comparaisons et problèmes · Compare and "
                 "solve",
                 "Perles : comparer la tige de gauche d'abord."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S5 se montre au boulier.")],
        erreurs=[("999 999 + 1 : perles « pas assez ».",
                  "999 999 + 1: not enough beads.",
                  "Échange en cascade : 10 terres = 1 ciel, tige par "
                  "tige — 1 million !"),
                 ("Confusion centaines de mille / dizaines de mille.",
                  "Mixing hundred-thousands and ten-thousands.",
                  "Étiquettes Cm Dm M C D U sous le soroban du "
                  "tableau."),
                 ("Décomposition : oublier un zéro (456 030 · 456 30).",
                  "Dropping a zero in decomposition.",
                  "Chaque tige vide reste écrite : 0 centaine.")]),
    "M3": dict(
        matos=["Boulier 1:4 par élève", "Ardoises produits partiels",
               "Fiches ×2×2", "Tableau"],
        moves=[("Perles : 24 × 12 = 24 × 10 + 24 × 2 — deux produits "
                "partiels.",
                "24 × 12 = 24 × 10 + 24 × 2 — two partial products."),
               ("Perles : × la tige des dizaines d'abord, puis celle "
                "des unités.",
                "Multiply the tens rod first, then the ones rod."),
               ("Perles : 250 × 6 : le zéro reste sur sa tige.",
                "250 × 6: the zero stays on its rod.")],
        phases=[("8 min", 8, "Décomposer le multiplicateur · Split the "
                 "multiplier",
                 "Perles : 12 = 1 dizaine, 2 unités — pointer les 2 "
                 "tiges."),
                ("12 min", 12, "Produits partiels ×2×2 · Partial "
                 "products ×2×2",
                 "Perles : 24 × 10 = 240 ; 24 × 2 = 48 ; somme 288 au "
                 "boulier."),
                ("6 min", 6, "Zéros et calcul mental · Zeros and "
                 "mental maths",
                 "Perles : 250 × 6 — tige vide · zéro écrit."),
                ("9 min", 9, "Dictée ×2×2 · ×2×2 dictation",
                 "Perles : « 23 fois 14 » — produits partiels, écrire "
                 "322."),
                ("7 min", 7, "Problèmes multiplicatifs · × problems",
                 "Perles : boîtes égales · × ; vérifier l'unité."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S8 se montre au boulier.")],
        erreurs=[("Oublier le produit partiel des unités (1 sur 2).",
                  "Missing the ones partial product.",
                  "2 tiges de multiplicateur = 2 produits : cocher D "
                  "puis U."),
                 ("Somme des produits partiels mal alignée.",
                  "Misaligned partial sums.",
                  "Aligner les rangs au boulier avant d'additionner."),
                 ("25 × 6 calculé 2 × 6 + 5 × 6.",
                  "25 × 6 split wrongly (2 × 6 + 5 × 6).",
                  "Décomposer le multiplicande : 2 dizaines, 5 unités "
                  "— pas ses chiffres.")]),
    "M4": dict(
        matos=["Ardoises warizan", "Boulier 1:4 par élève", "Fiches ÷",
               "Tableau"],
        moves=[("Perles : warizan — poser le dividende, table du "
                "diviseur.",
                "Warizan — set the dividend, use the divisor's table."),
               ("Perles : quotient à gauche, produit soustrait à "
                "droite.",
                "Quotient on the left rod, product subtracted on the "
                "right."),
               ("Perles : ce qui reste sur la tige de droite = le "
                "reste.",
                "What stays on the right rod = the remainder.")],
        phases=[("8 min", 8, "Structure de la posée warizan · Warizan "
                 "layout",
                 "Perles : montrer les cases : dividende, diviseur, "
                 "quotient."),
                ("12 min", 12, "Poser ÷ 2 ch. ÷ 1 ch. · ÷ 2-digit by "
                 "1-digit",
                 "Perles : 512 ÷ 8 — table de 8, poser 6 à gauche, "
                 "soustraire."),
                ("6 min", 6, "Restes et vérification · Remainders and "
                 "check",
                 "Perles : reste < diviseur toujours ; vérifier quot × "
                 "div + reste."),
                ("9 min", 9, "Dictée ÷ posée · ÷ dictation",
                 "Perles : « 540 divisé par 6 » — warizan sur "
                 "l'ardoise, 90."),
                ("7 min", 7, "Problèmes de partage · Sharing problems",
                 "Perles : quotient = « dans chaque » ; reste = perles "
                 "non partagées."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S11 se montre au boulier.")],
        erreurs=[("Oublier de barrer le chiffre traité.",
                  "Forgetting to cross off the used digit.",
                  "Barrer = « déjà fait » : 1 chiffre = 1 barre."),
                 ("Reste plus grand que le diviseur.",
                  "Remainder larger than divisor.",
                  "Chercher encore : la table donne un quotient plus "
                  "grand."),
                 ("Quotient posé sur la mauvaise tige.",
                  "Quotient set on the wrong rod.",
                  "Le quotient se pose à GAUCHE du chiffre traité — "
                  "pointer.")]),
    "M5": dict(
        matos=["Bouliers 6 tiges", "Cartes +/−", "Tableau", "Ardoises"],
        moves=[("Perles : DIRECT si les perles sont libres.",
                "DIRECT when beads are free."),
               ("Perles : + 8 600 = + 8 (− 2, + 10) + 6 (+ 10 − 4).",
                "+8 600 = −2,+10 and −4,+10 rod by rod."),
               ("Perles : − 9 500 = − 10 + 1 tige par tige.",
                "−9 500 = −10 + 1 rod by rod.")],
        phases=[("8 min", 8, "Poser et lire les grands nombres · Set "
                 "and read large numbers",
                 "Perles : poser 45 730 — 6 tiges, lire à voix haute."),
                ("12 min", 12, "Addition tige par tige · Rod-by-rod "
                 "addition",
                 "Perles : DIRECT, sinon C10 — la tige de gauche "
                 "reçoit 1."),
                ("6 min", 6, "Soustraction et emprunt · Subtraction "
                 "and borrow",
                 "Perles : − 9 = − 10 + 1 ; vérifier chaque tige."),
                ("9 min", 9, "Dictée +/− · +/− dictation",
                 "Perles : « 78 340 moins 9 500 » — C10, écrire "
                 "68 840."),
                ("7 min", 7, "Problèmes de monnaie · Money problems",
                 "Perles : total ou reste — choisir + ou −."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S14 se montre au "
                 "boulier.")],
        erreurs=[("Oublier la retenue sur la tige de gauche.",
                  "Forgetting the carry on the left rod.",
                  "C10 : dire « + 1 à gauche » en la posant."),
                 ("Emprunt non remboursé (tige non remise).",
                  "Borrow not paid back.",
                  "− 10 + 1 : les DEUX gestes, dans cet ordre."),
                 ("Lecture : 68 840 lu « 6 884 ».",
                  "68 840 read as 6 884.",
                  "6 tiges : pointer chaque tige, dire le rang.")]),
    "M6": dict(
        matos=["Perles à partager", "Barres et cercles fractions",
               "Boulier 1:4", "Cartes 1/2 1/3 1/4"],
        moves=[("Perles : fraction = partage équitable — ÷ au boulier.",
                "A fraction = an equal share — ÷ on the abacus."),
               ("Perles : 1/6 de 24 = 24 ÷ 6 = 4.",
                "1/6 of 24 = 24 ÷ 6 = 4."),
               ("Perles : 2/8 + 3/8 = 5/8 — même dénominateur, on "
                "additionne les hauts.",
                "2/8 + 3/8 = 5/8 — same denominator, add the tops.")],
        phases=[("8 min", 8, "Partager en parts égales · Share into "
                 "equal parts",
                 "Perles : 24 billes en 6 parts — 1/6 de 24 = 4."),
                ("12 min", 12, "Lire, écrire et additionner · Read, "
                 "write, add",
                 "Perles : dénominateur = nombre de parts (÷) ; +/− "
                 "les numérateurs."),
                ("6 min", 6, "Fractions d'un tout · Fractions of a "
                 "whole",
                 "Perles : « de » = ÷ par le bas, × par le haut."),
                ("9 min", 9, "Dictée : fractions · Fraction dictation",
                 "Perles : « le quart de 36 » — 36 ÷ 4, écrire 9."),
                ("7 min", 7, "Problèmes de fractions · Fraction "
                 "problems",
                 "Perles : dessiner d'abord, calculer ensuite au "
                 "boulier."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S17 se montre au "
                 "boulier.")],
        erreurs=[("Parts inégales dans le dessin.",
                  "Unequal parts in the drawing.",
                  "Vérifier à la règle : parts égales d'abord."),
                 ("1/6 de 24 calculé 24 × 6.",
                  "1/6 of 24 computed as 24 × 6.",
                  "« De » = ÷ par le bas : 24 ÷ 6."),
                 ("2/8 + 3/8 écrit 5/16.",
                  "2/8 + 3/8 written 5/16.",
                  "Le dénominateur ne change pas : on additionne les "
                  "hauts seulement.")]),
    "M7": dict(
        matos=["Règle mètre", "Balance et boîtes masses",
               "Billets FCFA factices", "Bouliers 6 tiges"],
        moves=[("Perles : convertir = ×10 ×100 ou ÷10 ÷100 au "
                "boulier.",
                "Convert = ×10 ×100 or ÷10 ÷100 on the abacus."),
               ("Perles : 45 600 cm + 32 400 cm = 78 000 cm — "
                "addition DIRECT.",
                "45 600 cm + 32 400 cm = 78 000 cm — DIRECT "
                "addition."),
               ("Perles : périmètre = la somme des côtés — tige par "
                "tige.",
                "Perimeter = the sum of the sides — rod by rod.")],
        phases=[("8 min", 8, "Unités et conversions · Units and "
                 "conversion",
                 "Perles : 1 m = 100 cm ; × 100 au boulier — zéros "
                 "ajoutés."),
                ("12 min", 12, "Longueurs et périmètres · Length and "
                 "perimeter",
                 "Perles : 45 600 + 32 400 = 78 000 cm — tige par "
                 "tige."),
                ("6 min", 6, "Masses, contenances, FCFA · Mass, "
                 "capacity, money",
                 "Perles : 345 000 + 227 500 = 572 500 FCFA — DIRECT, "
                 "C10."),
                ("9 min", 9, "Dictée de mesures · Measures dictation",
                 "Perles : « 25 000 + 18 500 » — poser, écrire "
                 "43 500."),
                ("7 min", 7, "Problèmes de mesures · Measures "
                 "problems",
                 "Perles : choisir l'unité avant de calculer."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S20 se montre au "
                 "boulier.")],
        erreurs=[("Convertir 2,5 m en 25 cm.",
                  "Converting 2.5 m into 25 cm.",
                  "1 m = 100 cm : × 100, pas × 10 — montrer les zéros "
                  "au boulier."),
                 ("Oublier l'unité dans la réponse.",
                  "Missing the unit in the answer.",
                  "L'unité fait partie de la phrase réponse (cm, g, "
                  "mL, FCFA)."),
                 ("Additionner cm et m directement.",
                  "Adding cm and m directly.",
                  "Tout convertir dans la même unité AVANT le "
                  "calcul.")]),
    "M8": dict(
        matos=["Boulier du maître (géant)", "Boulier 1:4 par élève",
               "Chrono", "Ardoises"],
        moves=[("Perles : écouter SANS écrire, poser mentalement.",
                "Listen WITHOUT writing, set mentally."),
               ("Perles : « deux cents fois sept » — je pose 1 400.",
                "« Two hundred times seven » — set 1 400."),
               ("Perles : écrire, puis refaire dans la tête (anzan).",
                "Write, then redo in the head (anzan).")],
        phases=[("8 min", 8, "Rituel d'écoute · Listening ritual",
                 "Perles : item lu 2 fois — montre · écris · tête."),
                ("12 min", 12, "Dictée de nombres à 4 chiffres · "
                 "4-digit dictation",
                 "Perles : poser tige par tige pendant l'écoute."),
                ("6 min", 6, "Calculs entendus ×/÷ · Heard ×/÷ "
                 "calculations",
                 "Perles : « 200 fois 7 » — calculer au boulier, "
                 "écrire 1 400."),
                ("9 min", 9, "Anzan yeux fermés · Anzan, eyes closed",
                 "Perles : cache le boulier — l'image reste dans la "
                 "tête."),
                ("7 min", 7, "Problèmes énoncés à l'oral · Oral word "
                 "problems",
                 "Perles : réécouter la question avant de calculer."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check "
                 "or scored test",
                 "Perles : cocher ; l'éval S23 se montre au "
                 "boulier.")],
        erreurs=[("Écrire pendant l'écoute (boulier quitté).",
                  "Writing while listening (abacus dropped).",
                  "Étape 1 : montrez — étape 2 : écrivez."),
                 ("Poser 9 507 sur 3 tiges seulement.",
                  "9 507 set on only 3 rods.",
                  "Compter les chiffres entendus = nombre de tiges."),
                 ("Réponse dite avant la fin de l'item.",
                  "Answer called out too early.",
                  "Signal « montre » : tous en même temps.")]),
    "M9": dict(
        matos=["Cartes problèmes", "Objets à partager", "Boulier 1:4",
               "Ardoises"],
        moves=[("Perles : lis, schématise des boîtes, pose, écris.",
                "Read, sketch boxes, work on the abacus, write."),
               ("Perles : × quand les boîtes sont égales, ÷ pour "
                "partager.",
                "× for equal boxes, ÷ to share."),
               ("Perles : 2 étapes — une étape à la fois, au boulier.",
                "Two steps — one at a time, on the abacus.")],
        phases=[("8 min", 8, "Problème modèle en 4 temps · Model "
                 "problem, 4 steps",
                 "Perles : lire · boîtes · boulier · phrase réponse."),
                ("12 min", 12, "Entraînement aux 4 opérations · "
                 "All-4-operations practise",
                 "Perles : montrer 250 × 6 = 1 500 au boulier."),
                ("6 min", 6, "Calcul de tête lié · Linked mental "
                 "maths",
                 "Perles : les mental reflètent le problème du jour."),
                ("9 min", 9, "Dictée : calculs des problèmes · "
                 "Dictation",
                 "Perles : les items = les calculs du problème "
                 "modèle."),
                ("7 min", 7, "Problèmes à 2 étapes · Two-step "
                 "problems",
                 "Perles : étape 1 notée sur l'ardoise, puis étape "
                 "2."),
                ("3 min", 3, "Évaluation de fin de module · End-of-"
                 "module test",
                 "Perles : /8 noté — tout se montre au boulier.")],
        erreurs=[("Répondre sans relire la question.",
                  "Answering without re-reading the question.",
                  "« Combien… ? » ou « par… ? » — entourer la "
                  "question."),
                 ("Additionner au lieu de multiplier.",
                  "Adding instead of multiplying.",
                  "Boîtes égales · × ; boîtes inégales · +."),
                 ("Étape 2 calculée avant l'étape 1.",
                  "Step 2 computed before step 1.",
                  "Une étape à la fois : écrire le résultat "
                  "d'étape.")]),
    "M10": dict(
        matos=["Tableaux affichés", "Graphiques à barres", "Boulier 1:4",
               "Ardoises"],
        moves=[("Perles : une ligne = un jour ; une barre = une "
                "valeur.",
                "One row = one day; one bar = one value."),
               ("Perles : les totaux se calculent au boulier : 25 + 40 "
                "= 65.",
                "Totals are computed on the abacus: 25 + 40 = 65."),
               ("Perles : différence = soustraction : 45 − 25 = 20.",
                "Difference = subtraction: 45 − 25 = 20.")],
        phases=[("8 min", 8, "Lire un tableau · Reading a table",
                 "Perles : lire la ligne du jour, pointer la "
                 "colonne."),
                ("12 min", 12, "Lire un graphique à barres · Reading "
                 "a bar graph",
                 "Perles : la barre la plus haute = le plus grand "
                 "nombre."),
                ("6 min", 6, "Totaux et différences · Totals and "
                 "differences",
                 "Perles : 25+30+20+45 = 120 — addition au boulier."),
                ("9 min", 9, "Dictée : données et calculs · Data "
                 "dictation",
                 "Perles : « 120 plus 150 » — poser, écrire 270."),
                ("7 min", 7, "Problèmes de données · Data problems",
                 "Perles : lire, calculer au boulier, répondre avec "
                 "les mots du tableau."),
                ("3 min", 3, "Évaluation de fin de module · End-of-"
                 "module test",
                 "Perles : /8 noté — lecture + calcul au boulier.")],
        erreurs=[("Lire la mauvaise ligne ou colonne.",
                  "Reading the wrong row or column.",
                  "Pointer la ligne ET la colonne avant de lire le "
                  "nombre."),
                 ("Comparer les barres à l'œil sans calculer.",
                  "Comparing bars by eye without computing.",
                  "La différence se calcule : 45 − 25 = 20 au "
                  "boulier."),
                 ("Répondre sans unité ni phrase.",
                  "Answering without unit or sentence.",
                  "Répondre avec les mots du tableau : « 65 "
                  "fruits ».")]),
    "M11": dict(
        matos=["Tout le matériel de l'année", "Bouliers 6 tiges",
               "Fiches bilan", "Chrono"],
        moves=[("Perles : revoir chaque geste — C5, C10, produits "
                "partiels, warizan.",
                "Revisit every move — C5, C10, partial products, "
                "warizan."),
               ("Perles : fractions = partages équitables ÷ ; données "
                "= lire puis calculer.",
                "Fractions = equal shares ÷; data = read, then "
                "compute."),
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
                 "Perles : mélange ×, ÷, +, −, fractions et "
                 "données."),
                ("7 min", 7, "Problèmes de révision · Review "
                 "problems",
                 "Perles : choisir la technique avant de calculer."),
                ("3 min", 3, "Évaluation notée · Scored assessment",
                 "Perles : /8 noté — bilan final en S35.")],
        erreurs=[("Mélanger les techniques (C10 pour un ×).",
                  "Mixing techniques (C10 for a ×).",
                  "Nommer la technique AVANT de calculer."),
                 ("Vérification sautée.",
                  "Check skipped.",
                  "L'opération inverse : ÷ pour vérifier ×, − pour "
                  "vérifier +."),
                 ("Bilan : réponses sans unité.",
                  "Final test: answers without units.",
                  "L'unité fait partie de la phrase réponse.")]),
}

# ---------------------------------------------------------------- objectifs par séance
OBJ = {
    1: ("Read and set 3-digit numbers; revise the × tables 2–9 on the "
        "abacus.", "Lire et poser des nombres à 3 chiffres ; réviser "
        "les tables de ×2 à ×9.", "DIRECT · amis de 5/10 · tables ×2–9"),
    2: ("Add and subtract with friends of 5 and 10; first « Je fais le "
        "point ».", "Additionner et soustraire avec les amis de 5 et "
        "de 10 ; premier « Je fais le point ».", "C5 · C10 · échange"),
    3: ("Read, say and set numbers up to 100 000 on the 5-rod abacus.",
        "Lire, dire et poser les nombres jusqu'à 100 000 sur le "
        "boulier à 5 tiges.", "lecture dizaines de mille"),
    4: ("Decompose large numbers: ten-thousands to ones — set and read "
        "back.", "Décomposer les grands nombres : dizaines de mille "
        "aux unités — poser et relire.", "décomposition · valeur des "
        "chiffres"),
    5: ("Self-check: read, decompose and compute with large numbers.",
        "Bilan : lire, décomposer et calculer avec les grands "
        "nombres.", "DIRECT + C5 + C10"),
    6: ("Share equally: ÷ means fair shares — 45 ÷ 5 gives 5 equal "
        "groups.", "Partager équitablement : ÷ = parts égales — "
        "45 ÷ 5 donne 5 groupes égaux.", "partage 1 perle par groupe"),
    7: ("Use the × table to divide: 63 ÷ 9 = 7 because 9 × 7 = 63.",
        "Diviser avec la table de × : 63 ÷ 9 = 7 car 9 × 7 = 63.",
        "table du diviseur"),
    8: ("Self-check: share and group, ÷ meaning.", "Bilan : partager "
        "et groupement, le sens de ÷.", "partage + groupement"),
    9: ("Recite and use the ÷ facts 2–5 on the abacus.", "Réciter et "
        "utiliser les tables de ÷2 à ÷5 au boulier.", "tables ÷2–5"),
    10: ("Recite and use the ÷ facts 6–9 on the abacus.", "Réciter et "
         "utiliser les tables de ÷6 à ÷9 au boulier.", "tables ÷6–9"),
    11: ("Self-check: ÷ facts 2–9, grouping and sharing.", "Bilan : "
         "tables de ÷2 à ÷9, groupement et partage.", "tables ÷2–9"),
    12: ("Multiply 3-digit × 1-digit in partial products: hundreds, "
         "tens, ones.", "Multiplier 3 chiffres × 1 chiffre en "
         "produits partiels : centaines, dizaines, unités.",
         "produits partiels ×2–9"),
    13: ("Keep the zero on its rod: 305 × 4 = 1 220.", "Le zéro reste "
         "sur sa tige : 305 × 4 = 1 220.", "produits partiels, zéro"),
    14: ("Self-check: written × in partial products.", "Bilan : la "
         "multiplication posée en produits partiels.",
         "produits partiels"),
    15: ("Written division 2-digit ÷ 1-digit with the warizan layout.",
         "Division posée 2 chiffres ÷ 1 chiffre avec la méthode "
         "warizan.", "warizan : chercher · barrer · poser"),
    16: ("Written division 3-digit ÷ 1-digit, remainders kept small.",
         "Division posée 3 chiffres ÷ 1 chiffre, restes plus petits "
         "que le diviseur.", "warizan · reste"),
    17: ("Self-check: written ÷ and its × check.", "Bilan : la "
         "division posée et sa vérification par ×.", "warizan + ×"),
    18: ("Add large numbers rod by rod: DIRECT when beads are free.",
         "Additionner les grands nombres tige par tige : DIRECT quand "
         "les perles sont libres.", "DIRECT · C10"),
    19: ("Carry and borrow: the left rod receives 1 (C10).", "Retenues "
         "et emprunts : la tige de gauche reçoit 1 (C10).",
         "C10 des deux côtés"),
    20: ("Self-check: + and − large numbers.", "Bilan : + et − sur les "
         "grands nombres.", "DIRECT + C5 + C10"),
    21: ("Listen to numbers, set them, write them — 3 and 4 digits.",
         "Écouter des nombres, les poser, les écrire — 3 et 4 "
         "chiffres.", "anzan nombres"),
    22: ("Listen to × and ÷ calculations: compute on the abacus, "
         "write.", "Écouter des calculs × et ÷ : calculer au boulier, "
         "écrire.", "anzan ×/÷"),
    23: ("Self-check: listening, mental image (anzan).", "Bilan : "
         "l'écoute et l'image mentale (anzan).", "anzan"),
    24: ("Multiplicative problems: read, sketch boxes, work on the "
         "abacus, write the sentence.", "Problèmes multiplicatifs : "
         "lire, schématiser en boîtes, poser au boulier, écrire la "
         "phrase.", "lis · schématise · pose · écris"),
    25: ("Two-step problems: one step at a time, on the abacus.",
         "Problèmes à 2 étapes : une étape à la fois, au boulier.",
         "× ou ÷ d'abord, puis + ou −"),
    26: ("Module test: × and ÷ problems, /8.", "Évaluation de module : "
         "problèmes × et ÷, notée /8.", "les 4 temps du problème"),
    27: ("A fraction is an equal share: 1/3 of 12 = 12 ÷ 3.",
         "Une fraction est un partage équitable : 1/3 de 12 = 12 ÷ 3.",
         "partage équitable ÷"),
    28: ("Equivalent fractions: multiply top and bottom by the same "
         "number.", "Fractions équivalentes : multiplier en haut et en "
         "bas par le même nombre.", "1/2 = 2/4"),
    29: ("Module test: fractions, /8.", "Évaluation de module : les "
         "fractions, notée /8.", "partages + équivalences"),
    30: ("Review × and ÷: partial products and the divisor's table.",
         "Réviser × et ÷ : produits partiels et table du diviseur.",
         "produits partiels · tables"),
    31: ("Review + and − large numbers: DIRECT, C5, C10.", "Réviser + "
         "et − sur les grands nombres : DIRECT, C5, C10.",
         "DIRECT · C5 · C10"),
    32: ("Review fractions: equal shares and equivalences.", "Réviser "
         "les fractions : partages équitables et équivalences.",
         "1/2 = 2/4"),
    33: ("Review check-up: ×, ÷, +, − together, /8.", "Bilan de "
         "révision : ×, ÷, +, − ensemble, noté /8.", "tout mélangé"),
    34: ("Final listening: numbers and calculations on the abacus.",
         "Dictée finale : nombres et calculs au boulier.",
         "anzan · tout"),
    35: ("Final review: set, compute, check — /8.", "Bilan final : "
         "poser, calculer, vérifier — noté /8.", "tout l'année"),
}

OBJ = {
    1: ("Read and set 4-digit numbers; revise × and ÷ on the abacus.",
        "Lire et poser des nombres à 4 chiffres ; réviser × et ÷ au "
        "boulier.", "tables ×2–9 · table du diviseur"),
    2: ("Add and subtract with friends of 5 and 10; first « Je fais le "
        "point ».", "Additionner et soustraire avec les amis de 5 et "
        "de 10 ; premier « Je fais le point ».", "C5 · C10 · échange"),
    3: ("Read, say and set numbers up to 999 999 on the 6-rod abacus.",
        "Lire, dire et poser les nombres jusqu'à 999 999 sur le "
        "boulier à 6 tiges.", "lecture centaines de mille"),
    4: ("Decompose large numbers: hundred-thousands to ones — set and "
        "read back.", "Décomposer les grands nombres : centaines de "
        "mille aux unités — poser et relire.", "décomposition · valeur "
        "des chiffres"),
    5: ("Self-check: read, decompose and compute with large numbers.",
        "Bilan : lire, décomposer et calculer avec les grands "
        "nombres.", "DIRECT + C5 + C10"),
    6: ("Multiply 2-digit × 2-digit in partial products: 24 × 12.",
        "Multiplier 2 chiffres × 2 chiffres en produits partiels : "
        "24 × 12.", "produits partiels ×2×2"),
    7: ("Keep partial products aligned when zeros appear: 250 × 6.",
        "Garder les produits partiels alignés quand des zéros "
        "apparaissent : 250 × 6.", "produits partiels · zéro"),
    8: ("Self-check: written ×2×2 in partial products.",
        "Bilan : la multiplication ×2×2 en produits partiels.",
        "produits partiels ×2×2"),
    9: ("Written division 2-digit ÷ 1-digit with the warizan layout.",
        "Division posée 2 chiffres ÷ 1 chiffre avec la méthode "
        "warizan.", "warizan : chercher · barrer · poser"),
    10: ("Written division with remainders: what stays is the rest.",
         "Division posée avec reste : ce qui demeure est le reste.",
         "warizan · reste"),
    11: ("Self-check: written ÷, remainders and the × check.",
         "Bilan : la division posée, les restes et la vérification "
         "par ×.", "warizan + ×"),
    12: ("Add large numbers rod by rod on the 6-rod abacus: DIRECT.",
         "Additionner les grands nombres tige par tige sur le boulier "
         "à 6 tiges : DIRECT.", "DIRECT · C10"),
    13: ("Carry and borrow: the left rod receives 1 (C10).",
         "Retenues et emprunts : la tige de gauche reçoit 1 (C10).",
         "C10 des deux côtés"),
    14: ("Self-check: + and − large numbers.", "Bilan : + et − sur "
         "les grands nombres.", "DIRECT + C5 + C10"),
    15: ("A fraction of a whole: 1/6 of 24 = 24 ÷ 6 = 4.",
         "La fraction d'un tout : 1/6 de 24 = 24 ÷ 6 = 4.",
         "partage équitable ÷"),
    16: ("Add and subtract like fractions: same denominator stays.",
         "Additionner et soustraire des fractions de même "
         "dénominateur.", "dénominateur constant"),
    17: ("Self-check: fractions of a whole, + and −.", "Bilan : "
         "fractions d'un tout, + et −.", "dessin + ÷"),
    18: ("Length and perimeter: convert, then add on the abacus.",
         "Longueurs et périmètre : convertir, puis additionner au "
         "boulier.", "×10 ×100 · somme des côtés"),
    19: ("Mass, capacity and FCFA money: totals on the abacus.",
         "Masses, contenances et monnaie FCFA : totaux au boulier.",
         "DIRECT · C10 · unités"),
    20: ("Self-check: measures and money.", "Bilan : mesures et "
         "monnaie.", "unités · +/−"),
    21: ("Listen to numbers, set them, write them — 4 digits.",
         "Écouter des nombres, les poser, les écrire — 4 chiffres.",
         "anzan nombres"),
    22: ("Listen to × and ÷ calculations: compute on the abacus.",
         "Écouter des calculs × et ÷ : calculer au boulier.",
         "anzan ×/÷"),
    23: ("Self-check: listening, mental image (anzan).", "Bilan : "
         "l'écoute et l'image mentale (anzan).", "anzan"),
    24: ("All-4-operation problems: read, sketch, work, write.",
         "Problèmes aux 4 opérations : lire, schématiser, poser, "
         "écrire.", "lis · schématise · pose · écris"),
    25: ("Two-step problems: one step at a time, on the abacus.",
         "Problèmes à 2 étapes : une étape à la fois, au boulier.",
         "× ou ÷ d'abord, puis + ou −"),
    26: ("Module test: 4-operation problems, /8.",
         "Évaluation de module : problèmes aux 4 opérations, notée "
         "/8.", "les 4 temps du problème"),
    27: ("Read a table: one row = one day; totals on the abacus.",
         "Lire un tableau : une ligne = un jour ; totaux au boulier.",
         "ligne · colonne · totaux"),
    28: ("Read a bar graph: the tallest bar is the biggest number.",
         "Lire un graphique à barres : la barre la plus haute est le "
         "plus grand nombre.", "barres · différences"),
    29: ("Module test: tables and graphs, /8.",
         "Évaluation de module : tableaux et graphiques, notée /8.",
         "lecture + calcul"),
    30: ("Review × and ÷: partial products and the divisor's table.",
         "Réviser × et ÷ : produits partiels et table du diviseur.",
         "produits partiels · tables"),
    31: ("Review + and − large numbers: DIRECT, C5, C10.",
         "Réviser + et − sur les grands nombres : DIRECT, C5, C10.",
         "DIRECT · C5 · C10"),
    32: ("Review fractions and data: shares, bars and totals.",
         "Réviser fractions et données : partages, barres et totaux.",
         "1/2 = 2/4 · barres"),
    33: ("Review check-up: ×, ÷, +, −, fractions and data, /8.",
         "Bilan de révision : ×, ÷, +, −, fractions et données, "
         "noté /8.", "tout mélangé"),
    34: ("Final listening: numbers and calculations on the abacus.",
         "Dictée finale : nombres et calculs au boulier.",
         "anzan · tout"),
    35: ("Final review: set, compute, check — /8.", "Bilan final : "
         "poser, calculer, vérifier — noté /8.", "tout l'année"),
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
def geste_val(sp):
    if "demo_m9" in sp:
        d = sp["demo_m9"]
        cap = f"{d[5]} {d[6]}" + (f"  ;  {d[7]} {d[8]}" if d[7] else "")
        return d[9], cap
    if "demo_pm" in sp:
        a, op, res = sp["demo_pm"][0], sp["demo_pm"][1], sp["demo_pm"][2]
        return res, f"{fmt(a)} {op} = {fmt(res)}"
    if "demo_ec" in sp:
        return sp["demo_ec"][0], f"{sp['demo_ec'][1]} = {sp['demo_ec'][0]}"
    if "demo_bar1" in sp:
        return 8, "3/8 + 2/8 = 5/8 : le dénominateur reste 8"
    if sp.get("demo_m10", {}).get("kind") == "table":
        return 65, "Lundi : 25 + 40 = 65"
    if sp.get("demo_m10", {}).get("kind") == "bars":
        return 45, "La barre la plus haute : mercredi, 45"
    if sp.get("demo_m10", {}).get("kind") == "recap" and sp.get("eval"):
        lbl, ans = sp["eval"][0]
        return ans, f"{lbl} = {fmt(ans)}"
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
    if "frac" in sp.get("p1", {}):
        lbl, val = sp["p1"]["rows"][0]
        return val, f"{lbl} {fmt(val)}"
    if sp.get("eval"):
        lbl, ans = sp["eval"][0]
        return ans, f"{lbl} = {fmt(ans)}"
    lbl, ans = sp["mental"][0], sp["ans_c"][0]
    return ans, f"{lbl} = {fmt(ans)}"


def geste_affiche(sp):
    val, cap = geste_val(sp)
    assert 0 <= val <= 999999, val
    tiges = 6 if val >= 10000 else 4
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
         "Abacus · Manuel de l'enseignant · CM2 — AICB · Oak "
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
    text(c, x0 + sb_w / 2, y_sor - 3.8 * mm, cap, "Nunito-Bold", 9.5,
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
        a_s = fmt(a) if isinstance(a, int) else str(a)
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
            return fmt(v) if isinstance(v, int) else str(v)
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
         "FR (provisoire) : cycle 3 CM2, adaptations de l'arrêté du 22 "
         "octobre 2024 (BO n°41) — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : IB MYP 1 — Mathematics (Year 1) — "
         f"{sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"CM2_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CM2 · Manuel S{S} — {sp['titre'][0]} "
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
