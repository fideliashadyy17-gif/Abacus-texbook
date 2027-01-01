#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Manuels de l'enseignant COMBINÉS (un PDF par niveau, génération 2) :
titre + sommaire (35 séances paginées) + les 35 doubles pages
(vue pédagogique + miroir réponses rouges) + page crédits.
Assemblage ReportLab + pymupdf, signets par module et par séance.
Sortie : livraison/<NIVEAU>/<NIVEAU>_manuel_enseignant_complet.pdf
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import build_kg_m1m2 as g
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import pymupdf

EDITION = os.path.dirname(os.path.abspath(__file__))
LIVRAISON = os.path.join(EDITION, "..", "livraison")
TMP = "/tmp/manuels_complets"
W, H = 210 * mm, 297 * mm

NIVEAUX = [
    ("KG", 1, "Kindergarten", "maternelle (KG) — early numeracy 0-20"),
    ("CI", 2, "Grade 1", "cours préparatoire (CI) — place value to 100"),
    ("CP", 3, "Grade 2", "CP — addition et soustraction posées"),
    ("CE1", 4, "Grade 3", "CE1 — multiplication et division posées"),
    ("CE2", 5, "Grade 4", "CE2 — grands nombres et fractions"),
    ("CM1", 6, "Grade 5", "CM1 — grands nombres et ÷ posée"),
    ("CM2", 7, "Grade 6 / IB MYP 1", "CM2 — million à l'oral, ×2×2, ÷r"),
]

MODULE_SL = [(1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11), (12, 13, 14),
             (15, 16, 17), (18, 19, 20), (21, 22, 23), (24, 25, 26),
             (27, 28, 29), (30, 31, 32, 33, 34, 35)]


def page_titre(c, code, niv, en_ref):
    ACC = ACCENT[niv]
    ACC_P = ACCENT_PALE[niv]
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 4 * mm, W, 4 * mm, fill=OAK)
    rect(c, 0, H - 5.6 * mm, W, 1.6 * mm, fill=ACC)
    logo_a = os.path.join(LOGOS, "aicb_logo_high_resolution.png")
    logo_o = os.path.join(LOGOS, "oak_logo_green.png")
    from reportlab.lib.utils import ImageReader
    for x, w, path in ((16 * mm, 36 * mm, logo_a),
                       (W - 16 * mm - 52 * mm, 52 * mm, logo_o)):
        rrect(c, x, H - 32 * mm, w, 24 * mm, 2.5, fill=BLANC, stroke=LINE,
              lw=0.6)
        ir = ImageReader(path)
        iw, ih = ir.getSize()
        ech = min((w - 3.2 * mm) / iw, (24 * mm - 3.2 * mm) / ih)
        c.drawImage(ir, x + (w - iw * ech) / 2, H - 32 * mm + (24 * mm
                    - ih * ech) / 2, iw * ech, ih * ech, mask=None)
    text(c, W / 2, H - 40 * mm,
         "ABACUS INTERNATIONAL CENTER OF BENIN · OAK INTERNATIONAL SCHOOL",
         "Nunito-Bold", 8.2, OAK_DARK, align="c")
    text(c, W / 2, H - 62 * mm, "ABACUS", "Baloo2-ExtraBold", 48, INK,
         align="c")
    text(c, W / 2, H - 73 * mm, "Le boulier", "Nunito-ExtraBold", 22,
         OAK, align="c")
    bx, by, br = W / 2, H - 92 * mm, 13.5 * mm
    circle(c, bx, by, br, fill=ACC)
    circle(c, bx, by, br - 1.6 * mm, fill=None, stroke=BLANC, lw=1.2)
    text(c, bx, by - 4.8 * mm, code, "Baloo2-ExtraBold", 17, BLANC,
         align="c")
    text(c, bx, by - 9.6 * mm, en_ref.split(" / ")[0].upper(),
         "Nunito-Bold", 6.5, BLANC, align="c")
    text(c, W / 2, H - 116 * mm, "Manuel de l'enseignant",
         "Nunito-ExtraBold", 19, INK, align="c")
    text(c, W / 2, H - 123 * mm, "Teacher's Guide", "Nunito-Bold", 14,
         OAK_DARK, align="c")
    dessiner_soroban(c, W / 2 - 30 * mm, H - 156 * mm, 60 * mm, 30 * mm,
                     2, nombre=45, fleches=False)
    y0 = H - 168 * mm
    for i, (fr, en) in enumerate([
            ("35 séances — une double page chacune",
             "35 sessions — one spread each"),
            ("Le geste du boulier, le déroulé minuté, les erreurs "
             "fréquentes", "The abacus gesture, timed lesson plan, "
             "common errors"),
            ("Les pages de l'élève avec toutes les réponses en rouge",
             "Pupil pages with every answer in red"),
            ("Le texte de chaque dictée et les évaluations notées /8",
             "Every dictation script and scored /8 assessments")]):
        yy = y0 - i * 9.2 * mm
        puce(c, W / 2 - 60 * mm, yy + 1.2 * mm, 1.4 * mm, ACC)
        text(c, W / 2 - 55 * mm, yy, fr, "Nunito-Bold", 10.5, INK)
        text(c, W / 2 - 55 * mm, yy - 3.9 * mm, en, "Nunito", 8.6, MUTED)
    rrect(c, 16 * mm, 34 * mm, W - 32 * mm, 12 * mm, 3, fill=ACC_P)
    text(c, W / 2, 40.5 * mm,
         "Édition 2027-2028 · Edition 2027-2028 · Concepteur / Created "
         "by : M. Sadikou Moukoddim", "Nunito-Bold", 9.5, OAK_DARK,
         align="c")
    rect(c, 0, 0, W, 12 * mm, fill=OAK)
    rect(c, 0, 12 * mm, W, 1.6 * mm, fill=ACC)
    text(c, W / 2, 4.6 * mm,
         "Tous droits réservés / All rights reserved", "Nunito", 8,
         BLANC, align="c")
    c.showPage()


