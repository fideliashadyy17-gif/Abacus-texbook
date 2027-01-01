#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
4e — MANUEL DE L'ENSEIGNANT COMPLET : couverture + pages de garde
(titre, crédits, comment utiliser ce guide, le boulier en classe) +
sommaire 2 pages + les 35 doubles pages guide (70 pages, pages 8–77) +
quatrième de couverture (back cover). Assemblage ReportLab + pymupdf,
signets PDF (modules + séances).
La couverture réutilise build_4e_cover.py (recadrée 210×297, sans
repères de coupe) ; les données des séances et la pagination réutilisent
build_4e_livre.py (mêmes pages que le livre de l'élève : 2S+6, 2S+7).
Chaque séance insérée = 4e_Sxx_manuel.pdf (2 pages) : page 1 = guide
(objectif, geste, déroulé minuté, erreurs fréquentes), page 2 = pages
élève avec réponses en rouge. Niveau 10 (G9, IB MYP 4).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_4e_cover as cov
import build_4e_livre as liv
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "4e")
TMP = "/tmp/livre_4e_ens"
W, H = 210 * mm, 297 * mm
NIV = 10
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]

# données et modules réutilisés du livre de l'élève (pages identiques)
ALL = liv.ALL
MODULES = liv.MODULES

FOOT = "Abacus · Manuel de l'enseignant · 4e — AICB · Oak International School"

# ---- couverture : recadrée A4 exact, repères de coupe supprimés
cov.W, cov.H = W, H
cov.reglets = lambda *a, **k: None


def pied_garde(c):
    line(c, 16 * mm, 15 * mm, W - 16 * mm, 15 * mm, LINE, 0.7)
    text(c, W / 2, 11.2 * mm, FOOT, "Nunito", 8, MUTED, align="c")


# ------------------------------------------------------------------ p1
def _recto_ens(c):
    """Couverture enseignant : même scène, titre « Teacher's Guide »."""
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 4 * mm, W, 4 * mm, fill=OAK)
    rect(c, 0, H - 5.6 * mm, W, 1.6 * mm, fill=ACC)
    cov.carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm,
                   cov.LOGO_AICB, pad=1.6)
    cov.carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm,
                   24 * mm, cov.LOGO_OAK, pad=1.6)
    text(c, W / 2, H - 39 * mm,
         "ABACUS INTERNATIONAL CENTER OF BENIN · OAK INTERNATIONAL SCHOOL",
         "Nunito-Bold", 8.2, OAK_DARK, align="c")
    text(c, W / 2, H - 61 * mm, "ABACUS", "Baloo2-ExtraBold", 52, INK,
         align="c")
    text(c, W / 2, H - 73 * mm, "Le boulier", "Nunito-ExtraBold", 25,
         OAK, align="c")
    bx, by, br = W - 34 * mm, H - 66 * mm, 15 * mm
    circle(c, bx, by, br, fill=ACC)
    circle(c, bx, by, br - 1.6 * mm, fill=None, stroke=BLANC, lw=1.2)
    text(c, bx, by - 5.2 * mm, "4e", "Baloo2-ExtraBold", 19, BLANC,
         align="c")
    text(c, bx, by - 10.5 * mm, "GRADE 9", "Nunito-Bold", 6.5,
         HexColor("#DDF5EC"), align="c")
    text(c, W / 2 - 8 * mm, H - 83 * mm, "Teacher's Guide",
         "Nunito-Bold", 14.5, INK, align="c")
    text(c, W / 2 - 8 * mm, H - 89 * mm, "Manuel de l'enseignant",
         "Nunito-Bold", 14.5, OAK_DARK, align="c")
    cov.scene(c, 6 * mm, 24 * mm, W - 6 * mm, H - 98 * mm)
    cov.ruban_bas(c, W, H)
    cov.credits(c, W)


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
    text(c, bx, by - 4.6 * mm, "4e", "Baloo2-ExtraBold", 17, BLANC,
         align="c")
    text(c, bx, by - 9.2 * mm, "GRADE 9", "Nunito-Bold", 6.5,
         HexColor("#DDF5EC"), align="c")
    text(c, W / 2, H - 124 * mm, "Manuel de l'enseignant", "Nunito-Bold",
         15, INK, align="c")
    text(c, W / 2, H - 130 * mm, "Teacher's Guide", "Nunito-Bold", 13,
         OAK_DARK, align="c")
    # mini soroban de rappel (8 tiges : jusqu'aux dizaines de millions)
    dessiner_soroban(c, W / 2 - 34 * mm, H - 172 * mm, 68 * mm, 38 * mm,
                     8, nombre=34670370, fleches=False)
    text(c, W / 2, H - 180 * mm,
         "34 670 370 : 3 dizaines de millions, 4 millions, "
         "6 centaines de mille", "Nunito", 9, MUTED, align="c")
    text(c, W / 2, H - 190 * mm, "35 séances · 11 modules · 1 boulier",
         "Nunito-Bold", 10.5, ACC, align="c")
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
    h2 = 26 * mm
    rrect(c, x0, y - h2, largeur, h2, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 5 * mm, y - 7 * mm,
         "FR (provisoire) : collège 4e — adaptations du 22 octobre "
         "2024 (BO n°41 du 31 octobre 2024) — en attente du programme "
         "béninois.", "Nunito", 9.2, INK_SOFT)
    text(c, x0 + 5 * mm, y - 12.4 * mm,
         "EN : IB MYP 4 — Mathematics (Year 4).",
         "Nunito", 9.2, INK_SOFT)
    text(c, x0 + 5 * mm, y - 18.2 * mm,
         "Ce guide contient les corrigés en rouge, les déroulés "
         "minutés et les scripts de dictée.", "Nunito", 9.2, OAK_DARK)
    text(c, x0 + 5 * mm, y - 23 * mm,
         "Red answers, timed plans and dictation scripts are in this "
         "guide.", "Nunito", 9.2, OAK_DARK)
    pied_garde(c)


