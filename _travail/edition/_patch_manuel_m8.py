#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patch : étend build_ce2_manuel_m1m2m4.py aux séances S26–29 (M8)."""
P = "/home/user/Abacus-texbook/_travail/edition/build_ce2_manuel_m1m2m4.py"
s = open(P, encoding="utf-8").read()
R = []

# 1. import + merge + PAGES + MODULES
R.append((
    "from build_ce2_m7 import SEANCES as SE22, page_gauche as pg22, \\\n"
    "    page_droite as pd22\n",
    "from build_ce2_m7 import SEANCES as SE22, page_gauche as pg22, \\\n"
    "    page_droite as pd22\n"
    "from build_ce2_m8 import SEANCES as SE26, page_gauche as pg26, \\\n"
    "    page_droite as pd26\n"))
R.append(("SEANCES.update(SE22)\n",
          "SEANCES.update(SE22)\nSEANCES.update(SE26)\n"))
R.append((
    'PAGES = {"M1M2": (pg12, pd12), "M4": (pg14, pd14), "M5": (pg17, pd17),\n'
    '         "M6": (pg20, pd20), "M7": (pg22, pd22)}',
    'PAGES = {"M1M2": (pg12, pd12), "M4": (pg14, pd14), "M5": (pg17, pd17),\n'
    '         "M6": (pg20, pd20), "M7": (pg22, pd22),\n'
    '         "M8": (pg26, pd26)}'))
R.append((
    '           22: "M7", 23: "M7", 24: "M7", 25: "M7"}',
    '           22: "M7", 23: "M7", 24: "M7", 25: "M7",\n'
    '           26: "M8", 27: "M8", 28: "M8", 29: "M8"}'))

# 2. REF_EN
R.append((
    '    25: "Review — fractions.",\n}',
    '    25: "Review — fractions.",\n'
    '    26: "Length — mm, cm, m, km; perimeter.",\n'
    '    27: "Mass and capacity — kg, g, L, mL.",\n'
    '    28: "Money — FCFA totals and change.",\n'
    '    29: "Review — measures and money.",\n}'))

# 3. phases() : branches S26–29 insérées avant `common = [`
R.append((
    '        desc_b = "Évaluation · Assessment"\n'
    '        oral = "Oral : 1/2 = 2/4 = 4/8 ; vise 8/8"\n'
    '    common = [',
    '        desc_b = "Évaluation · Assessment"\n'
    '        oral = "Oral : 1/2 = 2/4 = 4/8 ; vise 8/8"\n'
    '    if S == 26:\n'
    '        perles_a = ("Perles : convertir = décaler des tiges ; 2 m : '
    'pose "\n'
    '                    "2, décale 2 tiges : 200 cm.")\n'
    '        desc_a = "Longueurs mm–km, conversions · Length units, '
    'conversions"\n'
    '        perles_b = ("Perles : périmètre = le TOUR : 5+5+5+5 ; poser '
    '20 au "\n'
    '                    "boulier, lire 20 cm.")\n'
    '        desc_b = "Périmètre au boulier · Perimeter on the abacus"\n'
    '        oral = ("Oral : 2 m : pose 2, décale 2 tiges : 200 cm ; "\n'
    '                "1 km : 1000 m")\n'
    '    if S == 27:\n'
    '        perles_a = ("Perles : pose 1000 (1 kg ou 1 L) ; ÷2 donne 500 '
    '— la "\n'
    '                    "moitié se CALCULE.")\n'
    '        desc_a = "Masses et contenances · Mass and capacity"\n'
    '        perles_b = ("Perles : 500+500 : tige des milliers pleine — "\n'
    '                    "échange ; lire 1000 g = 1 kg.")\n'
    '        desc_b = "Échanges de milliers · Thousands exchanges"\n'
    '        oral = "Oral : 1 kg : pose 1000 ; la moitié : ÷2 = 500 g"\n'
    '    if S == 28:\n'
    '        perles_a = ("Perles : rendu = billet − prix : pose 500, amis '
    'de "\n'
    '                    "10 : −300 puis −50.")\n'
    '        desc_a = "Monnaie FCFA : total et rendu · Money: totals and '
    'change"\n'
    '        perles_b = ("Perles : 250+100 : tiges directes ; vérifier 350 '
    'sur "\n'
    '                    "le boulier avant le rendu.")\n'
    '        desc_b = "Achats posés au boulier · Purchases on the abacus"\n'
    '        oral = "Oral : rendu : pose 500, −300, −50 : 150 F"\n'
    '    if S == 29:\n'
    '        perles_a = ("Perles : récap conversions par décalage de '
    'tiges ; "\n'
    '                    "rendu = billet − prix.")\n'
    '        desc_a = "Récap mesures et monnaie · Measures and money '
    'recap"\n'
    '        perles_b = ("Perles : chaque item d\\\'évaluation se montre '
    'au "\n'
    '                    "boulier avant d\\\'écrire.")\n'
    '        desc_b = "Évaluation · Assessment"\n'
    '        oral = ("Oral : 2 m : 200 cm ; 1 kg : 1000 g ; 500−350 : '
    '150 ; "\n'
    '                "vise 8/8")\n'
    '    common = ['))

