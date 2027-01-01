#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patch : étend build_ce2_manuel_m1m2m4.py aux séances S30–32 (M9)."""
P = "/home/user/Abacus-texbook/_travail/edition/build_ce2_manuel_m1m2m4.py"
s = open(P, encoding="utf-8").read()
R = []

# 1. import + merge + PAGES + MODULES
R.append((
    "from build_ce2_m8 import SEANCES as SE26, page_gauche as pg26, \\\n"
    "    page_droite as pd26\n",
    "from build_ce2_m8 import SEANCES as SE26, page_gauche as pg26, \\\n"
    "    page_droite as pd26\n"
    "from build_ce2_m9 import SEANCES as SE30, page_gauche as pg30, \\\n"
    "    page_droite as pd30\n"))
R.append(("SEANCES.update(SE26)\n",
          "SEANCES.update(SE26)\nSEANCES.update(SE30)\n"))
R.append((
    '         "M8": (pg26, pd26)}',
    '         "M8": (pg26, pd26), "M9": (pg30, pd30)}'))
R.append((
    '           26: "M8", 27: "M8", 28: "M8", 29: "M8"}',
    '           26: "M8", 27: "M8", 28: "M8", 29: "M8",\n'
    '           30: "M9", 31: "M9", 32: "M9"}'))

# 2. REF_EN
R.append((
    '    29: "Review — measures and money.",\n}',
    '    29: "Review — measures and money.",\n'
    '    30: "Telling time — hours and minutes.",\n'
    '    31: "Elapsed time; days and weeks.",\n'
    '    32: "Review — time.",\n}'))

# 3. phases() : branches S30–32 avant `common = [`
R.append((
    '        oral = ("Oral : 2 m : 200 cm ; 1 kg : 1000 g ; 500−350 : 150 ; "\n'
    '                "vise 8/8")\n'
    '    common = [',
    '        oral = ("Oral : 2 m : 200 cm ; 1 kg : 1000 g ; 500−350 : "\n'
    '                "150 ; vise 8/8")\n'
    '    if S == 30:\n'
    '        perles_a = ("Perles : 30 min + 30 min = 60 — l\'échange des "\n'
    '                    "60 donne 1 h, comme 10 dizaines.")\n'
    '        desc_a = ("L\'heure pleine et la demi-heure · Whole and half "\n'
    '                  "hours")\n'
    '        perles_b = ("Perles : 45 + 15 : pose 45, l\'ami de 10 donne "\n'
    '                    "60 = 1 h.")\n'
    '        desc_b = "Ajouter des minutes · Adding minutes"\n'
    '        oral = "Oral : 1 h : 60 min ; 9 h 30 : la demi-heure"\n'
    '    if S == 31:\n'
    '        perles_a = ("Perles : durée = fin − départ : poser les deux "\n'
    '                    "heures, soustraire.")\n'
    '        desc_a = "Durées et horaires · Durations and schedules"\n'
    '        perles_b = ("Perles : 1 jour = 24 h ; ajouter des jours = "\n'
    '                    "ajouter des 24.")\n'
    '        desc_b = "Jours et semaines · Days and weeks"\n'
    '        oral = "Oral : 1 jour : 24 h ; 2 jours : 48 h"\n'
    '    if S == 32:\n'
    '        perles_a = ("Perles : récap — 60 min = 1 h, 24 h = 1 jour ; "\n'
    '                    "rendu = billet − prix.")\n'
    '        desc_a = "Récap temps · Time recap"\n'
    '        perles_b = ("Perles : chaque item d\\\'évaluation se montre "\n'
    '                    "au boulier.")\n'
    '        desc_b = "Évaluation · Assessment"\n'
    '        oral = "Oral : un item = une famille de 60 ; vise 8/8"\n'
    '    common = ['))

# 4. erreurs() : branches S30–32 avant `if S == 19:`
R.append((
    '             "Billet d\'abord : pose 500 ; vérifier 150 au boulier."),\n'
    '        ]\n'
    '    if S == 19:',
    '             "Billet d\'abord : pose 500 ; vérifier 150 au boulier."),\n'
    '        ]\n'
    '    if S == 30:\n'
    '        return [\n'
    '            ("La grande aiguille lue comme les heures.",\n'
    '             "The long hand read as the hours.",\n'
    '             "La PETITE dit les heures ; la GRANDE parcourt les "\n'
    '             "minutes."),\n'
    '            ("9 h 30 écrit « 9 h 3 » : les minutes à un chiffre.",\n'
    '             "9:30 written as 9 h 3: minutes with one digit.",\n'
    '             "La grande aiguille sur le 6 = 30 min ; toujours "\n'
    '             "2 chiffres."),\n'
    '            ("1/2 h répondu 50 min (lit le 5 du cadran).",\n'
    '             "1/2 h answered 50 min (reads the 5).",\n'
    '             "Une heure coupée en 2 : 60 ÷ 2 = 30 min."),\n'
    '            ("L\'élève cherche l\'heure au boulier.",\n'
    '             "The pupil looks for the hour on the abacus.",\n'
    '             "Le boulier garde les MINUTES : 30 + 30 = 60 = 1 h."),\n'
    '        ]\n'
    '    if S == 31:\n'
    '        return [\n'
    '            ("La durée répondu « l\'heure de fin » seulement.",\n'
    '             "The duration answered as the end time only.",\n'
    '             "Fin − départ : poser les DEUX heures au boulier."),\n'
    '            ("De 7 h 40 à 8 h 10 : l\'élève écrit 1 h 30.",\n'
    '             "From 7:40 to 8:10: the pupil writes 1 h 30.",\n'
    '             "Saut de l\'heure : 20 min jusqu\'à 8 h, puis "\n'
    '             "10 min."),\n'
    '            ("1 jour = 12 h (confusion avec la demi-journée).",\n'
    '             "1 day = 12 h (half-day confusion).",\n'
    '             "Pose 24 : la tige des dizaines pleine = 24 h."),\n'
    '            ("1 semaine = 5 jours (jours d\'école).",\n'
    '             "1 week = 5 days (school days).",\n'
    '             "1 semaine COMPLÈTE = 7 jours ; l\'école = 5 "\n'
    '             "jours."),\n'
    '        ]\n'
    '    if S == 32:\n'
    '        return [\n'
    '            ("Conversions mélangées : 24 min répondu 1 h.",\n'
    '             "Conversions mixed: 24 min answered 1 h.",\n'
    '             "Un item = une famille : min vers h = ÷60 ; h vers "\n'
    '             "min = ×60."),\n'
    '            ("L\'évaluation se fait de tête sans le boulier.",\n'
    '             "Assessment done mentally without the abacus.",\n'
    '             "Montrer chaque entier au boulier, écrire, puis "\n'
    '             "anzan."),\n'
    '            ("Items laissés vides par manque de temps.",\n'
    '             "Items left blank for lack of time.",\n'
    '             "1 min par ligne de 4 ; le boulier accélère."),\n'
    '            ("1 jour = 24 min sous pression.",\n'
    '             "1 day = 24 min under pressure.",\n'
    '             "Réciter avant : 1 j = 24 h ; 1 sem. = 7 j ; "\n'
    '             "1 h = 60 min."),\n'
    '        ]\n'
    '    if S == 26:'))

