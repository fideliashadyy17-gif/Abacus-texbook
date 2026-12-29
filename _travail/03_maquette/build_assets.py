#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Maquette AICB 2027-2028 — construction par code de tous les assets visuels.
Soroban exact (1 perle sup. + 4 perles inf. par tige, perles déplacées visibles,
flèches), personnages, 10 couvertures, doubles pages CE2 (élève + manuel).
"""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(ROOT)
LOGO_AICB = os.path.join(ROOT, "..", "logos", "aicb_logo_high_resolution.png")
LOGO_OAK  = os.path.join(ROOT, "..", "logos", "oak_logo_green.png")

SCALE = 8  # px par mm
def mm(v): return int(v * SCALE)

# ---------- Couleurs ----------
OAK      = (0, 137, 104)
OAK_DARK = (0, 120, 92)
INK      = (26, 26, 26)
PAPER    = (253, 253, 251)
LINE     = (229, 229, 224)
RED      = (192, 57, 43)
WHITE    = (255, 255, 255)

ACCENTS = {
    1: (240,120,60), 2: (60,130,220), 3: (230,180,40), 4: (0,160,160), 5: (210,70,120),
    6: (130,80,190), 7: (70,90,170), 8: (0,170,120), 9: (200,130,30), 10: (40,110,180),
}
LEVELS = {
    1: ("Maternelle 2", "KG"), 2: ("CI", "G1"), 3: ("CP", "G2"), 4: ("CE1", "G3"),
    5: ("CE2", "G4"), 6: ("CM1", "G5"), 7: ("CM2", "G6"), 8: ("6e", "G7"),
    9: ("5e", "G8"), 10: ("4e", "G9"),
}
LEVEL_NAME_FR = {1:"Maternelle 2",2:"Classe CI",3:"Classe CP",4:"Classe CE1",5:"Classe CE2",
                 6:"Classe CM1",7:"Classe CM2",8:"Classe 6e",9:"Classe 5e",10:"Classe 4e"}
LEVEL_NAME_EN = {1:"Kindergarten",2:"Grade 1",3:"Grade 2",4:"Grade 3",5:"Grade 4",
                 6:"Grade 5",7:"Grade 6",8:"Grade 7",9:"Grade 8",10:"Grade 9"}

# ---------- Polices ----------
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(bold=False, size=20):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)

# ---------- Utilitaires ----------
def text_w(d, s, f):
    b = d.textbbox((0,0), s, font=f)
    return b[2]-b[0]
def text_h(d, s, f):
    b = d.textbbox((0,0), s, font=f)
    return b[3]-b[1]
def draw_text_center(d, cx, y, s, f, fill):
    w = text_w(d, s, f)
    d.text((cx - w/2, y), s, font=f, fill=fill)
def draw_text_left(d, x, y, s, f, fill):
    d.text((x, y), s, font=f, fill=fill)
def wrap(d, s, f, maxw):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(d, t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def draw_wrapped(d, x, y, s, f, fill, maxw, lh=1.35):
    for ln in wrap(d, s, f, maxw):
        d.text((x, y), ln, font=f, fill=fill)
        y += int(text_h(d, ln, f) * lh)
    return y
def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

# =====================================================================
# SOROBAN — 1 perle supérieure + 4 inférieures par tige
# state: list per rod of (heaven_active:bool, earth_active:int 0..4)
# =====================================================================
def draw_soroban(img, x0, y0, x1, y1, rods, state, arrows=True, label=None):
    d = ImageDraw.Draw(img, "RGBA")
    W = x1 - x0; H = y1 - y0
    rw = W / (rods + 1)
    beam_y = y0 + int(H * 0.40)
    # cadre
    rrect(d, (x0, y0, x1, y1), mm(4), fill=(250,248,242), outline=(60,55,50), width=mm(1.2))
    # poutre
    d.line((x0+mm(2), beam_y, x1-mm(2), beam_y), fill=(90,80,70), width=mm(2.4))
    # tiges
    for i in range(rods):
        rx = x0 + int(rw * (i+1))
        d.line((rx, y0+mm(3), rx, y1-mm(3)), fill=(150,140,130), width=mm(1.1))
    # perles
    bead_r = int(rw * 0.30)
    for i in range(rods):
        rx = x0 + int(rw * (i+1))
        ha, ea = state[i]
        # perle céleste (supérieure) : repos en haut, active près de la poutre
        if ha:
            cy = beam_y - bead_r - mm(1)
        else:
            cy = y0 + mm(6) + bead_r
        # ombre + perle
        d.ellipse((rx-bead_r, cy-bead_r, rx+bead_r, cy+bead_r), fill=(120,110,100))
        d.ellipse((rx-bead_r+mm(1), cy-bead_r+mm(1), rx+bead_r-mm(1), cy+bead_r-mm(1)), fill=(70,60,55))
        d.ellipse((rx-bead_r*0.55, cy-bead_r*0.7, rx-bead_r*0.15, cy-bead_r*0.3), fill=(180,170,160))
        # perles terrestres (4) : actives près de la poutre
        for k in range(4):
            active = k < ea
            if active:
                cy = beam_y + bead_r + mm(1) + k*(bead_r*2 + mm(2))
            else:
                cy = y1 - mm(6) - bead_r - (3-k)*(bead_r*2 + mm(2))
            d.ellipse((rx-bead_r, cy-bead_r, rx+bead_r, cy+bead_r), fill=(120,110,100))
            d.ellipse((rx-bead_r+mm(1), cy-bead_r+mm(1), rx+bead_r-mm(1), cy+bead_r-mm(1)), fill=(70,60,55))
            d.ellipse((rx-bead_r*0.55, cy-bead_r*0.7, rx-bead_r*0.15, cy-bead_r*0.3), fill=(180,170,160))
        # flèches de mouvement
        if arrows:
            # céleste vers poutre si active
            if ha:
                _arrow(d, rx, y0+mm(6)+bead_r, rx, beam_y-bead_r-mm(2), OAK, mm(2.2))
            # terrestres vers poutre (première active)
            if ea > 0:
                _arrow(d, rx, y1-mm(6)-bead_r-(3)*(bead_r*2+mm(2)), rx, beam_y+bead_r+mm(2), OAK, mm(2.2))
    if label:
        f = font(True, int(rw*0.55))
        draw_text_center(d, (x0+x1)/2, y1+mm(3), label, f, INK)

def _arrow(d, x0, y0, x1, y1, col, w):
    # flèche courbe simple
    d.line((x0, y0, x1, y1), fill=col, width=w)
    # tête
    ang = math.atan2(y1-y0, x1-x0)
    L = w*2.2
    for da in (2.6, -2.6):
        d.line((x1, y1, x1+L*math.cos(ang+da), y1+L*math.sin(ang+da)), fill=col, width=w)

# =====================================================================
# PERSONNAGES — style plat, cohérents
# =====================================================================
def draw_teacher(img, cx, base_y, h, skin=(232,180,130), shirt=OAK):
    """Professeur : tête + corps + bras. cx = centre, base_y = pieds."""
    d = ImageDraw.Draw(img, "RGBA")
    s = h / 100.0
    # corps
    body_w = int(46*s); body_h = int(58*s)
    body_top = base_y - body_h
    rrect(d, (cx-body_w/2, body_top, cx+body_w/2, base_y), body_w//2, fill=shirt)
    # bras
    arm_w = int(12*s)
    d.line((cx-body_w/2, body_top+int(8*s), cx-body_w/2-int(20*s), body_top+int(30*s)), fill=shirt, width=arm_w)
    d.line((cx+body_w/2, body_top+int(8*s), cx+body_w/2+int(20*s), body_top+int(30*s)), fill=shirt, width=arm_w)
    # tête
    hw = int(34*s); hh = int(36*s)
    hy = body_top - hh - int(6*s)
    d.ellipse((cx-hw/2, hy, cx+hw/2, hy+hh), fill=skin)
    # cheveux
    d.arc((cx-hw/2, hy-int(6*s), cx+hw/2, hy+int(14*s)), 180, 360, fill=(50,40,35), width=int(7*s))
    # lunettes
    d.ellipse((cx-hw/2+int(6*s), hy+int(12*s), cx-hw/2+int(20*s), hy+int(24*s)), outline=(40,40,40), width=int(2*s))
    d.ellipse((cx+hw/2-int(20*s), hy+int(12*s), cx+hw/2-int(6*s), hy+int(24*s)), outline=(40,40,40), width=int(2*s))
    d.line((cx-hw/2+int(20*s), hy+int(18*s), cx+hw/2-int(20*s), hy+int(18*s)), fill=(40,40,40), width=int(2*s))
    # sourire
    d.arc((cx-int(8*s), hy+int(22*s), cx+int(8*s), hy+int(32*s)), 0, 180, fill=(150,90,70), width=int(2*s))

def draw_student(img, cx, base_y, h, skin=(232,180,130), shirt=(60,130,220)):
    """Élève : tête + corps + sac."""
    d = ImageDraw.Draw(img, "RGBA")
    s = h / 100.0
    body_w = int(40*s); body_h = int(52*s)
    body_top = base_y - body_h
    rrect(d, (cx-body_w/2, body_top, cx+body_w/2, base_y), body_w//2, fill=shirt)
    # bras
    arm_w = int(11*s)
    d.line((cx-body_w/2, body_top+int(8*s), cx-body_w/2-int(18*s), body_top+int(30*s)), fill=shirt, width=arm_w)
    d.line((cx+body_w/2, body_top+int(8*s), cx+body_w/2+int(18*s), body_top+int(30*s)), fill=shirt, width=arm_w)
    # tête
    hw = int(30*s); hh = int(32*s)
    hy = body_top - hh - int(5*s)
    d.ellipse((cx-hw/2, hy, cx+hw/2, hy+hh), fill=skin)
    # cheveux
    d.arc((cx-hw/2, hy-int(5*s), cx+hw/2, hy+int(12*s)), 180, 360, fill=(60,45,35), width=int(6*s))
    # yeux
    d.ellipse((cx-int(9*s), hy+int(13*s), cx-int(4*s), hy+int(17*s)), fill=(40,40,40))
    d.ellipse((cx+int(4*s), hy+int(13*s), cx+int(9*s), hy+int(17*s)), fill=(40,40,40))
    # sourire
    d.arc((cx-int(6*s), hy+int(19*s), cx+int(6*s), hy+int(27*s)), 0, 180, fill=(150,90,70), width=int(2*s))
    # sac à dos
    rrect(d, (cx+body_w/2-int(2*s), body_top+int(6*s), cx+body_w/2+int(16*s), body_top+int(26*s)), int(4*s), fill=(240,120,60))

# =====================================================================
# COUVERTURES
# =====================================================================
def make_cover(level):
    accent = ACCENTS[level]
    fr, en = LEVELS[level]
    marker = LEVELS[level][1]
    W, H = mm(210), mm(297)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    # bandeau vert en haut
    d.rectangle((0, 0, W, mm(16)), fill=OAK)
    # bandeau accent fin sous
    d.rectangle((0, mm(16), W, mm(20)), fill=accent)
    # grand marqueur de niveau (cercle accent)
    mx, my = W//2, mm(78)
    r = mm(34)
    d.ellipse((mx-r, my-r, mx+r, my+r), fill=accent)
    d.ellipse((mx-r+mm(3), my-r+mm(3), mx+r-mm(3), my+r-mm(3)), outline=WHITE, width=mm(2))
    fm = font(True, mm(30))
    draw_text_center(d, mx, my-text_h(d, marker, fm)/2-mm(2), marker, fm, WHITE)
    # titre
    ft = font(True, mm(20))
    draw_text_center(d, W/2, mm(128), f"AICB · {fr}", ft, INK)
    ft2 = font(True, mm(15))
    draw_text_center(d, W/2, mm(150), f"{LEVEL_NAME_EN[level]} · Abacus Practice", ft2, OAK)
    # logo AICB sur panneau clair
    logo = Image.open(LOGO_AICB).convert("RGB")
    lw = mm(120); lh = int(logo.height * lw / logo.width)
    panel_w = lw + mm(16); panel_h = lh + mm(16)
    px = (W - panel_w)//2; py = mm(178)
    rrect(d, (px, py, px+panel_w, py+panel_h), mm(4), fill=WHITE, outline=LINE, width=mm(1))
    img.paste(logo.resize((lw, lh), Image.LANCZOS), (px+mm(8), py+mm(8)))
    # logo Oak (utilisé tel quel) sur petit panneau
    oak = Image.open(LOGO_OAK).convert("RGB")
    ow = mm(70); oh = int(oak.height * ow / oak.width)
    opx = (W - ow)//2; opy = mm(270)
    img.paste(oak.resize((ow, oh), Image.LANCZOS), (opx, opy))
    # libellés obligatoires
    fr_lib = font(False, mm(9))
    en_lib = font(False, mm(8))
    lib_lines = [
        ("Oak International School", "Oak International School"),
        ("Abacus International Center of Benin", "Abacus International Center of Benin"),
    ]
    ly = mm(252)
    for fr_s, en_s in lib_lines:
        draw_text_center(d, W/2, ly, fr_s, fr_lib, OAK)
        ly += mm(5)
        draw_text_center(d, W/2, ly, en_s, en_lib, INK)
        ly += mm(7)
    # pied
    fpied = font(False, mm(8))
    draw_text_center(d, W/2, H-mm(14), "Édition 2027-2028 · Édition 2027-2028", fpied, INK)
    draw_text_center(d, W/2, H-mm(8),
        "Concepteur / Created by : M. Sadikou Moukoddim · Tous droits réservés / All rights reserved",
        font(False, mm(7)), OAK)
    # type de livre (à personnaliser : élève ou manuel) — maquette génère l'élève
    d.text((mm(14), H-mm(30)), "Livre de l'élève / Student Practice Book", fill=OAK, font=font(False, mm(9)))
    path = os.path.join(OUT, "covers", f"couverture_N{level}_{fr}.png")
    img.save(path)
    return path

# =====================================================================
# DOUBLE PAGE CE2 — ÉLÈVE (séance : table de 4)
# =====================================================================
def make_ce2_student():
    W, H = mm(420), mm(297)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    accent = ACCENTS[5]
    # bordures
    d.rectangle((0,0,W,mm(10)), fill=OAK)
    d.rectangle((0,mm(10),W,mm(13)), fill=accent)
    # titre
    ft = font(True, mm(20))
    draw_text_center(d, W/2, mm(18), "CE2 · Séance 9 — La table de 4", ft, INK)
    draw_text_center(d, W/2, mm(38), "CE2 · Session 9 — The 4 Times Table", font(True, mm(15)), OAK)
    # colonne gauche : soroban
    sw = mm(150)
    draw_soroban(img, mm(20), mm(60), mm(20)+sw, mm(190), rods=3,
                 state=[(False,2),(True,1),(False,0)], arrows=True,
                 label="Le boulier montre 12  ·  The abacus shows 12")
    # colonne droite : consignes + exercices
    x = mm(185)
    y = mm(60)
    fh = font(True, mm(12))
    draw_text_left(d, x, y, "1. Découverte du geste / Discover the gesture", fh, OAK); y += mm(8)
    fs = font(False, mm(11))
    draw_wrapped(d, x, y, "Pour multiplier par 4, on ajoute 4 quatre fois sur le boulier.", fs, INK, mm(210)); y += mm(14)
    draw_text_left(d, x, y, "To multiply by 4, add 4 four times on the abacus.", fs, INK); y += mm(16)
    # exercices table de 4
    draw_text_left(d, x, y, "2. Pratique du boulier / Soroban practice", fh, OAK); y += mm(8)
    for i in range(1, 10):
        prod = 4*i
        d.text((x, y), f"4 × {i} =", fill=INK, font=font(True, mm(12)))
        # case réponse
        rrect(d, (x+mm(48), y-mm(1), x+mm(110), y+mm(13)), mm(3), outline=LINE, width=mm(1))
        y += mm(17)
    # calcul mental
    draw_text_left(d, x, y, "3. Calcul mental / Mental calculation", fh, OAK); y += mm(8)
    for i in range(1, 6):
        d.text((x, y), f"{4*i}  −  {4*(i-1)}  =", fill=INK, font=font(False, mm(12)))
        rrect(d, (x+mm(120), y-mm(1), x+mm(180), y+mm(13)), mm(3), outline=LINE, width=mm(1))
        y += mm(16)
    # écoute
    draw_text_left(d, x, y, "4. Écoute / Listening", fh, OAK); y += mm(8)
    draw_wrapped(d, x, y, "Écris le nombre entendu. / Write the number you hear.", font(False, mm(11)), INK, mm(210)); y += mm(14)
    rrect(d, (x, y, x+mm(120), y+mm(16)), mm(3), outline=LINE, width=mm(1))
    rrect(d, (x+mm(130), y, x+mm(250), y+mm(16)), mm(3), outline=LINE, width=mm(1))
    # pied
    draw_text_center(d, W/2, H-mm(12), "AICB · Édition 2027-2028 · CE2 · Élève", font(False, mm(9)), OAK)
    path = os.path.join(OUT, "pages", "CE2_eleve_spread.png")
    img.save(path); return path

# =====================================================================
# DOUBLE PAGE CE2 — MANUAL (séance 9)
# =====================================================================
def make_ce2_teacher():
    W, H = mm(420), mm(297)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img, "RGBA")
    accent = ACCENTS[5]
    d.rectangle((0,0,W,mm(10)), fill=OAK)
    d.rectangle((0,mm(10),W,mm(13)), fill=accent)
    ft = font(True, mm(20))
    draw_text_center(d, W/2, mm(18), "CE2 · Séance 9 — Manuel du professeur", ft, INK)
    draw_text_center(d, W/2, mm(38), "CE2 · Session 9 — Teacher Manual", font(True, mm(15)), OAK)
    # colonne gauche : page élève réduite avec réponses rouges
    pw = mm(160)
    rrect(d, (mm(16), mm(58), mm(16)+pw, mm(250)), mm(3), fill=WHITE, outline=LINE, width=mm(1))
    draw_text_left(d, mm(24), mm(66), "Élève — réduit / Student (reduced)", font(True, mm(10)), OAK)
    draw_soroban(img, mm(24), mm(84), mm(24)+mm(120), mm(160), rods=3,
                 state=[(False,2),(True,1),(False,0)], arrows=False)
    yy = mm(170)
    for i in range(1, 6):
        prod = 4*i
        d.text((mm(24), yy), f"4 × {i} =", fill=INK, font=font(True, mm(10)))
        d.text((mm(78), yy), str(prod), fill=RED, font=font(True, mm(10)))
        yy += mm(12)
    # colonne droite : objectif + découpage
    x = mm(190)
    y = mm(58)
    fh = font(True, mm(12))
    fs = font(False, mm(11))
    draw_text_left(d, x, y, "Objectif / Objective", fh, OAK); y += mm(8)
    y = draw_wrapped(d, x, y, "Maîtriser la table de 4 sur le boulier. / Master the 4 times table on the abacus.", fs, INK, mm(215)); y += mm(8)
    draw_text_left(d, x, y, "Découpage (45 min) / Rundown (45 min)", fh, OAK); y += mm(8)
    steps = [
        "0–5 min : révision des tables de 2 et 3. Review 2 and 3 tables.",
        "5–15 min : découverte du geste ×4 sur le boulier. Discover ×4 gesture.",
        "15–25 min : pratique des exercices de la page élève. Practice exercises.",
        "25–33 min : calcul mental + écoute. Mental calculation + listening.",
        "33–40 min : correction et erreurs courantes. Correction, common errors.",
        "40–45 min : Je fais le point / Wrap-up.",
    ]
    for s in steps:
        y = draw_wrapped(d, x, y, "• "+s, fs, INK, mm(215)); y += mm(2)
    y += mm(4)
    draw_text_left(d, x, y, "Texte de dictation / Listening script", fh, OAK); y += mm(8)
    y = draw_wrapped(d, x, y, "Dictez : 4 × 5 = 20 ; 4 × 7 = 28 ; 4 × 9 = 36. / Dictate: 4×5=20; 4×7=28; 4×9=36.", fs, INK, mm(215)); y += mm(8)
    draw_text_left(d, x, y, "Réponses / Answers : 20 · 28 · 36", font(True, mm(11)), RED)
    draw_text_center(d, W/2, H-mm(12), "AICB · Édition 2027-2028 · CE2 · Manuel", font(False, mm(9)), OAK)
    path = os.path.join(OUT, "pages", "CE2_manuel_spread.png")
    img.save(path); return path

# =====================================================================
def main():
    os.makedirs(os.path.join(OUT, "covers"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "pages"), exist_ok=True)
    # soroban seul (asset)
    sb = Image.new("RGB", (mm(150), mm(150)), PAPER)
    draw_soroban(sb, mm(10), mm(10), mm(140), mm(140), rods=3,
                 state=[(False,2),(True,1),(False,0)], arrows=True)
    sb.save(os.path.join(OUT, "soroban", "soroban_asset.png"))
    # personnages
    ch = Image.new("RGB", (mm(120), mm(120)), PAPER)
    draw_teacher(ch, mm(35), mm(110), mm(70))
    draw_student(ch, mm(85), mm(110), mm(60))
    ch.save(os.path.join(OUT, "personnages", "personnages_asset.png"))
    # 10 couvertures
    for lv in range(1, 11):
        make_cover(lv)
    # doubles pages CE2
    make_ce2_student()
    make_ce2_teacher()
    print("Assets générés dans", OUT)

if __name__ == "__main__":
    main()
