#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Manuels de l'enseignant CE2 — Modules M1 (S1–2), M2 (S3–5), M4 (S14–16).
Même structure que le manuel M3 : page 1 guide pédagogique (objectif,
geste du boulier démontré avec chips de perles vérifiées, déroulement
45 min geste exact par phase, erreurs fréquentes) ; page 2 pages élève
réduites corrigées + texte de la dictée + corrigé pleine taille.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ce2_seance as eleve
from build_ce2_seance import rep
from build_ce2_m1m2 import SEANCES as SE12, page_gauche as pg12, \
    page_droite as pd12
from build_ce2_m4 import SEANCES_M4 as SE14, page_gauche as pg14, \
    page_droite as pd14
from build_ce2_m5 import SEANCES as SE17, page_gauche as pg17, \
    page_droite as pd17
from build_ce2_m6 import SEANCES as SE20, page_gauche as pg20, \
    page_droite as pd20
from build_ce2_m7 import SEANCES as SE22, page_gauche as pg22, \
    page_droite as pd22
from build_ce2_m8 import SEANCES as SE26, page_gauche as pg26, \
    page_droite as pd26
from build_ce2_m9 import SEANCES as SE30, page_gauche as pg30, \
    page_droite as pd30
from build_ce2_m10 import SEANCES as SE33, page_gauche as pg33, \
    page_droite as pd33
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = eleve.OUT
W, H = eleve.W, eleve.H
NIV = eleve.NIV
ACC, ACC_P = eleve.ACC, eleve.ACC_P
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

MODULES = {1: "M1M2", 2: "M1M2", 3: "M1M2", 4: "M1M2", 5: "M1M2",
           14: "M4", 15: "M4", 16: "M4",
           17: "M5", 18: "M5", 19: "M5", 20: "M6", 21: "M6",
           22: "M7", 23: "M7", 24: "M7", 25: "M7",
           26: "M8", 27: "M8", 28: "M8", 29: "M8",
           30: "M9", 31: "M9", 32: "M9",
           33: "M10", 34: "M10", 35: "M10"}
SEANCES = {}
SEANCES.update(SE12)
SEANCES.update(SE14)
SEANCES.update(SE17)
SEANCES.update(SE20)
SEANCES.update(SE22)
SEANCES.update(SE26)
SEANCES.update(SE30)
SEANCES.update(SE33)
PAGES = {"M1M2": (pg12, pd12), "M4": (pg14, pd14), "M5": (pg17, pd17),
         "M6": (pg20, pd20), "M7": (pg22, pd22),
         "M8": (pg26, pd26), "M9": (pg30, pd30),
         "M10": (pg33, pd33)}

# ------------------------------------------------------------------ pédagogie
def dictee_items(sp):
    if len(sp["dictee"][0]) == 3:
        return [(fr, en, v) for fr, en, v in sp["dictee"]]
    return [(fr, en, x * y) for fr, en, x, y in sp["dictee"]]

REF_EN = {
    1: "Place value; numbers to 100.",
    2: "Friendly numbers (5 and 10).",
    3: "Equal groups — meaning of multiplication.",
    4: "Equal groups — simple problems.",
    5: "Review — meaning of multiplication.",
    14: "2-digit × 1-digit multiplication.",
    15: "Zeros and distributivity.",
    16: "Review — written multiplication.",
    17: "Thousands Around Us — numbers to 10 000.",
    18: "Place value and decomposition.",
    19: "Review — big numbers.",
    20: "Sharing and measuring — meaning of ÷.",
    21: "Division facts, the inverse of ×.",
    22: "Fractions of a whole — halves, thirds, quarters.",
    23: "Fractions on a length; equivalents.",
    24: "Add and subtract like fractions.",
    25: "Review — fractions.",
    26: "Length — mm, cm, m, km; perimeter.",
    27: "Mass and capacity — kg, g, L, mL.",
    28: "Money — FCFA totals and change.",
    29: "Review — measures and money.",
    30: "Telling time — hours and minutes.",
    31: "Elapsed time; days and weeks.",
    32: "Review — time.",
    33: "Shapes around us; fun with symmetry.",
    34: "3-D shapes; data handling.",
    35: "Final review — the whole year.",
}