# 4. erreurs() : branches S26–29 insérées avant `if S == 19:`
R.append((
    '             "1 min par ligne ; montrer chaque ENTIER au boulier avant "\n'
    '             "d\'écrire."),\n'
    '        ]\n'
    '    if S == 19:',
    '             "1 min par ligne ; montrer chaque ENTIER au boulier avant "\n'
    '             "d\'écrire."),\n'
    '        ]\n'
    '    if S == 26:\n'
    '        return [\n'
    '            ("1 m = 1000 cm : l\'élève empile les zéros au hasard.",\n'
    '             "1 m = 1000 cm: zeros piled at random.",\n'
    '             "Une famille à la fois : m→cm = ×100 ; décaler 2 "\n'
    '             "tiges."),\n'
    '            ("30 mm = 300 cm : le sens de la conversion est inversé.",\n'
    '             "30 mm = 300 cm: conversion reversed.",\n'
    '             "mm→cm = ÷10 : vers l\'unité plus GRANDE, on enlève un "\n'
    '             "zéro."),\n'
    '            ("Périmètre : l\'élève additionne 2 côtés seulement.",\n'
    '             "Perimeter: the pupil adds only 2 sides.",\n'
    '             "Le doigt fait le TOUR : 4 côtés, 4 additions au "\n'
    '             "boulier."),\n'
    '            ("5 km = 50 m : ×10 au lieu de ×1000.",\n'
    '             "5 km = 50 m: ×10 instead of ×1000.",\n'
    '             "km→m : 3 sauts de tiges (×1000) ; 5 devient 5000."),\n'
    '        ]\n'
    '    if S == 27:\n'
    '        return [\n'
    '            ("1 kg = 100 g : un zéro manquant.",\n'
    '             "1 kg = 100 g: a zero is missing.",\n'
    '             "Pose 1, décale 3 tiges : 1000 ; recompter les sauts."),\n'
    '            ("L\'élève veut montrer 1/2 kg « 1 et 2 » au boulier.",\n'
    '             "The pupil tries to show 1/2 kg as digits.",\n'
    '             "La moitié se calcule : 1000 ÷2 = 500 ; la fraction au "\n'
    '             "crayon."),\n'
    '            ("2 L = 20 mL : confusion L/mL.",\n'
    '             "2 L = 20 mL: L/mL confusion.",\n'
    '             "L est GRAND, mL est petit : L→mL = ×1000 (3 tiges)."),\n'
    '            ("500 g + 500 g annoncé « 100 » : échange oublié.",\n'
    '             "500 g + 500 g read as 100: exchange missed.",\n'
    '             "Tige des milliers pleine : échanger ; 1000 g = 1 kg."),\n'
    '        ]\n'
    '    if S == 28:\n'
    '        return [\n'
    '            ("Rendu = prix − billet : soustraction à l\'envers.",\n'
    '             "Change = price − note: subtraction reversed.",\n'
    '             "Toujours BILLET d\'abord : pose 500, puis −prix."),\n'
    '            ("500−350 : l\'élève force 5−3 sur la tige des centaines.",\n'
    '             "500−350: forcing 5−3 on the hundreds rod.",\n'
    '             "Amis de 10 : −300 puis −50 ; le rendu complète jusqu\'au "\n'
    '             "billet."),\n'
    '            ("Le total des achats est sauté avant le rendu.",\n'
    '             "The total is skipped before giving change.",\n'
    '             "Étape 1 : total au boulier ; étape 2 : rendu — deux "\n'
    '             "poses."),\n'
    '            ("Réponse sans unité : « 150 » au lieu de « 150 F ».",\n'
    '             "Answer without unit: 150 instead of 150 F.",\n'
    '             "L\'unité se dit et s\'écrit : F — comme cm et g."),\n'
    '        ]\n'
    '    if S == 29:\n'
    '        return [\n'
    '            ("Conversions mélangées : ×10 partout sous pression.",\n'
    '             "Conversions mixed under pressure: ×10 everywhere.",\n'
    '             "Un item = une famille : cm→m ÷100, m→km ÷1000."),\n'
    '            ("L\'évaluation se fait de tête sans le boulier.",\n'
    '             "Assessment done mentally without the abacus.",\n'
    '             "Protocole : montrer chaque entier au boulier, écrire, "\n'
    '             "puis anzan."),\n'
    '            ("Items laissés vides par manque de temps.",\n'
    '             "Items left blank for lack of time.",\n'
    '             "1 min par ligne de 4 ; le boulier accélère : ne pas "\n'
    '             "sauter."),\n'
    '            ("Rendu 500−350 F répondu 250 (billet−prix inversé).",\n'
    '             "Change 500−350 answered 250 (reversed).",\n'
    '             "Billet d\'abord : pose 500 ; vérifier 150 au boulier."),\n'
    '        ]\n'
    '    if S == 19:'))

# 5. cle() : étendre la branche
R.append((
    '    elif S in (22, 23, 24, 25):\n',
    '    elif S in (22, 23, 24, 25, 26, 27, 28, 29):\n'))

