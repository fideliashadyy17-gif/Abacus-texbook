#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module M4 CE2 — Multiplication posée 2×1, séances 14–16 (pages 34–39).
S14 : × posée sans retenue · S15 : retenue, zéros, distributivité ·
S16 : Je fais le point + évaluation notée /8.
Même gabarit que M3 : méthode boulier intégrée (produits partiels ajoutés
à leur place), bloc H devoirs, évaluation après 2–3 concepts.
Chaque réponse est CALCULÉE puis vérifiée par assertion.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from build_ce2_seance import rep, M_G, M_D, M_H, M_B
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "livraison", "CE2")
W, H = 210 * mm, 297 * mm
NIV = 5
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
MODULE_TAG = "Module 4 · Multiplication posée"

# ------------------------------------------------------------------ données vérifiées
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    if S == 14:
        sp["titre"] = ("La multiplication posée", "Written multiplication")
        sp["demo"] = ("12", "3", 12 * 3)                 # 12 × 3 = 36
        sp["decomp"] = "12 × 3 = 10 × 3 + 2 × 3 = 30 + 6 = 36"
        sp["ligne"] = ("Dizaines d'abord : 10 × 3 = 30. Puis unités : "
                       "2 × 3 = 6. Au boulier : pose 30, ajoute 6.",
                       "Tens first: 10 × 3 = 30. Then ones: 2 × 3 = 6. "
                       "Set 30, add 6.")
        sp["b"] = [("12", "3"), ("21", "4"), ("32", "2"), ("13", "3")]
        sp["mental"] = ["10 × 3", "20 × 4", "2 × 3", "30 × 2", "4 × 5",
                        "10 × 9"]
        sp["ans_c"] = [30, 80, 6, 60, 20, 90]
        sp["astuce"] = "12 × 3 = 10 × 3 + 2 × 3 = 30 + 6 = 36"
        sp["dictee"] = [("dix fois trois", "Ten times three", 10, 3),
                        ("douze fois trois", "Twelve times three", 12, 3),
                        ("vingt fois quatre", "Twenty times four", 20, 4),
                        ("trente-deux fois deux", "Thirty-two times two", 32, 2)]
        sp["p1"] = (12, 3, 4)                            # paniers de 12 : ×3, ×4
        sp["problemes"] = [
            ("Monnaie", "Un cahier coûte 200 FCFA. Awa achète 3 cahiers.",
             "One book costs 200 FCFA; Awa buys 3.", "FCFA", 200 * 3),
            ("Deux étapes", "13 cartons de 4 craies, puis 5 craies du maître.",
             "13 boxes of 4 chalks, then 5 more.", "craies", 13 * 4 + 5),
            ("Comparaison", "Koffi a 21 billes. Fati en a 3 fois plus.",
             "Koffi has 21 marbles; Fati 3 times more.", "billes", 21 * 3),
        ]
        sp["aide234"] = [
            "Aide · Help : 2 × 3 = 6, donc 6 centaines · 2 × 3 = 6 hundreds.",
            "Aide · Help : 10 × 4 = 40 ; 3 × 4 = 12 ; 40 + 12 · tens, ones, add.",
            "Aide · Help : 20 × 3 = 60 ; 1 × 3 = 3 ; 60 + 3 · tens, ones, add.",
        ]
        sp["defi"] = ("12", "×", 36)                     # 12 × □ = 36 → 3
        sp["defi_ans"] = 3
        sp["f"] = [("Je pose et calcule 12 × 3.", "I can work 12 × 3 in columns."),
                   ("Je décompose 12 en 10 + 2.", "I can split 12 into 10 + 2."),
                   ("Je montre 30 + 6 au boulier.", "I can show 30 + 6 on the abacus."),
                   ("Je vois les dizaines d'abord.", "I see the tens first.")]
        sp["h_t1"] = "Pose 12 × 3 sur ton cahier."
        sp["h_t2"] = "Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["h_pb"] = ("Un cartable contient 12 livres. Combien dans 4 cartables ?",
                      "12 books per bag, 4 bags.", "livres", 12 * 4)
        sp["hw"] = [("12 × 3", 36), ("21 × 4", 84), ("32 × 2", 64), ("13 × 3", 39),
                    ("20 × 4", 80), ("10 × 7", 70), ("22 × 3", 66), ("31 × 2", 62),
                    ("12 × 2", 24), ("23 × 3", 69), ("11 × 5", 55), ("20 × 9", 180)]
        sp["eval"] = None
    elif S == 15:
        sp["titre"] = ("Posée : retenue et zéros", "Carrying and zeros")
        sp["demo"] = ("23", "4", 23 * 4)                 # 92
        sp["decomp"] = "23 × 4 = 20 × 4 + 3 × 4 = 80 + 12 = 92"
        sp["ligne"] = ("Au boulier : pose 80, ajoute 12 — +2 unités, puis "
                       "+1 dizaine (8+1 : direct).",
                       "On the abacus: set 80, add 12 — 2 ones, then 1 ten "
                       "(8+1, direct).")
        sp["b"] = [("23", "4"), ("14", "6"), ("20", "5"), ("16", "3")]
        sp["mental"] = ["20 × 5", "30 × 3", "3 × 6", "20 × 4", "2 × 4",
                        "10 − 7"]
        sp["ans_c"] = [100, 90, 18, 80, 8, 3]
        sp["astuce"] = "23 × 4 = 20 × 4 + 3 × 4 = 80 + 12 = 92"
        sp["dictee"] = [("vingt fois cinq", "Twenty times five", 20, 5),
                        ("vingt-trois fois quatre", "Twenty-three times four", 23, 4),
                        ("trente fois sept", "Thirty times seven", 30, 7),
                        ("quatorze fois six", "Fourteen times six", 14, 6)]
        sp["p1"] = (24, 4, 2)                            # boîtes de 24 : ×4, ×2
        sp["problemes"] = [
            ("Monnaie", "Une planche coûte 140 FCFA. Yao en achète 5.",
             "One board costs 140 FCFA; Yao buys 5.", "FCFA", 140 * 5),
            ("Deux étapes", "15 pages par jour pendant 4 jours, puis 3 pages ce soir.",
             "15 pages a day for 4 days, then 3 tonight.", "pages", 15 * 4 + 3),
            ("Zéros", "Un paquet contient 30 gommes. Combien dans 7 paquets ?",
             "30 erasers per pack. How many in 7 packs?", "gommes", 30 * 7),
        ]
        sp["aide234"] = [
            "Aide · Help : 100 × 5 = 500 ; 40 × 5 = 200 ; 500 + 200 · split, add.",
            "Aide · Help : 10 × 4 = 40 ; 5 × 4 = 20 ; +3 · tens, ones, then 3.",
            "Aide · Help : 3 × 7 = 21, donc 21 dizaines = 210 · 21 tens = 210.",
        ]
        sp["defi"] = ("20", "×", 120)                    # 20 × □ = 120 → 6
        sp["defi_ans"] = 6
        sp["f"] = [("Je pose et calcule 23 × 4.", "I can work 23 × 4 in columns."),
                   ("Je pose 20 × 5 = 100.", "I can work 20 × 5 = 100."),
                   ("Je montre 80 + 12 au boulier.", "I can show 80 + 12 on the abacus."),
                   ("Je vérifie en décomposant.", "I check by splitting.")]
        sp["h_t1"] = "Pose 23 × 4 sur ton cahier."
        sp["h_t2"] = "Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["h_pb"] = ("Un chariot porte 15 sacs. Combien sur 4 chariots ?",
                      "15 bags per cart, 4 carts.", "sacs", 15 * 4)
        sp["hw"] = [("23 × 4", 92), ("14 × 6", 84), ("20 × 5", 100), ("16 × 3", 48),
                    ("15 × 4", 60), ("30 × 6", 180), ("24 × 4", 96), ("13 × 6", 78),
                    ("17 × 5", 85), ("20 × 8", 160), ("25 × 4", 100), ("12 × 7", 84)]
        sp["eval"] = None
    else:
        assert S == 16
        sp["titre"] = ("Je fais le point — × posée", "Review — written ×")
        sp["demo"] = ("24", "2", 24 * 2)                 # 48
        sp["decomp"] = "24 × 2 = 20 × 2 + 4 × 2 = 40 + 8 = 48"
        sp["ligne"] = ("Retiens : décompose, calcule chaque produit, ajoute "
                       "à sa place.",
                       "Remember: split, work each product, add in its place.")
        sp["b"] = [("24", "2"), ("15", "4"), ("20", "6"), ("33", "3")]
        sp["mental"] = ["7 × 8", "6 × 9", "8 × 4"]
        sp["ans_c"] = [56, 54, 32]
        sp["astuce"] = "20 × 3 = 2 × 3 dizaines = 6 dizaines = 60"
        sp["dictee"] = [("douze fois trois", "Twelve times three", 12, 3),
                        ("vingt-trois fois quatre", "Twenty-three times four", 23, 4),
                        ("trente et un fois trois", "Thirty-one times three", 31, 3),
                        ("vingt fois cinq", "Twenty times five", 20, 5)]
        sp["p1"] = (21, 4, 2)                            # caisses de 21 : ×4, ×2
        sp["problemes"] = [
            ("Comparaison", "Fati a 3 fois les 12 chèvres d'Ali.",
             "Fati has 3 times Ali's 12 goats.", "chèvres", 3 * 12),
            ("Monnaie", "Un livret coûte 120 FCFA. Yao en achète 6.",
             "One booklet costs 120 FCFA; Yao buys 6.", "FCFA", 120 * 6),
            ("Deux étapes", "23 cartes par joueur, 3 joueurs, puis 5 au talon.",
             "23 cards per player, 3 players, then 5 more.", "cartes", 23 * 3 + 5),
        ]
        sp["aide234"] = [
            "Aide · Help : 3 × 12 = 36 · three times twelve is thirty-six.",
            "Aide · Help : 100 × 6 = 600 ; 20 × 6 = 120 ; 720 · split, add.",
            "Aide · Help : 20 × 3 = 60 ; 3 × 3 = 9 ; +5 · tens, ones, then 5.",
        ]
        sp["defi"] = ("22", "×", 88)                     # 22 × □ = 88 → 4
        sp["defi_ans"] = 4
        sp["f"] = None                                   # évaluation notée
        sp["h_t1"] = "Pose 24 × 2 et 15 × 4."
        sp["h_t2"] = "Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["h_pb"] = ("Une étagère porte 14 livres. Combien sur 6 étagères ?",
                      "14 books per shelf, 6 shelves.", "livres", 14 * 6)
        sp["hw"] = [("21 × 4", 84), ("32 × 3", 96), ("20 × 5", 100), ("15 × 6", 90),
                    ("23 × 3", 69), ("14 × 7", 98), ("22 × 4", 88), ("30 × 9", 270),
                    ("16 × 5", 80), ("24 × 2", 48), ("13 × 8", 104), ("20 × 7", 140)]
        sp["eval"] = [("12 × 3", 36), ("23 × 4", 92), ("20 × 5", 100), ("31 × 3", 93),
                      ("14 × 2", 28), ("22 × 4", 88), ("30 × 6", 180), ("13 × 3", 39)]
    # --- vérifications
    a_d, b_d, prod_d = sp["demo"]
    assert int(a_d) * int(b_d) == prod_d
    _dec = (f"{a_d} × {b_d} = {int(a_d) // 10 * 10} × {b_d} + "
            f"{int(a_d) % 10} × {b_d} = "
            f"{int(a_d) // 10 * int(b_d) * 10} + {int(a_d) % 10 * int(b_d)}"
            f" = {prod_d}")
    assert sp["decomp"] == _dec, (sp["decomp"], _dec)
    for (a, b) in sp["b"]:
        assert len(a) == 2 and len(b) == 1
        assert int(a) * int(b) > 0
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "−" in m:
            x, y = m.split("−"); assert int(x) - int(y) == v, m
        else:
            x, y = m.split("×"); assert int(x) * int(y) == v, m
    for _fr, _en, x, y in sp["dictee"]:
        assert x * y == int(x) * int(y) and 10 <= x * y <= 270
    base, _, _ = sp["p1"]
    for _chip, _fr, _en, _u, _a in sp["problemes"]:
        assert _a > 0
    for lbl, v in sp["hw"]:
        x, y = lbl.split("×")
        assert int(x) * int(y) == v, lbl
    assert len(sp["hw"]) == 12
    if sp["eval"]:
        for lbl, v in sp["eval"]:
            x, y = lbl.split("×")
            assert int(x) * int(y) == v, lbl
        assert len(sp["eval"]) == 8
    _fr, _en, _u, _a = sp["h_pb"]
    assert _a > 0
    return sp

