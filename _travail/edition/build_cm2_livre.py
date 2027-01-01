#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CM2 — LIVRE COMPLET de l'élève : couverture + pages de garde
(titre, crédits, mode d'emploi, boulier) + sommaire 2 pages + les 35
séances (70 pages élève, pages 8–77) + quatrième de couverture (back
cover). Assemblage ReportLab + pymupdf, signets PDF (modules + séances).
La couverture réutilise build_cm2_cover.py (recadrée à 210×297, sans
repères de coupe). Sommaire construit depuis les SEANCES des 3 modules
scripts (titres et pages vérifiés par asserts). Niveau 7 (G6 / IB MYP 1) —
grands nombres 0-9999 (le million à l'oral), × posée 2×2, ÷ posée
avec reste, +/− grands, fractions d ≤ 12, mesures et FCFA, données.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_cm2_cover as cov
from build_cm2_m1m4 import SEANCES as SE_M1M4
from build_cm2_m5m8 import SEANCES as SE_M5M8
from build_cm2_m9m11 import SEANCES as SE_M9M11
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "CM2")
TMP = "/tmp/livre_cm2"
W, H = 210 * mm, 297 * mm
NIV = 7
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

# ---- données : toutes les séances de l'année, ordre et pages vérifiés
ALL = {}
for src in (SE_M1M4, SE_M5M8, SE_M9M11):
    ALL.update(src)
assert sorted(ALL) == list(range(1, 36))
for S, sp in ALL.items():
    assert sp["pages"] == (2 * S + 6, 2 * S + 7), S
    assert len(sp["titre"]) == 2 and sp["titre"][0], S

MODULES = [
    ("M1", "Passerelle à 4 tiges", "Bridge to 4 rods", (1, 2)),
    ("M2", "Grands nombres, vers le million",
     "Big numbers, towards one million", (3, 4, 5)),
    ("M3", "× posée (2 × 2)", "Written × (2 × 2)", (6, 7, 8)),
    ("M4", "÷ posée et reste", "Written ÷ and remainders",
     (9, 10, 11)),
    ("M5", "+ et − grands nombres", "Adding and subtracting big "
     "numbers", (12, 13, 14)),
    ("M6", "Fractions (d ≤ 12)", "Fractions (d ≤ 12)", (15, 16, 17)),
    ("M7", "Mesures et FCFA", "Measures and FCFA money",
     (18, 19, 20)),
    ("M8", "J'écoute 3-4 chiffres", "I listen: 3-4 digits",
     (21, 22, 23)),
    ("M9", "Problèmes 2-3 étapes", "2-3 step problems",
     (24, 25, 26)),
    ("M10", "Données : tableaux et graphiques",
     "Data: tables and graphs", (27, 28, 29)),
    ("M11", "Révision et bilans", "Review and assessments",
     (30, 31, 32, 33, 34, 35)),
]
# cohérence sommaire ↔ quatrième de couverture (pages des modules)
for mid, _fr, _en, sl in MODULES:
    p0 = ALL[sl[0]]["pages"][0]
    p1 = ALL[sl[-1]]["pages"][1]
    assert p1 - p0 + 1 == 2 * len(sl), (mid, p0, p1)

# ---- couverture : recadrée A4 exact, repères de coupe supprimés
cov.W, cov.H = W, H
cov.reglets = lambda *a, **k: None

FOOT = "Abacus · Livre de l'élève · G6 — AICB · Oak International School"


def pied_garde(c):
    line(c, 16 * mm, 15 * mm, W - 16 * mm, 15 * mm, LINE, 0.7)
    text(c, W / 2, 11.2 * mm, FOOT, "Nunito", 8, MUTED, align="c")


# ------------------------------------------------------------------ p2
def page_titre(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 4 * mm, W, 4 * mm, fill=OAK)
    rect(c, 0, H - 5.6 * mm, W, 1.6 * mm, fill=ACC)
    gw1, gw2, gh = 36 * mm, 52 * mm, 24 * mm
    gx = (W - gw1 - gw2 - 8 * mm) / 2
    cov.carte_logo(c, gx, H - 34 * mm, gw1, gh, cov.LOGO_AICB, pad=1.6)
    cov.carte_logo(c, gx + gw1 + 8 * mm, H - 34 * mm, gw2, gh,
                   cov.LOGO_OAK, pad=1.6)
    text(c, W / 2, H - 44 * mm,
         "ABACUS INTERNATIONAL CENTER OF BENIN · OAK INTERNATIONAL SCHOOL",
         "Nunito-Bold", 8.2, OAK_DARK, align="c")
    text(c, W / 2, H - 68 * mm, "ABACUS", "Baloo2-ExtraBold", 50, INK,
         align="c")
    text(c, W / 2, H - 80 * mm, "Le boulier", "Nunito-ExtraBold", 24,
         OAK, align="c")
    bx, by, br = W / 2, H - 100 * mm, 13 * mm
    circle(c, bx, by, br, fill=ACC)
    circle(c, bx, by, br - 1.6 * mm, fill=None, stroke=BLANC, lw=1.2)
    text(c, bx, by - 4.6 * mm, "CM2", "Baloo2-ExtraBold", 17, BLANC,
         align="c")
    text(c, bx, by - 9.2 * mm, "GRADE 6", "Nunito-Bold", 6.5,
         HexColor("#E6EAF6"), align="c")
    text(c, W / 2, H - 124 * mm, "Livre de l'élève", "Nunito-Bold", 15,
         INK, align="c")
    text(c, W / 2, H - 130 * mm, "Student Practice Book",
         "Nunito-Bold", 13, OAK_DARK, align="c")
    # mini soroban de rappel (2 tiges : jusqu'à 99)
    dessiner_soroban(c, W / 2 - 34 * mm, H - 172 * mm, 68 * mm, 38 * mm,
                     4, nombre=2435, fleches=False)
    text(c, W / 2, H - 180 * mm,
         "2435 : 2 milliers, 4 centaines, 3 dizaines et 5 unités",
         "Nunito", 9, MUTED, align="c")
    text(c, W / 2, H - 190 * mm,
         "35 séances · 11 modules · 1 boulier", "Nunito-Bold", 10.5,
         ACC, align="c")
    cov.ruban_bas(c, W, H)
    cov.credits(c, W)


# ------------------------------------------------------------------ p3
def page_credits(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 30 * mm
    text(c, x0, y, "Crédits · Credits", "Baloo2-ExtraBold", 17, INK)
    line(c, x0, y - 5 * mm, x1, y - 5 * mm, ACC, 1.0)
    y -= 14 * mm
    h1 = 44 * mm
    rrect(c, x0, y - h1, largeur, h1, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    yb = y - 7 * mm
    text(c, x0 + 5 * mm, yb,
         "© 2027 Abacus International Center of Benin · Oak "
         "International School.", "Nunito-Bold", 10.5, INK)
    yb -= 6.4 * mm
    yb = para(c, x0 + 5 * mm, yb,
              "Tous droits réservés · All rights reserved. Aucune partie "
              "de ce livre ne peut être reproduite sans autorisation "
              "écrite · No part of this book may be reproduced without "
              "written permission.", "Nunito", 9.5, INK_SOFT,
              largeur - 10 * mm, 1.32)
    yb -= 6 * mm
    text(c, x0 + 5 * mm, yb, "Concepteur · Created by : "
         "M. Sadikou Moukoddim", "Nunito-Bold", 10.5, INK)
    yb -= 6.4 * mm
    text(c, x0 + 5 * mm, yb, "Méthode · Method : UCMAS — boulier 1:4 "
         "(soroban) et calcul mental anzan.", "Nunito", 9.5, INK_SOFT)
    yb -= 6.4 * mm
    text(c, x0 + 5 * mm, yb, "Polices · Fonts : Nunito, Baloo 2 · "
         "Maquette · Layout : ReportLab.", "Nunito", 9.5, INK_SOFT)
    y -= h1 + 9 * mm
    text(c, x0, y, "Références · References", "Baloo2-Bold", 13, INK)
    h2 = 22 * mm
    rrect(c, x0, y - h2, largeur, h2, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 5 * mm, y - 7 * mm,
         "FR (provisoire) : CM2 — adaptations pour "
         "la classe bilingue — en attente du programme béninois.",
         "Nunito", 9.2, INK_SOFT)
    text(c, x0 + 5 * mm, y - 12.4 * mm,
         "EN : international primary — Grade 6 / IB MYP 1, big numbers to "
         "one million (spoken), written ×2×2, division with "
         "remainders, fractions, measures, data.",
         "Nunito", 9.2, INK_SOFT)
    text(c, x0 + 5 * mm, y - 17.8 * mm,
         "Les corrigés et le guide pas à pas sont dans le manuel de "
         "l'enseignant · Step-by-step answers are in the teacher's "
         "guide.", "Nunito", 9.2, OAK_DARK)
    pied_garde(c)


# ------------------------------------------------------------------ p4
BLOCS = [
    ("A", "Je découvre", "Discover",
     "Le geste du boulier du jour", ACC),
    ("B", "Je m'entraîne", "Practise",
     "Calculs et problèmes vérifiés au boulier", ACC),
    ("C", "Je compte de tête", "Mental maths",
     "Réponds avant que ton camarade compte à 3 !", ACC),
    ("D", "J'écoute", "Listen",
     "La dictée au boulier", ACC),
    ("E", "Je résous", "Solve",
     "Des problèmes mots, étape par étape", ACC),
    ("F", "Je fais le point", "Self-check",
     "Je coche mes réussites — ou évaluation notée /8", OAK),
    ("★", "Défi", "Challenge",
     "Quel nombre manque ?", GOLD),
    ("H", "À la maison", "Homework",
     "La fiche à détacher : 8 calculs, 1 problème", OAK),
]


def page_utilisation(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 30 * mm
    text(c, x0, y, "Comment utiliser ce livre", "Baloo2-ExtraBold", 17,
         INK)
    text(c, x0, y - 6.6 * mm, "How to use this book", "Nunito-Bold",
         11, OAK_DARK)
    line(c, x0, y - 10.4 * mm, x1, y - 10.4 * mm, ACC, 1.0)
    y -= 18 * mm
    y = bilingue(c, x0, y,
                 "This book has 35 sessions — one double page each. "
                 "Every session starts with the abacus gesture, then "
                 "practise, mental maths, dictation and word problems.",
                 "Ce livre contient 35 séances — une double page chacune. "
                 "Chaque séance commence par le geste du boulier, puis "
                 "l'entraînement, le calcul de tête, la dictée et les "
                 "problèmes.", size_en=11, size_fr=11, maxw=largeur)
    y -= 4.5 * mm
    y = bilingue(c, x0, y,
                 "Twelve scored pages « Je fais le point » (out of 8) "
                 "help you measure your progress — one at the end of "
                 "each module, plus the two final check-ups.",
                 "Douze pages « Je fais le point » notées sur 8, une à "
                 "la fin de chaque module (et les deux bilans finaux), "
                 "t'aident à mesurer tes progrès.",
                 size_en=11, size_fr=11, maxw=largeur)
    y -= 6 * mm
    text(c, x0, y, "Les 8 blocs de chaque séance · The 8 blocks",
         "Baloo2-Bold", 13, INK)
    y -= 4 * mm
    cw = (largeur - 6 * mm) / 2
    ch = 15.5 * mm
    for i, (lettre, fr_n, en_n, desc, coul) in enumerate(BLOCS):
        cx = x0 + (i % 2) * (cw + 6 * mm)
        cy = y - 4 * mm - (i // 2) * (ch + 4 * mm)
        rrect(c, cx, cy - ch, cw, ch, 2.5, fill=BLANC, stroke=LINE,
              lw=0.7)
        if lettre == "★":
            etoile(c, cx + 7.5 * mm, cy - ch / 2, 3.4 * mm, fill=GOLD)
        else:
            circle(c, cx + 7.5 * mm, cy - ch / 2, 3.6 * mm, fill=coul)
            text(c, cx + 7.5 * mm, cy - ch / 2 - 1.5 * mm, lettre,
                 "Baloo2-ExtraBold", 10.5, BLANC, align="c")
        text(c, cx + 14 * mm, cy - 6.0 * mm, fr_n, "Nunito-ExtraBold",
             11.5, INK)
        text(c, cx + 14 * mm + tw(fr_n, "Nunito-ExtraBold", 11.5) + 2 * mm,
             cy - 6.0 * mm, "· " + en_n, "Nunito", 9, OAK_DARK)
        text(c, cx + 14 * mm, cy - 11.4 * mm, desc, "Nunito", 8.8,
             INK_SOFT)
    y = y - 4 * mm - 4 * (ch + 4 * mm)
    y -= 3 * mm
    y = bilingue(c, x0, y,
                 "Answers are in the teacher's guide — ask, check, and "
                 "show every number on the abacus.",
                 "Les réponses sont dans le manuel de l'enseignant — "
                 "demande, vérifie, et montre chaque nombre au boulier.",
                 size_en=10, size_fr=10, maxw=largeur)
    pied_garde(c)
    assert y > 22 * mm, f"utilisation : contenu trop bas ({y / mm:.1f} mm)"


# ------------------------------------------------------------------ p5
def page_boulier(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 30 * mm
    text(c, x0, y, "Ton boulier", "Baloo2-ExtraBold", 17, INK)
    text(c, x0, y - 6.6 * mm, "Your abacus", "Nunito-Bold", 11, OAK_DARK)
    line(c, x0, y - 10.4 * mm, x1, y - 10.4 * mm, ACC, 1.0)
    y -= 17 * mm
    # soroban géant à gauche (2 tiges : dizaines et unités)
    sb_w, sb_h = 96 * mm, 54 * mm
    dessiner_soroban(c, x0, y - sb_h, sb_w, sb_h, 4, nombre=2435,
                     fleches=True)
    text(c, x0 + sb_w / 2, y - sb_h - 5.5 * mm,
         "2435 : 2m, 4c, 3d, 5u — 2000 + 400 + 30 + 5", "Nunito-Bold",
         10, INK, align="c")
    text(c, x0 + sb_w / 2, y - sb_h - 10.5 * mm,
         "Lis les tiges de gauche à droite · Read the rods from the "
         "left", "Nunito", 8.8, MUTED, align="c")
    # légende à droite (4 puces)
    lx = x0 + sb_w + 10 * mm
    lw_ = x1 - lx
    leg = [
        ("La perle du ciel vaut 5", "The heaven bead is 5"),
        ("Les perles de la terre valent 1", "Earth beads are 1"),
        ("Quatre tiges : milliers, centaines, dizaines, unités",
         "Four rods: thousands, hundreds, tens, ones"),
        ("Les tiges pleines se lisent d'un seul regard",
         "Full rods are read at a glance"),
    ]
    yy = y - 2 * mm
    for fr_l, en_l in leg:
        puce(c, lx + 1.4 * mm, yy - 1.4 * mm, 1.4 * mm, ACC)
        yy = para(c, lx + 5 * mm, yy, fr_l, "Nunito-Bold", 10, INK,
                  lw_, 1.26)
        yy = para(c, lx + 5 * mm, yy - 0.4 * mm, en_l, "Nunito", 8.6,
                  MUTED, lw_, 1.26)
        yy -= 2.6 * mm
    # échange
    y = y - sb_h - 18 * mm
    hb = 33 * mm
    rrect(c, x0, y - hb, largeur, hb, 2.5, fill=ACC_P)
    text(c, x0 + 5 * mm, y - 6.6 * mm, "L'échange · The exchange",
         "Baloo2-Bold", 12.5, INK)
    dessiner_soroban(c, x0 + 5 * mm, y - hb + 2.5 * mm, 30 * mm,
                     15 * mm, 2, nombre=10, fleches=False)
    tx = x0 + 42 * mm
    text(c, tx, y - 15.4 * mm,
         "9 + 1 : la tige des unités est pleine — on échange !",
         "Nunito-Bold", 10, INK)
    text(c, tx, y - 20.6 * mm,
         "9 + 1: the ones rod is full — exchange ! 10 earth beads "
         "become 1 heaven bead on the next rod.",
         "Nunito", 9, OAK_DARK)
    text(c, tx, y - 26.6 * mm,
         "Comme 10 unités = 1 dizaine · Just like 10 ones = 1 ten, "
         "10 tens = 1 hundred.",
         "Nunito-SemiBold", 9.5, OAK_DARK)
    # amis
    y -= hb + 6 * mm
    ha = 20 * mm
    rrect(c, x0, y - ha, largeur, ha, 2.5, fill=BLANC, stroke=GOLD,
          lw=0.9)
    etoile(c, x0 + 8 * mm, y - ha / 2, 3.2 * mm, fill=GOLD)
    text(c, x0 + 15 * mm, y - 6.6 * mm,
         "Les amis de 5 et de 10 · Friends of 5 and 10",
         "Baloo2-Bold", 12.5, INK)
    text(c, x0 + 15 * mm, y - 12.6 * mm,
         "4+1 = 5, 8+2 = 10, 9+1 = 10 : l'ami se prend en retour et la "
         "dizaine part au voisin de gauche.",
         "Nunito-Bold", 10, INK)
    text(c, x0 + 15 * mm, y - 17.4 * mm,
         "Take the friend back, and the ten goes to the neighbour on "
         "the left.", "Nunito", 9, OAK_DARK)
    y -= ha + 6 * mm
    han = 30 * mm
    rrect(c, x0, y - han, largeur, han, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 5 * mm, y - 6.6 * mm,
         "Anzan : dans ta tête · Mental maths", "Baloo2-Bold", 12.5, INK)
    yb = para(c, x0 + 5 * mm, y - 12.4 * mm,
              "Le rituel de chaque séance : le boulier d'abord — montre, "
              "écris — puis cache-le et refais le calcul dans ta tête, "
              "les yeux fermés. L'image du boulier reste dans ta tête : "
              "c'est l'anzan.", "Nunito-Bold", 10, INK, largeur - 10 * mm,
              1.32)
    para(c, x0 + 5 * mm, yb - 1.6 * mm,
         "The ritual of every session: the abacus first — show it, "
         "write it — then hide it and redo the calculation in your "
         "head, eyes closed. The abacus picture stays in your mind: "
         "that is anzan.", "Nunito", 9, OAK_DARK, largeur - 10 * mm,
         1.32)
    pied_garde(c)
    assert y - han > 20 * mm, f"boulier : contenu trop bas ({y / mm:.1f} mm)"


# ------------------------------------------------------------------ p6-7
def page_sommaire(c, mods, titre_suite=False):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 28 * mm
    text(c, x0, y, "Sommaire" + (" (suite)" if titre_suite else ""),
         "Baloo2-ExtraBold", 17, INK)
    text(c, x0 + tw("Sommaire", "Baloo2-ExtraBold", 17) +
         (tw(" (suite)", "Baloo2-ExtraBold", 17) if titre_suite else 0)
         + 5 * mm, y, "Contents", "Nunito-Bold", 11, OAK_DARK)
    line(c, x0, y - 5.4 * mm, x1, y - 5.4 * mm, ACC, 1.0)
    y -= 11.5 * mm
    text(c, x0, y, "Une séance = une double page · One session = one "
         "spread · Fiches « À la maison » détachables · Homework "
         "sheets are detachable.", "Nunito", 8.8, MUTED)
    y -= 6 * mm
    for mid, mfr, men, sl in mods:
        p0 = ALL[sl[0]]["pages"][0]
        p1 = ALL[sl[-1]]["pages"][1]
        # en-tête de module
        ry = y - 7.4 * mm
        rrect(c, x0, ry, largeur, 7.4 * mm, 1.5, fill=ACC_P)
        rrect(c, x0 + 2 * mm, ry + 1.2 * mm, 11 * mm, 5.0 * mm, 2.5 * mm,
              fill=ACC)
        text(c, x0 + 7.5 * mm, ry + 2.4 * mm, mid, "Baloo2-ExtraBold",
             9.5, BLANC, align="c")
        text(c, x0 + 16 * mm, ry + 2.2 * mm, mfr, "Nunito-ExtraBold",
             11.5, INK)
        text(c, x0 + 16 * mm + tw(mfr, "Nunito-ExtraBold", 11.5) + 2.5 * mm,
             ry + 2.2 * mm, "· " + men, "Nunito", 8.8, MUTED)
        plab = f"pages {p0}–{p1}"
        pw = tw(plab, "Nunito-Bold", 8.5) + 5 * mm
        rrect(c, x1 - pw - 2 * mm, ry + 1.4 * mm, pw, 4.6 * mm, 2.3 * mm,
              fill=BLANC, stroke=ACC, lw=0.6)
        text(c, x1 - 2 * mm - pw / 2, ry + 2.5 * mm, plab,
             "Nunito-Bold", 8.5, OAK_DARK, align="c")
        y = ry - 2.0 * mm
        # rangées de séances
        for S in sl:
            ry2 = y - 6.2 * mm
            text(c, x0 + 2 * mm, ry2, f"S{S}", "Nunito-ExtraBold", 9.5,
                 ACC)
            tfr, ten = ALL[S]["titre"]
            text(c, x0 + 11 * mm, ry2, tfr, "Nunito-Bold", 10.5, INK)
            x_en = x0 + 11 * mm + tw(tfr, "Nunito-Bold", 10.5) + 2 * mm
            text(c, x_en, ry2, "· " + ten, "Nunito", 8.5, MUTED)
            x_dot = x_en + tw("· " + ten, "Nunito", 8.5) + 2.5 * mm
            c.setDash(0.7, 1.9)
            line(c, x_dot, ry2 + 0.8 * mm, x1 - 17 * mm, ry2 + 0.8 * mm,
                 LINE, 0.5)
            c.setDash()
            pages_s = f"{ALL[S]['pages'][0]}–{ALL[S]['pages'][1]}"
            text(c, x1, ry2, pages_s, "Nunito-Bold", 10, OAK_DARK,
                 align="r")
            assert x_dot < x1 - 19 * mm, f"sommaire S{S} trop long"
            y = ry2 - 0.9 * mm
        y -= 2.2 * mm
    pied_garde(c)
    assert y > 22 * mm, f"sommaire : contenu trop bas ({y / mm:.1f} mm)"


# ------------------------------------------------------------------ garde
def generer_garde(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CM2 · Livre de l'élève — pages de garde")
    c.setAuthor("Abacus International Center of Benin")
    cov._draw_recto(c)
    c.showPage()
    page_titre(c)
    c.showPage()
    page_credits(c)
    c.showPage()
    page_utilisation(c)
    c.showPage()
    page_boulier(c)
    c.showPage()
    page_sommaire(c, MODULES[:6])
    c.showPage()
    page_sommaire(c, MODULES[6:], titre_suite=True)
    c.showPage()
    c.save()


def generer_back(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CM2 · Quatrième de couverture · Back cover")
    c.setAuthor("Abacus International Center of Benin")
    cov._draw_verso(c)
    c.showPage()
    c.save()


# ------------------------------------------------------------------ assemblage
def assembler(out_path):
    import pymupdf
    doc = pymupdf.open()
    doc.insert_pdf(pymupdf.open(os.path.join(TMP, "garde.pdf")))
    for S in range(1, 36):
        doc.insert_pdf(pymupdf.open(os.path.join(
            OUT, f"CM2_S{S:02d}_eleve.pdf")))
    doc.insert_pdf(pymupdf.open(os.path.join(TMP, "back.pdf")))
    assert len(doc) == 78, len(doc)
    toc = [[1, "Couverture · Cover", 1],
           [1, "Page de titre · Title page", 2],
           [1, "Crédits · Credits", 3],
           [1, "Comment utiliser ce livre · How to use", 4],
           [1, "Ton boulier · Your abacus", 5],
           [1, "Sommaire · Contents", 6]]
    for mid, mfr, _men, sl in MODULES:
        toc.append([1, f"{mid} · {mfr}", ALL[sl[0]]["pages"][0]])
        for S in sl:
            toc.append([2, f"S{S} · {ALL[S]['titre'][0]}",
                        ALL[S]["pages"][0]])
    toc.append([1, "Quatrième de couverture · Back cover", 78])
    doc.set_toc(toc)
    doc.set_metadata({"title": "AICB · CM2 · Livre de l'élève complet · "
                      "Student Practice Book — Édition 2027-2028",
                      "author": "Abacus International Center of Benin",
                      "creator": "AICB — ReportLab + PyMuPDF"})
    doc.save(out_path, garbage=4, deflate=True)
    doc.close()


def main():
    os.makedirs(TMP, exist_ok=True)
    garde = os.path.join(TMP, "garde.pdf")
    back = os.path.join(TMP, "back.pdf")
    generer_garde(garde)
    print("-> garde (7 pages)")
    generer_back(back)
    print("-> back cover")
    out = os.path.join(OUT, "CM2_livre_complet.pdf")
    assembler(out)
    print("->", os.path.basename(out))


if __name__ == "__main__":
    main()
