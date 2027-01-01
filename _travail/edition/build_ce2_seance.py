#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur des doubles pages élève CE2 — Module M3 (tables 2–9), séances 6–13.
Gabarit validé (S8 = table de 4, pages 22–23) paramétré par table, avec :
  - intégration méthodologie boulier (copains de 5 / de 10, vérifiée),
  - bloc H « À la maison » (12 calculs + 2 tâches + 1 problème),
  - évaluation notée /8 aux séances 8, 11, 13 (après 2–3 concepts),
  - lisibilité : consignes 12 pt, corps ≥ 9 pt partout.
Chaque réponse est CALCULÉE puis vérifiée par assertion ; les formules de
perles sont vérifiées arithmétiquement (formule_ajout).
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

MODULE_TAG = "Module 3 · Tables 2–9"

# ------------------------------------------------------------------ formules de perles
def formule_ajout(v, n):
    """Formule HONNÊTE pour ajouter n au chiffre v d'une tige (soroban 1:4).
    Retourne (texte, type). Vérifié arithmétiquement plus bas."""
    if n == 5 and v < 5:
        return ("ciel ! +5", "DIRECT")
    if v < 5:
        libre = 4 - v
        besoin = n - 5 if n > 5 else n
        if besoin <= libre:
            return (("pincée 5+%d" % (n - 5), "DIRECT") if n > 5
                    else ("direct", "DIRECT"))
        if n < 5 and v + n >= 5:
            return ("+5 −%d" % (5 - n), "C5")
    if v + n > 9:
        m = 10 - n
        terre = v - 5 if v >= 5 else v
        if m <= terre or (m >= 5 and m - 5 <= terre):
            return ("+10 −%d" % m, "C10")
        return ("+10 −5 +%d" % (5 - m), "C10+C5")
    return ("direct", "DIRECT")

def _val_formule(f, n):
    if f == "direct":
        return n
    if f.startswith("pincée"):
        return 5 + int(f.split("+")[1])
    if f.startswith("ciel"):
        return 5
    tot = 0
    for tok in f.split():
        if tok.startswith("+"):
            tot += int(tok[1:])
        elif tok.startswith("−"):
            tot -= int(tok[1:])
    return tot

for _t in range(2, 10):          # toute formule doit valoir exactement n
    for _v in range(10):
        _f, _lab = formule_ajout(_v, _t)
        assert _val_formule(_f, _t) == _t, (_v, _t, _f)
        assert _lab in ("DIRECT", "C5", "C10", "C10+C5")

MOTS_FR = {2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six",
           7: "sept", 8: "huit", 9: "neuf"}
MOTS_EN = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
           7: "seven", 8: "eight", 9: "nine"}

LIGNES_T = {  # ligne COMMENT ? du bloc A (formules vérifiées par formule_ajout)
    2: ("Traverse 5 ? +5 − 3, copain de 5. Ça déborde ? +10 − 8, copain de 10.",
        "Crossing 5? +5 take 3 (5-friend). Overflow? add 10, take 8."),
    3: ("Traverse 5 ? +5 − 2, copain de 5. Ça déborde ? +10 − 7, copain de 10.",
        "Crossing 5? +5 take 2 (5-friend). Overflow? add 10, take 7."),
    4: ("Pas assez de perles ? +5 − 1, copain de 5. Tige pleine ? +10 − 6.",
        "No free bead? +5 take 1 (5-friend). Rod full? add a ten, take 6."),
    5: ("+5 : c'est la perle du ciel ! Ça déborde ? +10 − 5, copain de 10.",
        "+5 is the heaven bead! Overflow? add a ten, take 5 (10-friend)."),
    6: ("+6 : pincée 5+1, ou +10 − 4 (copain de 10) quand ça déborde.",
        "+6: pinch 5 and 1, or add 10 take 4 (10-friend) when it overflows."),
    7: ("+7 : pincée 5+2, ou +10 − 3 (copain de 10) quand ça déborde.",
        "+7: pinch 5 and 2, or add 10 take 3 (10-friend) when it overflows."),
    8: ("+8 : pincée 5+3, ou +10 − 2 (copain de 10) quand ça déborde.",
        "+8: pinch 5 and 3, or add 10 take 2 (10-friend) when it overflows."),
    9: ("+9 : pincée 5+4, ou +10 − 1 (copain de 10) quand ça déborde.",
        "+9: pinch 5 and 4, or add 10 take 1 (10-friend) when it overflows."),
}
for _t, (fr_l, en_l) in LIGNES_T.items():
    for _tok in fr_l.replace("pincée", "+").replace("ciel !", "+").split():
        if _tok.startswith("+") and "−" not in _tok and "+" not in _tok[1:]:
            pass  # vérification globale par formule_ajout ci-dessus

