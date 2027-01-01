#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
5e — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 8 tiges, déroulé minuté 45 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 6 builders de séances 5e
(page_gauche/page_droite avec corrige=True), en miroir du livre.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_5e_m1m2 as m12
import build_5e_m3m4 as m34
import build_5e_m5m6 as m45
import build_5e_m7m8 as m67
import build_5e_m9m10 as m89
import build_5e_m10m11 as m1011
from build_5e_m1m2 import fmt, W, H
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "5e")
NIV = 9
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
        moves=[("Perles : 3 467 000 — 7 tiges, je lis de gauche à "
                "droite.", "3 467 000 — 7 rods, read left to right."),
               ("Perles : 0,35 + 0,65 = 1 — montre 35 + 65 = 100.",
                "0.35 + 0.65 = 1 — show 35 + 65 = 100."),
               ("Perles : 9 + 4 = +10 − 1 = 13 — la dizaine part au "
                "voisin.", "9 + 4 = +10 − 1 = 13 — the ten goes next "
                "door.")],
        phases=[("8 min", 8, "Révision : poser et lire les grands "
                 "nombres · Reading review",
                 "Perles : poser 3 467 000 puis 4 070 300 — dire "
                 "chaque tige."),
                ("12 min", 12, "Calculs × et ÷ au boulier · × and ÷ "
                 "on the abacus",
                 "Perles : 3467 × 2 en DIRECT ; 846 ÷ 2 tige par "
                 "tige."),
                ("6 min", 6, "Compléments à 1 · Complements to 1",
                 "Perles : 0,35 + 0,65 — montre 35 + 65 = 100."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris, "
                 "refais dans la tête."),
                ("7 min", 7, "Problèmes × et ÷ · × and ÷ problems",
                 "Perles : boîtes égales · × ; compléter à 1."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : amis des dixièmes 0,5 + 0,5 = 1.")],
        erreurs=[("Lecture : sauter une tige vide.",
                  "Skipping an empty rod while reading.",
                  "Une tige = un rang : pointer chaque tige en "
                  "lisant."),
                 ("0,35 + 0,65 posé sans les centièmes.",
                  "Setting 0,35 without the hundredths.",
                  "Le boulier compte en centièmes : 35 et 65 font "
                  "100."),
                 ("Complément : répondre 0,75 pour 0,35.",
                  "Answering 0,75 for 0,35.",
                  "Dessine la barre : 35 centièmes pleins, 65 "
                  "vides.")]),
    "M2": dict(
        matos=["Bouliers 8 tiges", "Étiquettes Dm C D U", "Tableau",
               "Cartes nombres"],
        moves=[("Perles : 8 tiges — la 8e tige compte les dizaines "
                "de millions.",
                "8 rods — the 8th rod counts tens of millions."),
               ("Perles : 34 670 370 — 3 DM, 4 M, 6 Cm, 7 Dm.",
                "34 670 370 — 3 ten-millions, 4 millions, 6 "
                "hundred-thousands."),
               ("Perles : décomposer = lire tige par tige.",
                "Decompose = read rod by rod.")],
        phases=[("8 min", 8, "La nouvelle tige : dizaines de millions "
                 "· The new rod",
                 "Perles : poser 10 000 000 puis 34 670 370 — "
                 "compter les 8 tiges."),
                ("12 min", 12, "Lecture et décompositions · Reading "
                 "and decomposing",
                 "Perles : 34 670 370 = 30 000 000 + 4 000 000 + "
                 "670 370."),
                ("6 min", 6, "Valeur des chiffres · Place value",
                 "Perles : « Que vaut le 4 ? » — pointer la tige."),
                ("9 min", 9, "Dictée jusqu'à 99 999 999 · Dictation",
                 "Perles : lire 2 fois, poser, écrire, vérifier tige "
                 "par tige."),
                ("7 min", 7, "Comparaisons et problèmes · Compare "
                 "and solve",
                 "Perles : comparer la tige de gauche d'abord."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : compter de 10 000 000 en 10 000 000.")],
        erreurs=[("8 tiges : oublier la 8e tige.",
                  "Forgetting the 8th rod.",
                  "Compter les tiges à voix haute avant de poser."),
                 ("Lecture : sauter une tige vide.",
                  "Skipping an empty rod while reading.",
                  "Une tige = un rang : pointer chaque tige."),
                 ("Décomposition : mélanger Cm et Dm.",
                  "Mixing hundred-thousands and ten-thousands.",
                  "Étiquettes Dm C D U sous les tiges.")]),
    "M3": dict(
        matos=["Bouliers 8 tiges", "Cartes tables de ×", "Tableau",
               "Ardoises"],
        moves=[("Perles : la table du diviseur pilote chaque tige.",
                "The divisor's table drives every rod."),
               ("Perles : 96 000 000 ÷ 32 = 3 000 000 — 32 × 3 = 96.",
                "96 000 000 ÷ 32 = 3 000 000 — 32 × 3 = 96."),
               ("Perles : vérifier par × : 12 000 012 × 8.",
                "Check by ×: 12 000 012 × 8.")],
        phases=[("8 min", 8, "Warizan sur les grands nombres · "
                 "Warizan on large numbers",
                 "Perles : 34 670 370 ÷ 5, tige par tige depuis la "
                 "gauche."),
                ("12 min", 12, "÷ par 2 chiffres · ÷ by 2 digits",
                 "Perles : 96 000 000 ÷ 32 — la table de 32 pose 3."),
                ("6 min", 6, "Vérification par × · Check by ×",
                 "Perles : refaire la × pour démasquer la ÷."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes de partage · Sharing problems",
                 "Perles : 96 000 096 perles en 8 boîtes."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : zéro reste sur sa tige — ne rien "
                 "déplacer.")],
        erreurs=[("Oublier le zéro du quotient.",
                  "Forgetting a zero in the quotient.",
                  "Une tige vide = un zéro : pointer avant de "
                  "continuer."),
                 ("÷ 2 chiffres : prendre la mauvaise table.",
                  "Wrong table for ÷ by 2 digits.",
                  "Réciter la table du diviseur avant de poser."),
                 ("Vérification × négligée.",
                  "Skipping the × check.",
                  "La × démasque la ÷ : toujours refaire le calcul "
                  "inverse.")]),
    "M4": dict(
        matos=["Bouliers 8 tiges", "Cartes produits partiels",
               "Tableau", "Ardoises"],
        moves=[("Perles : 346 × 27 = 346 × 20, puis 346 × 7.",
                "346 × 27 = 346 × 20, then 346 × 7."),
               ("Perles : les deux produits partiels s'ajoutent.",
                "The two partial products add up."),
               ("Perles : 2 345 × 36 — mêmes gestes, 4 chiffres.",
                "2 345 × 36 — same moves, 4 digits.")],
        phases=[("8 min", 8, "Produits partiels ×3×2 · Partial "
                 "products",
                 "Perles : 346 × 20 d'abord — chaque perle monte."),
                ("12 min", 12, "×4×2 au boulier · ×4×2 on the abacus",
                 "Perles : 2 345 × 30, puis 2 345 × 6, puis "
                 "j'ajoute."),
                ("6 min", 6, "Estimation et vérification · Estimate "
                 "and check",
                 "Perles : arrondir, vérifier l'ordre de grandeur."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes de paquets · Pack problems",
                 "Perles : 346 paquets de 27 cartes."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : aligner les tiges avant d'ajouter.")],
        erreurs=[("Ajouter les produits partiels sur la mauvaise "
                  "tige.",
                  "Adding partial products on the wrong rod.",
                  "Le 2e produit démarre une tige à gauche."),
                 ("Oublier le 2e produit (les unités).",
                  "Forgetting the second product.",
                  "Deux étapes = deux gestes : × les dizaines, × "
                  "les unités."),
                 ("Report non transmis au voisin.",
                  "Carry not passed to the neighbour.",
                  "Le report part à gauche, comme + 10.")]),
    "M5": dict(
        matos=["Bouliers 8 tiges", "Droite graduée murale",
               "Cartes relatifs", "Ardoises"],
        moves=[("Perles : le signe donne la direction, la distance "
                "le pas.",
                "The sign gives the direction, the distance the "
                "step."),
               ("Perles : −12 + 20 — 20 − 12 = 8, à droite de zéro.",
                "−12 + 20 — 20 − 12 = 8, right of zero."),
               ("Perles : |−24| = 24 pas jusqu'à zéro.",
                "|−24| = 24 steps to zero.")],
        phases=[("8 min", 8, "Marcher sur la droite · Walk the line",
                 "Perles : partir de −12, avancer de 20 — dire le "
                 "bilan."),
                ("12 min", 12, "Sommes de relatifs · Adding signed "
                 "numbers",
                 "Perles : traverser zéro sans erreur."),
                ("6 min", 6, "|x| et opposé · |x| and opposites",
                 "Perles : compter les pas jusqu'à zéro."),
                ("9 min", 9, "Dictée de relatifs · Signed dictation",
                 "Perles : « moins douze » — 12 à gauche de zéro."),
                ("7 min", 7, "Problèmes (températures, ascenseurs) · "
                 "Word problems",
                 "Perles : chaque étape = un mouvement sur la "
                 "droite."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : le signe du plus fort décide.")],
        erreurs=[("Confondre −16 et |−16|.",
                  "Confusing −16 and |−16|.",
                  "|x| = distance : toujours positif."),
                 ("Traverser zéro : garder le mauvais signe.",
                  "Keeping the wrong sign across zero.",
                  "Soustraire les distances, puis choisir le "
                  "signe."),
                 ("Oublier l'unité (°C, m, points).",
                  "Forgetting the unit.",
                  "Répondre « +8 °C », pas « 8 ».")]),
    "M6": dict(
        matos=["Bouliers 8 tiges", "Barres de fractions",
               "Cartes fractions", "Ardoises"],
        moves=[("Perles : même dénominateur — j'ajoute les "
                "numérateurs.",
                "Same denominator — add the numerators."),
               ("Perles : 1/4 de 12 = 12 ÷ 4 = 3.",
                "1/4 of 12 = 12 ÷ 4 = 3."),
               ("Perles : 3/4 de 12 — ÷ 4, puis × 3.",
                "3/4 of 12 — ÷ 4, then × 3.")],
        phases=[("8 min", 8, "Ajouter des fractions · Adding "
                 "fractions",
                 "Perles : dessiner la barre 3/8 + 2/8 = 5/8."),
                ("12 min", 12, "Fraction d'un nombre · Fraction of a "
                 "number",
                 "Perles : 12 ÷ 4 = 3 — partager en groupes égaux."),
                ("6 min", 6, "Fractions et décimaux · Fractions and "
                 "decimals",
                 "Perles : 1/2 = 0,5 — montre 50 sur la tige."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes de partage · Sharing problems",
                 "Perles : 12 mangues en 4 paniers égaux."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : compléter à 1 — amis des fractions.")],
        erreurs=[("Ajouter les dénominateurs.",
                  "Adding the denominators.",
                  "Le dénominateur ne change pas : dessine la "
                  "barre."),
                 ("Fraction d'un nombre : × avant ÷.",
                  "Multiplying before dividing.",
                  "÷ le dénominateur d'abord, × le numérateur."),
                 ("Confondre 1/2 et 1/4.",
                  "Confusing 1/2 and 1/4.",
                  "Partager en 2 ou en 4 : compter les groupes.")]),
    "M7": dict(
        matos=["Bouliers 8 tiges", "Cartes ×10 ×100 ×1000",
               "Tableau", "Ardoises"],
        moves=[("Perles : ×10 — chaque perle monte d'une tige.",
                "×10 — every bead moves one rod up."),
               ("Perles : 0,35 × 100 = 35 — la virgule saute.",
                "0.35 × 100 = 35 — the comma jumps."),
               ("Perles : vérifier au boulier, tige par tige.",
                "Check on the abacus, rod by rod.")],
        phases=[("8 min", 8, "×10, ×100, ×1000 sur les entiers · "
                 "Whole numbers",
                 "Perles : 346 × 100 — deux zéros de plus."),
                ("12 min", 12, "× sur les décimaux · Multiplying "
                 "decimals",
                 "Perles : 0,35 × 10 = 3,5 — décale la virgule."),
                ("6 min", 6, "Zéros et virgule · Zeros and comma",
                 "Perles : compter les crans de virgule."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes (cartons, liasses) · Word "
                 "problems",
                 "Perles : 24 cartons de 100 crayons."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : les chiffres restent, la virgule "
                 "voyage.")],
        erreurs=[("Ajouter un mauvais nombre de zéros.",
                  "Adding the wrong number of zeros.",
                  "×100 = deux zéros : les compter à voix haute."),
                 ("Décaler la virgule du mauvais côté.",
                  "Shifting the comma the wrong way.",
                  "× fait grandir : la virgule part à droite."),
                 ("Perdre un zéro du décimal.",
                  "Losing a zero of the decimal.",
                  "0,05 × 100 = 5 : les chiffres restent.")]),
    "M8": dict(
        matos=["Bouliers 8 tiges", "Ardoises", "Chrono",
               "Cartes nombres"],
        moves=[("Perles : j'entends, je pose, le boulier lit.",
                "I listen, I set, the abacus reads."),
               ("Perles : une tige, un chiffre — 34 670 370.",
                "One rod, one digit — 34 670 370."),
               ("Perles : amis des centièmes — 0,35 + 0,65 = 1.",
                "Hundredths friends — 0.35 + 0.65 = 1.")],
        phases=[("8 min", 8, "Dictée de grands nombres · Large "
                 "number dictation",
                 "Perles : chaque item lu 2 fois — pose tige par "
                 "tige."),
                ("12 min", 12, "Dictée de décimaux · Decimal "
                 "dictation",
                 "Perles : « zéro virgule cinq » — montre 50."),
                ("6 min", 6, "Calculs d'écoute · Listening "
                 "calculations",
                 "Perles : 340 000 puis + 25 000 — le boulier "
                 "calcule."),
                ("9 min", 9, "Anzan : cache le boulier · Hide the "
                 "abacus",
                 "Perles : refaire le calcul les yeux fermés."),
                ("7 min", 7, "Problèmes oraux · Oral problems",
                 "Perles : liasses de 100 000 FCFA."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : relire chaque tige pour vérifier.")],
        erreurs=[("Poser en avançant trop vite.",
                  "Setting the number too fast.",
                  "Attendre la 2e lecture avant de bouger les "
                  "perles."),
                 ("Oublier la virgule du décimal dicté.",
                  "Forgetting the comma of the decimal.",
                  "Répéter « virgule » en posant les tiges."),
                 ("Additionner sans terminer la pose.",
                  "Adding before finishing the set.",
                  "Pose d'abord, calcule ensuite.")]),
    "M9": dict(
        matos=["Bouliers 8 tiges", "Cartes problèmes", "Tableau",
               "Ardoises"],
        moves=[("Perles : un problème = deux étapes.",
                "A problem = two steps."),
               ("Perles : 45 × 24 = 1 080, puis − 300 = 780.",
                "45 × 24 = 1 080, then − 300 = 780."),
               ("Perles : règle de trois — ÷ 3, puis × 5.",
                "Rule of three — ÷ 3, then × 5.")],
        phases=[("8 min", 8, "Problèmes en deux étapes · Two-step "
                 "problems",
                 "Perles : × d'abord, puis − — poser chaque "
                 "étape."),
                ("12 min", 12, "La règle de trois · The rule of "
                 "three",
                 "Perles : 15 000 ÷ 3 = 5 000 le livre, puis × 5."),
                ("6 min", 6, "Prix d'un et parts égales · Unit price "
                 "and shares",
                 "Perles : partager 36 000 en 4 parts."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes mixtes · Mixed problems",
                 "Perles : choisir l'étape avant de calculer."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : vérifier la réponse à la question.")],
        erreurs=[("Répondre à la première étape.",
                  "Answering after the first step.",
                  "Relire la question : que demande-t-on ?"),
                 ("Règle de trois : × avant ÷.",
                  "Multiplying before dividing.",
                  "Le prix d'un d'abord : ÷, puis ×."),
                 ("Oublier l'unité de la réponse.",
                  "Forgetting the unit.",
                  "Répondre avec l'unité : crayons, FCFA, "
                  "perles.")]),
    "M10": dict(
        matos=["Bouliers 8 tiges", "Règle graduée", "Cartes "
               "conversions", "Ardoises"],
        moves=[("Perles : aire = L × l — montre 15.",
                "Area = L × l — show 15."),
               ("Perles : périmètre = 2 × (L + l).",
                "Perimeter = 2 × (L + l)."),
               ("Perles : kg vers g — × 1000.",
                "kg to g — × 1000.")],
        phases=[("8 min", 8, "Aire et périmètre du rectangle · Area "
                 "and perimeter",
                 "Perles : 5 × 3 = 15 d'aire ; 2 × (5 + 3) = 16 de "
                 "tour."),
                ("12 min", 12, "Conversions kg, km, L · Conversions",
                 "Perles : 5 kg = 5 000 g — × 1000 au boulier."),
                ("6 min", 6, "Bonds de 10, 100, 1000 · Jumps of 10, "
                 "100, 1000",
                 "Perles : chaque cran = un zéro."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes de mesures · Measure "
                 "problems",
                 "Perles : sachets de 500 g — 3 × 500."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : garder l'unité dans la réponse.")],
        erreurs=[("Confondre aire et périmètre.",
                  "Confusing area and perimeter.",
                  "Aire = surface (×) ; périmètre = tour (×2)."),
                 ("Conversion : mauvais facteur.",
                  "Wrong conversion factor.",
                  "Réciter : 1 kg = 1 000 g, 1 L = 100 cL, 1 km = "
                  "1 000 m."),
                 ("Réponse sans unité.",
                  "Answer without a unit.",
                  "L'unité fait partie de la réponse.")]),
    "M11": dict(
        matos=["Bouliers 8 tiges", "Fiches bilan", "Tableau",
               "Ardoises"],
        moves=[("Perles : décomposer, warizan, produits partiels.",
                "Decompose, warizan, partial products."),
               ("Perles : amis des centièmes et virgule décalée.",
                "Hundredths friends and shifted comma."),
               ("Perles : tout l'année tient sur 8 tiges.",
                "The whole year fits on 8 rods.")],
        phases=[("8 min", 8, "Révision : grands nombres · Review: "
                 "large numbers",
                 "Perles : décomposer 34 670 370 tige par tige."),
                ("12 min", 12, "Révision : ÷ et × · Review: ÷ and ×",
                 "Perles : 96 000 096 ÷ 8 ; 2 345 × 36."),
                ("6 min", 6, "Révision : décimaux · Review: decimals",
                 "Perles : 0,35 + 0,65 = 1 ; 0,35 × 100 = 35."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("7 min", 7, "Problèmes et mesures · Problems and "
                 "measures",
                 "Perles : règle de trois, aire, conversions."),
                ("3 min", 3, "Bilan noté /8 · Scored check-up",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Mélanger les techniques.",
                  "Mixing up the techniques.",
                  "Nommer la technique avant de calculer."),
                 ("Vérification oubliée.",
                  "Forgetting the check.",
                  "× pour vérifier ÷ ; relire chaque tige."),
                 ("Bilan : répondre sans montrer le boulier.",
                  "Answering without showing the abacus.",
                  "Chaque réponse se montre au boulier.")]),
}

OBJ = {
    1: ("Revise the million rods and ÷; friends of ten in decimals.",
        "Réviser million et ÷ ; amis de dixièmes et centièmes.",
        "DIRECT · warizan · compléments à 1"),
    2: ("Complete decimals to 1: 0,35 + 0,65 = 1 — first self-check.",
        "Compléter les décimaux à 1 : 0,35 + 0,65 = 1 — premier "
        "« Je fais le point ».", "compléments décimaux · éval /8"),
    3: ("Discover the 8th rod: tens of millions, up to 99 999 999.",
        "Découvrir la 8e tige : dizaines de millions, jusqu'à "
        "99 999 999.", "lecture 8 tiges"),
    4: ("Decompose large numbers rod by rod: 34 670 370.",
        "Décomposer les grands nombres tige par tige : 34 670 370.",
        "décomposition · valeur des chiffres"),
    5: ("Self-check: read, decompose and compute large numbers.",
        "Bilan : lire, décomposer et calculer les grands nombres.",
        "DIRECT + décomposition"),
    6: ("Divide large numbers with warizan: 34 670 370 ÷ 5.",
        "Diviser les grands nombres avec warizan : 34 670 370 ÷ 5.",
        "warizan tige par tige"),
    7: ("Divide by 2 digits with the divisor's table: 96 000 000 "
        "÷ 32.",
        "Diviser par 2 chiffres avec la table du diviseur : "
        "96 000 000 ÷ 32.", "table du diviseur"),
    8: ("Self-check: divide and check by multiplying — /8.",
        "Bilan : diviser et vérifier en multipliant — noté /8.",
        "warizan + vérification ×"),
    9: ("Multiply 3×2 in partial products: 346 × 27 = 9 342.",
        "Multiplier 3×2 en produits partiels : 346 × 27 = 9 342.",
        "produits partiels ×3×2"),
    10: ("Multiply 4×2 in partial products: 2 345 × 36 = 84 420.",
         "Multiplier 4×2 en produits partiels : 2 345 × 36 = "
         "84 420.", "produits partiels ×4×2"),
    11: ("Self-check: written multiplication — /8.",
         "Bilan : la multiplication posée — noté /8.",
         "produits partiels + somme"),
    12: ("Add signed numbers on the number line: −12 + 20 = +8.",
         "Additionner les relatifs sur la droite : −12 + 20 = +8.",
         "droite graduée · signe du plus fort"),
    13: ("Absolute value and opposite: |−24| = 24.",
         "Valeur absolue et opposé : |−24| = 24.",
         "distance à zéro"),
    14: ("Self-check: signed numbers, all read from zero — /8.",
         "Bilan : les relatifs, tout se lit depuis zéro — noté /8.",
         "marches + et −"),
    15: ("Add fractions with the same denominator: 3/8 + 2/8 = 5/8.",
         "Ajouter des fractions de même dénominateur : 3/8 + 2/8 = "
         "5/8.", "barres de fractions"),
    16: ("Take a fraction of a number: 1/4 of 12 = 12 ÷ 4 = 3.",
         "Prendre une fraction d'un nombre : 1/4 de 12 = 12 ÷ 4 = 3.",
         "÷ dénominateur · × numérateur"),
    17: ("Self-check: fractions, add and share — /8.",
         "Bilan : les fractions, ajouter et partager — noté /8.",
         "fractions + partages"),
    18: ("Multiply by 10, 100, 1000: 346 × 100 = 34 600.",
         "Multiplier par 10, 100, 1000 : 346 × 100 = 34 600.",
         "bonds à droite"),
    19: ("Multiply decimals: 0,35 × 100 = 35 — shift the comma.",
         "Multiplier les décimaux : 0,35 × 100 = 35 — décale la "
         "virgule.", "virgule décalée"),
    20: ("Self-check: zeros for whole numbers, comma for decimals "
         "— /8.",
         "Bilan : zéros pour les entiers, virgule pour les "
         "décimaux — noté /8.", "bonds + virgule"),
    21: ("Listen and set large numbers: 34 670 370, rod by rod.",
         "Écouter et poser les grands nombres : 34 670 370, tige "
         "par tige.", "j'entends · je pose"),
    22: ("Listen and set decimals: friends make one whole.",
         "Écouter et poser les décimaux : les amis font un entier.",
         "compléments décimaux"),
    23: ("Self-check: listening with large numbers and decimals "
         "— /8.",
         "Bilan : l'écoute avec grands nombres et décimaux — "
         "noté /8.", "anzan · tout"),
    24: ("Two-step problems: 45 × 24 − 300 = 780.",
         "Problèmes en deux étapes : 45 × 24 − 300 = 780.",
         "deux étapes"),
    25: ("Rule of three: unit price first — 15 000 ÷ 3 × 5.",
         "La règle de trois : le prix d'un d'abord — 15 000 ÷ 3 "
         "× 5.", "÷ puis ×"),
    26: ("Self-check: two steps and rule of three — /8.",
         "Bilan : deux étapes et règle de trois — noté /8.",
         "étapes + règle de trois"),
    27: ("Area and perimeter of the rectangle: A = L × l.",
         "Aire et périmètre du rectangle : A = L × l.",
         "A · P rectangle"),
    28: ("Convert units: 5 kg = 5 000 g — × 1000.",
         "Convertir les unités : 5 kg = 5 000 g — × 1000.",
         "kg · g · km · m · L · cL"),
    29: ("Scored check-up: measures and conversions — /8.",
         "Le point noté : mesures et conversions — noté /8.",
         "conversions + A/P"),
    30: ("Review large numbers: decompose, add, subtract.",
         "Réviser les grands nombres : décomposer, additionner, "
         "soustraire.", "lecture + décomposition"),
    31: ("Review ÷ and ×: warizan and partial products.",
         "Réviser ÷ et × : warizan et produits partiels.",
         "warizan + produits partiels"),
    32: ("Review decimals: complements to 1, shifted comma.",
         "Réviser les décimaux : compléments à 1, virgule décalée.",
         "compléments + virgule"),
    33: ("Check-up 1: large numbers, ÷ and × — /8.",
         "Le bilan 1 : grands nombres, ÷ et × — noté /8.",
         "tout mélangé"),
    34: ("Review problems and measures: one step at a time.",
         "Réviser problèmes et mesures : une étape à la fois.",
         "étapes + conversions"),
    35: ("Final review: the whole year on the abacus — /8.",
         "Grande révision : l'année entière au boulier — noté /8.",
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
    1: (3467000, "3 467 000 : 3 millions"),
    2: (100, "0,35 + 0,65 = 1 : 35 + 65 = 100"),
    3: (34670370, "34 670 370 : 3 dizaines de millions"),
    4: (24000350, "24 000 350 : décomposition"),
    5: (34670370, "34 670 370 : le point"),
    6: (34670370, "34 670 370 ÷ 5 = 6 934 074"),
    7: (96000000, "96 000 000 ÷ 32 = 3 000 000"),
    8: (96000096, "96 000 096 ÷ 8 = 12 000 012"),
    9: (9342, "346 × 27 = 9 342"),
    10: (84420, "2 345 × 36 = 84 420"),
    11: (84420, "2 345 × 36 : le point"),
    12: (8, "−12 + 20 = +8 : 8 à droite de zéro"),
    13: (24, "|−24| = 24 : distance à zéro"),
    14: (6, "−24 + 30 = +6"),
    15: (100, "0,35 + 0,65 = 1 : la barre pleine"),
    16: (12, "1/4 de 12 = 3 : partage en 4"),
    17: (9, "3/4 de 12 = 9"),
    18: (34600, "346 × 100 = 34 600"),
    19: (35, "0,35 × 100 = 35"),
    20: (12000, "12 × 1000 = 12 000"),
    21: (34670370, "34 670 370 : j'entends, je pose"),
    22: (100, "0,35 + 0,65 = 1 : amis des centièmes"),
    23: (2500000, "2 500 000 : je pose, je lis"),
    24: (780, "45 × 24 − 300 = 780"),
    25: (25000, "15 000 ÷ 3 × 5 = 25 000"),
    26: (780, "45 × 24 − 300 = 780 : le point"),
    27: (15, "5 × 3 = 15 : aire du rectangle"),
    28: (5000, "5 kg = 5 000 g"),
    29: (5000, "5 kg = 5 000 g : le point"),
    30: (34670370, "34 670 370 : décomposition"),
    31: (12000012, "96 000 096 ÷ 8 = 12 000 012"),
    32: (100, "0,25 + 0,75 = 1"),
    33: (6934074, "34 670 370 ÷ 5 = 6 934 074"),
    34: (15, "5 × 3 = 15 : aire"),
    35: (12000012, "96 000 096 ÷ 8 : l'année entière"),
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
         "Abacus · Manuel de l'enseignant · 5e — AICB · Oak "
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
         "FR (provisoire) : collège 5e, adaptations de l'arrêté du 22 "
         "octobre 2024 (BO n°41) — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : IB MYP 3 — Mathematics (Year 3) — "
         f"{sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"5e_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · 5e · Manuel S{S} — {sp['titre'][0]} "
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
