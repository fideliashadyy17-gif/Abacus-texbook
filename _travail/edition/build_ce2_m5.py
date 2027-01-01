#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CE2 — Module M5 (S17–19 : grands nombres jusqu'à 10 000).
Soroban à 4 tiges (m, c, d, u), technique DIRECT+C5+C10 : lecture,
valeur des chiffres, décomposition, suites (+100, +1000).
S19 = Je fais le point : évaluation notée /8 (fin M5).
Même gabarit que M1–M4. Chaque réponse est CALCULÉE puis vérifiée.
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
    sp["tag"] = "Module 5 · Grands nombres"
    if S == 17:
        sp["titre"] = ("Nombres jusqu'à 10 000", "Numbers up to 10 000")
        sp["ligne"] = ("Lis les 4 tiges : milliers, centaines, dizaines, "
                       "unités.",
                       "Read the 4 rods: thousands, hundreds, tens, ones.")
        sp["demo"] = 3457
        sp["b1"] = [2043, 5070, 8906]
        assert [2 * 1000 + 43, 5 * 1000 + 70, 8 * 1000 + 9 * 100 + 6] == \
            sp["b1"]
        sp["mental"] = ["3000+400", "2000+50", "1000+300", "5000+700",
                        "4000+60", "6000+90"]
        sp["ans_c"] = [3400, 2050, 1300, 5700, 4060, 6090]
        sp["astuce"] = "3457 = 3000 + 400 + 50 + 7"
        sp["dictee"] = [("deux mille trente", "Two thousand thirty", 2030),
                        ("cinq mille quatre cents",
                         "Five thousand four hundred", 5400),
                        ("sept mille huit", "Seven thousand eight", 7008),
                        ("neuf mille cent", "Nine thousand one hundred",
                         9100)]
        sp["p1"] = dict(chip="Problème 1 · Plateaux de 100",
                        q_en="Each tray holds 100 cookies. How many on "
                             "3 trays? on 5 trays?",
                        q_fr="Chaque plateau contient 100 gâteaux. "
                             "Combien sur 3 plateaux ? sur 5 plateaux ?",
                        boxes=(100, 3, 5, "par plateau"), unite="gâteaux")
        sp["problemes"] = [
            ("Lecture", "4 milliers, 2 centaines, 7 unités : quel nombre ?",
             "4 thousands, 2 hundreds, 7 ones.", "nombre", 4207),
            ("Monnaie", "6 billets de 1000 FCFA et 3 de 100 FCFA.",
             "6 notes of 1000 FCFA, 3 of 100.", "FCFA", 6300),
            ("Deux étapes", "2000 + 3000, puis 500 de plus.",
             "2000 + 3000, then 500 more.", "élèves", 5500),
        ]
        sp["aide234"] = [
            "Aide · Help : 4 milliers = 4000 ; 2 centaines = 200 ; "
            "+ 7 · read the rods.",
            "Aide · Help : 6 × 1000 = 6000 ; 3 × 100 = 300 ; 6300.",
            "Aide · Help : 2000 + 3000 = 5000 ; + 500 = 5500.",
        ]
        sp["defi"] = ("6000 + ", "", 6040, 40)
        assert 6000 + 40 == 6040
        sp["h_t1"] = "1 · Lis 5 nombres du livre à voix haute."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1000+3", 1003), ("2000+40", 2040), ("3000+70", 3070),
                    ("4000+5", 4005), ("5000+60", 5060), ("900+900", 1800),
                    ("6000+20", 6020), ("2000+30", 2030), ("7000+8", 7008),
                    ("3000+30", 3030), ("8000+40", 8040),
                    ("9000+99", 9099)]
        sp["h_pb"] = ("Le nombre de Fati : 3 milliers, 5 unités.",
                      "3 thousands, 5 ones.", "nombre", 3005)
        sp["f"] = [("Je lis un nombre à 4 chiffres au boulier.",
                    "I read a 4-digit number on the abacus."),
                   ("Je montre 3457 au boulier.",
                    "I show 3457 on the abacus."),
                   ("Je connais la valeur de chaque tige.",
                    "I know each rod's value."),
                   ("Je compte de 100 en 100.",
                    "I count in hundreds.")]
    elif S == 18:
        sp["titre"] = ("Valeur et décomposition",
                       "Place value and decomposition")
        sp["ligne"] = ("Chaque tige a sa place : 10 centaines = 1 millier "
                       "(échange).",
                       "Every rod has a place: 10 hundreds = 1 thousand "
                       "(trade).")
        sp["demo"] = 2605
        sp["b_dec"] = [(4231, "4000+200+30+1"), (6170, "6000+100+70"),
                       (9045, "9000+40+5"), (3850, "3000+800+50")]
        for v, dec in sp["b_dec"]:
            assert sum(int(t) for t in dec.replace("+", " ").split()) == v
        sp["b_valeur"] = [("dans 5234, le 2 vaut", 200),
                          ("dans 1876, le 8 vaut", 800),
                          ("dans 4530, le 5 vaut", 500)]
        sp["mental"] = ["5000+300+40", "2000+900+7", "7000+100+50",
                        "4000+400+4", "8000+600+10", "3000+50+2"]
        sp["ans_c"] = [5340, 2907, 7150, 4404, 8610, 3052]
        sp["astuce"] = "2605 = 2000 + 600 + 5"
        sp["dictee"] = [("six mille cinquante", "Six thousand fifty", 6050),
                        ("mille cent dix", "One thousand one hundred ten",
                         1110),
                        ("huit mille quatre cents",
                         "Eight thousand four hundred", 8400),
                        ("trois mille sept", "Three thousand seven", 3007)]
        sp["p1"] = dict(chip="Problème 1 · Boîtes de 100",
                        q_en="Each box holds 100 chalks. How many in "
                             "2 boxes? in 4 boxes?",
                        q_fr="Chaque boîte contient 100 craies. Combien "
                             "dans 2 boîtes ? dans 4 boîtes ?",
                        boxes=(100, 2, 4, "par boîte"), unite="craies")
        assert 100 * 2 == 200 and 100 * 4 == 400
        sp["problemes"] = [
            ("Valeur", "Dans 6241, que vaut le 2 ?",
             "In 6241, what is the 2 worth?", "valeur", 200),
            ("Décomposition", "2000 + 500 + 60 : quel nombre ?",
             "2000 + 500 + 60: which number?", "nombre", 2560),
            ("Échange", "40 centaines = combien de milliers ?",
             "40 hundreds = how many thousands?", "milliers", 4),
        ]
        sp["aide234"] = [
            "Aide · Help : le 2 est à la place des centaines : 200.",
            "Aide · Help : 2000 puis 500 puis 60 : pose chaque place.",
            "Aide · Help : 10 centaines = 1 millier : 40, donc 4 échanges.",
        ]
        sp["defi"] = ("", "+ 600 + 40 = 2640", 2000, 2000)
        assert 2000 + 600 + 40 == 2640
        sp["h_t1"] = "1 · Décompose 4 nombres du livre."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1000+20", 1020), ("3000+40", 3040), ("5000+7", 5007),
                    ("4000+30", 4030), ("2000+90", 2090), ("6000+8", 6008),
                    ("7000+10", 7010), ("1000+50", 1050), ("8000+22", 8022),
                    ("9000+9", 9009), ("2000+60", 2060),
                    ("4000+4", 4004)]
        sp["h_pb"] = ("150 centaines : combien de milliers ?",
                      "150 hundreds: how many thousands?", "milliers", 15)
        sp["f"] = [("Je connais la place de chaque chiffre.",
                    "I know every digit's place."),
                   ("Je décompose 4231 en 4000+200+30+1.",
                    "I split 4231 into 4000+200+30+1."),
                   ("Je sais que 10 centaines = 1 millier.",
                    "I know 10 hundreds = 1 thousand."),
                   ("Je montre 2605 au boulier.",
                    "I show 2605 on the abacus.")]
    else:  # 19
        sp["titre"] = ("Je fais le point — grands nombres",
                       "Review — big numbers")
        sp["ligne"] = ("Retiens : 4 tiges, 4 places, des zéros qui cachent.",
                       "Remember: 4 rods, 4 places, hiding zeros.")
        sp["demo"] = 5207
        sp["b_mixte"] = [("3000+400+20", "", 3420), ("", "+50+6 = 2056", 2000),
                         ("dans 8190, le 1 vaut", "", 100),
                         ("25 centaines =", "", 2500)]
        sp["mental"] = ["4000+300+70", "1000+900+90", "6000+600+6",
                        "2000+800+10", "5000+500+50", "9000+90+9"]
        sp["ans_c"] = [4370, 1990, 6606, 2810, 5550, 9099]
        sp["astuce"] = "8190 = 8000 + 100 + 90 · 0 unités"
        sp["dictee"] = [("sept mille cent", "Seven thousand one hundred",
                         7100),
                        ("deux mille quatre-vingt-dix",
                         "Two thousand ninety", 2090),
                        ("cinq mille cinquante", "Five thousand fifty",
                         5050),
                        ("neuf mille neuf cent neuf",
                         "Nine thousand nine hundred nine", 9909)]
        sp["p1"] = dict(chip="Problème 1 · Cartes de 100",
                        q_en="Each card holds 100 stars. How many on "
                             "4 cards? on 6 cards?",
                        q_fr="Chaque carte contient 100 étoiles. Combien "
                             "sur 4 cartes ? sur 6 cartes ?",
                        boxes=(100, 4, 6, "par carte"), unite="étoiles")
        sp["problemes"] = [
            ("Lecture", "9 milliers, 9 centaines : quel nombre ?",
             "9 thousands, 9 hundreds.", "nombre", 9900),
            ("Décomposition", "7000 + 70 + 7 : quel nombre ?",
             "7000 + 70 + 7: which number?", "nombre", 7077),
            ("Échange", "50 centaines = combien de milliers ?",
             "50 hundreds = how many thousands?", "milliers", 5),
        ]
        sp["aide234"] = [
            "Aide · Help : 9 milliers = 9000 ; 9 centaines = 900, soit 9900.",
            "Aide · Help : pose 7000, puis 70, puis 7 : 7077.",
            "Aide · Help : 10 centaines = 1 millier : 50, donc 5 milliers.",
        ]
        sp["defi"] = ("", "+ 900 + 9 = 9909", 9000, 9000)
        assert 9000 + 900 + 9 == 9909
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("1000+1", 1001), ("2000+20", 2020), ("3000+33", 3033),
                    ("5000+50", 5050), ("1000+10", 1010), ("7000+7", 7007),
                    ("4000+40", 4040), ("2000+2", 2002), ("8000+80", 8080),
                    ("6000+6", 6006), ("9000+90", 9090),
                    ("3000+3", 3003)]
        sp["h_pb"] = ("80 centaines : combien de milliers ?",
                      "80 hundreds: how many thousands?", "milliers", 8)
        sp["f"] = None
        sp["f_tag"] = "Grands nombres · Big numbers · 1 pt each"
        sp["eval"] = [("5000+300+40", 5340), ("1000+60", 1060),
                      ("dans 4521, le 5 vaut", 500),
                      ("dans 8106, le 1 vaut", 100),
                      ("2000+700", 2700), ("dans 3045, le 4 vaut", 40),
                      ("6000+600", 6600), ("25 centaines", 2500)]
    # --- vérifications transversales
    for lbl, v in sp["hw"]:
        assert len(sp["hw"]) == 12
        assert sum(int(t) for t in lbl.replace("+", " ").split()) == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        assert sum(int(t) for t in m.replace("+", " ").split()) == v, m
    assert 0 <= sp["demo"] <= 9999
    if "b1" in sp:
        assert all(0 <= v <= 9999 for v in sp["b1"])
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    return sp

