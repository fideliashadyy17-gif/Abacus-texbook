#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM1 — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 4 tiges, déroulé minuté 45 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 3 builders CM1 (page_gauche/
page_droite avec corrige=True), en miroir du livre. Technique CM1 :
grands nombres 0-9999, ÷ au boulier (sens du partage, tables de ÷),
× posée 3×1, ÷ posée exacte, +/− grands, fractions — DIRECT + C5 +
C10 en révisions.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_cm1_m1m4 as m14
import build_cm1_m5m8 as m57
import build_cm1_m9m11 as m811


def fmt(n):
    return f"{n:,}".replace(",", " ")


W, H = 210 * mm, 297 * mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM1")
NIV = 6
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m14.SEANCES, m57.SEANCES, m811.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

import build_kg_m1m2 as g

# pages miroir en couleurs CM1 (les globals du gabarit restent sur KG)
g.NIV, g.ACC, g.ACC_P = 6, ACCENT[6], ACCENT_PALE[6]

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
        moves=[("Perles : 2435 — 2 milliers, 4 centaines, 3 "
                "dizaines, 5 unités, à voix haute.",
                "2435 — 2 thousands, 4 hundreds, 3 tens, 5 ones, "
                "out loud."),
               ("Perles : 3050 — le zéro garde la place.",
                "3050 — zero keeps the spot."),
               ("Perles : 9 × 7 = 63 — révision des tables.",
                "9 × 7 = 63 — tables in review.")],
        phases=[("5 min", 5, "Révision 4 tiges · Four rods",
                 "Perles : 2435, 3050, 1216 — lire à voix "
                 "haute."),
                ("10 min", 10, "DIRECT, C5 et C10 · Direct, C5, C10",
                 "Perles : 1230 + 2450, 5000 − 4500 — nommer "
                 "la technique."),
                ("5 min", 5, "Bande des nombres · Number band",
                 "Perles : compléter par bonds de 1 et de "
                 "100."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes révisions · Review "
                 "problems",
                 "Perles : une étape à la fois."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Ignorer la 4e tige (milliers).",
                  "Ignoring the 4th rod.",
                  "Le millier d'abord : 2435 — commencer "
                  "par la tige de gauche."),
                 ("Lire 2435 « 23-35 ».",
                  "Reading 2435 as twenty-three thirty-five.",
                  "Une tige = un rang : m, c, d, u — "
                  "réciter les rangs."),
                 ("Oublier l'échange à 10.",
                  "Forgetting the exchange.",
                  "10 terres = 1 perle du ciel voisine : "
                  "l'échange se montre.")]),
    "M2": dict(
        matos=["Bouliers 4 tiges", "Cartes m-c-d-u", "Bande 1-10000",
               "Ardoises"],
        moves=[("Perles : 4215 — milliers d'abord, tige par "
                "tige.",
                "4215 — thousands first, rod by rod."),
               ("Perles : 3050 et 7408 — les zéros gardent "
                "la place.",
                "3050 and 7408 — zeros keep the spot."),
               ("Perles : 9990 + 9 = 9999 — la tige se "
                "remplit.",
                "9990 + 9 = 9999 — the rod fills.")],
        phases=[("5 min", 5, "Lire les grands nombres · Read "
                 "big numbers",
                 "Perles : 4215, 5000, 6320 — compter les "
                 "milliers d'abord."),
                ("10 min", 10, "Décomposer et comparer · "
                 "Decompose, compare",
                 "Perles : 2m 4c 3d 5u — composer, puis "
                 "comparer tige par tige."),
                ("5 min", 5, "Zéros gardiens · Keeper zeros",
                 "Perles : 3050, 7408, 9009 — le zéro "
                 "garde la place."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes grands nombres · Big "
                 "number problems",
                 "Perles : 10 × 1000 = 10000 — dix "
                 "mille."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Écrire 35 au lieu de 305.",
                  "Writing 35 instead of 305.",
                  "Le zéro garde la place : une tige "
                  "vide = 0 — le montrer."),
                 ("Lire 3050 « trois mille cinq ».",
                  "Reading 3050 as three thousand five.",
                  "Dire « trois mille cinquante » — "
                  "reciter avec le rang."),
                 ("Comparer sans les milliers.",
                  "Comparing without the thousands.",
                  "Tige de gauche d'abord : 4211 > 632 "
                  "est faux — vérifier.")]),
    "M3": dict(
        matos=["Bouliers 4 tiges", "Objets à distribuer",
               "Coupelles", "Ardoises"],
        moves=[("Perles : 12 en 2 parts — je distribue 1 "
                "par 1 : 6 et 6.",
                "12 into 2 parts — share 1 by 1: 6 and 6."),
               ("Perles : 6 × 2 = 12, donc 12 ÷ 2 = 6 — "
                "l'inverse.",
                "6 × 2 = 12, so 12 ÷ 2 = 6 — the inverse."),
               ("Perles : 20 en 5 parts — 5 × 4 = 20, donc "
                "4.",
                "20 into 5 parts — 5 × 4 = 20, so 4.")],
        phases=[("5 min", 5, "Partager à la main · Share by "
                 "hand",
                 "Objets : distribuer 1 par 1, compter "
                 "chaque part."),
                ("10 min", 10, "Partage au boulier · Sharing "
                 "on the abacus",
                 "Perles : 12 ÷ 2, 15 ÷ 3 — distribuer "
                 "tige par tige."),
                ("5 min", 5, "÷ pense × · ÷ thinks ×",
                 "Perles : 42 ÷ 6 — 6 × 7 = 42, donc "
                 "7."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes partage · Sharing "
                 "problems",
                 "Perles : « chaque part ? » — une "
                 "étape à la fois."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Distribuer sans compter les parts.",
                  "Sharing without counting the parts.",
                  "Poser le bon nombre de coupelles "
                  "d'abord."),
                 ("Confondre parts et nombre total.",
                  "Mixing parts and total.",
                  "12 ÷ 2 : le 2 = les parts, le 12 = "
                  "le total — le dire."),
                 ("Chercher le quotient au hasard.",
                  "Guessing the quotient.",
                  "Penser × : quel × donne 12 avec 2 ?")]),
    "M4": dict(
        matos=["Bouliers 4 tiges", "Cartes tables de ÷",
               "Minuterie", "Ardoises"],
        moves=[("Perles : 10 ÷ 2 = 5, 12 ÷ 2 = 6 — de 2 en "
                "2.",
                "10 ÷ 2 = 5, 12 ÷ 2 = 6 — by 2s."),
               ("Perles : 42 ÷ 6 = 7 — la table cachée de "
                "×6.",
                "42 ÷ 6 = 7 — the hidden ×6 table."),
               ("Perles : 81 ÷ 9 = 9 — 9 × 9 = 81.",
                "81 ÷ 9 = 9 — 9 × 9 = 81.")],
        phases=[("5 min", 5, "Tables de ÷2-÷3 · Facts ÷2-÷3",
                 "Perles : réciter en distribuant — 10 ÷ "
                 "2 = 5…"),
                ("10 min", 10, "Tables de ÷6-÷9 · Facts ÷6-÷9",
                 "Perles : 42 ÷ 6, 56 ÷ 8, 63 ÷ 9 — "
                 "penser ×."),
                ("5 min", 5, "Vitesse · Speed",
                 "Minuterie : 8 items en 3 min — le "
                 "boulier puis la tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes tables · Facts "
                 "problems",
                 "Perles : « 54 en 6 parts » — la table "
                 "de ÷6."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Réciter la table de × au lieu de ÷.",
                  "Reciting × instead of ÷.",
                  "Partir du dividende : 42 — chercher "
                  "« 6 × ? = 42 »."),
                 ("Sauter les diviseurs inconnus.",
                  "Skipping unknown divisors.",
                  "Revenir au boulier : distribuer pour "
                  "voir la part."),
                 ("Confondre 42 ÷ 6 et 46 ÷ 2.",
                  "Mixing 42 ÷ 6 and 46 ÷ 2.",
                  "Lire deux fois : dividende puis "
                  "diviseur.")]),
    "M5": dict(
        matos=["Bouliers 4 tiges", "Tableau × posée",
               "Cartes tables", "Ardoises"],
        moves=[("Perles : 123 × 4 — 3 × 4 = 12, je pose 2, "
                "je retiens 1.",
                "123 × 4 — 3 × 4 = 12, write 2, carry 1."),
               ("Perles : 205 × 4 = 820 — le zéro garde la "
                "place.",
                "205 × 4 = 820 — zero keeps the spot."),
               ("Perles : 999 × 9 = 8991 — la retenue "
                "voyage.",
                "999 × 9 = 8991 — the carry travels.")],
        phases=[("5 min", 5, "Geste × posée · Written × "
                 "gesture",
                 "Perles : 3 × 4 au boulier — poser 2, "
                 "retenir 1."),
                ("10 min", 10, "×3×1 complète · Full 3×1",
                 "Perles : 123 × 4 tige par tige, unités "
                 "d'abord."),
                ("5 min", 5, "Zéros gardiens · Keeper zeros",
                 "Perles : 205 × 4, 340 × 2 — le zéro "
                 "garde la place."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes ×3×1 · 3×1 problems",
                 "Perles : « paquets de » — 123 × 4 en "
                 "tout."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Commencer par les centaines.",
                  "Starting with the hundreds.",
                  "Toujours les unités d'abord — le "
                  "réciter."),
                 ("Oublier la retenue.",
                  "Forgetting the carry.",
                  "3 × 4 = 12 : pose 2, retiens 1 — "
                  "montre l'index fermé."),
                 ("Perdre le zéro du rang.",
                  "Losing the zero.",
                  "205 × 4 : le zéro garde la place — "
                  "820.")]),
    "M6": dict(
        matos=["Bouliers 4 tiges", "Tableau ÷ posée",
               "Cartes tables", "Ardoises"],
        moves=[("Perles : 84 ÷ 7 — 7 × 12 = 84, donc 12.",
                "84 ÷ 7 — 7 × 12 = 84, so 12."),
               ("Perles : 639 ÷ 3 — centaines d'abord : 6 "
                "÷ 3 = 2.",
                "639 ÷ 3 — hundreds first: 6 ÷ 3 = 2."),
               ("Perles : vérifier — 213 × 3 = 639.",
                "Check — 213 × 3 = 639.")],
        phases=[("5 min", 5, "÷ posée 2 chiffres · 2-digit "
                 "÷",
                 "Perles : 84 ÷ 7 — tester la table de "
                 "×7."),
                ("10 min", 10, "÷ posée 3 chiffres · 3-digit "
                 "÷",
                 "Perles : 639 ÷ 3 — centaines, dizaines, "
                 "unités."),
                ("5 min", 5, "Vérifier par × · Check by ×",
                 "Perles : 213 × 3 = 639 — la preuve au "
                 "boulier."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes ÷ posée · Written ÷ "
                 "problems",
                 "Perles : « en parts égales » — 639 en "
                 "3."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Prendre le quotient au hasard.",
                  "Guessing the quotient.",
                  "Penser × : 7 × 12 = 84 — tester la "
                  "table."),
                 ("Perdre un rang (213 devient 21-3).",
                  "Losing a place (213 devient 21-3).",
                  "Un rang par tige : centaines "
                  "d'abord."),
                 ("Oublier de vérifier par ×.",
                  "Skipping the × check.",
                  "213 × 3 = 639 : la preuve se "
                  "montre.")]),
    "M7": dict(
        matos=["Bouliers 4 tiges", "Bande 1-10000",
               "Monnaie factice", "Ardoises"],
        moves=[("Perles : 3450 + 1850 — 5 + 5 = 10, je "
                "retiens.",
                "3450 + 1850 — 5 + 5 = 10, I carry."),
               ("Perles : 5000 − 1850 — j'emprunte tige "
                "par tige.",
                "5000 − 1850 — I borrow rod by rod."),
               ("Perles : vérifier — 3150 + 1850 = 5000.",
                "Check — 3150 + 1850 = 5000.")],
        phases=[("5 min", 5, "Addition avec retenue · "
                 "Adding with carry",
                 "Perles : 3450 + 1850 — dizaines d'abord "
                 "remplies."),
                ("10 min", 10, "Soustraction avec emprunt · "
                 "Subtracting with borrow",
                 "Perles : 5000 − 1850 — emprunter au "
                 "voisin."),
                ("5 min", 5, "Vérifier par l'opération "
                 "inverse · Inverse check",
                 "Perles : 3150 + 1850 = 5000 — la "
                 "preuve."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes monnaie · Money "
                 "problems",
                 "Perles : payer et rendre — 5000 − "
                 "1850 FCFA."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Oublier la retenue (ou l'emprunt).",
                  "Forgetting the carry (or borrow).",
                  "5 + 5 = 10 : je retiens — le montrer "
                  "au boulier."),
                 ("Ne pas aligner les rangs.",
                  "Not aligning the places.",
                  "Une tige = un rang — m, c, d, u "
                  "alignés."),
                 ("Emprunter au mauvais voisin.",
                  "Borrowing from the wrong neighbour.",
                  "0 unités : demander à la tige de "
                  "gauche.")]),
    "M8": dict(
        matos=["Bouliers 4 tiges", "Liste de dictée",
               "Ardoises", "Minuterie"],
        moves=[("Perles : dictée 9009 — le zéro garde la "
                "place.",
                "Dictation 9009 — zero keeps the spot."),
               ("Perles : dictée « 6 × 7 » — nommer la "
                "technique, puis calculer.",
                "Dictation \"6 × 7\" — name the method, "
                "then calculate."),
               ("Perles : 5000 − 1850 = 3150 — j'écoute, "
                "je vérifie.",
                "5000 − 1850 = 3150 — I listen, I check.")],
        phases=[("5 min", 5, "Écoute des nombres · Number "
                 "dictation",
                 "Perles : 9009, 8070, 5005 — le zéro "
                 "garde la place."),
                ("10 min", 10, "Écoute des opérations · "
                 "Operation dictation",
                 "Perles : « 123 × 4 », « 639 ÷ 3 » — "
                 "technique d'abord."),
                ("5 min", 5, "Vitesse · Speed",
                 "Minuterie : 6 items en 3 min — boulier "
                 "puis tête."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes écoutés · Listening "
                 "problems",
                 "Perles : « J'entends… » — répéter "
                 "l'item."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Écrire 99 au lieu de 909.",
                  "Writing 99 instead of 909.",
                  "Le zéro garde la place — compter les "
                  "rangs."),
                 ("Répondre avant la fin de l'item.",
                  "Answering before the item ends.",
                  "Attendre le « … » : écouter tout "
                  "l'item."),
                 ("Confondre 8070 et 870.",
                  "Mixing 8070 and 870.",
                  "Réciter le rang : « huit mille "
                  "soixante-dix ».")]),
    "M9": dict(
        matos=["Bouliers 4 tiges", "Cartes « en tout »",
               "Cartes « part »", "Ardoises"],
        moves=[("Perles : « en tout » devient × — 123 × 4 = "
                "492.",
                "\"In all\" devient × — 123 × 4 = 492."),
               ("Perles : « chaque part ? » devient ÷ — 639 ÷ 3 "
                "= 213.",
                "\"Each part?\" devient ÷ — 639 ÷ 3 = 213."),
               ("Perles : deux étapes — une étape à la "
                "fois, tout au boulier.",
                "Two steps — one step at a time, all on "
                "the abacus.")],
        phases=[("5 min", 5, "Repérer « en tout » · Spot "
                 "\"in all\"",
                 "Cartes : classer les problèmes × et "
                 "÷."),
                ("10 min", 10, "Résoudre au boulier · Solve "
                 "on the abacus",
                 "Perles : 123 × 4, 639 ÷ 3 — la "
                 "technique d'abord."),
                ("5 min", 5, "Deux étapes · Two steps",
                 "Perles : une étape à la fois — écrire "
                 "le résultat."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Inventer un problème · Invent "
                 "a problem",
                 "Perles : « paquets de » puis « en "
                 "parts »."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Choisir la mauvaise opération.",
                  "Choosing the wrong operation.",
                  "« En tout » = ×, « part » = ÷ — "
                  "surligner le mot."),
                 ("Oublier l'unité de réponse.",
                  "Forgetting the answer unit.",
                  "La réponse porte son unité : billes, "
                  "FCFA…"),
                 ("Ne pas relire la question.",
                  "Not rereading the question.",
                  "Relire à voix haute avant de "
                  "répondre.")]),
    "M10": dict(
        matos=["Bouliers 4 tiges", "Objets à partager",
               "Coupelles", "Ardoises"],
        moves=[("Perles : moitié de 24 — 24 ÷ 2 = 12, "
                "2 parts égales.",
                "Half of 24 — 24 ÷ 2 = 12, 2 equal parts."),
               ("Perles : tiers de 18 — 18 ÷ 3 = 6, 3 parts "
                "égales.",
                "Third of 18 — 18 ÷ 3 = 6, 3 equal parts."),
               ("Perles : quart de 20 — 20 ÷ 4 = 5.",
                "Quarter of 20 — 20 ÷ 4 = 5.")],
        phases=[("5 min", 5, "La moitié · The half",
                 "Perles : 24 ÷ 2, 480 ÷ 2 — 2 parts "
                 "égales."),
                ("10 min", 10, "Tiers et quarts · Thirds "
                 "and quarters",
                 "Perles : 18 ÷ 3, 20 ÷ 4, 639 ÷ 3 — "
                 "partager."),
                ("5 min", 5, "Parts égales · Equal parts",
                 "Perles : vérifier — chaque part doit "
                 "être égale."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes fractions · Fraction "
                 "problems",
                 "Perles : « la moitié de 96 » — 96 ÷ "
                 "2."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Partager en parts inégales.",
                  "Sharing into unequal parts.",
                  "Distribuer 1 par 1 — toutes les "
                  "coupelles égales."),
                 ("Confondre moitié et quart.",
                  "Mixing half and quarter.",
                  "Compter les parts : 2, 3 ou 4 — le "
                  "dire."),
                 ("Chercher la moitié d'un nombre impair.",
                  "Halving an odd number.",
                  "Vérifier pair d'abord : 0, 2, 4, 6, "
                  "8 à la fin.")]),
    "M11": dict(
        matos=["Bouliers 4 tiges", "Bande 1-10000",
               "Cartes révision", "Ardoises"],
        moves=[("Perles : 2435, 9009, 213 — tout se lit "
                "tige par tige.",
                "2435, 9009, 213 — read rod by rod."),
               ("Perles : 123 × 4 = 492, 639 ÷ 3 = 213 — "
                "les techniques.",
                "123 × 4 = 492, 639 ÷ 3 = 213 — the "
                "methods."),
               ("Perles : moitié, tiers, quart — parts "
                "égales.",
                "Half, third, quarter — equal parts.")],
        phases=[("5 min", 5, "Grands nombres · Big numbers",
                 "Perles : 2435, 9009, 5005 — lire et "
                 "décomposer."),
                ("10 min", 10, "Les 4 opérations · The 4 "
                 "operations",
                 "Perles : ×3×1, ÷ posée, +, − — la "
                 "technique d'abord."),
                ("5 min", 5, "Écoute et fractions · Listen, "
                 "fractions",
                 "Perles : dictée puis moitié, tiers, "
                 "quart."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes bilan · Review "
                 "problems",
                 "Perles : « en tout », « part », "
                 "deux étapes."),
                ("6 min", 6, "Bilan noté /8 · Scored "
                 "check-up",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Sauter le nom de la technique.",
                  "Skipping the method name.",
                  "« La technique ? » — dire avant de "
                  "calculer."),
                 ("Négliger la vérification boulier.",
                  "Neglecting the abacus check.",
                  "Chaque réponse se montre au boulier "
                  "une fois."),
                 ("Panic au bilan : tout d'un coup.",
                  "Panic at the check-up: all at once.",
                  "Une question à la fois — le rythme "
                  "du rituel.")]),
}

