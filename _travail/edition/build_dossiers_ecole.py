#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dossiers école — un PDF par niveau, prêt à envoyer aux directeurs :
page de garde du dossier + catalogue (méthode, niveaux, commande) +
livre de l'élève complet + manuel de l'enseignant complet + échantillon
de fiches devoirs (S01 et S12, élève + corrigé) quand le niveau en a.
Signets PDF de premier niveau. Sortie :
livraison/DOSSIERS_ECOLE/<NIVEAU>_dossier_ecole.pdf
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
import pymupdf

EDITION = os.path.dirname(os.path.abspath(__file__))
LIVRAISON = os.path.join(EDITION, "..", "livraison")
OUT = os.path.join(LIVRAISON, "DOSSIERS_ECOLE")
TMP = "/tmp/dossiers_ecole"
os.makedirs(OUT, exist_ok=True)
os.makedirs(TMP, exist_ok=True)
W, H = 210 * mm, 297 * mm

NIVEAUX = [
    ("KG", 1, "Maternelle 2", "Kindergarten"),
    ("CI", 2, "CI", "Grade 1"),
    ("CP", 3, "CP", "Grade 2"),
    ("CE1", 4, "CE1", "Grade 3"),
    ("CE2", 5, "CE2", "Grade 4"),
    ("CM1", 6, "CM1", "Grade 5"),
    ("CM2", 7, "CM2", "Grade 6 · IB MYP 1"),
    ("6e", 8, "6e", "Grade 7 · IB MYP 2"),
    ("5e", 9, "5e", "Grade 8 · IB MYP 3"),
    ("4e", 10, "4e", "Grade 9 · IB MYP 4"),
]
CATALOGUE = os.path.join(LIVRAISON, "COMMERCIAL",
                         "00_Catalogue_collection_AICB_2027-2028.pdf")


def page_garde(c, code, niv, fr, en, n_livre, n_manuel, has_dev,
               p_livre, p_manuel, p_dev):
    ACC = ACCENT[niv]
    ACC_P = ACCENT_PALE[niv]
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
    text(c, W / 2, H - 62 * mm, "Dossier école", "Baloo2-ExtraBold", 30,
         INK, align="c")
    text(c, W / 2, H - 70 * mm, "School pack", "Nunito-Bold", 13,
         OAK_DARK, align="c")
    bx, by, br = W / 2, H - 90 * mm, 13.5 * mm
    circle(c, bx, by, br, fill=ACC)
    circle(c, bx, by, br - 1.6 * mm, fill=None, stroke=BLANC, lw=1.2)
    text(c, bx, by - 4.8 * mm, code, "Baloo2-ExtraBold", 16, BLANC,
         align="c")
    text(c, bx, by - 9.4 * mm, en.split(" · ")[0].upper(), "Nunito-Bold",
         6.2, BLANC, align="c")
    text(c, W / 2, H - 116 * mm,
         f"Niveau {fr} · {en}", "Nunito-ExtraBold", 14, INK, align="c")
    dessiner_soroban(c, W / 2 - 28 * mm, H - 144 * mm, 56 * mm, 24 * mm,
                     2, nombre=45, fleches=False)
    y0 = H - 158 * mm
    text(c, W / 2, y0 + 4 * mm, "Contenu du dossier · Pack contents",
         "Baloo2-Bold", 11.5, INK, align="c")
    lignes = [
        ("Catalogue de la collection (méthode, niveaux, commande)",
         "Series catalogue — method, levels, ordering", 2),
        (f"Livre de l'élève complet — {n_livre} pages",
         "Complete pupil book", p_livre),
        (f"Manuel de l'enseignant complet — {n_manuel} pages",
         "Complete teacher's guide", p_manuel),
        ("Échantillon de fiches devoirs + corrigés (S01, S12)",
         "Homework sample sheets with answers", p_dev) if has_dev else
        ("Fiches devoirs incluses dans le livre (bloc À la maison)",
         "Homework pages are included in the pupil book", p_manuel),
    ]
    for i, (fr_l, en_l, pg) in enumerate(lignes):
        yy = y0 - i * 11.5 * mm
        puce(c, W / 2 - 72 * mm, yy + 1.1 * mm, 1.4 * mm, ACC)
        text(c, W / 2 - 67 * mm, yy, fr_l, "Nunito-Bold", 10.5, INK)
        text(c, W / 2 - 67 * mm, yy - 3.9 * mm, en_l, "Nunito", 8.6,
             MUTED)
        text(c, W / 2 + 72 * mm, yy, f"p. {pg}", "Nunito-Bold", 9.5,
             OAK_DARK, align="r")
    rrect(c, 16 * mm, 32 * mm, W - 32 * mm, 13 * mm, 3, fill=ACC_P)
    text(c, W / 2, 41 * mm,
         "Concepteur / Created by : M. Sadikou Moukoddim",
         "Nunito-Bold", 10, OAK_DARK, align="c")
    text(c, W / 2, 36 * mm,
         "Édition 2027-2028 · Edition 2027-2028 · Tous droits réservés / "
         "All rights reserved", "Nunito", 8.2, INK_SOFT, align="c")
    rect(c, 0, 0, W, 12 * mm, fill=OAK)
    rect(c, 0, 12 * mm, W, 1.6 * mm, fill=ACC)
    text(c, W / 2, 4.6 * mm,
         "Abacus International Center of Benin · Oak International "
         "School", "Nunito", 8, BLANC, align="c")
    c.showPage()