def phases(S):
    """Déroulement 45 min : geste de perles EXACT par phase."""
    if S == 1:
        perles_a = ("Perles : ciel = 5, terre = 1 ; montrer 23 puis 47 ; "
                    "lire dizaines d'abord, unités ensuite.")
        desc_a = "Découverte des perles et de la lecture · Beads and reading"
        perles_b = "Perles : montrer 23, 50, 81 ; répéter les yeux fermés."
        desc_b = "Lecture de bouliers dizaines puis unités · Abacus reading"
        oral = "Oral : montre 47 : 47 ; perle du ciel : 5 ; lis 50 : 5 dizaines"
    elif S == 2:
        perles_a = ("Perles : 8+2 = dizaine pleine (échange) ; "
                    "9+1, 4+1 = amis directs ; −8 +10 quand la tige déborde.")
        desc_a = "Amis de 5 et de 10 au boulier · Friends of 5 and 10"
        perles_b = "Perles : compléter l'ami ; vérifier tige pleine (5 ou 10)."
        desc_b = "Compléter les amis · Complete the friend"
        oral = ("Oral : l'ami de 8 : 2 ; 6+4 : 10 (dizaine pleine) ; "
                "4+1 : 5")
    elif S == 3:
        perles_a = ("Perles : 4, puis +4, puis +4 (addition répétée) ; compter les "
                    "groupes d'abord, les perles ensuite.")
        desc_a = "Groupes égaux et addition répétée · Equal groups"
        perles_b = "Perles : compter les groupes de points, écrire n × m."
        desc_b = "Compter les groupes et les points · Count groups"
        oral = "Oral : 3 × 4 : 3 groupes de 4 ; montre 12 au boulier"
    elif S == 4:
        perles_a = ("Perles : l'histoire d'abord (qui, combien de groupes, "
                    "combien dans chaque), montrer, puis multiplier.")
        desc_a = "Trouver les groupes dans une histoire · Find the groups"
        perles_b = "Perles : 3 sacs de 4, soit 4+4+4 ; écrire la multiplication."
        desc_b = "Multiplier pour résoudre · Multiply to solve"
        oral = "Oral : 2 × 8 : 8 + 8 = 16 ; trouve les groupes avant de multiplier"
    elif S == 5:
        perles_a = ("Perles : rappel — groupes égaux ; 2+2+2 se lit 3 × 2 ; "
                    "cases en début de ligne : chercher le facteur.")
        desc_a = "Rappel avant bilan · Quick recall"
        perles_b = "Perles : compléter additions et multiplications mixtes."
        desc_b = "Complétions mixtes · Mixed completions"
        oral = "Oral : 5 × 3 : 5 + 5 + 5 = 15 ; 2 + 2 + 2 : 3 × 2"
    elif S == 14:
        perles_a = ("Perles : 12 × 3 : poser 30 (10 × 3), puis ajouter 6 "
                    "(2 × 3) ; chaque produit à sa place.")
        desc_a = "Posée sans retenue, produits partiels · Partial products"
        perles_b = "Perles : poser dizaines, ajouter unités, lire le produit."
        desc_b = "4 posées guidées · 4 guided multiplications"
        oral = "Oral : 12 × 3 : pose 30, ajoute 6 = 36 ; vérifie au boulier"
    elif S == 15:
        perles_a = ("Perles : 23 × 4 : poser 80, ajouter 12 : 2 unités puis "
                    "+1 dizaine (8+1 : direct) ; 20 × 5 = 100 (2 tiges).")
        desc_a = "Retenue et zéros · Carrying and zeros"
        perles_b = ("Perles : ajouter chaque produit à sa place ; vérifier "
                    "l'échange +1 dizaine.")
        desc_b = "Retenues guidées · Guided carrying"
        oral = "Oral : 23 × 4 : pose 80, +12 (8 unités, +1 dizaine) = 92"
    else:  # 16
        perles_a = ("Perles : révision — décomposer, chaque produit à sa "
                    "place, lire ; viser zéro erreur.")
        desc_a = "Révision avant évaluation · Review before assessment"
        perles_b = ("Perles : chaque item d'évaluation se montre au boulier "
                    "avant d'être écrit.")
        desc_b = "Entraînement mixte · Mixed practice"
        oral = "Oral : décompose, chaque produit à sa place ; vise 8/8"
    if S == 17:
        perles_a = ("Perles : 4 tiges — 1re milliers ; montrer 2043, 5070, "
                    "8906 ; tige vide = 0.")
        desc_a = "Les 4 tiges et la lecture · 4 rods and reading"
        perles_b = "Perles : lire milliers d'abord, puis centaines, etc."
        desc_b = "Lecture de 3 bouliers à 4 tiges · 3 four-rod readings"
        oral = "Oral : lis 3457 : 3 milliers, 4 centaines, 5 dizaines, 7 unités"
    if S == 18:
        perles_a = ("Perles : 2605 — dizaines cachées ; échange "
                    "10 centaines = 1 millier (−10 +1).")
        desc_a = "Valeur des chiffres et échanges · Place value and trades"
        perles_b = "Perles : compléter la décomposition cachée."
        desc_b = "Décompositions à case cachée · Hidden-part decompositions"
        oral = "Oral : dans 2605, le 6 vaut 600 ; 10 centaines = 1 millier"
    if S == 19:
        perles_a = ("Perles : révision — 4 tiges, 4 places, zéros cachés ; "
                    "25 centaines = 2500.")
        desc_a = "Révision avant évaluation · Review before assessment"
        perles_b = ("Perles : chaque item d'évaluation se montre au boulier "
                    "avant d'être écrit.")
        desc_b = "Entraînement mixte · Mixed practice"
        oral = "Oral : 4 tiges, 4 places ; vise 8/8"
    if S == 20:
        perles_a = ("Perles : pose 12 à droite ; table de 3 : 4 ; pose 4 "
                    "à gauche, soustrais 3 × 4 = 12.")
        desc_a = "Partage équitable + warizan · Sharing + warizan division"
        perles_b = ("Perles : chaque ÷ commence par poser le dividende — "
                    "le quotient naît à gauche.")
        desc_b = "Quotient construit à gauche · Quotient built left"
        oral = ("Oral : 12 ÷ 3 : pose 12, table de 3 : 4, pose 4 à "
                "gauche, soustrais 12")
    if S == 21:
        perles_a = ("Perles : 84 ÷ 4 — 8 ≥ 4 : 2 en sautant une tige ; "
                    "puis 4 ≥ 4 : 1 ; on lit 21.")
        desc_a = "Warizan, quotient 2 chiffres · Warizan, 2-digit quotient"
        perles_b = ("Perles : chaque item d'évaluation se pose au boulier "
                    "avant d'être écrit.")
        desc_b = "Entraînement mixte · Mixed practice"
        oral = "Oral : 84 ÷ 4 : 2 puis 1, soit 21 ; chaque × donne deux ÷"
    if S == 22:
        perles_a = ("Perles : PAS de fractions au boulier — parts du "
                    "boulier inégales ; le boulier calcule ×2 (moitiés).")
        desc_a = ("Fractions d'un tout, parts égales · Fractions of a "
                  "whole, equal parts")
        perles_b = ("Perles : 1/2 de 8 : pose 8, ×2 donne 4 ; l'entier lié "
                    "seul va au boulier.")
        desc_b = "Entiers liés au boulier · Linked integers on the abacus"
        oral = "Oral : 1/4 : 1 part sur 4 parts égales ; ×2 : la moitié"
    if S == 23:
        perles_a = ("Perles : pose 100 (1 m) ; ÷2 : 50 = 1/2 m ; "
                    "÷4 : 25 = 1/4 m.")
        desc_a = ("Fractions du mètre, équivalences · Metre fractions, "
                  "equivalents")
        perles_b = ("Perles : les équivalences 1/2 = 2/4 se PROUVENT sur "
                    "bandes de papier.")
        desc_b = "Preuves sur bandes · Strip proofs"
        oral = "Oral : 1/2 m = 50 cm ; 1/4 m = 25 cm ; 2/4 = 1/2"
    if S == 24:
        perles_a = ("Perles : fractions AU CRAYON ; le boulier garde les "
                    "entiers (amis +/−) en calcul de tête.")
        desc_a = "Même dénominateur · Same-denominator fractions"
        perles_b = ("Perles : dictée de fractions ÉCRITE — pas de "
                    "boulier, aujourd'hui.")
        desc_b = "Dictée écrite, sans boulier · Written dictation"
        oral = ("Oral : même dénominateur : 3/8 + 2/8 = 5/8 ; "
                "boulier = entiers")
    if S == 25:
        perles_a = ("Perles : récap — parts égales, 1/2 = 2/4, même "
                    "dénominateur ; ×2–9 au boulier.")
        desc_a = "Récap fractions · Fractions recap"
        perles_b = ("Perles : chaque item d'évaluation se montre au "
                    "boulier (entiers) ; fractions sur papier.")
        desc_b = "Évaluation · Assessment"
        oral = "Oral : 1/2 = 2/4 = 4/8 ; vise 8/8"
    if S == 26:
        perles_a = ("Perles : convertir = décaler des tiges ; 2 m : pose "
                    "2, décale 2 tiges : 200 cm.")
        desc_a = "Longueurs mm–km, conversions · Length units, conversions"
        perles_b = ("Perles : périmètre = le TOUR : 5+5+5+5 ; poser 20 au "
                    "boulier, lire 20 cm.")
        desc_b = "Périmètre au boulier · Perimeter on the abacus"
        oral = ("Oral : 2 m : pose 2, décale 2 tiges : 200 cm ; "
                "1 km : 1000 m")
    if S == 27:
        perles_a = ("Perles : pose 1000 (1 kg ou 1 L) ; ÷2 donne 500 — la "
                    "moitié se CALCULE.")
        desc_a = "Masses et contenances · Mass and capacity"
        perles_b = ("Perles : 500+500 : tige des milliers pleine — "
                    "échange ; lire 1000 g = 1 kg.")
        desc_b = "Échanges de milliers · Thousands exchanges"
        oral = "Oral : 1 kg : pose 1000 ; la moitié : ÷2 = 500 g"
    if S == 28:
        perles_a = ("Perles : rendu = billet − prix : pose 500, amis de "
                    "10 : −300 puis −50.")
        desc_a = "Monnaie FCFA : total et rendu · Money: totals and change"
        perles_b = ("Perles : 250+100 : tiges directes ; vérifier 350 sur "
                    "le boulier avant le rendu.")
        desc_b = "Achats posés au boulier · Purchases on the abacus"
        oral = "Oral : rendu : pose 500, −300, −50 : 150 F"
    if S == 29:
        perles_a = ("Perles : récap conversions par décalage de tiges ; "
                    "rendu = billet − prix.")
        desc_a = "Récap mesures et monnaie · Measures and money recap"
        perles_b = ("Perles : chaque item d\'évaluation se montre au "
                    "boulier avant d\'écrire.")
        desc_b = "Évaluation · Assessment"
        oral = ("Oral : 2 m : 200 cm ; 1 kg : 1000 g ; 500−350 : "
                "150 ; vise 8/8")
    if S == 30:
        perles_a = ("Perles : 30 min + 30 min = 60 — l'échange des "
                    "60 donne 1 h, comme 10 dizaines.")
        desc_a = ("L'heure pleine et la demi-heure · Whole and half "
                  "hours")
        perles_b = ("Perles : 45 + 15 : pose 45, l'ami de 10 donne "
                    "60 = 1 h.")
        desc_b = "Ajouter des minutes · Adding minutes"
        oral = "Oral : 1 h : 60 min ; 9 h 30 : la demi-heure"
    if S == 31:
        perles_a = ("Perles : durée = fin − départ : poser les deux "
                    "heures, soustraire.")
        desc_a = "Durées et horaires · Durations and schedules"
        perles_b = ("Perles : 1 jour = 24 h ; ajouter des jours = "
                    "ajouter des 24.")
        desc_b = "Jours et semaines · Days and weeks"
        oral = "Oral : 1 jour : 24 h ; 2 jours : 48 h"
    if S == 32:
        perles_a = ("Perles : récap — 60 min = 1 h, 24 h = 1 jour ; "
                    "rendu = billet − prix.")
        desc_a = "Récap temps · Time recap"
        perles_b = ("Perles : chaque item d\'évaluation se montre "
                    "au boulier.")
        desc_b = "Évaluation · Assessment"
        oral = "Oral : un item = une famille de 60 ; vise 8/8"
    if S == 33:
        perles_a = ("Perles : une perle par côté — pose 4 pour le "
                    "carré, 3 pour le triangle.")
        desc_a = ("Figures planes et symétrie · Flat shapes and "
                  "symmetry")
        perles_b = ("Perles : plier le losange — l'axe se vérifie "
                    "sur papier.")
        desc_b = "Axes de symétrie · Symmetry lines"
        oral = ("Oral : carré : 4 côtés ; triangle : 3 ; cercle : "
                "0 sommet")
    if S == 34:
        perles_a = ("Perles : toucher chaque face du cube — 6 "
                    "faces, 12 arêtes, 8 sommets.")
        desc_a = ("Solides : faces, arêtes, sommets · Solids: "
                  "faces, edges, vertices")
        perles_b = ("Perles : compter les solides de la classe au "
                    "boulier, puis tableau.")
        desc_b = "Tableau à double entrée · Two-way table"
        oral = "Oral : cube : 6 faces, 12 arêtes, 8 sommets"
    if S == 35:
        perles_a = ("Perles : chaque famille revient — tables, "
                    "conversions, monnaie, temps.")
        desc_a = "Récap de l'année · Year recap"
        perles_b = ("Perles : chaque item du bilan se montre au "
                    "boulier avant d'écrire.")
        desc_b = "Bilan final noté · Final scored assessment"
        oral = "Oral : chaque réponse au boulier ; vise 8/8"
    common = [
        ("C", "Je calcule de tête — Mental maths", "6 min", 6,
         "Questions orales rapides, réponse avant 3 · Fast oral questions",
         "Perles : 2 s pour voir la position, on cache, on dit le résultat ; "
         "puis yeux fermés (anzan)."),
        ("D", "J'écoute — Listen", "9 min", 9,
         "Dictée au boulier, texte ci-contre · Abacus dictation, script "
         "opposite",
         "Perles : item lu 2 fois — montre au boulier, écris, refais dans "
         "la tête."),
        ("E", "Je résous — Solve", "7 min", 7,
         "Problèmes variés, aides boulier · Word problems, bead hints",
         "Perles : comprendre, montrer au boulier, calculer, vérifier la "
         "question."),
        ("F", "Je fais le point — Self-check", "3 min", 3,
         ("Évaluation notée /8 · Scored assessment"
          if SEANCES[S].get("f") is None
          else "Auto-évaluation et défi · Ticks and challenge"),
         ("Perles : 1 point par item ; chaque réponse se montre au boulier."
          if SEANCES[S].get("f") is None
          else "Perles : cocher si réussite réelle ; le défi se montre au "
          "boulier.")),
    ]
    return [("A", "Je découvre — Discover", "8 min", 8, desc_a, perles_a),
            ("B", "Je m'entraîne — Practise", "12 min", 12, desc_b,
             perles_b)] + common

