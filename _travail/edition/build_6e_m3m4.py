"""
6e — Module M3 (S6–8 : la division warizan — ÷3×1 puis ÷3×2).
Niveau 8 (G7) — EN : IB MYP 2. Même gabarit que M1/M2 : page
gauche A/B/C/F, page droite D/E/Défi/H. Évaluation /8 en S8.
Sorobans 4 tiges (dividendes ≤ 4 032). Branches A/B dédiées :
démo warizan + cartes de division. Réponses CALCULÉES + asserts.
"""

import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "livraison", "6e")
os.makedirs(OUT, exist_ok=True)
W, H = 210 * mm, 297 * mm
NIV = 8
ACC = ACCENT[NIV]
ACC_P = ACCENT_PALE[NIV]
M_G, M_D, M_H, M_B = 14 * mm, 14 * mm, 13 * mm, 13 * mm
FOOT = "Abacus · Livre de l'élève · 6e — AICB · Oak International School"


def fmt(n):
    """Espace simple pour les milliers (int ; float -> str)."""
    if isinstance(n, int):
        return str(n) if n < 10000 else f"{n:,}".replace(",", " ")
    s = f"{n:g}"
    if "." in s:
        i0 = s.index(".")
        part = s[:i0]
        if len(part) > 4 and part.isdigit():
            s = f"{int(part):,}".replace(",", " ") + s[i0:]
        else:
            s = part + s[i0:]
    elif len(s) > 4 and s.isdigit():
        s = f"{int(s):,}".replace(",", " ")
    return s


def hval(t):
    """Valeur d'un terme : accepte '1M' (= 1 000 000), espaces."""
    t = t.strip()
    if t.endswith("M"):
        digits = "".join(ch for ch in t[:-1] if ch.isdigit())
        return int(digits) * 1000000
    digits = "".join(ch for ch in t if ch.isdigit())
    return int(digits)


def carte_page_local(c, page_gauche, sp):
    """Fond de page 6e (paramètre footer du kit)."""
    return carte_page(c, W, H, page_gauche=page_gauche,
                      numero=sp["pages"][0 if page_gauche else 1],
                      niveau=NIV, footer=FOOT)


def rep(c, x, y, s, size=10, align="c"):
    """Réponse en rouge (mode corrigé uniquement)."""
    text(c, x, y, s, "Nunito-ExtraBold", size, RED, align=align)