# 5. cle() : étendre la branche
R.append((
    '    elif S in (22, 23, 24, 25, 26, 27, 28, 29):\n',
    '    elif S in (22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32):\n'))

# 6. oral_line
R.append((
    '        29: "un item = une famille de 10 ; vise 8/8",\n    }[S]',
    '        29: "un item = une famille de 10 ; vise 8/8",\n'
    '        30: "1 h : 60 min ; 9 h 30 : la demi-heure",\n'
    '        31: "48 h : 2 jours ; durée = fin − départ",\n'
    '        32: "un item = une famille de 60 ; vise 8/8",\n    }[S]'))

# 7. OBJECTIFS
R.append((
    '         "L\'élève consolide mesures et monnaie et passe l\'évaluation "\n'
    '         "notée /8."),\n}',
    '         "L\'élève consolide mesures et monnaie et passe l\'évaluation "\n'
    '         "notée /8."),\n'
    '    30: ("Every pupil reads whole, half and quarter hours and "\n'
    '         "converts minutes and hours on the abacus.",\n'
    '         "L\'élève lit les heures pleines, demi et quarts et "\n'
    '         "convertit minutes et heures au boulier."),\n'
    '    31: ("Every pupil finds durations (end − start) and converts "\n'
    '         "days and weeks on the abacus.",\n'
    '         "L\'élève calcule des durées (fin − départ) et convertit "\n'
    '         "jours et semaines au boulier."),\n'
    '    32: ("Every pupil consolidates time and takes the scored "\n'
    '         "assessment /8.",\n'
    '         "L\'élève consolide le temps et passe l\'évaluation notée "\n'
    '         "/8."),\n}'))

# 8. GESTE : entrées S30–32 avant `    19: dict`
R.append((
    '             l3="Geste : chaque item d\'évaluation se montre au "\n'
    '                "boulier."),\n'
    '    19: dict(',
    '             l3="Geste : chaque item d\'évaluation se montre au "\n'
    '                "boulier."),\n'
    '    30: dict(vals=[(30, "30 min : demi-heure"),\n'
    '                   (60, "60 min = 1 h"),\n'
    '                   (90, "90 min = 1 h 30")],\n'
    '             chips=["+30", "+30"],\n'
    '             l1="Les minutes s\'ajoutent au boulier : 30 + 30 = "\n'
    '                "60 — l\'échange donne 1 h.",\n'
    '             l2="Minutes add on the abacus: 30 + 30 = 60 — the "\n'
    '                "exchange makes 1 h.",\n'
    '             l3="Geste : 60 minutes = 1 échange, comme 10 "\n'
    '                "dizaines = 1 centaine."),\n'
    '    31: dict(vals=[(24, "pose 24 : 1 jour"),\n'
    '                   (48, "+24 : 2 jours"),\n'
    '                   (72, "+24 : 3 jours")],\n'
    '             chips=["+24", "+24"],\n'
    '             l1="Un jour = 24 h : ajouter des jours = ajouter "\n'
    '                "des 24 au boulier.",\n'
    '             l2="One day = 24 h: adding days = adding 24s on "\n'
    '                "the abacus.",\n'
    '             l3="Geste : les jours par 24, la semaine par 7 ; "\n'
    '                "durée = fin − départ."),\n'
    '    32: dict(vals=[(60, "1 h : pose 60"),\n'
    '                   (120, "2 h : 120 min"),\n'
    '                   (180, "3 h : 180 min")],\n'
    '             chips=["+60", "+60"],\n'
    '             l1="Récap : les heures par 60 au boulier ; un jour "\n'
    '                "par 24.",\n'
    '             l2="Recap: hours by 60s on the abacus; a day by "\n'
    '                "24.",\n'
    '             l3="Geste : chaque item d\'évaluation se montre au "\n'
    '                "boulier."),\n'
    '    19: dict('))

# 9. main()
R.append((
    "              25, 26, 27, 28, 29):",
    "              25, 26, 27, 28, 29, 30, 31, 32):"))

for a, b in R:
    n = s.count(a)
    assert n == 1, (n, a[:80])
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("patch OK,", len(R), "remplacements")