def erreurs(S):
    if S == 1:
        return [
            ("L'élève lit 43 au lieu de 47 : il ignore la perle du ciel.",
             "Pupil reads 43 instead of 47: the 5-bead is ignored.",
             "Rappel gestuel : la perle du haut vaut 5 et doit toucher la "
             "poutre."),
            ("L'élève lit les unités avant les dizaines.",
             "The pupil reads ones before tens.",
             "Bandage au poignet droit : « on commence toujours par la "
             "tige de gauche »."),
            ("47 écrit 407 : les dizaines et les unités sont séparées.",
             "47 written as 407: tens and ones are split.",
             "Montrer la tige vide : « une tige vide ne s'écrit pas à "
             "cette place »."),
            ("Image mentale floue : l'élève lâche le boulier trop tôt.",
             "Blurry mental image: the pupil drops the abacus too soon.",
             "Alterner boulier réel, puis yeux fermés, puis doigts dans l'air, "
             "même nombre."),
        ]
    if S == 2:
        return [
            ("L'élève compte 8+2 perle par perle au lieu d'utiliser l'ami.",
             "The pupil counts bead by bead instead of using the friend.",
             "Cacher la tige : « 8, il manque quoi pour 10 ? » réponse "
             "instantanée."),
            ("Quand la tige déborde, l'élève force des perles de terre.",
             "When the rod overflows, the pupil forces earth beads.",
             "Verbaliser −8 +10 : « je prends l'ami en retour, je donne une "
             "dizaine au voisin »."),
            ("Amis de 5 confondus avec amis de 10 (4+1 ≠ 10).",
             "5-friends confused with 10-friends (4+1 ≠ 10).",
             "Deux cartes couleur : rose = 5, vert = 10 ; tri rapide."),
            ("Image mentale floue : l'élève lâche le boulier mental trop tôt.",
             "Blurry mental image: the pupil drops the mental abacus too "
             "soon.",
             "Alterner boulier réel, puis yeux fermés, puis doigts dans l'air, même "
             "somme."),
        ]
    if S == 3:
        return [
            ("3 × 4 lu comme 3 + 4.",
             "3 × 4 read as 3 + 4.",
             "Revenir aux groupes dessinés (bloc A) : compter les groupes "
             "d'abord."),
            ("L'élève compte les points un à un sans voir les groupes.",
             "The pupil counts dots one by one, missing the groups.",
             "Entourer chaque groupe au doigt avant de compter."),
            ("Les deux facteurs sont intervertis sans compréhension.",
             "The two factors swapped without understanding.",
             "Les deux lectures sont correctes : 3 groupes de 4 = 4 groupes "
             "de 3 au boulier."),
            ("Image mentale floue : l'élève lâche le boulier trop tôt.",
             "Blurry mental image: the pupil drops the abacus too soon.",
             "Alterner boulier réel, puis yeux fermés, puis doigts dans l'air, même "
             "produit."),
        ]
    if S == 4:
        return [
            ("L'élève additionne les nombres de l'histoire sans chercher "
             "les groupes.",
             "The pupil adds the story numbers without finding groups.",
             "Questions : « combien de groupes ? combien dans chaque ? » "
             "avant tout calcul."),
            ("Le facteur « nombre de groupes » est mis à la mauvaise place.",
             "The group-count factor placed in the wrong slot.",
             "Au boulier les deux placements donnent le même total ; "
             "verbaliser les deux lectures."),
            ("Étape 2 oubliée dans les problèmes « puis… ».",
             "Step 2 forgotten in « then… » problems.",
             "Souligner « puis » au crayon ; deux gestes = deux étapes."),
            ("Image mentale floue : l'élève lâche le boulier trop tôt.",
             "Blurry mental image: the pupil drops the abacus too soon.",
             "Alterner boulier réel, puis yeux fermés, puis doigts dans l'air, même "
             "problème."),
        ]
    if S == 5:
        return [
            ("Case en début de ligne : l'élève écrit le total au lieu du "
             "facteur.",
             "Leading box: the pupil writes the total instead of the factor.",
             "Lire la ligne à voix haute : « quoi fois 2 fait 8 ? »"),
            ("Confusion addition/multiplication sur les items mixtes.",
             "Addition/multiplication confusion on mixed items.",
             "Chercher le signe AVANT de calculer ; geste du signe."),
            ("Tables 2–4 non automatisées : comptage doigt par doigt.",
             "Tables 2–4 not automatic: finger counting.",
             "Retour aux groupes égaux du bloc A, puis récitation rapide."),
            ("Image mentale floue : l'élève lâche le boulier trop tôt.",
             "Blurry mental image: the pupil drops the abacus too soon.",
             "Alterner boulier réel, puis yeux fermés, puis doigts dans l'air, même "
             "calcul."),
        ]
    if S == 14:
        return [
            ("L'élève multiplie 12 par 3 chiffre par chiffre sans "
             "décomposer.",
             "The pupil multiplies 12 by 3 digit-wise without splitting.",
             "Revenir au bloc A : 10 × 3 puis 2 × 3, chaque produit à sa "
             "place."),
            ("Le produit des unités (2 × 3 = 6) est écrit côté dizaines.",
             "The ones product (2 × 3 = 6) written in the tens column.",
             "Case par case : une colonne = une place ; vérifier au boulier "
             "(30 puis 6)."),
            ("L'élève pose 30 ET 6 puis additionne mal (30+6 = 9).",
             "The pupil sets 30 AND 6 but adds wrongly (30+6 = 9).",
             "Au boulier : poser 30, PUIS ajouter 6 ; lire le résultat "
             "final seulement."),
            ("Vérification sautée : le boulier n'est pas utilisé.",
             "Check skipped: the abacus is not used.",
             "Protocole : chaque posée se vérifie au boulier avant de "
             "passer."),
        ]
    if S == 15:
        return [
            ("La retenue 8+1 est notée au-dessus et oubliée.",
             "The carry 8+1 is written above and forgotten.",
             "Méthode UCMAS : pas de retenue écrite — ajouter +1 dizaine "
             "directement à sa place."),
            ("20 × 5 = 10 : l'élève oublie la case des centaines.",
             "20 × 5 = 10: the pupil forgets the hundreds box.",
             "Au boulier : 2 dizaines × 5 = 10 dizaines = 1 centaine, donc "
             "trois cases."),
            ("23 × 4 : l'élève pose 80 puis 12 et lit « 8012 ».",
             "23 × 4: the pupil sets 80 then 12 and reads « 8012 ».",
             "Ajouter 12 à sa place : 2 unités puis +1 dizaine — lire "
             "92."),
            ("Vérification sautée sur les zéros : 20 × ? = 100.",
             "Check skipped on zeros: 20 × ? = 100.",
             "Montrer 100 au boulier avant d'écrire."),
        ]
    if S == 17:
        return [
            ("L'élève lit 20043 au lieu de 2043 : la tige vide devient un "
             "zéro fantôme.",
             "The pupil reads 20043 instead of 2043: an empty rod becomes "
             "a phantom zero.",
             "Montrer la tige vide : « 0 à cette place seulement » — "
             "compter les tiges : 4."),
            ("L'élève lit les unités avant les milliers.",
             "The pupil reads ones before thousands.",
             "Protocole : pointe la 1re tige, dis « milliers », avance "
             "vers la droite."),
            ("7 008 écrit 78 : les zéros du milieu sont supprimés.",
             "7008 written as 78: middle zeros dropped.",
             "4 places toujours : écrire les 4 chiffres, même 0."),
            ("Image mentale floue sur 4 tiges : trop d'informations.",
             "Blurry mental image on 4 rods: too much information.",
             "Commencer par les milliers seuls, puis ajouter les tiges "
             "une à une."),
        ]
    if S == 18:
        return [
            ("Dans 2605, l'élève dit que le 6 vaut 6.",
             "In 2605, the pupil says the 6 is worth 6.",
             "Demander « 6 QUOI ? » — 6 centaines, donc 600 ; geste vers la "
             "2e tige."),
            ("L'échange 10 centaines = 1 millier est compté perle par "
             "perle.",
             "The trade 10 hundreds = 1 thousand is counted bead by bead.",
             "Verbaliser −10 +1 : « je donne 10 centaines, je prends 1 "
             "millier »."),
            ("Décomposition : 4231 = 4000 + 200 + 31.",
             "Decomposition: 4231 = 4000 + 200 + 31.",
             "Une place = une part : m-c-d-u ; vérifier au boulier."),
            ("Le zéro est ignoré dans la décomposition de 2605.",
             "The zero is ignored when decomposing 2605.",
             "Dire « 0 dizaine » à voix haute avant d'écrire."),
        ]
    if S == 20:
        return [
            ("Le quotient est posé à droite du dividende.",
             "The quotient is set to the right of the dividend.",
             "Warizan : le quotient naît À GAUCHE du dividende."),
            ("L'élève écrit le quotient avant de poser le dividende.",
             "The quotient is written before the dividend is set.",
             "Rituel : poser le dividende d'abord, puis table de ×."),
            ("1er chiffre < diviseur : l'élève saute quand même une "
             "tige.",
             "1st digit < divisor: the pupil still skips a rod.",
             "On ne saute que si le 1er chiffre ≥ diviseur ; 12 ÷ 3 : "
             "1 < 3 : tige juste à gauche."),
            ("Reste ignoré : 13 ÷ 3 annoncé « pile ».",
             "Remainder ignored: 13 ÷ 3 announced as exact.",
             "Montrer 13 perles : la soustraction laisse 1, le reste ; "
             "CE2 s'arrête aux parts exactes."),
        ]
    if S == 21:
        return [
            ("84 ÷ 4 : l'élève écrit 24 au lieu de 21 (chiffres en "
             "désordre).",
             "84 ÷ 4: the pupil writes 24 instead of 21 (digits "
             "swapped).",
             "Toujours de gauche à droite : 8 ÷ 4 = 2, puis 4 ÷ 4 = 1, soit "
             "21."),
            ("8 ≥ 4 : le 2 est posé juste à gauche, sans sauter la "
             "tige.",
             "8 ≥ 4: the 2 is set one rod left only, no rod skipped.",
             "1er chiffre ≥ diviseur : SAUTER une tige pour poser le "
             "chiffre du quotient."),
            ("45 ÷ 5 = 8 : erreur de voisin dans la table de 5.",
             "45 ÷ 5 = 8: neighbour error in the 5-times table.",
             "Retrouver 5 × 9 = 45 au boulier, puis lire le quotient."),
            ("Temps de l'évaluation mal géré : items laissés vides.",
             "Assessment time mismanaged: items left blank.",
             "1 min par ligne de 4 items ; revenir sur les vides."),
        ]
    if S == 22:
        return [
            ("Parts inégales : l'élève « partage » un cercle en 2 parts "
             "différentes et annonce 1/2.",
             "Unequal parts: the pupil splits a circle into 2 unequal "
             "parts and calls it 1/2.",
             "Rituel : plier et superposer — des parts parfaitement "
             "égales d'abord."),
            ("Le haut et le bas sont inversés (2/1).",
             "Numerator and denominator swapped.",
             "En haut : les parts PRISES ; en bas : les parts du tout."),
            ("1/4 dessiné comme 4 parts dont 1 quelconque non colorée.",
             "1/4 drawn as 4 parts with one random part uncoloured.",
             "Colorier UNE part sur quatre égales ; recompter à voix "
             "haute."),
            ("L'élève veut poser la fraction au boulier.",
             "The pupil tries to set the fraction on the abacus.",
             "Les parts du boulier ne sont pas égales : fractions au "
             "crayon ; le boulier fait ×2 (moitié)."),
        ]
    if S == 23:
        return [
            ("1/2 m = 25 cm : moitié confondue avec le quart.",
             "1/2 m = 25 cm: half confused with quarter.",
             "Poser 100, ÷2 : 50, ÷4 : 25 au boulier ; relier chaque "
             "point à la règle."),
            ("2/4 « différent » de 1/2 pour l'élève.",
             "2/4 seen as different from 1/2.",
             "Superposer les bandes colorées : mêmes longueurs, donc "
             "fractions égales."),
            ("La règle est lue « 100 cm » à chaque graduation.",
             "The ruler is read as 100 cm at every mark.",
             "Montrer 0, 50, 100 d'abord ; chaque petite graduation = "
             "10 cm."),
            ("3/4 m calculé 3 × 100 = 300 cm.",
             "3/4 m computed as 3 × 100 = 300 cm.",
             "Le tout = 100 cm ; 100 ÷ 4 = 25 ; 3 × 25 = 75."),
        ]
    if S == 24:
        return [
            ("L'élève additionne aussi les dénominateurs "
             "(3/8+2/8 = 5/16).",
             "The pupil adds denominators too (3/8+2/8 = 5/16).",
             "Barres superposées : le nombre de parts ne change pas — "
             "seuls les hauts s'ajoutent."),
            ("L'élève veut montrer 3/8 au boulier.",
             "The pupil tries to show 3/8 on the abacus.",
             "Pas de fractions au boulier : dessiner des barres ; le "
             "boulier garde le calcul de tête ENTIER."),
            ("La dictée de fractions est cherchée au boulier.",
             "The fraction dictation is attempted on the abacus.",
             "Dictée ÉCRITE : écouter, écrire a/b, relire à voix haute."),
            ("7/8 − 3/8 : erreur de comptage des barres restantes.",
             "7/8 − 3/8: miscount of remaining bars.",
             "Barrer 3 parts puis recompter ; 7 − 3 = 4, soit 4/8."),
        ]
    if S == 25:
        return [
            ("L'élève répond 2 à « 2/4 = ? » (lit le haut seulement).",
             "The pupil answers 2 to « 2/4 = ? » (reads the top only).",
             "La réponse d'une équivalence est une FRACTION : "
             "2/4 = 1/2."),
            ("1/2 de 24 : 13 (comptage sur les doigts).",
             "1/2 of 24 : 13 (finger counting).",
             "24 ÷ 2 au boulier : 12 ; les quarts : ÷4."),
            ("Addition posée sans vérifier le dénominateur.",
             "Addition without checking the denominator.",
             "Avant d'additionner : même dénominateur ? Sinon — CE2 "
             "s'arrête."),
            ("Temps : items d'évaluation laissés vides.",
             "Assessment items left blank.",
             "1 min par ligne ; montrer chaque ENTIER au boulier avant "
             "d'écrire."),
        ]
    if S == 26:
        return [
            ("1 m = 1000 cm : l'élève empile les zéros au hasard.",
             "1 m = 1000 cm: zeros piled at random.",
             "Une famille à la fois : m vers cm = ×100 ; "
             "décaler 2 tiges."),
            ("30 mm = 300 cm : le sens de la conversion est inversé.",
             "30 mm = 300 cm: conversion reversed.",
             "mm vers cm = ÷10 : vers l'unité plus GRANDE, on "
             "enlève un zéro."),
            ("Périmètre : l'élève additionne 2 côtés seulement.",
             "Perimeter: the pupil adds only 2 sides.",
             "Le doigt fait le TOUR : 4 côtés, 4 additions au "
             "boulier."),
            ("5 km = 50 m : ×10 au lieu de ×1000.",
             "5 km = 50 m: ×10 instead of ×1000.",
             "km vers m : 3 sauts de tiges (×1000) ; 5 devient "
             "5000."),
        ]
    if S == 27:
        return [
            ("1 kg = 100 g : un zéro manquant.",
             "1 kg = 100 g: a zero is missing.",
             "Pose 1, décale 3 tiges : 1000 ; recompter les sauts."),
            ("L'élève veut montrer 1/2 kg « 1 et 2 » au boulier.",
             "The pupil tries to show 1/2 kg as digits.",
             "La moitié se calcule : 1000 ÷2 = 500 ; la fraction au "
             "crayon."),
            ("2 L = 20 mL : confusion L/mL.",
             "2 L = 20 mL: L/mL confusion.",
             "L est GRAND, mL est petit : L vers mL = ×1000 "
             "(3 tiges)."),
            ("500 g + 500 g annoncé « 100 » : échange oublié.",
             "500 g + 500 g read as 100: exchange missed.",
             "Tige des milliers pleine : échanger ; 1000 g = 1 kg."),
        ]
    if S == 28:
        return [
            ("Rendu = prix − billet : soustraction à l'envers.",
             "Change = price − note: subtraction reversed.",
             "Toujours BILLET d'abord : pose 500, puis −prix."),
            ("500−350 : l'élève force 5−3 sur la tige des centaines.",
             "500−350: forcing 5−3 on the hundreds rod.",
             "Amis de 10 : −300 puis −50 ; le rendu complète jusqu'au "
             "billet."),
            ("Le total des achats est sauté avant le rendu.",
             "The total is skipped before giving change.",
             "Étape 1 : total au boulier ; étape 2 : rendu — deux "
             "poses."),
            ("Réponse sans unité : « 150 » au lieu de « 150 F ».",
             "Answer without unit: 150 instead of 150 F.",
             "L'unité se dit et s'écrit : F — comme cm et g."),
        ]
    if S == 29:
        return [
            ("Conversions mélangées : ×10 partout sous pression.",
             "Conversions mixed under pressure: ×10 everywhere.",
             "Un item = une famille : cm vers m = ÷100, m vers "
             "km = ÷1000."),
            ("L'évaluation se fait de tête sans le boulier.",
             "Assessment done mentally without the abacus.",
             "Protocole : montrer chaque entier au boulier, écrire, "
             "puis anzan."),
            ("Items laissés vides par manque de temps.",
             "Items left blank for lack of time.",
             "1 min par ligne de 4 ; le boulier accélère : ne pas "
             "sauter."),
            ("Rendu 500−350 F répondu 250 (billet−prix inversé).",
             "Change 500−350 answered 250 (reversed).",
             "La PETITE dit les heures ; la GRANDE parcourt les "
             "minutes."),
        ]
    if S == 33:
        return [
            ("Le losange appelé « carré penché » sans vérifier.",
             "The diamond called a tilted square without checking.",
             "4 côtés ÉGAUX sans angles droits : losange ; "
             "mesurer pour prouver."),
            ("Le cercle annoncé « 1 côté rond ».",
             "The circle said to have 1 round side.",
             "0 côté, 0 sommet : le cercle est une courbe "
             "fermée."),
            ("L'axe de symétrie tracé n'importe où.",
             "The symmetry line drawn anywhere.",
             "Plier la figure : l'axe fait coïncider les 2 "
             "parts exactement."),
            ("Un sommet oublié en comptant.",
             "One vertex missed when counting.",
             "Poser une perle par sommet au boulier, "
             "recompter."),
        ]
    if S == 34:
        return [
            ("Arêtes confondues avec les faces (12 noté 6).",
             "Edges confused with faces (12 noted 6).",
             "Arête = la ligne ; face = la surface ; toucher "
             "chacun sur le cube."),
            ("Le cylindre annoncé « 0 arête ».",
             "The cylinder said to have 0 edges.",
             "2 arêtes rondes où les faces se rejoignent ; "
             "tourner le cylindre."),
            ("La sphère « 1 face plate ».",
             "The sphere's face said flat.",
             "1 face COURBE : rouler la sphère sur la table."),
            ("Tableau : valeur mise dans la mauvaise colonne.",
             "Table value in the wrong column.",
             "Un doigt sur la ligne, un sur la colonne : "
             "l'intersection."),
        ]
    if S == 35:
        return [
            ("Panique du bilan : l'élève oublie le boulier.",
             "Assessment panic: the pupil skips the abacus.",
             "Protocole : montrer, écrire, anzan — comme à "
             "l'entraînement."),
            ("Conversions croisées sous pression.",
             "Conversions crossed under pressure.",
             "Un item = une famille : lire l'unité AVANT de "
             "calculer."),
            ("Items laissés vides par manque de temps.",
             "Items left blank for lack of time.",
             "1 min par ligne de 4 ; revenir sur les vides."),
            ("Rendu écrit sans l'unité F.",
             "Change written without the F unit.",
             "L'unité se dit et s'écrit — F, cm, min, g."),
        ]
    if S == 30:
        return [
            ("La grande aiguille lue comme les heures.",
             "The long hand read as the hours.",
             "La PETITE dit les heures ; la GRANDE parcourt les "
             "minutes."),
            ("9 h 30 écrit « 9 h 3 » : les minutes à un chiffre.",
             "9:30 written as 9 h 3: minutes with one digit.",
             "La grande aiguille sur le 6 = 30 min ; toujours "
             "2 chiffres."),
            ("1/2 h répondu 50 min (lit le 5 du cadran).",
             "1/2 h answered 50 min (reads the 5).",
             "Une heure coupée en 2 : 60 ÷ 2 = 30 min."),
            ("L'élève cherche l'heure au boulier.",
             "The pupil looks for the hour on the abacus.",
             "Le boulier garde les MINUTES : 30 + 30 = 60 = 1 h."),
        ]
    if S == 31:
        return [
            ("La durée répondu « l'heure de fin » seulement.",
             "The duration answered as the end time only.",
             "Fin − départ : poser les DEUX heures au boulier."),
            ("De 7 h 40 à 8 h 10 : l'élève écrit 1 h 30.",
             "From 7:40 to 8:10: the pupil writes 1 h 30.",
             "Saut de l'heure : 20 min jusqu'à 8 h, puis "
             "10 min."),
            ("1 jour = 12 h (confusion avec la demi-journée).",
             "1 day = 12 h (half-day confusion).",
             "Pose 24 : la tige des dizaines pleine = 24 h."),
            ("1 semaine = 5 jours (jours d'école).",
             "1 week = 5 days (school days).",
             "1 semaine COMPLÈTE = 7 jours ; l'école = 5 "
             "jours."),
        ]
    if S == 32:
        return [
            ("Conversions mélangées : 24 min répondu 1 h.",
             "Conversions mixed: 24 min answered 1 h.",
             "Un item = une famille : min vers h = ÷60 ; h vers "
             "min = ×60."),
            ("L'évaluation se fait de tête sans le boulier.",
             "Assessment done mentally without the abacus.",
             "Montrer chaque entier au boulier, écrire, puis "
             "anzan."),
            ("Items laissés vides par manque de temps.",
             "Items left blank for lack of time.",
             "1 min par ligne de 4 ; le boulier accélère."),
            ("1 jour = 24 min sous pression.",
             "1 day = 24 min under pressure.",
             "Réciter avant : 1 j = 24 h ; 1 sem. = 7 j ; "
             "1 h = 60 min."),
        ]
    if S == 26:
        return [
            ("Éval : l'élève confond valeur et chiffre (le 5 vaut « 5 »).",
             "Assessment: the pupil confuses value and digit (the 5 is "
             "worth « 5 »).",
             "Rituel : le chiffre × la place ; montrer la tige au "
             "boulier."),
            ("25 centaines écrit 25 au lieu de 2500.",
             "25 hundreds written as 25 instead of 2500.",
             "Montrer 25 tiges pleines ? Impossible : échanger 10 par "
             "10."),
            ("Les zéros de 7077 sont supprimés ou doublés.",
             "The zeros of 7077 are dropped or doubled.",
             "4 cases au brouillon : une par place, zéro inclus."),
            ("Temps de l'évaluation mal géré : items laissés vides.",
             "Assessment time mismanaged: items left blank.",
             "1 min par ligne de 4 items ; revenir sur les vides."),
        ]
    return [  # 16
        ("L'élève récite au lieu de décomposer : 31 × 3 = 93 raté.",
         "The pupil recites instead of splitting: 31 × 3 = 93 missed.",
         "Protocole : dizaines d'abord, unités ensuite, chaque produit à "
         "sa place."),
        ("Produit partiel posé dans la mauvaise colonne.",
         "Partial product placed in the wrong column.",
         "Nommer la place à voix haute : « 90 dizaines, 3 unités »."),
        ("Temps de l'évaluation mal géré : items laissés vides.",
         "Assessment time mismanaged: items left blank.",
         "1 min par ligne de 4 items ; revenir sur les vides."),
        ("Vérification au boulier sautée par excès de confiance.",
         "Abacus check skipped out of overconfidence.",
         "Chaque réponse se montre au boulier — sans exception."),
    ]

