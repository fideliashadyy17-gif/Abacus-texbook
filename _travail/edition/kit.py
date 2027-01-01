#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Boîte à outils graphique — Collection AICB · Édition 2027-2028
Dessin vectoriel (ReportLab) : grille A4, typographie, soroban 1:4 exact,
personnages, scènes. Tout est contrôlé par code (aucune image bitmap non vérifiée).
"""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import ImageReader

ROOT = os.path.dirname(os.path.abspath(__file__))
POLICES = os.path.join(ROOT, "..", "polices")
LOGOS = os.path.join(ROOT, "..", "logos")

# ------------------------------------------------------------------ couleurs
PAPER      = HexColor("#FFFDF9")
PAPER_2    = HexColor("#F7F3EA")
INK        = HexColor("#212B33")
INK_SOFT   = HexColor("#4A5560")
MUTED      = HexColor("#7A8288")
OAK        = HexColor("#008968")
OAK_DARK   = HexColor("#00694F")
OAK_PALE   = HexColor("#E3F2ED")
LINE       = HexColor("#E4DED3")
RED        = HexColor("#C0392B")
GOLD       = HexColor("#E8A93A")
GOLD_PALE  = HexColor("#FBF0D8")
BLANC      = HexColor("#FFFFFF")

ACCENT = {
    1: HexColor("#F0783C"), 2: HexColor("#3C82DC"), 3: HexColor("#E6B428"),
    4: HexColor("#00A0A0"), 5: HexColor("#D24678"), 6: HexColor("#8250BE"),
    7: HexColor("#465AAA"), 8: HexColor("#00AA78"), 9: HexColor("#C8821E"),
    10: HexColor("#286EB4"),
}
ACCENT_PALE = {
    1: HexColor("#FDEBDD"), 2: HexColor("#E2ECFB"), 3: HexColor("#FBF3D6"),
    4: HexColor("#DDF3F3"), 5: HexColor("#FBE4EC"), 6: HexColor("#EFE6F7"),
    7: HexColor("#E6EAF6"), 8: HexColor("#DDF5EC"), 9: HexColor("#F8EDD8"),
    10: HexColor("#E0ECF7"),
}
NIVEAU = {
    1: ("Maternelle 2", "KG", "Kindergarten"),
    2: ("CI", "G1", "Grade 1"),
    3: ("CP", "G2", "Grade 2"),
    4: ("CE1", "G3", "Grade 3"),
    5: ("CE2", "G4", "Grade 4"),
    6: ("CM1", "G5", "Grade 5"),
    7: ("CM2", "G6", "Grade 6"),
    8: ("6e", "G7", "Grade 7"),
    9: ("5e", "G8", "Grade 8"),
    10: ("4e", "G9", "Grade 9"),
}

# ------------------------------------------------------------------ polices
FONT_FILES = {
    "Nunito": os.path.join(POLICES, "Nunito-Regular.ttf"),
    "Nunito-SemiBold": os.path.join(POLICES, "Nunito-SemiBold.ttf"),
    "Nunito-Bold": os.path.join(POLICES, "Nunito-Bold.ttf"),
    "Nunito-ExtraBold": os.path.join(POLICES, "Nunito-ExtraBold.ttf"),
    "Baloo2-SemiBold": os.path.join(POLICES, "Baloo2-SemiBold.ttf"),
    "Baloo2-Bold": os.path.join(POLICES, "Baloo2-Bold.ttf"),
    "Baloo2-ExtraBold": os.path.join(POLICES, "Baloo2-ExtraBold.ttf"),
}
for _name, _path in FONT_FILES.items():
    pdfmetrics.registerFont(TTFont(_name, _path))
F = FONT_FILES  # alias

def tw(s, font, size):
    return stringWidth(s, font, size)

def wrap(s, font, size, maxw):
    """Retourne la liste des lignes découpées au plus près."""
    mots = s.split()
    lignes, cour = [], ""
    for m in mots:
        essai = (cour + " " + m).strip()
        if tw(essai, font, size) <= maxw or not cour:
            cour = essai
        else:
            lignes.append(cour)
            cour = m
    if cour:
        lignes.append(cour)
    return lignes

def wrap_richsegments(segments, maxw):
    """segments = liste de (texte, font, size). Découpe mot à mot, conserve
    la police de chaque segment. Retourne une liste de lignes, chaque ligne
    étant une liste de (texte, font, size)."""
    lignes = [[]]
    for texte, font, size in segments:
        for mot in texte.split(" "):
            if mot == "":
                continue
            essai = list(lignes[-1])
            essai.append((mot, font, size))
            largeur = sum(tw(t, f, s) for t, f, s in essai) + \
                      sum(tw(" ", f, s) for _, f, s in essai[:-1])
            if largeur <= maxw or not lignes[-1]:
                lignes[-1] = essai
            else:
                lignes.append([(mot, font, size)])
    return lignes

# ------------------------------------------------------------------ formes
def rrect(c, x, y, w, h, r=2, fill=None, stroke=None, lw=0.5):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    c.roundRect(x, y, w, h, r, stroke=1 if stroke is not None else 0,
                fill=1 if fill is not None else 0)
    c.restoreState()

def rect(c, x, y, w, h, fill=None, stroke=None, lw=0.5):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    c.rect(x, y, w, h, stroke=1 if stroke is not None else 0,
           fill=1 if fill is not None else 0)
    c.restoreState()

def circle(c, cx, cy, r, fill=None, stroke=None, lw=0.5):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    c.circle(cx, cy, r, stroke=1 if stroke is not None else 0,
             fill=1 if fill is not None else 0)
    c.restoreState()

def line(c, x1, y1, x2, y2, color, lw=0.5, dash=None):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    if dash:
        c.setDash(dash)
    c.line(x1, y1, x2, y2)
    c.restoreState()

def polygon(c, pts, fill=None, stroke=None, lw=0.5):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    c.drawPath(p, stroke=1 if stroke is not None else 0,
               fill=1 if fill is not None else 0)
    c.restoreState()

def ellipse(c, x, y, w, h, fill=None, stroke=None, lw=0.5):
    c.saveState()
    if fill is not None:
        c.setFillColor(fill)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
    c.ellipse(x, y, x + w, y + h, stroke=1 if stroke is not None else 0,
              fill=1 if fill is not None else 0)
    c.restoreState()

def arc(c, x, y, w, h, a1, a2, color, lw=1.0):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    c.arc(x, y, x + w, y + h, a1, a2)
    c.restoreState()

def arrow(c, x1, y1, x2, y2, color, lw=1.0, head=3.0):
    import math
    line(c, x1, y1, x2, y2, color, lw)
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (2.6, -2.6):
        line(c, x2, y2, x2 + head * math.cos(ang + da),
             y2 + head * math.sin(ang + da), color, lw)

def image(c, path, x, y, w=None, h=None, preserve=True):
    ir = ImageReader(path)
    iw, ih = ir.getSize()
    if w is None and h is None:
        w, h = iw, ih
    elif w is None:
        w = h * iw / ih
    elif h is None:
        h = w * ih / iw
    c.drawImage(ir, x, y, w, h, mask=None)
    return w, h

# ------------------------------------------------------------------ texte
def text(c, x, y, s, font="Nunito", size=14, fill=INK, align="l", leading=None):
    c.saveState()
    c.setFont(font, size)
    c.setFillColor(fill)
    if align == "l":
        c.drawString(x, y, s)
    elif align == "r":
        c.drawRightString(x, y, s)
    elif align == "c":
        c.drawCentredString(x, y, s)
    c.restoreState()

def text_w(c, s, font="Nunito", size=14):
    return tw(s, font, size)

def para(c, x, y_top, s, font="Nunito", size=14, fill=INK, maxw=170,
         leading=1.32, align="l", tight=False):
    """Dessine un paragraphe à partir du haut (y_top). Retourne le bas."""
    c.saveState()
    c.setFont(font, size)
    c.setFillColor(fill)
    lh = size * leading
    y = y_top - size  # baseline de la première ligne
    for ln in wrap(s, font, size, maxw):
        if align == "l":
            c.drawString(x, y, ln)
        elif align == "c":
            c.drawCentredString(x, y, ln)
        elif align == "r":
            c.drawRightString(x, y, ln)
        y -= lh
    c.restoreState()
    if tight:
        return y + lh - size * 0.8
    return y + size * 0.25

def para_rich(c, x, y_top, segments, maxw=170, leading=1.32, align="l"):
    """segments = [(texte, font, size, couleur), ...]"""
    c.saveState()
    y = y_top
    for ligne in wrap_richsegments([(t, f, s) for t, f, s, _ in segments], maxw):
        # largeur totale
        larg = sum(tw(t, f, s) for t, f, s in ligne)
        larg += sum(tw(" ", f, s) for _, f, s in ligne[:-1])
        if align == "c":
            cx = x
            curseur = x - larg / 2
        elif align == "r":
            curseur = x - larg
        else:
            curseur = x
        # couleur par segment : on parcourt les segments et on débite
        pos_seg = 0
        for texte, font, size, couleur in segments:
            # retrouver les mots de ce segment dans la ligne
            mots = texte.split()
            for mot in mots:
                if pos_seg >= len(ligne):
                    break
                if ligne[pos_seg][0] != mot:
                    continue
                f, s = ligne[pos_seg][1], ligne[pos_seg][2]
                c.setFont(f, s)
                c.setFillColor(couleur)
                c.drawString(curseur, y - s, mot)
                curseur += tw(mot, f, s) + tw(" ", f, s)
                pos_seg += 1
        y -= max(s for _, _, s in ligne) * leading if ligne else size * leading
    c.restoreState()
    return y

def bilingue(c, x, y_top, en, fr, size_en=14, size_fr=14, maxw=170,
             en_font="Nunito", fr_font="Nunito", en_fill=INK, fr_fill=OAK_DARK,
             leading=1.3, gap=1.6, tight=False):
    """Anglais (foncé) puis français (vert) juste en dessous. Retourne le bas."""
    bas = para(c, x, y_top, en, en_font, size_en, en_fill, maxw, leading,
               tight=tight)
    bas = para(c, x, bas - size_fr * 0.25 + gap, fr, fr_font, size_fr, fr_fill,
               maxw, leading, tight=tight)
    return bas

def puce(c, x, y, r, fill):
    circle(c, x, y, r, fill=fill)

def etoile(c, cx, cy, r, fill=GOLD, stroke=None):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    polygon(c, pts, fill=fill, stroke=stroke, lw=0.4)

def coche(c, x, y, s, color=OAK):
    line(c, x, y + s * 0.5, x + s * 0.35, y + s * 0.15, color, s * 0.16)
    line(c, x + s * 0.35, y + s * 0.15, x + s, y + s * 0.85, color, s * 0.16)

def case(c, x, y, w, h, radius=1.2, stroke=LINE, fill=BLANC, lw=0.7):
    rrect(c, x, y, w, h, radius, fill=fill, stroke=stroke, lw=lw)

def fleche_droite(c, x, y, w, h, color, lw=1.2):
    line(c, x, y + h / 2, x + w, y + h / 2, color, lw)
    polygon(c, [(x + w, y + h / 2), (x + w - h * 0.5, y),
               (x + w - h * 0.5, y + h)], fill=color)

# ------------------------------------------------------------------ soroban
def nombre_vers_etat(n, tiges):
    """Entier -> liste (perle_haute_active: bool, perles_basses_actives: int)."""
    chiffres = [int(c) for c in str(n).zfill(tiges)]
    if len(chiffres) != tiges:
        raise ValueError(f"{n} ne tient pas sur {tiges} tiges")
    return [(d >= 5, d - 5 if d >= 5 else d) for d in chiffres]

def etat_vers_nombre(etat):
    v = 0
    for ph, pb in etat:
        v = v * 10 + (5 if ph else 0) + pb
    return v

def _geometrie_soroban(x, y, w, h, tiges):
    """Calcule une géométrie sans chevauchement pour tous les chiffres 0-9."""
    pad = max(2.0, h * 0.045)
    marge_lat = max(2.0, w * 0.075)
    axe_x0, axe_x1 = x + marge_lat, x + w - marge_lat
    cellule = (axe_x1 - axe_x0) / tiges
    poutre_y = y + h * 0.60
    espace_haut = (y + h - pad) - poutre_y
    espace_bas = poutre_y - (y + pad)
    gap = max(0.8, h * 0.006)
    # 4 perles + 4 intervalles (avec le groupe actif / inactif) sous la poutre
    bh = min((espace_bas - 4 * gap) / 4.0, espace_haut - gap, cellule * 0.95)
    bh = max(bh, 2.0)
    bw = min(cellule * 0.82, bh * 1.35)
    return dict(pad=pad, x0=axe_x0, x1=axe_x1, cellule=cellule,
                poutre=poutre_y, bh=bh, bw=bw, gap=gap)

def _verif_soroban(x, y, w, h, tiges, geo):
    """Vérifie que les 10 valeurs d'une tige tiennent sans chevauchement."""
    bh, bw, gap = geo["bh"], geo["bw"], geo["gap"]
    ph, pb = bh / 2, bw / 2
    poutre = geo["poutre"]
    haut_rest = y + h - geo["pad"] - ph
    haut_actif = poutre + ph + gap
    bas_rest = y + geo["pad"] + ph
    for val in range(10):
        ph_a = val >= 5
        nb = val - 5 if val >= 5 else val
        centres = []
        centres.append(haut_actif if ph_a else haut_rest)
        for k in range(4):
            actif = k < nb
            if actif:
                cy = poutre - ph - gap - k * (bh + gap)
            else:
                cy = bas_rest + (3 - k) * (bh + gap)
            centres.append(cy)
        for i in range(len(centres)):
            for j in range(i + 1, len(centres)):
                if abs(centres[i] - centres[j]) < (bh - 0.05):
                    raise AssertionError(
                        f"soroban : chevauchement valeur {val} "
                        f"({abs(centres[i]-centres[j]):.2f} < {bh:.2f})")
        # bornes
        for cy in centres:
            if cy - ph < y + geo["pad"] * 0.5 or cy + ph > y + h - geo["pad"] * 0.5:
                raise AssertionError(f"soroban : perle hors cadre (valeur {val})")