SEANCES_M4 = {S: make_spec(S) for S in (14, 15, 16)}

# ------------------------------------------------------------------ pose verticale
def posee(c, x, y_top, a, b, ans=None, corrige=False, mode="exo", taille=15,
          colw=6.4 * mm, boxh=7 * mm):
    """Multiplication posée 2×1, produit en cases. mode="demo" : les
    chiffres du produit sont montrés en encre (exemple travaillé) ;
    mode="exo" : rouges si corrigé, cases vides sinon. Retourne y_bottom."""
    assert len(a) == 2 and len(b) == 1
    ya = y_top - taille * 0.42 * mm            # baseline des chiffres de a
    xr = x + 2 * colw                           # bord droit des colonnes
    for i, ch in enumerate(a):                  # dizaines, unités
        text(c, xr - (2 - i) * colw + colw / 2, ya, ch, "Nunito-Bold", taille,
             INK, align="c")
    yb = ya - 7.4 * mm
    text(c, xr - colw / 2 - colw, yb, "×", "Nunito-Bold", taille, INK, align="c")
    text(c, xr - colw / 2, yb, b, "Nunito-Bold", taille, INK, align="c")
    yline = yb - 1.6 * mm
    line(c, x, yline, xr + 1 * mm, yline, INK, 0.9)
    # produit : 2 ou 3 chiffres selon la réponse
    n_dig = 3 if (ans or 0) >= 100 else 2
    ybox = yline - 1.8 * mm
    for i in range(n_dig):
        bx = xr - (n_dig - i) * colw
        boite_reponse(c, bx, ybox - boxh, colw, boxh)
        if ans is not None and (mode == "demo" or corrige):
            chp = str(ans).zfill(n_dig)[i] if n_dig == 2 else str(ans).rjust(3)[i]
            text(c, bx + colw / 2, ybox - boxh + 1.7 * mm, chp,
                 "Nunito-ExtraBold", 12.5,
                 INK if mode == "demo" else RED, align="c")
    return ybox - boxh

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
    lw_ = tw(MODULE_TAG, "Nunito-Bold", 9) + 8 * mm
    etiquette(c, x1 - lw_, y - 9.4 * mm, lw_, 6.4 * mm, MODULE_TAG, ACC_P,
              couleur_texte=OAK_DARK, taille=9)
    line(c, M_G, y - 16.4 * mm, x1, y - 16.4 * mm, LINE, 0.8)
    return y - 18.5 * mm