# ------------------------------------------------------------------ p4
BLOCS_ENS = [
    ("O", "Objectif", "Objective",
     "Le savoir-faire visé et le matériel", ACC),
    ("G", "Le geste du boulier", "The gesture",
     "Démonstration exacte : nombres et perles", ACC),
    ("P", "Déroulé de 45 min", "45-min plan",
     "Minutes et gestes de perles, bloc par bloc", ACC),
    ("X", "Erreurs fréquentes", "Common errors",
     "L'erreur typique et son remède", OAK),
]
DEROULE = [
    ("A", "Je découvre", "Discover", "8 min"),
    ("B", "Je m'entraîne", "Practise", "12 min"),
    ("C", "Je calcule de tête", "Mental maths", "6 min"),
    ("D", "J'écoute", "Listen", "9 min"),
    ("E", "Je résous", "Solve", "7 min"),
    ("F", "Je fais le point", "Self-check", "3 min"),
]


def page_utilisation(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 30 * mm
    text(c, x0, y, "Comment utiliser ce guide", "Baloo2-ExtraBold", 17,
         INK)
    text(c, x0, y - 6.6 * mm, "How to use this guide", "Nunito-Bold",
         11, OAK_DARK)
    line(c, x0, y - 10.4 * mm, x1, y - 10.4 * mm, ACC, 1.0)
    y -= 18 * mm
    y = bilingue(c, x0, y,
                 "Each session in this guide is two pages. The left page "
                 "prepares the lesson: objective, materials, the exact "
                 "abacus gesture, a timed 45-minute plan, and common "
                 "errors with fixes.",
                 "Chaque séance du guide tient sur deux pages. La page de "
                 "gauche prépare la leçon : objectif, matériel, geste du "
                 "boulier exact, déroulé minuté de 45 minutes et erreurs "
                 "fréquentes avec remèdes.",
                 size_en=11, size_fr=11, maxw=largeur)
    y -= 4.5 * mm
    y = bilingue(c, x0, y,
                 "The right page reproduces the pupil pages with answers "
                 "in red — correct every exercise at a glance.",
                 "La page de droite reproduit les pages de l'élève avec "
                 "les réponses en rouge — tout se corrige d'un coup "
                 "d'œil.",
                 size_en=11, size_fr=11, maxw=largeur)
    y -= 6 * mm
    text(c, x0, y, "Les 4 blocs de la page guide · The 4 guide blocks",
         "Baloo2-Bold", 13, INK)
    y -= 4 * mm
    cw = (largeur - 6 * mm) / 2
    ch = 15.5 * mm
    for i, (lettre, fr_n, en_n, desc, coul) in enumerate(BLOCS_ENS):
        cx = x0 + (i % 2) * (cw + 6 * mm)
        cy = y - 4 * mm - (i // 2) * (ch + 4 * mm)
        rrect(c, cx, cy - ch, cw, ch, 2.5, fill=BLANC, stroke=LINE,
              lw=0.7)
        circle(c, cx + 7.5 * mm, cy - ch / 2, 3.6 * mm, fill=coul)
        text(c, cx + 7.5 * mm, cy - ch / 2 - 1.5 * mm, lettre,
             "Baloo2-ExtraBold", 10.5, BLANC, align="c")
        w_nm = tw(fr_n, "Nunito-ExtraBold", 11.5) + \
            tw("· " + en_n, "Nunito", 9) + 2 * mm
        assert w_nm < cw - 15 * mm, f"carte {lettre} : nom trop long"
        assert tw(desc, "Nunito", 8.8) < cw - 15 * mm, \
            f"carte {lettre} : desc trop longue"
        text(c, cx + 14 * mm, cy - 6.0 * mm, fr_n, "Nunito-ExtraBold",
             11.5, INK)
        text(c, cx + 14 * mm + tw(fr_n, "Nunito-ExtraBold", 11.5) + 2 * mm,
             cy - 6.0 * mm, "· " + en_n, "Nunito", 9, OAK_DARK)
        text(c, cx + 14 * mm, cy - 11.4 * mm, desc, "Nunito", 8.8,
             INK_SOFT)
    y = y - 4 * mm - 2 * (ch + 4 * mm)
    y -= 4 * mm
    text(c, x0, y, "Le déroulé de 45 minutes · The 45-minute lesson plan",
         "Baloo2-Bold", 13, INK)
    y -= 4 * mm
    chw = (largeur - 2 * 4 * mm) / 3
    chh = 13 * mm
    for i, (l, fr_n, en_n, mins) in enumerate(DEROULE):
        cx = x0 + (i % 3) * (chw + 4 * mm)
        cy = y - 3 * mm - (i // 3) * (chh + 3.5 * mm)
        rrect(c, cx, cy - chh, chw, chh, 2.5, fill=BLANC, stroke=LINE,
              lw=0.7)
        circle(c, cx + 6.5 * mm, cy - chh / 2, 3.4 * mm, fill=ACC)
        text(c, cx + 6.5 * mm, cy - chh / 2 - 1.4 * mm, l,
             "Baloo2-ExtraBold", 10, BLANC, align="c")
        assert tw(fr_n, "Nunito-ExtraBold", 10) < chw - 14 * mm, \
            f"déroulé {l} : nom trop long"
        text(c, cx + 12 * mm, cy - 5.2 * mm, fr_n, "Nunito-ExtraBold",
             10, INK)
        text(c, cx + 12 * mm, cy - 10.0 * mm, "· " + en_n, "Nunito", 8,
             MUTED)
        assert tw(en_n, "Nunito", 8) + 14 * mm < chw - 2 * mm - \
            tw(mins, "Nunito-Bold", 9.5), f"déroulé {l} : ligne trop longue"
        text(c, cx + chw - 2 * mm, cy - 10.0 * mm, mins, "Nunito-Bold",
             9.5, OAK_DARK, align="r")
    y = y - 3 * mm - 2 * (chh + 3.5 * mm)
    y -= 4 * mm
    y = bilingue(c, x0, y,
                 "These minutes and the exact bead moves are printed on "
                 "every guide page.",
                 "Ces minutes et les gestes de perles exacts sont "
                 "imprimés sur chaque page du guide.",
                 size_en=10, size_fr=10, maxw=largeur)
    y -= 4 * mm
    y = bilingue(c, x0, y,
                 "During the dictation, read each item twice: pupils "
                 "show the number on the abacus, write it, then redo it "
                 "in their head. Answers are printed in red — correct "
                 "every exercise at a glance.",
                 "Pendant la dictée, lisez chaque item deux fois : les "
                 "élèves montrent le nombre au boulier, l'écrivent, puis "
                 "le refont dans leur tête. Les réponses sont en rouge — "
                 "corrigez d'un coup d'œil.",
                 size_en=10, size_fr=10, maxw=largeur)
    pied_garde(c)
    assert y > 22 * mm, f"utilisation : contenu trop bas ({y / mm:.1f} mm)"



# ------------------------------------------------------------------ p5 MYP
STRANDS = {
    "M1": ("Number — review of × and ÷, decimal complements",
           "Nombres — révision × et ÷, compléments décimaux", "A"),
    "M2": ("Number — thousandths: 0,125 and friends",
           "Nombres — millièmes : 0,125 et ses amis", "A"),
    "M3": ("Number — decimal × and ÷, comma steps",
           "Nombres — × et ÷ décimaux, crans de virgule", "A"),
    "M4": ("Number — order of operations, multi-step",
           "Nombres — priorités et multi-étapes", "A · B"),
    "M5": ("Number — powers of 10, numbers to 99 999 999",
           "Nombres — puissances de 10, jusqu'à 99 999 999",
           "A · B"),
    "M6": ("Number — fractions and decimal equivalents",
           "Nombres — fractions et équivalents décimaux", "A · B"),
    "M7": ("Algebra — hidden numbers, simple equations",
           "Algèbre — nombres cachés, équations simples", "B · C"),
    "M8": ("Processes — listening and anzan strategies",
           "Processus — écoute et calcul mental (anzan)", "C"),
    "M9": ("Number — complex decimal problems, 2–3 steps",
           "Nombres — problèmes décimaux complexes, 2–3 étapes",
           "D"),
    "M10": ("Number — FCFA money, data, percentages intro",
            "Nombres — monnaie FCFA, données, pourcentages", "D"),
    "M11": ("All strands — review and final check",
            "Toutes les branches — révision et bilan", "A–D"),
}


def page_myp(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 30 * mm
    text(c, x0, y, "Alignement IB MYP 4", "Baloo2-ExtraBold", 17, INK)
    text(c, x0, y - 6.6 * mm,
         "IB MYP 4 · Mathematics (Year 4) — 4e / Grade 9",
         "Nunito-Bold", 11, OAK_DARK)
    line(c, x0, y - 10.4 * mm, x1, y - 10.4 * mm, ACC, 1.0)
    y -= 18 * mm
    y = bilingue(c, x0, y,
                 "4e / Grade 9 is our IB MYP 4 year. Every exercise in "
                 "this book is printed in English and in French — the "
                 "English side follows MYP 4 wording, and the table "
                 "below shows where each module fits.",
                 "La 4e / Grade 9 est notre année IB MYP 4. Chaque "
                 "exercice du livre est imprimé en anglais et en "
                 "français — la version anglaise suit le vocabulaire "
                 "MYP 4, et le tableau ci-dessous montre où se place "
                 "chaque module.",
                 size_en=10.5, size_fr=10.5, maxw=largeur)
    y -= 3 * mm
    text(c, x0 + 13 * mm, y, "Module", "Nunito-Bold", 8.5, MUTED)
    text(c, x0 + 62 * mm, y, "Contenu MYP 4 · MYP 4 content",
         "Nunito-Bold", 8.5, MUTED)
    text(c, x1 - 2 * mm, y, "Critères", "Nunito-Bold", 8.5, MUTED,
         align="r")
    y -= 1.6 * mm
    row_h = 13.2 * mm
    for i, (mid, mfr, men, _sl) in enumerate(MODULES):
        ry = y - i * row_h
        if i % 2 == 0:
            rect(c, x0, ry - row_h, largeur, row_h, fill=ACC_P)
        rrect(c, x0 + 2 * mm, ry - row_h / 2 - 2.5 * mm, 9 * mm, 5 * mm,
              2.5 * mm, fill=ACC)
        text(c, x0 + 6.5 * mm, ry - row_h / 2 + 0.4 * mm, mid,
             "Baloo2-ExtraBold", 9, BLANC, align="c")
        strand_en, strand_fr, crit = STRANDS[mid]
        assert tw(mfr, "Nunito-Bold", 9.5) + \
            tw(" · " + men, "Nunito", 8) <= x1 - 13 * mm - 24 * mm \
            - x0, mid
        text(c, x0 + 13 * mm, ry - 4.2 * mm, mfr, "Nunito-Bold", 9.5,
             INK)
        text(c, x0 + 13 * mm + tw(mfr, "Nunito-Bold", 9.5) + 2 * mm,
             ry - 4.2 * mm, "· " + men, "Nunito", 8, MUTED)
        text(c, x0 + 62 * mm, ry - 8.0 * mm, strand_en, "Nunito", 8.2,
             INK_SOFT)
        text(c, x0 + 62 * mm, ry - 11.2 * mm, strand_fr, "Nunito", 8.2,
             OAK_DARK)
        pw = tw(crit, "Nunito-Bold", 8.5) + 6 * mm
        rrect(c, x1 - pw - 3 * mm, ry - row_h / 2 - 2.3 * mm, pw,
              4.6 * mm, 2.3 * mm, fill=BLANC, stroke=ACC, lw=0.6)
        text(c, x1 - 3 * mm - pw / 2, ry - row_h / 2 + 0.5 * mm, crit,
             "Nunito-Bold", 8.5, ACC, align="c")
    y = y - len(MODULES) * row_h - 4 * mm
    # critères d'évaluation MYP
    hb = 36 * mm
    rrect(c, x0, y - hb, largeur, hb, 2.5, fill=BLANC, stroke=GOLD,
          lw=0.9)
    etoile(c, x0 + 8 * mm, y - 6.2 * mm, 2.8 * mm, fill=GOLD)
    text(c, x0 + 14 * mm, y - 7.2 * mm,
         "Les 4 critères d'évaluation MYP · The 4 MYP assessment "
         "criteria", "Baloo2-Bold", 11.5, INK)
    crits = [
        ("A · Knowing and understanding", "Savoir et comprendre"),
        ("B · Investigating patterns", "Chercher des régularités"),
        ("C · Communicating", "Communiquer"),
        ("D · Applying in real-life contexts", "Appliquer au réel"),
    ]
    cw = (largeur - 8 * mm) / 2
    for j, (en_c, fr_c) in enumerate(crits):
        cx = x0 + 4 * mm + (j % 2) * (cw + 2 * mm)
        cy = y - 11.5 * mm - (j // 2) * 9.6 * mm
        circle(c, cx + 2.6 * mm, cy - 2.6 * mm, 2.6 * mm, fill=ACC)
        text(c, cx + 2.6 * mm, cy - 3.8 * mm, en_c[0],
             "Baloo2-ExtraBold", 9, BLANC, align="c")
        text(c, cx + 8 * mm, cy - 3.4 * mm, en_c, "Nunito-Bold", 8.6,
             INK)
        text(c, cx + 8 * mm, cy - 7.0 * mm, fr_c, "Nunito", 8, MUTED)
        right_c = x0 + 4 * mm + (j % 2) * (cw + 2 * mm) + cw
        assert cx + 8 * mm + tw(en_c, "Nunito-Bold", 8.6) <= right_c \
            + 2 * mm, en_c
    text(c, x0 + 14 * mm, y - hb + 3.4 * mm,
         "Les 12 pages « Je fais le point » (/8) nourrissent le "
         "critère A · The twelve /8 check-ups feed criterion A.",
         "Nunito", 8.6, OAK_DARK)
    pied_garde(c)
    assert y - hb > 20 * mm, f"MYP : contenu trop bas ({(y - hb) / mm:.1f} mm)"


# ------------------------------------------------------------------ p5
def page_boulier(c):
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 30 * mm
    text(c, x0, y, "Le boulier en classe", "Baloo2-ExtraBold", 17, INK)
    text(c, x0, y - 6.6 * mm, "The abacus in class", "Nunito-Bold", 11,
         OAK_DARK)
    line(c, x0, y - 10.4 * mm, x1, y - 10.4 * mm, ACC, 1.0)
    y -= 17 * mm
    # soroban géant à gauche (8 tiges)
    sb_w, sb_h = 96 * mm, 54 * mm
    dessiner_soroban(c, x0, y - sb_h, sb_w, sb_h, 8, nombre=34670370,
                     fleches=True)
    text(c, x0 + sb_w / 2, y - sb_h - 5.5 * mm,
         "34 670 370 : 3 dizaines de millions, 4 millions, "
         "6 centaines de mille", "Nunito-Bold", 10, INK, align="c")
    text(c, x0 + sb_w / 2, y - sb_h - 10.5 * mm,
         "Lis les tiges de gauche à droite · Read the rods from the "
         "left", "Nunito", 8.8, MUTED, align="c")
    # légende à droite
    lx = x0 + sb_w + 10 * mm
    lw_ = x1 - lx
    leg = [
        ("La perle du ciel vaut 5", "The heaven bead is 5"),
        ("Les perles de la terre valent 1", "Earth beads are 1"),
        ("Une tige par place : de l'unité aux dizaines de millions",
         "One rod per place: from ones up to tens of millions"),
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
         "Comme 10 unités = 1 dizaine · Just like 10 ones = 1 ten.",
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
         "Anzan : l'image mentale · Mental maths", "Baloo2-Bold", 12.5,
         INK)
    yb = para(c, x0 + 5 * mm, y - 12.4 * mm,
              "Le rituel de chaque séance : montrez au boulier — les "
              "élèves écrivent — puis ils cachent le boulier et refont "
              "le calcul dans la tête, les yeux fermés. L'image du "
              "boulier qui reste dans la tête s'appelle l'anzan.",
              "Nunito-Bold", 10, INK, largeur - 10 * mm, 1.32)
    para(c, x0 + 5 * mm, yb - 1.6 * mm,
         "The ritual of every session: show the beads — pupils write — "
         "then they hide the abacus and redo the calculation in their "
         "head, eyes closed. The abacus picture that stays in the mind "
         "is called anzan.", "Nunito", 9, OAK_DARK, largeur - 10 * mm,
         1.32)
    pied_garde(c)
    assert yb - 1.6 * mm - han + 12.4 * mm > 0, "boulier : anzan déborde"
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
         "spread · Déroulé minuté et réponses en rouge · Timed plan, "
         "red answers.", "Nunito", 8.8, MUTED)
    y -= 6 * mm
    for mid, mfr, men, sl in mods:
        p0 = ALL[sl[0]]["pages"][0]
        p1 = ALL[sl[-1]]["pages"][1]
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
    c.setTitle("AICB · 4e · Manuel de l'enseignant — pages de garde")
    c.setAuthor("Abacus International Center of Benin")
    _recto_ens(c)
    c.showPage()
    page_titre(c)
    c.showPage()
    page_credits(c)
    c.showPage()
    page_utilisation(c)
    c.showPage()
    page_myp(c)
    c.showPage()
    page_boulier(c)
    c.showPage()
    page_sommaire(c, MODULES[:6])
    c.showPage()
    page_sommaire(c, MODULES[6:], titre_suite=True)
    c.showPage()
    c.save()


# ------------------------------------------------------------------ p78
def _verso_ens(c):
    """Quatrième de couverture enseignant : pitch guide + modules."""
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, 0, W, 4 * mm, fill=OAK)
    rect(c, 0, 4 * mm, W, 1.6 * mm, fill=ACC)
    cov.carte_logo(c, 12 * mm, H - 32 * mm, 36 * mm, 24 * mm,
                   cov.LOGO_AICB, pad=1.6)
    cov.carte_logo(c, W - 12 * mm - 52 * mm, H - 32 * mm, 52 * mm,
                   24 * mm, cov.LOGO_OAK, pad=1.6)
    text(c, 12 * mm, H - 42 * mm, "ABACUS", "Baloo2-ExtraBold", 26, INK)
    text(c, 12 * mm, H - 49 * mm,
         "Le boulier · 4e · Manuel de l'enseignant", "Nunito-Bold", 13,
         OAK_DARK)
    line(c, 12 * mm, H - 54 * mm, W - 12 * mm, H - 54 * mm, ACC, 1.4)
    y = H - 62 * mm
    y = bilingue(
        c, 12 * mm, y,
        "A complete, bilingual teacher's guide for the 1:4 abacus: "
        "for each of the 35 sessions, one double page with a timed "
        "plan and answers in red. Grade 9 · IB MYP 4.",
        "Un manuel de l'enseignant complet et bilingue pour le boulier "
        "1:4 : pour chacune des 35 séances, un déroulé minuté et les "
        "réponses en rouge.",
        size_en=12.5, size_fr=12.5, maxw=W - 24 * mm, leading=1.3)
    y -= 4 * mm
    y = bilingue(
        c, 12 * mm, y,
        "Every guide page gives the 45-minute plan for blocks A to F, "
        "the dictation script, and common errors with their fixes.",
        "Chaque page donne le plan de 45 minutes des blocs A à F, le "
        "script de dictée, et les erreurs fréquentes avec leurs "
        "remèdes.",
        size_en=12.5, size_fr=12.5, maxw=W - 24 * mm, leading=1.3)
    y -= 4 * mm
    y = bilingue(
        c, 12 * mm, y,
        "The pupil pages come with answers in red — correct at a "
        "glance.",
        "Les pages de l'élève sont reproduites avec les réponses en "
        "rouge.",
        size_en=12.5, size_fr=12.5, maxw=W - 24 * mm, leading=1.3)
    # encadré modules (mêmes pages que le livre de l'élève)
    boite_top = y - 8 * mm
    boite_h = 17 * mm + 5 * 12.8 * mm + 8 * mm
    boite_y0 = boite_top - boite_h
    rrect(c, 12 * mm, boite_y0, W - 24 * mm, boite_h, 3, fill=ACC_P)
    text(c, 16 * mm, boite_top - 10 * mm,
         "Dans ce guide · In this guide", "Baloo2-Bold", 13, INK)
    modules = [
        ("M1", "Passerelle", "8–11"),
        ("M2", "Décimaux avancés", "12–17"),
        ("M3", "×/÷ décimaux", "18–23"),
        ("M4", "Opérations mixtes", "24–29"),
        ("M5", "Grands nombres", "30–35"),
        ("M6", "Fractions/décimaux", "36–41"),
        ("M7", "Algèbre", "42–47"),
        ("M8", "Écoute", "48–53"),
        ("M9", "Problèmes complexes", "54–59"),
        ("M10", "Monnaie/données", "60–65"),
        ("M11", "Révision et bilan", "66–77"),
    ]
    for mid, _fr, _en, sl in MODULES:
        p0 = ALL[sl[0]]["pages"][0]
        p1 = ALL[sl[-1]]["pages"][1]
        want = [m for m in modules if m[0] == mid][0][2]
        assert want == f"{p0}–{p1}", (mid, want, p0, p1)
    col_w = (W - 32 * mm) / 2
    for i, (m, tit, pages) in enumerate(modules):
        cx = 16 * mm + (i % 2) * col_w
        cy = boite_top - 17 * mm - (i // 2) * 12.8 * mm
        circle(c, cx + 2.2 * mm, cy + 2.2 * mm, 2.2 * mm, fill=ACC)
        text(c, cx + 6 * mm, cy + 1.1 * mm, f"{m} · {tit}",
             "Nunito-Bold", 9.5, INK)
        text(c, cx + 6 * mm, cy - 3.2 * mm, f"pages {pages}", "Nunito",
             8, MUTED)
    # rituel de la séance (bande de 5 étapes, version enseignant)
    rituel_y = boite_y0 - 21 * mm
    text(c, 12 * mm, rituel_y + 15 * mm,
         "Le rituel de chaque séance · The session ritual",
         "Baloo2-Bold", 11.5, INK)
    etapes = [
        ("Objectif", "Objective"),
        ("Démontre", "Demonstrate"),
        ("Entraîne", "Practise"),
        ("Corrige", "Correct"),
        ("Évalue", "Assess"),
    ]
    zone = W - 24 * mm
    fleche_zone = 7 * mm
    chip_w = (zone - 4 * fleche_zone) / 5
    for i, (fr_lab, en_lab) in enumerate(etapes):
        px = 12 * mm + i * (chip_w + fleche_zone)
        rrect(c, px, rituel_y, chip_w, 13 * mm, 3, fill=BLANC,
              stroke=ACC, lw=0.8)
        text(c, px + chip_w / 2, rituel_y + 7.6 * mm, fr_lab,
             "Nunito-Bold", 9.5, INK, align="c")
        text(c, px + chip_w / 2, rituel_y + 3.2 * mm, en_lab, "Nunito",
             8, MUTED, align="c")
        if i < 4:
            fleche_droite(c, px + chip_w + 1.2 * mm, rituel_y + 5 * mm,
                          fleche_zone - 2.4 * mm, 3 * mm, ACC, 1.1)
    assert rituel_y > 16 * mm, \
        f"verso : rituel trop bas ({rituel_y / mm:.1f} mm)"
    cov.ruban_bas(c, W, H)
    cov.credits(c, W)


def generer_back(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · 4e · Manuel de l'enseignant · Quatrième de "
               "couverture · Back cover")
    c.setAuthor("Abacus International Center of Benin")
    _verso_ens(c)
    c.showPage()
    c.save()


# ------------------------------------------------------------------ assemblage
def assembler(out_path):
    import pymupdf
    doc = pymupdf.open()
    doc.insert_pdf(pymupdf.open(os.path.join(TMP, "garde.pdf")))
    for S in range(1, 36):
        doc.insert_pdf(pymupdf.open(os.path.join(
            OUT, f"4e_S{S:02d}_manuel.pdf")))
    doc.insert_pdf(pymupdf.open(os.path.join(TMP, "back.pdf")))
    assert len(doc) == 79, len(doc)
    toc = [[1, "Couverture · Cover", 1],
           [1, "Page de titre · Title page", 2],
           [1, "Crédits · Credits", 3],
           [1, "Comment utiliser ce guide · How to use this guide", 4],
           [1, "Alignement IB MYP 4 · MYP 4 alignment", 5],
           [1, "Le boulier en classe · The abacus in class", 6],
           [1, "Sommaire · Contents", 7]]
    for mid, mfr, _men, sl in MODULES:
        toc.append([1, f"{mid} · {mfr}", ALL[sl[0]]["pages"][0] + 1])
        for S in sl:
            toc.append([2, f"S{S} · {ALL[S]['titre'][0]}",
                        ALL[S]["pages"][0] + 1])
    toc.append([1, "Quatrième de couverture · Back cover", 79])
    doc.set_toc(toc)
    doc.set_metadata({"title": "AICB · 4e · Manuel de l'enseignant "
                      "complet · Teacher's Guide — Édition 2027-2028",
                      "author": "Abacus International Center of Benin",
                      "creator": "AICB — ReportLab + PyMuPDF"})
    doc.save(out_path, garbage=4, deflate=True)
    doc.close()


def main():
    os.makedirs(TMP, exist_ok=True)
    garde = os.path.join(TMP, "garde.pdf")
    back = os.path.join(TMP, "back.pdf")
    generer_garde(garde)
    print("-> garde (8 pages)")
    generer_back(back)
    print("-> back cover")
    out = os.path.join(OUT, "4e_manuel_enseignant_complet.pdf")
    assembler(out)
    print("->", os.path.basename(out))


if __name__ == "__main__":
    main()