# ------------------------------------------------------------------ données
def make_spec(S):
    sp = dict(S=S, pages=(2 * S + 6, 2 * S + 7))
    if S == 6:
        sp["tag"] = "Module 3 · La division"
        sp["titre"] = ("Diviser : ÷3×1", "Dividing: ÷3×1")
        sp["tiges"] = 4
        sp["a_en"] = ("Warizan: set the dividend, divide rod by rod with "
                      "the divisor's table.")
        sp["a_fr"] = ("Warizan : pose le dividende, divise tige par tige "
                      "avec la table du diviseur.")
        sp["ligne"] = ("Je pose le dividende, table de 2, tige par tige.",
                       "I set the dividend, table of 2, rod by rod.")
        sp["demo"] = 846
        assert 846 // 2 == 423 and 423 * 2 == 846
        sp["demo_cap"] = ("846 ÷ 2 = 423", "846 ÷ 2 = 423 — rod by rod")
        sp["b_en"] = "Divide. Check each answer with ×."
        sp["b_fr"] = "Divise. Vérifie chaque réponse avec ×."
        sp["b_div"] = [("846 ÷ 2 =", 423), ("639 ÷ 3 =", 213),
                       ("448 ÷ 4 =", 112), ("936 ÷ 6 =", 156),
                       ("735 ÷ 5 =", 147), ("864 ÷ 8 =", 108)]
        for lead, q in sp["b_div"]:
            a, b = [int(t) for t in lead.replace("=", "").split("÷")]
            assert a // b == q and b * q == a, lead
        sp["mental"] = ["63 ÷ 7", "48 ÷ 6", "96 ÷ 8", "54 ÷ 9",
                        "72 ÷ 8", "81 ÷ 9"]
        sp["ans_c"] = [9, 8, 12, 6, 9, 9]
        sp["astuce"] = "tige par tige"
        sp["dictee"] = [("neuf cent douze", "Nine hundred twelve", 912),
                        ("huit cent six", "Eight hundred six", 806),
                        ("sept cent vingt", "Seven hundred twenty", 720),
                        ("six cent quinze", "Six hundred fifteen", 615)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de perles",
                        q_en="96 beads into 8 equal bags. How many per bag?",
                        q_fr="96 perles en 8 sacs égaux. Combien par sac ?",
                        boxes=(12, 8, 8, "par sac"), unite="perles")
        sp["p1"]["rows"] = [("96 ÷ 8 =", 12)]
        assert 96 // 8 == 12
        sp["aide234"] = [
            "Aide · Help : 846 ÷ 2 · table de 2, tige par tige.",
            "Aide · Help : 96 ÷ 8 · 8 × 12 = 96 : vérifie !",
            "Aide · Help : 735 ÷ 5 · 5 × 147 = 735 : vérifie !",
        ]
        sp["problemes"] = [
            ("Division", "639 perles en 3 colliers : par collier ?",
             "639 beads into 3 necklaces.", "perles", 213),
            ("Monnaie", "864 FCFA en 8 enfants : chacun ?",
             "864 FCFA among 8 children.", "FCFA", 108),
            ("Deux étapes", "735 cartes en 5 paquets, puis − 12. Combien ?",
             "735 cards into 5 packs, then 12 fewer.", "cartes", 135),
        ]
        assert 735 // 5 - 12 == 135
        sp["defi"] = ("", "× 8", 96, 12)
        assert 12 * 8 == 96
        sp["h_t1"] = "1 · Refais 846 ÷ 2 et 639 ÷ 3 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("846 ÷ 2", 423), ("639 ÷ 3", 213), ("448 ÷ 4", 112),
                    ("936 ÷ 6", 156), ("735 ÷ 5", 147), ("864 ÷ 8", 108),
                    ("952 ÷ 4", 238), ("672 ÷ 6", 112), ("875 ÷ 7", 125),
                    ("984 ÷ 8", 123), ("768 ÷ 6", 128), ("855 ÷ 9", 95)]
        sp["h_pb"] = [
            ("Division", "639 perles en 3 colliers : par collier ?",
             "639 beads into 3 necklaces.", "perles", 213),
            ("Monnaie", "864 FCFA en 8 enfants : chacun ?",
             "864 FCFA among 8 children.", "FCFA", 108),
            ("Deux étapes", "735 cartes en 5 paquets, puis − 12 ?",
             "735 cards into 5 packs, 12 fewer.", "cartes", 135),
            ("Partage", "952 feuillets en 4 classes : par classe ?",
             "952 sheets into 4 classes.", "feuillets", 238),
            ("Facteur manquant", "□ × 6 = 936. Quel est le facteur ?",
             "□ × 6 = 936. Find the factor.", "facteur", 156),
            ("Division", "875 mangues en 7 paniers : par panier ?",
             "875 mangoes into 7 baskets.", "mangues", 125),
            ("Deux étapes", "672 ÷ 6, puis + 15. Combien ?",
             "672 ÷ 6, then add 15.", "perles", 127),
            ("Monnaie", "984 FCFA en 8 enfants : chacun ?",
             "984 FCFA among 8 children.", "FCFA", 123),
            ("Comparaison", "Fati a 3 fois les 112 cartes d'Ali.",
             "3 times Ali's 112 cards.", "cartes", 336),
            ("Partage", "768 craies en 6 boîtes : par boîte ?",
             "768 chalks into 6 boxes.", "craies", 128),
        ]
        assert 672 // 6 + 15 == 127 and 3 * 112 == 336
        sp["f"] = [("Je pose la division au boulier (warizan).",
                    "I set division on the abacus (warizan)."),
                   ("Je divise tige par tige.", "I divide rod by rod."),
                   ("Je vérifie avec la multiplication.",
                    "I check with multiplication."),
                   ("Je partage en groupes égaux.",
                    "I share into equal groups.")]
    elif S == 7:
        sp["tag"] = "Module 3 · La division"
        sp["titre"] = ("Diviser : ÷3×2", "Dividing: ÷3×2")
        sp["tiges"] = 4
        sp["a_en"] = "Two-digit divisor: try the table, check, adjust."
        sp["a_fr"] = ("Diviseur à 2 chiffres : essaie la table, vérifie, "
                      "ajuste.")
        sp["ligne"] = ("J'essaie la table du diviseur, je vérifie par ×.",
                       "I try the divisor's table, then check with ×.")
        sp["demo"] = 936
        assert 936 // 78 == 12 and 78 * 12 == 936
        sp["demo_cap"] = ("936 ÷ 78 = 12", "936 ÷ 78 = 12 — check 78 × 12")
        sp["b_en"] = "Divide by a two-digit divisor. Check with ×."
        sp["b_fr"] = "Divise par un diviseur à 2 chiffres. Vérifie avec ×."
        sp["b_div"] = [("936 ÷ 78 =", 12), ("756 ÷ 54 =", 14),
                       ("621 ÷ 27 =", 23), ("832 ÷ 26 =", 32),
                       ("588 ÷ 49 =", 12), ("884 ÷ 68 =", 13)]
        for lead, q in sp["b_div"]:
            a, b = [int(t) for t in lead.replace("=", "").split("÷")]
            assert a // b == q and b * q == a, lead
        sp["mental"] = ["96 ÷ 8", "12 × 7", "84 ÷ 7", "13 × 6",
                        "91 ÷ 7", "14 × 6"]
        sp["ans_c"] = [12, 84, 12, 78, 13, 84]
        sp["astuce"] = "78 × 12 = 936"
        sp["dictee"] = [("six cent vingt-un", "Six hundred twenty-one",
                         621),
                        ("huit cent trente-deux",
                         "Eight hundred thirty-two", 832),
                        ("six cent quinze", "Six hundred fifteen", 615),
                        ("sept cent vingt-six", "Seven hundred twenty-six",
                         726)]
        sp["p1"] = dict(chip="Problème 1 · Camions de cartons",
                        q_en="Each truck carries 78 boxes. How many in "
                             "12? in 6?",
                        q_fr="Chaque camion transporte 78 cartons. "
                             "Combien dans 12 ? dans 6 ?",
                        boxes=(78, 12, 6, ""), unite="cartons")
        sp["p1"]["rows"] = [("12 × 78 =", 936), ("6 × 78 =", 468)]
        assert 12 * 78 == 936 and 6 * 78 == 468
        sp["aide234"] = [
            "Aide · Help : 936 ÷ 78 · essaie 78 × 12 = 936 : oui !",
            "Aide · Help : 875 ÷ 25 · 25 × 35 = 875 : vérifie !",
            "Aide · Help : 672 ÷ 56 · 56 × 12 = 672 : vérifie !",
        ]
        sp["problemes"] = [
            ("Division", "875 FCFA en 25 enfants : chacun ?",
             "875 FCFA among 25 children.", "FCFA", 35),
            ("Division", "672 perles en 56 colliers : par collier ?",
             "672 beads into 56 necklaces.", "perles", 12),
            ("Deux étapes", "936 cartes en 78 paquets, puis + 5. Combien ?",
             "936 cards into 78 packs, then 5 more.", "paquets", 17),
        ]
        assert 936 // 78 + 5 == 17
        sp["defi"] = ("", "÷ 78", 12, 936)
        assert 936 // 78 == 12
        sp["h_t1"] = "1 · Refais 936 ÷ 78 et 875 ÷ 25 au boulier."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("936 ÷ 78", 12), ("875 ÷ 25", 35), ("672 ÷ 56", 12),
                    ("952 ÷ 4", 238), ("4 032 ÷ 6", 672),
                    ("875 ÷ 7", 125), ("936 ÷ 6", 156), ("621 ÷ 27", 23),
                    ("884 ÷ 68", 13), ("756 ÷ 54", 14), ("832 ÷ 26", 32),
                    ("588 ÷ 49", 12)]
        sp["h_pb"] = [
            ("Division", "875 FCFA en 25 enfants : chacun ?",
             "875 FCFA among 25 children.", "FCFA", 35),
            ("Division", "672 perles en 56 colliers : par collier ?",
             "672 beads into 56 necklaces.", "perles", 12),
            ("Deux étapes", "936 cartes en 78 paquets, puis + 5 ?",
             "936 cards into 78 packs, 5 more.", "paquets", 17),
            ("Division", "588 perles en 49 sacs : par sac ?",
             "588 beads into 49 bags.", "perles", 12),
            ("Monnaie", "621 FCFA en 27 enfants : chacun ?",
             "621 FCFA among 27 children.", "FCFA", 23),
            ("Division", "832 feuillets en 26 classes : par classe ?",
             "832 sheets into 26 classes.", "feuillets", 32),
            ("Deux étapes", "884 ÷ 68, puis × 3. Combien ?",
             "884 ÷ 68, then times 3.", "cartes", 39),
            ("Comparaison", "Yao a 4 fois les 35 perles de Fati.",
             "4 times Fati's 35 beads.", "perles", 140),
            ("Partage", "756 craies en 54 boîtes : par boîte ?",
             "756 chalks into 54 boxes.", "craies", 14),
            ("Facteur manquant", "□ × 54 = 756. Quel est le facteur ?",
             "□ × 54 = 756. Find the factor.", "facteur", 14),
        ]
        assert 884 // 68 * 3 == 39 and 4 * 35 == 140
        sp["f"] = [("Je divise par un diviseur à 2 chiffres.",
                    "I divide by a two-digit divisor."),
                   ("J'essaie la table, puis je vérifie.",
                    "I try the table, then check."),
                   ("Je vérifie avec la multiplication.",
                    "I check with multiplication."),
                   ("Je résous des partages du quotidien.",
                    "I solve everyday sharing problems.")]
    elif S == 8:
        sp["tag"] = "Module 3 · La division"
        sp["titre"] = ("Le point — la division", "Review — division")
        sp["tiges"] = 4
        sp["a_en"] = "Check-up: set, divide, check with ×."
        sp["a_fr"] = "Bilan : pose, divise, vérifie avec ×."
        sp["ligne"] = ("Lire, diviser, vérifier : tout se contrôle par ×.",
                       "Read, divide, check: everything is checked by ×.")
        sp["demo"] = 4032
        assert 4032 // 6 == 672 and 672 * 6 == 4032
        sp["demo_cap"] = ("4 032 ÷ 6 = 672",
                          "4 032 ÷ 6 = 672 — check 672 × 6")
        sp["b_en"] = "Divide. Check each answer with ×."
        sp["b_fr"] = "Divise. Vérifie chaque réponse avec ×."
        sp["b_div"] = [("846 ÷ 2 =", 423), ("936 ÷ 78 =", 12),
                       ("875 ÷ 25 =", 35), ("672 ÷ 56 =", 12),
                       ("4 032 ÷ 6 =", 672), ("884 ÷ 68 =", 13)]
        for lead, q in sp["b_div"]:
            a, b = [int(t.replace(" ", ""))
                    for t in lead.replace("=", "").split("÷")]
            assert a // b == q and b * q == a, lead
        sp["mental"] = ["96 ÷ 8", "12 × 7", "846 ÷ 2", "13 × 6",
                        "875 ÷ 25", "936 ÷ 78"]
        sp["ans_c"] = [12, 84, 423, 78, 35, 12]
        sp["astuce"] = "vérifie avec ×"
        sp["dictee"] = [("neuf cent douze", "Nine hundred twelve", 912),
                        ("six cent quinze", "Six hundred fifteen", 615),
                        ("huit cent six", "Eight hundred six", 806),
                        ("neuf cent trente-six", "Nine hundred thirty-six",
                         936)]
        sp["p1"] = dict(chip="Problème 1 · Sacs de perles",
                        q_en="Each bag holds 12 beads. How many in 8? in 4?",
                        q_fr="Chaque sac contient 12 perles. Combien dans "
                             "8 ? dans 4 ?",
                        boxes=(12, 8, 4, "par sac"), unite="perles")
        sp["p1"]["rows"] = [("8 × 12 =", 96), ("4 × 12 =", 48)]
        assert 8 * 12 == 96 and 4 * 12 == 48
        sp["aide234"] = [
            "Aide · Help : 936 ÷ 78 · 78 × 12 = 936 : vérifie !",
            "Aide · Help : 846 ÷ 2 · table de 2, tige par tige.",
            "Aide · Help : 4 032 ÷ 6 · 6 × 672 = 4 032 : vérifie !",
        ]
        sp["problemes"] = [
            ("Division", "846 perles en 2 sacs : par sac ?",
             "846 beads into 2 bags.", "perles", 423),
            ("Monnaie", "875 FCFA en 25 enfants : chacun ?",
             "875 FCFA among 25 children.", "FCFA", 35),
            ("Deux étapes", "672 ÷ 6, puis + 15. Combien ?",
             "672 ÷ 6, then add 15.", "perles", 127),
        ]
        assert 672 // 6 + 15 == 127
        sp["defi"] = ("", "÷ 2", 423, 846)
        assert 846 // 2 == 423
        sp["h_t1"] = "1 · Refais l'évaluation sans erreur."
        sp["h_t2"] = "2 · Fiche « À la maison » : 12 calculs, 10 problèmes."
        sp["hw"] = [("846 ÷ 2", 423), ("936 ÷ 78", 12), ("875 ÷ 25", 35),
                    ("672 ÷ 56", 12), ("4 032 ÷ 6", 672),
                    ("621 ÷ 27", 23), ("884 ÷ 68", 13), ("855 ÷ 9", 95),
                    ("952 ÷ 4", 238), ("984 ÷ 8", 123), ("768 ÷ 6", 128),
                    ("4032 ÷ 6", 672)]
        sp["h_pb"] = [
            ("Division", "846 perles en 2 sacs : par sac ?",
             "846 beads into 2 bags.", "perles", 423),
            ("Division", "936 cartes en 78 paquets : par paquet ?",
             "936 cards into 78 packs.", "cartes", 12),
            ("Monnaie", "875 FCFA en 25 enfants : chacun ?",
             "875 FCFA among 25 children.", "FCFA", 35),
            ("Division", "4 032 feuillets en 6 classes : par classe ?",
             "4 032 sheets into 6 classes.", "feuillets", 672),
            ("Deux étapes", "672 ÷ 6, puis + 15. Combien ?",
             "672 ÷ 6, then add 15.", "perles", 127),
            ("Facteur manquant", "□ × 6 = 936. Quel est le facteur ?",
             "□ × 6 = 936. Find the factor.", "facteur", 156),
            ("Comparaison", "Fati a 3 fois les 112 cartes d'Ali.",
             "3 times Ali's 112 cards.", "cartes", 336),
            ("Partage", "984 craies en 8 boîtes : par boîte ?",
             "984 chalks into 8 boxes.", "craies", 123),
            ("Monnaie", "2 billets de 1 000 FCFA, puis − 250.",
             "2 notes of 1 000 FCFA, then 250 fewer.", "FCFA", 1750),
            ("Partage", "855 mangues en 9 paniers : par panier ?",
             "855 mangoes into 9 baskets.", "mangues", 95),
        ]
        assert 2000 - 250 == 1750
        sp["f"] = None
        sp["f_tag"] = "La division · Division · 1 pt each"
        sp["eval"] = [("846 ÷ 2", 423), ("936 ÷ 78", 12),
                      ("875 ÷ 25", 35), ("672 ÷ 56", 12),
                      ("4 032 ÷ 6", 672), ("621 ÷ 27", 23),
                      ("884 ÷ 68", 13), ("855 ÷ 9", 95)]
    # --- vérifications transversales
    assert len(sp["hw"]) == 12
    for lbl, v in sp["hw"]:
        if "×" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "−" in lbl:
            a, b = [hval(t) for t in lbl.split("−")]
            assert a - b == v, lbl
        else:
            a, b = [hval(t) for t in lbl.split("+")]
            assert a + b == v, lbl
    for m, v in zip(sp["mental"], sp["ans_c"]):
        if "×" in m:
            a, b = [int(t.replace(" ", "")) for t in m.split("×")]
            assert a * b == v, m
        elif "÷" in m:
            a, b = [int(t.replace(" ", "")) for t in m.split("÷")]
            assert a // b == v, m
        elif "−" in m:
            a, b = [hval(t) for t in m.split("−")]
            assert a - b == v, m
        elif "+" in m:
            assert sum(hval(t) for t in m.split("+")) == v, m
        else:
            assert False, m
    for lbl, v in sp.get("eval", []):
        if "×" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("×")]
            assert a * b == v, lbl
        elif "÷" in lbl:
            a, b = [int(t.replace(" ", "")) for t in lbl.split("÷")]
            assert a // b == v, lbl
        elif "−" in lbl:
            a, b = [hval(t) for t in lbl.split("−")]
            assert a - b == v, lbl
        elif "+" in lbl:
            assert sum(hval(t) for t in lbl.split("+")) == v, lbl
        else:
            assert False, lbl
    for _ty, _fr, _en, _u, _a in sp["problemes"]:
        assert isinstance(_a, int) and _a > 0
    return sp


