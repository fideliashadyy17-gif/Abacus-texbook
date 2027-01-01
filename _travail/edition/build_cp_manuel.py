#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CP — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 2 tiges, déroulé minuté 30-35 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 3 builders CP (page_gauche/
page_droite avec corrige=True), en miroir du livre. Technique CP :
DIRECT + ami de 5 (C5), sans retenue ni emprunt.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_cp_m1m4 as m14
import build_cp_m5m8 as m57
import build_cp_m9m11 as m811
def fmt(n):
    return f"{n:,}".replace(",", " ")

W, H = 210 * mm, 297 * mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CP")
NIV = 3
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m14.SEANCES, m57.SEANCES, m811.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

import build_kg_m1m2 as g

# pages miroir en couleurs CP (les globals du gabarit restent sur KG)
g.NIV, g.ACC, g.ACC_P = 3, ACCENT[3], ACCENT_PALE[3]

PAGE_FN = {}
for S in ALL:
    PAGE_FN[S] = (g.page_gauche, g.page_droite)

# ---------------------------------------------------------------- pédagogie par module
# moves : 3 lignes « Perles : … » affichées à côté du soroban du geste
# phases : (minute, min, descriptif, geste de perles) — A..F fixes
# erreurs : (fr, en, remède)
PED = {
    "M1": dict(
        matos=["Bouliers 2 tiges", "Bande 1-100", "Tableau",
               "Ardoises"],
        moves=[("Perles : 47 — 4 dizaines à gauche, 7 unités à "
                "droite.",
                "47 — 4 tens on the left rod, 7 ones on the right."),
               ("Perles : 9, puis 10 — l'échange : 10 terres = 1 "
                "dizaine.",
                "9, then 10 — the exchange: 10 earths = 1 ten."),
               ("Perles : 52 — lire d'un regard, dizaines d'abord.",
                "52 — read at a glance, tens first.")],
        phases=[("6 min", 6, "Revoir le soroban 0-100 · Review the "
                 "soroban",
                 "Perles : 23, 47, 90 — tige par tige, à voix "
                 "haute."),
                ("9 min", 9, "Dizaines et unités, échange · Tens, ones, "
                 "exchange",
                 "Perles : poser 10 unités — l'échange passe la "
                 "dizaine."),
                ("5 min", 5, "Bande des nombres · Number band",
                 "Perles : compléter la bande par bonds de 1 et de "
                 "10."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, écris."),
                ("5 min", 5, "Problèmes dénombrement · Counting "
                 "problems",
                 "Perles : 2 paniers de 10 — compter par "
                 "dizaines."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au boulier.")],
        erreurs=[("Lire 47 « quarante-dix-sept ».",
                  "Reading 47 as forty-seventeen.",
                  "Une tige = un rang : pointer dizaines puis "
                  "unités."),
                 ("Oublier l'échange à 10.",
                  "Skipping the exchange at 10.",
                  "D'abord 9, puis l'échange visible : la dizaine "
                  "passe."),
                 ("Confondre 30 et 13.",
                  "Mixing up 30 and 13.",
                  "Montrer les deux au boulier : la position "
                  "décide.")]),
    "M2": dict(
        matos=["Bouliers 2 tiges", "Bande 1-100", "Tableau",
               "Ardoises"],
        moves=[("Perles : 45 — 4 dizaines, puis 5 unités.",
                "45 — 4 tens, then 5 ones."),
               ("Perles : 70 = 7 dizaines, zéro unité.",
                "70 = 7 tens, zero ones."),
               ("Perles : 99, puis « et 1 de plus ».",
                "99, then one more.")],
        phases=[("5 min", 5, "La suite jusqu'à 100 · The number "
                 "track to 100",
                 "Perles : compter 45, 46, 47 — bonds de 1."),
                ("9 min", 9, "Dizaines et unités · Tens and ones",
                 "Perles : décomposer 52 = 50 + 2 au boulier."),
                ("5 min", 5, "Compter par bonds · Count in hops",
                 "Perles : bonds de 5 et de 10 sur la bande."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes dizaines · Tens problems",
                 "Perles : 3 paquets de 10 + 5 — compter."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Écrire 45 « 405 ».",
                  "Writing 45 as 405.",
                  "Deux tiges = deux chiffres, jamais plus."),
                 ("Blocage à 49, 59, 69.",
                  "Getting stuck at 49, 59, 69.",
                  "Au boulier : échange visible, la dizaine "
                  "passe."),
                 ("70 lu « sept ».",
                  "70 read as seven.",
                  "Une tige pleine : 7 dizaines = 70.")]),
    "M3": dict(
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
        phases=[("5 min", 5, "Additionner sans retenue · Adding "
                 "without carry",
                 "Perles : 34 + 25 — unités puis dizaines."),
                ("9 min", 9, "Additions variées · Mixed addition",
                 "Perles : 12+7, 50+30 — montrer chaque "
                 "étape."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier, refaire dans la "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes addition · Addition "
                 "problems",
                 "Perles : deux paniers de 10 — total."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Ajouter les unités aux dizaines (34+25 = 513).",
                  "Adding ones to tens (34+25 = 513).",
                  "Une opération par tige : unités d'abord."),
                 ("Retenir 10 sur la tige (retenue).",
                  "Carrying ten on a rod.",
                  "Au CP : sans retenue — vérifier 4+5 ≤ 9 "
                  "avant de poser."),
                 ("Oublier de vérifier au boulier.",
                  "Skipping the abacus check.",
                  "Chaque réponse se montre au boulier.")]),
    "M4": dict(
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
        phases=[("5 min", 5, "Soustraire sans emprunt · "
                 "Subtracting without borrow",
                 "Perles : 45 − 23 — démonstration au "
                 "boulier."),
                ("9 min", 9, "Soustractions variées · Mixed "
                 "subtraction",
                 "Perles : 70−40, 38−15 — enlever unités "
                 "d'abord."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier, refaire dans la "
                 "tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes retrait · Take-away "
                 "problems",
                 "Perles : 45 billes, on enlève 23 — reste."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Soustraire les dizaines aux unités.",
                  "Subtracting tens from ones.",
                  "Une tige à la fois : unités d'abord."),
                 ("Emprunter (3 − 5).",
                  "Borrowing (3 − 5).",
                  "Au CP : sans emprunt — vérifier a > b avant "
                  "de poser ; l'ami de 5 viendra au M7."),
                 ("Réponse sans vérification inverse.",
                  "No inverse check.",
                  "Remettre : reste + enlevé = départ.")]),
    "M5": dict(
        matos=["Bouliers 2 tiges", "Cartes amis de 5", "Tableau",
               "Ardoises"],
        moves=[("Perles : 1+4, 2+3 — les deux amis se "
                "retrouvent au ciel.",
                "1+4, 2+3 — the two friends meet in heaven."),
               ("Perles : 4 terres manquent : ciel 5, remettre "
                "1.",
                "4 earths missing — heaven 5, put 1 back."),
               ("Perles : 5 − 2 : enlève le ciel, garde les "
                "amis.",
                "5 − 2: take the heaven away, keep the "
                "friends.")],
        phases=[("5 min", 5, "Les amis de 5 · Friends of 5",
                 "Perles : 1+4, 2+3 — ciel et terre ensemble."),
                ("8 min", 8, "Cinq, plus et moins · Five, plus "
                 "and minus",
                 "Perles : 5+2, 8−3 — montrer l'ami à chaque "
                 "fois."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher, dire l'ami de 5 de 2, 3, "
                 "4…"),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes amis de 5 · Friends-of-5 "
                 "problems",
                 "Perles : 4 + ? = 5 — l'ami se montre au "
                 "boulier."),
                ("5 min", 5, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Poser 4 terres au lieu du ciel (4+3).",
                  "Setting 4 earths instead of heaven.",
                  "Terres libres ? On les pose. Sinon : ciel "
                  "5, ami."),
                 ("Oublier l'ami (5+3 = 5).",
                  "Forgetting the friend (5+3 = 5).",
                  "Ciel posé = 5 ; l'ami se pose juste "
                  "après."),
                 ("Dire 6 et 7 amis de 5.",
                  "Calling 6 and 7 friends of 5.",
                  "Les amis de 5 : 1+4 et 2+3, rien "
                  "d'autre.")]),
    "M6": dict(
        matos=["Bouliers 2 tiges", "Cartes additions C5",
               "Tableau", "Ardoises"],
        moves=[("Perles : 2+3 — terres pleines ? Ciel 5, "
                "l'ami entre.",
                "2+3 — earths full? Heaven 5, the friend "
                "goes in."),
               ("Perles : 23 + 42 — dizaines DIRECT, unités "
                "C5.",
                "23 + 42 — tens direct, ones with the "
                "friend."),
               ("Perles : vérifier 65 d'un regard.",
                "Check — 65 reads at a glance.")],
        phases=[("5 min", 5, "Ajouter 1, 2, 3, 4 — la perle du "
                 "ciel · Add 1-4",
                 "Perles : 3+2 — ciel 5, ami 1, résultat "
                 "6."),
                ("9 min", 9, "Additions C5 à deux chiffres · Two-digit "
                 "C5",
                 "Perles : 23+42 — dizaines d'abord, unités "
                 "C5."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher, dire « ciel 5, ami k »."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes addition C5 · C5 word "
                 "problems",
                 "Perles : 31 + 4 — l'ami se montre au "
                 "boulier."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("C5 alors que les terres sont libres.",
                  "Using C5 when earths are free.",
                  "DIRECT d'abord : terres libres = terres "
                  "posées."),
                 ("Poser le ciel ET toutes les terres (3+2 = "
                  "10).",
                  "Setting heaven and all earths.",
                  "Ciel 5, on RETIRE l'ami : 5−2 = 3 terres "
                  "restent."),
                 ("Oublier les dizaines (23+42 = 6).",
                  "Forgetting the tens.",
                  "Dizaines ensemble, unités C5 — montrer les "
                  "deux tiges.")]),
    "M7": dict(
        matos=["Bouliers 2 tiges", "Cartes soustractions C5",
               "Tableau", "Ardoises"],
        moves=[("Perles : 5 − 3 : pas assez de terres : "
                "retire 5, remets 2.",
                "5 − 3: not enough earths — take 5 away, put "
                "2 back."),
               ("Perles : 47 − 13 — unités C5, dizaines "
                "DIRECT.",
                "47 − 13 — ones C5, tens direct."),
               ("Perles : l'ami revient : 5 − 3 = 2 terres.",
                "The friend comes back: 5 − 3 = 2 earths.")],
        phases=[("5 min", 5, "Enlever 1, 2, 3, 4 — C5 · Take "
                 "away 1-4",
                 "Perles : 5−3 — retire le ciel, remets "
                 "l'ami."),
                ("9 min", 9, "Soustractions C5 à deux chiffres · "
                 "Two-digit C5",
                 "Perles : 47−13 — unités C5 d'abord."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher, dire « retire 5, remets "
                 "l'ami »."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes retrait C5 · C5 take-away "
                 "problems",
                 "Perles : 45 − 3 — l'ami se montre au "
                 "boulier."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Retirer le ciel sans remettre l'ami.",
                  "Taking heaven without the friend back.",
                  "Retire 5, REMETS l'ami 5−k — deux gestes, "
                  "un souffle."),
                 ("C5 alors que les terres suffisent.",
                  "Using C5 when earths are enough.",
                  "Terres suffisent = DIRECT (M4)."),
                 ("Emprunter une dizaine (32 − 4).",
                  "Borrowing a ten (32 − 4).",
                  "Hors périmètre CP : choisir des unités ≥ "
                  "5.")]),
    "M8": dict(
        matos=["Bouliers 2 tiges", "Cartes mixtes +/−",
               "Tableau", "Ardoises"],
        moves=[("Perles : terres libres ? DIRECT, sans "
                "détour.",
                "Earths free? Direct, no detour."),
               ("Perles : terres manquantes ? Ami de 5.",
                "Earths missing? Friend of 5."),
               ("Perles : dire la technique avant de "
                "poser.",
                "Say the method before moving beads.")],
        phases=[("5 min", 5, "Choisir la technique · Choosing "
                 "the method",
                 "Perles : 23+3 DIRECT, 23+3… comparer deux "
                 "cartes."),
                ("9 min", 9, "Mélanges + et − · Mixed plus and "
                 "minus",
                 "Perles : 34+25, 47−13, 52+4 — nommer "
                 "puis poser."),
                ("6 min", 6, "Calcul de tête · Mental maths",
                 "Perles : cacher, annoncer DIRECT ou "
                 "C5."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes au choix · Choose-the-"
                 "method problems",
                 "Perles : + ou − ? la question décide."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Toujours C5, même sans besoin.",
                  "Always C5, even when not needed.",
                  "Fiche DIRECT/C5 : terres libres = "
                  "DIRECT."),
                 ("Confondre + et − dans le problème.",
                  "Mixing up + and − in the problem.",
                  "Chercher le mot : « ensemble » = +, « "
                  "reste » = −."),
                 ("Technique annoncée, geste oublié.",
                  "Method said, gesture forgotten.",
                  "Annoncer PUIS montrer au boulier — les "
                  "deux.")]),
    "M9": dict(
        matos=["Bouliers 2 tiges", "Cartes nombres", "Tableau",
               "Ardoises"],
        moves=[("Perles : 62 — j'entends, je pose, "
                "j'écris.",
                "62 — I hear, I set, I write."),
               ("Perles : 50 — 5 dizaines, zéro unité.",
                "50 — 5 tens, zero ones."),
               ("Perles : dictée mixte — DIRECT et C5 en "
                "tête.",
                "Mixed dictation — direct and C5 in the "
                "head.")],
        phases=[("5 min", 5, "J'entends — nombres · I hear — "
                 "numbers",
                 "Perles : 62, 89 — pose puis écris."),
                ("9 min", 9, "J'entends — calculs · I hear — sums",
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
                 ("Écrire 62 « 26 ».",
                  "Writing 62 as 26.",
                  "Dizaines d'abord : répéter le nombre "
                  "avant d'écrire."),
                 ("Dictée C5 : oublier la technique.",
                  "C5 dictation: method forgotten.",
                  "Dire « ami de 5 » à voix basse avant de "
                  "poser.")]),
    "M10": dict(
        matos=["Bouliers 2 tiges", "Pièces FCFA", "Objets à "
               "mesurer", "Tableau"],
        moves=[("Perles : 34 + 23 = 57 crayons — compter "
                "ensemble.",
                "34 + 23 = 57 pencils — count together."),
               ("Perles : 78 − 34 — dépenser, rendre la "
                "monnaie.",
                "78 − 34 — spend, give change."),
               ("Perles : mesurer, puis soustraire — deux "
                "étapes.",
                "Measure, then subtract — two steps.")],
        phases=[("5 min", 5, "Problèmes — plus ou moins · Word "
                 "problems",
                 "Perles : + ou − ? le mot décide."),
                ("9 min", 9, "La monnaie FCFA · FCFA money",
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
                 ("Oublier l'unité (FCFA, crayons…).",
                  "Forgetting the unit.",
                  "La réponse porte toujours son unité."),
                 ("Sauter l'étape de mesure.",
                  "Skipping the measuring step.",
                  "Mesurer d'abord, calculer ensuite — deux "
                  "gestes.")]),
    "M11": dict(
        matos=["Bouliers 2 tiges", "Fiches bilan", "Tableau",
               "Ardoises"],
        moves=[("Perles : tout l'année tient sur 2 "
                "tiges.",
                "The whole year fits on 2 rods."),
               ("Perles : DIRECT ou ami de 5 — choisir et "
                "dire.",
                "Direct or friend of 5 — choose and say."),
               ("Perles : chaque réponse se montre au "
                "boulier.",
                "Every answer is shown on the abacus.")],
        phases=[("5 min", 5, "Révision nombres et addition · "
                 "Review",
                 "Perles : 92, 53+34 — lire, poser, "
                 "vérifier."),
                ("9 min", 9, "Révision soustraction et C5 · Review "
                 "subtraction",
                 "Perles : 87−45, 47−13 — DIRECT ou C5 ?"),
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
                 ("Retenue ou emprunt par réflexion.",
                  "Carrying or borrowing by habit.",
                  "Au CP : vérifier tige par tige — DIRECT si "
                  "les terres suffisent."),
                 ("Bilan : répondre sans montrer le "
                  "boulier.",
                  "Answering without showing.",
                  "Chaque réponse se montre au "
                  "boulier.")]),
}

OBJ = {
    1: ("Review the soroban 0-99: tens rod, ones rod, exchange.",
        "Revoir le soroban 0-99 : dizaines, unités, échange.",
        "lecture 0-99 · échange"),
    2: ("First self-check: the soroban 0-99 — /8.",
        "Premier « Je fais le point » : le soroban 0-99 — noté "
        "/8.", "lecture + éval /8"),
    3: ("The number track to 100: read, count, complete.",
        "La suite jusqu'à 100 : lire, compter, compléter.",
        "0-100 · bande"),
    4: ("Tens and ones: decompose any number to 100.",
        "Dizaines et unités : décomposer jusqu'à 100.",
        "décomposition 0-100"),
    5: ("Self-check: numbers to 100 — /8.",
        "Bilan : jusqu'à 100 — noté /8.", "0-100 + éval /8"),
    6: ("Add without carry: ones first, then tens.",
        "Additionner sans retenue : unités d'abord, puis "
        "dizaines.", "DIRECT sans retenue"),
    7: ("Mixed addition practice, still no carry.",
        "Additions variées, toujours sans retenue.",
        "addition + vérification"),
    8: ("Self-check: adding without carry — /8.",
        "Bilan : addition sans retenue — noté /8.",
        "addition + éval /8"),
    9: ("Subtract without borrow: never below zero.",
        "Soustraire sans emprunt : jamais sous zéro.",
        "sans emprunt"),
    10: ("Mixed subtraction practice, still no borrow.",
         "Soustractions variées, toujours sans emprunt.",
         "retrait + vérification"),
    11: ("Self-check: subtracting without borrow — /8.",
         "Bilan : soustraction sans emprunt — noté /8.",
         "soustraction + éval /8"),
    12: ("Friends of 5: 1+4 and 2+3, heaven and earth.",
         "Les amis de 5 : 1+4 et 2+3, ciel et terre.",
         "amis de 5"),
    13: ("Five, plus and minus: 5+k and 5−k.",
         "Cinq, plus et moins : 5+k et 5−k.", "sens du 5"),
    14: ("Self-check: friends of 5 — /8.",
         "Bilan : les amis de 5 — noté /8.", "C5 sens + éval /8"),
    15: ("Add 1, 2, 3, 4 with the heaven bead: 5, take the "
         "friend back.",
         "Ajouter 1, 2, 3, 4 — perle du ciel : poser 5, retirer "
         "l'ami.", "C5 addition"),
    16: ("Two-digit C5 addition: tens direct, ones with the "
         "friend.",
         "Additions C5 à deux chiffres : dizaines DIRECT, unités "
         "C5.", "C5 2 chiffres"),
    17: ("Self-check: C5 addition — /8.",
         "Bilan : l'addition C5 — noté /8.", "C5 + éval /8"),
    18: ("Take away 1, 2, 3, 4: remove 5, put the friend "
         "back.",
         "Enlever 1, 2, 3, 4 — C5 : retirer 5, remettre l'ami.",
         "C5 soustraction"),
    19: ("Two-digit C5 subtraction: ones C5, tens direct.",
         "Soustractions C5 à deux chiffres : unités C5, dizaines "
         "direct.", "C5 2 chiffres"),
    20: ("Self-check: C5 subtraction — /8.",
         "Bilan : la soustraction C5 — noté /8.", "C5 + éval /8"),
    21: ("Choose the method: earths free — DIRECT; else friend "
         "of 5.",
         "Choisir la technique : terres libres — DIRECT ; sinon "
         "ami de 5.", "choix DIRECT/C5"),
    22: ("Mixed plus and minus: name the method first.",
         "Mélanges plus et moins : nommer la technique d'abord.",
         "choix + vérification"),
    23: ("Self-check: choosing the method — /8.",
         "Bilan : choisir la technique — noté /8.",
         "choix + éval /8"),
    24: ("I hear numbers: set it, write it — 0-100.",
         "J'entends — nombres : poser, écrire — 0-100.",
         "j'entends · je pose"),
    25: ("I hear sums: direct and friend of 5.",
         "J'entends — calculs : DIRECT et ami de 5.",
         "j'entends · je calcule"),
    26: ("Self-check: listening — /8.",
         "Bilan : l'écoute — noté /8.", "écoute + éval /8"),
    27: ("Word problems: plus or minus? The word decides.",
         "Problèmes : plus ou moins ? Le mot décide.",
         "choix de l'opération"),
    28: ("FCFA money and measures: add purchases, subtract "
         "spending.",
         "Monnaie FCFA et mesures : ajouter les achats, "
         "soustraire les dépenses.", "monnaie · mesures"),
    29: ("Self-check: uses and money — /8.",
         "Bilan : applications et monnaie — noté /8.",
         "monnaie + éval /8"),
    30: ("Review: numbers and addition 0-100.",
         "Réviser : nombres et addition 0-100.",
         "lecture · addition"),
    31: ("Review: subtraction, direct and C5.",
         "Réviser : soustraction, DIRECT et C5.",
         "soustraction · C5"),
    32: ("Review: money and measures together.",
         "Réviser : monnaie et mesures ensemble.",
         "FCFA · mesures"),
    33: ("Check-up 1: everything together — /8.",
         "Bilan 1 : tout ensemble — noté /8.", "tout mélangé"),
    34: ("Review: problems and dictation.",
         "Réviser : problèmes et dictées.", "j'entends · je "
         "résous"),
    35: ("Final check-up: the CP year — /8.",
         "Bilan final : l'année CP — noté /8.", "tout l'année"),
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
    3: (99, "99 : la suite jusqu'à 100"),
    4: (52, "52 = 50 + 2 : dizaines et unités"),
    5: (60, "60 : le point jusqu'à 100"),
    6: (59, "34 + 25 = 59 : sans retenue"),
    7: (80, "50 + 30 = 80 : additions variées"),
    8: (77, "12 + 65 = 77 : le point addition"),
    9: (22, "45 − 23 = 22 : sans emprunt"),
    10: (51, "96 − 45 = 51 : soustractions variées"),
    11: (54, "78 − 24 = 54 : le point"),
    12: (5, "1 + 4 = 5 : les amis de 5"),
    13: (9, "9 = 5 + 4 : cinq, plus et moins"),
    14: (7, "7 : le point — les amis de 5"),
    15: (6, "3 + 2 : ciel 5, ami 1, résultat 6"),
    16: (65, "23 + 42 = 65 : addition C5"),
    17: (56, "14 + 42 = 56 : le point C5"),
    18: (34, "47 − 13 : retire 5, remets l'ami"),
    19: (44, "78 − 34 = 44 : soustraction C5"),
    20: (54, "96 − 42 = 54 : le point C5"),
    21: (23, "21 + 2 = 23 : DIRECT"),
    22: (35, "31 + 4 = 35 : ami de 5"),
    23: (93, "52 + 41 = 93 : le point"),
    24: (62, "62 : j'entends, je pose"),
    25: (89, "89 : j'entends, j'écris"),
    26: (50, "50 : le point écoute — éval /8"),
    27: (57, "34 + 23 = 57 crayons"),
    28: (44, "78 − 34 = 44 FCFA"),
    29: (66, "33 + 33 = 66 : le point"),
    30: (92, "92 = 9 dizaines et 2 unités"),
    31: (79, "43 + 36 = 79 : révision"),
    32: (44, "78 − 34 = 44 : révision"),
    33: (71, "7 dizaines et 1 unité : bilan 1"),
    34: (38, "38 : dictée"),
    35: (63, "63 : le bilan final"),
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
         "Abacus · Manuel de l'enseignant · G2 — AICB · Oak "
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
    y = bande_bloc(c, x0, y, largeur, "P", "Déroulé de 30 à 35 minutes",
                   "30-35-minute lesson plan — exact bead moves per "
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
    pill = "Total : 30 à 35 min"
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
         "FR (provisoire) : cours préparatoire CP — adaptations pour la "
         "classe bilingue — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         f"EN : international primary — Grade 2, direct strategy and the "
         f"friend of 5, to 100 — {sp['titre'][1]}.", "Nunito", 8.4,
         INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 15 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()


def generer_seance(S):
    path = os.path.join(OUT, f"CP_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CP · Manuel S{S} — {sp['titre'][0]} "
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
