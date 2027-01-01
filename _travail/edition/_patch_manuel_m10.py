#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patch : étend build_ce2_manuel_m1m2m4.py aux séances S33–35 (M10)."""
P = "/home/user/Abacus-texbook/_travail/edition/build_ce2_manuel_m1m2m4.py"
s = open(P, encoding="utf-8").read()
R = []

# 1. import + merge + PAGES + MODULES
R.append((
    "from build_ce2_m9 import SEANCES as SE30, page_gauche as pg30, \\\n"
    "    page_droite as pd30\n",
    "from build_ce2_m9 import SEANCES as SE30, page_gauche as pg30, \\\n"
    "    page_droite as pd30\n"
    "from build_ce2_m10 import SEANCES as SE33, page_gauche as pg33, \\\n"
    "    page_droite as pd33\n"))
R.append(("SEANCES.update(SE30)\n",
          "SEANCES.update(SE30)\nSEANCES.update(SE33)\n"))
R.append((
    '         "M8": (pg26, pd26), "M9": (pg30, pd30)}',
    '         "M8": (pg26, pd26), "M9": (pg30, pd30),\n'
    '         "M10": (pg33, pd33)}'))
R.append((
    '           30: "M9", 31: "M9", 32: "M9"}',
    '           30: "M9", 31: "M9", 32: "M9",\n'
    '           33: "M10", 34: "M10", 35: "M10"}'))

# 2. REF_EN
R.append((
    '    32: "Review — time.",\n}',
    '    32: "Review — time.",\n'
    '    33: "Shapes around us; fun with symmetry.",\n'
    '    34: "3-D shapes; data handling.",\n'
    '    35: "Final review — the whole year.",\n}'))

# 3. phases() : branches S33–35 avant `common = [`
R.append((
    '        oral = "Oral : un item = une famille de 60 ; vise 8/8"\n'
    '    common = [',
    '        oral = "Oral : un item = une famille de 60 ; vise 8/8"\n'
    '    if S == 33:\n'
    '        perles_a = ("Perles : une perle par côté — pose 4 pour le "\n'
    '                    "carré, 3 pour le triangle.")\n'
    '        desc_a = ("Figures planes et symétrie · Flat shapes and "\n'
    '                  "symmetry")\n'
    '        perles_b = ("Perles : plier le losange — l\'axe se vérifie "\n'
    '                    "sur papier.")\n'
    '        desc_b = "Axes de symétrie · Symmetry lines"\n'
    '        oral = "Oral : carré : 4 côtés ; triangle : 3 ; cercle : "\n'
    '               "0 sommet"\n'
    '    if S == 34:\n'
    '        perles_a = ("Perles : toucher chaque face du cube — 6 "\n'
    '                    "faces, 12 arêtes, 8 sommets.")\n'
    '        desc_a = ("Solides : faces, arêtes, sommets · Solids: "\n'
    '                  "faces, edges, vertices")\n'
    '        perles_b = ("Perles : compter les solides de la classe au "\n'
    '                    "boulier, puis tableau.")\n'
    '        desc_b = "Tableau à double entrée · Two-way table"\n'
    '        oral = "Oral : cube : 6 faces, 12 arêtes, 8 sommets"\n'
    '    if S == 35:\n'
    '        perles_a = ("Perles : chaque famille revient — tables, "\n'
    '                    "conversions, monnaie, temps.")\n'
    '        desc_a = "Récap de l\'année · Year recap"\n'
    '        perles_b = ("Perles : chaque item du bilan se montre au "\n'
    '                    "boulier avant d\'écrire.")\n'
    '        desc_b = "Bilan final noté · Final scored assessment"\n'
    '        oral = "Oral : chaque réponse au boulier ; vise 8/8"\n'
    '    common = ['))

# 4. erreurs() : branches S33–35 avant `if S == 30:`
R.append((
    '             "Billet d\'abord : pose 500 ; vérifier 150 au boulier."),\n'
    '        ]\n'
    '    if S == 30:',
    '             "La PETITE dit les heures ; la GRANDE parcourt les "\n'
    '             "minutes."),\n'
    '        ]\n'
    '    if S == 33:\n'
    '        return [\n'
    '            ("Le losange appelé « carré penché » sans vérifier.",\n'
    '             "The diamond called a tilted square without checking.",\n'
    '             "4 côtés ÉGAUX sans angles droits : losange ; "\n'
    '             "mesurer pour prouver."),\n'
    '            ("Le cercle annoncé « 1 côté rond ».",\n'
    '             "The circle said to have 1 round side.",\n'
    '             "0 côté, 0 sommet : le cercle est une courbe "\n'
    '             "fermée."),\n'
    '            ("L\'axe de symétrie tracé n\'importe où.",\n'
    '             "The symmetry line drawn anywhere.",\n'
    '             "Plier la figure : l\'axe fait coïncider les 2 "\n'
    '             "parts exactement."),\n'
    '            ("Un sommet oublié en comptant.",\n'
    '             "One vertex missed when counting.",\n'
    '             "Poser une perle par sommet au boulier, "\n'
    '             "recompter."),\n'
    '        ]\n'
    '    if S == 34:\n'
    '        return [\n'
    '            ("Arêtes confondues avec les faces (12 noté 6).",\n'
    '             "Edges confused with faces (12 noted 6).",\n'
    '             "Arête = la ligne ; face = la surface ; toucher "\n'
    '             "chacun sur le cube."),\n'
    '            ("Le cylindre annoncé « 0 arête ».",\n'
    '             "The cylinder said to have 0 edges.",\n'
    '             "2 arêtes rondes où les faces se rejoignent ; "\n'
    '             "tourner le cylindre."),\n'
    '            ("La sphère « 1 face plate ».",\n'
    '             "The sphere\'s face said flat.",\n'
    '             "1 face COURBE : rouler la sphère sur la table."),\n'
    '            ("Tableau : valeur mise dans la mauvaise colonne.",\n'
    '             "Table value in the wrong column.",\n'
    '             "Un doigt sur la ligne, un sur la colonne : "\n'
    '             "l\'intersection."),\n'
    '        ]\n'
    '    if S == 35:\n'
    '        return [\n'
    '            ("Panique du bilan : l\'élève oublie le boulier.",\n'
    '             "Assessment panic: the pupil skips the abacus.",\n'
    '             "Protocole : montrer, écrire, anzan — comme à "\n'
    '             "l\'entraînement."),\n'
    '            ("Conversions croisées sous pression.",\n'
    '             "Conversions crossed under pressure.",\n'
    '             "Un item = une famille : lire l\'unité AVANT de "\n'
    '             "calculer."),\n'
    '            ("Items laissés vides par manque de temps.",\n'
    '             "Items left blank for lack of time.",\n'
    '             "1 min par ligne de 4 ; revenir sur les vides."),\n'
    '            ("Rendu écrit sans l\'unité F.",\n'
    '             "Change written without the F unit.",\n'
    '             "L\'unité se dit et s\'écrit — F, cm, min, g."),\n'
    '        ]\n'
    '    if S == 30:'))