SEANCES = {S: make_spec(S) for S in (6, 7, 8)}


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
    return y - 17.2 * mm

# ------------------------------------------------------------------ bloc A
def a_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "A", "Je découvre", "Discover", ACC)
    y -= 1.2 * mm
    y = consigne(c, x0, y, sp["a_en"], sp["a_fr"], largeur, taille=11.5)
    y -= 1.0 * mm
    sw, sh = 46 * mm, 14 * mm
    sx = x0 + (largeur - sw) / 2
    dessiner_soroban(c, sx, y - sh, sw, sh, sp["tiges"], nombre=sp["demo"],
                     fleches=True)
    assert tw(sp["demo_cap"][0], "Nunito-Bold", 10) < largeur, "cap A"
    text(c, x0 + largeur / 2, y - sh - 4.4 * mm, sp["demo_cap"][0],
         "Nunito-Bold", 10, OAK_DARK, align="c")
    text(c, x0 + largeur / 2, y - sh - 8.4 * mm, sp["demo_cap"][1],
         "Nunito", 8.8, MUTED, align="c")
    y = y - sh - 11.2 * mm
    y = ligne_technique(c, x0, y, largeur, sp["ligne"][0], sp["ligne"][1],
                        ACC, chip="COMMENT ?", taille=10)
    return y

