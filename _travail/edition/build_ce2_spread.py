#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Double page élève CE2 — Séance 9 : Table de 4 (pages 24–25, module M3).
Gabarit des pages intérieures de la collection AICB · Édition 2027-2028.
Tout est dessiné en vectoriel (ReportLab) ; PNG de contrôle via pymupdf.
Paramètre corrige=True : ajoute les réponses en rouge (usage manuel).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "livraison", "CE2")
os.makedirs(OUT, exist_ok=True)

W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm

SEANCE = 9
PAGES = (2 * SEANCE + 6, 2 * SEANCE + 7)   # 24, 25

# ------------------------------------------------------------------ corrigés (vérifiés)
# Bande de comptage : cases vides aux indices impairs (8, 16, 24, 32, 40)
SUITE = [4, 8, 12, 16, 20, 24, 28, 32, 36, 40]
ANS_SUITE = [SUITE[i] for i in (1, 3, 5, 7, 9)]
ANS_B1 = [16, 24, 36]                       # lecture de bouliers
ANS_B2 = [12, 20, 28]                       # suite à trous (positions 3, 5, 7)
EQS = [("4 × 2",), ("4 × 4",), ("4 × 6",), ("3 × 4",), ("4 × 8",), ("9 × 4",)]
ANS_B3 = [8, 16, 24, 12, 32, 36]
MENTAL = ["4 × 3", "4 × 5", "5 × 4", "4 × 7", "4 × 9", "10 − 4"]
ANS_C = [12, 20, 20, 28, 36, 6]
DICTEE = ["4 × 4", "4 × 6", "7 × 4", "4 × 8"]
ANS_D = [16, 24, 28, 32]
ANS_E = [24, 32]                            # 4 × 6 et 4 × 8 (groupes égaux)
# Problèmes variés : (type, FR, EN, unité, réponse)
PROBLEMES = [
    ("Comparaison",
     "Le collier de Mimi a 9 perles. Celui d'Aïcha a 4 fois plus de perles.",
     "Mimi's necklace has 9 beads. Aïcha's has 4 times more beads.",
     "perles", 36),
    ("Monnaie",
     "Une gomme coûte 7 FCFA. Yao achète 4 gommes. Combien paie-t-il ?",
     "An eraser costs 7 FCFA. Yao buys 4 erasers. How much does he pay?",
     "FCFA", 28),
    ("Deux étapes",
     "Il y a 3 bouliers dans chacune des 4 cases. On ajoute 2 bouliers du maître.",
     "There are 3 abacuses in each of 4 boxes. Then 2 more are added.",
     "bouliers", 14),
]
ANS_E2 = [p[4] for p in PROBLEMES]
ANS_DEFI = 7                                # 4 × □ = 28
# --- vérification de chaque calcul ---
for _i, _v in enumerate(ANS_SUITE):
    assert SUITE[2 * _i + 1] == 4 * (2 * _i + 2) == _v
assert ANS_B1 == [4 * 4, 4 * 6, 9 * 4]
for _i, _v in enumerate(ANS_B2):
    assert _v == 4 * (2 * _i + 3)           # positions 3, 5, 7
for (_lbl,), _v in zip(EQS, ANS_B3):
    _a, _b = _lbl.split("×")
    assert int(_a.strip()) * int(_b.strip()) == _v, _lbl
for _lbl, _v in zip(MENTAL, ANS_C):
    if "−" in _lbl:
        _p = _lbl.split("−")
        assert int(_p[0]) - int(_p[1]) == _v, _lbl
    else:
        _a, _b = _lbl.split("×")
        assert int(_a.strip()) * int(_b.strip()) == _v, _lbl
for _lbl, _v in zip(DICTEE, ANS_D):
    _a, _b = _lbl.split("×")
    assert int(_a.strip()) * int(_b.strip()) == _v, _lbl
assert ANS_E == [4 * 6, 4 * 8] and ANS_DEFI * 4 == 28
assert ANS_E2 == [9 * 4, 7 * 4, 3 * 4 + 2]
# ------------------------------------------------------------------ fin corrigés

def rep(c, x, y, s, size=10, align="c"):
    """Réponse en rouge (mode corrigé uniquement)."""
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)