# 5. cle() : branche spéciale 33/34 + tuple étendu
R.append((
    '    elif S in (22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32):\n',
    '    elif S in (33, 34):\n'
    '        b = " ; ".join(\n'
    '            f"{it[0]} " + "·".join(str(x) for x in it[1:])\n'
    '            for it in sp["b"])\n'
    '    elif S in (22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 35):\n'))

# 6. oral_line
R.append((
    '        32: "un item = une famille de 60 ; vise 8/8",\n    }[S]',
    '        32: "un item = une famille de 60 ; vise 8/8",\n'
    '        33: "carré : 4 côtés ; triangle : 3 ; cercle : 0 sommet",\n'
    '        34: "cube : 6 faces, 12 arêtes, 8 sommets",\n'
    '        35: "chaque réponse au boulier ; vise 8/8",\n    }[S]'))

# 7. OBJECTIFS
R.append((
    '         "L\'élève consolide le temps et passe l\'évaluation notée "\n'
    '         "/8."),\n}',
    '         "L\'élève consolide le temps et passe l\'évaluation notée "\n'
    '         "/8."),\n'
    '    33: ("Every pupil names flat shapes, counts sides and "\n'
    '         "vertices, and draws one symmetry line.",\n'
    '         "L\'élève nomme les figures planes, compte côtés et "\n'
    '         "sommets et trace un axe de symétrie."),\n'
    '    34: ("Every pupil counts faces, edges and vertices of solids "\n'
    '         "and reads a two-way table.",\n'
    '         "L\'élève compte faces, arêtes et sommets des solides et "\n'
    '         "lit un tableau à double entrée."),\n'
    '    35: ("Every pupil reviews the whole year and takes the final "\n'
    '         "scored assessment /8.",\n'
    '         "L\'élève révise toute l\'année et passe l\'évaluation "\n'
    '         "finale notée /8."),\n}'))

# 8. GESTE : entrées S33–35 avant `    19: dict`
R.append((
    '             l3="Geste : chaque item d\'évaluation se montre au "\n'
    '                "boulier."),\n'
    '    19: dict(',
    '             l3="Geste : les jours par 24, la semaine par 7 ; "\n'
    '                "durée = fin − départ."),\n'
    '    33: dict(vals=[(4, "carré : 4 côtés"),\n'
    '                   (3, "triangle : 3 côtés"),\n'
    '                   (0, "cercle : 0 sommet")],\n'
    '             chips=None,\n'
    '             l1="Les figures se comptent au boulier : une perle "\n'
    '                "par côté, par sommet.",\n'
    '             l2="Shapes are counted on the abacus: one bead per "\n'
    '                "side, per vertex.",\n'
    '             l3="Geste : tracer la figure en l\'air en comptant à "\n'
    '                "voix haute."),\n'
    '    34: dict(vals=[(6, "cube : 6 faces"),\n'
    '                   (12, "cube : 12 arêtes"),\n'
    '                   (8, "cube : 8 sommets")],\n'
    '             chips=None,\n'
    '             l1="Le solide se pose au boulier : faces, arêtes, "\n'
    '                "sommets, un par un.",\n'
    '             l2="The solid is set on the abacus: faces, edges, "\n'
    '                "vertices, one by one.",\n'
    '             l3="Geste : toucher chaque face du cube en "\n'
    '                "comptant."),\n'
    '    35: dict(vals=[(42, "6×7 : 42"),\n'
    '                   (200, "2 m : 200 cm"),\n'
    '                   (150, "rendu : 150")],\n'
    '             chips=["×7", "−350"],\n'
    '             l1="Bilan : chaque famille au boulier — tables, "\n'
    '                "conversions, monnaie.",\n'
    '             l2="Final check: every family on the abacus — "\n'
    '                "tables, conversions, money.",\n'
    '             l3="Geste : chaque réponse se montre au boulier "\n'
    '                "avant d\'écrire."),\n'
    '    19: dict('))

# 9. main()
R.append((
    "              25, 26, 27, 28, 29, 30, 31, 32):",
    "              25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35):"))

for a, b in R:
    n = s.count(a)
    assert n == 1, (n, a[:80])
    s = s.replace(a, b)
open(P, "w", encoding="utf-8").write(s)
print("patch OK,", len(R), "remplacements")
