#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CI — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 2 tiges, déroulé minuté 25-30 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 3 builders CI (page_gauche/
page_droite avec corrige=True), en miroir du livre.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ci_m1m4 as m14
import build_ci_m5m7 as m57
import build_ci_m8m11 as m811
def fmt(n):
    return f"{n:,}".replace(",", " ")

W, H = 210 * mm, 297 * mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CI")
NIV = 2
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m14.SEANCES, m57.SEANCES, m811.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

import build_kg_m1m2 as g

# pages miroir en couleurs CI (les globals du gabarit restent sur KG)
g.NIV, g.ACC, g.ACC_P = 2, ACCENT[2], ACCENT_PALE[2]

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
        moves=[("Perles : 47 — 4 dizaines à gauche, 7 unités à "
                "droite.",
                "47 — 4 tens on the left rod, 7 ones on the right."),
               ("Perles : 10, 20, 30… la tige des dizaines se "
                "remplit.",
                "10, 20, 30… the tens rod fills up."),
               ("Perles : de 90 à 100 : la dizaine passe au voisin.",
                "from 90 to 100: the ten passes to the neighbour.")],
        phases=[("5 min", 5, "Le soroban et les dizaines · The "
                 "soroban and tens",
                 "Perles : 47 — montrer 4 dizaines, 7 unités."),
                ("8 min", 8, "Lire et écrire jusqu'à 100 · Read and "
                 "write to 100",
                 "Perles : 23, 45, 90 — tige par tige, à voix "
                 "haute."),
                ("4 min", 4, "Bande des nombres · Number band",
                 "Perles : compléter la bande de 1 à 100 par bonds de 1 et de "
                 "10."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes dénombrement · Counting "
                 "problems",
                 "Perles : 2 paniers de 10 — compter par dizaines."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Lire 47 « quarante-dix-sept ».",
                  "Reading 47 as forty-seventeen.",
                  "Une tige = un rang : pointer dizaines puis "
                  "unités."),
                 ("Compter 10 en posant 10 perles d'un coup.",
                  "Setting 10 as ten beads at once.",
                  "D'abord 9, puis l'échange : 10 perles = 1 "
                  "dizaine."),
                 ("Confondre 12 et 21 au boulier.",
                  "Mixing up 12 and 21.",
                  "Les dizaines à gauche : montrer les deux, "
                  "comparer.")]),
    "M2": dict(
        matos=["Bouliers 2 tiges", "Cartes 11-20", "Tableau",
               "Ardoises"],
        moves=[("Perles : 11 = une dizaine et une unité « de plus ».",
                "11 = one ten and one more."),
               ("Perles : 15 = 10 + 5 — la dizaine d'abord.",
                "15 = 10 + 5 — the ten first."),
               ("Perles : 19, puis 20 — la tige des unités est pleine.",
                "19, then 20 — the ones rod is full.")],
        phases=[("5 min", 5, "Nombres de 11 à 20 · Numbers 11 to 20",
                 "Perles : 11, 15, 19 — dizaine toujours posée "
                 "d'abord."),
                ("8 min", 8, "Décomposer et comparer · Decompose "
                 "and compare",
                 "Perles : 10 + 5 = 15 ; comparer 13 et 18 au "
                 "boulier."),
                ("4 min", 4, "Compter de 11 à 20 et à rebours · "
                 "Count on and back",
                 "Perles : bonds de 1, bonds de 2 — après/before."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes groupe de 10 · Tens-group "
                 "problems",
                 "Perles : 1 paquet de 10 + 3 — compter."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Écrire 11 « 101 ».",
                  "Writing 11 as 101.",
                  "Une dizaine = 1 perle du ciel sur la tige de "
                  "gauche."),
                 ("Oublier la dizaine dans 17.",
                  "Forgetting the ten in 17.",
                  "Poser la dizaine d'abord, puis les unités."),
                 ("17 et 71 confondus.",
                  "17 and 71 mixed up.",
                  "Au CI on reste 0-20 : montrer les deux au "
                  "boulier.")]),
    "M3": dict(
        matos=["Bouliers 2 tiges", "Bande 1-100", "Tableau",
               "Ardoises"],
        moves=[("Perles : 45 — 4 dizaines, puis 5 unités.",
                "45 — 4 tens, then 5 ones."),
               ("Perles : 10 dizaines = 100 — la tige des dizaines "
                "pleine.",
                "10 tens = 100 — the tens rod full."),
               ("Perles : de 60 à 70 — la dizaine passe à gauche.",
                "from 60 to 70 — the ten passes left.")],
        phases=[("5 min", 5, "Nombres jusqu'à 100 · Numbers to 100",
                 "Perles : 23, 45, 70 — tige par tige."),
                ("8 min", 8, "Dizaines et unités · Tens and ones",
                 "Perles : décomposer 47 = 40 + 7 au boulier."),
                ("4 min", 4, "Compter par bonds · Count in hops",
                 "Perles : bonds de 5 et de 10 sur la bande."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("4 min", 4, "Problèmes dizaines · Tens problems",
                 "Perles : 3 paquets de 10 + 5 — compter."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Écrire 45 « 405 ».",
                  "Writing 45 as 405.",
                  "Deux tiges = deux chiffres, jamais plus."),
                 ("Compter 49, 50 : blocage.",
                  "Getting stuck between 49 and 50.",
                  "Au boulier : échange visible, la dizaine "
                  "passe."),
                 ("70 lu « sept ».",
                  "70 read as seven.",
                  "Une tige pleine de dizaines : 7 dizaines = "
                  "70.")]),
    "M4": dict(
        matos=["Bouliers 2 tiges", "Cartes additions", "Tableau",
               "Ardoises"],
        moves=[("Perles : 34 + 25 — unités 4+5, puis dizaines "
                "3+2.",
                "34 + 25 — ones 4+5, then tens 3+2."),
               ("Perles : aucune tige ne déborde : sans "
                "retenue.",
                "No rod overflows: no carry."),
               ("Perles : vérifier — 59 se lit d'un regard.",
                "Check — 59 reads at a glance.")],
        phases=[("5 min", 5, "Addition sans retenue · Adding "
                 "without carry",
                 "Perles : 34 + 25 — unités puis dizaines."),
                ("8 min", 8, "Additions variées · Mixed addition",
                 "Perles : 12+7, 50+30 — montrer chaque "
                 "étape."),
                ("4 min", 4, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier, refaire dans la "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes addition · Addition "
                 "problems",
                 "Perles : deux paniers de 10 — total."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Ajouter les unités aux dizaines (34+25 = 513).",
                  "Adding ones to tens (34+25 = 513).",
                  "Une opération par tige : unités d'abord."),
                 ("Retenir 10 sur la tige (retenue).",
                  "Carrying ten on a rod.",
                  "Au CI : toujours sans retenue — vérifier "
                  "4+5 ≤ 9."),
                 ("Oublier de vérifier au boulier.",
                  "Skipping the abacus check.",
                  "Chaque réponse se montre au boulier.")]),
    "M5": dict(
        matos=["Bouliers 2 tiges", "Cartes soustractions",
               "Tableau", "Ardoises"],
        moves=[("Perles : 45 − 23 — enlève 3 unités, puis 2 "
                "dizaines.",
                "45 − 23 — take away 3 ones, then 2 tens."),
               ("Perles : jamais en dessous de zéro : sans "
                "emprunt.",
                "Never below zero: no borrow."),
               ("Perles : vérifier en remettant : 22 + 23 = 45.",
                "Check by putting back: 22 + 23 = 45.")],
        phases=[("5 min", 5, "Soustraction sans emprunt · "
                 "Subtracting",
                 "Perles : 45 − 23 — démonstration au "
                 "boulier."),
                ("8 min", 8, "Soustractions variées · Mixed "
                 "subtraction",
                 "Perles : 70−40, 38−15 — enlever unités "
                 "d'abord."),
                ("4 min", 4, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier, refaire dans la "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes retrait · Take-away "
                 "problems",
                 "Perles : 45 billes, on enlève 23 — reste."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Soustraire les dizaines aux unités.",
                  "Subtracting tens from ones.",
                  "Une tige à la fois : unités d'abord."),
                 ("Emprunter (3 − 5).",
                  "Borrowing (3 − 5).",
                  "Au CI : sans emprunt — vérifier a > b avant "
                  "de poser."),
                 ("Réponse sans vérification inverse.",
                  "No inverse check.",
                  "Remettre : reste + enlevé = départ.")]),
    "M6": dict(
        matos=["Bouliers 2 tiges", "Cartes dizaines/unités",
               "Tableau", "Ardoises"],
        moves=[("Perles : dans 47, le 4 vaut 40 — 4 dizaines.",
                "In 47, the 4 is 40 — 4 tens."),
               ("Perles : 90 = 9 dizaines, zéro unité.",
                "90 = 9 tens, zero ones."),
               ("Perles : 83 > 38 — plus de dizaines.",
                "83 > 38 — more tens.")],
        phases=[("5 min", 5, "Valeur des chiffres · Place value",
                 "Perles : 47 — le 4 vaut 40, le 7 vaut 7."),
                ("8 min", 8, "Écrire et comparer · Write and "
                 "compare",
                 "Perles : 38 contre 83 — comparer les "
                 "dizaines."),
                ("4 min", 4, "Calcul de tête · Mental maths",
                 "Perles : décomposer puis recomposer."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes valeur · Place-value "
                 "problems",
                 "Perles : 5 pièces de 10 + 3 pièces de 1."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Le 4 de 47 vaut 4.",
                  "The 4 of 47 is worth 4.",
                  "Sa tige est celle des dizaines : 4 dizaines = "
                  "40."),
                 ("Comparer chiffre à chiffre sans les dizaines.",
                  "Comparing digits without tens.",
                  "Dizaines d'abord — montrer les deux "
                  "bouliers."),
                 ("Écrire 90 « 9 ».",
                  "Writing 90 as 9.",
                  "Zéro unités : la tige vide compte aussi.")]),
    "M7": dict(
        matos=["Bouliers 2 tiges", "Cartes nombres", "Tableau",
               "Ardoises"],
        moves=[("Perles : ranger 9, 2, 7 — du plus petit au plus "
                "grand.",
                "Order 9, 2, 7 — smallest to greatest."),
               ("Perles : 60 = 60 — les mêmes tiges pleines.",
                "60 = 60 — the same rods full."),
               ("Perles : dizaines d'abord pour comparer.",
                "Tens first to compare.")],
        phases=[("5 min", 5, "Ordres croissant/décroissant · "
                 "Ordering",
                 "Perles : 3 nombres au boulier, les ranger."),
                ("8 min", 8, "Comparer et égalités · Compare and "
                 "equalities",
                 "Perles : 39 contre 93 ; 60 contre 60."),
                ("4 min", 4, "Calcul de tête · Mental maths",
                 "Perles : comparer avant de calculer."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes ordre · Ordering problems",
                 "Perles : 36, 63, 44 — le plus petit."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Comparer par le premier chiffre vu.",
                  "Comparing by first digit seen.",
                  "Ranger les bouliers : les dizaines "
                  "d'abord."),
                 ("Croissant et décroissant confondus.",
                  "Ascending and descending mixed up.",
                  "Mimer la montée puis la descente avec les "
                  "perles."),
                 ("Égalité lue « différent ».",
                  "Reading 60 = 60 as different.",
                  "Mêmes tiges pleines = nombres égaux.")]),
    "M8": dict(
        matos=["Bouliers 2 tiges", "Bande 1-100", "Tableau",
               "Ardoises"],
        moves=[("Perles : « 30 » — 3 dizaines, zéro unité.",
                "« 30 » — 3 tens, zero ones."),
               ("Perles : « 47 » — 4 dizaines puis 7 unités.",
                "« 47 » — 4 tens then 7 ones."),
               ("Perles : j'entends, je pose, j'écris.",
                "I hear, I set, I write.")],
        phases=[("5 min", 5, "Écouter les dizaines · Listening "
                 "for tens",
                 "Perles : 30, 50, 90 — la tige des dizaines."),
                ("8 min", 8, "Écouter et écrire 0-100 · Listen "
                 "and write",
                 "Perles : chaque nombre dicté 2 fois."),
                ("4 min", 4, "Calcul de tête · Mental maths",
                 "Perles : anzan — l'image du boulier."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes écoute · Listening "
                 "problems",
                 "Perles : « 35 » — 3 dizaines et 5 unités."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Poser 47 en entendant « 37 ».",
                  "Setting 47 hearing 37.",
                  "Refaire dire : dizaines puis unités."),
                 ("Écrire le mot au lieu du chiffre.",
                  "Writing the word instead of digits.",
                  "Au boulier on pose, on écrit des "
                  "chiffres."),
                 ("Oublier de montrer au boulier.",
                  "Not showing the abacus.",
                  "Montrer, puis écrire — toujours.")]),
    "M9": dict(
        matos=["Formes cartonnées", "Bouliers 2 tiges", "Feuilles",
               "Ardoises"],
        moves=[("Perles : compter les côtés — 3, 4, 5.",
                "Count the sides — 3, 4, 5."),
               ("Perles : plier en deux — les moitiés "
                "pareilles.",
                "Fold in two — equal halves."),
               ("Perles : 4+4 = 8 — deux carrés, huit côtés.",
                "4+4 = 8 — two squares, eight sides.")],
        phases=[("5 min", 5, "Formes et côtés · Shapes and "
                 "sides",
                 "Perles : compter triangle 3, carré 4, étoile "
                 "5."),
                ("8 min", 8, "Symétrie — observation · "
                 "Symmetry",
                 "Perles : plier une feuille — moitiés "
                 "pareilles."),
                ("4 min", 4, "Calcul de tête · Mental maths",
                 "Perles : côtés + calculs — mélange."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes côtés · Side problems",
                 "Perles : 2 carrés — 4+4 = 8 côtés."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Carré et rectangle confondus.",
                  "Square and rectangle mixed up.",
                  "Le carré a 4 côtés pareils — montrer les "
                  "deux."),
                 ("Compter les sommets au lieu des côtés.",
                  "Counting corners, not sides.",
                  "Passer le doigt le long du côté."),
                 ("Symétrie = « même chose ».",
                  "Symmetry as « the same ».",
                  "Plier en deux : les deux moitiés "
                  "correspondent.")]),
    "M10": dict(
        matos=["Pièces factices 10 FCFA", "Bouliers 2 tiges",
               "Tableau", "Ardoises"],
        moves=[("Perles : 6 pièces de 10 — 10, 20, 30, 40, 50, "
                "60.",
                "6 ten-coins — 10, 20, 30, 40, 50, 60."),
               ("Perles : 80 − 30 = 50 — dizaines ensemble.",
                "80 − 30 = 50 — tens together."),
               ("Perles : 50 + 20 puis − 10 — étapes.",
                "50 + 20 then − 10 — step by step.")],
        phases=[("5 min", 5, "La monnaie FCFA · FCFA money",
                 "Perles : pièces de 10 — compter par "
                 "dizaines."),
                ("8 min", 8, "Applications de la classe · "
                 "Classroom uses",
                 "Perles : crayons, perles — ajouter et "
                 "enlever."),
                ("4 min", 4, "Calcul de tête · Mental maths",
                 "Perles : anzan — calculs de dizaines."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes monnaie · Money "
                 "problems",
                 "Perles : dépenser, rendre — soustraire."),
                ("3 min", 3, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Compter les pièces une à une.",
                  "Counting coins one by one.",
                  "Bonds de 10 : 10, 20, 30… au "
                  "boulier."),
                 ("Rendu = dépensé − payé.",
                  "Change = spent − paid.",
                  "Le rendu est positif : payé − "
                  "dépensé."),
                 ("Réponse sans unité FCFA.",
                  "Answer without FCFA.",
                  "L'unité fait partie de la "
                  "réponse.")]),
    "M11": dict(
        matos=["Bouliers 2 tiges", "Fiches bilan", "Tableau",
               "Ardoises"],
        moves=[("Perles : tout l'année tient sur 2 tiges.",
                "The whole year fits on 2 rods."),
               ("Perles : sans retenue, sans emprunt.",
                "No carry, no borrow."),
               ("Perles : chaque réponse se montre au "
                "boulier.",
                "Every answer is shown on the abacus.")],
        phases=[("5 min", 5, "Révision bouliers et bandes · "
                 "Review",
                 "Perles : 83, 56, 92 — lire et écrire."),
                ("8 min", 8, "Révision calculs et problèmes · "
                 "Review sums",
                 "Perles : 53+34, 87−45 — sans "
                 "retenue/emprunt."),
                ("4 min", 4, "Révision formes et monnaie · "
                 "Review shapes",
                 "Perles : côtés + FCFA — tout "
                 "mélange."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("4 min", 4, "Problèmes de l'année · Year "
                 "problems",
                 "Perles : étapes — une étape à la "
                 "fois."),
                ("3 min", 3, "Bilan noté /8 · Scored check-up",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Mélanger les techniques.",
                  "Mixing up the techniques.",
                  "Nommer la technique avant de "
                  "calculer."),
                 ("Retenue ou emprunt par réflexion.",
                  "Carrying or borrowing by habit.",
                  "Au CI : vérifier tige par tige avant de "
                  "poser."),
                 ("Bilan : répondre sans montrer le "
                  "boulier.",
                  "Answering without showing.",
                  "Chaque réponse se montre au "
                  "boulier.")]),
}

OBJ = {
    1: ("Read the abacus 0-99: tens rod, ones rod.",
        "Lire le boulier 0-99 : tige des dizaines, tige des "
        "unités.", "lecture 0-99 · dizaine d'abord"),
    2: ("First self-check: the soroban 0-99 — /8.",
        "Premier « Je fais le point » : le soroban 0-99 — noté "
        "/8.", "lecture + éval /8"),
    3: ("Numbers 11 to 20: one ten and some ones.",
        "Nombres de 11 à 20 : une dizaine et des unités.",
        "décomposition 10+n"),
    4: ("Decompose and compare 11-20.",
        "Décomposer et comparer 11-20.",
        "10+n · plus grand/plus petit"),
    5: ("Self-check: 11-20 — /8.",
        "Bilan : 11-20 — noté /8.", "11-20 + éval /8"),
    6: ("Numbers to 100: read, write, complete the band.",
        "Nombres jusqu'à 100 : lire, écrire, compléter la "
        "bande.", "0-100 · bande des nombres"),
    7: ("Tens and ones: decompose any number to 100.",
        "Dizaines et unités : décomposer jusqu'à 100.",
        "décomposition 0-100"),
    8: ("Self-check: numbers to 100 — /8.",
        "Bilan : jusqu'à 100 — noté /8.", "0-100 + éval /8"),
    9: ("Add without carry: ones first, then tens.",
        "Additionner sans retenue : unités d'abord, puis "
        "dizaines.", "sans retenue"),
    10: ("Mixed addition practice, still no carry.",
         "Additions variées, toujours sans retenue.",
         "addition + vérification"),
    11: ("Self-check: adding without carry — /8.",
         "Bilan : addition sans retenue — noté /8.",
         "addition + éval /8"),
    12: ("Subtract without borrow: never below zero.",
         "Soustraire sans emprunt : jamais sous zéro.",
         "sans emprunt"),
    13: ("Mixed subtraction practice, still no borrow.",
         "Soustractions variées, toujours sans emprunt.",
         "retrait + vérification"),
    14: ("Self-check: subtracting without borrow — /8.",
         "Bilan : soustraction sans emprunt — noté /8.",
         "soustraction + éval /8"),
    15: ("Place value: the 4 of 47 is 40.",
         "Valeur des chiffres : le 4 de 47 vaut 40.",
         "dizaines · unités"),
    16: ("Write and compare: greater has more tens.",
         "Écrire et comparer : le plus grand a plus de "
         "dizaines.", "comparaison"),
    17: ("Self-check: place value — /8.",
         "Bilan : la valeur des chiffres — noté /8.",
         "valeur + éval /8"),
    18: ("Order numbers: smallest first, greatest first.",
         "Ordonner : croissant et décroissant.",
         "croissant · décroissant"),
    19: ("Compare and equalities: 60 = 60.",
         "Comparer et égalités : 60 = 60.",
         "égalité · comparaison"),
    20: ("Self-check: comparing and ordering — /8.",
         "Bilan : comparer et ordonner — noté /8.",
         "ordres + éval /8"),
    21: ("Listen for tens: 10, 20… 100.",
         "Écouter les dizaines : 10, 20… 100.",
         "j'entends · je pose"),
    22: ("Listen and write any number to 100.",
         "Écouter et écrire tout nombre jusqu'à 100.",
         "j'entends · j'écris"),
    23: ("Self-check: listening 0-100 — /8.",
         "Bilan : l'écoute 0-100 — noté /8.",
         "écoute + éval /8"),
    24: ("Shapes and sides: triangle 3, square 4, star 5.",
         "Formes et côtés : triangle 3, carré 4, étoile 5.",
         "observation des formes"),
    25: ("Symmetry: fold in two, equal halves.",
         "Symétrie : plier en deux, moitiés pareilles.",
         "observation"),
    26: ("Self-check: shapes and symmetry — /8.",
         "Bilan : formes et symétrie — noté /8.",
         "formes + éval /8"),
    27: ("FCFA money: count ten-coins by tens.",
         "La monnaie FCFA : compter les pièces de 10.",
         "bonds de 10"),
    28: ("Uses: pencils, beads, FCFA — choose + or −.",
         "Applications : crayons, perles, FCFA — choisir + "
         "ou −.", "choix de l'opération"),
    29: ("Self-check: uses and money — /8.",
         "Bilan : applications et monnaie — noté /8.",
         "monnaie + éval /8"),
    30: ("Review: abacuses and bands 0-100.",
         "Réviser : bouliers et bandes 0-100.",
         "lecture · bande"),
    31: ("Review: add and subtract, no carry no borrow.",
         "Réviser : + et −, sans retenue ni emprunt.",
         "calculs de l'année"),
    32: ("Review: shapes and money together.",
         "Réviser : formes et monnaie ensemble.",
         "côtés · FCFA"),
    33: ("Check-up 1: everything together — /8.",
         "Bilan 1 : tout ensemble — noté /8.",
         "tout mélangé"),
    34: ("Review: problems and dictation.",
         "Réviser : problèmes et dictées.",
         "j'entends · je résous"),
    35: ("Final check-up: the CI year — /8.",
         "Bilan final : l'année CI — noté /8.",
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
    1: (47, "47 : 4 dizaines et 7 unités"),
    2: (35, "35 : le point soroban"),
    3: (15, "15 = 10 + 5 : une dizaine et 5 unités"),
    4: (13, "13 et 18 : comparer"),
    5: (20, "20 : une dizaine pleine, le point 11-20"),
    6: (45, "45 : jusqu'à 100"),
    7: (47, "47 = 40 + 7 : dizaines et unités"),
    8: (90, "90 : le point 0-100"),
    9: (59, "34 + 25 = 59 : sans retenue"),
    10: (80, "50 + 30 = 80 : le point addition"),
    11: (77, "12 + 34 = 46 ; 41 + 25 = 66…"),
    12: (22, "45 − 23 = 22 : sans emprunt"),
    13: (51, "96 − 45 = 51 : le point soustraction"),
    14: (54, "78 − 24 = 54 : le point"),
    15: (47, "47 : le 4 vaut 40"),
    16: (83, "83 > 38 : plus de dizaines"),
    17: (70, "7 dizaines = 70 : le point valeur"),
    18: (45, "9, 2, 45 : ranger"),
    19: (60, "60 = 60 : égalité"),
    20: (62, "62 > 26 : le point comparer"),
    21: (30, "30 : j'entends, je pose"),
    22: (47, "47 : j'entends, j'écris"),
    23: (91, "91 : le point écoute"),
    24: (33, "3, 4, 5 : les côtés"),
    25: (64, "46 et 64 : symétrie"),
    26: (45, "triangle, carré, étoile : le point"),
    27: (60, "6 pièces de 10 = 60 FCFA"),
    28: (57, "34 + 23 = 57 crayons"),
    29: (68, "45 + 23 = 68 : le point"),
    30: (92, "92 = 9 dizaines et 2 unités"),
    31: (79, "43 + 36 = 79 : révision"),
    32: (10, "2 triangles + 1 carré = 10 côtés"),
    33: (74, "7 dizaines et 4 unités : bilan"),
    34: (38, "38 : dictée"),
    35: (47, "47 : le bilan final"),
}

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
         "Abacus · Manuel de l'enseignant · CI — AICB · Oak "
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
         "FR (provisoire) : cours préparatoire CI — adaptations pour la "
         "classe bilingue — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : international primary — Grade 1, place value to 100 — "
         f"{sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"CI_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CI · Manuel S{S} — {sp['titre'][0]} "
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