# ------------------------------------------------------------------ en-tête de page
def entete(c):
    y = H - M_H          # haut de zone
    # disque séance
    r = 8.5 * mm
    circle(c, M_G + r, y - r, r, fill=ACC)
    text(c, M_G + r, y - r - 2.3 * mm, f"S{SEANCE}", "Baloo2-ExtraBold", 13,
         BLANC, align="c")
    # titre séance
    tx = M_G + 2 * r + 5 * mm
    text(c, tx, y - 7.2 * mm, "La table de 4", "Baloo2-ExtraBold", 19, INK)
    text(c, tx, y - 12.4 * mm, "The table of 4", "Nunito-Bold", 11, OAK_DARK)
    # tag module à droite
    x1 = W - M_D
    label = "Module 3 · Tables 2–9"
    lw_ = tw(label, "Nunito-Bold", 9) + 8 * mm
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, label, ACC_P,
              couleur_texte=OAK_DARK, taille=9)
    # filet
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm

# ------------------------------------------------------------------ PAGE 24 (gauche)
def page_gauche(c, corrige=False):
    x0, y_top, x1, y_bot = carte_page(c, W, H, page_gauche=True, numero=PAGES[0],
                                      niveau=NIV)
    y = entete(c)
    largeur = x1 - x0

    # ---------------- Bloc A · Je découvre
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Count in steps of 4 on the abacus. Say each number out loud.",
                 "Compte de 4 en 4 au boulier. Dis chaque nombre à voix haute.",
                 largeur)
    y -= 1.5 * mm
    # trois sorobans : 4, 8, 12 avec flèches
    sb_h = 20 * mm
    sb_w = 40 * mm
    n = 3
    gapx = (largeur - n * sb_w) / (n - 1)
    valeurs = [4, 8, 12]
    captions = ["4 · une fois", "8 · deux fois", "12 · trois fois"]
    y_sor = y - sb_h
    for i, v in enumerate(valeurs):
        sx = x0 + i * (sb_w + gapx)
        dessiner_soroban(c, sx, y_sor, sb_w, sb_h, 3, nombre=v, fleches=True)
        text(c, sx + sb_w / 2, y_sor - 4.2 * mm, captions[i], "Nunito-Bold", 9.5,
             OAK_DARK, align="c")
    y = y_sor - 8 * mm
    # bande de comptage 4 → 40
    text(c, x0, y, "De 4 en 4 · Counting in 4s :", "Nunito-Bold", 10, INK)
    y -= 3 * mm
    bw = (largeur - 9 * 3 * mm) / 10
    bh_ = 8.5 * mm
    yb = y - bh_
    for i, v in enumerate(SUITE):
        bx = x0 + i * (bw + 3 * mm)
        if i % 2 == 0:
            rrect(c, bx, yb, bw, bh_, 1.8, fill=ACC)
            text(c, bx + bw / 2, yb + bh_ / 2 - 1.5 * mm, str(v),
                 "Nunito-ExtraBold", 11, BLANC, align="c")
        else:
            rrect(c, bx, yb, bw, bh_, 1.8, fill=BLANC, stroke=ACC, lw=0.8)
            if corrige:
                rep(c, bx + bw / 2, yb + bh_ / 2 - 1.5 * mm, str(v), 10.5)
            else:
                ligne_points(c, bx + bw * 0.18, yb + bh_ / 2 - 1.2 * mm,
                             bw * 0.64, couleur=ACC)
        if i < 9:
            fleche_droite(c, bx + bw + 0.4 * mm, yb + bh_ / 2 - 0.8 * mm,
                          2.2 * mm, 1.6 * mm, ACC, 0.8)
    y = yb - 5 * mm

    # ---------------- Bloc B · Je m'entraîne
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 2 * mm
    # B1 — lis le boulier
    y = consigne(c, x0, y,
                 "Read each abacus. Write the number in the box.",
                 "Lis chaque boulier. Écris le nombre dans la case.", largeur,
                 taille=11)
    y -= 1.5 * mm
    sb_h2 = 17 * mm
    sb_w2 = 32 * mm
    vals = [16, 24, 36]
    col_w = largeur / 3
    y_sor2 = y - sb_h2
    for i, v in enumerate(vals):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w2 - 16 * mm) / 2
        dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 3, nombre=v)
        boite_reponse(c, sbx + sb_w2 + 3.5 * mm,
                      y_sor2 + (sb_h2 - 9 * mm) / 2, 13 * mm, 9 * mm)
        if corrige:
            rep(c, sbx + sb_w2 + 10 * mm,
                y_sor2 + (sb_h2 - 9 * mm) / 2 + 2.4 * mm, str(ANS_B1[i]), 11)
    y = y_sor2 - 6 * mm
    # B2 — complète la suite
    y = consigne(c, x0, y,
                 "Complete each row. Then say it without looking.",
                 "Complète chaque rangée. Puis récite-la sans regarder.",
                 largeur, taille=11)
    y -= 2 * mm
    rangée = [("4", True), ("8", True), (None, False), ("16", True), (None, False),
              ("24", True), (None, False), ("32", True)]
    cw = (largeur - 7 * 3 * mm) / 8
    ch = 8 * mm
    yb2 = y - ch
    k_ans = 0
    for i, (v, rempli) in enumerate(rangée):
        bx = x0 + i * (cw + 3 * mm)
        if rempli:
            rrect(c, bx, yb2, cw, ch, 1.8, fill=ACC_P, stroke=ACC, lw=0.7)
            text(c, bx + cw / 2, yb2 + ch / 2 - 1.4 * mm, v, "Nunito-ExtraBold",
                 11, INK, align="c")
        else:
            rrect(c, bx, yb2, cw, ch, 1.8, fill=BLANC, stroke=ACC, lw=0.9)
            if corrige:
                rep(c, bx + cw / 2, yb2 + ch / 2 - 1.4 * mm,
                    str(ANS_B2[k_ans]), 10.5)
                k_ans += 1
            else:
                ligne_points(c, bx + cw * 0.2, yb2 + ch / 2 - 1.2 * mm, cw * 0.6,
                             couleur=ACC)
    y = yb2 - 3.5 * mm
    # B3 — égalités (2 rangées de 3)
    col3 = largeur / 3
    for i, ((lbl,), _v) in enumerate(zip(EQS, ANS_B3)):
        cxx = x0 + (i % 3) * col3
        yy = y - 9 * mm - (i // 3) * 9 * mm
        num_item(c, cxx, yy, str(i + 1), ACC, r=2.9 * mm)
        text(c, cxx + 8 * mm, yy, lbl, "Nunito-Bold", 13, INK)
        text(c, cxx + 8 * mm + tw(lbl, "Nunito-Bold", 13) + 2.5 * mm, yy,
             "=", "Nunito-Bold", 13, INK)
        bxr = cxx + 8 * mm + tw(lbl, "Nunito-Bold", 13) + 7 * mm
        boite_reponse(c, bxr, yy - 1.6 * mm, 12 * mm, 8.5 * mm)
        if corrige:
            rep(c, bxr + 6 * mm, yy + 0.8 * mm, str(ANS_B3[i]), 10.5)
    y = y - 9 * mm - 2 * 9 * mm - 2 * mm

    # ---------------- Bloc C · Je calcule de tête
    y = bande_bloc(c, x0, y, largeur, "C", "Je calcule de tête", "Mental maths", ACC)
    y -= 2 * mm
    # consigne à gauche + astuce en pastille à droite (même hauteur)
    yb_con = consigne(c, x0, y,
                      "Answer before your friend counts to 3!",
                      "Réponds avant que ton camarade compte jusqu'à 3 !",
                      largeur - 66 * mm, taille=11)
    pil_w = 62 * mm
    px = x1 - pil_w
    py = yb_con + 0.5 * mm
    rrect(c, px, py, pil_w, y - py, 2, fill=GOLD_PALE, stroke=GOLD, lw=0.7)
    etoile(c, px + 4.5 * mm, (py + y) / 2, 2.6 * mm, fill=GOLD)
    text(c, px + 9.5 * mm, y - 3.4 * mm, "Astuce · Tip :", "Nunito-Bold", 8.5,
         HexColor("#8A5A16"))
    text(c, px + 9.5 * mm, y - 7.6 * mm, "4 × 6 = 4 × 5 + 4 = 20 + 4 = 24",
         "Nunito-Bold", 9, INK)
    y = yb_con - 2 * mm
    for i, (m, v) in enumerate(zip(MENTAL, ANS_C)):
        cxx = x0 + (i % 3) * col3
        yy = y - 9 * mm - (i // 3) * 9 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.5 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 12.5, INK)
        if corrige:
            rep(c, cxx + 26 * mm + (col3 - 34 * mm) / 2, yy,
                str(v), 10.5)
        else:
            ligne_points(c, cxx + 26 * mm, yy, col3 - 34 * mm, couleur=ACC)
    y = y - 9 * mm - 9 * mm
    assert y > y_bot + 4 * mm, f"page 24 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ PAGE 25 (droite)
def page_droite(c, corrige=False):
    x0, y_top, x1, y_bot = carte_page(c, W, H, page_gauche=False, numero=PAGES[1],
                                      niveau=NIV)
    y = entete(c)
    largeur = x1 - x0

    # ---------------- Bloc D · J'écoute (dictée au boulier)
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute",
                   "Listen — abacus dictation", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Your teacher says the calculation. Show it on the abacus, "
                 "then write the answer.",
                 "Ton enseignant dicte le calcul. Montre-le au boulier, puis "
                 "écris la réponse.", largeur, taille=11)
    y -= 2 * mm
    col_w = largeur / 4
    sb_w3 = 30 * mm
    sb_h3 = 17 * mm
    y_sor3 = y - sb_h3
    for i, d in enumerate(DICTEE):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 3, nombre=0,
                         couleur_active=ACC)
        text(c, cx + col_w / 2, y_sor3 - 4.2 * mm, d, "Nunito-Bold", 12, INK,
             align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 14 * mm, 12 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 11.6 * mm, str(ANS_D[i]), 10.5)
    y = y_sor3 - 22 * mm

    # ---------------- Bloc E · Je résous (4 problèmes variés)
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous", "Solve — word problems",
                   ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Read each problem. Show it on the abacus or draw, then write "
                 "the answer.",
                 "Lis chaque problème. Montre-le au boulier ou dessine, puis "
                 "écris la réponse.", largeur, taille=11)
    y -= 1.5 * mm
    # --- Problème 1 · Groupes égaux (paniers de mangues, avec dessin)
    ch1 = "Problème 1 · Groupes égaux"
    cw1 = tw(ch1, "Nunito-Bold", 8) + 5 * mm
    rrect(c, x0, y - 7.6 * mm, cw1, 4.8 * mm, 2.4 * mm, fill=ACC_P)
    text(c, x0 + cw1 / 2, y - 6.2 * mm, ch1, "Nunito-Bold", 8, OAK_DARK,
         align="c")
    qx = x0 + cw1 + 3 * mm
    text(c, qx, y - 3.4 * mm,
         "Each basket holds 4 mangoes. How many in 6 baskets? in 8 baskets?",
         "Nunito", 9, INK_SOFT)
    text(c, qx, y - 7.0 * mm,
         "Chaque panier contient 4 mangues. Combien dans 6 paniers ? "
         "dans 8 paniers ?", "Nunito-Bold", 9, INK)
    y -= 10.5 * mm
    pw = (largeur - 5 * 6 * mm) / 6
    ph = 12 * mm
    y_p = y - ph
    for i in range(6):
        px = x0 + i * (pw + 6 * mm)
        panier(c, px, y_p, pw, ph)
        for j in range(4):
            circle(c, px + pw * (0.22 + j * 0.19), y_p + ph * 0.74, pw * 0.085,
                   fill=HexColor("#E2725B"))
        text(c, px + pw / 2, y_p - 4.0 * mm, "4 mangues", "Nunito", 8, MUTED,
             align="c")
    y = y_p - 10.5 * mm
    # les deux phrases à compléter sur une seule rangée
    yy = y
    bx = x0 + 2 * mm
    for k, (lbl, valeur) in enumerate(zip(["4 × 6 =", "4 × 8 ="], ANS_E)):
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        boite_reponse(c, bxr, yy - 1.6 * mm, 13 * mm, 8.5 * mm)
        if corrige:
            rep(c, bxr + 6.5 * mm, yy + 0.7 * mm, str(valeur), 10)
        bx = bxr + 16.5 * mm + tw("mangues", "Nunito", 9.5) + 7 * mm
        text(c, bxr + 16.5 * mm, yy, "mangues", "Nunito", 9.5, MUTED)
    y = yy - 9 * mm
    # --- Problèmes 2 à 4 : comparaison, monnaie, deux étapes
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(PROBLEMES):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10, zone_txt)
        lh = 4.4 * mm
        y_fr0 = y - 3.8 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        for i, ln in enumerate(lignes):
            text(c, x0 + 9 * mm, y_fr0 - i * lh, ln, "Nunito-Bold", 10, INK)
        y_en = y_fr0 - (len(lignes) - 1) * lh - 4.8 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 8.5, OAK_DARK)
        # chip du type, à droite de la ligne EN
        chw = tw(chip, "Nunito-Bold", 8) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 8.5) + 3 * mm
        rrect(c, chx, y_en - 1.6 * mm, chw, 4.8 * mm, 2.4 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8,
             OAK_DARK, align="c")
        # boîte réponse + unité, centrées sur le bloc
        centre = (y - 1.5 * mm + y_en) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 4.6 * mm

    # ---------------- Défi
    rrect(c, x0, y - 9 * mm, largeur, 9 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.5 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 6.2 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 6.4 * mm, "4 ×", "Nunito-Bold", 13, INK)
    boite_reponse(c, dtx + tw("4 ×", "Nunito-Bold", 13) + 2 * mm, y - 7.4 * mm,
                  11 * mm, 8 * mm)
    if corrige:
        rep(c, dtx + tw("4 ×", "Nunito-Bold", 13) + 7.5 * mm, y - 4.9 * mm,
            str(ANS_DEFI), 10.5)
    tx2 = dtx + tw("4 ×", "Nunito-Bold", 13) + 16 * mm
    text(c, tx2, y - 6.4 * mm, "= 28", "Nunito-Bold", 13, INK)
    text(c, tx2 + tw("= 28", "Nunito-Bold", 13) + 4 * mm, y - 6.2 * mm,
         "Quel nombre manque ? · Which number is missing?", "Nunito", 10, OAK_DARK)
    y -= 12 * mm

    # ---------------- Bloc F · Je fais le point
    y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point",
                   "Self-check — tick what you can do", OAK)
    y -= 3.5 * mm
    items = [
        ("Je montre 4 × 7 au boulier.", "I can show 4 × 7 on the abacus."),
        ("Je récite la table de 4 jusqu'à 40.", "I can recite the table of 4 up to 40."),
        ("Je résous un problème avec la table de 4.", "I can solve a problem using the 4s."),
    ]
    for i, (fr_s, en_s) in enumerate(items):
        yy = y - 8 * mm - i * 9 * mm
        case_cocher(c, x0, yy - 1.2 * mm)
        text(c, x0 + 8 * mm, yy, fr_s, "Nunito-Bold", 12, INK)
        text(c, x0 + 8 * mm, yy - 4.6 * mm, en_s, "Nunito", 9.5, OAK_DARK)
    y = y - 2 * 9 * mm - 8 * mm - 6 * mm
    # autographie
    ligne_points(c, x0, y, 60 * mm, couleur=ACC)
    text(c, x0 + 64 * mm, y, "Ma signature · My signature",
         "Nunito", 9.5, MUTED)
    assert y > 16 * mm, f"page 25 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ assemblage
def main():
    path = os.path.join(OUT, "CE2_double_page_eleve.pdf")
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle("AICB · CE2 · Séance 9 — La table de 4 (pages 24–25)")
    c.setAuthor("Abacus International Center of Benin")
    page_gauche(c)
    c.showPage()
    page_droite(c)
    c.showPage()
    c.save()
    print("double page ->", path)
    # version corrigée pour le manuel de l'enseignant
    path_c = os.path.join(OUT, "CE2_double_page_eleve_corrige.pdf")
    c = canvas.Canvas(path_c, pagesize=(W, H))
    c.setTitle("AICB · CE2 · Séance 9 — pages 24–25 corrigées (manuel)")
    c.setAuthor("Abacus International Center of Benin")
    page_gauche(c, corrige=True)
    c.showPage()
    page_droite(c, corrige=True)
    c.showPage()
    c.save()
    print("double page corrigée ->", path_c)

if __name__ == "__main__":
    main()
