#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Soroban par code — billes en losange (rhombus), sans chevauchement,
barre en haut, billes actives contre la barre. Valeur affichée vérifiée par calcul.
"""
import os, math
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(ROOT, "..", "..", "maquette")

OAK      = (0, 137, 104)
OAK_DARK = (0, 92, 72)
BEAM     = (70, 60, 52)
ROD      = (150, 140, 130)
ACTIVE   = (0, 137, 104)     # billes actives : vert Oak
INACTIVE = (206, 200, 192)   # billes inactives : gris clair
FRAME    = (250, 248, 242)

PPMM = 10  # px par mm

def diamond(d, cx, cy, hw, hh, fill, outline=None, ow=1):
    pts = [(cx, cy - hh), (cx + hw, cy), (cx, cy + hh), (cx - hw, cy)]
    d.polygon(pts, fill=fill, outline=outline, width=ow)
    # highlight
    hl = [(cx - hw*0.5, cy - hh*0.55), (cx - hw*0.15, cy - hh*0.7), (cx + hw*0.1, cy - hh*0.45), (cx - hw*0.35, cy - hh*0.3)]
    d.polygon(hl, fill=(255, 255, 255, 90))

def number_to_state(number, rods):
    """number (int) -> liste par tige (de la tige de gauche = dizaines de haut a droite = unites).
    Chaque tige: (heaven_active:bool, earth_active:int 0..4)."""
    digits = [int(c) for c in str(number).zfill(rods)]
    # la premiere tige (index 0) est la plus a gauche = chiffre le plus significatif
    state = []
    for dig in digits:
        if dig >= 5:
            state.append((True, dig - 5))
        else:
            state.append((False, dig))
    return state

def state_to_value(state):
    """Recalcule la valeur numerique affichee a partir de l'etat des perles."""
    v = 0
    for ha, ea in state:
        d = 5*int(ha) + ea
        v = v*10 + d
    return v

def render_soroban(number, rods, w_mm=70, h_mm=104, arrows=False):
    """Dessine le soroban affichant `number` sur `rods` tiges. Retourne (image, etat, valeur_verifiee)."""
    W = int(w_mm * PPMM); H = int(h_mm * PPMM)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    state = number_to_state(number, rods)
    assert state_to_value(state) == number, f"Verification echeque: etat donne {state_to_value(state)}, attendu {number}"

    # cadre
    pad = int(4 * PPMM)
    rrect = 6
    d.rounded_rectangle((pad, pad, W-pad, H-pad), radius=rrect, fill=FRAME, outline=(120,110,100), width=2)

    rod_area_x0 = pad + int(6*PPMM)
    rod_area_x1 = W - pad - int(6*PPMM)
    rod_area_w = rod_area_x1 - rod_area_x0
    rod_gap = int(rod_area_w / (rods + 1))

    beam_y = pad + int(h_mm*0.34*PPMM)   # barre en haut (tiers superieur)

    # geometrie des perles (losange)
    bh = int(9 * PPMM)      # hauteur losange
    bw = int(7 * PPMM)      # largeur losange
    gap = int(2.5 * PPMM)   # ecart entre perles (evite le chevauchement)
    step = bh + gap

    beads = []  # (cx, cy, hw, hh, active) pour verification

    for i in range(rods):
        cx = rod_area_x0 + rod_gap * (i + 1)
        ha, ea = state[i]

        # perle celeste (1) : repos en haut, active contre la barre (par en dessous)
        if ha:
            cy = beam_y - bh//2 - int(1.5*PPMM)
        else:
            cy = pad + int(7*PPMM) + bh//2
        diamond(d, cx, cy, bw//2, bh//2, ACTIVE if ha else INACTIVE, outline=(90,80,70), ow=2)
        beads.append((cx, cy, bw//2, bh//2, ha))

        # perles terrestres (4) : actives contre la barre (par en dessous), inactives en bas
        # actives : echelle vers le bas depuis la barre
        for k in range(4):
            active = k < ea
            if active:
                cy = beam_y + bh//2 + int(1.5*PPMM) + k*step
            else:
                # repos : les inactives s'accumulent en bas
                # position du fond : la plus basse est proche du cadre
                rest_bottom = H - pad - int(6*PPMM) - bh//2
                # k-ieme inactive depuis le bas
                idx_from_bottom = (3 - k)
                cy = rest_bottom - idx_from_bottom*step
            diamond(d, cx, cy, bw//2, bh//2, ACTIVE if active else INACTIVE, outline=(90,80,70), ow=2)
            beads.append((cx, cy, bw//2, bh//2, active))

        # tige
        d.line((cx, pad+int(3*PPMM), cx, H-pad-int(3*PPMM)), fill=ROD, width=2)

    # barre (poutre) en haut
    d.line((rod_area_x0, beam_y, rod_area_x1, beam_y), fill=BEAM, width=int(3*PPMM))
    # boutons de la barre
    for cx in [rod_area_x0, rod_area_x1]:
        d.ellipse((cx-3, beam_y-3, cx+3, beam_y+3), fill=BEAM)

    # verification : pas de chevauchement de perles (par tige)
    for i in range(rods):
        rod_beads = [b for b in beads if b[0] == rod_area_x0 + rod_gap*(i+1)]
        for a in range(len(rod_beads)):
            for b in range(a+1, len(rod_beads)):
                ax, ay, ahw, ahh, _ = rod_beads[a]
                bx, by, bhw, bhh, _ = rod_beads[b]
                # recouvrement des losanges (projection en x et y)
                if abs(ax-bx) < (ahw+bhw) and abs(ay-by) < (ahh+bhh):
                    raise AssertionError(f"Chevauchement des perles detecte sur la tige {i}")

    return img, state, state_to_value(state)

if __name__ == "__main__":
    for name, num, rods in [("soroban_cover", 2027, 4), ("soroban_page", 12, 3)]:
        img, state, val = render_soroban(num, rods)
        p = os.path.join(OUT, f"{name}.png")
        img.save(p)
        print(f"{name}: valeur affichee = {val} (attendue {num}) -> OK ; etat = {state}")
        print(f"  sauvegarde: {p}  size={img.size}")
