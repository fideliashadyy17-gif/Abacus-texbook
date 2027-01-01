#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KG — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 2 tiges, déroulé minuté 25-30 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 5 builders KG (page_gauche/
page_droite avec corrige=True), en miroir du livre.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_kg_m1m2 as m14
import build_kg_m3m4 as m34
import build_kg_m5m6 as m56
import build_kg_m7m8 as m78
import build_kg_m9m11 as m911
import build_kg_m1m2 as g
def fmt(n):
    return f"{n:,}".replace(",", " ")

W, H = 210 * mm, 297 * mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "KG")
NIV = 1
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m14.SEANCES, m34.SEANCES, m56.SEANCES, m78.SEANCES,
            m911.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))


# pages miroir en couleurs KG (les globals du gabarit restent sur KG)
g.NIV, g.ACC, g.ACC_P = 1, ACCENT[1], ACCENT_PALE[1]

PAGE_FN = {}
for S in ALL:
    PAGE_FN[S] = (g.page_gauche, g.page_droite)

# ---------------------------------------------------------------- pédagogie par module
# moves : 3 lignes « Perles : … » affichées à côté du soroban du geste
# phases : (minute, min, descriptif, geste de perles) — A..F fixes
# erreurs : (fr, en, remède)
PED = {
    "M1": dict(
        matos=["Bouliers 2 tiges", "Cartes nombres", "Tableau",
               "Ardoises"],
        moves=[("Perles : 7 — 5 du ciel, 2 de la terre.",
                "7 — 5 in heaven, 2 on earth."),
               ("Perles : tige vide = 0 — zéro se voit.",
                "Empty rod = 0 — zero is visible."),
               ("Perles : 10 = 1 perle de dizaine — l'échange.",
                "10 = one ten bead — the exchange.")],
        phases=[("5 min", 5, "Le soroban et les perles · The soroban "
                 "and beads",
                 "Perles : 7 — montrer 5 du ciel, puis 2 de la "
                 "terre."),
                ("8 min", 8, "Compter les perles 0-10 · Counting "
                 "beads 0-10",
                 "Perles : 0, 3, 5, 7, 10 — perle par perle, à voix "
                 "haute."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : cache le boulier — refais 7 dans ta "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes dénombrement · Counting "

                 "problems",

                 "Perles : 2 paniers de 10 mangues — compter par "
                 "dizaines."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Confondre ciel et terre : compter 5 comme 1.",
                  "Mixing up heaven and earth: counting 5 as 1.",
                  "La grande perle du ciel vaut 5 — la montrer "
                  "d'abord."),
                 ("Oublier la tige vide : écrire 0 partout.",
                  "Forgetting the empty rod: writing 0 everywhere.",
                  "Tige vide = 0 : montrer une tige vide et la nommer."),
                 ("Compter 10 en posant 10 perles de terre.",
                  "Setting 10 as ten earth beads.",
                  "D'abord 9, puis l'échange : 10 perles = 1 dizaine.")]),
    "M2": dict(
        matos=["Bouliers 2 tiges", "Cartes 0-10", "Bande des nombres",
               "Tableau"],
        moves=[("Perles : 0 — tige vide, 10 — une dizaine.",
                "0 — empty rod, 10 — one ten bead."),
               ("Perles : 3, puis 4, puis 5 — une perle de plus.",
                "3, then 4, then 5 — one more bead."),
               ("Perles : comparer 2 et 9 — qui a plus ?",
                "Compare 2 and 9 — who has more?")],
        phases=[("5 min", 5, "De 0 à 10 · From 0 to 10",
                 "Perles : compter 0 à 10 sur la tige des unités."),
                ("8 min", 8, "Écrire et représenter · Write and show",
                 "Perles : tirer une carte, poser le nombre."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : « un de plus » — 5, 6, 7."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes cartes · Card problems",
                 "Perles : comparer deux cartes au boulier."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Écrire 3 « E » à l'envers.",
                  "Writing 3 backwards.",
                  "Tracer ensemble : commencer en haut, tourner."),
                 ("Poser 10 avec 10 perles de terre.",
                  "Setting 10 with ten earth beads.",
                  "9 puis échange : la dizaine passe à gauche."),
                 ("Confondre 6 et 9.",
                  "Mixing up 6 and 9.",
                  "6 : le cercle en bas ; 9 : le cercle en haut.")]),
    "M3": dict(
        matos=["Bouliers 2 tiges", "Cartes 11-20", "Tableau",
               "Ardoises"],
        moves=[("Perles : 11 = une dizaine et une unité « de plus ».",
                "11 = one ten and one more."),
               ("Perles : 14 = 10 + 4 — la dizaine d'abord.",
                "14 = 10 + 4 — the ten first."),
               ("Perles : 19, puis 20 — la tige des unités est pleine.",
                "19, then 20 — the ones rod is full.")],
        phases=[("5 min", 5, "Nombres de 11 à 20 · Numbers 11 to 20",
                 "Perles : 11, 14, 19 — dizaine toujours posée "
                 "d'abord."),
                ("8 min", 8, "Décomposer et représenter · Decompose "
                 "and show",
                 "Perles : 10 + 4 = 14 ; deux bouliers pour 13 et "
                 "17."),
                ("4 min", 4, "Compter de 11 à 20 · Count 11 to 20",
                 "Perles : bonds de 1, bonds de 2 — après/avant."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes groupe de 10 · Tens-group "
                 "problems",
                 "Perles : 1 paquet de 10 + 3 — compter."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Écrire 11 « 101 ».",
                  "Writing 11 as 101.",
                  "Deux tiges = deux chiffres : dizaine puis "
                  "unité."),
                 ("Dire « dix-deux » pour 12.",
                  "Saying ten-two for 12.",
                  "Réciter la suite 11-20 avec les cartes."),
                 ("Oublier la dizaine sur 20.",
                  "Forgetting the ten on 20.",
                  "20 = 2 dizaines : deux perles de dizaine.")]),
    "M4": dict(
        matos=["Bouliers 2 tiges", "Cartes additions", "Tableau",
               "Ardoises"],
        moves=[("Perles : 4 + 3 — grand d'abord, puis compter 3.",
                "4 + 3 — big first, then count on 3."),
               ("Perles : 5 + 5 = 10 — la dizaine se forme.",
                "5 + 5 = 10 — the ten bead forms."),
               ("Perles : compter tout, calmement.",
                "Count them all, calmly.")],
        phases=[("5 min", 5, "Additionner au boulier · Adding on the "
                 "abacus",
                 "Perles : 4 + 3 — poser 4, ajouter 3, compter "
                 "tout."),
                ("8 min", 8, "S'entraîner sans retenue · Practise "
                 "without carry",
                 "Perles : 2 + 6, 3 + 5 — grand d'abord."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : cache le boulier — refais 4 + 2 dans ta "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes réunion · Joining problems",
                 "Perles : 3 mangues et 2 mangues — tout "
                 "compter."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Compter à partir de zéro à chaque fois.",
                  "Counting from zero every time.",
                  "Grand d'abord : poser 4, puis +3 en comptant."),
                 ("Poser les deux nombres sur la même tige sans "
                  "compter.",
                  "Setting both numbers without counting.",
                  "Poser, ajouter, PUIS compter — trois temps."),
                 ("Oublier une perle en comptant vite.",
                  "Skipping a bead when counting fast.",
                  "Compter en pointant chaque perle du doigt.")]),
    "M5": dict(
        matos=["Bouliers 2 tiges", "Cartes soustractions", "Tableau",
               "Ardoises"],
        moves=[("Perles : 7 − 3 — enlever 3 perles de terre.",
                "7 − 3 — take away 3 earth beads."),
               ("Perles : compter ce qui reste.",
                "Count what is left."),
               ("Perles : 5 − 5 = 0 — tige vide.",
                "5 − 5 = 0 — empty rod.")],
        phases=[("5 min", 5, "Soustraire : le retrait · Subtracting: "
                 "take away",
                 "Perles : 7 − 3 — enlever, puis compter le "
                 "reste."),
                ("8 min", 8, "S'entraîner sans emprunt · Practise "
                 "without borrow",
                 "Perles : 9 − 4, 6 − 2 — jamais sous zéro."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : 8 − 3 en pensant « enlève 3 »."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes retrait · Taking-away "
                 "problems",
                 "Perles : 5 mangues, on en mange 2 — combien "
                 "restent ?"),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Compter vers le haut au lieu d'enlever.",
                  "Counting up instead of taking away.",
                  "Le signe − dit « enlève » : geste inverse de "
                  "+."),
                 ("Enlever de la mauvaise tige.",
                  "Taking from the wrong rod.",
                  "Les nombres ≤ 20 : tige des unités d'abord."),
                 ("Dire le résultat avant de compter.",
                  "Saying the answer before counting.",
                  "Enlever, compter, puis écrire.")]),
    "M6": dict(
        matos=["Bouliers 2 tiges", "Deux bouliers par paire", "Cartes",
               "Tableau"],
        moves=[("Perles : deux bouliers côte à côte — 2 et 9.",
                "Two abacuses side by side — 2 and 9."),
               ("Perles : plus de perles = plus grand.",
                "More beads = greater."),
               ("Perles : le même nombre des deux côtés = égal.",
                "The same number on both sides = equal.")],
        phases=[("5 min", 5, "Plus grand, plus petit · Greater, "
                 "smaller",
                 "Perles : 2 contre 9 — compter, comparer."),
                ("8 min", 8, "Comparer et ordonner · Compare and "
                 "order",
                 "Perles : 3 nombres — du plus petit au plus "
                 "grand."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : « plus grand que 5 ? » — montrer."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes comparaison · Comparison "
                 "problems",
                 "Perles : qui a plus de perles ? De combien "
                 "d'avantage ?"),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Comparer les chiffres écrits sans les poser.",
                  "Comparing written digits without showing them.",
                  "Toujours poser les deux nombres au boulier "
                  "d'abord."),
                 ("Confondre « plus grand » et « plus petit ».",
                  "Mixing up greater and smaller.",
                  "Geste : montrer la tige la plus pleine."),
                 ("Oublier le signe = dans les égalités.",
                  "Forgetting the = sign.",
                  "Égal : le même nombre des deux côtés.")]),
    "M7": dict(
        matos=["Bouliers 2 tiges", "Bande des nombres", "Cartes suites",
               "Tableau"],
        moves=[("Perles : 2, 4, 6 — le même saut à chaque fois.",
                "2, 4, 6 — the same jump each time."),
               ("Perles : bonds de 2 sur la tige des unités.",
                "Skip counting by 2 on the ones rod."),
               ("Perles : trouver le saut d'abord, puis continuer.",
                "Find the jump first, then keep going.")],
        phases=[("5 min", 5, "Suites de nombres · Number patterns",
                 "Perles : 1, 2, 3, 4 — saut de 1 ; 2, 4, 6 — saut "
                 "de 2."),
                ("8 min", 8, "Suites à trous · Missing numbers",
                 "Perles : 5, 10, ? — trouver le saut, puis "
                 "continuer."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : bonds de 1, 2, 5 à voix haute."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes suites · Pattern problems",
                 "Perles : continuer la suite avec les perles."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Sauter sans compter le saut.",
                  "Jumping without counting the step.",
                  "Regarder deux nombres d'abord : +1 ? +2 ? +5 ?"),
                 ("Continuer dans le mauvais sens.",
                  "Continuing the wrong way.",
                  "Montrer la flèche de la bande : on avance."),
                 ("Oublier l'échange à 10 dans les bonds.",
                  "Missing the exchange at 10.",
                  "8, 9, 10 — échange ! Puis 11, 12.")]),
    "M8": dict(
        matos=["Formes cartonnées", "Bouliers 2 tiges", "Feuilles",
               "Crayons"],
        moves=[("Perles : compter les côtés du carré — 4.",
                "Count the sides of the square — 4."),
               ("Perles : un tas par forme — trier.",
                "One pile per shape — sort them."),
               ("Perles : chaque figure se dessine, puis se "
                "compte.",
                "Each shape is drawn, then counted.")],
        phases=[("5 min", 5, "Les figures · Shapes",
                 "Perles : carré, cercle, triangle — compter les "
                 "côtés."),
                ("8 min", 8, "Dessiner et classer · Draw and sort",
                 "Perles : dessiner la forme, compter les côtés au "
                 "boulier."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : « combien de côtés ? » — réponse "
                 "immédiate."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes formes · Shape problems",
                 "Perles : 3 triangles + 2 triangles — combien de "
                 "triangles ?"),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Compter les côtés deux fois.",
                  "Counting sides twice.",
                  "Poser le doigt sur un sommet et tourner dans un "
                  "sens."),
                 ("Confondre carré et rectangle.",
                  "Mixing up square and rectangle.",
                  "Le carré : 4 côtés pareils — comparer."),
                 ("Dessiner sans compter après.",
                  "Drawing without counting afterwards.",
                  "Dessiner, puis compter les côtés au boulier.")]),
    "M9": dict(
        matos=["Bouliers 2 tiges", "Objets de classe", "Cartes + / −",
               "Tableau"],
        moves=[("Perles : réunion — tout compter.",
                "Joining — count them all."),
               ("Perles : retrait — enlever, compter le reste.",
                "Taking away — remove, count the rest."),
               ("Perles : une étape à la fois.",
                "One step at a time.")],
        phases=[("5 min", 5, "Situations réunion · Joining situations",
                 "Perles : 4 crayons et 3 crayons — tout "
                 "compter."),
                ("8 min", 8, "Situations retrait · Taking-away "
                 "situations",
                 "Perles : 6 perles, on enlève 2 — combien "
                 "restent ?"),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : choisir + ou − avant de poser."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes de la classe · Classroom "
                 "problems",
                 "Perles : situations vécues de la classe."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Choisir l'opération au hasard.",
                  "Choosing the operation at random.",
                  "« Tout compter » = + ; « enlever » = −."),
                 ("Poser les deux quantités sans geste.",
                  "Setting both amounts without the gesture.",
                  "Montrer chaque quantité, puis l'opération."),
                 ("Oublier d'écrire la réponse.",
                  "Forgetting to write the answer.",
                  "Poser, compter, écrire — toujours les trois "
                  "temps.")]),
    "M10": dict(
        matos=["Bouliers 2 tiges", "Bande-son ou voix", "Ardoises",
               "Tableau"],
        moves=[("Perles : j'entends, je pose, je vérifie.",
                "I hear, I set, I check."),
               ("Perles : un calcul dit à l'oral — + ou − ?",
                "A spoken calculation — + or − ?"),
               ("Perles : l'image du boulier dans la tête — "
                "anzan.",
                "The abacus picture in the mind — anzan.")],
        phases=[("5 min", 5, "J'entends des nombres · I hear numbers",
                 "Perles : nombre dit 2 fois — poser, montrer."),
                ("8 min", 8, "J'entends des calculs · I hear "
                 "calculations",
                 "Perles : « 3 et 4 » — poser 3, ajouter 4."),
                ("4 min", 4, "Anzan · Mental maths",
                 "Perles : cache le boulier — dans la tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes écoutés · Spoken problems",
                 "Perles : petit problème dit à l'oral."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Poser avant la fin de la phrase.",
                  "Setting beads before the sentence ends.",
                  "Attendre le mot « pose » ou la fin de l'item."),
                 ("Confondre « douze » et « deux ».",
                  "Mixing up twelve and two.",
                  "Répéter l'item, pointer la dizaine."),
                 ("Écrire sans vérifier au boulier.",
                  "Writing without checking on the abacus.",
                  "Montrer d'abord, écrire ensuite.")]),
    "M11": dict(
        matos=["Bouliers 2 tiges", "Fiches bilan", "Formes", "Cartes",
               "Tableau"],
        moves=[("Perles : la dizaine d'abord — tout l'an 20.",
                "The ten first — all year to 20."),
               ("Perles : + ou − ? Le signe décide.",
                "+ or − ? The sign decides."),
               ("Perles : je suis prêt !",
                "I am ready!")],
        phases=[("5 min", 5, "Réviser les nombres · Review numbers",
                 "Perles : 0-20 — dizaine, puis unités."),
                ("8 min", 8, "Réviser + et − · Review adding and "
                 "taking away",
                 "Perles : calculs mélangés — bien regarder le "
                 "signe."),
                ("4 min", 4, "Compte de tête · Mental maths",
                 "Perles : suites et formes de l'année."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Bilans et problèmes · Check-ups and "
                 "problems",
                 "Perles : chaque réponse se montre au boulier."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · Self-check",
                 "Perles : /8 noté — chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Mélanger les techniques de l'année.",
                  "Mixing up the year's techniques.",
                  "Dizaine d'abord, puis unités — toujours."),
                 ("Se presser sur les bilans.",
                  "Rushing the check-ups.",
                  "Un item à la fois, boulier visible."),
                 ("Oublier de montrer chaque réponse.",
                  "Forgetting to show every answer.",
                  "Rituel : montrer, écrire, vérifier.")]),
}

