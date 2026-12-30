#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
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
import build_cm1_m1m2 as m12
import build_cm1_m3m4 as m34
import build_cm1_m5m6 as m56
import build_cm1_m7m8 as m78
import build_cm1_m9m10 as m9m10
import build_cm1_m11 as m11
from build_cm1_m1m2 import fmt, W, H
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")
NIV = 6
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
        moves=[("Perles : je lis les tiges de gauche à droite, dizaines "
                "d'abord.", "Read the rods left to right, tens first."),
               ("Perles : amis de 5 (1+4, 2+3) et de 10 (9+1, 8+2…).",
                "Friends of 5 and 10 — take the friend back."),
               ("Perles : + 8 = + 10 − 2 (C10), la tige de gauche + 1.",
                "+8 = +10 − 2 (C10), the left rod receives 1.")],
        phases=[("8 min", 8, "Révision lecture et pose au boulier · "
                 "Reading and setting review",
                 "Perles : poser 125, 230, 305 — dire chaque tige à "
                 "haute voix."),
                ("12 min", 12, "Calculs × et amis de 5/10 · × and friends",
                 "Perles : + 7 = + 5 + 2 direct ; + 9 = + 10 − 1 (C10)."),
                ("6 min", 6, "Questions orales rapides · Fast oral",
                 "Perles : 2 s pour voir, on cache, on dit (anzan)."),
                ("9 min", 9, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris, "
                 "refais dans la tête."),
                ("7 min", 7, "Problèmes guidés · Guided problems",
                 "Perles : comprendre · montrer · calculer · vérifier "
                 "la question."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher si réussite réelle — le défi se "
                 "montre au boulier.")],
        erreurs=[("Lecture : « 203 » lu « 23 ».",
                  "Reading 203 as 23 (rod skipped).",
                  "Une tige = un rang : pointer chaque tige en lisant."),
                 ("+ 9 fait glisser 9 perles de terre.",
                  "Pushing 9 earth beads for +9.",
                  "+ 9 = + 10 − 1 : la perle du ciel et le voisin."),
                 ("Soustraction : oublier d'enlever la perle du ciel.",
                  "Forgetting to remove the heaven bead.",
                  "C5 : − 3 = − 5 + 2 — dire le copain à voix haute.")]),
    "M2": dict(
        matos=["Bouliers 5 tiges", "Étiquettes Md M C D U", "Tableau",
               "Cartes nombres"],
        moves=[("Perles : 5 tiges — dizaines de mille à gauche.",
                "5 rods — ten-thousands on the left."),
               ("Perles : 23 045 = 2 Md? non : 2 dizaines de mille, "
                "3 milliers, 4 diz., 5 unités.",
                "23 045: 2 ten-thousands, 3 thousands, 4 tens, 5 ones."),
               ("Perles : lire les tiges pleines d'un seul regard.",
                "Read full rods at a glance.")],
        phases=[("8 min", 8, "Lecture de grands nombres · Reading large "
                 "numbers",
                 "Perles : poser 10 000, 23 045, 99 999 — relire "
                 "ensemble."),
                ("12 min", 12, "Décompositions et écritures · "
                 "Decomposition",
                 "Perles : 23 045 = 20 000 + 3 000 + 40 + 5 — tige par "
                 "tige."),
                ("6 min", 6, "Valeur des chiffres · Place value",
                 "Perles : « Que vaut le 3 ? » — pointer la tige."),
                ("9 min", 9, "Dictée de grands nombres · Large-number "
                 "dictation",
                 "Perles : lire 2 fois, poser, écrire, vérifier tige "
                 "par tige."),
                ("7 min", 7, "Comparaisons et problèmes · Compare, "
                 "solve",
                 "Perles : comparer tige de gauche d'abord."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher ; le défi « 8 × ? = 4 800 » au "
                 "boulier.")],
        erreurs=[("99 999 + 1 : perles « pas assez ».",
                  "99 999 + 1: not enough beads.",
                  "Échange en cascade : 10 terres = 1 ciel, tige par "
                  "tige."),
                 ("Confusion milliers / dizaines de mille.",
                  "Mixing thousands and ten-thousands.",
                  "Étiquettes Md M C D U sous le soroban du tableau."),
                 ("Décomposition : oublier un zéro (23 045 · 23 45).",
                  "Dropping a zero in decomposition.",
                  "Chaque tige vide reste écrite : 0 dizaine.")]),
    "M3": dict(
        matos=["Boulier 1:4 par élève", "Perles à partager", "Paniers",
               "Cartes ÷"],
        moves=[("Perles : partager 1 perle par groupe, tour par tour.",
                "Deal one bead per group, round by round."),
               ("Perles : 45 ÷ 5 · 5 groupes de 9 perles.",
                "45 ÷ 5 · 5 groups of 9 beads."),
               ("Perles : vérifier : 5 × 9 = 45.",
                "Check: 5 × 9 = 45.")],
        phases=[("8 min", 8, "Partage équitable avec perles · Fair "
                 "sharing with beads",
                 "Perles : distribuer 45 perles en 5 paniers, tour par "
                 "tour."),
                ("12 min", 12, "Du partage à l'écriture ÷ · From "
                 "sharing to ÷",
                 "Perles : chaque tour = 1 perle par panier ; compter "
                 "les tours."),
                ("6 min", 6, "Division comme inverse de × · ÷ as "
                 "inverse of ×",
                 "Perles : 63 ÷ 9 = ? car 9 × ? = 63 — table à "
                 "l'envers."),
                ("9 min", 9, "Dictée : partages et quotients · "
                 "Dictation: shares",
                 "Perles : « 45 divisé par 5 » — partager au boulier, "
                 "écrire 9."),
                ("7 min", 7, "Problèmes de partage · Sharing problems",
                 "Perles : schéma paniers d'abord, puis partage."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher ; défi « ? × 6 = 42 ».")],
        erreurs=[("Distribuer toutes les perles d'un coup dans un "
                  "panier.",
                  "Dumping all beads in one basket.",
                  "Tour par tour : 1 perle par panier, comme un jeu de "
                  "cartes."),
                 ("Oublier de vérifier avec la table de ×.",
                  "Skipping the × check.",
                  "Toujours finir par « quot × diviseur = dividende »."),
                 ("Reste oublié dans le schéma.",
                  "Leftover beads forgotten.",
                  "Les perles non distribuées = reste — les montrer.")]),
    "M4": dict(
        matos=["Boulier 1:4 par élève", "Cartes tables de ÷", "Chrono",
               "Ardoises"],
        moves=[("Perles : ÷ 8 = combien de fois 8 ? — table de 8.",
                "÷ 8 = how many 8s? — the 8 table."),
               ("Perles : 512 ÷ 8 : 8 × 6 = 48 · 64.",
                "512 ÷ 8: 8 × 6 = 48 · 64."),
               ("Perles : réciter la table du diviseur à voix haute.",
                "Recite the divisor's table aloud.")],
        phases=[("8 min", 8, "Tables de ÷ 2–5 puis 6–9 · ÷ facts 2–9",
                 "Perles : réciter « ÷ 4 » en montrant les perles."),
                ("12 min", 12, "Calculs ÷ au boulier · ÷ on the abacus",
                 "Perles : trouver « combien de fois » avec la table."),
                ("6 min", 6, "Questions flash ÷ · Flash ÷ questions",
                 "Perles : réponse avant 3, puis vérification table."),
                ("9 min", 9, "Dictée ÷ · ÷ dictation",
                 "Perles : « 512 divisé par 8 » — table de 8, écrire "
                 "64."),
                ("7 min", 7, "Problèmes de groupement · Grouping "
                 "problems",
                 "Perles : « combien de paquets ? » — groupement."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher ; défi inverse « 6 × ? = 42 ».")],
        erreurs=[("Confondre « combien de fois » et « dans chaque ».",
                  "Mixing how-many-times and in-each-group.",
                  "Deux lectures de 45 ÷ 5 : 9 paquets de 5 OU 5 "
                  "paquets de 9."),
                 ("Table du mauvais diviseur.",
                  "Using the wrong table.",
                  "Barre le diviseur et dis sa table avant de "
                  "chercher."),
                 ("512 ÷ 8 = 64 écrit « 604 ».",
                  "512 ÷ 8 miswritten 604.",
                  "Poser le quotient chiffre par chiffre au boulier.")]),
    "M5": dict(
        matos=["Boulier 1:4 par élève", "Ardoises produits partiels",
               "Fiches ×", "Tableau"],
        moves=[("Perles : 234 × 7 = 7 centaines + 7 dizaines + 7 "
                "unités.",
                "234 × 7 = 7 hundreds + 7 tens + 7 ones."),
               ("Perles : produits partiels 1 400 + 210 + 28.",
                "Partial products 1 400 + 210 + 28."),
               ("Perles : le zéro reste sur sa tige : 305 × 4.",
                "The zero stays on its rod: 305 × 4.")],
        phases=[("8 min", 8, "Décomposer le multiplicande · Split the "
                 "number",
                 "Perles : 234 = 2 cent., 3 diz., 4 unités — pointer."),
                ("12 min", 12, "Produits partiels au boulier · Partial "
                 "products",
                 "Perles : × chaque tige, sommer 1 400 + 210 + 28."),
                ("6 min", 6, "Zéros et calcul mental · Zeros, mental",
                 "Perles : 305 × 4 — tige vide · zéro écrit."),
                ("9 min", 9, "Dictée × posée · × dictation",
                 "Perles : « 234 fois 7 » — produits partiels, écrire "
                 "1 638."),
                ("7 min", 7, "Problèmes multiplicatifs · × problems",
                 "Perles : boîtes égales · × ; vérifier l'unité."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher ; défi « 234 × ? = 1 638 ».")],
        erreurs=[("Oublier un produit partiel (2 sur 3).",
                  "Missing one partial product.",
                  "3 tiges = 3 produits : cocher C, D, U avant de "
                  "sommer."),
                 ("Somme des produits partiels mal alignée.",
                  "Misaligned partial sums.",
                  "Aligner les rangs au boulier avant d'additionner."),
                 ("305 × 4 : le zéro disparaît.",
                  "305 × 4: the zero vanishes.",
                  "La tige des dizaines est vide : écrire 0, pas "
                  "sauter.")]),
    "M6": dict(
        matos=["Ardoises warizan", "Boulier 1:4 par élève", "Fiches ÷",
               "Tableau"],
        moves=[("Perles : warizan — chercher, barrer, poser.",
                "Warizan — find, cross off, write down."),
               ("Perles : 93 ÷ 3 : 9 barré · 3 au quotient.",
                "93 ÷ 3: 9 crossed · 3 in the quotient."),
               ("Perles : 3 × 1 = 3, reste 3 — descendre.",
                "3 × 1 = 3, rest 3 — bring down.")],
        phases=[("8 min", 8, "Structure de la potée warizan · Warizan "
                 "layout",
                 "Perles : montrer cases : dividende, diviseur, "
                 "quotient."),
                ("12 min", 12, "Poser ÷ 2 puis 3 chiffres · ÷ 2- and "
                 "3-digit",
                 "Perles : étape par étape — chercher ×, barrer, "
                 "soustraire."),
                ("6 min", 6, "Restes et vérification · Remainders, "
                 "check",
                 "Perles : reste < diviseur toujours ; vérifier × + "
                 "reste."),
                ("9 min", 9, "Dictée ÷ posée · ÷ dictation",
                 "Perles : « 93 divisé par 3 » — warizan sur ardoise."),
                ("7 min", 7, "Problèmes de partage · Sharing problems",
                 "Perles : quotient = « dans chaque », reste = "
                 "gaîchi."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher ; défi « 53 = ? ÷ 9 ».")],
        erreurs=[("Oublier de barrer le chiffre traité.",
                  "Forgetting to cross off the used digit.",
                  "Barrer = « déjà fait » : 1 chiffre = 1 barre."),
                 ("Reste plus grand que le diviseur.",
                  "Remainder larger than divisor.",
                  "Chercher encore : la table donne un quotient plus "
                  "grand."),
                 ("Descendre le mauvais chiffre.",
                  "Bringing down the wrong digit.",
                  "Toujours la tige suivante à droite — pointer.")]),
    "M7": dict(
        matos=["Bouliers 5 tiges", "Cartes +/−", "Tableau", "Ardoises"],
        moves=[("Perles : DIRECT si les perles sont libres.",
                "DIRECT when beads are free."),
               ("Perles : + 8 600 = + 8 (−2,+10) + 6 (+10 −4).",
                "+8 600 = −2,+10 and −4,+10 rod by rod."),
               ("Perles : − 6 500 = − 10 + 4 tige par tige.",
                "−6 500 = −10 + 4 rod by rod.")],
        phases=[("8 min", 8, "Poser et lire les grands nombres · Set "
                 "and read",
                 "Perles : poser 45 730 — 5 tiges, lire à voix haute."),
                ("12 min", 12, "Addition tige par tige · Rod-by-rod +",
                 "Perles : DIRECT, sinon C10 — la tige de gauche "
                 "reçoit 1."),
                ("6 min", 6, "Soustraction et emprunt · − and borrow",
                 "Perles : − 6 = − 10 + 4 ; vérifier chaque tige."),
                ("9 min", 9, "Dictée +/− · +/− dictation",
                 "Perles : « 52 340 moins 6 500 » — C10, écrire "
                 "45 840."),
                ("7 min", 7, "Problèmes de monnaie · Money problems",
                 "Perles : total ou reste — choisir + ou −."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher ; défi « 6 × ? = 4 800 ».")],
        erreurs=[("Oublier la retenue sur la tige de gauche.",
                  "Forgetting the carry on the left rod.",
                  "C10 : dire « +1 à gauche » en la posant."),
                 ("Emprunt non remboursé (tige non remise).",
                  "Borrow not paid back.",
                  "− 10 + 4 : les DEUX gestes, dans cet ordre."),
                 ("Lecture : 45 840 lu « 4 584 ».",
                  "45 840 read as 4 584.",
                  "5 tiges : pointer chaque tige, dire le rang.")]),
    "M8": dict(
        matos=["Boulier du maître (géant)", "Boulier 1:4 par élève",
               "Chrono", "Ardoises"],
        moves=[("Perles : écouter SANS écrire, poser mentalement.",
                "Listen WITHOUT writing, set mentally."),
               ("Perles : montrer le boulier au signal « montre ».",
                "Show the abacus on the signal."),
               ("Perles : écrire, puis refaire dans la tête (anzan).",
                "Write, then redo in the head (anzan).")],
        phases=[("8 min", 8, "Rituel d'écoute · Listening ritual",
                 "Perles : item lu 2 fois — montre · écris · tête."),
                ("12 min", 12, "Dictée de nombres 3–4 chiffres · Number "
                 "dictation",
                 "Perles : poser tige par tige pendant l'écoute."),
                ("6 min", 6, "Dictée de calculs ×/÷ · ×/÷ dictation",
                 "Perles : « 1638 divisé par 9 » — calculer, écrire "
                 "182."),
                ("9 min", 9, "Anzan yeux fermés · Anzan, eyes closed",
                 "Perles : cache le boulier — l'image reste dans la "
                 "tête."),
                ("7 min", 7, "Problèmes énoncés à l'oral · Oral word "
                 "problems",
                 "Perles : réécouter la question avant de calculer."),
                ("3 min", 3, "Auto-évaluation · Self-check",
                 "Perles : cocher ; éval de fin de module.")],
        erreurs=[("Écrire pendant l'écoute (boulier quitté).",
                  "Writing while listening (abacus dropped).",
                  "Étape 1 : montrez — étape 2 : écrivez."),
                 ("Poser 1 638 sur 3 tiges seulement.",
                  "1 638 set on only 3 rods.",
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
                ("12 min", 12, "Entraînement ×/÷ guidé · Guided ×/÷",
                 "Perles : montrer 310 × 3 = 930 au boulier."),
                ("6 min", 6, "Calcul de tête lié · Linked mental maths",
                 "Perles : les mental reflètent le problème du jour."),
                ("9 min", 9, "Dictée : calculs des problèmes · "
                 "Dictation",
                 "Perles : les items = les calculs du problème "
                 "modèle."),
                ("7 min", 7, "Problèmes à 2 étapes · Two-step problems",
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
                  "Une étape à la fois : écrire le résultat d'étape.")]),
    "M10": dict(
        matos=["Perles à partager", "Barres fractions", "Boulier 1:4",
               "Cartes 1/2 1/3 1/4"],
        moves=[("Perles : fraction = partage équitable — ÷ au boulier.",
                "A fraction = an equal share — ÷ on the abacus."),
               ("Perles : 1/3 de 12 = 12 ÷ 3 = 4.",
                "1/3 of 12 = 12 ÷ 3 = 4."),
               ("Perles : 1/2 = 2/4 — même longueur ombrée.",
                "1/2 = 2/4 — same shaded length.")],
        phases=[("8 min", 8, "Partager en parts égales · Share into "
                 "equal parts",
                 "Perles : 12 billes en 3 parts — 1/3 de 12 = 4."),
                ("12 min", 12, "Lire et écrire les fractions · Read, "
                 "write fractions",
                 "Perles : dénominateur = nombre de parts (÷)."),
                ("6 min", 6, "Équivalences 1/2 = 2/4 · Equivalences",
                 "Perles : ÷ le bas, × le haut — même nombre."),
                ("9 min", 9, "Dictée : fractions · Fraction dictation",
                 "Perles : « le tiers de 9 » — 9 ÷ 3, écrire 3."),
                ("7 min", 7, "Problèmes de fractions · Fraction "
                 "problems",
                 "Perles : partager au boulier, vérifier parts "
                 "égales."),
                ("3 min", 3, "Évaluation de fin de module · End-of-"
                 "module test",
                 "Perles : /8 noté — dessin + boulier.")],
        erreurs=[("Parts inégales dans le dessin.",
                  "Unequal parts in the drawing.",
                  "Vérifier à la règle : parts égales d'abord."),
                 ("1/3 de 12 calculé 12 × 3.",
                  "1/3 of 12 computed as 12 × 3.",
                  "« De » = ÷ par le bas : 12 ÷ 3."),
                 ("2/4 de 40 = 40 ÷ 4 (oubli du ×2).",
                  "2/4 of 40 = 40 ÷ 4 (missing ×2).",
                  "÷ le bas PUIS × le haut : 40 ÷ 4 × 2 = 20.")]),
    "M11": dict(
        matos=["Tout le matériel de l'année", "Boulier 5 tiges",
               "Fiches bilan", "Chrono"],
        moves=[("Perles : revoir chaque geste — C5, C10, produits "
                "partiels, warizan.",
                "Revisit every move — C5, C10, partial products, "
                "warizan."),
               ("Perles : fractions = partages équitables ÷.",
                "Fractions = equal shares ÷."),
               ("Perles : pose, calcule, vérifie — le boulier calcule "
                "avec toi.",
                "Set, compute, check — the abacus computes with you.")],
        phases=[("8 min", 8, "Révision guidée de la famille · Guided "
                 "family review",
                 "Perles : refaire le geste clé de la famille."),
                ("12 min", 12, "Entraînement mixte · Mixed practise",
                 "Perles : 4 exercices du jour au boulier."),
                ("6 min", 6, "Calcul de tête toutes techniques · All "
                 "techniques",
                 "Perles : 6 items — dire la technique utilisée."),
                ("9 min", 9, "Dictée de révision · Review dictation",
                 "Perles : mélange ×, ÷, +, − et fractions."),
                ("7 min", 7, "Problèmes de révision · Review problems",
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
    if "share" in sp.get("p1", {}):
        total, groups = sp["p1"]["share"]
        return total // groups, \
            f"1/{groups} de {fmt(total)} = {fmt(total)} ÷ {groups} = " \
            f"{fmt(total // groups)}"
    if sp["S"] == 28:
        return 20, "1/2 de 40 = 2/4 de 40 = 20"
    if sp.get("demo_m10", {}).get("kind") == "recap" and sp.get("eval"):
        lbl, ans = sp["eval"][0]
        return ans, f"{lbl} = {fmt(ans)}"
    if "demo" in sp:
        d = sp["demo"]
        if isinstance(d, int):
            cap = sp["demo_cap"][0] if "demo_cap" in sp else fmt(d)
            return d, cap
        if len(d) == 3:
            total, groups, quot = d
            return quot, f"{fmt(total)} ÷ {groups} = {fmt(quot)}"
        if isinstance(d[0], str):
            a, b = int(d[0]), int(d[1])
            return a * b, f"{fmt(a)} × {b} = {fmt(a * b)}"
        total, div = d
        return total // div, f"{fmt(total)} ÷ {div} = {fmt(total // div)}"
    if sp.get("eval"):
        lbl, ans = sp["eval"][0]
        return ans, f"{lbl} = {fmt(ans)}"
    lbl, ans = sp["mental"][0], sp["ans_c"][0]
    return ans, f"{lbl} = {fmt(ans)}"


def geste_affiche(sp):
    val, cap = geste_val(sp)
    assert 0 <= val <= 99999, val
    tiges = 5 if val >= 10000 else 4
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
         "Abacus · Manuel de l'enseignant · CM1 — AICB · Oak "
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
        text(c, x1 - rep_w / 2, yy + 0.2 * mm, fmt(a),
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
        items = " · ".join(f"{lbl} = {fmt(a)}"
                           for lbl, a in sp["eval"][:4])
        items2 = " · ".join(f"{lbl} = {fmt(a)}"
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
         "FR (provisoire) : cycle 3 CM1, adaptations de l'arrêté du 22 "
         "octobre 2024 (BO n°41) — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : NCERT Class 5, Maths Mela (NCF-SE 2023) — "
         f"{sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"CM1_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CM1 · Manuel S{S} — {sp['titre'][0]} "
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