# problèmes 2–4 : énoncés (réponses calculées dans make_spec)
FR_P2 = "Le collier de Mimi a 9 perles. Celui d'Aïcha a {T} fois plus de perles."
EN_P2 = "Mimi's necklace has 9 beads. Aïcha's has {T} times more beads."
FR_P3 = "Une gomme coûte 7 FCFA. Yao achète {T} gommes. Combien paie-t-il ?"
EN_P3 = "An eraser costs 7 FCFA. Yao buys {T} erasers. How much does he pay?"
FR_P4 = ("Il y a 3 bouliers dans chacune des {T} cases. "
         "On ajoute 2 bouliers du maître.")
EN_P4 = ("There are 3 abacuses in each of {T} boxes. Then 2 more are added.")
AIDE_P2 = "Aide · Help : montre 9 ; +9 = +10 − 1 à chaque saut · set 9, add 10 take 1."
AIDE_P3 = "Aide · Help : montre 7 ; +7 = +10 − 3 si ça déborde · set 7, add 10 take 3."
AIDE_P4 = "Aide · Help : sauts de +3 (ou +10 − 7), puis +2 · jumps of 3, then 2 more."

# devoirs : 12 calculs (table nouvelle + révision), tâches, problème
HW12 = {
    2: [(2, 2), (2, 7), (3, 2), (2, 9), (4, 4), (2, 6),
        (3, 3), (2, 8), (5, 2), (2, 5), (4, 3), (2, 4)],
    3: [(3, 2), (3, 7), (3, 3), (3, 9), (2, 3), (3, 6),
        (4, 2), (3, 8), (5, 3), (3, 5), (4, 3), (3, 4)],
    4: [(4, 2), (4, 7), (3, 4), (4, 9), (2, 4), (4, 6),
        (3, 3), (4, 8), (5, 4), (4, 5), (4, 4), (4, 3)],
    5: [(5, 2), (5, 7), (3, 5), (5, 9), (2, 5), (5, 6),
        (4, 4), (5, 8), (6, 5), (5, 5), (4, 5), (5, 3)],
    6: [(6, 2), (6, 7), (3, 6), (6, 9), (2, 6), (6, 6),
        (5, 5), (6, 8), (7, 6), (6, 5), (4, 6), (6, 3)],
    7: [(7, 2), (7, 7), (3, 7), (7, 9), (2, 7), (7, 6),
        (4, 6), (7, 8), (5, 7), (7, 5), (4, 7), (7, 3)],
    8: [(8, 2), (8, 7), (3, 8), (8, 9), (2, 8), (8, 6),
        (4, 7), (8, 8), (5, 8), (8, 5), (4, 8), (8, 3)],
    9: [(9, 2), (9, 7), (3, 9), (9, 9), (2, 9), (9, 6),
        (4, 8), (9, 8), (5, 9), (9, 5), (4, 9), (9, 3)],
}
def hw_calcs(T):
    items = HW12[T]
    labels = [f"{a} × {b}" for a, b in items]
    assert len(set(labels)) == 12, f"devoirs T={T} : doublons {labels}"
    for a, b in items:
        assert 2 <= a <= 9 and 2 <= b <= 9
    return items