# ------------------------------------------------------------------ geste
GESTE = {
    1: dict(vals=[(23, "23 : 2 dizaines, 3 unités"),
                  (47, "47 : 4 dizaines, 7 unités"),
                  (81, "81 : 8 dizaines, 1 unité")], chips=None,
            l1="Perle du ciel = 5, perles de la terre = 1. On lit les "
               "dizaines d'abord, puis les unités.",
            l2="Heaven bead = 5, earth beads = 1. Read tens first, then "
               "ones.",
            l3="Pouce : terre vers le haut · Index : terre vers le bas et "
               "perle du ciel."),
    2: dict(vals=[(8, "8 : perles à moitié"), (10, "10 : amis, 1 dizaine"),
                  (18, "18 : 10 + 8")],
            chips=["+2 (ami)", "+8"],
            l1="Quand la tige est pleine, les amis échangent : 10 unités "
               "= 1 dizaine (−8 +10 pour +2).",
            l2="When the rod is full, friends trade: 10 ones = 1 ten "
               "(−8 +10 for +2).",
            l3="Geste : prendre l'ami en retour, donner une dizaine au "
               "voisin de gauche."),
    3: dict(vals=[(4, "4 : un groupe"), (8, "8 : deux groupes"),
                  (12, "12 : trois groupes")],
            chips=["+4", "+4"],
            l1="3 × 4 : on ajoute 4 à chaque groupe — l'addition répétée "
               "devient multiplication.",
            l2="3 × 4: add 4 per group — repeated addition becomes "
               "multiplication.",
            l3="Geste : compter les groupes d'abord, les perles ensuite."),
    4: dict(vals=[(6, "6 : un carton"), (12, "12 : deux cartons")],
            chips=["+6"],
            l1="L'histoire donne les groupes : 2 cartons de 6, soit 6 + 6 = "
               "12 au boulier.",
            l2="The story gives the groups: 2 cartons of 6, so 6 + 6 = 12 "
               "on the abacus.",
            l3="Geste : qui ? combien de groupes ? combien dans chaque ? "
               "puis multiplier."),
    5: dict(vals=[(5, "5 : un groupe"), (10, "10 : deux groupes"),
                  (15, "15 : trois groupes")],
            chips=["+5", "+5"],
            l1="5 × 3 : compter les groupes d'abord, puis les perles ; "
               "cases en tête de ligne = chercher le facteur.",
            l2="5 × 3: count groups first, then beads; a leading box means "
               "find the factor.",
            l3="Geste : montrer chaque groupe au boulier avant d'écrire."),
    14: dict(vals=[(30, "30 : 10 × 3 — d'abord"),
                   (36, "36 : + 2 × 3 — ensuite")],
             chips=["+6"],
             l1="12 × 3 : poser les dizaines (10 × 3 = 30), ajouter les "
                "unités (2 × 3 = 6) — chaque produit à sa place.",
             l2="12 × 3: set the tens (10 × 3 = 30), add the ones "
                "(2 × 3 = 6) — each product in its place.",
             l3="Geste : poser 30, PUIS ajouter 6 ; lire le produit final."),
    15: dict(vals=[(80, "80 : 20 × 4 — d'abord"),
                   (92, "92 : + 3 × 4 — ensuite")],
             chips=["+12"],
             l1="23 × 4 : poser 80, ajouter 12 : 2 unités puis +1 dizaine "
                "(8+1 : direct, pas de retenue écrite).",
             l2="23 × 4: set 80, add 12: 2 ones then +1 ten (8+1: direct, "
                "no written carry).",
             l3="20 × 5 = 100 : 10 dizaines = 1 centaine : trois cases."),
    17: dict(vals=[(2000, "2000 : 2 milliers"),
                   (2043, "2043 : + 0 centaine, 4 diz., 3 unités")],
             chips=["+43"],
             l1="Les 4 tiges : milliers, centaines, dizaines, unités. La "
                "tige vide = 0.",
             l2="The 4 rods: thousands, hundreds, tens, ones. An empty rod "
                "means 0.",
             l3="Geste : pointer la 1re tige, dire « milliers », avancer."),
    18: dict(vals=[(2000, "2000 : le millier"),
                   (2605, "2605 : 0 dizaine cachée")],
             chips=["+605"],
             l1="Chaque place a une valeur : le chiffre × la place. "
                "10 centaines s'échangent contre 1 millier.",
             l2="Every place has a value: digit × place. 10 hundreds trade "
                "for 1 thousand.",
             l3="Geste : −10 +1 — donner 10 centaines, prendre 1 millier."),
    20: dict(vals=[(12, "12 : le dividende, posé à droite"),
                   (4, "4 : le quotient, posé à gauche")],
             chips=["÷ 3"],
             l1="Pose 12 à droite ; table de 3 : 4 ; pose 4 à gauche "
                "(tige voisine), soustrais 12.",
             l2="Set 12 right; the 3-times table gives 4; set 4 to the "
                "left (next rod), subtract 12.",
             l3="Warizan UCMAS : le boulier CALCULE la division — "
                "dividende posé, quotient construit à gauche."),
    21: dict(vals=[(84, "84 : le dividende"),
                   (21, "21 : le quotient (2, puis 1)")],
             chips=["÷ 4"],
             l1="84 ÷ 4 : 8 ≥ 4 : 2 en SAUTANT une tige ; puis 4 ≥ 4 : "
                "1 ; on lit 21.",
             l2="84 ÷ 4: 8 ≥ 4 : 2 SKIPPING one rod; then 4 ≥ 4 : 1; "
                "read 21.",
             l3="La table de × donne chaque chiffre du quotient ; on "
                "soustrait le produit."),
    22: dict(vals=[(8, "8 : le tout (pose)"), (4, "4 : la moitié (×2)")],
             chips=["×2"],
             l1="Les fractions se DESSINENT : les parts du boulier ne "
                "sont pas égales. Le boulier fait l'entier lié : 1/2 "
                "de 8 : pose 8, ×2 donne 4.",
             l2="Fractions are DRAWN: abacus parts are not equal. The "
                "abacus does the linked integer: 1/2 of 8: set 8, "
                "×2 gives 4.",
             l3="En haut les parts prises, en bas les parts égales du "
                "tout."),
    23: dict(vals=[(100, "100 : 1 m complet"), (50, "50 : 1/2 m (÷2)")],
             chips=["÷ 2"],
             l1="Pose 100 (1 m) ; ÷2 : 50 cm = 1/2 m ; ÷4 : 25 cm = "
                "1/4 m ; les équivalences se prouvent sur bandes.",
             l2="Set 100 (1 m); ÷2 : 50 cm = 1/2 m; ÷4 : 25 cm = "
                "1/4 m; equivalents are proved on paper strips.",
             l3="1/2 = 2/4 : mêmes longueurs colorées."),
    24: dict(vals=[(12, "12 : calcul de tête entier"),
                   (4, "4 : après −10 +2 (ami)")],
             chips=["−8"],
             l1="FRACTIONS AU CRAYON (barres) — jamais au boulier ; ici "
                "le boulier garde les entiers : 12 − 8 : −10 +2.",
             l2="FRACTIONS ON PAPER (bars) — never on the abacus; here "
                "the abacus keeps integers: 12 − 8 : −10 +2.",
             l3="Même dénominateur : seuls les numérateurs changent."),
    25: dict(vals=[(56, "56 : 7 × 8"), (42, "42 : 6 × 7")],
             chips=["×7"],
             l1="Évaluation : chaque ENTIER se montre au boulier ; les "
                "fractions restent sur le papier (parts égales).",
             l2="Assessment: every INTEGER is shown on the abacus; "
                "fractions stay on paper (equal parts).",
             l3="Vise 8/8 — 1 min par ligne de 4 items."),
    26: dict(vals=[(2, "pose 2"), (200, "2 m = 200 cm"),
                   (5000, "5 km = 5000 m")],
             chips=["×100", "×1000"],
             l1="Convertir = décaler des tiges : ×10 = 1 tige, ×100 = "
                "2 tiges, ×1000 = 3 tiges vers la gauche.",
             l2="Converting = shifting rods: ×10 = 1 rod, ×100 = 2 "
                "rods, ×1000 = 3 rods left.",
             l3="Geste : une tige par zéro — compter les sauts à voix "
                "haute."),
    27: dict(vals=[(1000, "1 kg : pose 1000"), (500, "1/2 kg : 500 g"),
                   (1000, "1 L : 1000 mL")],
             chips=["÷2", "×2"],
             l1="Pose 1000 pour 1 kg ou 1 L ; ÷2 donne la moitié : "
                "500 g ou 500 mL.",
             l2="Set 1000 for 1 kg or 1 L; ÷2 gives the half: 500 g "
                "or 500 mL.",
             l3="Geste : la tige des milliers pleine = 1000 ; "
                "l'échange se voit."),
    28: dict(vals=[(500, "billet : 500"), (350, "prix : 350"),
                   (150, "rendu : 150")],
             chips=["−300", "−50"],
             l1="Rendu = billet − prix : pose 500, amis de 10 : "
                "−300 puis −50.",
             l2="Change = note − price: set 500, friends of 10: "
                "take 300, then 50.",
             l3="Geste : le rendu complète jusqu'au billet — 150 F "
                "dans la main."),
    29: dict(vals=[(200, "2 m : 200 cm"), (1000, "1 kg : 1000 g"),
                   (150, "rendu : 150")],
             chips=["×100", "−350"],
             l1="Récap : conversions par décalage de tiges ; rendu = "
                "billet − prix.",
             l2="Recap: conversions by rod shifts; change = note − "
                "price.",
             l3="Geste : chaque item d'évaluation se montre au "
                "boulier."),
    30: dict(vals=[(30, "30 min : demi-heure"),
                   (60, "60 min = 1 h"),
                   (90, "90 min = 1 h 30")],
             chips=["+30", "+30"],
             l1="Les minutes s'ajoutent au boulier : 30 + 30 = "
                "60 — l'échange donne 1 h.",
             l2="Minutes add on the abacus: 30 + 30 = 60 — the "
                "exchange makes 1 h.",
             l3="Geste : 60 minutes = 1 échange, comme 10 "
                "dizaines = 1 centaine."),
    31: dict(vals=[(24, "pose 24 : 1 jour"),
                   (48, "+24 : 2 jours"),
                   (72, "+24 : 3 jours")],
             chips=["+24", "+24"],
             l1="Un jour = 24 h : ajouter des jours = ajouter "
                "des 24 au boulier.",
             l2="One day = 24 h: adding days = adding 24s on "
                "the abacus.",
             l3="Geste : les jours par 24, la semaine par 7 ; "
                "durée = fin − départ."),
    32: dict(vals=[(60, "1 h : pose 60"),
                   (120, "2 h : 120 min"),
                   (180, "3 h : 180 min")],
             chips=["+60", "+60"],
             l1="Récap : les heures par 60 au boulier ; un jour "
                "par 24.",
             l2="Recap: hours by 60s on the abacus; a day by "
                "24.",
             l3="Geste : les jours par 24, la semaine par 7 ; "
                "durée = fin − départ."),
    33: dict(vals=[(4, "carré : 4 côtés"),
                   (3, "triangle : 3 côtés"),
                   (0, "cercle : 0 sommet")],
             chips=None,
             l1="Les figures se comptent au boulier : une perle "
                "par côté, par sommet.",
             l2="Shapes are counted on the abacus: one bead per "
                "side, per vertex.",
             l3="Geste : tracer la figure en l'air en comptant à "
                "voix haute."),
    34: dict(vals=[(6, "cube : 6 faces"),
                   (12, "cube : 12 arêtes"),
                   (8, "cube : 8 sommets")],
             chips=None,
             l1="Le solide se pose au boulier : faces, arêtes, "
                "sommets, un par un.",
             l2="The solid is set on the abacus: faces, edges, "
                "vertices, one by one.",
             l3="Geste : toucher chaque face du cube en "
                "comptant."),
    35: dict(vals=[(42, "6×7 : 42"),
                   (200, "2 m : 200 cm"),
                   (150, "rendu : 150")],
             chips=["×7", "−350"],
             l1="Bilan : chaque famille au boulier — tables, "
                "conversions, monnaie.",
             l2="Final check: every family on the abacus — "
                "tables, conversions, money.",
             l3="Geste : chaque réponse se montre au boulier "
                "avant d'écrire."),
    19: dict(vals=[(2000, "2000 : 2 milliers"),
                   (2500, "2500 : 25 centaines échangées")],
             chips=["+500"],
             l1="Révision : 4 tiges, 4 places, des zéros qui cachent — "
                "25 centaines = 2500.",
             l2="Review: 4 rods, 4 places, hiding zeros — 25 hundreds = "
                "2500.",
             l3="Geste : chaque item d'évaluation se montre au boulier."),
    16: dict(vals=[(40, "40 : 20 × 2 — d'abord"),
                   (48, "48 : + 4 × 2 — ensuite")],
             chips=["+8"],
             l1="24 × 2 : décomposer, chaque produit à sa place — le "
                "protocole de l'évaluation.",
             l2="24 × 2: split, each product in its place — the assessment "
                "routine.",
             l3="Geste : chaque réponse d'évaluation se montre au boulier."),
}

