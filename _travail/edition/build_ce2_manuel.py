#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — DOUBLES PAGES MANUEL de l'enseignant (S1–35) : une double page
par séance. Page 1 = vue pédagogique (objectif + matériel, geste du
boulier avec soroban 3 tiges, déroulé minuté 45 min avec gestes de
perles, erreurs fréquentes). Page 2 = pages élève en réduction avec
réponses en rouge + texte de la dictée + évaluation + références.
Les pages élève sont rendues par les 3 builders CE2 (page_gauche/
page_droite avec corrige=True), en miroir du livre. Technique CE2 :
tables ×2-9, × posée (2×1), ÷ inverse de × (pas de ÷ au boulier),
fractions, mesures — DIRECT + C5 + C10 en révisions.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ce2_m1m4 as m14
import build_ce2_m5m8 as m57
import build_ce2_m9m11 as m811
def fmt(n):
    return f"{n:,}".replace(",", " ")

W, H = 210 * mm, 297 * mm
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

ALL = {}
for src in (m14.SEANCES, m57.SEANCES, m811.SEANCES):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))

import build_kg_m1m2 as g

# pages miroir en couleurs CE2 (les globals du gabarit restent sur KG)
g.NIV, g.ACC, g.ACC_P = 5, ACCENT[5], ACCENT_PALE[5]

PAGE_FN = {}
for S in ALL:
    PAGE_FN[S] = (g.page_gauche, g.page_droite)