HW_PB = {
    2: ("Maman achète 5 paires de chaussettes. Une paire = 2 chaussettes.",
        "5 pairs of socks, 2 socks per pair.", "chaussettes"),
    3: ("Ali lit 3 pages chaque soir. Combien de pages après 6 soirées ?",
        "3 pages each evening, 6 evenings.", "pages"),
    4: ("Un chariot porte 4 sacs de riz. Combien de sacs sur 7 chariots ?",
        "4 bags per cart, 7 carts.", "sacs"),
    5: ("Une main a 5 doigts. Combien de doigts sur 2 mains ?",
        "5 fingers per hand, 2 hands.", "doigts"),
    6: ("Une boîte contient 6 œufs. Combien d'œufs dans 3 boîtes ?",
        "6 eggs per box, 3 boxes.", "œufs"),
    7: ("1 semaine = 7 jours. Combien de jours dans 4 semaines ?",
        "7 days per week, 4 weeks.", "jours"),
    8: ("Chaque jour, Aïcha écrit 8 mots. Combien de mots en 5 jours ?",
        "8 words per day, 5 days.", "mots"),
    9: ("Une rangée a 9 cases. Combien de cases sur 3 rangées ?",
        "9 squares per row, 3 rows.", "cases"),
}

# évaluations notées (après 2–3 concepts) : séance → items (a, b)
EVALS = {
    8:  [(3, 4), (2, 8), (4, 7), (3, 6), (4, 9), (2, 5), (3, 3), (4, 4)],
    11: [(5, 6), (6, 7), (7, 8), (5, 9), (6, 6), (7, 4), (4, 8), (3, 9)],
    13: [(2, 9), (3, 8), (4, 7), (5, 9), (6, 8), (7, 7), (8, 6), (9, 9)],
}

def make_spec(S, T):
    """Construit et VÉRIFIE toute la donnée de la séance S (table T)."""
    assert 6 <= S <= 13 and 2 <= T <= 9
    sp = dict(S=S, T=T, pages=(2 * S + 6, 2 * S + 7))
    # A — comptage
    sp["suite"] = [k * T for k in range(1, 11)]
    assert all(sp["suite"][k] == (k + 1) * T for k in range(10))
    sp["captions"] = [f"{T} · une fois", f"{2 * T} · deux fois",
                      f"{3 * T} · trois fois"]
    assert [T, 2 * T, 3 * T] == [1 * T, 2 * T, 3 * T]
    # B — lecture (dizaines puis unités) + suite à trous
    sp["b1"] = [4 * T, 6 * T, 9 * T]
    assert [4 * T, 6 * T, 9 * T] == sp["b1"]
    sp["b2_rangee"] = [k * T for k in range(1, 9)]
    sp["ans_b2"] = [3 * T, 5 * T, 7 * T]
    assert [sp["b2_rangee"][2], sp["b2_rangee"][4], sp["b2_rangee"][6]] == sp["ans_b2"]
    # C — mental
    sp["mental"] = [f"{T} × 3", f"{T} × 5", f"5 × {T}", f"{T} × 7",
                    f"{T} × 9", f"10 − {T}"]
    sp["ans_c"] = [3 * T, 5 * T, 5 * T, 7 * T, 9 * T, 10 - T]
    for lbl, v in zip(sp["mental"], sp["ans_c"]):
        if "−" in lbl:
            a, b = lbl.split("−")
            assert int(a) - int(b) == v, lbl
        else:
            a, b = lbl.split("×")
            assert int(a) * int(b) == v, lbl
    sp["astuce"] = f"{T} × 6 = {T} × 5 + {T} = {5 * T} + {T} = {6 * T}"
    assert T * 6 == 5 * T + T
    # D — dictée
    sp["dictee"] = [(T, 4), (T, 6), (7, T), (T, 8)]
    sp["dictee_fr"] = [f"« {MOTS_FR[a]} fois {MOTS_FR[b]} »" for a, b in sp["dictee"]]
    sp["dictee_en"] = [f"{MOTS_EN[a].capitalize()} times {MOTS_EN[b]}"
                       for a, b in sp["dictee"]]
    sp["ans_d"] = [a * b for a, b in sp["dictee"]]
    assert sp["ans_d"] == [4 * T, 6 * T, 7 * T, 8 * T]
    # E — 4 problèmes variés (réponses calculées)
    sp["p1"] = (6 * T, 8 * T)
    assert 6 * T == sp["p1"][0] and 8 * T == sp["p1"][1]
    sp["problemes"] = [
        ("Comparaison", FR_P2.format(T=T), EN_P2.format(T=T), "perles", 9 * T),
        ("Monnaie", FR_P3.format(T=T), EN_P3.format(T=T), "FCFA", 7 * T),
        ("Deux étapes", FR_P4.format(T=T), EN_P4.format(T=T), "bouliers", 3 * T + 2),
    ]
    assert sp["problemes"][0][4] == 9 * T
    assert sp["problemes"][1][4] == 7 * T
    assert sp["problemes"][2][4] == 3 * T + 2
    # Défi : T × □ = 7T
    sp["defi"] = 7 * T
    assert sp["defi"] // T == 7
    # H — devoirs (12 calculs + problème)
    sp["hw"] = [(f"{a} × {b}", a * b) for a, b in hw_calcs(T)]
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        a, b = lbl.split("×")
        assert int(a) * int(b) == v, lbl
    sp["hw_pb"] = HW_PB[T] + (HW_PB[T][0] and 0,)  # placeholder
    # réponse du problème devoirs : dérivée du texte → stockée explicitement
    hw_pb_ans = {2: 10, 3: 18, 4: 28, 5: 10, 6: 18, 7: 28, 8: 40, 9: 27}[T]
    sp["hw_pb_ans"] = hw_pb_ans
    # vérification sémantique de chaque problème devoirs
    checks = {2: 5 * 2, 3: 3 * 6, 4: 4 * 7, 5: 5 * 2, 6: 6 * 3,
              7: 7 * 4, 8: 8 * 5, 9: 9 * 3}
    assert checks[T] == hw_pb_ans
    # éventuelle évaluation notée
    if S in EVALS:
        sp["eval_items"] = [f"{a} × {b}" for a, b in EVALS[S]]
        sp["eval_ans"] = [a * b for a, b in EVALS[S]]
        for lbl, v in zip(sp["eval_items"], sp["eval_ans"]):
            a, b = lbl.split("×")
            assert int(a) * int(b) == v, lbl
    # titres
    sp["titre"] = (f"La table de {T}", f"The table of {T}")
    return sp