# ------------------------------------------------------------------ cadre
def entete_manuel(c, sp, sous_fr, sous_en):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold",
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
         "Abacus · Manuel de l'enseignant · CE2 — AICB · Oak International "
         "School", "Nunito", 8.2, MUTED, align="c")

def croix(c, x, y, s=3.2 * mm):
    line(c, x, y, x + s, y + s, RED, 1.5)
    line(c, x, y + s, x + s, y, RED, 1.5)

def cle(sp):
    """Corrigé complet : 3 lignes vérifiées."""
    S = sp["S"]
    if S == 1:
        b = " · ".join(str(v) for v in sp["b1"])
        p1 = " ; ".join(f"{lbl}{v}" for lbl, v in sp["p1"]["rows"])
    elif S == 2:
        b = " · ".join(str(a) for _, _, a in sp["b_amis"])
        f0, f1_ = sp["p1"]["beads"]
        p1 = f"{f0}+{f1_}={f0 + f1_}"
    elif S == 3:
        b = " · ".join(str(v) for _, _, v in sp["b_groupes"])
        nb, g1, g2, _c = sp["p1"]["boxes"]
        p1 = f"{nb}×{g1}={nb * g1} ; {nb}×{g2}={nb * g2}"
    elif S == 4:
        b = " · ".join(str(v) for _, _, _, v in sp["b_minis"])
        nb, g1, g2, _c = sp["p1"]["boxes"]
        p1 = f"{nb}×{g1}={nb * g1} ; {nb}×{g2}={nb * g2}"
    elif S == 5:
        b = " · ".join(str(v) for _, _, v in sp["b_mixte"])
        nb, g1, g2, _c = sp["p1"]["boxes"]
        p1 = f"{nb}×{g1}={nb * g1} ; {nb}×{g2}={nb * g2}"
    elif S in (20, 21):
        b = " · ".join(f"{p}÷{a}={b_}" for a, b_, p in sp["b_fam"])
        total, groups = sp["p1"]["share"]
        p1 = f"{total}÷{groups}={total // groups} ; {total}÷{total // groups}={groups}"
    elif S in (33, 34):
        b = " ; ".join(
            f"{it[1]} " + "·".join(str(x) for x in it[2:])
            for it in sp["b"])
        p1 = " ; ".join(f"{lbl} {v}" for lbl, v in sp["p1"]["rows"])
    elif S in (22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 35):
        b = " · ".join(str(_item[-1]) for _item in sp["b"])
        p1 = " ; ".join(f"{lbl} {v}" for lbl, v in sp["p1"]["rows"])
    elif S in (17, 18, 19):
        if S == 17:
            b = " · ".join(str(v) for v in sp["b1"])
        elif S == 18:
            b = " · ".join(str(v) for v, _d in sp["b_dec"])
        else:
            b = " · ".join(str(v) for _l, _t, v in sp["b_mixte"])
        nb, g1, g2, _c = sp["p1"]["boxes"]
        p1 = f"{nb}×{g1}={nb * g1} ; {nb}×{g2}={nb * g2}"
    else:
        b = " · ".join(str(int(a) * int(c)) for a, c in sp["b"])
        nb, g1, g2 = sp["p1"]
        p1 = f"{nb}×{g1}={nb * g1} ; {nb}×{g2}={nb * g2}"
    c_ans = " · ".join(str(v) for v in sp["ans_c"])
    if S == 33:
        _noms = {"carre": "carré", "triangle": "triangle",
                 "rectangle": "rectangle", "cercle": "cercle"}
        d_ans = " · ".join(_noms[v] for _, _, v in dictee_items(sp))
    else:
        d_ans = " · ".join(str(v) for _, _, v in dictee_items(sp))
    e_ans = " · ".join(str(p[4]) for p in sp["problemes"])
    defi = sp["defi"][3] if S not in (14, 15, 16) else sp["defi_ans"]
    hw = " ".join(str(v) for _, v in sp["hw"])
    if S >= 20:
        hpb = " ".join(str(_v) for _t, _f, _e, _u, _v in sp["h_pb"])
    else:
        hpb = sp["h_pb"][3]
    cor1 = f"B : {b}  ·  C : {c_ans}  ·  D : {d_ans}"
    cor2 = (f"E : {p1} · {e_ans}  ·  Défi : {defi}  ·  Devoirs : {hw} "
            f"et {hpb}")
    if sp.get("f") is None:
        if S <= 5:
            ev = " · ".join(str(v) for _, v in sp["eval"])
            cor3 = f"Éval /8 : {ev} (1 pt/item)  ·  {phases(S)[-1][0] and ''}"
            cor3 = f"Éval /8 : {ev} (1 pt/item)  ·  Oral : {oral_line(S)}"
        else:
            ev = " · ".join(str(v) for _, v in sp["eval"])
            cor3 = f"Éval /8 : {ev} (1 pt/item)  ·  Oral : {oral_line(S)}"
    else:
        cor3 = f"Oral : {oral_line(S)}"
    return cor1, cor2, cor3

