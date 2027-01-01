#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur des doubles pages MANUEL de l'enseignant CE2 — Module M3 (S6–S13).
Page 1 : guide pédagogique (objectif + objectifs boulier, geste démontré avec
formules de perles vérifiées, déroulement 45 min avec geste exact par phase,
erreurs fréquentes). Page 2 : pages élève réduites corrigées + texte de la
dictée + corrigé complet en pleine taille (lisibilité enseignant).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_ce2_seance as eleve
from build_ce2_seance import (SEANCES, formule_ajout, page_gauche, page_droite)
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = eleve.OUT
W, H = eleve.W, eleve.H
NIV = eleve.NIV
ACC, ACC_P = eleve.ACC, eleve.ACC_P
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

def phases(S, T):
    """Déroulement 45 min : geste de perles EXACT par phase (vérifié)."""
    f1 = formule_ajout(T, T)          # T   + T
    f2 = formule_ajout(2 * T % 10, T) # 2T  + T
    f3 = formule_ajout(3 * T % 10, T) # 3T  + T
    perles_a = (f"Perles : {T} direct ; {T}+{T} = {f1[0]} ({f1[1]}) ; "
                f"{2*T}+{T} = {f2[0]} ({f2[1]}) ; {3*T}+{T} = {f3[0]} ({f3[1]}).")
    return [
        ("A", "Je découvre — Discover", "8 min", 8,
         f"Comptage collectif de {T} en {T} au boulier · Choral counting in {T}s",
         perles_a),
        ("B", "Je m'entraîne — Practise", "12 min", 12,
         "Lecture de bouliers dizaines puis unités · Abacus reading, tens first",
         f"Perles : lire dizaines puis unités ; montrer {4*T} puis {6*T} ; "
         "réciter sans regarder."),
        ("C", "Je calcule de tête — Mental maths", "6 min", 6,
         "Questions orales rapides, réponse avant 3 · Fast oral questions",
         "Perles : 2 s pour voir la position, on cache, on dit le nombre ; "
         "puis yeux fermés (anzan)."),
        ("D", "J'écoute — Listen", "9 min", 9,
         "Dictée au boulier, texte ci-contre · Abacus dictation, script opposite",
         "Perles : item lu 2 fois — montre au boulier, écris, refais dans la tête."),
        ("E", "Je résous — Solve", "7 min", 7,
         "Quatre problèmes variés, aides boulier · Four word problems, bead hints",
         "Perles : comprendre, montrer au boulier, calculer, vérifier la question."),
        ("F", "Je fais le point — Self-check", "3 min", 3,
         ("Évaluation notée /8 · Scored assessment" if S in eleve.EVALS
          else "Auto-évaluation et défi · Ticks and challenge"),
         ("Perles : 1 point par item ; chaque réponse se montre au boulier."
          if S in eleve.EVALS
          else "Perles : cocher si réussite réelle ; le défi se montre au boulier.")),
    ]


def erreurs(T):
    lu_faux = 4 * T - 5
    return [
        (f"L'élève lit {lu_faux} au lieu de {4 * T} : "
         "il oublie la perle de 5 du haut.",
         f"Pupil reads {lu_faux} instead of {4 * T}: the 5-bead is ignored.",
         "Rappel gestuel : la perle du haut vaut 5 et doit toucher la poutre."),
        ("Tige pleine : l'élève cherche des perles de terre au lieu d'échanger.",
         "Full rod: the pupil hunts for earth beads instead of trading.",
         f"Verbaliser « 10 unités = 1 dizaine » en montrant "
         f"+10 −{10 - T} du geste G."),
        (f"Le sens de × n'est pas stabilisé : 3 × {T} lu comme 3 + {T}.",
         f"Meaning of × not secure: 3 × {T} read as 3 + {T}.",
         "Revenir aux groupes égaux (paniers de mangues, page E) avant de réciter."),
        ("Image mentale floue : l'élève lâche le boulier mental trop tôt.",
         "Blurry mental image: the pupil drops the mental abacus too soon.",
         "Alterner boulier réel, puis yeux fermés, puis doigts dans l'air, même calcul."),
    ]

# ------------------------------------------------------------------ cadre manuel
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
         "Abacus · Manuel de l'enseignant · CE2 — AICB · Oak International School",
         "Nunito", 8.2, MUTED, align="c")

def croix(c, x, y, s=3.2 * mm):
    line(c, x, y, x + s, y + s, RED, 1.5)
    line(c, x, y + s, x + s, y, RED, 1.5)