# ------------------------------------------------------------------ bloc B
def b_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "B", "Je m'entraîne", "Practise", ACC)
    y -= 1.4 * mm
    y = consigne(c, x0, y, sp["b_en"], sp["b_fr"], largeur, taille=11)
    y -= 1.4 * mm
    col3 = largeur / 3
    n = len(sp["b_div"])
    for i, (lead, q) in enumerate(sp["b_div"]):
        cx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8,
              fill=ACC_P)
        text(c, cx + 4 * mm, yy, lead, "Nunito-Bold", 11, INK)
        bx = cx + 4 * mm + tw(lead, "Nunito-Bold", 11) + 1.5 * mm
        assert bx + 14 * mm <= cx + col3 - 6 * mm, f"b_div {i}"
        boite_reponse(c, bx, yy - 1.9 * mm, 13 * mm, 6.6 * mm, fill=BLANC)
        if corrige:
            rep(c, bx + 6.5 * mm, yy + 0.6 * mm, fmt(q), 9.5)
    _nr = (n + 2) // 3
    y = y - 7.8 * mm - (_nr - 1) * 9.6 * mm - 2.5 * mm - 1.4 * mm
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
    assert tw(sp["astuce"], "Nunito-Bold", 8.6) < pil_w - 12 * mm, \
        f"astuce trop large S{sp['S']}"
    text(c, px + 9.5 * mm, y - 8.2 * mm, sp["astuce"], "Nunito-Bold", 8.6,
         INK)
    y = yb_con - 1.2 * mm
    col3 = largeur / 3
    for i, (m, v) in enumerate(zip(sp["mental"], sp["ans_c"])):
        cxx = x0 + (i % 3) * col3
        yy = y - 7.8 * mm - (i // 3) * 9.6 * mm
        rrect(c, cxx, yy - 2.5 * mm, col3 - 6 * mm, 8.2 * mm, 1.8, fill=ACC_P)
        text(c, cxx + 4 * mm, yy, m, "Nunito-Bold", 11, INK)
        zx = cxx + 4 * mm + tw(m, "Nunito-Bold", 11) + 4 * mm
        zw = cxx + col3 - 8 * mm - zx
        assert zw > 12 * mm, f"mental trop large S{sp['S']} : {m}"
        if corrige:
            rep(c, zx + zw / 2, yy, fmt(v), 10.5)
        else:
            ligne_points(c, zx, yy, zw, couleur=ACC)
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
        col4 = largeur / 4
        for i, (m, v) in enumerate(sp["eval"]):
            cxx = x0 + (i % 4) * col4
            yy = y - 7.2 * mm - (i // 4) * 8.8 * mm
            num_item(c, cxx, yy - 0.6 * mm, str(i + 1), OAK, r=2.6 * mm)
            text(c, cxx + 8 * mm, yy, m, "Nunito-Bold", 10, INK)
            bxr = cxx + 8 * mm + tw(m, "Nunito-Bold", 10) + 2 * mm
            bw_f = 11 * mm if v < 100000 else 14 * mm
            assert bxr + bw_f <= cxx + col4 - 1 * mm, \
                f"eval trop large S{sp['S']} : {m}"
            boite_reponse(c, bxr, yy - 1.7 * mm, bw_f, 8 * mm)
            if corrige:
                rep(c, bxr + bw_f / 2, yy + 0.7 * mm, fmt(v),
                    9.5 if v < 100000 else 7)
        y = y - 7.2 * mm - 8.8 * mm - 1.7 * mm - 1.2 * mm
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
            assert x0 + 8 * mm + tw(fr_s, "Nunito-Bold", 11.5) + 2.5 * mm + \
                tw("· " + en_s, "Nunito", 9.5) < x1, f"f S{sp['S']}"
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
                 "Show it on your abacus, write the answer.",
                 "Montre-le au boulier, écris, puis refais-le dans ta tête.",
                 largeur, taille=10.5)
    y -= 1.0 * mm
    col_w = largeur / 4
    t = sp["tiges"]
    sb_w3 = (34 if t == 4 else (38 if t == 5 else 43)) * mm
    sb_h3 = 12.8 * mm
    y_sor3 = y - sb_h3
    for i, (fr_d, en_d, val) in enumerate(sp["dictee"]):
        cx = x0 + i * col_w
        sbx = cx + (col_w - sb_w3) / 2
        dessiner_soroban(c, sbx, y_sor3, sb_w3, sb_h3, t, nombre=0,
                         couleur_active=ACC)
        assert tw(f"« {fr_d} »", "Nunito-Bold", 10) < col_w - 2 * mm, \
            f"dictée trop large S{sp['S']} : {fr_d}"
        text(c, cx + col_w / 2, y_sor3 - 3.4 * mm, f"« {fr_d} »",
             "Nunito-Bold", 10, INK, align="c")
        assert tw(en_d, "Nunito", 8.5) < col_w - 2 * mm, \
            f"dictée EN trop large S{sp['S']} : {en_d}"
        text(c, cx + col_w / 2, y_sor3 - 6.4 * mm, en_d, "Nunito", 8.5,
             MUTED, align="c")
        boite_reponse_centree(c, cx + col_w / 2, y_sor3 - 16.6 * mm,
                              14 * mm, 8.5 * mm)
        if corrige:
            rep(c, cx + col_w / 2, y_sor3 - 13.6 * mm, fmt(val), 10.5)
    return y_sor3 - 17.4 * mm

def e_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    y = bande_bloc(c, x0, y, largeur, "E", "Je résous",
                   "Solve — word problems", ACC)
    y -= 1.0 * mm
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
    y -= 8.6 * mm
    if "boxes" in p1:
        nb, g1, g2, cap = p1["boxes"]
        nbox = max(g1, g2)
        pw = (largeur - 5 * 6 * mm) / nbox
        ph = 7.2 * mm
        y_p = y - ph
        for i in range(nbox):
            px = x0 + i * (pw + 6 * mm)
            rrect(c, px, y_p, pw, ph * 0.72, 1.5, fill=HexColor("#E8C99A"),
                  stroke=HexColor("#B97745"), lw=0.6)
            arc(c, px, y_p + ph * 0.45, pw, ph * 0.55, 0, 180,
                HexColor("#B97745"), 0.8)
            nb_s = fmt(nb)
            chw_ = tw(nb_s, "Nunito-ExtraBold", 9) + 3.6 * mm
            rrect(c, px + pw / 2 - chw_ / 2, y_p + ph * 0.20, chw_, 4.4 * mm,
                  2.2 * mm, fill=BLANC, stroke=HexColor("#B97745"), lw=0.5)
            text(c, px + pw / 2, y_p + ph * 0.20 + 1.1 * mm, nb_s,
                 "Nunito-ExtraBold", 9, INK, align="c")
            text(c, px + pw / 2, y_p - 4.0 * mm, f"{nb_s} {cap}", "Nunito",
                 8.5, MUTED, align="c")
        y = y_p - 10.4 * mm
        if "rows" in p1:
            rows = p1["rows"]
            for _lbl, _v in rows:
                assert eval(_lbl.replace("×", "*").replace("÷", "/")
                            .replace("\u2212", "-").replace("=", "")
                            .replace(" ", "").strip()) == _v, _lbl
        else:
            rows = [(f"{fmt(nb)} × {g1} =", nb * g1),
                    (f"{fmt(nb)} × {g2} =", nb * g2)]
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
        y = y - 10.4 * mm
        rows = [(f"{filled} + {empty} =", filled + empty)]
    yy = y
    bx = x0 + 2 * mm
    for lbl, val in rows:
        text(c, bx, yy, lbl, "Nunito-Bold", 12.5, INK)
        bxr = bx + tw(lbl, "Nunito-Bold", 12.5) + 3 * mm
        bw_r = 13 * mm if val < 100000 else 19 * mm
        boite_reponse(c, bxr, yy - 1.3 * mm, bw_r, 7.5 * mm)
        if corrige:
            rep(c, bxr + bw_r / 2, yy + 0.6 * mm, fmt(val),
                9.5 if val < 100000 else 8)
        text(c, bxr + 16.5 * mm, yy, p1["unite"], "Nunito", 9.5, MUTED)
        bx = bxr + 16.5 * mm + tw(p1["unite"], "Nunito", 9.5) + 7 * mm
        assert bx < x1, f"rows E trop larges S{sp['S']}"
    y = yy - 7.0 * mm
    for k, (chip, fr_p, en_p, unite, valeur) in enumerate(sp["problemes"]):
        zone_txt = largeur - 34 * mm
        lignes = wrap(fr_p, "Nunito-Bold", 10.5, zone_txt)
        assert len(lignes) == 1, fr_p
        y_fr0 = y - 3.3 * mm
        num_item(c, x0, y_fr0 + 0.5 * mm, str(k + 2), ACC, r=2.7 * mm)
        text(c, x0 + 9 * mm, y_fr0, lignes[0], "Nunito-Bold", 10.5, INK)
        y_en = y_fr0 - 4.1 * mm
        text(c, x0 + 9 * mm, y_en, en_p, "Nunito", 9.5, OAK_DARK)
        chw = tw(chip, "Nunito-Bold", 8.5) + 5 * mm
        chx = x0 + 9 * mm + tw(en_p, "Nunito", 9.5) + 3 * mm
        if chx + chw > x1 - 30 * mm:
            chx = x0 + 9 * mm
            y_en -= 5 * mm
        rrect(c, chx, y_en - 1.7 * mm, chw, 5 * mm, 2.5 * mm, fill=ACC_P)
        text(c, chx + chw / 2, y_en - 0.2 * mm, chip, "Nunito-Bold", 8.5,
             OAK_DARK, align="c")
        assert tw(sp["aide234"][k], "Nunito-SemiBold", 9) < \
            largeur - 44 * mm, f"aide trop large S{sp['S']}"
        text(c, x0 + 9 * mm, y_en - 3.5 * mm, sp["aide234"][k],
             "Nunito-SemiBold", 9, OAK_DARK)
        centre = (y - 1.5 * mm + y_en - 3.6 * mm) / 2
        bw_e = 13 * mm if valeur < 100000 else 18 * mm
        boite_reponse(c, x1 - bw_e, centre - 4 * mm + 1.5 * mm, bw_e,
                      8 * mm)
        if corrige:
            rep(c, x1 - bw_e / 2, centre - 4 * mm + 1.5 * mm + 1.9 * mm,
                fmt(valeur), 9.5 if valeur < 100000 else 8.5)
        text(c, x1 - bw_e - 2.5 * mm, centre - 1.5 * mm, unite,
             "Nunito", 9, MUTED, align="r")
        y = y_en - 5.4 * mm
    return y

def defi_block(c, sp, corrige, x0, x1, y):
    largeur = x1 - x0
    before, after, prod, ans = sp["defi"]
    rrect(c, x0, y - 7.8 * mm, largeur, 7.8 * mm, 2, fill=HexColor("#FFF7E6"),
          stroke=GOLD, lw=0.8)
    etoile(c, x0 + 6 * mm, y - 3.9 * mm, 3.0 * mm, fill=GOLD)
    label = "Défi · Challenge"
    text(c, x0 + 12 * mm, y - 5.2 * mm, label, "Baloo2-Bold", 10.5,
         HexColor("#8A5A16"))
    dtx = x0 + 12 * mm + tw(label, "Baloo2-Bold", 10.5) + 5 * mm
    text(c, dtx, y - 5.3 * mm, before, "Nunito-Bold", 13, INK)
    bx = dtx + tw(before, "Nunito-Bold", 13) + 2 * mm
    bw_d = 13 * mm if ans < 100000 else 19 * mm
    boite_reponse(c, bx, y - 6.5 * mm, bw_d, 7.4 * mm)
    if corrige:
        rep(c, bx + bw_d / 2, y - 4.1 * mm, fmt(ans),
            10.5 if ans < 100000 else 8.5)
    tx2 = bx + bw_d + 2 * mm
    if after:
        text(c, tx2, y - 5.3 * mm, after, "Nunito-Bold", 13, INK)
        tx2 += tw(after, "Nunito-Bold", 13) + 2 * mm
    text(c, tx2, y - 5.3 * mm, f"= {fmt(prod)}", "Nunito-Bold", 13, INK)
    tx3 = tx2 + tw(f"= {fmt(prod)}", "Nunito-Bold", 13) + 4 * mm
    expl = "Quel nombre ? · Which number?"
    text(c, tx3, y - 5.2 * mm, expl, "Nunito", 10, OAK_DARK)
    assert tx3 + tw(expl, "Nunito", 10) < x1, f"défi trop large S{sp['S']}"
    return y - 8.0 * mm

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
    y -= 4.2 * mm
    col4 = largeur / 4
    row1 = y - 6.0 * mm
    for i, (lbl, v) in enumerate(sp["hw"]):
        cxx = x0 + (i % 4) * col4
        yy = row1 - (i // 4) * 7.6 * mm
        text(c, cxx, yy, lbl, "Nunito-Bold", 10.5, INK)
        text(c, cxx + tw(lbl, "Nunito-Bold", 10.5) + 1.5 * mm, yy, "=",
             "Nunito-Bold", 10.5, INK)
        bxr = cxx + tw(lbl, "Nunito-Bold", 10.5) + 4.5 * mm
        bw_h = 9.5 * mm if v < 100000 else 14 * mm
        assert bxr + bw_h <= cxx + col4, f"hw déborde S{sp['S']} : {lbl}"
        boite_reponse(c, bxr, yy - 0.8 * mm, bw_h, 5.8 * mm)
        if corrige:
            rep(c, bxr + bw_h / 2, yy + 0.9 * mm, fmt(v),
                9.5 if v < 100000 else 7.5)
    grid_bottom = row1 - 2 * 7.6 * mm - 0.6 * mm
    lab_y = grid_bottom - 3.0 * mm
    text(c, x0, lab_y, "3 · Problèmes · Word problems",
         "Nunito-ExtraBold", 9.5, OAK)
    rows_top = lab_y - 4.4 * mm
    pitch = 4.35 * mm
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
        assert txx - cx <= colw - 12 * mm - tw(unite, "Nunito", 7.5) - \
            4.5 * mm, f"problème trop long : {fr}"
        bw = (7 if val < 100000 else 12) * mm
        boite_reponse(c, cx + colw - bw, yy - 0.3 * mm, bw, 4.3 * mm)
        if corrige:
            rep(c, cx + colw - bw / 2, yy + 1.5 * mm, fmt(val),
                8.5 if val < 100000 else 7.5)
        text(c, cx + colw - bw - tw(unite, "Nunito", 7.5) - 2 * mm, yy,
             unite, "Nunito", 7.5, MUTED, align="r")
    y = rows_top - 4 * pitch - 4.0 * mm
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
        path = os.path.join(OUT, f"6e_S{S:02d}_{suffix}.pdf")
        c = canvas.Canvas(path, pagesize=(W, H))
        c.setTitle(f"AICB · 6e · Séance {S} — {sp['titre'][0]}"
                   + (" — corrigé" if corrige else ""))
        c.setAuthor("Abacus International Center of Benin")
        page_gauche(c, sp, corrige)
        c.showPage()
        page_droite(c, sp, corrige)
        c.showPage()
        c.save()
        print("->", os.path.basename(path))

def main():
    for S in (6, 7, 8):
        generer_seance(SEANCES[S])

if __name__ == "__main__":
    main()