def cle_m10(sp):
    """Corrigé étendu 5 lignes pour les séances à tableau (S33–34)."""
    S = sp["S"]
    b = " ; ".join(f"{it[1]} " + "·".join(str(x) for x in it[2:])
                   for it in sp["b"])
    if S == 33:
        _noms = {"carre": "carré", "triangle": "triangle",
                 "rectangle": "rectangle", "cercle": "cercle"}
        d_ans = " · ".join(_noms[v] for _, _, v in dictee_items(sp))
    else:
        d_ans = " · ".join(str(v) for _, _, v in dictee_items(sp))
    c_ans = " · ".join(str(v) for v in sp["ans_c"])
    p1 = " ; ".join(f"{lbl} {v}" for lbl, v in sp["p1"]["rows"])
    e_ans = " · ".join(str(p[4]) for p in sp["problemes"])
    defi = sp["defi"][3]
    hw = " ".join(str(v) for _, v in sp["hw"])
    hpb = " ".join(str(_v) for _t, _f, _e, _u, _v in sp["h_pb"])
    return (f"B : {b}", f"C : {c_ans} · D : {d_ans}",
            f"E : {p1} · {e_ans} · Défi : {defi}",
            f"Devoirs : {hw} et {hpb}", f"Oral : {oral_line(S)}")


def oral_line(S):
    return {
        1: "montre 47 : 47 ; perle du ciel : 5 ; lis 50 : 5 dizaines",
        2: "l'ami de 8 : 2 ; 6+4 : 10 (dizaine pleine) ; 4+1 : 5",
        3: "3 × 4 : 3 groupes de 4 ; montre 12 au boulier",
        4: "2 × 8 : 8 + 8 = 16 ; trouve les groupes avant de multiplier",
        5: "5 × 3 : 5 + 5 + 5 = 15 ; 2 + 2 + 2 : 3 × 2",
        14: "12 × 3 : pose 30, ajoute 6 = 36 ; vérifie au boulier",
        15: "23 × 4 : pose 80, +12 (8 unités, +1 dizaine) = 92",
        16: "décompose, chaque produit à sa place ; vise 8/8",
        17: "lis 3457 : 3 milliers, 4 centaines, 5 dizaines, 7 unités",
        18: "dans 2605, le 6 vaut 600 ; 10 centaines = 1 millier",
        19: "4 tiges, 4 places ; vise 8/8",
        20: "12 ÷ 3 : pose 12, table de 3 : 4, pose 4 à gauche, "
            "soustrais 12",
        21: "84 ÷ 4 : 2 puis 1, soit 21 ; chaque × donne deux ÷",
        22: "1/4 : 1 part sur 4 parts égales ; ×2 : la moitié",
        23: "1/2 m = 50 cm ; 1/4 m = 25 cm ; 2/4 = 1/2",
        24: "même dénominateur : 3/8 + 2/8 = 5/8 ; boulier = entiers",
        25: "1/2 = 2/4 = 4/8 ; vise 8/8",
        26: "2 m : pose 2, décale 2 tiges : 200 cm ; 1 km : 1000 m",
        27: "1 kg : pose 1000 ; la moitié : ÷2 = 500 g",
        28: "rendu : pose 500, −300, −50 : 150 F",
        29: "un item = une famille de 10 ; vise 8/8",
        30: "1 h : 60 min ; 9 h 30 : la demi-heure",
        31: "48 h : 2 jours ; durée = fin − départ",
        32: "un item = une famille de 60 ; vise 8/8",
        33: "carré : 4 côtés ; triangle : 3 ; cercle : 0 sommet",
        34: "cube : 6 faces, 12 arêtes, 8 sommets",
        35: "chaque réponse au boulier ; vise 8/8",
    }[S]