def dessiner_soroban(c, x, y, w, h, tiges, etat=None, nombre=None,
                     fleches=False, couleur_active=OAK, couleur_inactive=HexColor("#D8D2C6"),
                     couleur_cadre=HexColor("#3A322C"), couleur_poutre=HexColor("#4A4038"),
                     couleur_tige=HexColor("#9A9188"), etiquettes=None,
                     valeur_visible=True, font_valeur="Nunito-Bold", taille_valeur=11,
                     marge_valeur=0):
    """Dessine un soroban 1:4 exact. Retourne (geometry, valeur)."""
    if etat is None:
        etat = nombre_vers_etat(nombre, tiges)
    else:
        nombre = etat_vers_nombre(etat)
    geo = _geometrie_soroban(x, y, w, h, tiges)
    _verif_soroban(x, y, w, h, tiges, geo)
    bh, bw, gap = geo["bh"], geo["bw"], geo["gap"]
    ph, pb = bh / 2, bw / 2
    poutre = geo["poutre"]
    # cadre
    rrect(c, x, y, w, h, r=max(1.2, h * 0.02), fill=HexColor("#FBF7EF"),
          stroke=couleur_cadre, lw=max(0.6, h * 0.008))
    # poutre
    line(c, x + max(1.0, w * 0.02), poutre, x + w - max(1.0, w * 0.02),
         poutre, couleur_poutre, max(0.8, h * 0.012))
    # tiges
    for i in range(tiges):
        cx = geo["x0"] + (i + 0.5) * geo["cellule"]
        line(c, cx, y + max(1.0, h * 0.02), cx, y + h - max(1.0, h * 0.02),
             couleur_tige, max(0.4, h * 0.004))
    # perles
    for i in range(tiges):
        cx = geo["x0"] + (i + 0.5) * geo["cellule"]
        ph_a, nb = etat[i]
        haut_rest = y + h - geo["pad"] - ph
        haut_actif = poutre + ph + gap
        bas_rest = y + geo["pad"] + ph
        def losange(cy, actif):
            pts = [(cx, cy - ph), (cx + pb, cy), (cx, cy + ph), (cx - pb, cy)]
            polygon(c, pts, fill=couleur_active if actif else couleur_inactive,
                    stroke=HexColor("#6E655C") if actif else HexColor("#B4ADA2"),
                    lw=max(0.3, h * 0.003))
            # reflet
            polygon(c, [(cx - pb * 0.45, cy - ph * 0.55),
                       (cx - pb * 0.12, cy - ph * 0.72),
                       (cx + pb * 0.08, cy - ph * 0.42),
                       (cx - pb * 0.3, cy - ph * 0.25)],
                   fill=Color(1, 1, 1, 0.28))
        cy = haut_actif if ph_a else haut_rest
        losange(cy, ph_a)
        if fleches and ph_a:
            arrow(c, cx - pb * 1.5, haut_rest - ph * 0.2, cx - pb * 1.5,
                  haut_actif + ph * 0.6, couleur_active, max(0.5, h * 0.006),
                  head=max(1.2, h * 0.02))
        centres_bas = []
        for k in range(4):
            actif = k < nb
            if actif:
                cy = poutre - ph - gap - k * (bh + gap)
            else:
                cy = bas_rest + (3 - k) * (bh + gap)
            losange(cy, actif)
            centres_bas.append((cy, actif, k))
        if fleches and nb > 0:
            # flèche de la perle basse la plus haute vers la poutre
            cy0 = poutre - ph - gap
            arrow(c, cx + pb * 1.5, bas_rest + ph * 0.2, cx + pb * 1.5,
                  cy0 + ph * 0.6, couleur_active, max(0.5, h * 0.006),
                  head=max(1.2, h * 0.02))
    if etiquettes:
        c.saveState()
        c.setFont("Nunito-Bold", max(6, h * 0.09))
        c.setFillColor(INK_SOFT)
        for i, lab in enumerate(etiquettes):
            cx = geo["x0"] + (i + 0.5) * geo["cellule"]
            c.drawCentredString(cx, y - max(4, h * 0.09) - 1.5, lab)
        c.restoreState()
    return geo, nombre

