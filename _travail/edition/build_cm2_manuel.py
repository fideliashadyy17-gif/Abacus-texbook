#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 4 tiges, déroulé minuté 45 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 3 builders CM2 (page_gauche/
page_droite avec corrige=True), en miroir du livre. Technique CM2 :
grands nombres 0-9999 au boulier (le million à l'oral), × posée 2×2,
÷ posée avec reste, +/− grands, fractions d ≤ 12 de même
dénominateur, mesures et FCFA, écoute 3-4 chiffres, problèmes 2-3
étapes, données — DIRECT + C5 + C10 en révisions.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_cm2_m1m4 as m14
import build_cm2_m5m8 as m58
import build_cm2_m9m11 as m911


def fmt(n):
    if not isinstance(n, int):
        return str(n)
    return f"{n:,}".replace(",", " ")


W, H = 210 * mm, 297 * mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")
NIV = 7
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m14.SEANCES, m58.SEANCES, m911.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

import build_kg_m1m2 as g

# pages miroir en couleurs CM2 (les globals du gabarit restent sur KG)
g.NIV, g.ACC, g.ACC_P = 7, ACCENT[7], ACCENT_PALE[7]

PAGE_FN = {}
for S in ALL:
    PAGE_FN[S] = (g.page_gauche, g.page_droite)

# ---------------------------------------------------------------- pédagogie par module
# moves : 3 lignes « Perles : … » affichées à côté du soroban du geste
# phases : (minute, min, descriptif, geste de perles) — A..F fixes
# erreurs : (fr, en, remède)
PED = {
    "M1": dict(
        matos=["Bouliers 4 tiges", "Bande 1-10000", "Tableau",
               "Ardoises"],
        moves=[("Perles : 3140 — 3 milliers, 1 centaine, 4 dizaines, "
                "à voix haute.",
                "3140 — 3 thousands, 1 hundred, 4 tens, out loud."),
               ("Perles : 639 ÷ 3 = 213 — tables de ÷ en révision.",
                "639 ÷ 3 = 213 — division tables in review."),
               ("Perles : 123 × 4 = 492 — × posée en révision.",
                "123 × 4 = 492 — written × in review.")],
        phases=[("5 min", 5, "Révision 4 tiges · Four rods",
                 "Perles : 3140, 5020, 920 — lire à voix haute."),
                ("10 min", 10, "DIRECT, C5 et C10 · Direct, C5, C10",
                 "Perles : 3450 + 1850, 5000 − 1850 — nommer la "
                 "technique."),
                ("5 min", 5, "Bande des nombres · Number band",
                 "Perles : compléter par bonds de 1 et de 100."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15, "Je résous : révisions · Solve: review",
                 "Perles : 123 × 4, 639 ÷ 3 — pose puis boulier."),
                ("5 min", 5, "Le point · Check",
                 "Perles : chaque réponse montrée au boulier.")],
        erreurs=[("Oublier l'ordre des tiges", "Mixing up rod order",
                  "milliers à gauche — toujours."),
                 ("Se tromper de table", "Wrong table",
                  "penser × avant de poser."),
                 ("Oublier le zéro", "Forgetting the zero",
                  "le zéro garde la place.")]),
    "M2": dict(
        matos=["Bouliers 4 tiges", "Bande 1-10000",
               "Cartes « million »", "Tableau"],
        moves=[("Perles : de 9999 à 10 000 — dix mille, dit à voix "
                "haute.",
                "from 9999 to 10,000 — ten thousand, out loud."),
               ("Perles : 10 dizaines de mille = 100 000 — cent "
                "mille.",
                "10 ten-thousands = 100,000 — hundred thousand."),
               ("Perles : 10 centaines de mille = 1 000 000 — le "
                "million !",
                "10 hundred-thousands = 1,000,000 — one million!")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 5000, 3007, 6320 — milliers d'abord."),
                ("10 min", 10, "Milliers d'abord · Thousands first",
                 "Perles : 5204 — 5 milliers, 2 centaines, 0, 4."),
                ("5 min", 5,
                 "Compter de 1000 en 1000 · Count by 1000",
                 "Perles : 1000, 2000, puis 10 000 — dix mille !"),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15,
                 "Décomposer et ordonner · Decompose and order",
                 "Perles : 3050 < 3500 — milliers d'abord."),
                ("5 min", 5, "Le point · Check",
                 "Perles : dire « un million » à voix haute.")],
        erreurs=[("Confondre 10 000 et 100 000",
                  "Mixing 10,000 and 100,000",
                  "compter les zéros à voix haute."),
                 ("Que met-on après 9999 ?", "What comes after 9999?",
                  "10 000 — dix mille ; le million se dit."),
                 ("Comparer les mauvaises tiges", "Wrong rods compared",
                  "milliers d'abord, tige par tige.")]),
    "M3": dict(
        matos=["Bouliers 4 tiges", "Ardoises",
               "Fiches produits partiels", "Tableau"],
        moves=[("Perles : 45 × 67 = 2700 + 315 — produits partiels.",
                "45 × 67 = 2700 + 315 — partial products."),
               ("Perles : 23 × 34 = 690 + 92 = 782 — deux produits.",
                "23 × 34 = 690 + 92 = 782 — two products."),
               ("Perles : 40 × 23 = 920 — le zéro aide.",
                "40 × 23 = 920 — zero helps.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 3015, 2700, 315 — lire à voix haute."),
                ("10 min", 10,
                 "Produits partiels · Partial products",
                 "Perles : 45 × 60 = 2700, puis 45 × 7 = 315."),
                ("5 min", 5, "Mental : tables · Mental: tables",
                 "Perles : 8 × 9, 7 × 8 — de tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15, "×2×2 posée · Written 2-digit × 2-digit",
                 "Perles : 23 × 34 — 690 + 92 = 782, poser."),
                ("5 min", 5, "Le point · Check",
                 "Perles : chaque produit vérifié au boulier.")],
        erreurs=[("Oublier le 2e produit", "Forgetting the 2nd product",
                  "2700 + 315 — toujours deux produits."),
                 ("Décaler les rangs", "Misaligned rows",
                  "aligner les unités."),
                 ("Zéro perdu", "Lost zero",
                  "40 × 23 : 4 × 23 = 92, donc 920.")]),
    "M4": dict(
        matos=["Bouliers 4 tiges", "Ardoises", "Objets à partager",
               "Tableau"],
        moves=[("Perles : 84 ÷ 7 = 12 — je pense ×.",
                "84 ÷ 7 = 12 — I think ×."),
               ("Perles : 64 ÷ 5 = 12 r 4 — 5 × 12 = 60, reste 4.",
                "64 ÷ 5 = 12 r 4 — 5 × 12 = 60, 4 left."),
               ("Perles : le reste est plus petit que le diviseur.",
                "The remainder is smaller than the divisor.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 12, 13, 18 — lire à voix haute."),
                ("10 min", 10, "÷ posée exacte · Exact written ÷",
                 "Perles : 84 ÷ 7 — table du diviseur."),
                ("5 min", 5, "Mental : tables · Mental: tables",
                 "Perles : 6 × 7, 7 × 8 — l'inverse de ÷."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15, "÷ avec reste · ÷ with remainder",
                 "Perles : 64 ÷ 5 = 12 r 4 — le reste < 5."),
                ("5 min", 5, "Le point · Check",
                 "Perles : dire quotient ET reste.")],
        erreurs=[("Reste ≥ diviseur", "Remainder ≥ divisor",
                  "encore un groupe possible !"),
                 ("Oublier de dire le reste",
                  "Forgetting the remainder",
                  "12 r 4 — dire les deux."),
                 ("Diviser sans penser ×", "Dividing without ×",
                  "je cherche la table du diviseur.")]),
    "M5": dict(
        matos=["Bouliers 4 tiges", "Ardoises",
               "Monnaie factice FCFA", "Tableau"],
        moves=[("Perles : 3450 + 1850 = 5300 — retenue visible.",
                "3450 + 1850 = 5300 — visible carry."),
               ("Perles : 5000 − 1850 = 3150 — emprunt tige par tige.",
                "5000 − 1850 = 3150 — borrow rod by rod."),
               ("Perles : vérifier au boulier après chaque pose.",
                "Check on the abacus after every written step.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 5300, 5899, 6600 — lire."),
                ("10 min", 10,
                 "Retenues et emprunts · Carries and borrows",
                 "Perles : 3450 + 1850 — retenue à la tige des "
                 "dizaines."),
                ("5 min", 5,
                 "Mental : compléments · Mental: complements",
                 "Perles : 1850 + ? = 5000 — complément."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15,
                 "Poser + et − · Write + and −",
                 "Perles : 7000 − 3500, puis 9000 − 3475 — poser."),
                ("5 min", 5, "Le point · Check",
                 "Perles : chaque réponse montrée au boulier.")],
        erreurs=[("Retenue oubliée", "Forgotten carry",
                  "poser la retenue au-dessus."),
                 ("Emprunt raté", "Missed borrow",
                  "tige par tige, jamais sous 0."),
                 ("Rangs mal alignés", "Rows misaligned",
                  "unités sous unités.")]),
    "M6": dict(
        matos=["Bouliers 4 tiges", "Rondes de papier d ≤ 12",
               "Fiches fractions", "Tableau"],
        moves=[("Perles : 2/3 de 18 = 12 — partager en 3, prendre 2.",
                "2/3 of 18 = 12 — share into 3, take 2."),
               ("Perles : 2/5 + 1/5 = 3/5 — même dénominateur.",
                "2/5 + 1/5 = 3/5 — same denominator."),
               ("Perles : le dénominateur ne change jamais.",
                "The denominator never changes.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 12, 15, 25 — lire."),
                ("10 min", 10,
                 "Partager et prendre · Share and take",
                 "Perles : 18 ÷ 3 = 6, puis 2 × 6 = 12."),
                ("5 min", 5, "Mental : moitiés · Mental: halves",
                 "Perles : moitié de 2144 — 1072."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15,
                 "+ et − fractions · + and − fractions",
                 "Perles : 2/5 + 1/5 = 3/5 — compter les parts."),
                ("5 min", 5, "Le point · Check",
                 "Perles : d ≤ 12 — même dénominateur.")],
        erreurs=[("Additionner les dénominateurs",
                  "Adding denominators",
                  "même dénominateur — ne pas y toucher."),
                 ("Prendre avant de partager",
                  "Taking before sharing",
                  "partager d'abord."),
                 ("Dépasser 12", "Beyond 12",
                  "d ≤ 12 en CM2.")]),
    "M7": dict(
        matos=["Mètre ruban", "Balance", "Bidons 1 L",
               "Monnaie factice FCFA"],
        moves=[("Perles : 1 m = 100 cm — convertir en perles.",
                "1 m = 100 cm — convert with beads."),
               ("Perles : 3 sacs de 5 kg = 15 kg — multiplier.",
                "3 bags of 5 kg = 15 kg — multiply."),
               ("Perles : 1000 − 350 = 650 — le rendu.",
                "1000 − 350 = 650 — the change.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 100, 300, 225 — lire."),
                ("10 min", 10,
                 "Convertir m/cm, kg/g, L · Convert m/cm, kg/g, L",
                 "Perles : 2 m = 200 cm — perles de la tige des "
                 "centaines."),
                ("5 min", 5, "Mental : FCFA · Mental: FCFA",
                 "Perles : 2 × 250 = 500 — de tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15,
                 "Résoudre : mesures et FCFA · Solve: measures, FCFA",
                 "Perles : périmètre 25 × 4 ; rendu 1000 − 350."),
                ("5 min", 5, "Le point · Check",
                 "Perles : cm, kg, L, FCFA — l'unité toujours.")],
        erreurs=[("1 m = 10 cm ?", "1 m = 10 cm?",
                  "1 m = 100 cm — cent cm."),
                 ("Oublier l'unité", "Forgetting the unit",
                  "cm, kg, L, FCFA — toujours."),
                 ("Rendu faux", "Wrong change",
                  "paie − achat, vérifier au boulier.")]),
    "M8": dict(
        matos=["Bouliers 4 tiges", "Ardoises", "Script dictée",
               "Tableau"],
        moves=[("Perles : j'entends 2435 — milliers d'abord.",
                "I hear 2435 — thousands first."),
               ("Perles : j'entends 45 × 67 — je pose, je calcule.",
                "I hear 45 × 67 — I write, I compute."),
               ("Perles : j'entends 64 ÷ 5 — quotient et reste.",
                "I hear 64 ÷ 5 — quotient and remainder.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 2435, 9009, 3680 — lire."),
                ("10 min", 10,
                 "Écrire les nombres dictés · Write dictated numbers",
                 "Perles : 5204 — 5 milliers, 2, 0, 4 — écrire."),
                ("5 min", 5,
                 "Mental : reconnaître l'opération · Spot the "
                 "operation",
                 "Perles : « en tout » : + ; « chaque part » : ÷."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15,
                 "Écoute et calcule · Listen and compute",
                 "Perles : 45 × 67 = 3015 ; 64 ÷ 5 = 12 r 4."),
                ("5 min", 5, "Le point · Check",
                 "Perles : répéter à voix haute en écrivant.")],
        erreurs=[("Chiffre sauté", "Skipped digit",
                  "répéter à voix haute en écrivant."),
                 ("Opération ratée", "Missed operation",
                  "écrire l'opération avant de calculer."),
                 ("Reste oublié", "Forgotten remainder",
                  "dire quotient ET reste.")]),
    "M9": dict(
        matos=["Bouliers 4 tiges", "Ardoises", "Fiches problèmes",
               "Tableau"],
        moves=[("Perles : 3 × 250 = 750, puis + 300 = 1050 — étape "
                "1, étape 2.",
                "3 × 250 = 750, then + 300 = 1050 — step 1, step 2."),
               ("Perles : 72 ÷ 6 = 12, puis × 5 = 60.",
                "72 ÷ 6 = 12, then × 5 = 60."),
               ("Perles : écrire les 2 étapes avant de calculer.",
                "Write both steps before computing.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 1050, 60, 100 — lire."),
                ("10 min", 10,
                 "Choisir l'opération · Choose the operation",
                 "Perles : « en tout » : + ; « chaque part » : ÷."),
                ("5 min", 5, "Mental : étapes · Mental: steps",
                 "Perles : combien d'étapes ? Relire la question."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15,
                 "Problèmes 2-3 étapes · 2-3 step problems",
                 "Perles : 3 × 250 + 2 × 150 = 1050 — poser les 2 "
                 "étapes."),
                ("5 min", 5, "Le point · Check",
                 "Perles : réponse + unité — billes, FCFA.")],
        erreurs=[("Une seule étape", "Only one step",
                  "relire : combien d'étapes ?"),
                 ("Mauvaise opération", "Wrong operation",
                  "« en tout » : + ; « chaque part » : ÷."),
                 ("Réponse sans unité", "Answer without unit",
                  "billes, FCFA, cm — toujours.")]),
    "M10": dict(
        matos=["Tableau affiché", "Graphique en barres",
               "Bouliers 4 tiges", "Tableau"],
        moves=[("Perles : lire 120, 150, 90 — puis total 360.",
                "Read 120, 150, 90 — then total 360."),
               ("Perles : la barre la plus haute = le plus grand.",
                "The tallest bar = the largest."),
               ("Perles : différence = barre haute − barre basse.",
                "Difference = tall bar − short bar.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : 270, 360, 150 — lire."),
                ("10 min", 10, "Lire un tableau · Read a table",
                 "Perles : 120 + 150 + 90 = 360 — case par case."),
                ("5 min", 5, "Mental : comparer · Mental: compare",
                 "Perles : 150 > 120 > 90 — ordonner."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15,
                 "Graphique en barres · Bar graph",
                 "Perles : 500 + 700 = 1200 ; 700 − 300 = 400."),
                ("5 min", 5, "Le point · Check",
                 "Perles : l'échelle d'abord.")],
        erreurs=[("Lire la mauvaise case", "Wrong cell read",
                  "ligne puis colonne."),
                 ("Oublier une valeur du total",
                  "A value missing from the total",
                  "cocher chaque donnée."),
                 ("Barre ≠ valeur", "Bar vs value",
                  "l'échelle d'abord.")]),
    "M11": dict(
        matos=["Bouliers 4 tiges", "Bande 1-10000", "Fiches bilan",
               "Tableau"],
        moves=[("Perles : tout le CM2 — ×, ÷, reste, +, −.",
                "All of CM2 — ×, ÷, remainder, +, −."),
               ("Perles : fractions, mesures, FCFA — revoir.",
                "Fractions, measures, FCFA — review."),
               ("Perles : bilan noté /8 — montrer au boulier.",
                "Assessment scored /8 — show on the abacus.")],
        phases=[("5 min", 5, "Lire au boulier · Read on the abacus",
                 "Perles : lire 3 nombres de la séance."),
                ("10 min", 10, "Révision guidée · Guided review",
                 "Perles : la technique d'abord, puis le calcul."),
                ("5 min", 5, "Mental : tout · Mental: everything",
                 "Perles : tables, moitiés, compléments."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("15 min", 15, "Bilan /8 · Assessment /8",
                 "Perles : /8 noté — chaque réponse se montre au "
                 "boulier."),
                ("5 min", 5,
                 "Correction au boulier · Review on the abacus",
                 "Perles : corriger ensemble, tige par tige.")],
        erreurs=[("Se précipiter", "Rushing",
                  "technique d'abord, puis calcul."),
                 ("Oublier le reste", "Forgotten remainder",
                  "quotient ET reste."),
                 ("Vérifier sans boulier", "No abacus check",
                  "montrer chaque réponse au boulier.")]),
}

OBJ = {
    1: ("Review ×/÷, DIRECT, C5 and C10 on 4 rods.",
        "Réviser ×/÷, DIRECT, C5 et C10 sur 4 tiges.",
        "révision ×/÷ + DIRECT"),
    2: ("Check-up: everything from CM1.",
        "Le point : tout le CM1.",
        "révision générale + éval /8"),
    3: ("Say ten thousand, hundred thousand, one million.",
        "Dire dix mille, cent mille, un million.",
        "milliers vers million à l'oral"),
    4: ("Decompose and order 0-9999.",
        "Décomposer et ordonner 0-9999.",
        "milliers d'abord"),
    5: ("Check-up: the big numbers.",
        "Le point : les grands nombres.",
        "grands nombres + éval /8"),
    6: ("Write ×2×2 with partial products.",
        "Poser ×2×2 avec produits partiels.",
        "2700 + 315 : 2 produits"),
    7: ("Keep the zeros in ×2×2.",
        "Garder les zéros en ×2×2.",
        "40 × 23 = 920"),
    8: ("Check-up: ×2×2.",
        "Le point : ×2×2.",
        "×2×2 + éval /8"),
    9: ("Write ÷ 2÷1: think ×.",
        "Poser ÷2÷1 : penser ×.",
        "84 ÷ 7 = 12"),
    10: ("Find the quotient and the remainder.",
         "Trouver le quotient et le reste.",
         "64 ÷ 5 = 12 r 4"),
    11: ("Check-up: written ÷ and remainders.",
         "Le point : ÷ posée et reste.",
         "÷ posée + reste + éval /8"),
    12: ("Write + with carries.",
         "Poser + avec retenues.",
         "retenue tige par tige"),
    13: ("Write − with borrows.",
         "Poser − avec emprunts.",
         "emprunt, jamais sous 0"),
    14: ("Check-up: + and −.",
         "Le point : + et −.",
         "+/− posés + éval /8"),
    15: ("Take a fraction N/D of M (d ≤ 12).",
         "Prendre une fraction N/D de M (d ≤ 12).",
         "partager, puis prendre"),
    16: ("Add and subtract same-denominator fractions.",
         "Additionner et soustraire des fractions de même "
         "dénominateur.",
         "3/5 : compter les parts"),
    17: ("Check-up: fractions.",
         "Le point : les fractions.",
         "fractions + éval /8"),
    18: ("Convert m/cm and find perimeters.",
         "Convertir m/cm et trouver des périmètres.",
         "1 m = 100 cm ; × 4"),
    19: ("Work with kg/g and litres.",
         "Travailler kg/g et litres.",
         "1 kg = 1000 g"),
    20: ("Check-up: measures and FCFA.",
         "Le point : mesures et FCFA.",
         "total, rendu + éval /8"),
    21: ("Write dictated 3-4 digit numbers.",
         "Écrire des nombres dictés à 3-4 chiffres.",
         "milliers d'abord"),
    22: ("Listen to operations and compute.",
         "Écouter des opérations et calculer.",
         "je pose, je calcule"),
    23: ("Check-up: I listen.",
         "Le point : j'écoute.",
         "écoute + éval /8"),
    24: ("Solve 2-step problems with × and ÷.",
         "Résoudre des problèmes à 2 étapes avec × et ÷.",
         "étape 1, étape 2"),
    25: ("Solve problems with remainders.",
         "Résoudre des problèmes avec reste.",
         "reste < diviseur"),
    26: ("Check-up: problems.",
         "Le point : les problèmes.",
         "problèmes + éval /8"),
    27: ("Read a table and find totals.",
         "Lire un tableau et trouver des totaux.",
         "case par case"),
    28: ("Read a bar graph and compare.",
         "Lire un graphique en barres et comparer.",
         "la barre la plus haute"),
    29: ("Check-up: data.",
         "Le point : les données.",
         "données + éval /8"),
    30: ("Review multiplication.",
         "Réviser la multiplication.",
         "produits partiels"),
    31: ("Review division and remainders.",
         "Réviser la division et le reste.",
         "je pense ×"),
    32: ("Review +, − and fractions.",
         "Réviser +, − et fractions.",
         "même dénominateur"),
    33: ("Check 1: all of CM2 — /8.",
         "Bilan 1 : tout le CM2 — noté /8.",
         "bilan 1 + éval /8"),
    34: ("Review measures and listening.",
         "Réviser mesures et écoute.",
         "convertir, écouter"),
    35: ("Check 2: ready for Grade 6! — /8.",
         "Bilan 2 : prêt pour la 6e ! — noté /8.",
         "bilan final + éval /8"),
}

MODULE_OF = {}
for mid, sl in [("M1", (1, 2)), ("M2", (3, 4, 5)),
                ("M3", (6, 7, 8)), ("M4", (9, 10, 11)),
                ("M5", (12, 13, 14)), ("M6", (15, 16, 17)),
                ("M7", (18, 19, 20)), ("M8", (21, 22, 23)),
                ("M9", (24, 25, 26)), ("M10", (27, 28, 29)),
                ("M11", (30, 31, 32, 33, 34, 35))]:
    for S in sl:
        MODULE_OF[S] = mid
assert len(MODULE_OF) == 35

# ---------------------------------------------------------------- geste : nombre + légende
GESTE_OVR = {
    1: (3140, "3140 : révision 4 tiges"),
    2: (3210, "3210 : le point révisions"),
    3: (9999, "de 9999 à 10 000 : dix mille !"),
    4: (5204, "5204 : milliers d'abord"),
    5: (5004, "5004 : le point grands nombres"),
    6: (3015, "45 × 67 = 3015 : produits partiels"),
    7: (920, "40 × 23 = 920 : le zéro aide"),
    8: (782, "23 × 34 = 782 : le point ×2×2"),
    9: (12, "84 ÷ 7 = 12 : je pense ×"),
    10: (12, "64 ÷ 5 = 12 r 4 : le reste"),
    11: (213, "639 ÷ 3 = 213 : le point ÷ posée"),
    12: (5300, "3450 + 1850 = 5300 : retenue"),
    13: (3150, "5000 − 1850 = 3150 : emprunt"),
    14: (5899, "4623 + 1276 = 5899 : le point + et −"),
    15: (12, "2/3 de 18 = 12 : partager, prendre"),
    16: (90, "1/5 de 450 = 90 : partager d'abord"),
    17: (270, "3/5 de 450 = 270 : le point fractions"),
    18: (100, "25 × 4 = 100 : périmètre du carré"),
    19: (15, "5 × 3 = 15 kg : les masses"),
    20: (650, "1000 − 350 = 650 : le rendu"),
    21: (2435, "2435 : j'écoute, j'écris"),
    22: (3015, "45 × 67 = 3015 : j'écoute, je pose"),
    23: (213, "639 ÷ 3 = 213 : le point j'écoute"),
    24: (1050, "750 + 300 = 1050 : 2 étapes"),
    25: (1, "85 ÷ 4 = 21 r 1 : le reste"),
    26: (1900, "19 × 100 = 1900 : le point problèmes"),
    27: (360, "120 + 150 + 90 = 360 : le tableau"),
    28: (1200, "500 + 700 = 1200 : le graphique"),
    29: (50, "24 + 26 = 50 : le point données"),
    30: (782, "23 × 34 = 782 : révision ×"),
    31: (19, "76 ÷ 4 = 19 : révision ÷"),
    32: (5600, "4250 + 1350 = 5600 : révision + et −"),
    33: (2435, "2435 : le bilan 1"),
    34: (140, "35 × 4 = 140 : révision mesures"),
    35: (9999, "9999 : le bilan final !"),
}


def geste_val(sp):
    return GESTE_OVR[sp["S"]]


def geste_affiche(sp):
    val, cap = geste_val(sp)
    assert isinstance(val, int) and 0 <= val <= 9999, val
    return val, cap, 4


# ---------------------------------------------------------------- pages
def entete_manuel(c, S, sous_fr, sous_en):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{S}", "Baloo2-ExtraBold",
         13, BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    x1 = W - M_D
    label = "Manuel · Teacher's Guide"
    lw_ = tw(label, "Nunito-Bold", 9) + 8 * mm
    # auto-shrink : le titre ne doit jamais toucher le badge à droite
    taille_t = 18
    while taille_t > 10 and tw(sous_fr, "Baloo2-ExtraBold",
                               taille_t) > x1 - lw_ - tx - 3 * mm:
        taille_t -= 0.5
    text(c, tx, y - 7.2 * mm, sous_fr, "Baloo2-ExtraBold", taille_t,
         INK)
    text(c, tx, y - 12.4 * mm, sous_en, "Nunito-Bold", 10.5, OAK_DARK)
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, label, OAK,
              couleur_texte=BLANC, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm


def pied_manuel(c):
    yb = M_B - 6 * mm
    line(c, M_G, yb + 6 * mm, W - M_D, yb + 6 * mm, LINE, 0.7)
    text(c, (M_G + W - M_D) / 2, yb,
         "Abacus · Manuel de l'enseignant · G6 — AICB · Oak "
         "International School", "Nunito", 8.2, MUTED, align="c")


def croix(c, x, y, s=3.2 * mm):
    line(c, x, y, x + s, y + s, RED, 1.5)
    line(c, x, y + s, x + s, y, RED, 1.5)


def page_vue(c, S):
    sp = ALL[S]
    ped = PED[MODULE_OF[S]]
    obj_en, obj_fr, tech = OBJ[S]
    evalue = "eval_items" in sp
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
                   "45-minute lesson plan — exact bead moves per "
                   "block", ACC)
    y -= 1.5 * mm
    row_h = 10.4 * mm
    noms = ["Je découvre", "Je m'entraîne", "Je compte de tête",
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
    if "eval_items" in sp:
        def _fs(v):
            return fmt(v)
        items = " · ".join(_fs(a) for _k, a in
                           zip(sp["eval_items"][:4], sp["eval_ans"][:4]))
        items2 = " · ".join(_fs(a) for _k, a in
                            zip(sp["eval_items"][4:], sp["eval_ans"][4:]))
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
         "FR (provisoire) : CM2 — adaptations pour la "
         "classe bilingue — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    en_ref = (f"EN : international primary — Grade 6 / IB MYP 1, big "
              f"numbers to one million (spoken), written ×2×2, "
              f"division with remainders, fractions, measures, data "
              f"— {sp['titre'][1]}.")
    taille_ref = 8.4
    while taille_ref > 6.6 and tw(en_ref, "Nunito",
                                  taille_ref) > largeur - 8 * mm:
        taille_ref -= 0.2
    text(c, x0 + 4 * mm, y - 13.8 * mm, en_ref, "Nunito", taille_ref,
         INK_SOFT)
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