OBJECTIFS = {
    1: ("Every pupil reads and shows 2-digit numbers on the soroban, "
        "tens first, then uses them in word problems.",
        "L'élève lit et montre des nombres à 2 chiffres au soroban, "
        "dizaines d'abord, puis les utilise dans des problèmes."),
    2: ("Every pupil masters friends of 5 and 10 and trades a full rod "
        "for a ten (−friend +10).",
        "L'élève maîtrise les amis de 5 et 10 et échange une tige pleine "
        "contre une dizaine (−ami +10)."),
    3: ("Every pupil reads n × m as n equal groups of m and shows it on "
        "the abacus by repeated addition.",
        "L'élève lit n × m comme n groupes égaux de m et le montre au "
        "boulier par addition répétée."),
    4: ("Every pupil finds equal groups inside a story, multiplies, and "
        "handles two-step problems.",
        "L'élève trouve les groupes égaux dans une histoire, multiplie, "
        "et traite les problèmes à deux étapes."),
    5: ("Every pupil completes additions and multiplications mixed, "
        "including missing factors, then takes the scored check-up.",
        "L'élève complète additions et multiplications mixtes, facteurs "
        "manquants inclus, puis passe l'évaluation notée."),
    14: ("Every pupil works 2-digit × 1-digit in columns, tens product "
         "first, ones product added in its place.",
         "L'élève pose 2 chiffres × 1 chiffre, dizaines d'abord, produit "
         "des unités ajouté à sa place."),
    15: ("Every pupil handles carrying without written carries (UCMAS "
         "direct +1 ten) and zeros, then checks on the abacus.",
         "L'élève traite la retenue sans marque écrite (UCMAS : +1 "
         "dizaine direct) et les zéros, puis vérifie au boulier."),
    16: ("Every pupil runs the full written-multiplication routine "
         "without error and takes the scored assessment /8.",
         "L'élève applique la routine complète de la posée sans erreur "
         "et passe l'évaluation notée /8."),
    17: ("Every pupil reads and shows 4-digit numbers on the 4-rod "
         "soroban, thousands first.",
         "L'élève lit et montre des nombres à 4 chiffres sur le soroban "
         "à 4 tiges, milliers d'abord."),
    18: ("Every pupil names the place of each digit, decomposes, and "
         "trades 10 hundreds for 1 thousand.",
         "L'élève nomme la place de chaque chiffre, décompose, et "
         "échange 10 centaines contre 1 millier."),
    19: ("Every pupil runs the full big-number routine and takes the "
         "scored assessment /8.",
         "L'élève applique la routine complète des grands nombres et "
         "passe l'évaluation notée /8."),
    20: ("Every pupil shares into equal groups and runs the UCMAS "
         "warizan routine: set the dividend, build the quotient rod by "
         "rod with the × table, subtract.",
         "L'élève partage en groupes égaux et applique la routine "
         "UCMAS : poser le dividende, construire le quotient tige par "
         "tige avec la table de ×, soustraire."),
    21: ("Every pupil divides 2-digit dividends by 1-digit divisors on "
         "the abacus (quotient up to 2 digits), masters ÷ facts from "
         "×6–9, and takes the scored assessment /8.",
         "L'élève divise un dividende à 2 chiffres par un diviseur à 1 "
         "chiffre au boulier (quotient jusqu'à 2 chiffres), maîtrise les "
         "faits ÷ de ×6–9, et passe l'évaluation notée /8."),
    22: ("Every pupil reads and draws unit fractions of a whole (1/2, "
         "1/3, 1/4) with EQUAL parts; the abacus handles the linked "
         "integers only.",
         "L'élève lit et dessine les fractions unitaires d'un tout "
         "(1/2, 1/3, 1/4) à parts ÉGALES ; le boulier ne traite que les "
         "entiers liés."),
    23: ("Every pupil folds a metre into fractions, converts 1/2 m and "
         "1/4 m to cm, and proves equivalents on strips (1/2 = 2/4).",
         "L'élève plie un mètre en fractions, convertit 1/2 m et 1/4 m "
         "en cm, et prouve les équivalences sur bandes (1/2 = 2/4)."),
    24: ("Every pupil adds and subtracts like fractions (same "
         "denominator) with bar drawings; the dictation is written — "
         "no abacus for fractions.",
         "L'élève additionne et soustrait des fractions de même "
         "dénominateur avec dessins de barres ; la dictée est écrite — "
         "pas de boulier pour les fractions."),
    25: ("Every pupil consolidates fractions (read, equivalences, "
         "add/subtract) and takes the scored assessment /8.",
         "L'élève consolide les fractions (lecture, équivalences, "
         "addition/soustraction) et passe l'évaluation notée /8."),
    26: ("Every pupil converts mm–cm–m–km by shifting rods and finds "
         "the perimeter of squares and rectangles.",
         "L'élève convertit mm–cm–m–km par décalage de tiges et "
         "calcule le périmètre de carrés et rectangles."),
    27: ("Every pupil converts kg–g and L–mL (×1000, ÷2) and halves "
         "masses on the abacus.",
         "L'élève convertit kg–g et L–mL (×1000, ÷2) et prend la "
         "moitié des masses au boulier."),
    28: ("Every pupil totals FCFA purchases and gives change with "
         "friends of 10 on the abacus.",
         "L'élève totalise des achats en FCFA et rend la monnaie avec "
         "les amis de 10 au boulier."),
    29: ("Every pupil consolidates measures and money and takes the "
         "scored assessment /8.",
         "L'élève consolide mesures et monnaie et passe l'évaluation "
         "notée /8."),
    30: ("Every pupil reads whole, half and quarter hours and "
         "converts minutes and hours on the abacus.",
         "L'élève lit les heures pleines, demi et quarts et "
         "convertit minutes et heures au boulier."),
    31: ("Every pupil finds durations (end − start) and converts "
         "days and weeks on the abacus.",
         "L'élève calcule des durées (fin − départ) et convertit "
         "jours et semaines au boulier."),
    32: ("Every pupil consolidates time and takes the scored "
         "assessment /8.",
         "L'élève consolide le temps et passe l'évaluation notée "
         "/8."),
    33: ("Every pupil names flat shapes, counts sides and "
         "vertices, and draws one symmetry line.",
         "L'élève nomme les figures planes, compte côtés et "
         "sommets et trace un axe de symétrie."),
    34: ("Every pupil counts faces, edges and vertices of solids "
         "and reads a two-way table.",
         "L'élève compte faces, arêtes et sommets des solides et "
         "lit un tableau à double entrée."),
    35: ("Every pupil reviews the whole year and takes the final "
         "scored assessment /8.",
         "L'élève révise toute l'année et passe l'évaluation "
         "finale notée /8."),
}

# ------------------------------------------------------------------ page 1
def page_vue(c, sp):
    S = sp["S"]
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_manuel(c, sp, f"Guide — {sp['titre'][0]}",
                      f"Teacher's Guide — {sp['titre'][1]}")

    # ---------------- O · Objectif
    y = bande_bloc(c, x0, y, largeur, "O", "Objectif de la séance",
                   "Learning objective", ACC)
    y -= 1.5 * mm
    y = consigne(c, x0, y, OBJECTIFS[S][0], OBJECTIFS[S][1], largeur,
                 taille=10.5)
    y -= 1.8 * mm
    text(c, x0, y, "Matériel · Materials :", "Nunito-Bold", 9.5, INK_SOFT)
    chips = ["Boulier 1:4 par élève", "Tableau", "Cartes-numéros",
             "Images de groupes"]
    cxp = x0 + 30 * mm
    for ch in chips:
        cwp = tw(ch, "Nunito", 8.5) + 5 * mm
        if cxp + cwp > x1:
            break
        rrect(c, cxp, y - 2.2 * mm, cwp, 5.6 * mm, 2.8 * mm, fill=ACC_P)
        text(c, cxp + cwp / 2, y - 0.3 * mm, ch, "Nunito", 8.5, INK,
             align="c")
        cxp += cwp + 2.5 * mm
    y -= 7.2 * mm

    # ---------------- G · Le geste du boulier
    y = bande_bloc(c, x0, y, largeur, "G", "Le geste du boulier",
                   "The abacus gesture — teacher demonstration", ACC)
    y -= 1.5 * mm
    g = GESTE[S]
    n = len(g["vals"])
    tiges = 4 if max(v for v, _l in g["vals"]) > 999 else 3
    sb_w, sb_h = (36 * mm if n == 3 else 44 * mm), 13.5 * mm
    gapx = (largeur - n * sb_w) / (n - 1)
    y_sor = y - sb_h
    for i, (v, lab) in enumerate(g["vals"]):
        sx = x0 + i * (sb_w + gapx)
        dessiner_soroban(c, sx, y_sor, sb_w, sb_h, tiges, nombre=v,
                         fleches=True)
        text(c, sx + sb_w / 2, y_sor - 3.8 * mm, lab, "Nunito-Bold", 10,
             INK, align="c")
        if i > 0 and g["chips"]:
            ax = sx - gapx / 2
            chip_formule(c, ax, y_sor + sb_h / 2, g["chips"][i - 1], ACC)
    y = y_sor - 6.6 * mm
    text(c, x0, y, g["l1"], "Nunito-Bold", 9.5, INK)
    text(c, x0, y - 3.9 * mm, g["l2"], "Nunito", 8.8, OAK_DARK)
    text(c, x0, y - 7.8 * mm, g["l3"], "Nunito-SemiBold", 9.2, INK_SOFT)
    y -= 11.2 * mm

    # ---------------- P · Déroulement de 45 minutes
    y = bande_bloc(c, x0, y, largeur, "P", "Déroulement de 45 minutes",
                   "45-minute lesson plan — exact bead moves per block", ACC)
    y -= 1.5 * mm
    row_h = 11 * mm
    ph_list = phases(S)
    assert sum(p[3] for p in ph_list) == 45
    for i, (lettre, nom, minute, _m, desc, perles) in enumerate(ph_list):
        ry = y - 2 * mm - i * row_h
        if i % 2 == 0:
            rect(c, x0, ry - row_h + 3.2 * mm, largeur, row_h - 1.2 * mm,
                 fill=ACC_P)
        num_item(c, x0 + 1.5 * mm, ry - 5.6 * mm, lettre, ACC, r=2.9 * mm)
        text(c, x0 + 10 * mm, ry - 2.9 * mm, nom, "Nunito-Bold", 10, INK)
        mw = tw(minute, "Nunito-Bold", 9) + 6 * mm
        rrect(c, x1 - mw - 2 * mm, ry - 5 * mm, mw, 5.2 * mm, 2.6 * mm,
              fill=BLANC, stroke=ACC, lw=0.7)
        text(c, x1 - 2 * mm - mw / 2, ry - 3.3 * mm, minute, "Nunito-Bold",
             9, ACC, align="c")
        text(c, x0 + 10 * mm, ry - 5.8 * mm, desc, "Nunito", 8.3, INK_SOFT)
        text(c, x0 + 10 * mm, ry - 8.8 * mm, perles, "Nunito-SemiBold", 8.5,
             OAK_DARK)
    y = y - 2 * mm - len(ph_list) * row_h
    pill = "Total : 45 min"
    mw = tw(pill, "Nunito-Bold", 9.5) + 8 * mm
    rrect(c, x0, y - 6.4 * mm, mw, 6 * mm, 3 * mm, fill=OAK)
    text(c, x0 + mw / 2, y - 4.7 * mm, pill, "Nunito-Bold", 9.5, BLANC,
         align="c")
    y -= 8.6 * mm

    # ---------------- X · Erreurs fréquentes
    y = bande_bloc(c, x0, y, largeur, "X", "Erreurs fréquentes",
                   "Common errors", ACC)
    y -= 2 * mm
    errs = erreurs(S)
    for i, (fr_e, en_e, fix) in enumerate(errs):
        yy = y - 5.0 * mm - i * 9.6 * mm
        croix(c, x0 + 0.5 * mm, yy - 0.4 * mm)
        text(c, x0 + 7 * mm, yy, fr_e, "Nunito-Bold", 9.5, INK)
        text(c, x0 + 7 * mm, yy - 3.2 * mm, en_e, "Nunito", 8, MUTED)
        text(c, x0 + 7 * mm, yy - 6.1 * mm, f"Remède · Fix : {fix}",
             "Nunito", 8.5, OAK_DARK)
    y = y - 5.0 * mm - len(errs) * 9.6 * mm
    pied_manuel(c)
    assert y > 16 * mm, f"manuel S{S} p1 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()