# ------------------------------------------------------------------ page gauche
def page_gauche(c, sp, corrige=False):
    x0, y_top, x1, y_bot = 0, 0, 0, 0
    from build_ce2_seance import carte_page_local
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    largeur = x1 - x0

    # ---------------- A · Je découvre : décomposition + posée démontrée
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.0 * mm
    y = consigne(c, x0, y,
                 "Split tens and ones. Work each part, then add on the "
                 "abacus.",
                 "Sépare dizaines et unités. Calcule chaque partie, puis "
                 "ajoute au boulier.", largeur, taille=11.5)
    y -= 0.8 * mm
    # posée démontrée à gauche + soroban du résultat à droite
    a_d, b_d, prod_d = sp["demo"]
    posee(c, x0, y, a_d, b_d, ans=prod_d, mode="demo")
    sb_w, sb_h = 42 * mm, 13.5 * mm
    sx = x1 - sb_w - 4 * mm
    dessiner_soroban(c, sx, y - sb_h, sb_w, sb_h, 3, nombre=prod_d, fleches=True)
    text(c, sx + sb_w / 2, y - sb_h - 3.6 * mm,
         f"{a_d} × {b_d} = {prod_d}", "Nunito-Bold", 10.5, OAK_DARK, align="c")
    y_lab = y - 26.9 * mm
    text(c, x0, y_lab, "Décomposition · Splitting :", "Nunito-Bold", 9, MUTED)
    y = y_lab - 5.0 * mm
    text(c, x0, y, sp["decomp"], "Nunito-ExtraBold", 12.5, INK)
    y -= 2.3 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1], ACC,
                        chip="COMMENT ?", taille=10)
    print(f"  A: {y/mm:.0f}")

    # ---------------- B · Je m'entraîne : 4 posées
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 "Work each one in columns. Check on the abacus.",
                 "Pose et calcule. Vérifie au boulier.", largeur, taille=10.5)
    y -= 1.4 * mm
    col4 = largeur / 4
    for i, (a, b) in enumerate(sp["b"]):
        cxx = x0 + i * col4 + (col4 - 2 * 6.4 * mm) / 2
        yy = y - 2.2 * mm
        ans_i = int(a) * int(b)
        posee(c, cxx, yy, a, b, ans=ans_i, corrige=corrige)
        text(c, cxx + 17 * mm, yy - 12.2 * mm,
             f"= {ans_i}" if corrige else "= ?",
             "Nunito-Bold", 11, OAK_DARK if corrige else MUTED)
        if int(a) % 10:
            text(c, cxx + 27 * mm, yy - 11.9 * mm,
                 f"({int(a) // 10 * int(b)} + {int(a) % 10 * int(b)})",
                 "Nunito", 8.5, MUTED)
    y = y - 2.2 * mm - 24.1 * mm - 1.4 * mm
    print(f"  B: {y/mm:.0f}")

    # ---------------- C · Je calcule de tête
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
    text(c, px + 9.5 * mm, y - 8.2 * mm, sp["astuce"], "Nunito-Bold", 8.6, INK)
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
    print(f"  C: {y/mm:.0f}")

    # ---------------- F · Je fais le point (ou ÉVALUATION)
    if sp["f"] is None:
        y -= 6 * mm                      # respiration avant l'évaluation
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point — Évaluation",
                       "Written ×, tables 2–9 · 1 pt each", OAK)
        y -= 1.2 * mm
        col4 = largeur / 4
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % 4) * col4
            yy = y - 7.2 * mm - (i // 4) * 8.8 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 12.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 12.5) + 2 * mm
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, 8 * mm)
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, str(v), 10.5)
        y = y - 7.2 * mm - 8.8 * mm - 1.7 * mm - 1.2 * mm
        pill = "Mes points · My score :        / 8"
        mw = tw(pill, "Nunito-Bold", 11) + 6 * mm
        rrect(c, x0, y - 7.6 * mm, mw, 7.6 * mm, 3 * mm, fill=OAK_PALE,
              stroke=OAK, lw=0.8)
        text(c, x0 + 3 * mm, y - 5.0 * mm, pill, "Nunito-Bold", 11, OAK_DARK)
        y -= 13.2 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Signature · Signature", "Nunito", 9.5, MUTED)
        y -= 4.4 * mm
    else:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point",
                       "Self-check — tick what you can do", OAK)
        print(f"  Fb: {y/mm:.0f}")
        y -= 1.2 * mm
        for fr_s, en_s in sp["f"]:
            yy = y - 6.3 * mm
            case_cocher(c, x0, yy - 1.2 * mm)
            text(c, x0 + 8 * mm, yy, fr_s, "Nunito-Bold", 11.5, INK)
            text(c, x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + 2.5 * mm, yy,
                 "· " + en_s, "Nunito", 9.5, OAK_DARK)
            y = yy
        y -= 3.6 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Ma signature · My signature", "Nunito",
             9.5, MUTED)
        y -= 4.4 * mm
    print(f"  F: {y/mm:.0f}")
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ page droite
def page_droite(c, sp, corrige=False):
    x0, y_top, x1, y_bot = 0, 0, 0, 0
    from build_ce2_seance import carte_page_local
    x0, y_top, x1, y_bot = carte_page_local(c, page_gauche=False, sp=sp)
    y = entete(c, sp)
    largeur = x1 - x0

    # ---------------- D · J'écoute (dictée)
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute",
                   "Listen — abacus dictation", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y,
                 "Show it on your abacus, write the answer.",
                 "Montre-le au boulier, écris, puis refais-le dans ta tête.",
                 largeur, taille=10.5)
    y -= 1.4 * mm
    col_w = largeur / 4
    sb_w3, sb_h3 = 30 * mm, 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, x_d, y_d) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 3, nombre=0,
                         couleur_active=ACC)
        text(c, cx + col_w / 2, y_sor3 - 4.0 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        text(c, cx + col_w / 2, y_sor3 - 7.2 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 17.2 * mm,
                              12 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 15.0 * mm, str(x_d * y_d), 10.5)
    y = y_sor3 - 27.0 * mm

    # ---------------- E · Je résous (P1 dessiné + 3 problèmes)
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous", "Solve — word problems",
                   ACC)
    y -= 1.3 * mm
    y = consigne(c, x0, y,
                 "Show each problem on the abacus, then write the answer.",
                 "Montre chaque problème au boulier, puis écris la réponse.",
                 largeur, taille=10.5)
    y -= 1.0 * mm
    nb, mult1, mult2 = sp["p1"]
    ch1 = "Problème 1 · Groupes égaux"
    cw1 = tw(ch1, "Nunito-Bold", 8.5) + 5 * mm
    rrect(c, x0, y - 7.8 * mm, cw1, 5 * mm, 2.5 * mm, fill=ACC_P)
    text(c, x0 + cw1 / 2, y - 6.3 * mm, ch1, "Nunito-Bold", 8.5, OAK_DARK,
         align="c")
    qx = x0 + cw1 + 3 * mm
    text(c, qx, y - 3.4 * mm,
         f"Each box holds {nb}. How many in {mult1} boxes? in {mult2} boxes?",
         "Nunito", 9.5, INK_SOFT)
    text(c, qx, y - 7.4 * mm,
         f"Chaque boîte contient {nb}. Combien dans {mult1} boîtes ? "
         f"dans {mult2} boîtes ?", "Nunito-Bold", 9.5, INK)
    y -= 9.8 * mm
    pw = (largeur - 5 * 6 * mm) / max(mult1, mult2)
    ph = 8.2 * mm
    y_p = y - ph
    for i in range(max(mult1, mult2)):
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
        text(c, px + pw / 2, y_p - 4.0 * mm, f"{nb} par boîte", "Nunito",
             8.5, MUTED, align="c")
    y = y_p - 11.8 * mm
    yy = y
    bx = x0 + 2 * mm
    for k, (lbl, valeur) in enumerate(zip([f"{nb} × {mult1} =",
                                           f"{nb} × {mult2} ="],
                                          [nb * mult1, nb * mult2])):
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, 13 * mm, 7.5 * mm)
        if corrige:
            rep(c, bxr + 6.5 * mm, yy + 0.6 * mm, str(valeur), 10)
        bx = bxr + 16.5 * mm + tw("objets", "Nunito", 9.5) + 7 * mm
        text(c, bxr + 16.5 * mm, yy, "objets", "Nunito", 9.5, MUTED)
    assert nb * mult1 == sp["p1"][0] * sp["p1"][1]
    y = yy - 7.0 * mm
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

    # ---------------- Défi
    da, dop, dprod = sp["defi"]
    rrect(c, x0, y - 8.8 * mm, largeur, 8.8 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.4 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.9 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 6.0 * mm, f"{da} {dop}", "Nunito-Bold", 13, INK)
    boite_reponse(c, dtx + tw(f"{da} {dop}", "Nunito-Bold", 13) + 2 * mm,
                  y - 7.2 * mm, 11 * mm, 7.8 * mm)
    if corrige:
        rep(c, dtx + tw(f"{da} {dop}", "Nunito-Bold", 13) + 7.5 * mm,
            y - 4.7 * mm, str(sp["defi_ans"]), 10.5)
    tx2 = dtx + tw(f"{da} {dop}", "Nunito-Bold", 13) + 16 * mm
    text(c, tx2, y - 6.0 * mm, f"= {dprod}", "Nunito-Bold", 13, INK)
    text(c, tx2 + tw(f"= {dprod}", "Nunito-Bold", 13) + 4 * mm, y - 5.9 * mm,
         "Quel nombre manque ? · Which number is missing?", "Nunito", 10,
         OAK_DARK)
    assert sp["defi_ans"] is not None
    if dop == "×":
        assert int(da) * sp["defi_ans"] == dprod, (da, dprod)
    y -= 9.0 * mm

    # ---------------- H · À la maison
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.6 * mm
    t1, t2 = sp["h_t1"], sp["h_t2"]
    text(c, x0 + 1.5 * mm, y - 4.4 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.4 * mm, t1, "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1, "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.4 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.4 * mm, t2, "Nunito-Bold", 10.5, INK)
    tx3 = tx + 5.5 * mm + tw(t2, "Nunito-Bold", 10.5) + 2 * mm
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
        text(c, cxx, yy, lbl, "Nunito-Bold", 11.5, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 11.5) + 1.5 * mm, yy, "=",
             "Nunito-Bold", 11.5, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 11.5) + 4.5 * mm
        boite_reponse(c, bxr, yy - 0.8 * mm, 9.5 * mm, 6.2 * mm)
        assert bxr + 9.5 * mm <= x1 + 0.5 * mm, f"déborde : {lbl}"
        if corrige:
            rep(c, bxr + 4.75 * mm, yy + 0.9 * mm, str(v), 10)
    grid_bottom = row2 - 0.8 * mm - 6.2 * mm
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

# ------------------------------------------------------------------ assemblage
def generer_seance(sp):
    S = sp["S"]
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — {sp['titre'][0]} "
                   f"(pages {sp['pages'][0]}–{sp['pages'][1]})"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (14, 15, 16):
        generer_seance(SEANCES_M4[S])

if __name__ == "__main__":
    main()