def page_sommaire(c, code, niv, ALL, pages_manuel):
    ACC = ACCENT[niv]
    ACC_P = ACCENT_PALE[niv]
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 28 * mm
    text(c, x0, y, "Sommaire", "Baloo2-ExtraBold", 17, INK)
    text(c, x0 + tw("Sommaire", "Baloo2-ExtraBold", 17) + 5 * mm, y,
         "Contents", "Nunito-Bold", 11, OAK_DARK)
    line(c, x0, y - 5.4 * mm, x1, y - 5.4 * mm, ACC, 1.0)
    y -= 11 * mm
    text(c, x0, y, "Manuel " + code + " — chaque séance : guide "
         "pédagogique (gauche) + pages élève corrigées (droite) · "
         "Each session: lesson plan (left) + corrected pupil pages "
         "(right).", "Nunito", 8.8, MUTED)
    y -= 6.5 * mm
    mods = {S: i + 1 for i, sl in enumerate(MODULE_SL) for S in sl}
    for S in range(1, 36):
        ry2 = y - 6.4 * mm
        y = ry2
        if mods[S] != mods.get(S - 1):
            circle(c, x0 + 5 * mm, ry2 + 2.6 * mm, 2.7 * mm, fill=ACC)
            text(c, x0 + 5 * mm, ry2 + 1.6 * mm, f"M{mods[S]}",
                 "Baloo2-ExtraBold", 8.5, BLANC, align="c")
        text(c, x0 + 10 * mm, ry2, f"S{S}", "Nunito-ExtraBold", 9, ACC)
        tfr, ten = ALL[S]["titre"]
        text(c, x0 + 19 * mm, ry2, tfr, "Nunito-Bold", 9.5, INK)
        x_en = x0 + 19 * mm + tw(tfr, "Nunito-Bold", 9.5) + 2 * mm
        text(c, x_en, ry2, "· " + ten, "Nunito", 8, MUTED)
        c.setDash(0.7, 1.9)
        line(c, x_en + tw("· " + ten, "Nunito", 8) + 2.5 * mm,
             ry2 + 0.8 * mm, x1 - 14 * mm, ry2 + 0.8 * mm, LINE, 0.5)
        c.setDash()
        text(c, x1, ry2, str(pages_manuel[S]), "Nunito-Bold", 9.5,
             OAK_DARK, align="r")
    line(c, x0, 15 * mm, x1, 15 * mm, LINE, 0.7)
    text(c, W / 2, 11.2 * mm,
         f"Abacus · Manuel de l'enseignant · {code} — AICB · Oak "
         "International School", "Nunito", 8, MUTED, align="c")
    assert y > 18 * mm, f"sommaire {code} trop bas ({y / mm:.1f} mm)"
    c.showPage()


