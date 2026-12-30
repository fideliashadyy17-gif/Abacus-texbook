#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Module M6 (S20–21 : sens de la division, l'inverse de ×).
MÉTHODE UCMAS (warizan) : on POSE le dividende à droite, le quotient se
construit À GAUCHE (1er chiffre ≥ diviseur → on saute une tige ; sinon
juste à gauche), puis on soustrait diviseur × chiffre du quotient.
S20 : partage équitable + warizan (quotient 1 chiffre, ×2–5) ;
S21 : familles ×÷ + warizan à 2 chiffres au quotient (84 ÷ 4 = 21),
+ Je fais le point (évaluation notée /8, fin M6).
Homework du livre : 12 calculs + LES 10 PROBLÈMES MOTS (identiques à la
fiche). Chaque réponse est CALCULÉE puis vérifiée.
"""
import os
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

# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    sp["tag"] = "Module 6 · Division (classe)"
    if S == 20:
        sp["titre"] = ("Le sens de ÷", "The meaning of ÷")
        sp["ligne"] = ("Dividende à droite, quotient à gauche ; 1er "
                       "chiffre ≥ diviseur : saute une tige.",
                       "Set the dividend right, build the quotient left; "
                       "1st digit ≥ divisor: skip one rod.")
        sp["demo"] = (12, 3, 4)                 # 12 ÷ 3 = 4 car 3 × 4 = 12
        sp["b_fam"] = [(3, 4, 12), (5, 2, 10), (4, 3, 12), (5, 3, 15),
                       (2, 6, 12), (2, 4, 8)]
        for a, b, p in sp["b_fam"]:
            assert a * b == p and p // a == b and p // b == a
        sp["mental"] = ["6÷2", "12÷3", "10÷5", "8÷4", "9÷3", "15÷5"]
        sp["ans_c"] = [3, 4, 2, 2, 3, 3]
        sp["astuce"] = "12 ÷ 3 = 4 car 3 × 4 = 12"
        sp["dictee"] = [("douze divisé par trois", "Twelve divided by "
                         "three", 4),
                        ("dix divisé par cinq", "Ten divided by five", 2),
                        ("quinze divisé par trois", "Fifteen divided by "
                         "three", 5),
                        ("huit divisé par quatre", "Eight divided by four",
                         2)]
        sp["p1"] = dict(chip="Problème 1 · Partage équitable",
                        q_en="12 mangoes shared into 3 equal baskets. How "
                             "many in each? into 2 baskets?",
                        q_fr="12 mangues partagées en 3 paniers égaux. "
                             "Combien par panier ? en 2 paniers ?",
                        share=(12, 3), unite="paniers")
        assert 12 % 3 == 0 and 12 // 3 == 4 and 12 % 2 == 0 and 12 // 2 == 6
        sp["problemes"] = [
            ("Partage", "8 billes en 2 sacs égaux. Combien par sac ?",
             "8 marbles into 2 equal bags.", "billes", 8 // 2),
            ("Inverse", "3 × 4 = 12, donc 12 ÷ 3 = ?",
             "3 × 4 = 12, so 12 ÷ 3 = ?", "réponse", 4),
            ("Deux étapes", "15 cartes en 3 parts égales, puis 1 de plus "
             "chacun.",
             "15 cards in 3 equal shares, then 1 more each.", "cartes",
             15 // 3 + 1),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 8 ; table de 2 donne 4 ; pose 4 à gauche, "
            "soustrais 8.",
            "Aide · Help : 12 ÷ 3 : 3 × 4 = 12 ; pose 4 à gauche, "
            "soustrais 12.",
            "Aide · Help : 15 ÷ 3 = 5 ; + 1 = 6 · partage, puis plus.",
        ]
        sp["defi"] = ("", "× 3", 15, 5)
        assert 5 * 3 == 15
        sp["h_t1"] = "1 · Partage 12 objets en 3 groupes égaux."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("6÷2", 3), ("8÷4", 2), ("10÷5", 2), ("12÷3", 4),
                    ("9÷3", 3), ("14÷2", 7), ("15÷3", 5), ("16÷4", 4),
                    ("18÷6", 3), ("12÷4", 3), ("20÷5", 4), ("25÷5", 5)]
        sp["h_pb"] = [
            ("Partage", "12 bonbons en 3 sacs égaux : par sac ?",
             "12 sweets into 3 equal bags.", "bonbons", 4),
            ("Partage", "10 billes en 5 sacs égaux : par sac ?",
             "10 marbles into 5 equal bags.", "billes", 2),
            ("Inverse", "5 × 3 = 15, donc 15 ÷ 5 = ?",
             "5 × 3 = 15, so 15 ÷ 5 = ?", "réponse", 3),
            ("Deux étapes", "18 cartes en 3 parts, puis 1 de plus.",
             "18 cards in 3 shares, then 1 more.", "cartes", 7),
            ("Temps", "14 jours de repassage en 2 semaines : par "
             "semaine ?",
             "14 ironing days in 2 weeks.", "jours", 7),
            ("Périmètre", "Un carré a un périmètre de 20 cm : côté ?",
             "Square, perimeter 20 cm.", "cm", 5),
            ("Facteur manquant", "□ × 4 = 16. Quel est le facteur ?",
             "□ × 4 = 16. Find the factor.", "facteur", 4),
            ("Masses", "15 kg de riz en 3 sacs égaux : par sac ?",
             "15 kg of rice into 3 bags.", "kg", 5),
            ("Classe", "24 élèves en 4 groupes : par groupe ?",
             "24 pupils into 4 groups.", "élèves", 6),
            ("Contenants", "30 œufs en 6 casiers égaux : par casier ?",
             "30 eggs into 6 crates.", "œufs", 5),
        ]
        assert 18 // 3 + 1 == 7 and 20 // 4 == 5 and 14 // 2 == 7
        sp["f"] = [("Je partage en groupes égaux.",
                    "I share into equal groups."),
                   ("Je connais le symbole ÷.",
                    "I know the ÷ symbol."),
                   ("Je vérifie avec × : 3 × 4 = 12.",
                    "I check with ×: 3 × 4 = 12."),
                   ("Je trouve « combien dans chaque ».",
                    "I find « how many in each ».")]
    else:  # 21
        sp["titre"] = ("÷ : l'inverse de ×", "Division: the inverse of ×")
        sp["ligne"] = ("84 ÷ 4 : 8 ≥ 4 : 2 (on saute une tige) ; puis "
                       "4 ≥ 4 : 1. Quotient 21.",
                       "84 ÷ 4: 8 ≥ 4 gives 2 (skip one rod); then 4 ≥ 4 gives "
                       "1. Quotient 21.")
        sp["demo"] = (42, 6, 7)                 # 42 ÷ 6 = 7 car 6 × 7 = 42
        sp["demo2"] = (84, 4, 21)               # warizan : 2 chiffres au quotient
        sp["b_fam"] = [(6, 7, 42), (8, 6, 48), (9, 4, 36), (7, 5, 35)]
        for a, b, p in sp["b_fam"]:
            assert a * b == p and p // a == b and p // b == a
        sp["mental"] = ["42÷6", "48÷8", "36÷9", "56÷7", "63÷9", "45÷5"]
        sp["ans_c"] = [7, 6, 4, 8, 7, 9]
        sp["astuce"] = "42 ÷ 6 = 7 car 6 × 7 = 42"
        sp["dictee"] = [("quarante-deux divisé par six",
                         "Forty-two divided by six", 7),
                        ("trente-six divisé par neuf",
                         "Thirty-six divided by nine", 4),
                        ("cinquante-six divisé par sept",
                         "Fifty-six divided by seven", 8),
                        ("soixante-trois divisé par neuf",
                         "Sixty-three divided by nine", 7)]
        sp["p1"] = dict(chip="Problème 1 · Boîtes égales",
                        q_en="48 cards shared into 6 equal boxes. How many "
                             "in each? into 8 boxes?",
                        q_fr="48 cartes partagées en 6 boîtes égales. "
                             "Combien par boîte ? en 8 boîtes ?",
                        share=(48, 6), unite="boîtes")
        assert 48 % 6 == 0 and 48 // 6 == 8 and 48 % 8 == 0 and 48 // 8 == 6
        sp["problemes"] = [
            ("Partage", "54 billes en 6 sacs égaux. Combien par sac ?",
             "54 marbles into 6 equal bags.", "billes", 9),
            ("Au boulier", "84 billes en 4 sacs égaux. Combien par sac ?",
             "84 marbles into 4 equal bags.", "billes", 21),
            ("Deux étapes", "45 oranges en 5 paniers, puis 2 mangées.",
             "45 oranges in 5 baskets, then 2 eaten.", "oranges",
             45 // 5 - 2),
        ]
        sp["aide234"] = [
            "Aide · Help : pose 54 ; table de 6 donne 9 ; pose 9 à gauche, "
            "soustrais 54.",
            "Aide · Help : 84 ÷ 4 : 8 ÷ 4 = 2 ; 4 ÷ 4 = 1, soit 21 · saute "
            "une tige.",
            "Aide · Help : 45 ÷ 5 = 9 ; − 2 = 7 · partage, puis moins.",
        ]
        sp["defi"] = ("", "× 8", 56, 7)
        assert 7 * 8 == 56
        sp["h_t1"] = "1 · Récite une famille : 6 × 7 = 42, 42 ÷ 6, 42 ÷ 7."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("42÷6", 7), ("48÷8", 6), ("36÷9", 4), ("56÷7", 8),
                    ("54÷9", 6), ("63÷9", 7), ("49÷7", 7), ("64÷8", 8),
                    ("35÷5", 7), ("72÷9", 8), ("54÷6", 9), ("48÷6", 8)]
        sp["h_pb"] = [
            ("Partage", "42 billes en 6 sacs égaux : par sac ?",
             "42 marbles into 6 equal bags.", "billes", 7),
            ("Partage", "63 cartes en 9 paquets : par paquet ?",
             "63 cards into 9 packs.", "cartes", 7),
            ("Inverse", "8 × 6 = 48, donc 48 ÷ 8 = ?",
             "8 × 6 = 48, so 48 ÷ 8 = ?", "réponse", 6),
            ("Au boulier", "84 billes en 4 sacs égaux : par sac ?",
             "84 marbles into 4 equal bags.", "billes", 21),
            ("Temps", "72 pages en 8 jours : par jour ?",
             "72 pages in 8 days.", "pages", 9),
            ("Périmètre", "Un carré a un périmètre de 36 cm : côté ?",
             "Square, perimeter 36 cm.", "cm", 9),
            ("Facteur manquant", "□ × 8 = 56. Quel est le facteur ?",
             "□ × 8 = 56. Find the factor.", "facteur", 7),
            ("Masses", "48 kg en 8 sacs égaux : par sac ?",
             "48 kg into 8 bags.", "kg", 6),
            ("Classe", "45 élèves en 9 groupes : par groupe ?",
             "45 pupils into 9 groups.", "élèves", 5),
            ("Contenants", "64 œufs en 8 casiers égaux : par casier ?",
             "64 eggs into 8 crates.", "œufs", 8),
        ]
        assert 84 // 4 == 21 and 63 // 9 == 7 and 48 // 8 == 6
        sp["f"] = None
        sp["f_tag"] = "Division, tables 2–9 · 1 pt each"
        sp["eval"] = [("42÷6", 7), ("48÷8", 6), ("36÷4", 9), ("56÷7", 8),
                      ("63÷9", 7), ("45÷9", 5), ("72÷8", 9), ("40÷5", 8)]
    # --- vérifications transversales
    for lbl, v in sp["hw"]:
        assert len(sp["hw"]) == 12
        a, b = [int(t) for t in lbl.split("÷")]
        assert a % b == 0 and a // b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        a, b = [int(t) for t in m.split("÷")]
        assert a % b == 0 and a // b == v, m
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    assert len(sp["h_pb"]) == 10
    for _ty, _fr, _en, _u, _a in sp["h_pb"]:
        assert isinstance(_a, int) and _a > 0 and len(_fr) > 10
    if S == 21:
        _t, _d, _q = sp["demo2"]
        assert _t % _d == 0 and _t // _d == _q == 21
    return sp

SEANCES = {S: make_spec(S) for S in (20, 21)}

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
def strip_warizan(c, x, y_top, total, tiges, nb_fin, capt1, capt2, chip_txt,
                  fw, fh):
    """Mini-démo warizan UCMAS : [dividende] →(chip)→ [quotient à gauche]."""
    chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
    f2x = x + fw + 5 * mm + chw + 5 * mm
    dessiner_soroban(c, x, y_top - fh, fw, fh, tiges, nombre=total,
                     valeur_visible=False)
    chx = x + fw + 5 * mm
    rrect(c, chx, y_top - fh / 2 - 2.4 * mm, chw, 4.8 * mm, 2.4 * mm,
          fill=ACC)
    text(c, chx + chw / 2, y_top - fh / 2 - 1.0 * mm, chip_txt,
         "Nunito-Bold", 8.5, BLANC, align="c")
    dessiner_soroban(c, f2x, y_top - fh, fw, fh, tiges, nombre=nb_fin,
                     valeur_visible=False)
    text(c, x + fw / 2, y_top - fh - 3.4 * mm, capt1, "Nunito-Bold", 7.5,
         MUTED, align="c")
    text(c, f2x + fw / 2, y_top - fh - 3.4 * mm, capt2, "Nunito-Bold", 7.5,
         OAK_DARK, align="c")
    return 2 * fw + 10 * mm + chw


def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    total, groups, quot = sp["demo"]
    y = consigne(c, x0, y,
                 f"Share {total} into {groups} equal groups. Abacus: set "
                 f"{total}, ×{groups} table gives {quot}, subtract.",
                 f"Partager {total} en {groups} groupes égaux. Boulier : "
                 f"pose {total}, table de {groups} donne {quot}, soustrais.",
                 largeur, taille=11.5)
    y -= 1.0 * mm
    if S == 20:
        # rangée : partage dessiné (gauche) + warizan au boulier (droite)
        gh = 12 * mm
        fw, fh = 26 * mm, 12 * mm
        chip_txt = f"÷ {groups} · − {groups * quot}"
        chw = tw(chip_txt, "Nunito-Bold", 8.5) + 4 * mm
        strip_w = 2 * fw + 10 * mm + chw
        label_w = 12 * mm
        gap_g = 4 * mm
        zone_b = largeur - strip_w - 7 * mm - label_w
        gw = (zone_b - (groups - 1) * gap_g) / groups
        assert gw >= 17 * mm, f"boîtes trop étroites : {gw / mm:.1f} mm"
        for g in range(groups):
            gx = x0 + label_w + g * (gw + gap_g)
            rrect(c, gx, y - gh, gw, gh, 1.8, fill=BLANC, stroke=ACC, lw=0.9)
            step = min(4.6 * mm, (gw - 6 * mm) / quot)
            x_dots = gx + (gw - (quot - 1) * step) / 2
            for d in range(quot):
                circle(c, x_dots + d * step, y - gh / 2, 1.5 * mm, fill=ACC)
            text(c, gx + gw / 2, y - gh - 3.6 * mm, f"{quot}",
                 "Nunito-Bold", 9.5, MUTED, align="c")
        text(c, x0 + 0.5 * mm, y - gh / 2 - 1.4 * mm, f"{total} ·",
             "Nunito-ExtraBold", 11, INK)
        assert strip_warizan(c, x1 - strip_w, y, total, 3, 100 * quot,
                             f"{total} : dividende", f"{quot} : quotient",
                             chip_txt, fw, fh) <= strip_w + 0.5
        y_eq = y - gh - 9.4 * mm
        t1 = f"{total} ÷ {groups} = {quot}"
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        t2 = f"car {groups} × {quot} = {total}"
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        y = y_eq - 6.4 * mm
    else:
        # deux mini-démos warizan : 42 ÷ 6 (1 chiffre) puis 84 ÷ 4 (2 chiffres)
        fw, fh = 26 * mm, 12 * mm
        d_total, d_groups, d_quot = sp["demo"]
        t_total, t_div, t_quot = sp["demo2"]
        w1 = strip_warizan(c, x0, y, d_total, 3, 100 * d_quot,
                           f"{d_total} : dividende",
                           f"{d_quot} : quotient à gauche",
                           f"÷ {d_groups}", fw, fh)
        w2 = strip_warizan(c, x0 + w1 + 6 * mm, y, t_total, 4, t_quot * 100,
                           f"{t_total} : dividende",
                           f"{t_quot} : quotient (2 puis 1)",
                           f"÷ {t_div}", fw, fh)
        assert w1 + 6 * mm + w2 <= largeur, "démos warizan trop larges"
        y_eq = y - fh - 9.4 * mm
        t1 = f"{d_total} ÷ {d_groups} = {d_quot}"
        text(c, x0, y_eq, t1, "Nunito-Bold", 12, INK)
        t2 = f"car {d_groups} × {d_quot} = {d_total} · chaque × donne deux ÷"
        text(c, x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm, y_eq, t2,
             "Nunito-ExtraBold", 12.5, OAK_DARK)
        assert x0 + tw(t1, "Nunito-Bold", 12) + 4 * mm + \
            tw(t2, "Nunito-ExtraBold", 12.5) <= x1
        y = y_eq - 6.4 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=9.5)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    if S == 20:
        y = consigne(c, x0, y,
                     "Write the quotient. Check with × on the abacus.",
                     "Écris le quotient. Vérifie avec × au boulier.",
                     largeur, taille=11)
        y -= 1.4 * mm
        col3 = largeur / 3
        for i, (a, b, prod) in enumerate(sp["b_fam"]):
            cx = x0 + (i % 3) * col3
            yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            lead = f"{prod} ÷ {a} ="
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 12, INK)
            bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, bx, yy - 1.9 * mm, 8 * mm, 6.6 * mm, fill=BLANC)
            if corrige:
                rep(c, bx + 4 * mm, yy + 0.6 * mm, str(b), 10.5)
            text(c, bx + 10 * mm, yy, f"car {a} × {b} = {prod}",
                 "Nunito", 8.5, MUTED)
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    else:
        y = consigne(c, x0, y,
                     "Each product gives two divisions. Complete both.",
                     "Chaque produit donne deux divisions. Complète les "
                     "deux.", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (a, b, prod) in enumerate(sp["b_fam"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            lead = f"{a} × {b} = {prod}"
            text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11.5, INK)
            tx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11.5) + 2 * mm
            for a2, b2 in [(prod, a), (prod, b)]:
                lbl = f"{a2} ÷ {b2} ="
                text(c, tx, yy, lbl, "Nunito-Bold", 10.5, INK)
                tx += tw(lbl, "Nunito-Bold", 10.5) + 1 * mm
                boite_reponse(c, tx, yy - 1.9 * mm, 7 * mm, 6.2 * mm,
                              fill=BLANC)
                if corrige:
                    rep(c, tx + 3.5 * mm, yy + 0.6 * mm,
                        str(a2 // b2), 9.5)
                tx += 9 * mm
            assert tx <= cx + col2 - 6 * mm, f"déborde B : {prod}"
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
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 13, INK)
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
        y -= 13.2 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Signature · Signature", "Nunito", 9.5,
             MUTED)
        y -= 4.4 * mm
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
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute",
                   "Listen — abacus dictation", ACC)
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 "Divide on your abacus: set it, × table, quotient left, "
                 "subtract.",
                 "Fais la division au boulier : pose, table de ×, quotient "
                 "à gauche, soustrais.",
                 largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    sb_w3, sb_h3 = 32 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 4, nombre=0,
                         couleur_active=ACC)
        text(c, cx + col_w / 2, y_sor3 - 3.8 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        text(c, cx + col_w / 2, y_sor3 - 6.8 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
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
                 "Do each division on your abacus first, then write the "
                 "answer.",
                 "Fais chaque division au boulier d'abord, puis écris la "
                 "réponse.",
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
    y -= 8.8 * mm
    if "boxes" in p1:
        nb, g1, g2, cap = p1["boxes"]
        nbox = max(g1, g2)
        pw = (largeur - 5 * 6 * mm) / nbox
        ph = 8.2 * mm
        y_p = y - ph
        for i in range(nbox):
            px = x0 + i * (pw + 6 * mm)
            rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
                  stroke=HexColor("#B97745"), lw=0.6)
            arc(c, px, y_p + ph * 0.45, pw, ph * 0.75, 0, 180,
                HexColor("#B97745"), 0.8)
            chw_ = tw(str(nb), "Nunito-ExtraBold", 9) + 3.6 * mm
            rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
                  2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
            text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, str(nb),
                 "Nunito-ExtraBold", 9, INK, align="c")
            text(c, px + pw / 2, y_p - 4.0 * mm, f"{nb} {cap}", "Nunito",
                 8.5, MUTED, align="c")
        y = y_p - 11.8 * mm
        if "rows" in p1:
            rows = p1["rows"]
            for _lbl, _v in rows:
                assert eval(_lbl.replace("×", "*").replace("=", "").strip()) \
                    == _v, _lbl
        else:
            rows = [(f"{nb} × {g1} =", nb * g1), (f"{nb} × {g2} =", nb * g2)]
            assert nb * g1 == p1["boxes"][0] * p1["boxes"][1]
    elif "share" in p1:
        total, groups = p1["share"]
        quot = total // groups
        assert total % groups == 0
        lab_w = (16 if groups >= 5 else 10) * mm
        gap_g = (5 if groups <= 4 else 4) * mm
        pw = (largeur - lab_w - (groups - 1) * gap_g) / groups
        ph = 7.6 * mm
        y_p = y - ph
        text(c, x0 + 1 * mm, y_p + ph / 2 - 1.4 * mm, f"{total}",
             "Nunito-ExtraBold", 11, INK)
        for i in range(groups):
            px = x0 + lab_w + i * (pw + gap_g)
            rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
                  stroke=HexColor("#B97745"), lw=0.6)
            arc(c, px, y_p + ph * 0.45, pw, ph * 0.75, 0, 180,
                HexColor("#B97745"), 0.8)
            chw_ = tw("?", "Nunito-ExtraBold", 9) + 3.6 * mm
            rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
                  2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
            text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, "?",
                 "Nunito-ExtraBold", 9, INK, align="c")
            text(c, px + pw / 2, y_p - 4.0 * mm, "égaux · equal", "Nunito",
                 8.5, MUTED, align="c")
        y = y_p - 10.0 * mm
        rows = [(f"{total} ÷ {groups} =", quot), (f"{total} ÷ {quot} =", groups)]
        assert quot * groups == total
    else:
        filled, empty = p1["beads"]
        r = 2.4 * mm
        for i in range(filled + empty):
            cx = x0 + 3 * mm + i * 7 * mm
            if i < filled:
                circle(c, cx, y - 5 * mm, r, fill=ACC)
            else:
                circle(c, cx, y - 5 * mm, r, fill=BLANC, stroke=LINE, lw=0.8)
        text(c, x0 + 3 * mm + (filled + empty) * 7 * mm + 4 * mm,
             y - 6.6 * mm, f"{filled} + {empty} perles · beads",
             "Nunito", 9, MUTED)
        y = y - 11.8 * mm
        rows = [(f"{filled} + {empty} =", filled + empty)]
    yy = y
    bx = x0 + 2 * mm
    for lbl, val in rows:
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, 13 * mm, 7.5 * mm)
        if corrige:
            rep(c, bxr + 6.5 * mm, yy + 0.6 * mm, str(val), 10)
        text(c, bxr + 16.5 * mm, yy, p1["unite"], "Nunito", 9.5, MUTED)
        bx = bxr + 16.5 * mm + tw(p1["unite"], "Nunito", 9.5) + 7 * mm
    y = yy - 6.8 * mm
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
    col6 = largeur / 6
    row1 = y - 7.0 * mm
    row2 = row1 - 9.0 * mm
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 6) * col6
        yy = row1 if i < 6 else row2
        text(c, cxx, yy, lbl, "Nunito-Bold", 10, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10) + 1.2 * mm, yy, "=",
             "Nunito-Bold", 10, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10) + 4.0 * mm
        boite_reponse(c, bxr, yy - 0.8 * mm, 8 * mm, 6 * mm)
        assert bxr + 8 * mm <= cxx + col6 - 1 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4 * mm, yy + 0.9 * mm, str(v), 10)
    grid_bottom = row2 - 5.6 * mm
    lab_y = grid_bottom - 3.8 * mm
    text(c, x0, lab_y, "3 · Problèmes · Word problems",
         "Nunito-ExtraBold", 9.5, OAK)
    rows_top = lab_y - 5.0 * mm
    pitch = 4.8 * mm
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
    for S in (20, 21):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
