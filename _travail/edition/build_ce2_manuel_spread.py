#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Double page MANUEL de l'enseignant CE2 — Séance 9 : Table de 4.
En miroir des pages élève : vue pédagogique (objectif, geste, déroulement
45 min, erreurs fréquentes) + pages élève en réduction avec réponses en rouge
et texte de la dictée. Vectoriel (ReportLab), polices embarquées.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ce2_spread as eleve
from build_ce2_spread import (DICTEE, ANS_D, page_gauche, page_droite)
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = eleve.OUT
W, H = eleve.W, eleve.H
NIV = eleve.NIV
ACC, ACC_P = eleve.ACC, eleve.ACC_P
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

# --- vérification du total des 45 minutes --------------------------------
# PHASES : (lettre, nom, minute, min, descriptif, geste de perles exact)
PHASES = [
    ("A", "Je découvre — Discover", "8 min", 8,
     "Comptage collectif de 4 en 4 au boulier · Choral counting in 4s",
     "Perles : 4 direct ; 4+4 = +5 −1 (C5) ; 8+4 = +10 −6 (C10) — 1 dizaine "
     "à gauche, j'enlève 6."),
    ("B", "Je m'entraîne — Practise", "12 min", 12,
     "Lecture de bouliers, suites, égalités · Abacus reading, rows, equalities",
     "Perles : lecture dizaines puis unités ; montrer 16 = 1 diz. + 5+1 ; "
     "réciter sans regarder."),
    ("C", "Je calcule de tête — Mental maths", "6 min", 6,
     "Questions orales rapides, réponse avant 3 · Fast oral questions",
     "Perles : 2 s pour voir la position, on cache, on dit le nombre ; puis "
     "yeux fermés (anzan)."),
    ("D", "J'écoute — Listen", "9 min", 9,
     "Dictée au boulier, texte ci-contre · Abacus dictation, script opposite",
     "Perles : chaque item lu 2 fois — montre au boulier, écris, refais dans "
     "la tête."),
    ("E", "Je résous — Solve", "7 min", 7,
     "Quatre problèmes variés, aides boulier · Four word problems, bead hints",
     "Perles : routine en 4 temps — comprendre, montrer au boulier, calculer, "
     "vérifier la question."),
    ("F", "Je fais le point — Self-check", "3 min", 3,
     "Auto-évaluation et défi · Ticks and challenge",
     "Perles : cocher si réussite réelle ; le défi 4×□=28 se montre au "
     "boulier (copain de 10)."),
]
assert sum(p[3] for p in PHASES) == 45

# formules de perles affichées entre les sorobans du geste (vérifiées)
GESTE = [("+5 −1", "C5"), ("+10 −6", "C10"), ("+5 −1", "C5")]
assert 4 + 5 - 1 == 8 and 8 + 10 - 6 == 12 and 12 + 5 - 1 == 16
assert [g[1] for g in GESTE] == ["C5", "C10", "C5"]

DICTEE_SCRIPT = [
    ("« Quatre fois quatre »", "Four times four", "16"),
    ("« Quatre fois six »", "Four times six", "24"),
    ("« Sept fois quatre »", "Seven times four", "28"),
    ("« Quatre fois huit »", "Four times eight", "32"),
]
assert [int(s[2]) for s in DICTEE_SCRIPT] == ANS_D

ERREURS = [
    ("L'élève lit 14 au lieu de 16 : il oublie la perle de 5 du haut.",
     "Pupil reads 14 instead of 16: the 5-bead is ignored.",
     "Rappel gestuel : la perle du haut vaut 5 et doit toucher la poutre."),
    ("Décalage oral : l'élève saute de 4 en 5 (…12, 17…).",
     "Oral slip: the pupil counts 4s as 5s (…12, 17…).",
     "Reprendre avec la bande de comptage de la page 24, en pointant chaque case."),
    ("Le sens de × n'est pas stabilisé : 3 × 4 lu comme 3 + 4.",
     "Meaning of × not secure: 3 × 4 read as 3 + 4.",
     "Revenir aux groupes égaux (paniers de mangues, page 25) avant de réciter."),
    ("Tige pleine : l'élève cherche 4 perles de terre au lieu d'échanger.",
     "Full rod: the pupil hunts for earth beads instead of trading.",
     "Verbaliser « 10 unités = 1 dizaine » en montrant +10 −6 du geste G."),
    ("Image mentale floue : l'élève lâche le boulier mental trop tôt.",
     "Blurry mental image: the pupil drops the mental abacus too soon.",
     "Alterner boulier réel → yeux fermés → doigts dans l'air, même calcul."),
]

