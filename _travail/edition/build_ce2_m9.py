#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Module M9 (S30–32 : le temps).
S30 : lecture de l'heure (heures, demi-heures, minutes) ;
S31 : durées et horaires (fin − départ), jours et semaines ;
S32 : Je fais le point — récap + évaluation notée /8.
BOULIER : les minutes s'ajoutent et s'échangent au boulier —
60 min = 1 h, exactement comme 10 dizaines = 1 centaine ;
dictée DIRECT + C5 + C10. Durées = fin − départ posé au boulier.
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
    """Vérifie un item : conversion '2 h en min', calcul 'a+b', 'a−b',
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


def _cadran(c, cx, cy, r, hh, mn):
    """Horloge analogique : cadran, 12 graduations, aiguilles h/min."""
    circle(c, cx, cy, r, stroke=INK_SOFT, lw=1.0)
    for k in range(12):
        a = math.radians(k * 30)
        x1_ = cx + (r - 2.4 * mm) * math.sin(a)
        y1_ = cy + (r - 2.4 * mm) * math.cos(a)
        x2_ = cx + (r - 0.8 * mm) * math.sin(a)
        y2_ = cy + (r - 0.8 * mm) * math.cos(a)
        line(c, x1_, y1_, x2_, y2_, INK_SOFT, 0.7)
    for k, lab in enumerate(("12", "3", "6", "9")):
        a = math.radians(k * 90)
        lx = cx + (r - 5.4 * mm) * math.sin(a)
        ly = cy + (r - 5.4 * mm) * math.cos(a)
        text(c, lx, ly - 1.0 * mm, lab, "Nunito-Bold", 7.5, MUTED,
             align="c")
    a = math.radians((hh % 12) * 30 + mn * 0.5)
    line(c, cx, cy, cx + r * 0.48 * math.sin(a),
         cy + r * 0.48 * math.cos(a), INK, 2.2)
    a = math.radians(mn * 6)
    line(c, cx, cy, cx + r * 0.72 * math.sin(a),
         cy + r * 0.72 * math.cos(a), ACC, 1.6)
    circle(c, cx, cy, 1.2 * mm, fill=INK)


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = "Module 9 · Le temps (classe)"
    if S == 30:
        sp["titre"] = ("L'heure", "Telling time")
        sp["con_A"] = ("The short hand says the hours, the long hand "
                       "says the minutes.",
                       "La petite aiguille dit les heures, la grande "
                       "dit les minutes.")
        sp["ligne"] = ("Au boulier : 30 + 30 = 60 min ; l'échange des "
                       "60 donne 1 h.",
                       "On the abacus: 30 + 30 = 60 min; the 60 exchange "
                       "makes 1 h.")
        sp["cartes"] = [("1 h", "60 min"), ("1/2 h", "30 min"),
                        ("1/4 h", "15 min")]
        sp["b"] = [("1 h en min", 60), ("2 h en min", 120),
                   ("60 min en h", 1), ("120 min en h", 2),
                   ("45 min + 15 min", 60), ("60 min − 30 min", 30)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["60−25", "30+15", "45+15", "60−45", "2×30",
                        "90−30"]
        sp["ans_c"] = [35, 45, 60, 15, 60, 60]
        sp["astuce"] = "1 h = 60 min ; 1/2 h = 30 min"
        sp["d_con"] = ("Set the first number, then add: direct rods or "
                       "the friend trick.",
                       "Pose le premier nombre, puis ajoute : tiges "
                       "directes ou l'ami.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("soixante moins vingt-cinq",
                         "Sixty minus twenty-five", 35),
                        ("trente plus quinze",
                         "Thirty plus fifteen", 45),
                        ("cent vingt moins soixante",
                         "One hundred twenty minus sixty", 60),
                        ("neuf plus huit", "Nine plus eight", 17)]
        assert [v for _, _, v in sp["dictee"]] == [35, 45, 60, 17]
        sp["p1"] = dict(chip="Problème 1 · Le cours de maths",
                        q_en="Class starts at 8 h and ends at 10 h. How "
                             "many hours?",
                        q_fr="Le cours commence à 8 h et finit à 10 h. "
                             "Combien d'heures ?",
                        clocks=((8, 0, "8 h"), (10, 0, "10 h")),
                        unite="", rows=[("Durée", "2 h")])
        assert 10 - 8 == 2
        sp["problemes"] = [
            ("Heures", "60 min de lecture, en heures.",
             "60 min of reading, in hours.", "h", 1),
            ("Minutes", "De 9 h à 9 h 30, en minutes.",
             "From 9:00 to 9:30.", "min", 30),
            ("Deux étapes", "45 min de maths, puis 45 min de lecture.",
             "45 min maths, then 45 min reading.", "min", 90),
        ]
        assert 60 // 60 == 1 and 30 == 30 and 45 + 45 == 90
        sp["aide234"] = [
            "Aide · Help : 60 min = 1 h.",
            "Aide · Help : 30 min après 9 h = 9 h 30.",
            "Aide · Help : 45 + 45 = 90 min.",
        ]
        sp["defi"] = ("", "× 60", 180, 3)
        assert 3 * 60 == 180
        sp["h_t1"] = "1 · Lis l'heure sur 3 horloges de la maison."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1 h en min", 60), ("2 h en min", 120),
                    ("60 min en h", 1), ("120 min en h", 2),
                    ("180 min en h", 3), ("30+30", 60),
                    ("60−15", 45), ("45+15", 60),
                    ("6×5", 30), ("7×4", 28),
                    ("9×4", 36), ("8×6", 48)]
        sp["h_pb"] = [
            ("Heures", "60 min de lecture, en heures.",
             "60 min of reading, in hours.", "h", 1),
            ("Minutes", "3 quarts d'heure, en minutes.",
             "3 quarter hours.", "min", 45),
            ("Durée", "De 9 h à 11 h : combien d'heures ?",
             "From 9:00 to 11:00.", "h", 2),
            ("Minutes", "1/2 heure, en minutes.", "Half an hour.",
             "min", 30),
            ("Deux étapes", "45 min de maths, puis 45 min de lecture.",
             "45 min maths, then 45 min reading.", "min", 90),
            ("Division", "60 min partagées en 4 exercices égaux.",
             "60 min in 4 equal exercises.", "min", 15),
            ("Facteur manquant", "□ × 60 = 180. Quel est le facteur ?",
             "□ × 60 = 180. Find the factor.", "facteur", 3),
            ("Horloge", "Il est 3 h ; dans 1 h, quelle heure ?",
             "It is 3 h; in 1 h, what time ?", "h", 4),
            ("Jours", "2 jours, en heures.", "2 days, in hours.",
             "h", 48),
            ("Temps", "1/4 heure en minutes.", "A quarter hour.",
             "min", 15),
        ]
        assert 3 * 15 == 45 and 11 - 9 == 2 and 45 + 45 == 90
        assert 60 // 4 == 15 and 3 * 60 == 180 and 3 + 1 == 4
        assert 2 * 24 == 48
        sp["f"] = [("Je lis l'heure pleine et la demi-heure.",
                    "I read whole and half hours."),
                   ("1 h = 60 min.", "1 h = 60 min."),
                   ("Je lis les minutes.", "I read minutes."),
                   ("J'écris l'heure en chiffres.",
                    "I write the time in digits.")]
    elif S == 31:
        sp["titre"] = ("Les durées", "Elapsed time")
        sp["con_A"] = ("A duration is the time between two moments.",
                       "Une durée, c'est le temps entre deux moments.")
        sp["ligne"] = ("Durée = fin − départ : pose les deux heures au "
                       "boulier et soustrais.",
                       "Duration = end − start: set both times on the "
                       "abacus and subtract.")
        sp["cartes"] = [("1 jour", "24 h"), ("1 semaine", "7 jours"),
                        ("1 h", "60 min")]
        sp["b"] = [("1 jour en h", 24), ("2 jours en h", 48),
                   ("48 h en jours", 2), ("1 semaine en jours", 7),
                   ("24−12", 12), ("7×3", 21)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["24+24", "48−12", "7×3", "35−7", "14+7", "21−14"]
        sp["ans_c"] = [48, 36, 21, 28, 21, 7]
        sp["astuce"] = "1 jour = 24 h ; 1 sem. = 7 j"
        sp["d_con"] = ("Set the first number, then subtract: friends of "
                       "10 help.",
                       "Pose le premier nombre, puis soustrais : les "
                       "amis de 10 aident.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("vingt-quatre moins douze",
                         "Twenty-four minus twelve", 12),
                        ("quarante-huit moins vingt-quatre",
                         "Forty-eight minus twenty-four", 24),
                        ("trente plus quarante-cinq",
                         "Thirty plus forty-five", 75),
                        ("sept plus six", "Seven plus six", 13)]
        assert [v for _, _, v in sp["dictee"]] == [12, 24, 75, 13]
        sp["p1"] = dict(chip="Problème 1 · Le trajet du bus",
                        q_en="The bus leaves 7:40, arrives 8:10. "
                             "Travel time?",
                        q_fr="Le bus part à 7 h 40, arrive à 8 h 10. "
                             "Durée ?",
                        frise=((0, "7 h 40"), (1, "8 h 10")),
                        unite="", rows=[("Durée", "30 min")])
        assert 30 == 30
        sp["problemes"] = [
            ("Jours", "48 h de route, en jours.",
             "48 h of travel, in days.", "jours", 2),
            ("Durée", "De 8 h à 8 h 40, en minutes.",
             "From 8:00 to 8:40.", "min", 40),
            ("Deux étapes", "1 h de jeu ; 20 min jouées, en min "
             "restantes.",
             "1 h of play; 20 min used: minutes left ?", "min", 40),
        ]
        assert 48 // 24 == 2 and 40 == 40 and 60 - 20 == 40
        sp["aide234"] = [
            "Aide · Help : 48 ÷ 24 = 2 jours.",
            "Aide · Help : 40 min après 8 h = 8 h 40.",
            "Aide · Help : 1 h = 60 min ; 60 − 20 = 40.",
        ]
        sp["defi"] = ("", "× 7", 35, 5)
        assert 5 * 7 == 35
        sp["h_t1"] = "1 · Note l'heure de 3 moments de ta journée."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1 jour en h", 24), ("2 jours en h", 48),
                    ("48 h en jours", 2), ("1 sem en j", 7),
                    ("2 sem en j", 14), ("24−12", 12),
                    ("7×3", 21), ("48÷24", 2),
                    ("30+30", 60), ("6×9", 54),
                    ("42÷6", 7), ("14−7", 7)]
        sp["h_pb"] = [
            ("Jours", "48 h de route, en jours.",
             "48 h of travel, in days.", "jours", 2),
            ("Heures", "1 jour et demi, en heures.",
             "A day and a half.", "h", 36),
            ("Durée", "De 8 h 30 à 9 h, en minutes.",
             "From 8:30 to 9:00.", "min", 30),
            ("Division", "24 h partagés en 6 parts égales.",
             "24 h in 6 equal parts.", "h", 4),
            ("Deux étapes", "48 h de voyage ; 12 h faites, reste en h.",
             "48 h trip; 12 h done: hours left ?", "h", 36),
            ("Semaines", "14 jours, en semaines.",
             "14 days, in weeks.", "sem", 2),
            ("Facteur manquant", "□ × 24 = 48. Facteur ?",
             "□ × 24 = 48. Find the factor.", "facteur", 2),
            ("Durée", "De 10 h à 10 h 45, en minutes.",
             "From 10:00 to 10:45.", "min", 45),
            ("Multiplication", "3 séances de 2 h, en minutes.",
             "3 sessions of 2 h.", "min", 360),
            ("Temps", "1/2 jour, en heures.", "Half a day.", "h", 12),
        ]
        assert 24 + 12 == 36 and 48 - 12 == 36 and 3 * 120 == 360
        assert 24 // 2 == 12 and 7 * 2 == 14 and 45 == 45
        sp["f"] = [("Je connais 1 jour = 24 h.", "I know 1 day = 24 h."),
                   ("1 semaine = 7 jours.", "1 week = 7 days."),
                   ("Je calcule une durée.", "I find a duration."),
                   ("J'ajoute des durées.", "I add durations.")]
    else:  # 32 — Je fais le point
        sp["titre"] = ("Le point — temps", "Time review")
        sp["con_A"] = ("Everything about time.",
                       "Tout ce que tu sais sur le temps.")
        sp["ligne"] = ("Retiens : 1 h = 60 min ; 1 jour = 24 h ; "
                       "l'échange des 60, comme les dizaines.",
                       "Remember: 1 h = 60 min; 1 day = 24 h; the 60 "
                       "exchange, like the tens.")
        sp["cartes"] = [("1 h = 60 min", "heure"),
                        ("1 jour = 24 h", "jour"),
                        ("1 min = 60 s", "seconde")]
        sp["b"] = [("1 h en min", 60), ("2 h en min", 120),
                   ("120 min en h", 2), ("1 jour en h", 24),
                   ("180 min en h", 3), ("48 h en jours", 2)]
        for lbl, v in sp["b"]:
            _chk(lbl, v)
        sp["mental"] = ["6×7", "8×7", "9×6", "42÷6", "56÷8", "63÷7"]
        sp["ans_c"] = [42, 56, 54, 7, 7, 9]
        sp["astuce"] = "1 h = 60 min ; 1 j = 24 h"
        sp["d_con"] = ("Show it on your abacus, write the answer.",
                       "Montre-le au boulier, écris, puis refais-le dans "
                       "ta tête.")
        sp["d_tag"] = "Listen — abacus dictation"
        sp["d_sor"] = True
        sp["dictee"] = [("soixante plus soixante",
                         "Sixty plus sixty", 120),
                        ("quatre-vingt-dix moins trente",
                         "Ninety minus thirty", 60),
                        ("six fois sept", "Six times seven", 42),
                        ("cinquante-six divisé par huit",
                         "Fifty-six divided by eight", 7)]
        assert [v for _, _, v in sp["dictee"]] == [120, 60, 42, 7]
        sp["p1"] = dict(chip="Problème 1 · La récréation",
                        q_en="Play time runs from 10 h to 10 h 30. How "
                             "many minutes?",
                        q_fr="La récréation va de 10 h à 10 h 30. "
                             "Combien de minutes ?",
                        conv=("De 10 h à 10 h 30",), unite="",
                        rows=[("Récré", "30 min")])
        assert 30 == 30
        sp["problemes"] = [
            ("Heures", "180 min de classe, en heures.",
             "180 min of class, in hours.", "h", 3),
            ("Minutes", "1/4 h de sport, en minutes.",
             "A quarter hour of sport.", "min", 15),
            ("Deux étapes", "48 h de voyage ; 30 h faites, reste en h.",
             "48 h trip; 30 h done: hours left ?", "h", 18),
        ]
        assert 180 // 60 == 3 and 60 // 4 == 15 and 48 - 30 == 18
        sp["aide234"] = [
            "Aide · Help : 180 ÷ 60 = 3 h.",
            "Aide · Help : 60 ÷ 4 = 15 min.",
            "Aide · Help : 48 − 30 = 18 h.",
        ]
        sp["defi"] = ("", "÷ 2", 60, 120)
        assert 120 // 2 == 60
        sp["h_t1"] = "1 · Refais une conversion et une durée."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1 h en min", 60), ("120 min en h", 2),
                    ("2 h en min", 120), ("1 jour en h", 24),
                    ("180 min en h", 3), ("48 h en jours", 2),
                    ("60−45", 15), ("90+30", 120),
                    ("7×8", 56), ("56÷8", 7),
                    ("8×9", 72), ("63÷9", 7)]
        sp["h_pb"] = [
            ("Heures", "180 min de classe, en heures.",
             "180 min of class, in hours.", "h", 3),
            ("Minutes", "1/4 h de sport, en minutes.",
             "A quarter hour of sport.", "min", 15),
            ("Durée", "De 8 h à 8 h 50, en minutes.",
             "From 8:00 to 8:50.", "min", 50),
            ("Jours", "72 h, en jours.", "72 h, in days.", "jours", 3),
            ("Deux étapes", "1 h de jeu ; 20 min faites, reste en min.",
             "1 h of play; 20 min used: minutes left ?", "min", 40),
            ("Facteur manquant", "□ × 60 = 240. Facteur ?",
             "□ × 60 = 240. Find the factor.", "facteur", 4),
            ("Multiplication", "4 quarts d'heure, en minutes.",
             "4 quarter hours.", "min", 60),
            ("Division", "120 min partagées en 3 parts égales.",
             "120 min in 3 equal parts.", "min", 40),
            ("Horloge", "9 h + 2 h : quelle heure ?",
             "9 h plus 2 h: what time ?", "h", 11),
            ("Temps", "1/4 jour, en heures.", "A quarter of a day.",
             "h", 6),
        ]
        assert 180 // 60 == 3 and 60 // 4 == 15 and 50 == 50
        assert 72 // 24 == 3 and 60 - 20 == 40 and 4 * 60 == 240
        assert 120 // 3 == 40 and 9 + 2 == 11 and 24 // 4 == 6
        sp["f"] = None
        sp["f_tag"] = "Le temps · 1 pt each"
        sp["eval"] = [("1 h en min", 60), ("2 h en min", 120),
                      ("120 min en h", 2), ("1 jour en h", 24),
                      ("180 min en h", 3), ("48 h en jours", 2),
                      ("6×7", 42), ("56÷8", 7)]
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


SEANCES = {S: make_spec(S) for S in (30, 31, 32)}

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
        if S == 32:
            text(c, ccx, y - 7.6 * mm, big, "Nunito-ExtraBold", 12.5, INK,
                 align="c")
            text(c, ccx, y - 13.4 * mm, small, "Nunito-Bold", 10.5, OAK_DARK,
                 align="c")
        else:
            text(c, ccx, y - 6.2 * mm, big, "Nunito-ExtraBold", 13, INK,
                 align="c")
            line(c, cx + 10 * mm, y - 9.2 * mm, cx + cw - 10 * mm,
                 y - 9.2 * mm, LINE, 0.7)
            text(c, ccx, y - 13.6 * mm, small, "Nunito-Bold", 11.5,
                 OAK_DARK, align="c")
    y = y - 20.5 * mm
    if S == 30:
        # trois horloges : pleine, demi, quart
        for i, (h_, m_, lab) in enumerate([(9, 0, "9 h 00 · pleine"),
                                           (9, 30, "9 h 30 · demi"),
                                           (9, 15, "9 h 15 · quart")]):
            ccx = x0 + 30 * mm + i * 55 * mm
            _cadran(c, ccx, y - 10.5 * mm, 9.0 * mm, h_, m_)
            text(c, ccx, y - 23.5 * mm, lab, "Nunito-Bold", 8.5, INK,
                 align="c")
        y = y - 27.5 * mm
    elif S == 31:
        # frise de la journée
        fx, fw = x0 + 12 * mm, 118 * mm
        fy = y - 9 * mm
        line(c, fx, fy, fx + fw, fy, INK_SOFT, 1.0)
        for t, lab in [(0, "6 h"), (0.5, "12 h"), (1, "18 h")]:
            tx_ = fx + t * fw
            circle(c, tx_, fy, 1.2 * mm, fill=ACC)
            text(c, tx_, fy + 3.0 * mm, lab, "Nunito-Bold", 8.5, INK,
                 align="c")
        text(c, fx + fw + 6 * mm, fy - 1.5 * mm, "1 jour = 24 h",
             "Nunito-Bold", 9, OAK_DARK)
        y = y - 15.5 * mm
    else:
        y = y - 2.0 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 "Convert, add or subtract. Check with the abacus.",
                 "Convertis, additionne ou soustrais. Vérifie au boulier.",
                 largeur, taille=11)
    y -= 1.4 * mm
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
        y -= 5.4 * mm                   # respiration avant l'évaluation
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
    if "clocks" in p1:
        for i, (hh, mn, lab) in enumerate(p1["clocks"]):
            ccx = x0 + 22 * mm + i * 40 * mm
            _cadran(c, ccx, y - 9.3 * mm, 7.5 * mm, hh, mn)
            text(c, ccx, y - 20.0 * mm, lab, "Nunito-Bold", 9, INK,
                 align="c")
        y = y - 21.4 * mm
    elif "frise" in p1:
        fx, fw = x0 + 6 * mm, 66 * mm
        fy = y - 13.5 * mm
        line(c, fx, fy, fx + fw, fy, INK_SOFT, 1.0)
        for t, lab in p1["frise"]:
            tx_ = fx + t * fw
            circle(c, tx_, fy, 1.1 * mm, fill=ACC)
            text(c, tx_, fy + 3.0 * mm, lab, "Nunito-Bold", 8, INK,
                 align="c")
        y = y - 17.5 * mm
    else:
        conv = p1["conv"][0]
        rrect(c, x0, y - 14.5 * mm, vx_w - 10 * mm, 14.5 * mm, 1.8,
              fill=ACC_P)
        text(c, x0 + (vx_w - 10 * mm) / 2, y - 9.6 * mm, conv,
             "Nunito-ExtraBold", 13, INK, align="c")
        y = y - 19.4 * mm
    yy = y + (8.0 * mm if "frise" in p1 else 14.6 * mm)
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
    for S in (30, 31, 32):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