def page_credits(c, code, niv, ref_fr, ref_en):
    ACC = ACCENT[niv]
    rect(c, 0, 0, W, H, fill=PAPER)
    rect(c, 0, H - 2.2 * mm, W, 2.2 * mm, fill=ACC)
    x0, x1 = 16 * mm, W - 16 * mm
    largeur = x1 - x0
    y = H - 30 * mm
    text(c, x0, y, "Crédits · Credits", "Baloo2-ExtraBold", 17, INK)
    line(c, x0, y - 5 * mm, x1, y - 5 * mm, ACC, 1.0)
    y -= 14 * mm
    h1 = 44 * mm
    rrect(c, x0, y - h1, largeur, h1, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    yb = y - 7 * mm
    text(c, x0 + 5 * mm, yb,
         "© 2027 Abacus International Center of Benin · Oak "
         "International School.", "Nunito-Bold", 10.5, INK)
    yb -= 6.4 * mm
    yb = para(c, x0 + 5 * mm, yb,
              "Tous droits réservés · All rights reserved. Aucune partie "
              "de ce guide ne peut être reproduite sans autorisation "
              "écrite · No part of this guide may be reproduced without "
              "written permission.", "Nunito", 9.5, INK_SOFT,
              largeur - 10 * mm, 1.32)
    yb -= 6 * mm
    text(c, x0 + 5 * mm, yb, "Concepteur · Created by : "
         "M. Sadikou Moukoddim", "Nunito-Bold", 10.5, INK)
    yb -= 6.4 * mm
    text(c, x0 + 5 * mm, yb, "Méthode · Method : UCMAS — boulier 1:4 "
         "(soroban) et calcul mental anzan.", "Nunito", 9.5, INK_SOFT)
    yb -= 6.4 * mm
    text(c, x0 + 5 * mm, yb, "Polices · Fonts : Nunito, Baloo 2 · "
         "Maquette · Layout : ReportLab.", "Nunito", 9.5, INK_SOFT)
    y -= h1 + 9 * mm
    text(c, x0, y, "Références · References", "Baloo2-Bold", 13, INK)
    h2 = 20 * mm
    rrect(c, x0, y - h2, largeur, h2, 2.5, fill=PAPER_2, stroke=LINE,
          lw=0.7)
    text(c, x0 + 5 * mm, y - 7 * mm,
         f"FR (provisoire) : {ref_fr} — adaptations pour la classe "
         "bilingue — en attente du programme béninois.",
         "Nunito", 9.2, INK_SOFT)
    text(c, x0 + 5 * mm, y - 12.4 * mm,
         f"EN : international primary — {ref_en}.",
         "Nunito", 9.2, INK_SOFT)
    text(c, x0 + 5 * mm, y - 17 * mm,
         "Les réponses de chaque séance sont en rouge dans les pages "
         "miroir.", "Nunito", 9.2, OAK_DARK)
    line(c, x0, 15 * mm, x1, 15 * mm, LINE, 0.7)
    text(c, W / 2, 11.2 * mm,
         f"Abacus · Manuel de l'enseignant · {code} — AICB · Oak "
         "International School", "Nunito", 8, MUTED, align="c")
    c.showPage()


def assembler(code, niv, out_path, titre_pdf):
    doc = pymupdf.open()
    doc.insert_pdf(pymupdf.open(os.path.join(TMP, f"{code}_titre.pdf")))
    doc.insert_pdf(pymupdf.open(os.path.join(TMP, f"{code}_sommaire.pdf")))
    pages_manuel = {}
    for S in range(1, 36):
        pages_manuel[S] = 2 + 2 * (S - 1) + 1
        p = os.path.join(LIVRAISON, code, f"{code}_S{S:02d}_manuel.pdf")
        doc.insert_pdf(pymupdf.open(p))
    doc.insert_pdf(pymupdf.open(os.path.join(TMP, f"{code}_credits.pdf")))
    n = len(doc)
    toc = [[1, "Titre · Title", 1], [1, "Sommaire · Contents", 2]]
    livre = importlib.import_module(f"build_{code.lower()}_livre")
    for (mid, mfr, _men, sl) in livre.MODULES:
        toc.append([1, f"{mid} · {mfr}", pages_manuel[sl[0]]])
        for S in sl:
            toc.append([2, f"S{S} · {ALL[S]['titre'][0]}",
                        pages_manuel[S]])
    toc.append([1, "Crédits · Credits", n])
    doc.set_toc(toc)
    doc.set_metadata({"title": titre_pdf,
                      "author": "Abacus International Center of Benin",
                      "creator": "AICB — ReportLab + PyMuPDF"})
    doc.save(out_path, garbage=4, deflate=True)
    doc.close()
    return n


ALLS = {}
for code, niv, en_ref, _ in NIVEAUX:
    if code == "KG":
        parts = [importlib.import_module(f"build_kg_{s}").SEANCES
                 for s in ("m1m2", "m3m4", "m5m6", "m7m8", "m9m11")]
    elif code == "CI":
        parts = [importlib.import_module("build_ci_m1m4").SEANCES,
                 importlib.import_module("build_ci_m5m7").SEANCES,
                 importlib.import_module("build_ci_m8m11").SEANCES]
    else:
        parts = [importlib.import_module(
            f"build_{code.lower()}_m1m4").SEANCES,
            importlib.import_module(
            f"build_{code.lower()}_m5m8").SEANCES,
            importlib.import_module(
            f"build_{code.lower()}_m9m11").SEANCES]
    ALL = {}
    for src in parts:
        ALL.update(src)
    assert sorted(ALL) == list(range(1, 36)), code
    ALLS[code] = ALL

    os.makedirs(TMP, exist_ok=True)
    ACC = ACCENT[niv]
    c = canvas.Canvas(os.path.join(TMP, f"{code}_titre.pdf"),
                      pagesize=(W, H))
    page_titre(c, code, niv, en_ref)
    c.save()
    pages_manuel = {S: 2 + 2 * (S - 1) + 1 for S in range(1, 36)}
    c = canvas.Canvas(os.path.join(TMP, f"{code}_sommaire.pdf"),
                      pagesize=(W, H))
    page_sommaire(c, code, niv, ALL, pages_manuel)
    c.save()
    c = canvas.Canvas(os.path.join(TMP, f"{code}_credits.pdf"),
                      pagesize=(W, H))
    page_credits(c, code, niv,
                 "maternelle (KG)" if code == "KG" else
                 f"cycle primaire ({code})",
                 en_ref)
    c.save()

    out = os.path.join(LIVRAISON, code,
                       f"{code}_manuel_enseignant_complet.pdf")
    n = assembler(code, niv, out,
                  f"AICB · {code} · Manuel de l'enseignant complet · "
                  f"Teacher's Guide — Édition 2027-2028")
    print(f"-> {code}: {n} pages, {len(ALL)} séances")