# ------------------------------------------------------------------ cadre manuel
def entete_manuel(c, sous_fr, sous_en):
    y = H - M_H
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{eleve.SEANCE}", "Baloo2-ExtraBold",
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

def pied_manuel(c, page_gauche=True):
    yb = M_B - 6 * mm
    line(c, M_G, yb + 6 * mm, W - M_D, yb + 6 * mm, LINE, 0.7)
    text(c, (M_G + W - M_D) / 2, yb,
         "Abacus · Manuel de l'enseignant · CE2 — AICB · Oak International School",
         "Nunito", 8.2, MUTED, align="c")

def croix(c, x, y, s=3.2 * mm):
    line(c, x, y, x + s, y + s, RED, 1.5)
    line(c, x, y + s, x + s, y, RED, 1.5)

def page_vue(c):
    """Page 1 du manuel : objectif, matériel, geste, déroulement, erreurs."""
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_manuel(c, "Guide — La table de 4",
                      "Teacher's Guide — The table of 4")

    # ---------------- O · Objectif
    y = bande_bloc(c, x0, y, largeur, "O", "Objectif de la séance",
                   "Learning objective", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Every pupil builds and recites the table of 4 up to 40, "
                 "then uses it in a word problem.",
                 "L'élève construit et récite la table de 4 jusqu'à 40, "
                 "puis l'utilise dans un problème.", largeur, taille=10.5)
    y -= 1.5 * mm
    text(c, x0, y, "Matériel · Materials :", "Nunito-Bold", 9.5, INK_SOFT)
    chips = ["Boulier 1:4 par élève", "Tableau", "Cartes 4 à 40",
             "Images de paniers"]
    cxp = x0 + 30 * mm
    for ch in chips:
        cwp = tw(ch, "Nunito", 8.5) + 5 * mm
        if cxp + cwp > x1:
            break
        rrect(c, cxp, y - 2.2 * mm, cwp, 5.6 * mm, 2.8 * mm, fill=ACC_P)
        text(c, cxp + cwp / 2, y - 0.3 * mm, ch, "Nunito", 8.5, INK, align="c")
        cxp += cwp + 2.5 * mm
    y -= 5.4 * mm
    y = ligne_technique(c, x0, y, largeur,
                        "Gestes visés : +4 direct · +5 −1 (C5) · +10 −6 (C10) "
                        "· échange : 10 unités = 1 dizaine.",
                        "Moves taught: direct +4, +5 −1 (C5), +10 −6 (C10), "
                        "trade 10 ones for 1 ten.",
                        ACC, chip="OBJECTIFS BOULIER · BEAD GOALS", taille=9)
    y -= 0.5 * mm

    # ---------------- G · Le geste du boulier (démonstration + formules)
    y = bande_bloc(c, x0, y, largeur, "G", "Le geste du boulier",
                   "The abacus gesture — teacher demonstration", ACC)
    y -= 1.5 * mm
    sb_w, sb_h = 36 * mm, 13 * mm
    n = 4
    gapx = (largeur - n * sb_w) / (n - 1)
    vals = [4, 8, 12, 16]
    labels = ["4 × 1", "4 × 2", "4 × 3", "4 × 4"]
    y_sor = y - sb_h
    for i, v in enumerate(vals):
        sx = x0 + i * (sb_w + gapx)
        dessiner_soroban(c, sx, y_sor, sb_w, sb_h, 3, nombre=v, fleches=True)
        text(c, sx + sb_w / 2, y_sor - 3.5 * mm, labels[i], "Nunito-Bold", 10,
             INK, align="c")
        if i < 3:
            ax = sx + sb_w + gapx / 2
            chip_formule(c, ax, y_sor + sb_h / 2, GESTE[i][0], ACC)
            text(c, ax, y_sor + sb_h / 2 - 4.6 * mm, GESTE[i][1],
                 "Nunito-Bold", 7, OAK_DARK, align="c")
    y = y_sor - 6.2 * mm
    text(c, x0, y,
         "Copains de 5 : 1+4, 2+3 — traverse 5 · Copains de 10 : 1+9, 2+8, "
         "3+7, 4+6, 5+5 — déborde de 9.", "Nunito-Bold", 9.5, INK)
    text(c, x0, y - 3.8 * mm,
         "Cross 5? 5-friend: +5 take back. Past 9? add 10 next door, take "
         "the friend back.", "Nunito", 8.5, OAK_DARK)
    text(c, x0, y - 7.6 * mm,
         "Pouce : terre vers le haut · Index : terre vers le bas et perle du "
         "ciel · 6–9 : une pincée.", "Nunito-SemiBold", 9, INK_SOFT)
    y -= 10.8 * mm

    # ---------------- P · Déroulement de 45 minutes (geste exact par phase)
    y = bande_bloc(c, x0, y, largeur, "P", "Déroulement de 45 minutes",
                   "45-minute lesson plan — exact bead moves per block", ACC)
    y -= 1.5 * mm
    row_h = 10.9 * mm
    for i, (lettre, nom, minute, _m, desc, perles) in enumerate(PHASES):
        ry = y - 2 * mm - i * row_h
        if i % 2 == 0:
            rect(c, x0, ry - row_h + 3.2 * mm, largeur, row_h - 1.2 * mm,
                 fill=ACC_P)
        num_item(c, x0 + 1.5 * mm, ry - 5.8 * mm, lettre, ACC, r=2.9 * mm)
        text(c, x0 + 10 * mm, ry - 3.0 * mm, nom, "Nunito-Bold", 10, INK)
        mw = tw(minute, "Nunito-Bold", 9) + 6 * mm
        rrect(c, x1 - mw - 2 * mm, ry - 5.2 * mm, mw, 5.2 * mm, 2.6 * mm,
              fill=BLANC, stroke=ACC, lw=0.7)
        text(c, x1 - 2 * mm - mw / 2, ry - 3.5 * mm, minute, "Nunito-Bold", 9,
             ACC, align="c")
        text(c, x0 + 10 * mm, ry - 6.1 * mm, desc, "Nunito", 7.5, INK_SOFT)
        text(c, x0 + 10 * mm, ry - 8.9 * mm, perles, "Nunito-SemiBold", 7.5,
             OAK_DARK)
    y = y - 2 * mm - len(PHASES) * row_h
    pill = "Total : 45 min"
    mw = tw(pill, "Nunito-Bold", 9.5) + 8 * mm
    rrect(c, x0, y - 6.4 * mm, mw, 6 * mm, 3 * mm, fill=OAK)
    text(c, x0 + mw / 2, y - 4.7 * mm, pill, "Nunito-Bold", 9.5, BLANC, align="c")
    y -= 8.4 * mm

    # ---------------- X · Erreurs fréquentes
    y = bande_bloc(c, x0, y, largeur, "X", "Erreurs fréquentes",
                   "Common errors", ACC)
    y -= 2 * mm
    for i, (fr_e, en_e, fix) in enumerate(ERREURS):
        yy = y - 5.0 * mm - i * 9.2 * mm
        croix(c, x0 + 0.5 * mm, yy - 0.4 * mm)
        text(c, x0 + 7 * mm, yy, fr_e, "Nunito-Bold", 9.2, INK)
        text(c, x0 + 7 * mm, yy - 3.1 * mm, en_e, "Nunito", 7.5, MUTED)
        text(c, x0 + 7 * mm, yy - 6.0 * mm,
             f"Remède · Fix : {fix}", "Nunito", 8.2, OAK_DARK)
    y = y - 5.0 * mm - len(ERREURS) * 9.2 * mm
    pied_manuel(c)
    assert y > 16 * mm, f"manuel p1 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()

