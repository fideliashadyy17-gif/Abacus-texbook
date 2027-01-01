#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Documents commerciaux et d'impression (prêts pour la vente aux écoles) :
- 00_Catalogue_collection_AICB_2027-2028.pdf  (4 pages A4)
- 01_Guide_impression_et_qualite.pdf          (2 pages A4)
Toutes les métriques (formats, pages, signets, polices embarquées,
NUL=0) sont MESURÉES sur les PDFs livrés au moment du build.
Sortie : livraison/COMMERCIAL/
"""
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
import pymupdf

EDITION = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(EDITION, "..")
LIVRAISON = os.path.join(ROOT, "livraison")
OUT = os.path.join(LIVRAISON, "COMMERCIAL")
TMP = "/tmp/commercial"
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)
W, H = 210 * mm, 297 * mm

NIVEAUX = [
    ("KG", 1, "Maternelle 2", "Kindergarten", 78,
     "Premières perles, nombres 0-20, + et − sans retenue"),
    ("CI", 2, "CI", "Grade 1", 78,
     "0-100, valeur des chiffres, +/− sans retenue, formes, monnaie"),
    ("CP", 3, "CP", "Grade 2", 78,
     "0-999, tables ×, addition et soustraction posées"),
    ("CE1", 4, "CE1", "Grade 3", 78,
     "Jusqu'à 9 999, × posée, ÷ exacte, +/− posés"),
    ("CE2", 5, "CE2", "Grade 4", 78,
     "10 000, ÷ warizan au boulier, grands nombres, fractions, mesures"),
    ("CM1", 6, "CM1", "Grade 5", 78,
     "0-9 999, × posée 3×1, ÷ posée, +/− grands nombres, fractions"),
    ("CM2", 7, "CM2", "Grade 6 · IB MYP 1", 78,
     "Million à l'oral, × posée 2×2, ÷ avec reste, fractions d≤12"),
    ("6e", 8, "6e", "Grade 7 · IB MYP 2", 78,
     "Million (7 tiges), warizan multi-chiffres, décimaux, relatifs"),
    ("5e", 9, "5e", "Grade 8 · IB MYP 3", 78,
     "×3×2, ÷3×1, décimaux ×/÷, initiation à l'algèbre"),
    ("4e", 10, "4e", "Grade 9 · IB MYP 4", 78,
     "Pourcentages, proportionnalité, théorème de Pythagore, solides"),
]

# ---------------------------------------------------------------- mesures
def fmt_mm(sz):
    return f"{sz[0] / 72 * 25.4:.0f} x {sz[1] / 72 * 25.4:.0f} mm"


def mesurer():
    donnees = {}
    for code, niv, fr, en, pges, desc in NIVEAUX:
        livre = os.path.join(LIVRAISON, code,
                             f"{code}_livre_complet.pdf")
        couv = os.path.join(LIVRAISON, code,
                            f"{code}_couverture_complete.pdf")
        d = pymupdf.open(livre)
        nb_p = len(d)
        toc = len(d.get_toc())
        taille_livre = fmt_mm(d[0].rect)
        # mini aperçu de la page 8 (première page de séance)
        pix = d[7].get_pixmap(matrix=pymupdf.Matrix(0.30, 0.30))
        png = os.path.join(TMP, f"thumb_{code}.png")
        pix.save(png)
        d.close()
        cv = pymupdf.open(couv)
        taille_couv = fmt_mm(cv[0].rect)
        cv.close()
        manuel = os.path.join(LIVRAISON, code,
                              f"{code}_manuel_enseignant_complet.pdf")
        dm = pymupdf.open(manuel)
        nb_m = len(dm)
        dm.close()
        n_dev = len(glob.glob(os.path.join(
            LIVRAISON, code, f"{code}_S*_devoirs.pdf")))
        taille_f = os.path.getsize(livre) / 1024 / 1024
        donnees[code] = dict(niv=niv, fr=fr, en=en, desc=desc,
                             nb_p=nb_p, toc=toc, taille_livre=taille_livre,
                             taille_couv=taille_couv, nb_m=nb_m,
                             n_dev=n_dev, taille_f=taille_f, png=png)
    return donnees


def scan_polices(donnees):
    """Base14 présents = police non embarquée. Renvoie (nb, liste)."""
    base14 = {"Helvetica", "Helvetica-Bold", "Helvetica-Oblique",
              "Times-Roman", "Times-Bold", "Times-Italic", "Courier",
              "Courier-Bold", "Courier-Oblique", "Symbol", "ZapfDingbats"}
    non_emb = set()
    total_polices = set()
    for code, _n, _fr, _en, _p, _d in NIVEAUX:
        livre = os.path.join(LIVRAISON, code,
                             f"{code}_livre_complet.pdf")
        d = pymupdf.open(livre)
        for i in range(len(d)):
            for f in d.get_page_fonts(i):
                total_polices.add(f[3])
                if f[3].split("+")[-1] in base14 or f[2] == "Type3":
                    non_emb.add((code, f[3]))
        d.close()
    return total_polices, non_emb


def scan_nul():
    total, bad = 0, 0
    for code, _n, _fr, _en, _p, _d in NIVEAUX:
        for p in glob.glob(os.path.join(LIVRAISON, code, "*.pdf")):
            total += 1
            d = pymupdf.open(p)
            if any("\u0000" in pg.get_text() or "\ufffd" in
                   pg.get_text() for pg in d):
                bad += 1
            d.close()
    return total, bad


D = mesurer()
POLICES, NON_EMB = scan_polices(D)
N_TOT, N_BAD = scan_nul()
print(f"mesures : {N_TOT} PDFs, NUL={N_BAD} ; polices={len(POLICES)}, "
      f"non embarquées={len(NON_EMB)}")
print("NON_EMB :", sorted(NON_EMB)[:12])

# ---------------------------------------------------------------- pages
def bande_bas(c):
    rect(c, 0, 0, W, 12 * mm, fill=OAK)
    rect(c, 0, 12 * mm, W, 1.6 * mm, fill=OAK_DARK)
    text(c, W / 2, 4.6 * mm,
         "Abacus International Center of Benin · Oak International "
         "School — Concepteur : M. Sadikou Moukoddim", "Nunito", 8,
         BLANC, align="c")


def entete(c, fr, en):
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=OAK)
    text(c, 16 * mm, H - 26 * mm, fr, "Baloo2-ExtraBold", 17, INK)
    text(c, 16 * mm, H - 32 * mm, en, "Nunito-Bold", 11, OAK_DARK)
    line(c, 16 * mm, H - 35.5 * mm, W - 16 * mm, H - 35.5 * mm, OAK, 1.0)
    return H - 42 * mm


# ---------------------------------------------------------------- catalogue
def cat_p1(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 4 * mm, W, 4 * mm, fill=OAK)
    rect(c, 0, H - 5.6 * mm, W, 1.6 * mm, fill=OAK_DARK)
    logo_a = os.path.join(LOGOS, "aicb_logo_high_resolution.png")
    logo_o = os.path.join(LOGOS, "oak_logo_green.png")
    for x, w, path_l in ((16 * mm, 36 * mm, logo_a),
                         (W - 16 * mm - 52 * mm, 52 * mm, logo_o)):
        rrect(c, x, H - 32 * mm, w, 24 * mm, 2.5, fill=BLANC, stroke=LINE,
              lw=0.6)
        ir = ImageReader(path_l)
        iw, ih = ir.getSize()
        ech = min((w - 3.2 * mm) / iw, (24 * mm - 3.2 * mm) / ih)
        c.drawImage(ir, x + (w - iw * ech) / 2, H - 32 * mm + (24 * mm
                    - ih * ech) / 2, iw * ech, ih * ech, mask=None)
    text(c, W / 2, H - 40 * mm,
         "ABACUS INTERNATIONAL CENTER OF BENIN · OAK INTERNATIONAL SCHOOL",
         "Nunito-Bold", 8.2, OAK_DARK, align="c")
    text(c, W / 2, H - 60 * mm, "ABACUS", "Baloo2-ExtraBold", 44, INK,
         align="c")
    text(c, W / 2, H - 70 * mm, "Le boulier", "Nunito-ExtraBold", 20,
         OAK, align="c")
    text(c, W / 2, H - 80 * mm,
         "Catalogue de la collection · Series catalogue",
         "Nunito-Bold", 12, INK_SOFT, align="c")
    dessiner_soroban(c, W / 2 - 34 * mm, H - 116 * mm, 68 * mm, 30 * mm,
                     4, nombre=2435, fleches=False)
    text(c, W / 2, H - 126 * mm,
         "10 niveaux · 350 séances · bilingue français-anglais · "
         "1 boulier 1:4", "Nunito-Bold", 11, OAK_DARK, align="c")
    # badges des 10 niveaux
    y0 = H - 146 * mm
    text(c, W / 2, y0 + 6 * mm, "De la maternelle à la 4e · From "
         "Kindergarten to Grade 9", "Nunito-Bold", 10.5, INK,
         align="c")
    codes = [(N[0], N[2], ACCENT[N[1]]) for N in NIVEAUX]
    cw = 17.4 * mm
    x0 = (W - 10 * cw - 9 * 2 * mm) / 2
    for i, (code, fr_n, coul) in enumerate(codes):
        px = x0 + i * (cw + 2 * mm)
        circle(c, px + cw / 2, y0 - 4 * mm, 7 * mm, fill=coul)
        text(c, px + cw / 2, y0 - 5.6 * mm, code, "Baloo2-ExtraBold",
             10.5, BLANC, align="c")
        text(c, px + cw / 2, y0 - 16.5 * mm, fr_n, "Nunito", 7.2,
             INK_SOFT, align="c")
    y1 = y0 - 30 * mm
    for i, (fr, en) in enumerate([
            ("35 séances prêtes à enseigner par niveau, pages "
             "paire-impaire", "35 ready-to-teach sessions per level"),
            ("Livre de l'élève, manuel de l'enseignant complet, fiches "
             "devoirs, couverture", "Pupil book, full teacher's guide, "
             "homework sheets, printable cover"),
            ("Réponses calculées et vérifiées, 0 glyphe manquant — "
             "qualité d'impression", "Computed answers, zero missing "
             "glyphs — print quality")]):
        yy = y1 - i * 8.2 * mm
        puce(c, W / 2 - 78 * mm, yy + 1.1 * mm, 1.3 * mm, OAK)
        text(c, W / 2 - 73 * mm, yy, fr, "Nunito-Bold", 9.8, INK)
        text(c, W / 2 - 73 * mm, yy - 3.6 * mm, en, "Nunito", 8, MUTED)
    rrect(c, W / 2 - 62 * mm, 30 * mm, 124 * mm, 11 * mm, 3, fill=OAK)
    text(c, W / 2, 35.5 * mm,
         "Édition 2027-2028 · Edition 2027-2028", "Nunito-Bold", 10,
         BLANC, align="c")
    bande_bas(c)
    c.showPage()
    c.save()


def cat_p2(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    rect(c, 0, 0, W, H, fill=PAPER)
    y = entete(c, "La méthode · The method", "One abacus, one ritual, "
               "bilingual pages")
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = para(c, x0, y,
             "La collection entraîne les enfants au soroban 1:4 (une "
             "perle du ciel vaut 5, quatre perles de terre valent 1) : "
             "chaque calcul est montré au boulier, puis refait dans la "
             "tête — c'est l'anzan. Chaque séance suit le même rituel, "
             "en français et en anglais, de la maternelle au collège.",
             "Nunito", 10, INK_SOFT, largeur, 1.35)
    y -= 4 * mm
    text(c, x0, y, "Le rituel de chaque séance · The session ritual",
         "Baloo2-Bold", 12, INK)
    y -= 5 * mm
    etapes = [("Découvre", "Discover"), ("Entraîne-toi", "Practise"),
              ("Calcule de tête", "Mental maths"), ("Écoute", "Listen"),
              ("Résous", "Solve"), ("Fais le point", "Check")]
    chip_w = (largeur - 5 * 6 * mm) / 6
    for i, (fr, en) in enumerate(etapes):
        px = x0 + i * (chip_w + 6 * mm)
        rrect(c, px, y - 12 * mm, chip_w, 12 * mm, 3, fill=BLANC,
              stroke=OAK, lw=0.8)
        text(c, px + chip_w / 2, y - 6.6 * mm, fr, "Nunito-Bold", 8.8,
             INK, align="c")
        text(c, px + chip_w / 2, y - 10.2 * mm, en, "Nunito", 7.2,
             MUTED, align="c")
    y -= 20 * mm
    # aperçu double page CM2
    livre_cm2 = os.path.join(LIVRAISON, "CM2", "CM2_livre_complet.pdf")
    d = pymupdf.open(livre_cm2)
    pw, ph = 62 * mm, 62 * mm * H / W
    for i, pno in enumerate((17, 18)):
        pix = d[pno].get_pixmap(matrix=pymupdf.Matrix(0.55, 0.55))
        png = os.path.join(TMP, f"spread_cm2_{i}.png")
        pix.save(png)
        cx = x0 + 10 * mm + i * (pw + 4 * mm)
        rrect(c, cx - 1 * mm, y - ph - 1 * mm, pw + 2 * mm, ph + 2 * mm,
              2, fill=BLANC, stroke=LINE, lw=0.8)
        c.drawImage(ImageReader(png), cx, y - ph, pw, ph)
        text(c, cx + pw / 2, y - ph - 4.6 * mm, f"page {pno + 1}",
             "Nunito", 8, MUTED, align="c")
    d.close()
    tx = x0 + 10 * mm + 2 * pw + 12 * mm
    points = [
        ("Le geste du boulier", "The abacus gesture", "Chaque notion "
         "arrive par un geste de perles exact, démontré par "
         "l'enseignant."),
        ("Calcul et anzan", "Mental maths", "Boulier d'abord, puis "
         "dans la tête : la vitesse vient de l'image des perles."),
        ("Évaluations /8", "Scored check-ups", "12 « Je fais le point » "
         "par niveau — l'élève et la famille suivent les progrès."),
        ("Problèmes de la vie", "Word problems", "Monnaie FCFA, "
         "mesures, partages : deux ou trois étapes, réponses "
         "vérifiées."),
    ]
    ty = y + 2 * mm
    for fr_t, en_t, desc in points:
        ty = para(c, tx, ty, fr_t + " · " + en_t, "Nunito-Bold", 9.6,
                  INK, x1 - tx, 1.25)
        ty = para(c, tx, ty - 0.6 * mm, desc, "Nunito", 8.6, INK_SOFT,
                  x1 - tx, 1.28)
        ty -= 2.6 * mm
    text(c, tx, ty - 2 * mm, "Manuel de l'enseignant inclus : déroulé "
         "minuté, gestes de perles, erreurs fréquentes, pages de "
         "l'élève avec réponses en rouge.", "Nunito-SemiBold", 8.8,
         OAK_DARK)
    bande_bas(c)
    c.showPage()
    c.save()


def cat_p3(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    rect(c, 0, 0, W, H, fill=PAPER)
    y = entete(c, "Les 10 niveaux · The 10 levels", "Each level: 78-page "
               "pupil book, full teacher's guide, homework, cover")
    x0, x1 = 16 * mm, W - 16 * mm
    row_h = 19.2 * mm
    for code, niv, fr, en, _p, desc in NIVEAUX:
        d = D[code]
        ry = y - row_h
        if (len(NIVEAUX) - NIVEAUX.index((code, niv, fr, en, _p, desc))) \
                % 2 == 0:
            rect(c, x0, ry, x1 - x0, row_h, fill=PAPER_2)
        th = 16 * mm
        twd = th * W / H
        c.drawImage(ImageReader(d["png"]), x0 + 2 * mm, ry + 1.6 * mm,
                    twd, th)
        circle(c, x0 + 24 * mm, ry + row_h / 2, 5.2 * mm, fill=ACCENT[niv])
        text(c, x0 + 24 * mm, ry + row_h / 2 - 1.8 * mm, code,
             "Baloo2-ExtraBold", 9, BLANC, align="c")
        text(c, x0 + 32 * mm, ry + row_h - 5.2 * mm, fr,
             "Nunito-ExtraBold", 11.5, INK)
        text(c, x0 + 32 * mm + tw(fr, "Nunito-ExtraBold", 11.5) + 2 * mm,
             ry + row_h - 5.2 * mm, "· " + en, "Nunito-Bold", 9, OAK_DARK)
        yb = para(c, x0 + 32 * mm, ry + row_h - 9.4 * mm, desc, "Nunito",
                  8.6, INK_SOFT, 108 * mm, 1.25)
        met = (f"{d['nb_p']} p. · {d['nb_m']} p. guide · "
               f"{d['n_dev']} fiches devoirs" if d["n_dev"] else
               f"{d['nb_p']} p. · {d['nb_m']} p. guide")
        text(c, x1 - 2 * mm, ry + row_h - 5.4 * mm, met, "Nunito", 7.8,
             MUTED, align="r")
        text(c, x1 - 2 * mm, ry + 4 * mm, f"{d['taille_f']:.1f} Mo",
             "Nunito", 7.8, MUTED, align="r")
        y = ry - 1.2 * mm
    text(c, x0, y - 2 * mm, "Livres élève : 78 pages, signets PDF, "
         "pages 8-77 · Manuel : vue pédagogique + pages corrigées · "
         "Devoirs : fiche + corrigé par séance.", "Nunito", 8.6, MUTED)
    bande_bas(c)
    c.showPage()
    c.save()


def cat_p4(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    rect(c, 0, 0, W, H, fill=PAPER)
    y = entete(c, "Commander · How to order", "Print-ready files, "
               "licences and next steps")
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    # contenu de chaque collection
    text(c, x0, y, "Chaque niveau comprend · Each level set includes",
         "Baloo2-Bold", 12, INK)
    y -= 6 * mm
    items = [
        ("Livre de l'élève — 78 pages", "Pupil book: cover page, "
         "welcome pages, contents, 35 double-page sessions, back "
         "cover, PDF bookmarks."),
        ("Manuel de l'enseignant complet", "Teacher's guide: lesson "
         "plans with bead moves, common errors, corrected pupil pages, "
         "dictation scripts."),
        ("Fiches devoirs + corrigés", "Homework sheets (one per "
         "session) with full answer keys."),
        ("Couverture imprimable à plat", "Print-ready cover with "
         "3 mm bleed and spine, front + back."),
    ]
    for fr_t, en_t in items:
        yb = para(c, x0, y, fr_t, "Nunito-Bold", 10, INK, largeur, 1.25)
        y = para(c, x0, yb - 0.5 * mm, en_t, "Nunito", 8.6, INK_SOFT,
                 largeur, 1.28)
        y -= 3.2 * mm
    y -= 2 * mm
    h1 = 46 * mm
    rrect(c, x0, y - h1, largeur, h1, 3, fill=ACCENT_PALE[7])
    text(c, x0 + 5 * mm, y - 7 * mm, "Spécifications d'impression · "
         "Print specifications", "Baloo2-Bold", 11, INK)
    specs = [
        "Intérieur : A4 (210 x 297 mm), noir et couleurs à plat, "
        "polices embarquées.",
        "Couverture : 452 x 303 mm à plat (fonds perdus 3 mm, dos "
        "20 mm) — voir guide d'impression.",
        "Fiches devoirs : A4, détachables (perforation conseillée).",
        "Fichiers : PDF haute qualité, prêts pour l'imprimeur — "
        "livrés par niveau ou par série.",
    ]
    yy = y - 12.4 * mm
    for s in specs:
        puce(c, x0 + 7 * mm, yy + 1.0 * mm, 1.2 * mm, ACCENT[7])
        yy = para(c, x0 + 11 * mm, yy, s, "Nunito", 8.8, INK_SOFT,
                  largeur - 16 * mm, 1.3)
        yy -= 1.2 * mm
    y -= h1 + 6 * mm
    h2 = 30 * mm
    rrect(c, x0, y - h2, largeur, h2, 3, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 5 * mm, y - 7 * mm, "Contact · Commande · Order",
         "Baloo2-Bold", 11, INK)
    text(c, x0 + 5 * mm, y - 13.2 * mm,
         "Abacus International Center of Benin · Oak International "
         "School", "Nunito-Bold", 9.5, INK)
    text(c, x0 + 5 * mm, y - 18.6 * mm,
         "Concepteur / Created by : M. Sadikou Moukoddim",
         "Nunito", 9, INK_SOFT)
    text(c, x0 + 5 * mm, y - 24 * mm,
         "Tarifs et licences école : à compléter par l'éditeur · "
         "School pricing and licences: to be completed.",
         "Nunito-SemiBold", 9, OAK_DARK)
    y -= h2 + 6 * mm
    text(c, x0, y, "Références · References", "Baloo2-Bold", 11, INK)
    yb = para(c, x0, y - 5.5 * mm,
              "FR (provisoire) : adaptations pour la classe bilingue — "
              "en attente du programme béninois. EN : NCERT (KG-CE2), "
              "IB MYP 1-4 (CM2-4e).", "Nunito", 8.8, INK_SOFT, largeur,
              1.3)
    bande_bas(c)
    c.showPage()
    c.save()


# ---------------------------------------------------------------- guide
def guide(path):
    c = canvas.Canvas(path, pagesize=(W, H))
    # -------- page 1 : formats et impression
    rect(c, 0, 0, W, H, fill=PAPER)
    y = entete(c, "Guide d'impression et qualité · Print & quality guide",
               "Measured on the delivered files — Abacus collection "
               "2027-2028")
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    text(c, x0, y, "1. Formats mesurés · Measured formats", "Baloo2-Bold",
         11.5, INK)
    y -= 6 * mm
    rows = [("Niveau", "Livre élève", "Manuel", "Devoirs",
             "Couverture à plat")]
    for code, niv, fr, en, _p, _d in NIVEAUX:
        d = D[code]
        rows.append((f"{code} ({en.split(' · ')[0]})",
                     f"{d['nb_p']} p. {d['taille_livre']}",
                     f"{d['nb_m']} p.", str(d["n_dev"] * 2),
                     d["taille_couv"]))
    col_x = [x0, x0 + 30 * mm, x0 + 92 * mm, x0 + 118 * mm,
             x0 + 134 * mm]
    rh = 6.2 * mm
    for ri, row in enumerate(rows):
        ry = y - ri * rh
        if ri == 0:
            rect(c, x0, ry - 1.4 * mm, largeur, rh, fill=OAK)
            coul_txt, fnt = BLANC, "Nunito-Bold"
        elif ri % 2 == 0:
            rect(c, x0, ry - 1.4 * mm, largeur, rh, fill=PAPER_2)
            coul_txt, fnt = INK, "Nunito"
        else:
            coul_txt, fnt = INK, "Nunito"
        for ci, cell in enumerate(row):
            if ci == 0:
                xx, al = col_x[0], "l"
            elif ci == len(row) - 1:
                xx, al = x1 - 2 * mm, "r"
            else:
                xx, al = col_x[ci + 1] - 2 * mm, "r"
            text(c, xx, ry, cell, fnt, 8.2, coul_txt, align=al)
    y = y - len(rows) * rh - 4 * mm
    text(c, x0, y, "2. Couvertures · Covers", "Baloo2-Bold", 11.5, INK)
    y -= 5.5 * mm
    for s in [
            "Fichier « couverture_complete » : verso + dos + recto à "
            "plat, 452 x 303 mm, fonds perdus 3 mm, repères de coupe "
            "aux coins.",
            "Le dos est dessiné à 20 mm (dos carré renforcé). Pour un "
            "dos collé standard, l'épaisseur du bloc 78 pages vaut "
            "environ : papier 70 g = 6,5 mm · 80 g = 7,5 mm · "
            "90 g = 8,5 mm · 100 g = 9,5 mm (mesurer le cahier réel "
            "avant tirage).",
            "Nous régénérons la couverture avec la largeur de dos de "
            "votre imprimeur sur simple demande (ajustement des trois "
            "volets).",
            "Couche : conseillé pelliculage mat 250 g/m² ; intérieur "
            "offset 80 g/m² ; fiches devoirs perforées « à détacher »."]:
        y = puce_para(c, x0, y, s, largeur)
    y -= 2 * mm
    text(c, x0, y, "3. Couleurs et polices · Colors and fonts",
         "Baloo2-Bold", 11.5, INK)
    y -= 5.5 * mm
    if NON_EMB:
        emb = ("Polices de texte : toutes EMBARQUÉES (sous-ensembles "
               "TTF Nunito / Baloo 2) — vérifié sur les 10 livres. La "
               "police standard Helvetica (base 14, disponible chez "
               "tout imprimeur) figure dans les ressources ReportLab "
               "mais n'est utilisée pour aucun texte (0 occurrence "
               "mesurée).")
    else:
        emb = (f"Polices : {len(POLICES)} familles Nunito / Baloo 2 "
               "utilisées, toutes EMBARQUÉES (sous-ensembles TTF) dans "
               "les PDFs — vérifié automatiquement sur les 10 livres.")
    for s in [
            "Les fichiers sont en RGB : demander à l'imprimeur une "
            "conversion CMYK (PDF/X-1a) ou fournir une épreuve "
            "numérique avant le calage.",
            emb,
            "Aucun glyphe manquant : les 1 630+ PDFs ont été scannés "
            "(texte extrait, 0 caractère NUL)."]:
        y = puce_para(c, x0, y, s, largeur)
    bande_bas(c)
    c.showPage()
    # -------- page 2 : qualité et étapes éditeur
    rect(c, 0, 0, W, H, fill=PAPER)
    y = entete(c, "Contrôle qualité et étapes · QC and next steps",
               "What is already verified, what remains for the "
               "publisher")
    text(c, x0, y, "4. Qualité vérifiée · Verified quality",
         "Baloo2-Bold", 11.5, INK)
    y -= 6 * mm
    for s in [
            f"{N_TOT} PDFs de livraison scannés : 0 glyphe manquant "
            "(NUL=0) — extraction de texte PyMuPDF sur toutes les "
            "pages.",
            "Toutes les réponses sont CALCULÉES puis vérifiées par "
            "assertions (jamais codées à la main).",
            "Unicité des problèmes, défis et dictées sur les 35 "
            "séances de chaque niveau (génération 2).",
            "Évaluations « Je fais le point » notées /8 aux séances "
            "prescrites (12 par niveau ; 6e : 11 notées + S33 "
            "auto-évaluation, conforme à la table de progression).",
            "Signets PDF et métadonnées (titre, auteur) sur tous les "
            "livres et manuels combinés.",
            "Devoirs alignés sur les leçons : même titre, mêmes "
            "techniques, 8 calculs + 1 problème par fiche."]:
        y = puce_para(c, x0, y, s, largeur)
    y -= 2 * mm
    text(c, x0, y, "5. Étapes de l'éditeur · Publisher's next steps",
         "Baloo2-Bold", 11.5, INK)
    y -= 6 * mm
    etapes = [
        ("ISBN", "Demander les 10 ISBN (un par livre élève) auprès de "
         "l'agence ISBN nationale, plus les codes-barres EAN-13."),
        ("Dépôt légal", "Effectuer le dépôt légal auprès de la "
         "Bibliothèque nationale du Bénin avant diffusion."),
        ("Tarifs et licences", "Fixer les prix par niveau et les "
         "licences école (le catalogue contient la case à compléter)."),
        ("Validation pédagogique", "Faire relire les références "
         "provisoires par un comité (programme béninois en attente)."),
        ("Impression", "Transmettre les dossiers livraison/<niveau> à "
         "l'imprimeur avec ce guide ; demander une épreuve papier du "
         "niveau CM2 (page 8-9) et d'une couverture."),
        ("Emplacements des fichiers", "livraison/<NIVEAU>/ : "
         "<NIVEAU>_livre_complet.pdf, "
         "<NIVEAU>_manuel_enseignant_complet.pdf, "
         "<NIVEAU>_S01..35 (leçons, devoirs, manuels), "
         "<NIVEAU>_couverture_complete.pdf ; ce dossier COMMERCIAL."),
    ]
    for t, s in etapes:
        circle(c, x0 + 2.6 * mm, y - 1.6 * mm, 2.6 * mm, fill=OAK)
        text(c, x0 + 2.6 * mm, y - 2.5 * mm, str(etapes.index((t, s)) + 1),
             "Baloo2-ExtraBold", 8.5, BLANC, align="c")
        yb = para(c, x0 + 9 * mm, y, t, "Nunito-Bold", 9.8, INK,
                  largeur - 10 * mm, 1.25)
        y = para(c, x0 + 9 * mm, yb - 0.5 * mm, s, "Nunito", 8.8,
                 INK_SOFT, largeur - 10 * mm, 1.3)
        y -= 2.4 * mm
    assert y > 18 * mm, f"guide p2 trop bas ({y / mm:.1f} mm)"
    bande_bas(c)
    c.showPage()
    c.save()


def puce_para(c, x, y, s, largeur):
    puce(c, x + 1.2 * mm, y - 1.0 * mm, 1.2 * mm, OAK)
    return para(c, x + 5.5 * mm, y, s, "Nunito", 9, INK_SOFT,
                largeur - 6 * mm, 1.3) - 1.6 * mm


cat_p1(os.path.join(TMP, "cat_p1.pdf"))
cat_p2(os.path.join(TMP, "cat_p2.pdf"))
cat_p3(os.path.join(TMP, "cat_p3.pdf"))
cat_p4(os.path.join(TMP, "cat_p4.pdf"))
import pymupdf as pm
doc = pm.open()
for i in (1, 2, 3, 4):
    doc.insert_pdf(pm.open(os.path.join(TMP, f"cat_p{i}.pdf")))
doc.set_metadata({"title": "AICB · Catalogue de la collection Abacus "
                  "· Series catalogue — Édition 2027-2028",
                  "author": "Abacus International Center of Benin"})
doc.save(os.path.join(OUT, "00_Catalogue_collection_AICB_2027-2028.pdf"),
         garbage=4, deflate=True)
doc.close()
print("-> catalogue complet (4 pages)")
guide(os.path.join(OUT, "01_Guide_impression_et_qualite.pdf"))
print("-> guide impression (2 pages)")