def soroban_vide(c, x, y, w, h, tiges, couleur=LINE):
    """Soroban vide (cadre + poutre + tiges) pour exercice de tracé."""
    geo = _geometrie_soroban(x, y, w, h, tiges)
    rrect(c, x, y, w, h, r=max(1.2, h * 0.02), fill=BLANC,
          stroke=HexColor("#C9C2B6"), lw=0.7)
    line(c, x + max(1.0, w * 0.02), geo["poutre"], x + w - max(1.0, w * 0.02),
         geo["poutre"], HexColor("#C9C2B6"), 0.9)
    for i in range(tiges):
        cx = geo["x0"] + (i + 0.5) * geo["cellule"]
        line(c, cx, y + max(1.0, h * 0.02), cx, y + h - max(1.0, h * 0.02),
             HexColor("#D8D2C6"), 0.6)
    return geo

# ------------------------------------------------------------------ personnages
def enfant(c, cx, pied_y, h, peau=HexColor("#8D5A3B"), chemise=HexColor("#3C82DC"),
           pantalon=HexColor("#2B3A4A"), cheveux=HexColor("#2A1D16"),
           fille=False, pose="debout"):
    """Personnage plat aux proportions correctes. cx = centre, pied_y = sol,
    h = taille totale (tête comprise)."""
    u = h / 100.0
    # jambes (pantalon) + chaussures
    ecart = 8 * u
    line(c, cx - ecart, pied_y + 2 * u, cx - ecart, pied_y + 46 * u,
         pantalon, 7 * u)
    line(c, cx + ecart, pied_y + 2 * u, cx + ecart, pied_y + 46 * u,
         pantalon, 7 * u)
    ellipse(c, cx - ecart - 7 * u, pied_y - 1.5 * u, 14 * u, 5.5 * u, fill=INK)
    ellipse(c, cx + ecart - 7 * u, pied_y - 1.5 * u, 14 * u, 5.5 * u, fill=INK)
    # torse (42 → 72)
    rrect(c, cx - 15 * u, pied_y + 42 * u, 30 * u, 30 * u, 9 * u, fill=chemise)
    # bras + mains
    if pose == "pointe":
        line(c, cx + 13 * u, pied_y + 66 * u, cx + 28 * u, pied_y + 80 * u,
             chemise, 6 * u)
        circle(c, cx + 30 * u, pied_y + 82 * u, 4 * u, fill=peau)
        line(c, cx - 13 * u, pied_y + 66 * u, cx - 25 * u, pied_y + 50 * u,
             chemise, 6 * u)
        circle(c, cx - 27 * u, pied_y + 48 * u, 4 * u, fill=peau)
    else:
        line(c, cx - 13 * u, pied_y + 66 * u, cx - 23 * u, pied_y + 48 * u,
             chemise, 6 * u)
        circle(c, cx - 25 * u, pied_y + 46 * u, 4 * u, fill=peau)
        line(c, cx + 13 * u, pied_y + 66 * u, cx + 23 * u, pied_y + 48 * u,
             chemise, 6 * u)
        circle(c, cx + 25 * u, pied_y + 46 * u, 4 * u, fill=peau)
    # tête : boule de cheveux légèrement plus haute, visage par-dessus
    hr = 13 * u
    hy = pied_y + 82 * u
    circle(c, cx, hy + 1.5 * u, hr, fill=cheveux)
    if fille:
        circle(c, cx - hr * 0.95, hy + 4 * u, 5.5 * u, fill=cheveux)
        circle(c, cx + hr * 0.95, hy + 4 * u, 5.5 * u, fill=cheveux)
    circle(c, cx, hy - 1.5 * u, hr * 0.97, fill=peau)
    # visage
    circle(c, cx - 4.5 * u, hy + 1 * u, 1.7 * u, fill=INK)
    circle(c, cx + 4.5 * u, hy + 1 * u, 1.7 * u, fill=INK)
    arc(c, cx - 4.5 * u, hy - 8 * u, 9 * u, 7 * u, 20, 160,
        HexColor("#7A4A32"), 1.6 * u)
    return hy + hr + 1.5 * u