def page_vue(c, sp):
    """Page 1 du manuel : objectif, geste démontré, déroulement, erreurs."""
    T, S = sp["T"], sp["S"]
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = M_G, W - M_D
    largeur = x1 - x0
    y = entete_manuel(c, sp, f"Guide — La table de {T}",
                      f"Teacher's Guide — The table of {T}")

    # ---------------- O · Objectif
    y = bande_bloc(c, x0, y, largeur, "O", "Objectif de la séance",
                   "Learning objective", ACC)
    y -= 1.5 * mm
    y = consigne(c, x0, y,
                 f"Every pupil builds and recites the table of {T} up to "
                 f"{10 * T}, then uses it in word problems.",
                 f"L'élève construit et récite la table de {T} jusqu'à "
                 f"{10 * T}, puis l'utilise dans des problèmes.",
                 largeur, taille=10.5)
    y -= 1.8 * mm
    text(c, x0, y, "Matériel · Materials :", "Nunito-Bold", 9.5, INK_SOFT)
    chips = ["Boulier 1:4 par élève", "Tableau", "Cartes-numéros",
             "Images de paniers"]
    cxp = x0 + 30 * mm
    for ch in chips:
        cwp = tw(ch, "Nunito", 8.5) + 5 * mm
        if cxp + cwp > x1:
            break
        rrect(c, cxp, y - 2.2 * mm, cwp, 5.6 * mm, 2.8 * mm, fill=ACC_P)
        text(c, cxp + cwp / 2, y - 0.3 * mm, ch, "Nunito", 8.5, INK, align="c")
        cxp += cwp + 2.5 * mm
    y -= 7.2 * mm

    # ---------------- G · Le geste du boulier (démonstration + formules)
    y = bande_bloc(c, x0, y, largeur, "G", "Le geste du boulier",
                   "The abacus gesture — teacher demonstration", ACC)
    y -= 1.5 * mm
    sb_w, sb_h = 36 * mm, 13.5 * mm
    n = 4
    gapx = (largeur - n * sb_w) / (n - 1)
    vals = [T, 2 * T, 3 * T, 4 * T]
    labels = [f"{T} × 1", f"{T} × 2", f"{T} × 3", f"{T} × 4"]
    y_sor = y - sb_h
    v = 0
    for i in range(4):
        sx = x0 + i * (sb_w + gapx)
        dessiner_soroban(c, sx, y_sor, sb_w, sb_h, 3, nombre=vals[i],
                         fleches=True)
        text(c, sx + sb_w / 2, y_sor - 3.8 * mm, labels[i], "Nunito-Bold",
             10, INK, align="c")
        if i > 0:
            ax = sx - gapx / 2
            ftxt, ftyp = formule_ajout(v, T)
            chip_formule(c, ax, y_sor + sb_h / 2, ftxt, ACC)
            text(c, ax, y_sor + sb_h / 2 - 4.6 * mm, ftyp, "Nunito-Bold",
                 7, OAK_DARK, align="c")
        v = vals[i] % 10
    y = y_sor - 6.6 * mm
    text(c, x0, y,
         "Copains de 5 : 1+4, 2+3 — traverse 5 · Copains de 10 : 1+9, 2+8, "
         "3+7, 4+6, 5+5 — déborde de 9.", "Nunito-Bold", 9.5, INK)
    text(c, x0, y - 3.9 * mm,
         "5-friends cross 5; 10-friends overflow past 9 — add a ten next "
         "door, take the friend back.", "Nunito", 8.8, OAK_DARK)
    text(c, x0, y - 7.8 * mm,
         "Pouce : terre vers le haut · Index : terre vers le bas et perle du "
         "ciel · 6–9 : une pincée.", "Nunito-SemiBold", 9.2, INK_SOFT)
    y -= 11.2 * mm

    # ---------------- P · Déroulement de 45 minutes (geste exact par phase)
    y = bande_bloc(c, x0, y, largeur, "P", "Déroulement de 45 minutes",
                   "45-minute lesson plan — exact bead moves per block", ACC)
    y -= 1.5 * mm
    row_h = 11 * mm
    ph_list = phases(S, T)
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
    errs = erreurs(T)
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