OBJ = {
    1: ("Read the soroban: heaven bead 5, earth beads 1.",
        "Lire le soroban : perle du ciel 5, perles de la terre "
        "1.", "perles ciel-terre"),
    2: ("First self-check: the beads 0-10 — /8.",
        "Premier « Je fais le point » : les perles 0-10 — noté "
        "/8.", "perles + éval /8"),
    3: ("Count and write 0-10; ten is one ten-bead.",
        "Compter et écrire de 0 à 10 ; dix = une perle de "
        "dizaine.", "0-10 · échange"),
    4: ("Show and compare numbers to 10.",
        "Représenter et comparer jusqu'à 10.",
        "représentation · comparaison"),
    5: ("Self-check: numbers 0-10 — /8.",
        "Bilan : nombres 0-10 — noté /8.", "0-10 + éval /8"),
    6: ("Numbers 11 to 20: one ten and some ones.",
        "Nombres de 11 à 20 : une dizaine et des unités.",
        "dizaine + unités"),
    7: ("Decompose 11-20 as 10 + n.",
        "Décomposer 11-20 en 10 + n.",
        "décomposition 10+n"),
    8: ("Self-check: 11-20 — /8.",
        "Bilan : 11-20 — noté /8.", "11-20 + éval /8"),
    9: ("Add within 10: big first, then count on.",
        "Additionner jusqu'à 10 : grand d'abord, puis compter.",
        "+ sans retenue"),
    10: ("Mixed addition practice within 10.",
         "Additions variées jusqu'à 10.",
         "entraînement +"),
    11: ("Self-check: adding — /8.",
         "Bilan : l'addition — noté /8.", "addition + éval /8"),
    12: ("Subtract: take away bead by bead.",
         "Soustraire : enlever perle par perle.",
         "− retrait"),
    13: ("Mixed subtraction practice.",
         "Soustractions variées.",
         "entraînement −"),
    14: ("Self-check: subtracting — /8.",
         "Bilan : la soustraction — noté /8.",
         "soustraction + éval /8"),
    15: ("Compare: more beads, bigger number.",
         "Comparer : plus de perles, plus grand nombre.",
         "comparaison"),
    16: ("Equal means the same number on both sides.",
         "Égal : le même nombre des deux côtés.",
         "égalités"),
    17: ("Self-check: comparing — /8.",
         "Bilan : la comparaison — noté /8.",
         "comparaison + éval /8"),
    18: ("Number patterns: the same jump each time.",
         "Suites de nombres : le même saut à chaque fois.",
         "suites +1/+2"),
    19: ("Patterns with missing numbers: find the jump.",
         "Suites à trous : trouver le saut d'abord.",
         "suites à trous"),
    20: ("Self-check: patterns — /8.",
         "Bilan : les suites — noté /8.", "suites + éval /8"),
    21: ("Shapes: count the sides.",
         "Les figures : compter les côtés.",
         "côtés"),
    22: ("Sort shapes: one pile per shape.",
         "Classer les formes : un tas par forme.",
         "tri"),
    23: ("Self-check: shapes — /8.",
         "Bilan : les formes — noté /8.", "formes + éval /8"),
    24: ("Joining situations: count them all.",
         "Situations réunion : tout compter.",
         "réunion +"),
    25: ("Taking-away situations: count the rest.",
         "Situations retrait : compter le reste.",
         "retrait −"),
    26: ("Self-check: applications — /8.",
         "Bilan : les applications — noté /8.",
         "applications + éval /8"),
    27: ("I listen 0-20: hear, set, check.",
         "J'entends 0-20 : entendre, poser, vérifier.",
         "anzan nombres"),
    28: ("I listen to spoken + and −.",
         "J'entends les calculs dits à l'oral (+ et −).",
         "anzan calculs"),
    29: ("Self-check: listening — /8.",
         "Bilan : l'écoute — noté /8.", "écoute + éval /8"),
    30: ("Review numbers 0-20: the ten first.",
         "Réviser les nombres 0-20 : la dizaine d'abord.",
         "révision nombres"),
    31: ("Review + and −: look at the sign.",
         "Réviser + et − : bien regarder le signe.",
         "révision calculs"),
    32: ("Review patterns and shapes together.",
         "Réviser suites et formes ensemble.",
         "révision motifs-formes"),
    33: ("Check-up 1: everything together — /8.",
         "Bilan 1 : tout ensemble — noté /8.",
         "tout mélangé"),
    34: ("Final dictation 0-20 of the year.",
         "Grande dictée finale de 0 à 20.",
         "dictée de l'année"),
    35: ("Final check-up: the KG year — /8.",
         "Bilan final : l'année KG — noté /8.",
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
GESTE_OVR = {}
for _S, _sp in ALL.items():
    GESTE_OVR[_S] = (_sp["a_sor"][0], _sp["captions"][0])

def geste_val(sp):
    return GESTE_OVR[sp["S"]]

def geste_affiche(sp):
    val, cap = geste_val(sp)
    assert isinstance(val, int) and 0 <= val <= 99, val
    return val, cap, 2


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
         "Abacus · Manuel de l'enseignant · KG — AICB · Oak "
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

    # ---------------- P · Déroulé de 25-30 minutes
    y = bande_bloc(c, x0, y, largeur, "P", "Déroulé de 25 à 30 minutes",
                   "25-30-minute lesson plan — exact bead moves per "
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
    pill = "Total : 25 à 30 min"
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
         "FR (provisoire) : maternelle (KG) — adaptations pour la "
         "classe bilingue — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : international primary — Kindergarten, early numeracy "
         f"0-20 — {sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"KG_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · KG · Manuel S{S} — {sp['titre'][0]} "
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