def arbre(c, x, pied_y, h, feuillage=HexColor("#4E8F5A"), tronc=HexColor("#7A5230")):
    line(c, x, pied_y + h * 0.45, x, pied_y, tronc, max(1.5, h * 0.07))
    for dx, dy, r in [(-0.22, 0.62, 0.26), (0.2, 0.66, 0.28), (0.0, 0.82, 0.30),
                      (-0.05, 0.52, 0.24)]:
        circle(c, x + h * dx, pied_y + h * dy, h * r, fill=feuillage)

def soleil(c, cx, cy, r, couleur=HexColor("#F2C14E")):
    circle(c, cx, cy, r, fill=couleur)
    import math
    for i in range(12):
        a = i * math.pi / 6
        line(c, cx + r * 1.15 * math.cos(a), cy + r * 1.15 * math.sin(a),
             cx + r * 1.55 * math.cos(a), cy + r * 1.55 * math.sin(a),
             couleur, max(0.6, r * 0.10))

def nuage(c, cx, cy, w, couleur=HexColor("#FFFFFF")):
    r = w * 0.22
    circle(c, cx - w * 0.22, cy, r, fill=couleur)
    circle(c, cx, cy + r * 0.35, r * 1.25, fill=couleur)
    circle(c, cx + w * 0.24, cy, r * 0.95, fill=couleur)
    ellipse(c, cx - w * 0.38, cy - r * 0.9, w * 0.78, r * 1.8, fill=couleur)