# 6. oral_line
R.append((
    '        25: "1/2 = 2/4 = 4/8 ; vise 8/8",\n    }[S]',
    '        25: "1/2 = 2/4 = 4/8 ; vise 8/8",\n'
    '        26: "2 m : pose 2, décale 2 tiges : 200 cm ; 1 km : 1000 m",\n'
    '        27: "1 kg : pose 1000 ; la moitié : ÷2 = 500 g",\n'
    '        28: "rendu : pose 500, −300, −50 : 150 F",\n'
    '        29: "2 m : 200 cm ; 1 kg : 1000 g ; 500−350 : 150 ; vise "\n'
    '            "8/8",\n    }[S]'))

# 7. OBJECTIFS
R.append((
    '         "addition/soustraction) et passe l\'évaluation notée /8."),\n}',
    '         "addition/soustraction) et passe l\'évaluation notée /8."),\n'
    '    26: ("Every pupil converts mm–cm–m–km by shifting rods and finds "\n'
    '         "the perimeter of squares and rectangles.",\n'
    '         "L\'élève convertit mm–cm–m–km par décalage de tiges et "\n'
    '         "calcule le périmètre de carrés et rectangles."),\n'
    '    27: ("Every pupil converts kg–g and L–mL (×1000, ÷2) and halves "\n'
    '         "masses on the abacus.",\n'
    '         "L\'élève convertit kg–g et L–mL (×1000, ÷2) et prend la "\n'
    '         "moitié des masses au boulier."),\n'
    '    28: ("Every pupil totals FCFA purchases and gives change with "\n'
    '         "friends of 10 on the abacus.",\n'
    '         "L\'élève totalise des achats en FCFA et rend la monnaie avec "\n'
    '         "les amis de 10 au boulier."),\n'
    '    29: ("Every pupil consolidates measures and money and takes the "\n'
    '         "scored assessment /8.",\n'
    '         "L\'élève consolide mesures et monnaie et passe l\'évaluation "\n'
    '         "notée /8."),\n}'))

# 8. GESTE : entrées S26–29 avant `    19: dict`
R.append((
    '             l3="Vise 8/8 — 1 min par ligne de 4 items."),\n'
    '    19: dict(',
    '             l3="Vise 8/8 — 1 min par ligne de 4 items."),\n'
    '    26: dict(vals=[(2, "pose 2"), (200, "2 m = 200 cm"),\n'
    '                   (5000, "5 km = 5000 m")],\n'
    '             chips=["×100", "×1000"],\n'
    '             l1="Convertir = décaler des tiges : ×10 = 1 tige, ×100 = "\n'
    '                "2 tiges, ×1000 = 3 tiges vers la gauche.",\n'
    '             l2="Converting = shifting rods: ×10 = 1 rod, ×100 = 2 "\n'
    '                "rods, ×1000 = 3 rods left.",\n'
    '             l3="Geste : une tige par zéro — compter les sauts à voix "\n'
    '                "haute."),\n'
    '    27: dict(vals=[(1000, "1 kg : pose 1000"), (500, "1/2 kg : 500 g"),\n'
    '                   (1000, "1 L : 1000 mL")],\n'
    '             chips=["÷2", "×2"],\n'
    '             l1="Pose 1000 pour 1 kg ou 1 L ; ÷2 donne la moitié : "\n'
    '                "500 g ou 500 mL.",\n'
    '             l2="Set 1000 for 1 kg or 1 L; ÷2 gives the half: 500 g "\n'
    '                "or 500 mL.",\n'
    '             l3="Geste : la tige des milliers pleine = 1000 ; "\n'
    '                "l\'échange se voit."),\n'
    '    28: dict(vals=[(500, "billet : 500"), (350, "prix : 350"),\n'
    '                   (150, "rendu : 150")],\n'
    '             chips=["−300", "−50"],\n'
    '             l1="Rendu = billet − prix : pose 500, amis de 10 : "\n'
    '                "−300 puis −50.",\n'
    '             l2="Change = note − price: set 500, friends of 10: "\n'
    '                "take 300, then 50.",\n'
    '             l3="Geste : le rendu complète jusqu\'au billet — 150 F "\n'
    '                "dans la main."),\n'
    '    29: dict(vals=[(200, "2 m : 200 cm"), (1000, "1 kg : 1000 g"),\n'
    '                   (150, "rendu : 150")],\n'
    '             chips=["×100", "−350"],\n'
    '             l1="Récap : conversions par décalage de tiges ; rendu = "\n'
    '                "billet − prix.",\n'
    '             l2="Recap: conversions by rod shifts; change = note − "\n'
    '                "price.",\n'
    '             l3="Geste : chaque item d\'évaluation se montre au "\n'
    '                "boulier."),\n'
    '    19: dict('))

# 9. main()
R.append((
    "    for S in (1, 2, 3, 4, 5, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, "
    "24,\n              25):",
    "    for S in (1, 2, 3, 4, 5, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, "
    "24,\n              25, 26, 27, 28, 29):"))

for a, b in R:
    n = s.count(a)
    assert n == 1, (n, a[:80])
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("patch OK,", len(R), "remplacements")