OBJ = {
    1: ("Read 4-rod numbers; revise +, −, ×2-9.",
        "Lire à 4 tiges ; réviser +, −, ×2-9.",
        "révisions 4 tiges"),
    2: ("First self-check: review — /8.",
        "Premier « Je fais le point » : révisions — noté /8.",
        "révisions + éval /8"),
    3: ("Big numbers to 9999; 10,000 = ten thousand.",
        "Grands nombres à 9999 ; 10 000 = dix mille.",
        "grands nombres"),
    4: ("Decompose 0-9999: m, c, d, u — zeros keep the spot.",
        "Décomposer 0-9999 : m, c, d, u — les zéros gardent la place.",
        "décomposition"),
    5: ("Self-check: the big numbers — /8.",
        "Bilan : les grands nombres — noté /8.",
        "grands nombres + éval /8"),
    6: ("÷ as equal sharing: share 1 by 1.",
        "÷ comme partage égal : distribuer 1 par 1.",
        "sens de ÷"),
    7: ("÷ is the inverse of ×.",
        "÷ est l'inverse de ×.",
        "÷ inverse de ×"),
    8: ("Self-check: the meaning of ÷ — /8.",
        "Bilan : le sens de ÷ — noté /8.",
        "sens de ÷ + éval /8"),
    9: ("Division facts ÷2-÷5, fast.",
        "Tables de division ÷2-÷5, vite.",
        "tables ÷2-5"),
    10: ("Division facts ÷6-÷9, keep ÷2-÷5.",
         "Tables de division ÷6-÷9, garder ÷2-÷5.",
         "tables ÷6-9"),
    11: ("Self-check: all division facts — /8.",
         "Bilan : toutes les tables de ÷ — noté /8.",
         "tables de ÷ + éval /8"),
    12: ("Written × 3-digit × 1-digit: units first, carry.",
         "× posée 3 chiffres × 1 chiffre : unités d'abord, retenue.",
         "× posée 3×1"),
    13: ("Written × with keeper zeros.",
         "× posée avec zéros gardiens.",
         "× posée zéros"),
    14: ("Self-check: written × 3×1 — /8.",
         "Bilan : la × posée 3×1 — noté /8.",
         "× posée + éval /8"),
    15: ("Written ÷ 2-digit ÷ 1-digit: think ×.",
         "÷ posée 2 chiffres ÷ 1 chiffre : penser ×.",
         "÷ posée 2×1"),
    16: ("Written ÷ 3-digit ÷ 1-digit: hundreds first.",
         "÷ posée 3 chiffres ÷ 1 chiffre : centaines d'abord.",
         "÷ posée 3×1"),
    17: ("Self-check: written ÷ — /8.",
         "Bilan : la ÷ posée — noté /8.",
         "÷ posée + éval /8"),
    18: ("Add big numbers with carries, rod by rod.",
         "Additionner les grands nombres avec retenues, tige par tige.",
         "+ grands"),
    19: ("Subtract big numbers with borrows, rod by rod.",
         "Soustraire les grands nombres avec emprunts, tige par tige.",
         "− grands"),
    20: ("Self-check: + and − big numbers — /8.",
         "Bilan : + et − grands nombres — noté /8.",
         "+/− grands + éval /8"),
    21: ("Listen to big numbers: write, zeros keep the spot.",
         "Écouter les grands nombres : écrire, les zéros gardent la "
         "place.",
         "écoute nombres"),
    22: ("Listen to operations: name the method, calculate.",
         "Écouter les opérations : nommer la technique, calculer.",
         "écoute opérations"),
    23: ("Self-check: I listen — /8.",
         "Bilan : j'écoute — noté /8.",
         "écoute + éval /8"),
    24: ("Multiply problems: find « in all ».",
         "Problèmes × : chercher le « en tout ».",
         "problèmes ×"),
    25: ("Share problems: find the « share ».",
         "Problèmes ÷ : chercher la « part ».",
         "problèmes ÷"),
    26: ("Self-check: problems ×/÷ — /8.",
         "Bilan : problèmes ×/÷ — noté /8.",
         "problèmes + éval /8"),
    27: ("The half = share into 2 equal parts.",
         "La moitié = partager en 2 parts égales.",
         "moitié"),
    28: ("Thirds and quarters = 3 or 4 equal parts.",
         "Tiers et quarts = 3 ou 4 parts égales.",
         "tiers, quarts"),
    29: ("Self-check: fractions — /8.",
         "Bilan : les fractions — noté /8.",
         "fractions + éval /8"),
    30: ("Review: read, decompose, compare big numbers.",
         "Réviser : lire, décomposer, comparer les grands nombres.",
         "révision grands"),
    31: ("Review: ×3×1, written ÷, +, −.",
         "Réviser : ×3×1, ÷ posée, +, −.",
         "révision opérations"),
    32: ("Review: listening and fractions.",
         "Réviser : écoute et fractions.",
         "révision écoute, fractions"),
    33: ("Assessment 1: all of CM1 — /8.",
         "Bilan 1 : tout le CM1 — noté /8.",
         "bilan 1 + éval /8"),
    34: ("Review: everyday problems, choose the operation.",
         "Réviser : problèmes de tous les jours, choisir l'opération.",
         "révision problèmes"),
    35: ("Final check: ready for CM2! — /8.",
         "Bilan final : prêt pour le CM2 ! — noté /8.",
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
    1: (2435, "2435 : révision 4 tiges"),
    2: (3210, "3210 : le point révisions"),
    3: (4215, "4215 : milliers d'abord"),
    4: (3050, "3050 : le zéro garde la place"),
    5: (6320, "6320 : le point grands nombres"),
    6: (6, "12 ÷ 2 = 6 : partage égal"),
    7: (7, "42 ÷ 6 = 7 : l'inverse de ×"),
    8: (24, "24 : le point sens de ÷"),
    9: (5, "10 ÷ 2 = 5 : table de ÷2"),
    10: (7, "42 ÷ 6 = 7 : table de ÷6"),
    11: (9, "81 ÷ 9 = 9 : le point tables de ÷"),
    12: (492, "123 × 4 = 492 : × posée 3×1"),
    13: (820, "205 × 4 = 820 : le zéro garde la place"),
    14: (1521, "507 × 3 = 1521 : le point ×3×1"),
    15: (12, "84 ÷ 7 = 12 : ÷ posée 2×1"),
    16: (213, "639 ÷ 3 = 213 : ÷ posée 3×1"),
    17: (212, "848 ÷ 4 = 212 : le point ÷ posée"),
    18: (5300, "3450 + 1850 = 5300 : addition"),
    19: (3150, "5000 − 1850 = 3150 : soustraction"),
    20: (5555, "1234 + 4321 = 5555 : le point + et −"),
    21: (9009, "9009 : le zéro garde la place"),
    22: (42, "6 × 7 = 42 : j'écoute, je calcule"),
    23: (213, "639 ÷ 3 = 213 : le point j'écoute"),
    24: (492, "123 × 4 = 492 : problème « en tout »"),
    25: (213, "639 ÷ 3 = 213 : problème « part »"),
    26: (212, "848 ÷ 4 = 212 : le point problèmes"),
    27: (12, "24 ÷ 2 = 12 : la moitié"),
    28: (6, "18 ÷ 3 = 6 : le tiers"),
    29: (213, "639 ÷ 3 = 213 : le point fractions"),
    30: (9999, "9999 : le plus grand à 4 chiffres"),
    31: (492, "123 × 4 = 492 : révision opérations"),
    32: (9009, "9009 : révision écoute"),
    33: (2435, "2435 : le bilan 1"),
    34: (505, "495 + 10 = 505 : révision problèmes"),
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
         "Abacus · Manuel de l'enseignant · G5 — AICB · Oak "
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
         "FR (provisoire) : CM1 — adaptations pour la "
         "classe bilingue — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    en_ref = (f"EN : international primary — Grade 5, big numbers to "
              f"10,000, written multiplication and division, fractions "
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