# ------------------------------------------------------------------ page 2
def page_miroir(c, sp):
    S = sp["S"]
    pg, pd = PAGES[MODULES[S]]
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_manuel(c, sp, "Pages élève — réponses en rouge",
                      "Pupil pages — answers in red")
    red_pill = "Réponses en rouge · Answers in red"
    pw = tw(red_pill, "Nunito-Bold", 8.5) + 8 * mm
    rrect(c, x1 - pw, y - 2.5 * mm, pw, 5.6 * mm, 2.8 * mm, fill=RED)
    text(c, x1 - pw / 2, y - 0.7 * mm, red_pill, "Nunito-Bold", 8.5, BLANC,
         align="c")
    y -= 5 * mm
    carte_w = 88 * mm
    carte_h = carte_w * H / W
    gap = largeur - 2 * carte_w
    y_carte = y - carte_h
    for i, fn in enumerate([pg, pd]):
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
        rrect(c, cx + carte_w / 2 - cw_ / 2, y_carte - 6.2 * mm, cw_, 5 * mm,
              2.5 * mm, fill=ACC)
        text(c, cx + carte_w / 2, y_carte - 4.5 * mm, cap, "Nunito-Bold",
             9, BLANC, align="c")
    y = y_carte - 9.8 * mm

    # ---------------- texte de la dictée
    y = bande_bloc(c, x0, y, largeur, "D", "Texte de la dictée",
                   "Dictation script — read each item twice, 20 s per item",
                   ACC)
    y -= 1.8 * mm
    if S == 33:
        intro_fr = ("« Prenez votre crayon. Écoutez la description, "
                    "dessinez la figure dans le cadre. »")
        con_d_en = ("Take out your pencil. Listen to the description, "
                    "draw the shape.")
    else:
        intro_fr = ("« Sortez votre boulier. Écoutez le calcul, "
                    "montrez-le, écrivez la réponse, puis refaites-le "
                    "dans la tête. »")
        con_d_en = ("Take out your abacus. Listen, show it, write it, "
                    "redo it in your head.")
    y = consigne(c, x0, y, con_d_en, intro_fr, largeur, taille=9.5)
    y -= 1.5 * mm
    items = dictee_items(sp)
    _noms33 = {"carre": "carré", "triangle": "triangle",
               "rectangle": "rectangle", "cercle": "cercle"}
    rep_w = 26 * mm if S == 33 else 12 * mm
    for i, (fr_d, en_d, val) in enumerate(items):
        yy = y - 5.7 * mm - i * 7.15 * mm
        if i % 2 == 0:
            rect(c, x0, yy - 3.2 * mm, largeur, 7.4 * mm, fill=ACC_P)
        num_item(c, x0 + 1.5 * mm, yy - 2.0 * mm, str(i + 1), ACC, r=2.7 * mm)
        text(c, x0 + 10 * mm, yy, f"« {fr_d} »", "Nunito-Bold", 10.5, INK)
        text(c, x0 + 10 * mm + tw(f"« {fr_d} »", "Nunito-Bold", 10.5) + 3 * mm,
             yy, en_d, "Nunito", 9.5, MUTED)
        fleche_droite(c, x1 - 17.5 * mm - (rep_w - 12 * mm), yy - 0.9 * mm,
                      4.5 * mm, 2.2 * mm, ACC, 1.0)
        boite_reponse(c, x1 - rep_w, yy - 2.2 * mm, rep_w, 6.8 * mm)
        valtxt = _noms33[val] if S == 33 else str(val)
        text(c, x1 - rep_w / 2, yy + 0.2 * mm, valtxt, "Nunito-ExtraBold",
             11, RED, align="c")
    y = y - 5.7 * mm - len(items) * 7.15 * mm - 1.8 * mm

    # ---------------- corrigé complet pleine taille
    if S in (33, 34):
        cor1 = cor2 = cor3 = ""
    else:
        cor1, cor2, cor3 = cle(sp)
    split = tw(cor2, "Nunito", 9) >= largeur - 8 * mm
    if S in (33, 34):
        # corrigé étendu 5 lignes (tableaux de données)
        l1, l2, l3, l4, l5 = cle_m10(sp)
        h_cor = 25.8 * mm
        rrect(c, x0, y - h_cor, largeur, h_cor, 2.5, fill=PAPER_2,
              stroke=LINE, lw=0.7)
        text(c, x0 + 4 * mm, y - 5.0 * mm, "Corrigé · Answer key",
             "Baloo2-Bold", 10, INK)
        for i, ln in enumerate((l1, l2, l3, l4)):
            text(c, x0 + 4 * mm, y - 9.2 * mm - i * 3.6 * mm, ln,
                 "Nunito", 9, INK_SOFT)
            assert tw(ln, "Nunito", 9) < largeur - 8 * mm, ln
        text(c, x0 + 4 * mm, y - 23.3 * mm, l5, "Nunito", 9, OAK_DARK)
        assert tw(l5, "Nunito", 9) < largeur - 8 * mm, l5
        y -= h_cor + 2.5 * mm
    else:
        h_cor = (23.5 if split else 21) * mm
        rrect(c, x0, y - h_cor, largeur, h_cor, 2.5, fill=PAPER_2,
              stroke=LINE, lw=0.7)
        text(c, x0 + 4 * mm, y - 5.0 * mm, "Corrigé · Answer key",
             "Baloo2-Bold", 10, INK)
        if split:
            # cor2 trop long : scinder sur 2 lignes (devoirs à part)
            k = cor2.index("Devoirs :")
            c2a, c2b = cor2[:k + 10], cor2[k + 10:]
            text(c, x0 + 4 * mm, y - 9.2 * mm, cor1, "Nunito", 9,
                 INK_SOFT)
            text(c, x0 + 4 * mm, y - 12.9 * mm, c2a, "Nunito", 9,
                 INK_SOFT)
            text(c, x0 + 4 * mm, y - 16.6 * mm, c2b, "Nunito", 9,
                 INK_SOFT)
            text(c, x0 + 4 * mm, y - 20.4 * mm, cor3, "Nunito", 9,
                 OAK_DARK)
            assert tw(c2a, "Nunito", 9) < largeur - 8 * mm, c2a
            assert tw(c2b, "Nunito", 9) < largeur - 8 * mm, c2b
            assert tw(cor3, "Nunito", 9) < largeur - 8 * mm, cor3
        else:
            text(c, x0 + 4 * mm, y - 9.6 * mm, cor1, "Nunito", 9,
                 INK_SOFT)
            text(c, x0 + 4 * mm, y - 13.6 * mm, cor2, "Nunito", 9,
                 INK_SOFT)
            text(c, x0 + 4 * mm, y - 17.6 * mm, cor3, "Nunito", 9,
                 OAK_DARK)
            assert tw(cor1, "Nunito", 9) < largeur - 8 * mm, cor1
            assert tw(cor2, "Nunito", 9) < largeur - 8 * mm, cor2
            assert tw(cor3, "Nunito", 9) < largeur - 8 * mm, cor3
        y -= h_cor + 2.5 * mm

    # ---------------- références
    h_ref = 13.8 * mm
    rrect(c, x0, y - h_ref, largeur, h_ref, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 4 * mm, y - 5.0 * mm, "Références · References",
         "Baloo2-Bold", 10, INK)
    text(c, x0 + 4 * mm, y - 9.4 * mm,
         "FR (provisoire) : cycle 2, arrêté du 22 octobre 2024 (BO n°41 du "
         "31 octobre 2024) — en attente du programme béninois.",
         "Nunito", 8.8, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.0 * mm,
         f"EN : NCERT Class 4, Maths Mela (NCF-SE 2023) — {REF_EN[S]}",
         "Nunito", 8.8, INK_SOFT)
    y -= h_ref + 2 * mm
    pied_manuel(c)
    assert y > 16 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()

# ------------------------------------------------------------------ génération
def generer_manuel(sp):
    S = sp["S"]
    ph = phases(S)
    assert sum(p[3] for p in ph) == 45
    path = os.path.join(OUT, f"CE2_S{S:02d}_manuel.pdf")
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CE2 · Manuel S{S} — {sp['titre'][0]} "
               "(guide + pages corrigées)")
    c.setAuthor("Abacus International Center of Benin")
    page_vue(c, sp)
    page_miroir(c, sp)
    c.save()
    print("->", os.path.basename(path))

def main():
    for S in (1, 2, 3, 4, 5, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24,
              25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35):
        generer_manuel(SEANCES[S])

if __name__ == "__main__":
    main()
