#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CP — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 3 tiges, déroulé minuté 35-40 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 3 builders CE1 (page_gauche/
page_droite avec corrige=True), en miroir du livre. Technique CE1 :
DIRECT + ami de 5 (C5) + échange de 10 (C10), jusqu'à 1000.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ce1_m1m4 as m14
import build_ce1_m5m8 as m57
import build_ce1_m9m11 as m811
def fmt(n):
    return f"{n:,}".replace(",", " ")

W, H = 210 * mm, 297 * mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE1")
NIV = 4
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m14.SEANCES, m57.SEANCES, m811.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

import build_kg_m1m2 as g

# pages miroir en couleurs CE1 (les globals du gabarit restent sur KG)
g.NIV, g.ACC, g.ACC_P = 4, ACCENT[4], ACCENT_PALE[4]

PAGE_FN = {}
for S in ALL:
    PAGE_FN[S] = (g.page_gauche, g.page_droite)

# ---------------------------------------------------------------- pédagogie par module
# moves : 3 lignes « Perles : … » affichées à côté du soroban du geste
# phases : (minute, min, descriptif, geste de perles) — A..F fixes
# erreurs : (fr, en, remède)
PED = {
    "M1": dict(
        matos=["Bouliers 3 tiges", "Bande 1-100", "Tableau",
               "Ardoises"],
        moves=[("Perles : 245 — 2 centaines, 4 dizaines, 5 unités.",
                "245 — 2 hundreds, 4 tens, 5 ones."),
               ("Perles : 999 — les trois tiges pleines.",
                "999 — all three rods full."),
               ("Perles : 100 = 10 dizaines : la centaine passe à "
                "gauche.",
                "100 = 10 tens: the hundred passes to the left.")],
        phases=[("5 min", 5, "Les trois tiges · The three rods",
                 "Perles : 245, 308, 152 — tige par tige, à voix "
                 "haute."),
                ("9 min", 9, "Lire 0-999 et l'échange de la centaine · Read "
                 "0-999",
                 "Perles : poser 10 dizaines — la centaine passe."),
                ("5 min", 5, "Bande des nombres · Number band",
                 "Perles : compléter la bande par bonds de 1 et de "
                 "10."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("5 min", 5, "Problèmes dénombrement · Counting "
                 "problems",
                 "Perles : 2 paniers de 10 — compter par dizaines."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Lire 245 « 24-5 ».",
                  "Reading 245 as twenty-four five.",
                  "Une tige = un rang : centaines, dizaines, "
                  "unités."),
                 ("Oublier le zéro dans 308.",
                  "Forgetting the zero in 308.",
                  "Tige vide = 0 : la montrer au boulier."),
                 ("Confondre 305 et 350.",
                  "Mixing up 305 and 350.",
                  "Montrer les deux au boulier : le rang "
                  "décide.")]),
    "M2": dict(
        matos=["Bouliers 3 tiges", "Bande 1-100", "Tableau",
               "Ardoises"],
        moves=[("Perles : 999, puis « et 1 de plus » — l'échange de "
                "la centaine.",
                "999, then one more — the hundred exchange."),
               ("Perles : 500 = 5 centaines, zéro ailleurs.",
                "500 = 5 hundreds, zero elsewhere."),
               ("Perles : de 900 à 1000 de 100 en 100.",
                "From 900 to 1000 in hundreds.")],
        phases=[("5 min", 5, "La suite jusqu'à 1000 · To 1000",
                 "Perles : 995, 996… 1000 — l'échange de la "
                 "centaine."),
                ("9 min", 9, "Centaines, dizaines, unités · Hundreds, tens, "
                 "ones",
                 "Perles : décomposer 483 = 400 + 80 + 3."),
                ("5 min", 5, "Compter par bonds · Count in hops",
                 "Perles : bonds de 5, 10, 100 sur la bande."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes centaines · Hundreds "
                 "problems",
                 "Perles : 9 centaines de perles — compter."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Écrire 483 « 40083 ».",
                  "Writing 483 as 40083.",
                  "Trois tiges = trois chiffres."),
                 ("Blocage à 999 vers 1000.",
                  "Getting stuck at 999 to 1000.",
                  "Au boulier : les trois tiges pleines, puis la "
                  "4e perle de centaine sort du cadre — dire "
                  "« mille »."),
                 ("Confondre 60 et 600.",
                  "Mixing up 60 and 600.",
                  "Montrer la tige : 6 dizaines = 60, 6 centaines "
                  "= 600.")]),
    "M3": dict(
        matos=["Bouliers 3 tiges", "Cartes additions", "Tableau",
               "Ardoises"],
        moves=[("Perles : 213 + 125 — unités, dizaines, centaines, "
                "tige par tige.",
                "213 + 125 — ones, tens, hundreds, rod by rod."),
               ("Perles : aucune tige ne déborde : sans retenue.",
                "No rod overflows: no carry."),
               ("Perles : vérifier — 338 se lit d'un regard.",
                "Check — 338 reads at a glance.")],
        phases=[("5 min", 5, "Addition sans retenue · Adding without "
                 "carry",
                 "Perles : 34 + 25 — unités puis dizaines."),
                ("9 min", 9, "Addition 3 chiffres · Three-digit addition",
                 "Perles : 213 + 125 — montrer chaque tige."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier, refaire dans la "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes addition · Addition "
                 "problems",
                 "Perles : 123 + 245 — tige par tige."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Ajouter les unités aux dizaines.",
                  "Adding ones to tens.",
                  "Une opération par tige : unités d'abord."),
                 ("Retenir 10 sur la tige (retenue).",
                  "Carrying ten on a rod.",
                  "Ici sans retenue : vérifier chaque tige ≤ 9 "
                  "avant de poser."),
                 ("Oublier la tige des centaines.",
                  "Forgetting the hundreds rod.",
                  "Centaines en dernier — ou d'abord, mais jamais "
                  "oubliées.")]),
    "M4": dict(
        matos=["Bouliers 3 tiges", "Cartes soustractions",
               "Tableau", "Ardoises"],
        moves=[("Perles : 879 − 306 — enlève 6, 0, 3 tige par "
                "tige.",
                "879 take 306 — take 6, 0, 3 rod by rod."),
               ("Perles : jamais en dessous de zéro : sans "
                "emprunt.",
                "Never below zero: no borrow."),
               ("Perles : vérifier en remettant : 573 + 306 = "
                "879.",
                "Check by putting back: 573 + 306 = 879.")],
        phases=[("5 min", 5, "Soustraction sans emprunt · "
                 "Subtracting",
                 "Perles : 45 − 23 — démonstration au "
                 "boulier."),
                ("9 min", 9, "Soustraction 3 chiffres · Three-digit "
                 "subtraction",
                 "Perles : 879 − 306 — tige par tige."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier, refaire dans la "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes retrait · Take-away "
                 "problems",
                 "Perles : 468 billes, on enlève 213 — reste."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Soustraire les dizaines aux unités.",
                  "Subtracting tens from ones.",
                  "Une tige à la fois : unités d'abord."),
                 ("Emprunter (3 − 5).",
                  "Borrowing (3 − 5).",
                  "Ici sans emprunt : vérifier chiffre à chiffre "
                  "avant de poser ; l'échange viendra au M7."),
                 ("Réponse sans vérification inverse.",
                  "No inverse check.",
                  "Remettre : reste + enlevé = départ.")]),
    "M5": dict(
        matos=["Bouliers 3 tiges", "Cartes amis de 10", "Tableau",
               "Ardoises"],
        moves=[("Perles : 7 terres + 3 terres = 10 — la dizaine "
                "passe.",
                "7 earths + 3 earths = 10 — the ten passes."),
               ("Perles : l'ami de 8 est 2 — la tige se remplit.",
                "The friend of 8 is 2 — the rod fills up."),
               ("Perles : 10 terres sur une tige = interdit — "
                "échange.",
                "10 earths on one rod = not allowed — exchange.")],
        phases=[("5 min", 5, "Les amis de 10 · Friends of 10",
                 "Perles : 1+9, 2+8… 5+5 — la tige pleine."),
                ("8 min", 8, "Dix, plus et moins · Ten, plus and minus",
                 "Perles : 10+7, 12−4 — la dizaine "
                 "aide."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher, dire l'ami de 10 de 3, 7, "
                 "9…"),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes amis de 10 · "
                 "Friends-of-10 problems",
                 "Perles : 7 + ? = 10 — l'ami se montre au "
                 "boulier."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Poser 10 terres sur une tige.",
                  "Setting 10 earths on one rod.",
                  "Dix terres = 1 dizaine : échanger "
                  "immédiatement."),
                 ("Dire 11 et 12 amis de 10.",
                  "Calling 11 and 12 friends of 10.",
                  "Les amis de 10 : 1+9, 2+8, 3+7, 4+6, "
                  "5+5."),
                 ("Oublier l'échange à 10 en comptant.",
                  "Skipping the exchange at 10.",
                  "Compter au boulier : l'échange se voit, "
                  "dizaine passe.")]),
    "M6": dict(
        matos=["Bouliers 3 tiges", "Cartes additions C10",
               "Tableau", "Ardoises"],
        moves=[("Perles : 68 + 7 — terres pleines ! Échange 10 "
                "terres = 1 dizaine.",
                "68 + 7 — earths full! Exchange 10 earths = 1 "
                "ten."),
               ("Perles : 47 + 8 : 47 + 3 = 50, puis 50 + 5 = "
                "55.",
                "47 + 8: 47 + 3 = 50, then 50 + 5 = 55."),
               ("Perles : vérifier — 55 se lit d'un regard.",
                "Check — 55 reads at a glance.")],
        phases=[("5 min", 5, "Ajouter 9, 8, 7, 6 · Add 9, 8, 7, "
                 "6",
                 "Perles : 68 + 7 — l'échange passe la "
                 "dizaine."),
                ("9 min", 9, "Additions C10 à deux chiffres · Two-digit "
                 "C10",
                 "Perles : 47 + 8 — dizaines d'abord, échange "
                 "ensuite."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher, dire « ami de 10, puis "
                 "continue »."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes C10 · C10 word problems",
                 "Perles : 48 + 7 — l'échange se montre au "
                 "boulier."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Poser 10 terres au lieu d'échanger.",
                  "Setting 10 earths instead of exchanging.",
                  "10 terres = 1 dizaine : l'échange est "
                  "obligatoire."),
                 ("Ajouter k sans compléter à 10 d'abord.",
                  "Adding k without filling to 10 first.",
                  "Ami de 10, puis le reste : 47 + 3 + "
                  "5."),
                 ("Oublier les dizaines (47+8 = 15).",
                  "Forgetting the tens.",
                  "Dizaines posées d'abord — l'échange les "
                  "augmente de 1.")]),
    "M7": dict(
        matos=["Bouliers 3 tiges", "Cartes soustractions C10",
               "Tableau", "Ardoises"],
        moves=[("Perles : 52 − 8 — pas assez de terres ! Échange 1 "
                "dizaine = 10 terres.",
                "52 take 8 — not enough earths! Exchange 1 ten = "
                "10 earths."),
               ("Perles : 12 − 8 = 4, puis 4 dizaines restent.",
                "12 take 8 = 4, then 4 tens stay."),
               ("Perles : les centaines ne bougent pas.",
                "The hundreds do not move.")],
        phases=[("5 min", 5, "Enlever 9, 8, 7, 6 — C10 · Take "
                 "away 9-6",
                 "Perles : 52 − 8 — échange puis "
                 "retrait."),
                ("9 min", 9, "Soustractions C10 à deux chiffres · "
                 "Two-digit C10",
                 "Perles : 245 − 8 — centaines posées."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher, dire « échange 1 dizaine, "
                 "retire »."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes C10 · C10 problems",
                 "Perles : 78 − 9 — l'échange se montre au "
                 "boulier."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Retirer la dizaine sans la défaire en terres.",
                  "Taking the ten without breaking it into "
                  "earths.",
                  "Échange = 1 dizaine devient 10 terres — deux "
                  "gestes."),
                 ("C10 alors que les terres suffisent.",
                  "Using C10 when earths are enough.",
                  "Terres suffisent = DIRECT (M4)."),
                 ("Décaler les dizaines après l'échange.",
                  "Shifting tens after the exchange.",
                  "Pointe la tige des dizaines : 4 dizaines "
                  "restent.")]),
    "M8": dict(
        matos=["Bouliers 3 tiges", "Cartes mixtes +/−",
               "Tableau", "Ardoises"],
        moves=[("Perles : terres libres ? DIRECT.",
                "Earths free? Direct."),
               ("Perles : ami de 5 ? C5. Terres pleines ? "
                "C10.",
                "Friend of 5? C5. Earths full? C10."),
               ("Perles : dire la technique avant de "
                "poser.",
                "Say the method before moving beads.")],
        phases=[("5 min", 5, "Choisir la technique · Choosing the "
                 "method",
                 "Perles : 34 + 23 DIRECT, 47 + 9 C10 — comparer "
                 "deux cartes."),
                ("9 min", 9, "Retenues simples · Simple regrouping",
                 "Perles : 137 + 8, 224 − 9 — un échange à la "
                 "fois."),
                ("6 min", 6, "Calcul de tête · Mental maths",
                 "Perles : cacher, annoncer DIRECT, C5 ou "
                 "C10."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes au choix · Choose-the-"
                 "method problems",
                 "Perles : + ou − ? la question "
                 "décide."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Toujours C10, même sans besoin.",
                  "Always C10, even when not needed.",
                  "Terres libres = DIRECT ; ami de 5 = C5 ; sinon "
                  "C10."),
                 ("Deux échanges en même temps.",
                  "Two exchanges at once.",
                  "Un échange à la fois : terminer la tige avant "
                  "la suivante."),
                 ("Technique annoncée, geste oublié.",
                  "Method said, gesture forgotten.",
                  "Annoncer PUIS montrer au boulier — les "
                  "deux.")]),
    "M9": dict(
        matos=["Bouliers 3 tiges", "Cartes nombres", "Tableau",
               "Ardoises"],
        moves=[("Perles : 748 — j'entends, je pose, "
                "j'écris.",
                "748 — I hear, I set, I write."),
               ("Perles : 305 — tige vide au milieu.",
                "305 — empty rod in the middle."),
               ("Perles : dictée C10 — l'échange se "
                "prépare.",
                "C10 dictation — get ready to exchange.")],
        phases=[("5 min", 5, "J'entends — nombres · I hear — "
                 "numbers",
                 "Perles : 62, 305, 748 — pose puis "
                 "écris."),
                ("9 min", 9, "J'entends — calculs C10 · I hear — C10 "
                 "sums",
                 "Perles : dictée de calculs — l'élève "
                 "répète la technique."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier — anzan."),
                ("6 min", 6, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes dictés · Spoken word "
                 "problems",
                 "Perles : écouter 2 fois, boulier "
                 "fermé."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Poser avant la fin de la phrase.",
                  "Setting before the sentence ends.",
                  "Écouter jusqu'au bout, puis poser une "
                  "fois."),
                 ("Écrire 748 « 784 ».",
                  "Writing 748 as 784.",
                  "Centaines d'abord : répéter le nombre avant "
                  "d'écrire."),
                 ("Dictée C10 : oublier l'échange.",
                  "C10 dictation: exchange forgotten.",
                  "Dire « échange » à voix basse avant de "
                  "poser.")]),
    "M10": dict(
        matos=["Bouliers 3 tiges", "Pièces FCFA", "Objets à "
               "mesurer", "Tableau"],
        moves=[("Perles : 123 + 245 = 368 — compter "
                "ensemble.",
                "123 + 245 = 368 — count together."),
               ("Perles : 78 − 9 — dépenser, rendre la "
                "monnaie.",
                "78 take 9 — spend, give change."),
               ("Perles : mesurer, puis soustraire — deux "
                "étapes.",
                "Measure, then subtract — two steps.")],
        phases=[("5 min", 5, "Problèmes — plus ou moins · Word "
                 "problems",
                 "Perles : + ou − ? le mot décide."),
                ("9 min", 9, "Mesures et monnaie · Measures and "
                 "money",
                 "Perles : ajouter les achats, soustraire la "
                 "dépense."),
                ("5 min", 5, "Mesures · Measuring",
                 "Perles : comparer, puis soustraire les "
                 "longueurs."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes à deux étapes · Two-step "
                 "problems",
                 "Perles : une étape à la fois, tout au "
                 "boulier."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Additionner quand on dépense.",
                  "Adding when spending.",
                  "FCFA : dépenser = soustraire — relire la "
                  "question."),
                 ("Oublier l'unité (FCFA, pas, crayons…).",
                  "Forgetting the unit.",
                  "La réponse porte toujours son unité."),
                 ("Sauter l'étape de mesure.",
                  "Skipping the measuring step.",
                  "Mesurer d'abord, calculer ensuite — deux "
                  "gestes.")]),
    "M11": dict(
        matos=["Bouliers 3 tiges", "Fiches bilan", "Tableau",
               "Ardoises"],
        moves=[("Perles : tout l'année tient sur 3 "
                "tiges.",
                "The whole year fits on 3 rods."),
               ("Perles : DIRECT, C5 ou C10 — choisir et "
                "dire.",
                "Direct, C5 or C10 — choose and say."),
               ("Perles : chaque réponse se montre au "
                "boulier.",
                "Every answer is shown on the abacus.")],
        phases=[("5 min", 5, "Révision amis de 5 et 10 · "
                 "Review friends",
                 "Perles : réciter les amis, montrer au "
                 "boulier."),
                ("9 min", 9, "Révision C10 et retenues · Review "
                 "C10",
                 "Perles : 68+7, 52−8, 137+8, 224−9 — "
                 "échanges."),
                ("5 min", 5, "Révision monnaie et mesures · "
                 "Review money",
                 "Perles : FCFA + longueurs — tout "
                 "mélange."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes de l'année · Year "
                 "problems",
                 "Perles : étapes — une étape à la "
                 "fois."),
                ("4 min", 4, "Bilan noté /8 · Scored check-up",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Mélanger les techniques.",
                  "Mixing up the methods.",
                  "Nommer la technique avant de "
                  "calculer."),
                 ("Poser 10 terres ou 10 perles sur une tige.",
                  "Setting 10 beads on one rod.",
                  "10 = échange immédiat : dizaine ou "
                  "centaine."),
                 ("Bilan : répondre sans montrer le "
                  "boulier.",
                  "Answering without showing.",
                  "Chaque réponse se montre au "
                  "boulier.")]),
}

OBJ = {
    1: ("Read the three rods: hundreds, tens, ones — 0-999.",
        "Lire les trois tiges : centaines, dizaines, unités — 0-999.",
        "lecture 0-999 · 3 tiges"),
    2: ("First self-check: the soroban 0-999 — /8.",
        "Premier « Je fais le point » : le soroban 0-999 — noté /8.",
        "lecture + éval /8"),
    3: ("The number track to 1000: count in tens and hundreds.",
        "La suite jusqu'à 1000 : compter de 10 en 10 et de 100 en 100.",
        "0-1000 · bande"),
    4: ("Hundreds, tens, ones: decompose 400 + 80 + 3.",
        "Centaines, dizaines, unités : décomposer 400 + 80 + 3.",
        "décomposition 0-999"),
    5: ("Self-check: numbers to 1000 — /8.",
        "Bilan : jusqu'à 1000 — noté /8.", "0-1000 + éval /8"),
    6: ("Add 2 digits without carry: rod by rod.",
        "Addition 2 chiffres sans retenue : tige par tige.",
        "sans retenue"),
    7: ("Three-digit addition, still no carry.",
        "Addition à 3 chiffres, toujours sans retenue.",
        "3 chiffres + vérification"),
    8: ("Self-check: adding without carry — /8.",
        "Bilan : addition sans retenue — noté /8.",
        "addition + éval /8"),
    9: ("Subtract 2 digits without borrow: never below zero.",
        "Soustraction 2 chiffres sans emprunt : jamais sous zéro.",
        "sans emprunt"),
    10: ("Three-digit subtraction, still no borrow.",
         "Soustraction à 3 chiffres, toujours sans emprunt.",
         "3 chiffres + vérification"),
    11: ("Self-check: subtracting without borrow — /8.",
         "Bilan : soustraction sans emprunt — noté /8.",
         "soustraction + éval /8"),
    12: ("Friends of 10: 1+9 … 5+5 fill the rod.",
         "Amis de 10 : 1+9 … 5+5 remplissent la tige.", "amis de 10"),
    13: ("Ten, plus and minus: 10+k, 10−k, 12−4.",
         "Dix, plus et moins : 10+k, 10−k, 12−4.", "sens du 10"),
    14: ("Self-check: friends of 10 — /8.",
         "Bilan : les amis de 10 — noté /8.", "C10 sens + éval /8"),
    15: ("Add 9, 8, 7, 6: exchange 10 earths = 1 ten.",
         "Ajouter 9, 8, 7, 6 : échanger 10 terres = 1 dizaine.",
         "C10 addition"),
    16: ("Two-digit C10 addition: tens first, then exchange.",
         "Additions C10 à deux chiffres : dizaines d'abord, échange.",
         "C10 2 chiffres"),
    17: ("Self-check: C10 addition — /8.",
         "Bilan : l'addition C10 — noté /8.", "C10 + éval /8"),
    18: ("Take away 9, 8, 7, 6: exchange 1 ten = 10 earths.",
         "Enlever 9, 8, 7, 6 — C10 : échanger 1 dizaine = 10 terres.",
         "C10 soustraction"),
    19: ("Two-digit C10 subtraction: hundreds stay set.",
         "Soustractions C10 à deux chiffres : centaines restent posées.",
         "C10 2 chiffres"),
    20: ("Self-check: C10 subtraction — /8.",
         "Bilan : la soustraction C10 — noté /8.", "C10 + éval /8"),
    21: ("Choose the method: direct, friend of 5 or exchange of 10.",
         "Choisir la technique : DIRECT, ami de 5 ou échange de 10.",
         "choix DIRECT/C5/C10"),
    22: ("Simple regrouping: one exchange at a time, rod by rod.",
         "Retenues simples : un échange à la fois, tige par tige.",
         "retenues + vérification"),
    23: ("Self-check: choosing the method — /8.",
         "Bilan : choisir la technique — noté /8.", "choix + éval /8"),
    24: ("I hear numbers: 2-3 digits, set then write.",
         "J'entends — nombres : 2-3 chiffres, poser puis écrire.",
         "j'entends · je pose"),
    25: ("I hear C10 sums, spoken twice.",
         "J'entends — calculs C10, dictés deux fois.",
         "j'entends · je calcule"),
    26: ("Self-check: listening — /8.",
         "Bilan : l'écoute — noté /8.", "écoute + éval /8"),
    27: ("Word problems: « together » +, « left » −.",
         "Problèmes : « ensemble » = +, « reste » = −.",
         "choix de l'opération"),
    28: ("Measures and money: compare, then subtract; FCFA.",
         "Mesures et monnaie : comparer puis − ; FCFA.",
         "monnaie · mesures"),
    29: ("Self-check: uses and money — /8.",
         "Bilan : applications et monnaie — noté /8.",
         "monnaie + éval /8"),
    30: ("Review friends of 5 and 10.",
         "Réviser les amis de 5 et de 10.", "C5 · C10 sens"),
    31: ("Review C10 both ways: up and down.",
         "Réviser C10 dans les deux sens : + et −.", "C10 + et −"),
    32: ("Review: name the method before setting beads.",
         "Réviser : nommer la technique avant de poser.",
         "choix + vérification"),
    33: ("Check-up 1: everything together — /8.",
         "Bilan 1 : tout ensemble — noté /8.", "tout mélangé"),
    34: ("Final dictation: 3-digit numbers and exchanges.",
         "Dictée finale : nombres à 3 chiffres et échanges.",
         "j'entends · je résous"),
    35: ("Final check-up: the CE1 year — /8.",
         "Bilan final : l'année CE1 — noté /8.", "tout l'année"),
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
    1: (245, "245 : centaines, dizaines, unités"),
    2: (307, "307 : le point soroban 0-999"),
    3: (999, "999 : la suite jusqu'à 1000"),
    4: (483, "483 = 400 + 80 + 3"),
    5: (640, "640 : le point jusqu'à 1000"),
    6: (59, "34 + 25 = 59 : sans retenue"),
    7: (338, "213 + 125 = 338 : 3 chiffres"),
    8: (347, "132 + 215 = 347 : le point"),
    9: (22, "45 − 23 = 22 : sans emprunt"),
    10: (543, "879 − 306 = 573 : 3 chiffres"),
    11: (553, "756 − 203 = 553 : le point"),
    12: (10, "1 + 9 = 10 : les amis de 10"),
    13: (19, "19 = 10 + 9 : dix, plus et moins"),
    14: (17, "8 + 9 = 17 : le point — amis de 10"),
    15: (75, "68 + 7 : échange 10 terres = 1 dizaine"),
    16: (55, "47 + 8 = 55 : addition C10"),
    17: (64, "56 + 8 = 64 : le point C10"),
    18: (44, "52 − 8 : échange 1 dizaine = 10 terres"),
    19: (237, "245 − 8 = 237 : soustraction C10"),
    20: (54, "63 − 9 = 54 : le point C10"),
    21: (56, "47 + 9 = 56 : choisir la technique"),
    22: (145, "137 + 8 = 145 : retenues simples"),
    23: (93, "52 + 41 = 93 : le point"),
    24: (62, "62 : j'entends, je pose"),
    25: (64, "56 + 8 = 64 : j'entends, je calcule"),
    26: (50, "50 : le point écoute — éval /8"),
    27: (57, "34 + 23 = 57 crayons"),
    28: (69, "78 − 9 = 69 FCFA"),
    29: (67, "59 + 8 = 67 : le point"),
    30: (8, "10 − 2 = 8 : amis de 5 et 10"),
    31: (296, "304 − 8 = 296 : révision C10"),
    32: (324, "120 + 204 = 324 : révision"),
    33: (71, "7 dizaines et 1 unité : bilan 1"),
    34: (38, "38 : dictée finale"),
    35: (63, "63 : le bilan final"),
}

def geste_val(sp):
    return GESTE_OVR[sp["S"]]

def geste_affiche(sp):
    val, cap = geste_val(sp)
    assert isinstance(val, int) and 0 <= val <= 999, val
    return val, cap, 3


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
         "Abacus · Manuel de l'enseignant · G3 — AICB · Oak "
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
    y = bande_bloc(c, x0, y, largeur, "P", "Déroulé de 35 à 40 minutes",
                   "35-40-minute lesson plan — exact bead moves per "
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
    pill = "Total : 35 à 40 min"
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
         "FR (provisoire) : CE1 — adaptations pour la "
         "classe bilingue — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : international primary — Grade 3, the exchange of ten, to "
         f"1000 — {sp['titre'][1]}.", "Nunito", 8.4, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"CE1_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CE1 · Manuel S{S} — {sp['titre'][0]} "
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