for code, niv, fr, en in NIVEAUX:
    livre_p = os.path.join(LIVRAISON, code, f"{code}_livre_complet.pdf")
    manuel_p = os.path.join(LIVRAISON, code,
                            f"{code}_manuel_enseignant_complet.pdf")
    d_l = pymupdf.open(livre_p)
    n_livre = len(d_l)
    d_l.close()
    d_m = pymupdf.open(manuel_p)
    n_manuel = len(d_m)
    d_m.close()
    has_dev = os.path.exists(os.path.join(LIVRAISON, code,
                                          f"{code}_S01_devoirs.pdf"))
    # pagination du dossier
    p_livre = 1 + 3 + 1                       # garde + 3 pages catalogue + 1
    p_manuel = p_livre + n_livre
    p_dev = p_manuel + n_manuel

    titre_p = os.path.join(TMP, f"{code}_garde.pdf")
    c = canvas.Canvas(titre_p, pagesize=(W, H))
    page_garde(c, code, niv, fr, en, n_livre, n_manuel, has_dev,
               p_livre, p_manuel, p_dev)
    c.save()

    doc = pymupdf.open()
    doc.insert_pdf(pymupdf.open(titre_p))
    doc.insert_pdf(pymupdf.open(CATALOGUE), from_page=1, to_page=3)
    doc.insert_pdf(pymupdf.open(livre_p))
    doc.insert_pdf(pymupdf.open(manuel_p))
    if has_dev:
        for S in (1, 12):
            for suffix in ("devoirs", "devoirs_corrige"):
                doc.insert_pdf(pymupdf.open(os.path.join(
                    LIVRAISON, code, f"{code}_S{S:02d}_{suffix}.pdf")))
    toc = [[1, "Dossier école · School pack", 1],
           [1, "Catalogue · Series catalogue", 2],
           [1, f"Livre de l'élève · Pupil book ({n_livre} p.)", p_livre],
           [1, f"Manuel de l'enseignant · Teacher's guide ({n_manuel} p.)",
            p_manuel]]
    if has_dev:
        toc.append([1, "Échantillon devoirs · Homework samples", p_dev])
    doc.set_toc(toc)
    doc.set_metadata({"title": f"AICB · {code} · Dossier école — livre "
                      f"+ guide + échantillons · School pack — Édition "
                      "2027-2028",
                      "author": "Abacus International Center of Benin",
                      "creator": "AICB — ReportLab + PyMuPDF"})
    out = os.path.join(OUT, f"{code}_dossier_ecole.pdf")
    doc.save(out, garbage=4, deflate=True)
    print(f"-> {code} : {len(doc)} pages")
    doc.close()
