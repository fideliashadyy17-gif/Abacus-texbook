#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Planche-contact de la maquette AICB."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OAK = (0,137,104); INK=(26,26,26); PAPER=(253,253,251)

def load(p): return Image.open(os.path.join(ROOT,p)).convert("RGB")
def scale_to_h(im, h):
    w = int(im.width * h / im.height); return im.resize((w,h), Image.LANCZOS)

# éléments
soroban = load("soroban/soroban_asset.png")
personnages = load("personnages/personnages_asset.png")
# retrouver les fichiers de couverture (noms avec espace)
import glob
covfiles = sorted(glob.glob(os.path.join(ROOT,"covers","couverture_N*.png")))
covers = [Image.open(f).convert("RGB") for f in covfiles]
ce2_e = load("pages/CE2_eleve_spread.png")
ce2_m = load("pages/CE2_manuel_spread.png")

PAD = 40
# calcul largeur : max(10 covers, 2 spreads)
cov_h = 300; cov_w = int(covers[0].width * cov_h / covers[0].height)
cov_row_w = len(covers)*cov_w + (len(covers)-1)*24
sp_h = 640; sp_w = int(ce2_e.width * sp_h / ce2_e.height)
sp_row_w = 2*sp_w + 24
sor_h = 340; sor_w = int(soroban.width * sor_h / soroban.height)
per_w = int(personnages.width * sor_h / personnages.height)
row1_w = sor_w + per_w + 24

W = max(cov_row_w, sp_row_w, row1_w) + 2*PAD
header_h = 110
row1_h = sor_h
row2_h = cov_h + 40
row3_h = sp_h + 40
H = header_h + row1_h + 30 + row2_h + 30 + row3_h + PAD

sheet = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(sheet, "RGBA")
f_title = ImageFont.truetype(FONT_B, 46)
f_sub = ImageFont.truetype(FONT_B, 24)
f_cap = ImageFont.truetype(FONT_B, 20)

# header
d.rectangle((0,0,W,header_h), fill=OAK)
d.text((PAD, 28), "MAQUETTE AICB · Édition 2027-2028", fill=(255,255,255), font=f_title)
d.text((PAD, 78), "Charte · Soroban · Personnages · 10 couvertures · Doubles pages CE2", fill=(255,255,255), font=f_sub)

y = header_h + 20
# row1 : soroban + personnages
x = PAD
sheet.paste(scale_to_h(soroban, row1_h), (x, y)); x += sor_w + 24
sheet.paste(scale_to_h(personnages, row1_h), (x, y)); x += per_w
d.text((PAD, y+row1_h+6), "Soroban (1 sup. + 4 inf. / tige, flèches)  ·  Personnages", fill=OAK, font=f_cap)
y += row1_h + 36

# row2 : 10 covers
x = PAD
for c in covers:
    sheet.paste(scale_to_h(c, cov_h), (x, y)); x += cov_w + 24
d.text((PAD, y+cov_h+6), "Les 10 couvertures (accent par niveau, logos AICB + Oak)", fill=OAK, font=f_cap)
y += cov_h + 42

# row3 : CE2 spreads
x = PAD
sheet.paste(scale_to_h(ce2_e, sp_h), (x, y)); x += sp_w + 24
sheet.paste(scale_to_h(ce2_m, sp_h), (x, y)); x += sp_w
d.text((PAD, y+sp_h+6), "Double page CE2 — Élève  |  Double page CE2 — Manuel (réponses rouges)", fill=OAK, font=f_cap)

out = os.path.join(ROOT, "planche_contact_maquette.png")
sheet.save(out)
print("Planche-contact:", out, sheet.size)