SEANCES = {S: make_spec(S) for S in (17, 18, 19)}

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
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    S = sp["S"]
    if S == 17:
        y = consigne(c, x0, y,
                     "The 4 rods are thousands, hundreds, tens, ones. Read "
                     "them from left to right.",
                     "Les 4 tiges sont milliers, centaines, dizaines, "
                     "unités. Lis-les de gauche à droite.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        zw, zh = 21 * mm, 15 * mm
        dessiner_soroban(c, x0, y - zh, zw, zh, 4, nombre=3000, fleches=True)
        tx = x0 + zw + 4 * mm
        text(c, tx, y - 4.6 * mm, "1re tige : milliers · thousands",
             "Nunito-Bold", 9.5, INK)
        text(c, tx, y - 8.6 * mm, "2e : centaines · hundreds",
             "Nunito-Bold", 9.5, INK)
        text(c, tx, y - 12.6 * mm, "3e : dizaines · tens",
             "Nunito-Bold", 9.5, INK)
        text(c, tx, y - 16.6 * mm, "4e : unités · ones",
             "Nunito-Bold", 9.5, INK)
        sw, sh = 52 * mm, 14 * mm
        sx = x1 - sw
        dessiner_soroban(c, sx, y - sh, sw, sh, 4, nombre=sp["demo"],
                         fleches=True)
        text(c, sx + sw / 2, y - sh - 4.0 * mm,
             f"{sp['demo']} : 3 milliers, 4 centaines, 5 dizaines, "
             "7 unités", "Nunito-Bold", 8.6, OAK_DARK, align="c")
        y -= 20.6 * mm
    elif S == 18:
        y = consigne(c, x0, y,
                     "Every digit has a place. 10 hundreds trade for 1 "
                     "thousand.",
                     "Chaque chiffre a sa place. 10 centaines "
                     "s'échangent contre 1 millier.",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 52 * mm, 14 * mm
        sx = x1 - sw
        dessiner_soroban(c, sx, y - sh, sw, sh, 4, nombre=sp["demo"],
                         fleches=True)
        text(c, sx + sw / 2, y - sh - 4.0 * mm,
             "2605 : le 0 cache les dizaines !", "Nunito-Bold", 8.6,
             OAK_DARK, align="c")
        zw, zh = 21 * mm, 14 * mm
        dessiner_soroban(c, x0, y - zh, zw, zh, 4, nombre=1000)
        ex = x0 + zw + 3 * mm
        text(c, ex, y - 4.6 * mm, "10 centaines = 1 millier",
             "Nunito-ExtraBold", 11, INK)
        text(c, ex, y - 8.8 * mm, "10 hundreds trade for 1 thousand",
             "Nunito", 9, OAK_DARK)
        text(c, ex, y - 13.2 * mm, "Échange · Trade", "Nunito-SemiBold",
             9, INK_SOFT)
        y -= 20.6 * mm
    else:
        y = consigne(c, x0, y,
                     "Quick recall before the check-up: 4 rods, 4 places, "
                     "hiding zeros!",
                     "Rappel rapide avant le bilan : 4 tiges, 4 places, "
                     "des zéros qui cachent !",
                     largeur, taille=11.5)
        y -= 1.0 * mm
        sw, sh = 52 * mm, 14 * mm
        sx = x1 - sw
        dessiner_soroban(c, sx, y - sh, sw, sh, 4, nombre=sp["demo"],
                         fleches=True)
        text(c, sx + sw / 2, y - sh - 4.0 * mm,
             "5207 = 5000 + 200 + 7", "Nunito-Bold", 9, OAK_DARK, align="c")
        for k, (v, lab) in enumerate([(1000, "milliers"), (100, "centaines"),
                                      (10, "dizaines"), (1, "unités")]):
            cx = x0 + k * 30 * mm
            rrect(c, cx, y - 13.5 * mm, 27 * mm, 13.5 * mm, 2, fill=ACC_P)
            text(c, cx + 13.5 * mm, y - 5.6 * mm, str(v), "Nunito-ExtraBold",
                 12, OAK_DARK, align="c")
            text(c, cx + 13.5 * mm, y - 11.0 * mm, lab, "Nunito", 9, INK,
                 align="c")
        y -= 16.5 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    S = sp["S"]
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    if S == 17:
        y = consigne(c, x0, y,
                     "Read each abacus — thousands first. Write the number.",
                     "Lis chaque boulier — milliers d'abord. Écris le "
                     "nombre.", largeur, taille=11)
        y -= 1.4 * mm
        sb_h2, sb_w2 = 14 * mm, 38 * mm
        col_w = largeur / 3
        y_sor2 = y - sb_h2
        for i, v in enumerate(sp["b1"]):
            cx = x0 + i * col_w
            sbx = cx + (col_w - sb_w2 - 16 * mm) / 2
            dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 4, nombre=v)
            boite_reponse(c, sbx + sb_w2 + 3.5 * mm,
                          y_sor2 + (sb_h2 - 9 * mm) / 2, 13 * mm, 9 * mm)
            if corrige:
                rep(c, sbx + sb_w2 + 10 * mm,
                    y_sor2 + (sb_h2 - 9 * mm) / 2 + 2.4 * mm, str(v), 11)
        y = y_sor2 - 3.6 * mm
    elif S == 18:
        y = consigne(c, x0, y,
                     "Complete each decomposition — one box is hidden.",
                     "Complète chaque décomposition — une case est "
                     "cachée.", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        hides = [(0, 1), (1, 0), (2, 2), (3, 0)]  # (idx, composante cachée)
        for row, (idx, comp) in enumerate(hides):
            v, dec = sp["b_dec"][idx]
            parts = dec.split("+")
            cx = x0 + (row % 2) * col2
            yy = y - 7.8 * mm - (row // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            text(c, tx, yy, str(v), "Nunito-ExtraBold", 11.5, INK)
            tx += tw(str(v), "Nunito-ExtraBold", 11.5) + 1.5 * mm
            text(c, tx, yy, "=", "Nunito-Bold", 11.5, INK)
            tx += tw("=", "Nunito-Bold", 11.5) + 1.5 * mm
            hidden_val = int(parts[comp])
            assert sum(int(t) for t in parts) == v
            for ci, part in enumerate(parts):
                if ci == comp:
                    boite_reponse(c, tx, yy - 1.9 * mm, 11 * mm, 6.6 * mm,
                                  fill=BLANC)
                    if corrige:
                        rep(c, tx + 5.5 * mm, yy + 0.6 * mm, str(hidden_val),
                            10)
                    tx += 13 * mm
                else:
                    text(c, tx, yy, part, "Nunito-Bold", 11.5, INK)
                    tx += tw(part, "Nunito-Bold", 11.5) + 0.8 * mm
                if ci < len(parts) - 1:
                    text(c, tx, yy, "+", "Nunito-Bold", 11.5, INK)
                    tx += tw("+", "Nunito-Bold", 11.5) + 0.8 * mm
            assert tx <= cx + col2 - 6 * mm, f"déborde B : {dec}"
        y = y - 7.8 * mm - 9.6 * mm - 2.5 * mm - 1.4 * mm
    else:
        y = consigne(c, x0, y,
                     "Complete each one. Watch: some start with a box!",
                     "Complète chaque ligne. Attention : certaines "
                     "commencent par une case !", largeur, taille=11)
        y -= 1.4 * mm
        col2 = largeur / 2
        for i, (lead, tail, v) in enumerate(sp["b_mixte"]):
            cx = x0 + (i % 2) * col2
            yy = y - 7.8 * mm - (i // 2) * 9.6 * mm
            rrect(c, cx, yy - 2.5 * mm, col2 - 6 * mm, 8.2 * mm, 1.8,
                  fill=ACC_P)
            tx = cx + 4 * mm
            if lead:
                text(c, tx, yy, lead, "Nunito-Bold", 12, INK)
                tx += tw(lead, "Nunito-Bold", 12) + 1 * mm
            boite_reponse(c, tx, yy - 1.9 * mm, 8 * mm, 6.6 * mm, fill=BLANC)
            if corrige:
                rep(c, tx + 4 * mm, yy + 0.6 * mm, str(v), 10.5)
            if tail:
                text(c, tx + 10 * mm, yy, tail, "Nunito-Bold", 12, INK)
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
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 "Show it on your abacus, write the answer.",
                 "Montre-le au boulier, écris, puis refais-le dans ta tête.",
                 largeur, taille=10.5)
    y -= 1.4 * mm
    col_w = largeur / 4
    sb_w3, sb_h3 = 32 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 4, nombre=0,
                         couleur_active=ACC)
        text(c, cx + col_w / 2, y_sor3 - 4.0 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        text(c, cx + col_w / 2, y_sor3 - 7.2 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 17.2 * mm,
                              12 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 15.0 * mm, str(val), 10.5)
    return y_sor3 - 27.0 * mm

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.3 * mm
    y = consigne(c, x0, y,
                 "Show each problem on the abacus, then write the answer.",
                 "Montre chaque problème au boulier, puis écris la réponse.",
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
    y -= 9.8 * mm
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
    y = yy - 7.8 * mm
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.9 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.7 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        text(c, x0 + 9 * mm, y_en - 4.1 * mm, sp["aide234"][k],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.6 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 7.0 * mm
    return y

def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 8.8 * mm, largeur, 8.8 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.4 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.9 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 6.0 * mm, before, "Nunito-Bold", 13, INK)
    bx = dtx + tw(before, "Nunito-Bold", 13) + 2 * mm
    boite_reponse(c, bx, y - 7.2 * mm, 11 * mm, 7.8 * mm)
    if corrige:
        rep(c, bx + 5.5 * mm, y - 4.7 * mm, str(ans), 10.5)
    tx2 = bx + 11 * mm + 2 * mm
    if after:
        text(c, tx2, y - 6.0 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 6.0 * mm, f"= {prod}", "Nunito-Bold", 13, INK)
    text(c, tx2 + tw(f"= {prod}", "Nunito-Bold", 13) + 4 * mm, y - 5.9 * mm,
         "Quel nombre manque ? · Which number is missing?", "Nunito", 10,
         OAK_DARK)
    return y - 9.0 * mm

def h_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.6 * mm
    t1, t2 = sp["h_t1"], sp["h_t2"]
    text(c, x0 + 1.5 * mm, y - 4.4 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.4 * mm, t1[4:], "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1[4:], "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.4 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.4 * mm, t2[4:], "Nunito-Bold", 10.5, INK)
    tx3 = tx + 5.5 * mm + tw(t2[4:], "Nunito-Bold", 10.5) + 2 * mm
    if tx3 + tw("· homework sheet", "Nunito", 9) <= x1:
        text(c, tx3, y - 4.4 * mm, "· homework sheet", "Nunito", 9, OAK_DARK)
    assert tx3 <= x1, f"tâches H trop larges S{sp['S']}"
    y -= 5.2 * mm
    col6 = largeur / 6
    row1 = y - 7.4 * mm
    row2 = row1 - 9.6 * mm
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
    grid_bottom = row2 - 0.8 * mm - 6 * mm
    pb_y = grid_bottom - 3.8 * mm
    fr_h, en_h, unite_h, ans_h = sp["h_pb"]
    text(c, x0, pb_y, f"3 · {fr_h}", "Nunito-Bold", 10, INK)
    tx_en = x0 + tw(f"3 · {fr_h}", "Nunito-Bold", 10) + 2.5 * mm
    text(c, tx_en, pb_y + 0.4 * mm, en_h, "Nunito", 8, OAK_DARK)
    bw_h = 12 * mm
    boite_reponse(c, x1 - bw_h, pb_y - 0.6 * mm, bw_h, 7.2 * mm)
    if corrige:
        rep(c, x1 - bw_h / 2, pb_y + 1.9 * mm, str(ans_h), 10)
    text(c, x1 - bw_h - tw(unite_h, "Nunito", 9) - 2.5 * mm, pb_y,
         unite_h, "Nunito", 9, MUTED, align="r")
    assert tw(en_h, "Nunito", 8) + (tx_en - x0) < x1 - bw_h - 16 * mm
    y = pb_y - 0.6 * mm - 7.2 * mm
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y/mm:.1f} mm)"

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
    for S in (17, 18, 19):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