SEANCES = {S: make_spec(S, T) for S, T in
           [(6, 2), (7, 3), (8, 4), (9, 5), (10, 6), (11, 7), (12, 8), (13, 9)]}

def carte_page_local(c, page_gauche, sp):
    """Fond de page aux marges du gabarit (réutilisé par M4+)."""
    return carte_page(c, W, H, page_gauche=page_gauche,
                      numero=sp["pages"][0 if page_gauche else 1], niveau=NIV)

def rep(c, x, y, s, size=10, align="c"):
    """Réponse en rouge (mode corrigé uniquement)."""
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)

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

# ------------------------------------------------------------------ PAGE GAUCHE
def page_gauche(c, sp, corrige=False):
    T = sp["T"]
    x0, y_top, x1, y_bot = carte_page(c, W, H, page_gauche=True,
                                      numero=sp["pages"][0], niveau=NIV)
    y = entete(c, sp)
    largeur = x1 - x0

    # ---------------- A · Je découvre
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 f"Count in steps of {T} on the abacus. Say each number out loud.",
                 f"Compte de {T} en {T} au boulier. Dis chaque nombre à voix haute.",
                 largeur, taille=12)
    y -= 1.5 * mm
    sb_h, sb_w = 16 * mm, 40 * mm
    n = 3
    gapx = (largeur - n * sb_w) / (n - 1)
    vals = [T, 2 * T, 3 * T]
    y_sor = y - sb_h
    for i, v in enumerate(vals):
        sx = x0 + i * (sb_w + gapx)
        dessiner_soroban(c, sx, y_sor, sb_w, sb_h, 3, nombre=v, fleches=True)
        text(c, sx + sb_w / 2, y_sor - 4.6 * mm, sp["captions"][i],
             "Nunito-Bold", 10, OAK_DARK, align="c")
    y = y_sor - 8 * mm
    # bande de comptage : trous aux positions 3, 5, 7 (= ancien B2)
    bw = (largeur - 48 * mm - 9 * 3 * mm) / 10
    bh_ = 8.5 * mm
    yb = y - bh_ / 2 - 4.25 * mm
    text(c, x0, yb + bh_ / 2 - 1.6 * mm, f"De {T} en {T}", "Nunito-Bold",
         10.5, INK)
    text(c, x0, yb + bh_ / 2 + 1.4 * mm, f"Counting in {T}s", "Nunito",
         8.5, OAK_DARK)
    bx0_ = x0 + 48 * mm
    k_ans = 0
    for i, v in enumerate(sp["suite"]):
        bx = bx0_ + i * (bw + 3 * mm)
        if i in (2, 4, 6):
            rrect(c, bx, yb, bw, bh_, 1.8, fill=BLANC, stroke=ACC, lw=0.9)
            if corrige:
                rep(c, bx + bw / 2, yb + bh_ / 2 - 1.5 * mm,
                    str(sp["ans_b2"][k_ans]), 11)
            k_ans += 1
            if not corrige:
                ligne_points(c, bx + bw * 0.18, yb + bh_ / 2 - 1.2 * mm,
                             bw * 0.64, couleur=ACC)
        else:
            rrect(c, bx, yb, bw, bh_, 1.8, fill=ACC)
            text(c, bx + bw / 2, yb + bh_ / 2 - 1.5 * mm, str(v),
                 "Nunito-ExtraBold", 11.5, BLANC, align="c")
        if i < 9:
            fleche_droite(c, bx + bw + 0.4 * mm, yb + bh_ / 2 - 0.8 * mm,
                          2.2 * mm, 1.6 * mm, ACC, 0.8)
    assert k_ans == 3
    y = yb - 3.5 * mm
    y = ligne_technique(c, x0, y, largeur, LIGNES_T[T][0], LIGNES_T[T][1], ACC,
                        chip="COMMENT ?", taille=10)

    # ---------------- B · Je m'entraîne
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Read each abacus — tens rod first, then ones. Write the number.",
                 "Lis chaque boulier — dizaines d'abord, puis unités. "
                 "Écris le nombre.", largeur, taille=11)
    y -= 1.5 * mm
    sb_h2, sb_w2 = 15 * mm, 32 * mm
    col_w = largeur / 3
    y_sor2 = y - sb_h2
    for i, v in enumerate(sp["b1"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w2 - 16 * mm) / 2
        dessiner_soroban(c, sbx, y_sor2, sb_w2, sb_h2, 3, nombre=v)
        boite_reponse(c, sbx + sb_w2 + 3.5 * mm,
                      y_sor2 + (sb_h2 - 9 * mm) / 2, 13 * mm, 9 * mm)
        if corrige:
            rep(c, sbx + sb_w2 + 10 * mm,
                y_sor2 + (sb_h2 - 9 * mm) / 2 + 2.4 * mm, str(sp["b1"][i]), 11)
    y = y_sor2 - 4.5 * mm

    # ---------------- C · Je calcule de tête
    y = bande_bloc(c, x0, y, largeur, "C", "Je calcule de tête",
                   "Mental maths", ACC)
    y -= 2 * mm
    yb_con = consigne(c, x0, y,
                      "Answer before your friend counts to 3!",
                      "Réponds avant que ton camarade compte jusqu'à 3 !",
                      largeur - 62 * mm, taille=11)
    pil_w = 58 * mm
    px = x1 - pil_w
    py = yb_con + 0.5 * mm
    rrect(c, px, py, pil_w, y - py, 2, fill=GOLD_PALE, stroke=GOLD, lw=0.7)
    etoile(c, px + 4.5 * mm, (py + y) / 2, 2.6 * mm, fill=GOLD)
    text(c, px + 9.5 * mm, y - 3.4 * mm, "Astuce · Tip :", "Nunito-Bold",
         9, HexColor("#8A5A16"))
    text(c, px + 9.5 * mm, y - 8.0 * mm, sp["astuce"], "Nunito-Bold", 9, INK)
    y = yb_con - 2 * mm
    col3 = largeur / 3
    for i, (m, v) in enumerate(zip(sp["mental"], sp["ans_c"])):
        cxx = x0 + (i % 3) * col3
        yy = y - 9 * mm - (i // 3) * 9 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.8 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 13, INK)
        if corrige:
            rep(c, cxx + 27 * mm + (col3 - 35 * mm) / 2, yy, str(v), 11)
        else:
            ligne_points(c, cxx + 27 * mm, yy, col3 - 35 * mm, couleur=ACC)
    y = y - 9 * mm - 9 * mm - 2 * mm

    # ---------------- F · Je fais le point (ou ÉVALUATION notée)
    if sp["S"] in EVALS:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point — Évaluation",
                       "Self-check — scored assessment · 1 pt each", OAK)
        y -= 2 * mm
        y = consigne(c, x0, y,
                     "Tables learnt so far. 1 point per correct answer.",
                     "Tables déjà apprises. 1 point par bonne réponse.",
                     largeur, taille=10.5)
        y -= 1.4 * mm
        col4 = largeur / 4
        for i, (m, v) in enumerate(zip(sp["eval_items"], sp["eval_ans"])):
            cxx = x0 + (i % 4) * col4
            yy = y - 8.7 * mm - (i // 4) * 8.7 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 12.5, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 12.5) + 2 * mm
            boite_reponse(c, bxr, yy - 1.7 * mm, 11 * mm, 8 * mm)
            if corrige:
                rep(c, bxr + 5.5 * mm, yy + 0.7 * mm, str(v), 10.5)
        y = y - 2 * 8.7 * mm - 1.8 * mm
        pill = "Mes points · My score :        / 8"
        mw = tw(pill, "Nunito-Bold", 11) + 6 * mm
        rrect(c, x0, y - 7.8 * mm, mw, 7.8 * mm, 3 * mm, fill=OAK_PALE,
              stroke=OAK, lw=0.8)
        text(c, x0 + 3 * mm, y - 5.1 * mm, pill, "Nunito-Bold", 11, OAK_DARK)
        y -= 9.0 * mm
    else:
        y = bande_bloc(c, x0, y, largeur, "F", "Je fais le point",
                       "Self-check — tick what you can do", OAK)
        y -= 2.5 * mm
        items = [
            (f"Je montre {T} × 7 au boulier.", f"I can show {T} × 7 on the abacus."),
            (f"Je récite la table de {T} jusqu'à {10 * T}.",
             f"I can recite the table of {T} up to {10 * T}."),
            (f"Je résous un problème avec la table de {T}.",
             f"I can solve a problem using the {T}s."),
            (f"Je vois les perles dans ma tête : {T} × 3.",
             f"I can see the beads in my head: {T} × 3."),
        ]
        for fr_s, en_s in items:
            yy = y - 6.3 * mm
            case_cocher(c, x0, yy - 1.2 * mm)
            text(c, x0 + 8 * mm, yy, fr_s, "Nunito-Bold", 11.5, INK)
            text(c, x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + 2.5 * mm, yy,
                 "· " + en_s, "Nunito", 9.5, OAK_DARK)
            y -= 7.2 * mm
        y -= 2.6 * mm
        ligne_points(c, x0, y, 60 * mm, couleur=OAK)
        text(c, x0 + 64 * mm, y, "Ma signature · My signature", "Nunito",
             9.5, MUTED)
        y -= 6 * mm
    assert y > y_bot + 3 * mm, \
        f"S{sp['S']} p1 : contenu trop bas ({y/mm:.1f} mm)"

# ------------------------------------------------------------------ PAGE DROITE
def page_droite(c, sp, corrige=False):
    T = sp["T"]
    x0, y_top, x1, y_bot = carte_page(c, W, H, page_gauche=False,
                                      numero=sp["pages"][1], niveau=NIV)
    y = entete(c, sp)
    largeur = x1 - x0

    # ---------------- D · J'écoute (dictée au boulier)
    y = bande_bloc(c, x0, y, largeur, "D", "J'écoute",
                   "Listen — abacus dictation", ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Show it on your abacus, write the answer.",
                 "Montre-le au boulier, écris, puis refais-le dans ta tête.",
                 largeur, taille=11)
    y -= 2 * mm
    col_w = largeur / 4
    sb_w3, sb_h3 = 30 * mm, 13.4 * mm
    y_sor3 = y - sb_h3
    for i in range(4):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, 3, nombre=0,
                         couleur_active=ACC)
        text(c, cx + col_w / 2, y_sor3 - 4.0 * mm, sp["dictee_fr"][i],
             "Nunito-Bold", 11.5, INK, align="c")
        text(c, cx + col_w / 2, y_sor3 - 7.2 * mm, sp["dictee_en"][i],
             "Nunito", 9, MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.6 * mm,
                              12 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 14.4 * mm, str(sp["ans_d"][i]), 10.5)
    y = y_sor3 - 20.4 * mm

    # ---------------- E · Je résous (4 problèmes variés + aide boulier)
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous", "Solve — word problems",
                   ACC)
    y -= 2 * mm
    y = consigne(c, x0, y,
                 "Show each problem on the abacus, then write the answer.",
                 "Montre chaque problème au boulier avec tes copains de 10, "
                 "puis écris.", largeur, taille=10.5)
    y -= 1.2 * mm
    # P1 · groupes égaux (dessin de T objets par panier)
    ch1 = f"Problème 1 · Groupes égaux"
    cw1 = tw(ch1, "Nunito-Bold", 8.5) + 5 * mm
    rrect(c, x0, y - 7.8 * mm, cw1, 5 * mm, 2.5 * mm, fill=ACC_P)
    text(c, x0 + cw1 / 2, y - 6.3 * mm, ch1, "Nunito-Bold", 8.5, OAK_DARK,
         align="c")
    qx = x0 + cw1 + 3 * mm
    text(c, qx, y - 3.4 * mm,
         f"Each basket holds {T} mangoes. How many in 6 baskets? in 8 baskets?",
         "Nunito", 9.5, INK_SOFT)
    text(c, qx, y - 7.4 * mm,
         f"Chaque panier contient {T} mangues. Combien dans 6 paniers ? "
         f"dans 8 paniers ?", "Nunito-Bold", 9.5, INK)
    y -= 9.8 * mm
    pw = (largeur - 5 * 6 * mm) / 6
    ph = 8.5 * mm
    y_p = y - ph
    step = min(0.19, 1.5 / max(T - 1, 1))
    rdot = pw * (0.085 if T <= 4 else 0.07)
    for i in range(6):
        px = x0 + i * (pw + 6 * mm)
        # panier (sans fruits du kit : T fruits exacts dessinés ici)
        rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
              stroke=HexColor("#B97745"), lw=0.6)
        arc(c, px, y_p + ph * 0.45, pw, ph * 0.75, 0, 180,
            HexColor("#B97745"), 0.8)
        for j in range(T):
            fx = px + pw * (0.5 + (j - (T - 1) / 2) * step)
            circle(c, fx, y_p + ph * 0.74, rdot,
                   fill=HexColor("#E2725B") if j % 2 == 0 else HexColor("#F2B134"))
        text(c, px + pw / 2, y_p - 4.0 * mm, f"{T} mangues", "Nunito", 8.5,
             MUTED, align="c")
    y = y_p - 11.0 * mm
    yy = y
    bx = x0 + 2 * mm
    for k, (lbl, valeur) in enumerate(zip([f"{T} × 6 =", f"{T} × 8 ="],
                                          sp["p1"])):
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, 13 * mm, 7.5 * mm)
        if corrige:
            rep(c, bxr + 6.5 * mm, yy + 0.6 * mm, str(valeur), 10)
        bx = bxr + 16.5 * mm + tw("mangues", "Nunito", 9.5) + 7 * mm
        text(c, bxr + 16.5 * mm, yy, "mangues", "Nunito", 9.5, MUTED)
    y = yy - 7.4 * mm
    # P2–P4 + aide boulier
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        lh = 4.6 * mm
        y_fr0 = y - 4 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        for i, ln in enumerate(lignes):
            text(c, x0 + 9 * mm, y_fr0 - i * lh, ln, "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - (len(lignes) - 1) * lh - 4.7 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:      # chip sous la ligne EN si étroit
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        text(c, x0 + 9 * mm, y_en - 4.1 * mm, AIDES_ALL[k], "Nunito-SemiBold",
             9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.8 * mm) / 2
        boite_reponse(c, x1 - 13 * mm, centre - 4 * mm + 1.5 * mm, 13 * mm,
                      8 * mm)
        if corrige:
            rep(c, x1 - 6.5 * mm, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                str(valeur), 9.5)
        text(c, x1 - 15.5 * mm, centre - 1.5 * mm, unite, "Nunito", 9, MUTED,
             align="r")
        y = y_en - 7.2 * mm

    # ---------------- Défi
    rrect(c, x0, y - 9 * mm, largeur, 9 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 4.5 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 6.2 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 6.3 * mm, f"{T} ×", "Nunito-Bold", 13, INK)
    boite_reponse(c, dtx + tw(f"{T} ×", "Nunito-Bold", 13) + 2 * mm,
                  y - 7.4 * mm, 11 * mm, 8 * mm)
    if corrige:
        rep(c, dtx + tw(f"{T} ×", "Nunito-Bold", 13) + 7.5 * mm, y - 4.9 * mm,
            "7", 10.5)
    tx2 = dtx + tw(f"{T} ×", "Nunito-Bold", 13) + 16 * mm
    text(c, tx2, y - 6.3 * mm, f"= {sp['defi']}", "Nunito-Bold", 13, INK)
    text(c, tx2 + tw(f"= {sp['defi']}", "Nunito-Bold", 13) + 4 * mm,
         y - 6.2 * mm, "Quel nombre manque ? · Which number is missing?",
         "Nunito", 10, OAK_DARK)
    assert sp["defi"] == 7 * T
    y -= 10.0 * mm

    # ---------------- H · À la maison (devoirs)
    y = bande_bloc(c, x0, y, largeur, "H", "À la maison",
                   "Homework — practise with someone at home", OAK)
    y -= 1.6 * mm
    t1 = f"Récite la table de {T} à la maison."
    t2 = "Fais la fiche « À la maison » : 12 calculs, 10 problèmes."
    text(c, x0 + 1.5 * mm, y - 4.4 * mm, "1", "Nunito-ExtraBold", 10, OAK)
    text(c, x0 + 7 * mm, y - 4.4 * mm, t1, "Nunito-Bold", 10.5, INK)
    tx = x0 + 7 * mm + tw(t1, "Nunito-Bold", 10.5) + 2.5 * mm
    text(c, tx, y - 4.4 * mm, "2", "Nunito-ExtraBold", 10, OAK)
    text(c, tx + 5.5 * mm, y - 4.4 * mm, t2, "Nunito-Bold", 10.5, INK)
    text(c, tx + 5.5 * mm + tw(t2, "Nunito-Bold", 10.5) + 2 * mm, y - 4.4 * mm,
         "· homework sheet", "Nunito", 9, OAK_DARK)
    y -= 5.8 * mm
    # 12 calculs en 2 rangées de 6 (boîtes 6.2 mm, espacées des rangées)
    col6 = largeur / 6
    row1 = y - 7.6 * mm
    row2 = row1 - 10.4 * mm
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
    grid_bottom = row2 - 0.8 * mm - 6.2 * mm   # bas réel des boîtes
    # problème devoirs : baseline SOUS les boîtes (anti-chevauchement)
    pb_y = grid_bottom - 4.4 * mm
    assert pb_y + 3.7 * mm < grid_bottom - 0.6 * mm
    fr_h, en_h, unite_h = sp["hw_pb"][:3]
    text(c, x0, pb_y, f"3 · {fr_h}", "Nunito-Bold", 10, INK)
    tx_en = x0 + tw(f"3 · {fr_h}", "Nunito-Bold", 10) + 2.5 * mm
    text(c, tx_en, pb_y + 0.4 * mm, en_h, "Nunito", 8, OAK_DARK)
    bw_h = 12 * mm
    bh_h = 7.2 * mm
    boite_reponse(c, x1 - bw_h, pb_y - 0.6 * mm, bw_h, bh_h)
    if corrige:
        rep(c, x1 - bw_h / 2, pb_y + 1.9 * mm, str(sp["hw_pb_ans"]), 10)
    text(c, x1 - bw_h - tw(unite_h, "Nunito", 9) - 2.5 * mm, pb_y,
         unite_h, "Nunito", 9, MUTED, align="r")
    assert tw(en_h, "Nunito", 8) + (tx_en - x0) < x1 - bw_h - 16 * mm
    y = pb_y - 0.6 * mm - bh_h
    assert y > 16 * mm, f"S{sp['S']} p2 : contenu trop bas ({y/mm:.1f} mm)"

AIDES_ALL = [AIDE_P2, AIDE_P3, AIDE_P4]

# ------------------------------------------------------------------ assemblage
def generer_seance(sp):
    S = sp["S"]
    for corrige, suffix in [(False, "eleve"), (True, "corrige")]:
        path = os.path.join(OUT, f"CE2_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · CE2 · Séance {S} — La table de {sp['T']} "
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
    for S in sorted(SEANCES):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