def oiseau(c, x, y, s, couleur=HexColor("#5A6B78")):
    arc(c, x - s, y - s * 0.6, s, s * 0.8, 200, 340, couleur, max(0.5, s * 0.14))
    arc(c, x, y - s * 0.6, s, s * 0.8, 200, 340, couleur, max(0.5, s * 0.14))

def marche(c, x, pied_y, w, h, couleur=None, auvent_couleurs=None):
    """Étal de marché au toit rayé."""
    if auvent_couleurs is None:
        auvent_couleurs = couleur
    rrect(c, x, pied_y, w, h, 1.5, fill=HexColor("#F0E2C8"),
          stroke=HexColor("#B08A5A"), lw=0.6)
    n = len(auvent_couleurs)
    aw = w / n
    for i, col in enumerate(auvent_couleurs):
        polygon(c, [(x + i * aw, pied_y + h), (x + (i + 1) * aw, pied_y + h),
                    (x + (i + 0.5) * aw + aw * 0.5, pied_y + h + w * 0.22),
                    (x + (i + 0.5) * aw - aw * 0.5, pied_y + h + w * 0.22)],
               fill=col)
    line(c, x, pied_y + h + w * 0.22, x + w, pied_y + h + w * 0.22,
         HexColor("#8A6A42"), 0.8)

