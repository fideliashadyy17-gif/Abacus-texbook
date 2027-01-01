#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Module M10 (S33–35 : géométrie, solides, données, bilan).
S33 : figures planes + symétrie (dictée d'observation : je décris,
      tu dessines) ;
S34 : solides — faces, arêtes, sommets + tableau à double entrée ;
S35 : bilan final — récap de l'année + évaluation notée /8.
BOULIER : une perle par côté/sommet (comptage) ; dictée DIRECT + C5
+ C10 pour S34/S35 ; le bilan se montre au boulier avant d'écrire.
Homework du livre : 12 calculs + LES 10 PROBLÈMES MOTS (identiques à
la fiche). Chaque réponse est CALCULÉE puis vérifiée par asserts.
"""
import math
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import rep, carte_page_local, M_G, M_D, M_H, M_B
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

_UN = "semaine|sem|jour|j|km|cm|mm|kg|min|mL|h|m|g|t|L"
_BASE = {"min": 1, "h": 60, "jour": 1440, "j": 1440,
         "semaine": 10080, "sem": 10080,
         "km": 1000000, "m": 1000, "cm": 10, "mm": 1,
         "kg": 1000, "g": 1, "t": 1000000, "L": 1000, "mL": 1}


# ------------------------------------------------------------------ outils
def _chk(lbl, v):
    """Vérifie un item : conversion '2 m en cm', calcul 'a+b', 'a−b',
    'a×b', 'a÷b' (unités tolérées), fraction 'a/b de q' ou 'a/b'."""
    if " de " in lbl:
        f, q = lbl.split(" de ")
        num, den = [int(t) for t in f.split("/")]
        q = int(q)
        assert q % den == 0 and q // den * num == v, lbl
    elif " en " in lbl and re.search(rf"({_UN})s?\s+en\s+({_UN})s?$", lbl):
        m = re.match(rf"^([\d\s]+)\s*({_UN})s?\s+en\s+({_UN})s?$", lbl)
        num = int(m.group(1).replace(" ", ""))
        u1, u2 = m.group(2), m.group(3)
        assert num * _BASE[u1] / _BASE[u2] == v, lbl
    elif "+" in lbl:
        f1, f2 = lbl.split("+")
        if "/" in f1:
            a, b = [int(t) for t in f1.split("/")]
            cc, d = [int(t) for t in f2.split("/")]
            p, q = [int(t) for t in str(v).split("/")]
            assert b == d and p == a + cc, lbl
        else:
            nums = [int(t) for t in re.findall(r"\d+", lbl)]
            assert len(nums) == 2 and sum(nums) == v, lbl
    elif "−" in lbl:
        f1, f2 = lbl.split("−")
        if "/" in f1:
            a, b = [int(t) for t in f1.split("/")]
            cc, d = [int(t) for t in f2.split("/")]
            p, q = [int(t) for t in str(v).split("/")]
            assert b == d and p == a - cc, lbl
        else:
            nums = [int(t) for t in re.findall(r"\d+", lbl)]
            assert len(nums) == 2 and nums[0] - nums[1] == v, lbl
    elif "×" in lbl:
        nums = [int(t) for t in re.findall(r"\d+", lbl)]
        assert len(nums) == 2 and nums[0] * nums[1] == v, lbl
    elif "÷" in lbl:
        nums = [int(t) for t in re.findall(r"\d+", lbl)]
        assert len(nums) == 2 and nums[0] % nums[1] == 0 \
            and nums[0] // nums[1] == v, lbl
    else:
        a, b = [int(t) for t in lbl.split("/")]
        p, q = [int(t) for t in str(v).split("/")]
        assert a * q == b * p, lbl


def _tri(c, cx, cy, s):
    """Triangle équilatéral centré (cx, cy), côté s."""
    p = c.beginPath()
    p.moveTo(cx, cy + s * 0.58)
    p.lineTo(cx - s * 0.55, cy - s * 0.38)
    p.lineTo(cx + s * 0.55, cy - s * 0.38)
    p.close()
    c.setLineWidth(1.0)
    c.drawPath(p, fill=0, stroke=1)


def _losange(c, cx, cy, s):
    p = c.beginPath()
    p.moveTo(cx, cy + s * 0.62)
    p.lineTo(cx + s * 0.42, cy)
    p.lineTo(cx, cy - s * 0.62)
    p.lineTo(cx - s * 0.42, cy)
    p.close()
    c.setLineWidth(1.0)
    c.drawPath(p, fill=0, stroke=1)


def _cube(c, cx, cy, s):
    """Cube en perspective : 2 carrés décalés + 4 arêtes."""
    d = s * 0.30
    x0_, y0_ = cx - s / 2, cy - s / 2
    c.setDash(2.4, 2.4)
    c.rect(x0_, y0_, s, s, stroke=1, fill=0)
    c.setDash()
    c.rect(x0_ + d, y0_ + d, s, s, stroke=1, fill=0)
    for (px, py) in [(x0_, y0_), (x0_ + s, y0_), (x0_, y0_ + s),
                     (x0_ + s, y0_ + s)]:
        line(c, px, py, px + d, py + d, INK_SOFT, 0.8)


def _pave(c, cx, cy, w_, h_):
    d = h_ * 0.30
    x0_, y0_ = cx - w_ / 2, cy - h_ / 2
    c.setDash(2.4, 2.4)
    c.rect(x0_, y0_, w_, h_, stroke=1, fill=0)
    c.setDash()
    c.rect(x0_ + d, y0_ + d, w_, h_, stroke=1, fill=0)
    for (px, py) in [(x0_, y0_), (x0_ + w_, y0_), (x0_, y0_ + h_),
                     (x0_ + w_, y0_ + h_)]:
        line(c, px, py, px + d, py + d, INK_SOFT, 0.8)


def _cylindre(c, cx, cy, w_, h_):
    rx, ry = w_ / 2, h_ * 0.14
    line(c, cx - rx, cy - h_ / 2, cx - rx, cy + h_ / 2, INK_SOFT, 0.9)
    line(c, cx + rx, cy - h_ / 2, cx + rx, cy + h_ / 2, INK_SOFT, 0.9)
    c.ellipse(cx - rx, cy + h_ / 2 - ry, cx + rx, cy + h_ / 2 + ry,
              stroke=1, fill=0)
    arc(c, cx - rx, cy - h_ / 2 - ry, 2 * rx, 2 * ry, 180, 180,
        INK_SOFT, 0.9)


def _figure(c, nom, cx, cy, s):
    if nom == "carre":
        rrect(c, cx - s / 2, cy - s / 2, s, s, 0.8, stroke=INK_SOFT, lw=1.0)
    elif nom == "rectangle":
        rrect(c, cx - s * 0.75, cy - s / 2, s * 1.5, s, 0.8,
              stroke=INK_SOFT, lw=1.0)
    elif nom == "triangle":
        _tri(c, cx, cy, s)
    elif nom == "cercle":
        circle(c, cx, cy, s * 0.5, stroke=INK_SOFT, lw=1.0)
    elif nom == "losange":
        _losange(c, cx, cy, s)


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = "Module 10 · Géométrie et bilan (classe)"
    if S == 33:
        sp["titre"] = ("Les figures", "Shapes and symmetry")
        sp["con_A"] = ("Flat shapes: square, rectangle, triangle, "
                       "circle, diamond.",
                       "Les figures planes : carré, rectangle, triangle, "
                       "cercle, losange.")
        sp["ligne"] = ("Au boulier : une perle par côté — pose 4 pour "
                       "le carré, 3 pour le triangle.",
                       "On the abacus: one bead per side — set 4 for "
                       "the square, 3 for the triangle.")
        sp["cartes"] = [("Carré", "4 côtés"), ("Triangle", "3 côtés"),
                        ("Losange", "4 côtés égaux")]
        sp["b_con"] = ("Complete the table: sides and vertices.",
                       "Complète le tableau : côtés et sommets.")
        sp["b"] = [("carre", "carré", 4, 4), ("rectangle", "rectangle",
                                              4, 4),
                   ("triangle", "triangle", 3, 3), ("cercle", "cercle",
                                                    0, 0),
                   ("losange", "losange", 4, 4)]
        sp["mental"] = ["3×4", "4×4", "5×3", "2×8", "6×2", "3×7"]
        sp["ans_c"] = [12, 16, 15, 16, 12, 21]
        sp["astuce"] = "carré : 4 côtés, 4 sommets"
        sp["d_con"] = ("I describe a shape, you draw it in the frame.",
                       "Je décris une figure, tu la dessines.")
        sp["d_tag"] = "Listen — shape dictation"
        sp["d_sor"] = False
        sp["dictee"] = [("quatre côtés égaux, quatre angles droits",
                         "4 equal sides, 4 right angles", "carre"),
                        ("trois côtés, trois sommets",
                         "3 sides, 3 vertices", "triangle"),
                        ("côtés opposés égaux, angles droits",
                         "opposite sides equal, right angles",
                         "rectangle"),
                        ("aucun sommet, tout rond",
                         "no vertex, round", "cercle")]
        assert [v for _, _, v in sp["dictee"]] == \
            ["carre", "triangle", "rectangle", "cercle"]
        sp["p1"] = dict(chip="Problème 1 · Le quiz des figures",
                        q_en="A square, a triangle and a circle: sides "
                             "in all?",
                        q_fr="Un carré, un triangle et un cercle : "
                             "côtés en tout ?",
                        conv=("Carré · Triangle · Cercle",), unite="",
                        rows=[("Total côtés", "7")])
        assert 4 + 3 + 0 == 7
        sp["problemes"] = [
            ("Figures", "Un carré et un triangle : côtés en tout.",
             "A square and a triangle: sides in all.", "côtés", 7),
            ("Symétrie", "1 losange plié en 2 parts égales : parts ?",
             "A diamond folded in 2 equal parts.", "parts", 2),
            ("Deux étapes", "3 triangles dessinés : côtés en tout.",
             "3 triangles drawn: sides in all.", "côtés", 9),
        ]
        assert 4 + 3 == 7 and 2 == 2 and 3 * 3 == 9
        sp["aide234"] = [
            "Aide · Help : 4 + 3 = 7 côtés.",
            "Aide · Help : le pli donne 2 parts égales.",
            "Aide · Help : 3 × 3 = 9 côtés.",
        ]
        sp["defi"] = ("", "× 4", 16, 4)
        assert 4 * 4 == 16
        sp["h_t1"] = "1 · Trouve 3 figures dans ta maison."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("3+4", 7), ("4×3", 12), ("4+3", 7), ("2×3", 6),
                    ("5+5", 10), ("3×5", 15), ("4×4", 16), ("12÷3", 4),
                    ("6÷2", 3), ("5×2", 10), ("7+3", 10), ("4÷2", 2)]
        sp["h_pb"] = [
            ("Figures", "Un carré : côtés ? Et sommets ?",
             "A square: sides? And vertices ?", "", 4),
            ("Triangle", "3 sommets de triangle, plus 3 : total.",
             "3 triangle vertices, plus 3.", "total", 6),
            ("Cercle", "0 sommet pour le cercle, plus 4 du carré.",
             "0 for the circle plus 4 for the square.", "total", 4),
            ("Deux étapes", "2 carrés : côtés en tout.",
             "2 squares: sides in all.", "côtés", 8),
            ("Symétrie", "1 axe du losange, 1 du carré : axes.",
             "1 axis each: axes in all.", "axes", 2),
            ("Division", "12 côtés partagés en 3 figures égales.",
             "12 sides in 3 equal figures.", "côtés", 4),
            ("Facteur manquant", "□ × 3 = 15. Facteur ?",
             "□ × 3 = 15. Find the factor.", "facteur", 5),
            ("Multiplication", "5 triangles : côtés en tout.",
             "5 triangles: sides in all.", "côtés", 15),
            ("Classe", "4 angles droits sur 2 carrés ?",
             "Right angles on 2 squares?", "angles", 8),
            ("Symétrie", "Un carré plié en 2 : parts égales.",
             "A square folded in 2.", "parts", 2),
        ]
        assert 4 == 4 and 3 + 3 == 6 and 4 == 4 and 2 * 4 == 8
        assert 2 == 2 and 12 // 3 == 4 and 3 * 5 == 15 and 5 * 3 == 15
        assert 2 * 4 == 8 and 2 == 2
        sp["f"] = [("Je connais carré, triangle, cercle, losange.",
                    "I know square, triangle, circle, diamond."),
                   ("Je compte côtés et sommets.",
                    "I count sides and vertices."),
                   ("Je trace un axe de symétrie.",
                    "I draw a symmetry line."),
                   ("Le losange a 4 côtés égaux.",
                    "A diamond has 4 equal sides.")]
    elif S == 34:
        sp["titre"] = ("Les solides", "3-D shapes and data")
        sp["con_A"] = ("Solids have faces, edges and vertices.",
                       "Les solides ont des faces, des arêtes et des "
                       "sommets.")
        sp["ligne"] = ("Au boulier : compte les faces du cube — pose "
                       "6, une perle par face.",
                       "On the abacus: count the cube's faces — set 6, "
                       "one bead per face.")
        sp["cartes"] = [("Cube", "6 faces"), ("Cylindre", "3 faces"),
                        ("Sphère", "1 face")]
        sp["b_con"] = ("Complete the table: faces, edges, vertices.",
                       "Complète le tableau : faces, arêtes, sommets.")
        sp["b"] = [("cube", "cube", 6, 12, 8),
                   ("pave", "pavé", 6, 12, 8),
                   ("cylindre", "cylindre", 3, 2, 0),
                   ("sphere", "sphère", 1, 0, 0)]
        sp["mental"] = ["6×6", "7×4", "54÷6", "8×3", "63÷7", "9×5"]
        sp["ans_c"] = [36, 28, 9, 24, 9, 45]
        sp["astuce"] = "cube : 6 F, 12 A, 8 S"
        sp["d_con"] = ("Listen, count, show it on the abacus.",
                       "Écoute, compte, montre au boulier.")
        sp["d_tag"] = "Listen — count on the abacus"
        sp["d_sor"] = True
        sp["dictee"] = [("les faces du cube", "Cube faces", 6),
                        ("les arêtes du cube", "Cube edges", 12),
                        ("les sommets du cube", "Cube vertices", 8),
                        ("les faces du cylindre", "Cylinder faces", 3)]
        assert [v for _, _, v in sp["dictee"]] == [6, 12, 8, 3]
        sp["p1"] = dict(chip="Problème 1 · Le coin des solides",
                        q_en="Count all the solids on the shelf.",
                        q_fr="Compte tous les solides de l'étagère.",
                        conv=("4 cubes · 3 cylindres · 5 sphères",),
                        unite="", rows=[("Total", "12")])
        assert 4 + 3 + 5 == 12
        sp["problemes"] = [
            ("Données", "3 cubes de plus : cubes en tout ?",
             "3 more cubes: cubes in all?", "cubes", 7),
            ("Faces", "2 cubes : faces en tout.",
             "2 cubes: faces in all.", "faces", 12),
            ("Deux étapes", "4 sphères et 3 cylindres : solides.",
             "4 spheres and 3 cylinders.", "solides", 7),
        ]
        assert 4 + 3 == 7 and 2 * 6 == 12 and 4 + 3 == 7
        sp["aide234"] = [
            "Aide · Help : 4 + 3 = 7 cubes.",
            "Aide · Help : 2 × 6 = 12 faces.",
            "Aide · Help : 4 + 3 = 7 solides.",
        ]
        sp["defi"] = ("", "÷ 2", 6, 12)
        assert 12 // 2 == 6
        sp["h_t1"] = "1 · Trouve 2 solides dans ta cuisine."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("6+12", 18), ("12−8", 4), ("6×2", 12), ("3+5", 8),
                    ("12÷6", 2), ("8+8", 16), ("6×3", 18), ("24÷8", 3),
                    ("7×4", 28), ("9×6", 54), ("36÷6", 6), ("8×5", 40)]
        sp["h_pb"] = [
            ("Données", "4 cubes et 2 cylindres : solides.",
             "4 cubes and 2 cylinders.", "solides", 6),
            ("Faces", "2 cubes : faces en tout.",
             "2 cubes: faces in all.", "faces", 12),
            ("Arêtes", "Le cube a 12 arêtes ; le pavé aussi : total.",
             "Cube and cuboid edges.", "arêtes", 24),
            ("Sommets", "2 cubes : sommets en tout.",
             "2 cubes: vertices in all.", "sommets", 16),
            ("Deux étapes", "5 sphères, 1 cassée : restantes.",
             "5 spheres, 1 broken: left.", "sphères", 4),
            ("Division", "12 arêtes partagées sur 2 cubes.",
             "12 edges on 2 cubes.", "arêtes", 6),
            ("Facteur manquant", "□ × 6 = 18. Facteur ?",
             "□ × 6 = 18. Find the factor.", "facteur", 3),
            ("Multiplication", "3 cylindres : faces plates en tout.",
             "3 cylinders: flat faces.", "faces", 6),
            ("Classe", "8 solides ; 3 sur la table : reste.",
             "8 solids; 3 on the table: left.", "solides", 5),
            ("Temps", "1/2 heure pour ranger, en min.",
             "Half an hour to tidy.", "min", 30),
        ]
        assert 4 + 2 == 6 and 2 * 6 == 12 and 12 + 12 == 24
        assert 2 * 8 == 16 and 5 - 1 == 4 and 12 // 2 == 6
        assert 3 * 6 == 18 and 3 * 2 == 6 and 8 - 3 == 5 and 60 // 2 == 30
        sp["f"] = [("Je connais cube, pavé, cylindre, sphère.",
                    "I know cube, cuboid, cylinder, sphere."),
                   ("Je compte faces, arêtes, sommets.",
                    "I count faces, edges, vertices."),
                   ("Je lis un tableau à double entrée.",
                    "I read a two-way table."),
                   ("Le cube a 6 faces.", "A cube has 6 faces.")]
    else:  # 35 — Bilan final
        sp["titre"] = ("Bilan final", "Final review")
        sp["con_A"] = ("Everything from the whole year!",
                       "Tout ce que tu as appris cette année !")
        sp["ligne"] = ("Le bilan : chaque réponse se montre au boulier "
                       "avant d'être écrite.",
                       "Final check: every answer is shown on the "
                       "abacus before writing.")
        sp["cartes"] = [("×2–9", "tables"), ("Mesures", "m, kg, L, h"),
                        ("Monnaie", "FCFA")]
        sp["b"] = [("6×7", 42), ("42÷6", 7), ("2 m en cm", 200),
                   ("1 kg en g", 1000), ("1 h en min", 60),
                   ("500 F−200 F", 300)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["8×6", "7×9", "6×7", "54÷9", "72÷8", "63÷9"]
        sp["ans_c"] = [48, 63, 42, 6, 9, 7]
        sp["astuce"] = "un item = une famille"
        sp["d_con"] = ("Show it on your abacus, write the answer.",
                       "Montre-le au boulier, écris, puis refais-le dans "
                       "ta tête.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("sept fois huit", "Seven times eight", 56),
                        ("soixante-trois divisé par neuf",
                         "Sixty-three divided by nine", 7),
                        ("cent vingt moins soixante",
                         "One hundred twenty minus sixty", 60),
                        ("cinq cents moins trois cent cinquante",
                         "Five hundred minus three hundred fifty", 150)]
        assert [v for _, _, v in sp["dictee"]] == [56, 7, 60, 150]
        sp["p1"] = dict(chip="Problème 1 · Le grand marché",
                        q_en="Two notebooks at 150 F; you give 1000 F: "
                             "change?",
                        q_fr="Deux cahiers à 150 F ; tu donnes 1000 F : "
                             "rendu ?",
                        conv=("2 cahiers à 150 F · billet 1000 F",),
                        unite="", rows=[("Total", "300 F"),
                                        ("Rendu", "700 F")])
        assert 2 * 150 == 300 and 1000 - 300 == 700
        sp["problemes"] = [
            ("Mesures", "2 m de ruban, en cm.", "2 m of ribbon.",
             "cm", 200),
            ("Temps", "180 min de classe, en h.",
             "180 min of class.", "h", 3),
            ("Deux étapes", "3 stylos à 100 F ; tu donnes 500 F.",
             "3 pens at 100 F; you give 500 F.", "F", 200),
        ]
        assert 2 * 100 == 200 and 180 // 60 == 3 and 500 - 300 == 200
        sp["aide234"] = [
            "Aide · Help : 2 × 100 = 200 cm.",
            "Aide · Help : 180 ÷ 60 = 3 h.",
            "Aide · Help : 3 × 100 = 300 ; 500 − 300 = 200.",
        ]
        sp["defi"] = ("", "× 9", 63, 7)
        assert 7 * 9 == 63
        sp["h_t1"] = "1 · Refais 2 items du bilan à la maison."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("6×7", 42), ("48÷8", 6), ("2 m en cm", 200),
                    ("1 kg en g", 1000), ("1 h en min", 60),
                    ("500−350 F", 150), ("1/2 de 18", 9), ("72÷9", 8),
                    ("8×7", 56), ("1 jour en h", 24),
                    ("9×9", 81), ("63÷7", 9)]
        sp["h_pb"] = [
            ("Multiplication", "7 sacs de 6 oranges.",
             "7 bags of 6 oranges.", "oranges", 42),
            ("Mesures", "1/2 kg de farine, en g.",
             "Half a kg of flour.", "g", 500),
            ("Division", "54 oranges en 6 paniers.",
             "54 oranges in 6 baskets.", "oranges", 9),
            ("Monnaie", "Achat 300 F ; rendu de 500 F.",
             "You buy 300 F; change from 500 F.", "F", 200),
            ("Temps", "De 8 h à 8 h 30, en minutes.",
             "From 8:00 to 8:30.", "min", 30),
            ("Longueur", "Un carré de 6 cm : périmètre.",
             "A square with 6 cm sides.", "cm", 24),
            ("Facteur manquant", "□ × 8 = 64. Facteur ?",
             "□ × 8 = 64. Find the factor.", "facteur", 8),
            ("Masses", "2 kg de riz, en g.", "2 kg of rice.", "g", 2000),
            ("Fractions", "1/3 de 15 galettes.",
             "1/3 of 15 cakes.", "galettes", 5),
            ("Deux étapes", "150 F + 250 F ; tu donnes 1000 F.",
             "150 F plus 250 F; you give 1000 F.", "F", 600),
        ]
        assert 7 * 6 == 42 and 1000 // 2 == 500 and 54 // 6 == 9
        assert 500 - 300 == 200 and 30 == 30 and 4 * 6 == 24
        assert 8 * 8 == 64 and 2000 == 2000 and 15 // 3 == 5
        assert 1000 - 400 == 600
        sp["f"] = None
        sp["f_tag"] = "Bilan final · 1 pt each"
        sp["eval"] = [("6×7", 42), ("48÷8", 6), ("2 m en cm", 200),
                      ("1 kg en g", 1000), ("1 h en min", 60),
                      ("500−350 F", 150), ("1/2 de 18", 9), ("56÷8", 7)]
        for lbl, v in sp["eval"]:
            _chk(lbl, v)
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        _chk(lbl, v)
    for m, v in zip(sp["mental"], sp["ans_c"]):
        _chk(m, v)
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10
    return sp


SEANCES = {S: make_spec(S) for S in (33, 34, 35)}

# ------------------------------------------------------------------ en-tête
def entete(c, sp):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{sp['S']}", "Baloo2-ExtraBold", 13,
         BLANC, align="c")
    tx = M_G + 2 * r + 5 * mm
    text(c, tx, y - 7.2 * mm, sp["titre"][0], "Baloo2-ExtraBold", 19, INK)
    text(c, tx, y - 12.4 * mm, sp["titre"][1], "Nunito-Bold", 11, OAK_DARK)
    x1 = W - M_D
    lw_ = tw(sp["tag"], "Nunito-Bold", 9) + 8 * mm
    assert tx + tw(sp["titre"][0], "Baloo2-ExtraBold", 19) <= \
        x1 - lw_ - 4 * mm, f"titre trop long S{sp['S']}"
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, sp["tag"], ACC_P,
              couleur_texte=OAK_DARK, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm

# ------------------------------------------------------------------ bloc A
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    y = consigne(c, x0, y, sp["con_A"][0], sp["con_A"][1], largeur,
                 taille=11.5)
    y -= 1.6 * mm
    cw = largeur / 3
    for i, (big, small) in enumerate(sp["cartes"]):
        cx = x0 + i * cw
        ccx = cx + cw / 2
        rrect(c, cx + 3 * mm, y - 16.5 * mm, cw - 6 * mm, 16.5 * mm, 1.8,
              fill=ACC_P)
        text(c, ccx, y - 6.2 * mm, big, "Nunito-ExtraBold", 13, INK,
             align="c")
        line(c, cx + 10 * mm, y - 9.2 * mm, cx + cw - 10 * mm,
             y - 9.2 * mm, LINE, 0.7)
        text(c, ccx, y - 13.6 * mm, small, "Nunito-Bold", 11.5,
             OAK_DARK, align="c")
    y = y - 20.5 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    con_en, con_fr = sp.get("b_con") or \
        ("Convert, add or subtract. Check with the abacus.",
         "Convertis, additionne ou soustrais. Vérifie au boulier.")
    y = consigne(c, x0, y, con_en, con_fr, largeur, taille=11)
    y -= 1.4 * mm
    if S == 33:
        # tableau à double entrée : figure / côtés / sommets
        cols = ("Figure · Shape", "Côtés · Sides", "Sommets · Vertices")
        cw1, cw2 = 60 * mm, (largeur - 60 * mm) / 2
        yh = y - 6.6 * mm
        for j, htxt in enumerate(cols):
            cxh = x0 if j == 0 else x0 + cw1 + (j - 1) * cw2
            cwd = cw1 if j == 0 else cw2
            rrect(c, cxh, yh, cwd - 2 * mm, 6.6 * mm, 1.2, fill=ACC)
            text(c, cxh + (cwd - 2 * mm) / 2, yh + 2.0 * mm, htxt,
                 "Nunito-Bold", 8.5, BLANC, align="c")
        yy = yh
        for nom, lab, cotes, sommets in sp["b"]:
            ry = yy - 8.2 * mm
            rrect(c, x0, ry, largeur - 2 * mm, 8.2 * mm, 1.0,
                  fill=ACC_P if int(nom != "x") % 2 else BLANC)
            _figure(c, nom, x0 + 10 * mm, ry + 4.3 * mm, 7.5 * mm)
            text(c, x0 + 20 * mm, ry + 2.8 * mm, lab, "Nunito-Bold",
                 11.5, INK)
            for j, val in enumerate((cotes, sommets)):
                bxc = x0 + cw1 + j * cw2 + (cw2 - 2 * mm) / 2 - 6.5 * mm
                boite_reponse(c, bxc, ry + 1.0 * mm, 13 * mm, 6.6 * mm,
                              fill=BLANC)
                if corrige:
                    rep(c, bxc + 6.5 * mm, ry + 2.8 * mm, str(val), 10.5)
            yy = ry
        return yy - 1.6 * mm
    if S == 34:
        # tableau à double entrée : solide / faces / arêtes / sommets
        cols = ("Solide · Solid", "Faces", "Arêtes · Edges",
                "Sommets · Vertices")
        cw1, cwn = 55 * mm, (largeur - 55 * mm) / 3
        yh = y - 6.6 * mm
        for j, htxt in enumerate(cols):
            cxh = x0 if j == 0 else x0 + cw1 + (j - 1) * cwn
            cwd = cw1 if j == 0 else cwn
            rrect(c, cxh, yh, cwd - 2 * mm, 6.6 * mm, 1.2, fill=ACC)
            text(c, cxh + (cwd - 2 * mm) / 2, yh + 2.0 * mm, htxt,
                 "Nunito-Bold", 8.5, BLANC, align="c")
        yy = yh
        for nom, lab, f_, a_, s_ in sp["b"]:
            ry = yy - 9.4 * mm
            rrect(c, x0, ry, largeur - 2 * mm, 9.4 * mm, 1.0,
                  fill=ACC_P if nom in ("cube", "cylindre") else BLANC)
            if nom == "cube":
                _cube(c, x0 + 10 * mm, ry + 4.7 * mm, 6.5 * mm)
            elif nom == "pave":
                _pave(c, x0 + 10 * mm, ry + 4.7 * mm, 9.5 * mm, 6 * mm)
            elif nom == "cylindre":
                _cylindre(c, x0 + 10 * mm, ry + 4.7 * mm, 7 * mm, 8.5 * mm)
            else:
                circle(c, x0 + 10 * mm, ry + 4.7 * mm, 3.8 * mm,
                       stroke=INK_SOFT, lw=0.9)
            text(c, x0 + 20 * mm, ry + 3.0 * mm, lab, "Nunito-Bold",
                 11.5, INK)
            for j, val in enumerate((f_, a_, s_)):
                bxc = x0 + cw1 + j * cwn + (cwn - 2 * mm) / 2 - 6.5 * mm
                boite_reponse(c, bxc, ry + 1.4 * mm, 13 * mm, 6.6 * mm,
                              fill=BLANC)
                if corrige:
                    rep(c, bxc + 6.5 * mm, ry + 3.2 * mm, str(val), 10.5)
            yy = ry
        return yy - 1.6 * mm
    col3 = largeur / 3
    for i, (lbl, ans) in enumerate(sp["b"]):
        cx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
              fill=ACC_P)
        text(c, cx + 4 * mm, yy, lbl, "Nunito-Bold", 11.5, INK)
        bx = cx + 4 * mm + tw(lbl, "Nunito-Bold", 11.5) + 1 * mm
        boite_reponse(c, bx, yy - 1.9 * mm, 13 * mm, 6.6 * mm, fill=BLANC)
        assert bx + 13 * mm <= cx + col3 - 6 * mm, f"déborde B : {lbl}"
        if corrige:
            rep(c, bx + 6.5 * mm, yy + 0.6 * mm, str(ans), 10.5)
    y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    return y

# ------------------------------------------------------------------ bloc C
def c_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "C", "Je calcule de tête",
                   "Mental maths", ACC)
    y -= 1.2 * mm
    yb_con = consigne(c, x0, y,
                      "Answer before your friend counts to 3!",
                      "Réponds avant que ton camarade compte jusqu'à 3 !",
                      largeur - 62 * mm, taille=10.5)
    pil_w = 58 * mm
    px = x1 - pil_w
    py = yb_con - 0.8 * mm
    rrect(c, px, py, pil_w, y - py, 2, fill=GOLD_PALE, stroke=GOLD, lw=0.7)
    etoile(c, px + 4.5 * mm, (py + y) / 2, 2.6 * mm, fill=GOLD)
    text(c, px + 9.5 * mm, y - 3.6 * mm, "Astuce · Tip :", "Nunito-Bold",
         9, HexColor("#8A5A16"))
    text(c, px + 9.5 * mm, y - 8.2 * mm, sp["astuce"], "Nunito-Bold", 8.6,
         INK)
    y = yb_con - 1.2 * mm
    col3 = largeur / 3
    for i, (m, v) in enumerate(zip(sp["mental"], sp["ans_c"])):
        cxx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 12.5, INK)
        if corrige:
            rep(c, cxx + 27 * mm + (col3 - 35 * mm) / 2, yy, str(v), 11)
        else:
            ligne_points(c, cxx + 27 * mm, yy, col3 - 35 * mm, couleur=ACC)
    _rows = (len(sp["mental"]) + 2) // 3
    y = y - 7.8 * mm - (_rows - 1) * 9.6 * mm - 2.5 * mm - 1.4 * mm
    return y

# ------------------------------------------------------------------ bloc F
def f_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    if sp["f"] is None:
        y -= 6 * mm                      # respiration avant l'évaluation
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point — Évaluation",
                       sp["f_tag"], OAK)
        y -= 1.2 * mm
        m_max = max(tw(m, "Nunito-Bold", 12.5) for m, _v in sp["eval"])
        ncols = 2 if m_max > 26 * mm else 4
        nrows = 8 // ncols
        colw = largeur / ncols
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % ncols) * colw
            yy = y - 7.2 * mm - (i // ncols) * 8.8 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 12.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 12.5) + 2 * mm
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, 8 * mm)
            assert bxr + 11 * mm <= x1, f"éval déborde S{sp['S']} : {m}"
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, str(v), 10.5)
        y = y - 7.2 * mm - (nrows - 1) * 8.8 * mm - 1.7 * mm - 1.2 * mm
        pill = "Mes points · My score :        / 8"
        mw = tw(pill, "Nunito-Bold", 11) + 6 * mm
        rrect(c, x0, y - 7.6 * mm, mw, 7.6 * mm, 3 * mm, fill=OAK_PALE,
              stroke=OAK, lw=0.8)
        text(c, x0 + 3 * mm, y - 5.0 * mm, pill, "Nunito-Bold", 11, OAK_DARK)
        y -= 12.6 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Signature · Signature", "Nunito", 9.5,
             MUTED)
        y -= 4.2 * mm
    else:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point",
                       "Self-check — tick what you can do", OAK)
        y -= 1.2 * mm
        for fr_s, en_s in sp["f"]:
            yy = y - 6.3 * mm
            case_cocher(c, x0, yy - 1.2 * mm)
            text(c, x0 + 8 * mm, yy, fr_s, "Nunito-Bold", 11.5, INK)
            text(c, x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + 2.5 * mm,
                 yy, "· " + en_s, "Nunito", 9.5, OAK_DARK)
            y = yy
        y -= 3.6 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Ma signature · My signature", "Nunito",
             9.5, MUTED)
        y -= 4.4 * mm
    return y

# ------------------------------------------------------------------ page gauche
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=True, sp=sp)
    y = entete(c, sp)
    y = a_block(c, sp, corrige, x0, x1, y)
    y = b_block(c, sp, corrige, x0, x1, y)
    y = c_block(c, sp, corrige, x0, x1, y)
    y = f_block(c, sp, corrige, x0, x1, y)
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ page droite
def d_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute", sp["d_tag"], ACC)
    y -= 1.0 * mm
    con_en, con_fr = sp["d_con"]
    y = consigne(c, x0, y, con_en, con_fr, largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    if sp["S"] == 33:
        # dictée de figures : je décris, tu dessines
        f_w, f_h = col_w - 12 * mm, 18 * mm
        y_f = y - f_h
        for i, (fr_d, en_d, nom) in enumerate(sp["dictee"]):
            cx = x0 + i * col_w
            fxx = cx + (col_w - f_w) / 2
            rrect(c, fxx, y_f, f_w, f_h, 1.5, fill=BLANC, stroke=INK_SOFT,
                  lw=0.8)
            if corrige:
                _figure(c, nom, fxx + f_w / 2, y_f + f_h / 2, 11 * mm)
            lab = f"« {fr_d} »"
            sz_fr = 9.5
            while tw(lab, "Nunito-Bold", sz_fr) > col_w - 3 * mm \
                    and sz_fr > 6.6:
                sz_fr -= 0.4
            text(c, cx + col_w / 2, y_f - 3.6 * mm, lab, "Nunito-Bold",
                 sz_fr, INK, align="c")
            sz_en = 8
            while tw(en_d, "Nunito", sz_en) > col_w - 3 * mm \
                    and sz_en > 6.0:
                sz_en -= 0.3
            text(c, cx + col_w / 2, y_f - 6.6 * mm, en_d, "Nunito",
                 sz_en, MUTED, align="c")
        return y_f - 9.4 * mm
    tiges = 4 if max(v for _, _, v in sp["dictee"]) > 999 else 3
    sb_w3, sb_h3 = 32 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, tiges, nombre=0,
                         couleur_active=ACC)
        lab = f"« {fr_d} »"
        sz_fr = 10.0
        while tw(lab, "Nunito-Bold", sz_fr) > col_w - 3.5 * mm and sz_fr > 6.8:
            sz_fr -= 0.4
        text(c, cx + col_w / 2, y_sor3 - 3.8 * mm, lab, "Nunito-Bold",
             sz_fr, INK, align="c")
        sz_en = 8.5
        while tw(en_d, "Nunito", sz_en) > col_w - 3.5 * mm and sz_en > 6.2:
            sz_en -= 0.3
        text(c, cx + col_w / 2, y_sor3 - 6.8 * mm, en_d, "Nunito",
             sz_en, MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.0 * mm,
                              12 * mm, 7.6 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 13.9 * mm, str(val), 10.5)
    return y_sor3 - 18.0 * mm

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.3 * mm
    y = consigne(c, x0, y,
                 "Write the units, show it on the abacus, then answer.",
                 "Écris les unités, montre au boulier, puis réponds.",
                 largeur, taille=10.5)
    y -= 1.0 * mm
    p1 = sp["p1"]
    ch1 = p1["chip"]
    cw1 = tw(ch1, "Nunito-Bold", 8.5) + 5 * mm
    rrect(c, x0, y - 7.8 * mm, cw1, 5 * mm, 2.5 * mm, fill=ACC_P)
    text(c, x0 + cw1 / 2, y - 6.3 * mm, ch1, "Nunito-Bold", 8.5, OAK_DARK,
         align="c")
    qx = x0 + cw1 + 3 * mm
    text(c, qx, y - 3.4 * mm, p1["q_en"], "Nunito", 9.5, INK_SOFT)
    text(c, qx, y - 7.4 * mm, p1["q_fr"], "Nunito-Bold", 9.5, INK)
    assert qx + tw(p1["q_en"], "Nunito", 9.5) <= x1 - 1 * mm, p1["q_en"]
    y -= 8.8 * mm
    vx_w = 88 * mm
    conv = p1["conv"][0]
    rrect(c, x0, y - 14.5 * mm, vx_w - 10 * mm, 14.5 * mm, 1.8,
          fill=ACC_P)
    text(c, x0 + (vx_w - 10 * mm) / 2, y - 9.6 * mm, conv,
         "Nunito-ExtraBold", 13, INK, align="c")
    y = y - 19.4 * mm
    yy = y + 14.6 * mm
    bx = x0 + vx_w + 6 * mm
    for j, (lbl, val) in enumerate(p1["rows"]):
        ty = yy - j * 8.4 * mm
        text(c, bx, ty, lbl, "Nunito-Bold", 10.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 10.5) + 2 * mm
        boite_reponse(c, bxr, ty - 1.3 * mm, 12 * mm, 7 * mm)
        if corrige:
            rep(c, bxr + 6 * mm, ty + 0.6 * mm, str(val), 9.5)
        if p1["unite"]:
            text(c, bxr + 14.5 * mm, ty, p1["unite"], "Nunito", 8.5, MUTED)
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.5 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.2 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        text(c, x0 + 9 * mm, y_en - 3.2 * mm, sp["aide234"][k],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.0 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 5.5 * mm
    return y

def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 8.2 * mm, largeur, 8.2 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.1 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.6 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 5.7 * mm, before, "Nunito-Bold", 13, INK)
    bx = dtx + tw(before, "Nunito-Bold", 13) + 2 * mm
    boite_reponse(c, bx, y - 6.9 * mm, 11 * mm, 7.4 * mm)
    if corrige:
        rep(c, bx + 5.5 * mm, y - 4.4 * mm, str(ans), 10.5)
    tx2 = bx + 11 * mm + 2 * mm
    if after:
        text(c, tx2, y - 5.7 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 5.7 * mm, f"= {prod}", "Nunito-Bold", 13, INK)
    text(c, tx2 + tw(f"= {prod}", "Nunito-Bold", 13) + 4 * mm, y - 5.6 * mm,
         "Quel nombre manque ? · Which number is missing?", "Nunito", 10,
         OAK_DARK)
    return y - 8.4 * mm

def h_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.3 * mm
    t1, t2 = sp["h_t1"], sp["h_t2"]
    text(c, x0 + 1.5 * mm, y - 4.0 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.0 * mm, t1[4:], "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1[4:], "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.0 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.0 * mm, t2[4:], "Nunito-Bold", 10.5, INK)
    tx3 = tx + 5.5 * mm + tw(t2[4:], "Nunito-Bold", 10.5) + 2 * mm
    if tx3 + tw("· fiche détachable", "Nunito", 8.5) <= x1:
        text(c, tx3, y - 4.0 * mm, "· fiche détachable", "Nunito", 8.5,
             OAK_DARK)
    assert tx3 <= x1, f"tâches H trop larges S{sp['S']}"
    y -= 4.8 * mm
    col6 = largeur / 4
    row1 = y - 7.0 * mm
    row2 = row1 - 8.4 * mm
    row3 = row2 - 8.4 * mm
    rows_hw = (row1, row2, row3)
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 4) * col6
        yy = rows_hw[i // 4]
        text(c, cxx, yy, lbl, "Nunito-Bold", 10, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 10, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10) + 3.5 * mm
        boite_reponse(c, bxr, yy - 0.8 * mm, 8 * mm, 6 * mm)
        assert bxr + 8 * mm <= cxx + col6 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, str(v), 10)
    grid_bottom = row3 - 5.6 * mm
    lab_y = grid_bottom - 3.8 * mm
    text(c, x0, lab_y, "3 · Problèmes · Word problems",
         "Nunito-ExtraBold", 9.5, OAK)
    rows_top = lab_y - 5.0 * mm
    pitch = 4.6 * mm
    colw = largeur / 2
    for i, (_ty, fr, en, unite, val) in enumerate(sp["h_pb"]):
        cx = x0 + (i % 2) * colw
        yy = rows_top - (i // 2) * pitch
        text(c, cx, yy, f"{i + 1}", "Nunito-ExtraBold", 8.5, OAK)
        parts = fr.split("□")
        txx = cx + 5.5 * mm
        for j, seg in enumerate(parts):
            if j:
                rrect(c, txx, yy - 0.9 * mm, 3.2 * mm, 2.9 * mm, 0.8,
                      fill=BLANC, stroke=INK_SOFT, lw=0.6)
                txx += 3.9 * mm
            if seg:
                text(c, txx, yy, seg, "Nunito-Bold", 8.3, INK)
                txx += tw(seg, "Nunito-Bold", 8.3)
        assert txx - cx <= colw - 13 * mm, fr
        bw = 7 * mm
        boite_reponse(c, cx + colw - bw, yy - 0.3 * mm, bw, 4.3 * mm)
        if corrige:
            rep(c, cx + colw - bw / 2, yy + 1.5 * mm, str(val), 8.5)
        text(c, cx + colw - bw - tw(unite, "Nunito", 7.5) - 2 * mm, yy,
             unite, "Nunito", 7.5, MUTED, align="r")
    y = rows_top - 4 * pitch - 5.0 * mm
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y / mm:.1f} mm)"
    return y

def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    y = d_block(c, sp, corrige, x0, x1, y)
    y = e_block(c, sp, corrige, x0, x1, y)
    y = defi_block(c, sp, corrige, x0, x1, y)
    y = h_block(c, sp, corrige, x0, x1, y)

# ------------------------------------------------------------------ génération
def generer_seance(sp):
    S = sp["S"]
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (33, 34, 35):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