# ---------------------------------------------------------------- pédagogie par module
# moves : 3 lignes « Perles : … » affichées à côté du soroban du geste
# phases : (minute, min, descriptif, geste de perles) — A..F fixes
# erreurs : (fr, en, remède)
PED = {
    "M1": dict(
        matos=["Bouliers 3 tiges", "Bande 1-1000", "Tableau",
               "Ardoises"],
        moves=[("Perles : 236, 450, 708 — tige par tige, à voix "
                "haute.",
                "236, 450, 708 — rod by rod, out loud."),
               ("Perles : 415 − 8 — échange 1 dizaine.",
                "415 take 8 — exchange one ten."),
               ("Perles : 123 + 245 — DIRECT, sans retenue.",
                "123 + 245 — direct, no carry.")],
        phases=[("5 min", 5, "Révision 3 tiges · Three rods",
                 "Perles : 236, 450, 708 — lire à voix "
                 "haute."),
                ("10 min", 10, "DIRECT, C5 et C10 · Direct, C5, C10",
                 "Perles : 123 + 245, 415 − 8, 60 − 8, 31 + 4 "
                 "— nommer la technique."),
                ("5 min", 5, "Bande des nombres · Number band",
                 "Perles : compléter par bonds de 1 et de "
                 "10."),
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
        erreurs=[("Oublier l'échange à 10.",
                  "Forgetting the exchange.",
                  "10 terres = 1 dizaine : l'échange se "
                  "montre au boulier."),
                 ("Lire 236 « 23-6 ».",
                  "Reading 236 as twenty-three six.",
                  "Une tige = un rang : centaines, "
                  "dizaines, unités."),
                 ("Choisir C10 quand DIRECT suffit.",
                  "Using C10 when direct works.",
                  "Terres libres = DIRECT — vérifier avant "
                  "de poser.")]),
    "M2": dict(
        matos=["Bouliers 3 tiges", "Objets par groupes",
               "Cartes groupes", "Ardoises"],
        moves=[("Perles : 5 groupes de 2 — 10 : le résultat "
                "se lit d'un regard.",
                "5 groups of 2 — 10: the result reads at a "
                "glance."),
               ("Perles : 3 + 3 + 3 = 9 = 3 × 3.",
                "3 + 3 + 3 = 9 = 3 × 3."),
               ("Perles : les groupes égaux remplissent la "
                "tige.",
                "Equal groups fill the rod.")],
        phases=[("5 min", 5, "Groupes égaux · Equal groups",
                 "Perles : 5 × 2 — 5 groupes de 2, compter "
                 "par bonds."),
                ("10 min", 10, "Problèmes × · × word problems",
                 "Perles : paniers, billes, FCFA — compter "
                 "les groupes d'abord."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : cacher le boulier — dire "
                 "« groupes de »."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes au choix · Choose "
                 "problems",
                 "Perles : 3 × 5 ou 3 + 5 ? la question "
                 "décide."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Additionner les groupes et les objets.",
                  "Adding groups and objects.",
                  "« 5 groupes de 2 » = 5 × 2 — relire la "
                  "phrase."),
                 ("Confondre 3 × 5 et 3 + 5.",
                  "Mixing 3 × 5 and 3 + 5.",
                  "Montrer les deux au boulier : groupes "
                  "égaux ou pas."),
                 ("Compter 1 par 1 sans bonds.",
                  "Counting by ones only.",
                  "Compter par bonds : 2, 4, 6, 8… — la "
                  "table s'entend.")]),
    "M3": dict(
        matos=["Bouliers 3 tiges", "Cartes tables 2-9",
               "Tableau", "Ardoises"],
        moves=[("Perles : 7 × 2 — 7 groupes de 2, de 2 en "
                "2.",
                "7 × 2 — 7 groups of 2, in steps of 2."),
               ("Perles : 9 × 3 — la table s'entend en "
                "bonds.",
                "9 × 3 — the table sounds in steps."),
               ("Perles : chaque produit se vérifie d'un "
                "regard.",
                "Every product checks at a glance.")],
        phases=[("5 min", 5, "La nouvelle table · The new "
                 "table",
                 "Perles : réciter la table en montrant les "
                 "bonds."),
                ("10 min", 10, "La table au boulier · The table on "
                 "the abacus",
                 "Perles : 8 × 6 — 8 groupes de 6, un groupe "
                 "à la fois."),
                ("5 min", 5, "Révision tables précédentes · "
                 "Review",
                 "Perles : 6 items mélangés des tables "
                 "vues."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("6 min", 6, "Problèmes tables · Table "
                 "problems",
                 "Perles : groupes égaux — compter "
                 "d'abord."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Réciter sans comprendre.",
                  "Reciting without meaning.",
                  "Chaque produit se montre au boulier : "
                  "groupes égaux."),
                 ("Décaler d'un bond.",
                  "Slipping one step.",
                  "Pointer la tige : 6, 12, 18… un bond = "
                  "une perle."),
                 ("Mélanger ×6 et ×7.",
                  "Mixing ×6 and ×7.",
                  "Révision quotidienne des tables déjà "
                  "vues.")]),
    "M4": dict(
        matos=["Bouliers 3 tiges", "Fiches × posée",
               "Tableau", "Ardoises"],
        moves=[("Perles : 23 × 3 — 20 × 3 = 60, puis 3 × 3 = "
                "9 : 69.",
                "23 × 3 — 20 × 3 = 60, then 3 × 3 = 9: 69."),
               ("Perles : 3 × 7 = 21 — pose 1, échange 2 "
                "dizaines.",
                "3 × 7 = 21 — set 1, exchange 2 tens."),
               ("Perles : 20 × 7 = 140 — 14 dizaines : "
                "161.",
                "20 × 7 = 140 — 14 tens: 161.")],
        phases=[("5 min", 5, "× posée sans échange · Written "
                 "×, no exchange",
                 "Perles : 23 × 3 — dizaines puis "
                 "unités."),
                ("10 min", 10, "× posée avec échange · Written ×, "
                 "exchange",
                 "Perles : 23 × 7 — l'échange passe la "
                 "dizaine."),
                ("5 min", 5, "Distributivité · "
                 "Distributivity",
                 "Perles : 23 × 7 = 20 × 7 + 3 × 7 — "
                 "montrer les deux parts."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes × posée · Written × "
                 "problems",
                 "Perles : 15 billes à 8 FCFA — une ligne "
                 "à la fois."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Poser le produit des unités tel quel "
                  "(21).",
                  "Writing the ones product as is (21).",
                  "21 = 1 je pose, 2 dizaines "
                  "j'échange — l'échange se montre."),
                 ("Oublier l'échange.",
                  "Forgetting the exchange.",
                  "Pointe la tige des dizaines : elle "
                  "grossit de 2."),
                 ("Multiplier les dizaines avant les "
                  "unités.",
                  "Multiplying tens before ones.",
                  "Unités d'abord — l'échange vient "
                  "ensuite.")]),
    "M5": dict(
        matos=["Bouliers 3 tiges", "Bande 1-1000",
               "Cartes nombres", "Ardoises"],
        moves=[("Perles : 999 — les trois tiges "
                "pleines.",
                "999 — all three rods full."),
               ("Perles : « et 1 de plus » — 1000, mille "
                "sort du cadre.",
                "One more — 1000, one thousand."),
               ("Perles : 483 = 4c + 8d + 3u.",
                "483 = 4h + 8t + 3o.")],
        phases=[("5 min", 5, "Mille · One thousand",
                 "Perles : 990, 991… 999, puis « et 1 de "
                 "plus »."),
                ("10 min", 10, "Décomposer 0-999 · Decompose "
                 "0-999",
                 "Perles : 483 = 400 + 80 + 3 — le rang "
                 "décide."),
                ("5 min", 5, "Comparer · Compare",
                 "Perles : 705/750 — centaines d'abord, "
                 "puis dizaines."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes grands nombres · Big "
                 "number problems",
                 "Perles : 10 groupes de 100 — compter par "
                 "centaines."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Écrire 999 + 1 = 100 avec 4 tiges.",
                  "Writing 999 + 1 with a fourth rod.",
                  "3 tiges jusqu'à 999 ; 1000 se dit et "
                  "s'écrit — « mille »."),
                 ("Oublier le zéro dans 705.",
                  "Forgetting zero in 705.",
                  "Tige vide = 0 : la montrer au "
                  "boulier."),
                 ("Confondre 609 et 690.",
                  "Mixing 609 and 690.",
                  "Le rang décide : montrer les deux au "
                  "boulier.")]),
    "M6": dict(
        matos=["Bouliers 3 tiges", "Objets à partager",
               "Cartes ×/÷", "Ardoises"],
        moves=[("Perles : 12 en 2 parts égales — 6 "
                "chacune.",
                "12 into 2 equal parts — 6 each."),
               ("Perles : 6 × 2 = 12, donc 12 ÷ 2 = 6 — "
                "l'inverse.",
                "6 × 2 = 12, so 12 ÷ 2 = 6 — the "
                "inverse."),
               ("Perles : pas de ÷ au boulier — on pense "
                "×.",
                "No ÷ on the abacus — think ×.")],
        phases=[("5 min", 5, "Partage égal · Equal sharing",
                 "Objets : partager 12 en 2, puis en 3 — "
                 "parts égales."),
                ("10 min", 10, "÷ = inverse de × · ÷ = inverse of "
                 "×",
                 "Perles : 3 × 7 = 21, donc 21 ÷ 7 = 3 — "
                 "la carte paire."),
                ("5 min", 5, "Calcul de tête · Mental maths",
                 "Perles : dire le × qui répond au ÷."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes partages · Sharing "
                 "problems",
                 "Perles : 24 billes en 6 parts — "
                 "l'inverse aide."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Vouloir « diviser » au boulier.",
                  "Trying to « divide » on the abacus.",
                  "Pas de ÷ au boulier : penser à "
                  "l'inverse ×."),
                 ("Parts inégales.",
                  "Unequal parts.",
                  "Distribuer 1 par 1 : les parts restent "
                  "égales."),
                 ("Quotient trop grand.",
                  "Quotient too big.",
                  "Vérifier : quotient × diviseur = "
                  "départ.")]),
    "M7": dict(
        matos=["Bouliers 3 tiges", "Feuilles à plier",
               "Objets à partager", "Ardoises"],
        moves=[("Perles : la moitié de 12 — 6 : on "
                "partage en 2.",
                "Half of 12 — 6: share into 2."),
               ("Perles : le tiers de 9 — 3 : on partage "
                "en 3.",
                "A third of 9 — 3: share into 3."),
               ("Perles : 2 quarts + 1 quart = 3 quarts — "
                "les parts s'ajoutent.",
                "2 quarters + 1 quarter = 3 quarters — "
                "add the parts.")],
        phases=[("5 min", 5, "Moitié, tiers, quart · Half, "
                 "third, quarter",
                 "Plier une feuille : 1/2, puis 1/4 — "
                 "l'axe de symétrie."),
                ("10 min", 10, "Fractions d'un tout · Fractions of "
                 "a whole",
                 "Perles : 16 ÷ 2 = 8 — la moitié se "
                 "partage au boulier."),
                ("5 min", 5, "Égalités · Equivalents",
                 "Feuille pliée : 2 quarts couvrent 1 "
                 "moitié — 1/2 = 2/4."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Parts qui s'ajoutent · Adding "
                 "parts",
                 "Objets : 2 quarts + 1 quart de "
                 "gâteau."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Additionner les tout (1/2 + 1/4 = 2/6).",
                  "Adding wholes (1/2 + 1/4 = 2/6).",
                  "Les parts s'ajoutent, le tout reste le "
                  "même."),
                 ("Partager en parts inégales.",
                  "Sharing into unequal parts.",
                  "Le pli garantit parts égales."),
                 ("Oublier le mot « quart ».",
                  "Forgetting the word quarter.",
                  "Nommer : moitié, tiers, quart — "
                  "toujours.")]),
    "M8": dict(
        matos=["Bouliers 3 tiges", "Règle graduée",
               "Balance et objets", "Pièces FCFA"],
        moves=[("Perles : 100 mm + 100 mm + 100 mm = "
                "300 mm — le tour.",
                "100 mm + 100 mm + 100 mm = 300 mm — the "
                "way around."),
               ("Perles : 500 g + 250 g = 750 g.",
                "500 g + 250 g = 750 g."),
               ("Perles : 500 − 100 = 400 FCFA de "
                "rendu.",
                "500 take 100 = 400 FCFA change.")],
        phases=[("5 min", 5, "Longueurs et périmètre · "
                 "Lengths, perimeter",
                 "Règle : mesurer, puis additionner les "
                 "côtés."),
                ("10 min", 10, "Masses et contenances · Weight, "
                 "capacity",
                 "Balance : peser, additionner, "
                 "partager en parts égales."),
                ("5 min", 5, "Monnaie FCFA · FCFA money",
                 "Pièces : payer, rendre — compter "
                 "jusqu'à la somme."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes à deux étapes · "
                 "Two-step problems",
                 "Perles : une étape à la fois, tout au "
                 "boulier."),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Additionner mm et cm sans "
                  "convertir.",
                  "Adding mm and cm without converting.",
                  "Convertir d'abord : 1 cm = 10 mm."),
                 ("Rendre trop de monnaie.",
                  "Giving too much change.",
                  "Compter jusqu'à la somme donnée — "
                  "le rendu s'arrête."),
                 ("Oublier l'unité.",
                  "Forgetting the unit.",
                  "La réponse porte son unité : mm, g, "
                  "L, FCFA.")]),
    "M9": dict(
        matos=["Bouliers 3 tiges", "Horloge de classe",
               "Sablier", "Ardoises"],
        moves=[("Perles : 3 quarts d'heure — 3 × 15 = "
                "45 min.",
                "3 quarter hours — 3 × 15 = 45 min."),
               ("Perles : 45 + 15 = 60 min = 1 h — la "
                "tige se remplit.",
                "45 + 15 = 60 min = 1 h — the rod fills."),
               ("Perles : 60 − 20 = 40 min.",
                "60 take 20 = 40 min.")],
        phases=[("5 min", 5, "Lire l'heure · Tell the "
                 "time",
                 "Horloge : heure pleine, puis et "
                 "quart, et demie."),
                ("10 min", 10, "Durées · Elapsed time",
                 "Perles : 45 + 15 = 60 — j'arrive à "
                 "l'heure pleine."),
                ("5 min", 5, "Quarts d'heure · Quarter "
                 "hours",
                 "Horloge : compter les quarts — 15, 30, "
                 "45, 60."),
                ("5 min", 5, "Dictée au boulier · Dictation",
                 "Perles : chaque item lu 2 fois — montre, "
                 "écris."),
                ("5 min", 5, "Problèmes temps · Time "
                 "problems",
                 "Perles : activité de la classe — "
                 "combien de minutes ?"),
                ("4 min", 4, "Auto-évaluation ou éval /8 · "
                 "Self-check",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Confondre aiguilles.",
                  "Mixing up the hands.",
                  "Petite = heures, grande = minutes — "
                  "le dire à voix haute."),
                 ("Dépasser 60 sans convertir.",
                  "Going past 60 without converting.",
                  "60 min = 1 h : convertir dès "
                  "l'arrivée à 60."),
                 ("Compter 90 min dans 1 h.",
                  "Counting 90 min in 1 h.",
                  "Retrouver 60 sur l'horloge : le "
                  "cadran montre le vrai.")]),
    "M10": dict(
        matos=["Bouliers 3 tiges", "Figures et solides",
               "Tableaux de données", "Ardoises"],
        moves=[("Perles : 2 carrés — 2 × 4 = 8 "
                "côtés.",
                "2 squares — 2 × 4 = 8 sides."),
               ("Perles : cube — 6 faces + 12 arêtes = "
                "18.",
                "Cube — 6 faces + 12 edges = 18."),
               ("Perles : 4 boules + 3 boules = 7 — "
                "données triées.",
                "4 balls + 3 balls = 7 — data sorted.")],
        phases=[("5 min", 5, "Figures planes · Plane "
                 "shapes",
                 "Équerre : l'angle droit — compter les "
                 "côtés."),
                ("10 min", 10, "Solides · Solids",
                 "Boîte : compter faces, arêtes, "
                 "sommets — 6, 12, 8."),
                ("5 min", 5, "Symétrie · Symmetry",
                 "Plier : l'axe qui superpose — une "
                 "moitié = l'autre."),
                ("5 min", 5, "Données · Data",
                 "Tableau à double entrée : trier, "
                 "puis additionner."),
                ("6 min", 6, "Bilan noté /8 · Scored "
                 "check-up",
                 "Perles : chaque réponse se montre au "
                 "boulier.")],
        erreurs=[("Compter les faces du cube « 4 ».",
                  "Counting 4 cube faces.",
                  "Une boîte réelle dans les mains : "
                  "6 faces."),
                 ("Confondre arêtes et sommets.",
                  "Mixing edges and corners.",
                  "Arête = le bord ; sommet = la "
                  "pointe."),
                 ("Oublier le titre du tableau.",
                  "Forgetting the table title.",
                  "Lire le titre avant de répondre.")]),
}

OBJ = {
    1: ("Review everything: read, +, −, C5, C10.",
        "Réviser tout : lire, +, −, C5, C10.", "révisions"),
    2: ("First self-check: review — /8.",
        "Premier « Je fais le point » : révisions — noté /8.",
        "révisions + éval /8"),
    3: ("See × as equal groups: 5 × 2 = 10.",
        "Voir × comme groupes égaux : 5 × 2 = 10.", "sens de ×"),
    4: ("Solve simple × word problems.",
        "Résoudre des problèmes × simples.", "problèmes ×"),
    5: ("Self-check: the meaning of × — /8.",
        "Bilan : le sens de × — noté /8.", "sens de × + éval /8"),
    6: ("The 2 times table, fast.",
        "La table de 2, vite.", "table ×2"),
    7: ("The 3 times table, plus ×2 in review.",
        "La table de 3, plus ×2 en révision.", "table ×3"),
    8: ("The 4 times table: double of ×2.",
        "La table de 4 : double de ×2.", "table ×4"),
    9: ("The 5 times table: ends in 0 or 5.",
        "La table de 5 : finit par 0 ou 5.", "table ×5"),
    10: ("The 6 times table, keep ×2-×5.",
         "La table de 6, garder ×2-×5.", "table ×6"),
    11: ("The 7 times table, keep ×2-×6.",
         "La table de 7, garder ×2-×6.", "table ×7"),
    12: ("The 8 times table, keep ×2-×7.",
         "La table de 8, garder ×2-×7.", "table ×8"),
    13: ("Self-check: all tables ×2-×9 — /8.",
         "Bilan : toutes les tables ×2-×9 — noté /8.",
         "tables + éval /8"),
    14: ("Written × 2-digit × 1-digit, no exchange.",
         "× posée 2 chiffres × 1 chiffre, sans échange.",
         "× posée sans échange"),
    15: ("Written × with the exchange (distributivity).",
         "× posée avec échange (distributivité).",
         "× posée avec échange"),
    16: ("Self-check: written × — /8.",
         "Bilan : la × posée — noté /8.", "× posée + éval /8"),
    17: ("1000 = 10 hundreds; ten thousands.",
         "1000 = 10 centaines ; dix mille.", "grands nombres"),
    18: ("Decompose 0-999: hundreds, tens, ones.",
         "Décomposer 0-999 : centaines, dizaines, unités.",
         "décomposition"),
    19: ("Self-check: big numbers — /8.",
         "Bilan : les grands nombres — noté /8.",
         "grands nombres + éval /8"),
    20: ("÷ as equal sharing, inverse of × (no ÷ beads).",
         "÷ comme partage égal, inverse de × (pas de ÷ au boulier).",
         "sens de ÷"),
    21: ("Self-check: ÷, the inverse of × — /8.",
         "Bilan : ÷, inverse de × — noté /8.", "÷ + éval /8"),
    22: ("Half, third, quarter via sharing.",
         "Moitié, tiers, quart via le partage.", "fractions"),
    23: ("Fractions of a length; 1/2 = 2/4.",
         "Fractions d'une longueur ; 1/2 = 2/4.", "fractions"),
    24: ("Add parts: 2 quarters + 1 quarter.",
         "Additionner les parts : 2 quarts + 1 quart.", "fractions"),
    25: ("Self-check: fractions — /8.",
         "Bilan : les fractions — noté /8.", "fractions + éval /8"),
    26: ("Lengths mm-cm-m; perimeter = add sides.",
         "Longueurs mm-cm-m ; périmètre = additionner les côtés.",
         "longueurs"),
    27: ("Weights g/kg; capacity in litres.",
         "Masses g/kg ; contenances en litres.", "masses"),
    28: ("FCFA money: add purchases, give change.",
         "Monnaie FCFA : ajouter les achats, rendre.",
         "monnaie"),
    29: ("Self-check: measures and money — /8.",
         "Bilan : mesures et monnaie — noté /8.",
         "mesures + éval /8"),
    30: ("Tell the time; quarter and half hours.",
         "Lire l'heure ; quart et demi-heure.", "heure"),
    31: ("Elapsed time: add and subtract minutes.",
         "Durées : ajouter et soustraire des minutes.", "durées"),
    32: ("Self-check: time — /8.",
         "Bilan : le temps — noté /8.", "temps + éval /8"),
    33: ("Plane shapes, right angles, symmetry.",
         "Figures planes, angles droits, symétrie.", "géométrie"),
    34: ("Solids: faces, edges, corners; data tables.",
         "Solides : faces, arêtes, sommets ; tableaux de données.",
         "solides + données"),
    35: ("Final check-up: the CE2 year — /8.",
         "Bilan final : l'année CE2 — noté /8.", "tout l'année"),
}

MODULE_OF = {}
for mid, sl in [("M1", (1, 2)), ("M2", (3, 4, 5)),
                ("M3", (6, 7, 8, 9, 10, 11, 12, 13)),
                ("M4", (14, 15, 16)), ("M5", (17, 18, 19)),
                ("M6", (20, 21)), ("M7", (22, 23, 24, 25)),
                ("M8", (26, 27, 28, 29)), ("M9", (30, 31, 32)),
                ("M10", (33, 34, 35))]:
    for S in sl:
        MODULE_OF[S] = mid
assert len(MODULE_OF) == 35

# ---------------------------------------------------------------- geste : nombre + légende
GESTE_OVR = {
    1: (236, "236 : révision 3 tiges"),
    2: (325, "325 : le point révisions"),
    3: (12, "5 × 2 = 12 : groupes égaux"),
    4: (12, "6 × 4 = 24 : problèmes ×"),
    5: (30, "30 : le point sens de ×"),
    6: (14, "7 × 2 = 14 : table de 2"),
    7: (21, "7 × 3 = 21 : table de 3"),
    8: (24, "6 × 4 = 24 : table de 4"),
    9: (35, "7 × 5 = 35 : table de 5"),
    10: (48, "8 × 6 = 48 : table de 6"),
    11: (42, "6 × 7 = 42 : table de 7"),
    12: (64, "8 × 8 = 64 : table de 8"),
    13: (81, "9 × 9 = 81 : le point tables"),
    14: (69, "23 × 3 = 69 : × posée sans échange"),
    15: (161, "23 × 7 = 161 : × posée avec échange"),
    16: (161, "23 × 7 = 161 : le point × posée"),
    17: (999, "999 : mille = 10 centaines"),
    18: (483, "483 = 400 + 80 + 3"),
    19: (705, "705 : le point grands nombres"),
    20: (6, "12 ÷ 2 = 6 : partage égal"),
    21: (24, "24 : le point ÷ inverse de ×"),
    22: (5, "10 ÷ 2 = 5 : la moitié"),
    23: (8, "16 ÷ 2 = 8 : fractions de longueur"),
    24: (3, "2 quarts + 1 quart = 3 quarts"),
    25: (9, "18 ÷ 2 = 9 : le point fractions"),
    26: (300, "3 × 100 mm = 300 mm : périmètre"),
    27: (750, "500 g + 250 g = 750 g"),
    28: (350, "200 + 150 = 350 FCFA"),
    29: (500, "500 : le point mesures et monnaie"),
    30: (45, "3 quarts d'heure = 45 min"),
    31: (60, "45 + 15 = 60 min = 1 h"),
    32: (60, "60 : le point temps"),
    33: (8, "2 carrés = 8 côtés"),
    34: (18, "cube : 6 faces + 12 arêtes"),
    35: (999, "999 : le bilan final"),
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
         "Abacus · Manuel de l'enseignant · G4 — AICB · Oak "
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
         "FR (provisoire) : CE2 — adaptations pour la "
         "classe bilingue — en attente du programme béninois.",
         "Nunito", 8.4, INK_SOFT)
    en_ref = (f"EN : international primary — Grade 4, the tables 2-9, "
              f"written multiplication, sharing, fractions, measures — "
              f"{sp['titre'][1]}.")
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
    path = os.path.join(OUT, f"CE2_S{S:02d}_manuel.pdf")
    sp = ALL[S]
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CE2 · Manuel S{S} — {sp['titre'][0]} "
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