def batiment(c, x, pied_y, w, h, couleur=HexColor("#F3E3C2"), toit=HexColor("#C0563B")):
    rrect(c, x, pied_y, w, h, 1.2, fill=couleur, stroke=HexColor("#B08A5A"), lw=0.6)
    polygon(c, [(x - w * 0.05, pied_y + h), (x + w * 1.05, pied_y + h),
                (x + w * 0.5, pied_y + h + w * 0.28)], fill=toit)
    # portes et fenêtres
    nw = max(1, int(w // (w * 0.22)))
    for i in range(nw):
        wx = x + w * 0.10 + i * (w * 0.80 / max(1, nw - 1) if nw > 1 else 0)
        rrect(c, wx - w * 0.05, pied_y + h * 0.55, w * 0.10, h * 0.22, 0.8,
              fill=HexColor("#FFF6E0"), stroke=HexColor("#B08A5A"), lw=0.4)

# ------------------------------------------------------------------ en-têtes
def bandeau_niveau(c, x, y, w, niveau, accent=None, nb_modules=None):
    """Pastille de niveau + filet accent, pour pages intérieures."""
    accent = accent or ACCENT[niveau]
    fr, marque, en = NIVEAU[niveau]
    r = 6.2
    circle(c, x + r, y + r, r, fill=accent)
    text(c, x + r, y + r - 4.6, marque, "Baloo2-Bold", 9.5, BLANC, align="c")
    text(c, x + 2 * r + 2, y + r + 1.2, f"{fr} · {en}", "Nunito-Bold", 11.5, INK)
    if nb_modules:
        text(c, x + 2 * r + 2, y + r - 4.6, nb_modules, "Nunito", 9.5, MUTED)
    line(c, x, y - 2.2, x + w, y - 2.2, accent, 1.2)

def pied_page(c, x, y, w, page_gauche, page_droite, niveau, accent, type_livre):
    fr, marque, en = NIVEAU[niveau]
    line(c, x, y + 4.5, x + w, y + 4.5, LINE, 0.7)
    text(c, x, y, f"AICB · Oak International School · Édition 2027-2028",
         "Nunito", 9, MUTED)
    text(c, x + w, y, f"{fr} · {type_livre}", "Nunito-Bold", 9, accent, align="r")
    if page_gauche:
        text(c, x, y - 11, str(page_gauche), "Nunito-Bold", 10, INK)
    if page_droite:
        text(c, x + w, y - 11, str(page_droite), "Nunito-Bold", 10, INK, align="r")

# ------------------------------------------------------------------ blocs de page
def bande_bloc(c, x, y_top, w, num, titre_fr, titre_en, couleur, h=11):
    """Barre de titre d'un bloc pédagogique. y_top = haut du bloc.
    Retourne le y du haut de la zone intérieure."""
    bh = h * mm
    rrect(c, x, y_top - bh, w, bh, 2.2, fill=couleur)
    r = bh * 0.36
    circle(c, x + bh / 2, y_top - bh / 2, r, fill=BLANC)
    text(c, x + bh / 2, y_top - bh / 2 - r * 0.38, num, "Baloo2-Bold", r * 1.35,
         couleur, align="c")
    text(c, x + bh + 3 * mm, y_top - bh * 0.40, titre_fr, "Baloo2-Bold", 13, BLANC)
    text(c, x + bh + 3 * mm, y_top - bh * 0.40 - 5.2 * mm, titre_en,
         "Nunito-Bold", 9, Color(1, 1, 1, 0.85))
    return y_top - bh - 2.5 * mm

def bloc_fin(c, x, y_int_bottom, h=4.5):
    """Termine visuellement un bloc (petit filet)."""
    return y_int_bottom - h * mm

def consigne(c, x, y_top, en, fr, maxw, taille=11.5):
    """Consigne bilingue : EN encre, FR vert Oak en dessous. Retourne le bas."""
    return bilingue(c, x, y_top, en, fr, size_en=taille, size_fr=taille,
                    maxw=maxw, en_font="Nunito-Bold", fr_font="Nunito-Bold",
                    en_fill=INK, fr_fill=OAK_DARK, leading=1.22, gap=1.0,
                    tight=True)

def num_item(c, x, y, lettre, couleur, r=3.2):
    """Disque de numérotation d'item (lettre ou chiffre)."""
    circle(c, x + r, y + r * 0.4, r, fill=couleur)
    text(c, x + r, y + r * 0.4 - r * 0.36, lettre, "Nunito-Bold", r * 1.15,
         BLANC, align="c")
    return x + 2 * r

def boite_reponse(c, x, y, w=13 * mm, h=9 * mm, couleur=LINE, fill=BLANC):
    """Case réponse vide."""
    rrect(c, x, y, w, h, 1.6, fill=fill, stroke=couleur, lw=0.7)

def boite_reponse_centree(c, cx, y, w=13 * mm, h=9 * mm, **kw):
    boite_reponse(c, cx - w / 2, y, w, h, **kw)

def case_cocher(c, x, y, s=4.2 * mm):
    rrect(c, x, y, s, s, 1.0, fill=BLANC, stroke=INK_SOFT, lw=0.8)

def ligne_points(c, x, y, w, couleur=MUTED, lw=0.6, dash=(1.1, 1.6)):
    line(c, x, y, x + w, y, couleur, lw, dash=dash)

def panier(c, x, y, w, h, couleur=HexColor("#B97745")):
    """Petit panier de fruits avec 4 fruits."""
    rrect(c, x, y, w, h * 0.72, 1.5, fill=HexColor("#E8C99A"), stroke=couleur, lw=0.6)
    arc(c, x, y + h * 0.45, w, h * 0.75, 0, 180, couleur, 0.8)
    for i, dx in enumerate((0.2, 0.4, 0.6, 0.8)):
        circle(c, x + w * dx, y + h * 0.82, w * 0.09,
               fill=[HexColor("#E2725B"), HexColor("#F2B134"),
                     HexColor("#E2725B"), HexColor("#F2B134")][i])

def etiquette(c, x, y, w, h, texte, fill, couleur_texte=BLANC, taille=9.5,
              font="Nunito-Bold"):
    rrect(c, x, y, w, h, h / 2, fill=fill)
    text(c, x + w / 2, y + h / 2 - taille * 0.36, texte, font, taille,
         couleur_texte, align="c")

def bulle_astuce(c, x, y_top, w, texte_fr, texte_en, couleur=GOLD, taille=10.5):
    """Bulle astuce avec étoile. Retourne le bas."""
    segments = wrap(texte_fr, "Nunito-Bold", taille, w - 14 * mm)
    n_fr = len(segments)
    n_en = len(wrap(texte_en, "Nunito", taille, w - 14 * mm))
    h = 6 * mm + (n_fr + n_en) * taille * 0.42 * mm
    rrect(c, x, y_top - h, w, h, 2.2, fill=GOLD_PALE, stroke=couleur, lw=0.7)
    etoile(c, x + 5.5 * mm, y_top - 5.5 * mm, 3.2 * mm, fill=couleur)
    yy = y_top - 6 * mm
    yy = para(c, x + 12 * mm, yy, texte_fr, "Nunito-Bold", taille, INK,
              w - 16 * mm, 1.22)
    yy = para(c, x + 12 * mm, yy - 0.5 * mm, texte_en, "Nunito", taille - 0.5,
              INK_SOFT, w - 16 * mm, 1.22)
    return y_top - h

# ------------------------------------------------------------------ technique
def ligne_technique(c, x, y_top, w, txt_fr, txt_en, couleur=ACCENT[5],
                    chip="COMMENT ? · HOW ?", taille=9.5):
    """Pastille + procédé exact de manipulation des perles (FR gras, EN dessous).
    Retourne le bas (y). AssertionError si le texte déborde d'une ligne."""
    cw = tw(chip, "Nunito-Bold", 7.5) + 5 * mm
    rrect(c, x, y_top - 5.4 * mm, cw, 4.8 * mm, 2.4 * mm, fill=couleur)
    text(c, x + cw / 2, y_top - 3.9 * mm, chip, "Nunito-Bold", 7.5, BLANC,
         align="c")
    tx = x + cw + 3 * mm
    avail = w - (tx - x)
    assert tw(txt_fr, "Nunito-Bold", taille) <= avail, \
        f"ligne_technique FR déborde : {txt_fr}"
    assert tw(txt_en, "Nunito", taille - 1.5) <= avail, \
        f"ligne_technique EN déborde : {txt_en}"
    text(c, tx, y_top - 3.6 * mm, txt_fr, "Nunito-Bold", taille, INK)
    text(c, tx, y_top - 7.0 * mm, txt_en, "Nunito", taille - 1.5, OAK_DARK)
    return y_top - 8.8 * mm

def chip_formule(c, cx, cy, txt, fill, taille=7, txt_color=BLANC):
    """Pastille de formule de perles (« +5 −1 »), centrée en (cx, cy)."""
    w_ = tw(txt, "Nunito-ExtraBold", taille) + 3 * mm
    h_ = taille * 0.42 * mm + 2.6 * mm
    rrect(c, cx - w_ / 2, cy - h_ / 2, w_, h_, h_ / 2, fill=fill)
    text(c, cx, cy - taille * 0.132 * mm, txt, "Nunito-ExtraBold", taille,
         txt_color, align="c")
    return w_

def carte_page(c, w, h, page_gauche=True, numero=None, niveau=5, titre_sceance="",
               tag_module="", marge_g=14 * mm, marge_d=14 * mm, marge_h=14 * mm,
               marge_b=14 * mm, footer=None):
    """Fond de page + en-tête + pied. Retourne la zone de contenu (x0, y_top,
    x1, y_bottom) et dessine l'en-tête."""
    acc = ACCENT[niveau]
    rect(c, 0, 0, w, h, fill=PAPER)
    # bande supérieure fine
    rect(c, 0, h - 2.2 * mm, w, 2.2 * mm, fill=acc)
    # en-tête : disque séance + titre + tag module
    cy = h - marge_h - 2 * mm
    if titre_sceance:
        r = 5.6 * mm
        circle(c, marge_g + r, cy + r * 0.4, r, fill=acc)
        # numéro de séance inscrit par l'appelant si besoin
    # pied de page
    yb = marge_b - 6 * mm
    line(c, marge_g, yb + 6 * mm, w - marge_d, yb + 6 * mm, LINE, 0.7)
    tx0 = marge_g + (18 * mm if page_gauche else 0)
    tx1 = w - marge_d - (0 if page_gauche else 18 * mm)
    text(c, (tx0 + tx1) / 2, yb,
         footer or "Abacus · Livre de l'élève · CE2 — AICB · Oak International School",
         "Nunito", 8.2, MUTED, align="c")
    if numero is not None:
        px = marge_g if page_gauche else w - marge_d - 8 * mm
        circle(c, px + 4 * mm, yb + 1.6 * mm, 4 * mm, fill=acc)
        text(c, px + 4 * mm, yb + 1.6 * mm - 1.45 * mm, str(numero),
             "Nunito-Bold", 9.5, BLANC, align="c")
    return (marge_g, h - marge_h, w - marge_d, marge_b + 8 * mm)

# ------------------------------------------------------------------ utilitaires
def sauve_png(pdf_path, png_path, dpi=150, page=0):
    import pymupdf
    d = pymupdf.open(pdf_path)
    p = d[page]
    pix = p.get_pixmap(dpi=dpi)
    pix.save(png_path)
    d.close()
    return png_path

def pages_png(pdf_path, prefix, dpi=150):
    import pymupdf
    d = pymupdf.open(pdf_path)
    out = []
    for i in range(d.page_count):
        pix = d[i].get_pixmap(dpi=dpi)
        p = f"{prefix}_p{i+1}.png"
        pix.save(p)
        out.append(p)
    d.close()
    return out