def page_miroir(c, sp):
    """Page 2 : pages élève réduites corrigées + dictée + corrigé pleine taille."""
    T, S = sp["T"], sp["S"]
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
    for i, fn in enumerate([page_gauche, page_droite]):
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
        text(c, cx + carte_w / 2, y_carte - 4.5 * mm, cap, "Nunito-Bold", 9,
             BLANC, align="c")
    y = y_carte - 10.5 * mm

    # ---------------- texte de la dictée
    y = bande_bloc(c, x0, y, largeur, "D", "Texte de la dictée",
                   "Dictation script — read each item twice, 20 s per item",
                   ACC)
    y -= 1.8 * mm
    intro_fr = ("« Sortez votre boulier. Écoutez le calcul, montrez-le, "
                "écrivez la réponse, puis refaites-le dans la tête. »")
    y = consigne(c, x0, y,
                 "Take out your abacus. Listen, show it, write it, redo it "
                 "in your head.", intro_fr, largeur, taille=9.5)
    y -= 1.5 * mm
    for i, (a, b) in enumerate(sp["dictee"]):
        fr_s = sp["dictee_fr"][i]
        en_s = sp["dictee_en"][i]
        ans = sp["ans_d"][i]
        yy = y - 6.0 * mm - i * 7.6 * mm
        if i % 2 == 0:
            rect(c, x0, yy - 3.2 * mm, largeur, 7.4 * mm, fill=ACC_P)
        num_item(c, x0 + 1.5 * mm, yy - 2.0 * mm, str(i + 1), ACC, r=2.7 * mm)
        text(c, x0 + 10 * mm, yy, fr_s, "Nunito-Bold", 10.5, INK)
        text(c, x0 + 10 * mm + tw(fr_s, "Nunito-Bold", 10.5) + 3 * mm, yy,
             en_s, "Nunito", 9.5, MUTED)
        fleche_droite(c, x1 - 17.5 * mm, yy - 0.9 * mm, 4.5 * mm, 2.2 * mm,
                      ACC, 1.0)
        rep_w = 12 * mm
        boite_reponse(c, x1 - rep_w, yy - 2.2 * mm, rep_w, 6.8 * mm)
        text(c, x1 - rep_w / 2, yy + 0.2 * mm, str(ans), "Nunito-ExtraBold",
             11, RED, align="c")
    y = y - 6.0 * mm - 4 * 7.6 * mm - 2 * mm

    # ---------------- corrigé complet en pleine taille (lisibilité)
    h_cor = 21 * mm
    rrect(c, x0, y - h_cor, largeur, h_cor, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 4 * mm, y - 5.0 * mm, "Corrigé · Answer key", "Baloo2-Bold",
         10, INK)
    cor1 = (f"B1 : {' · '.join(str(v) for v in sp['b1'])}  ·  "
            f"Bande A : {' · '.join(str(v) for v in sp['ans_b2'])}  ·  "
            f"C : {' · '.join(str(v) for v in sp['ans_c'])}  ·  "
            f"D : {' · '.join(str(v) for v in sp['ans_d'])}")
    cor2 = (f"E : {sp['p1'][0]} · {sp['p1'][1]} · "
            f"{' · '.join(str(p[4]) for p in sp['problemes'])}  ·  "
            f"Défi : 7  ·  Devoirs : "
            f"{' · '.join(str(v) for _, v in sp['hw'])} et "
            f"{sp['hw_pb_ans']}")
    text(c, x0 + 4 * mm, y - 9.6 * mm, cor1, "Nunito", 9, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.6 * mm, cor2, "Nunito", 9, INK_SOFT)
    if S in eleve.EVALS:
        cor3 = (f"Éval /8 : {' · '.join(str(v) for v in sp['eval_ans'])} "
                f"(1 pt/item)  ·  Oral : montre {6*T} : {6*T} ; 9+{T} : "
                f"+10 −1 = {9 + T} ; ciel : 5")
    else:
        cor3 = (f"Oral : montre {6*T} : {6*T} ; perle du ciel : 5 ; "
                f"9+{T} : +10 −1 = {9 + T}")
    text(c, x0 + 4 * mm, y - 17.6 * mm, cor3, "Nunito", 9, OAK_DARK)
    assert tw(cor1, "Nunito", 9) < largeur - 8 * mm
    assert tw(cor2, "Nunito", 9) < largeur - 8 * mm
    assert tw(cor3, "Nunito", 9) < largeur - 8 * mm
    y -= h_cor + 2.5 * mm

    # ---------------- références de la séance (provisoires)
    h_ref = 14.5 * mm
    rrect(c, x0, y - h_ref, largeur, h_ref, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 4 * mm, y - 5.0 * mm, "Références · References",
         "Baloo2-Bold", 10, INK)
    text(c, x0 + 4 * mm, y - 9.6 * mm,
         "FR (provisoire) : cycle 2, arrêté du 22 octobre 2024 (BO n°41 du "
         "31 octobre 2024) — en attente du programme béninois.",
         "Nunito", 8.8, INK_SOFT)
    text(c, x0 + 4 * mm, y - 13.4 * mm,
         f"EN : NCERT Class 4, Maths Mela (NCF-SE 2023) — Table of {T}.",
         "Nunito", 8.8, INK_SOFT)
    y -= h_ref + 2 * mm
    pied_manuel(c)
    assert y > 16 * mm, f"manuel S{S} p2 : contenu trop bas ({y/mm:.1f} mm)"
    c.showPage()

def generer_manuel(sp):
    S = sp["S"]
    ph = phases(S, sp["T"])
    assert sum(p[3] for p in ph) == 45
    path = os.path.join(OUT, f"CE2_S{S:02d}_manuel.pdf")
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(f"AICB · CE2 · Manuel S{S} — La table de {sp['T']} "
               "(guide + pages corrigées)")
    c.setAuthor("Abacus International Center of Benin")
    page_vue(c, sp)
    page_miroir(c, sp)
    c.save()
    print("->", os.path.basename(path))

def main():
    for S in sorted(SEANCES):
        generer_manuel(SEANCES[S])

if __name__ == "__main__":
    main()