def page_miroir(c):
    """Page 2 du manuel : pages élève réduites corrigées + texte de la dictée."""
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_manuel(c, "Pages élève — réponses en rouge",
                      "Pupil pages — answers in red")

    # ---------------- deux pages élève réduites (vectoriel, corrigé)
    red_pill = "Réponses en rouge · Answers in red"
    pw = tw(red_pill, "Nunito-Bold", 8.5) + 8 * mm
    rrect(c, x1 - pw, y - 2.5 * mm, pw, 5.6 * mm, 2.8 * mm, fill=RED)
    text(c, x1 - pw / 2, y - 0.7 * mm, red_pill, "Nunito-Bold", 8.5, BLANC,
         align="c")
    y -= 5 * mm
    carte_w = 88 * mm
    carte_h = carte_w * H / W          # ratio A4
    gap = largeur - 2 * carte_w
    y_carte = y - carte_h
    for i, fn in enumerate([page_gauche, page_droite]):
        cx = x0 + i * (carte_w + gap)
        rrect(c, cx - 0.8 * mm, y_carte - 0.8 * mm, carte_w + 1.6 * mm,
              carte_h + 1.6 * mm, 2, fill=BLANC, stroke=LINE, lw=0.8)
        c.saveState()
        c.translate(cx, y_carte)
        c.scale(carte_w / W, carte_w / W)
        fn(c, corrige=True)
        c.restoreState()
        # légende
        cap = f"page {eleve.PAGES[i]}"
        cw_ = tw(cap, "Nunito-Bold", 9) + 7 * mm
        rrect(c, cx + carte_w / 2 - cw_ / 2, y_carte - 6.2 * mm, cw_, 5 * mm,
              2.5 * mm, fill=ACC)
        text(c, cx + carte_w / 2, y_carte - 4.5 * mm, cap, "Nunito-Bold", 9,
             BLANC, align="c")
    y = y_carte - 11 * mm

    # ---------------- texte de la dictée
    y = bande_bloc(c, x0, y, largeur, "D", "Texte de la dictée",
                   "Dictation script — read each item twice, 20 s per item", ACC)
    y -= 2.5 * mm
    intro_en = ("Take out your abacus. Listen to the calculation, show it, "
                "then write the answer.")
    intro_fr = ("« Sortez votre boulier. Écoutez le calcul, montrez-le, puis "
                "écrivez la réponse. »")
    y = consigne(c, x0, y, intro_en, intro_fr, largeur, taille=10.5)
    y -= 1.5 * mm
    for i, (fr_s, en_s, a) in enumerate(DICTEE_SCRIPT):
        yy = y - 6.5 * mm - i * 8 * mm
        if i % 2 == 0:
            rect(c, x0, yy - 3.4 * mm, largeur, 7.6 * mm, fill=ACC_P)
        num_item(c, x0 + 1.5 * mm, yy - 2.2 * mm, str(i + 1), ACC, r=2.7 * mm)
        text(c, x0 + 10 * mm, yy, fr_s, "Nunito-Bold", 11, INK)
        text(c, x0 + 10 * mm + tw(fr_s, "Nunito-Bold", 11) + 3 * mm, yy,
             en_s, "Nunito", 10, MUTED)
        # réponse en rouge à droite (flèche dessinée : glyphe → absent de Nunito)
        fleche_droite(c, x1 - 17.5 * mm, yy - 0.9 * mm, 4.5 * mm, 2.2 * mm,
                      ACC, 1.0)
        rep_w = 12 * mm
        boite_reponse(c, x1 - rep_w, yy - 2.2 * mm, rep_w, 6.8 * mm)
        text(c, x1 - rep_w / 2, yy + 0.2 * mm, a, "Nunito-ExtraBold", 11, RED,
             align="c")
    y = y - 6.5 * mm - len(DICTEE_SCRIPT) * 8 * mm
    note = ("Vérification collective au boulier après chaque item · "
            "Check together on the abacus after each item.")
    text(c, x0, y + 1 * mm, note, "Nunito", 9, OAK_DARK)
    y -= 6 * mm
    # ---------------- évaluation de fin de séance
    h_ev = 12.5 * mm
    rrect(c, x0, y - h_ev, largeur, h_ev, 2.5, fill=PAPER_2, stroke=LINE, lw=0.7)
    text(c, x0 + 4 * mm, y - 5.0 * mm, "Éval · Assessment", "Baloo2-Bold",
         9.5, INK)
    text(c, x0 + 34 * mm, y - 5.0 * mm,
         "« Montre 36. » · « Que vaut la perle du ciel ? » · "
         "« 9 + 4 : quel copain ? »", "Nunito", 8.8, INK_SOFT)
    text(c, x0 + 4 * mm, y - 9.6 * mm,
         "Réponses : 3 diz. + 5+1 · 5 · copain de 10 : +10 − 6 = 13 · "
         "Objectif atteint : table jusqu'à 40, gestes C5/C10 justes.",
         "Nunito", 8.2, OAK_DARK)
    y -= h_ev + 2.5 * mm
    # ---------------- références de la séance (provisoires)
    h_ref = 15 * mm
    rrect(c, x0, y - h_ref, largeur, h_ref, 2.5, fill=PAPER_2, stroke=LINE, lw=0.7)
    text(c, x0 + 4 * mm, y - 5.0 * mm, "Références · References", "Baloo2-Bold",
         10, INK)
    text(c, x0 + 4 * mm, y - 9.8 * mm,
         "FR (provisoire) : cycle 2, arrêté du 22 octobre 2024 (BO n°41 du "
         "31 octobre 2024) — en attente du programme béninois.",
         "Nunito", 8.8, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.8 * mm,
         "EN : NCERT Class 4, Maths Mela (NCF-SE 2023) — Table of 4.",
         "Nunito", 8.8, INK_SOFT)
    y -= h_ref + 3 * mm
    pied_manuel(c)
    assert y > 16 * mm, f"manuel p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()

def main():
    path = os.path.join(OUT, "CE2_manuel_double_page.pdf")
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CE2 · Manuel S9 — La table de 4 (guide + pages corrigées)")
    c.setAuthor("Abacus International Center of Benin")
    page_vue(c)
    page_miroir(c)
    c.save()
    print("manuel double page ->", path)

if __name__ == "__main__":
    main()
