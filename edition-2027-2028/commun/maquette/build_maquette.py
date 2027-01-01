#!/usr/bin/env python3
"""Build the Gate 3 review maquette from the approved progression draft.

This script creates original vector artwork, a review glossary, Typst sources,
and programmatic reports.  The separately approved L05-S02 review package is built
by `../pilot/build_ce2_pilot.py`; this script does not generate final books, covers,
audio, other sessions, or print-ready PDFs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = Path(__file__).resolve().parent
COMMUN = BASE.parent
EDITION = COMMUN.parent
REPO = EDITION.parent
if str(COMMUN) not in sys.path:
    sys.path.insert(0, str(COMMUN))
from review_design import (  # noqa: E402
    GOLD as DESIGN_GOLD,
    GREEN as DESIGN_GREEN,
    LIGHT as DESIGN_LIGHT,
    LINE as DESIGN_LINE,
    MUTED as DESIGN_MUTED,
)
OUT = EDITION / "review"
PROGRESSION = COMMUN / "progression.json"
STYLE_PATH = COMMUN / "charte.json"
GLOSSARY_PATH = COMMUN / "glossary.json"
MAScot_DIR = COMMUN / "mascots"
SOROBAN_PATH = COMMUN / "soroban.svg"
REPORT_PATH = COMMUN / "maquette-report.json"
REPORT_MD_PATH = COMMUN / "maquette-report.md"
DATE = "2027-01-01"
GATE_3_USER_APPROVED = True
GATE_3_SCOPE = "Maquette and glossary approved for pilot preparation; the maquette's own final print/PDF review and official curriculum certification remain pending. Gate 4 L05-S02 review content, the historical pre-redesign two-PDF rendered visual approval, the original institutional approve_all_four decision, and the later approve_visual_candidates decision for the four promoted candidate PDFs are recorded independently; none approves final print or final books."

# Each visual decision is bound to exact PDF bytes. The original four-PDF
# decision is preserved below; the current approval covers the promoted candidates.
PREVIOUS_APPROVED_REVIEW_ARTIFACT_SHA256 = {
    "review/ce2-pilot-student-review.pdf": "30a3ae571ff826be754097f7d29e6ec3be69874a2f7090d23a01acbbb6f84308",
    "review/ce2-pilot-teacher-review.pdf": "3f636250e68ee02b5f7fad11dd1571c97b813e2a1b7552175cdb98e87aa15442",
    "review/maquette-review.pdf": "3bf100837610e223697d05de83e76e04e25a8f334aefd8cc6fedbced6bf58ce9",
    "review/glossary-review.pdf": "0b7cb07fa26f5a9650433e768dfbd550bb87cbcceacf2ac2dab506a0caa26811",
}
APPROVED_REVIEW_ARTIFACT_SHA256 = {
    "review/ce2-pilot-student-review.pdf": "b08776b648951d58a1558cc54df6c973a807aba5236b7848841fe01c1e4ba8a9",
    "review/ce2-pilot-teacher-review.pdf": "4f59362d9e6a2a8c7928674dac3175c1e2b22d974e97e38d3fc094d29b33b6d0",
    "review/maquette-review.pdf": "7ac8b9d2041f0042abf19290c5f6ef1e498a24b54e5f645d01431dc1a6019a64",
    "review/glossary-review.pdf": "0c2b26d0ad2a84872a412312a74035adef3323f5d85403c01bf45cbdc82b19f9",
}

INSTITUTIONAL_REVIEW_APPROVAL = {
    "status": "approved_promoted_candidate_visual_review_2027-01-01",
    "user_approved": True,
    "approved_at": DATE,
    "decision": "approve_visual_review",
    "selection": "approve_visual_candidates",
    "promotion_decision": "promote",
    "scope": "Rendered visual review approved for the four promoted status-label candidate review PDFs: pilot student, pilot teacher, maquette, and glossary. The earlier approve_all_four decision for the original four PDFs is preserved in previous_visual_review. The 318-term glossary lock and simulator-verified answers are unchanged. This is not final print approval, final books/covers, audio, other sessions, official curriculum certification, or authorization for print-ready PDFs. Grayscale, crop/bleed, and final print/PDF review remain separate pending gates.",
    "final_print_approval": False,
    "final_covers_books_audio_and_other_sessions_approved": False,
    "review_artifacts": [
        "review/ce2-pilot-student-review.pdf",
        "review/ce2-pilot-teacher-review.pdf",
        "review/maquette-review.pdf",
        "review/glossary-review.pdf",
    ],
    "approved_artifact_sha256": dict(APPROVED_REVIEW_ARTIFACT_SHA256),
    "previous_visual_review": {
        "status": "superseded_original_institutional_redesign_visual_review_2027-01-01",
        "user_approved": True,
        "approved_at": DATE,
        "decision": "approve_visual_review",
        "selection": "approve_all_four",
        "review_artifacts": [
            "review/ce2-pilot-student-review.pdf",
            "review/ce2-pilot-teacher-review.pdf",
            "review/maquette-review.pdf",
            "review/glossary-review.pdf",
        ],
        "approved_artifact_sha256": dict(PREVIOUS_APPROVED_REVIEW_ARTIFACT_SHA256),
        "applies_to": "superseded_original_institutional_redesign_review_PDFs",
        "superseded_by": "institutional_redesign_visual_review",
    },
    "applies_to": "institutional_redesign_review_PDFs",
    "approval_binding": "Visual approval applies only to the listed current PDF SHA-256 values. The promoted PDFs retain candidate/pending internal labels because the exact candidate bytes were approved; canonical metadata records the user's external decision. Any replacement requires revalidation and fresh visual approval.",
    "historical_decision": "approve_visual_review",
}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def rgb(hex_color: str) -> tuple[int, int, int]:
    value = hex_color.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def hex_rgb(values: tuple[int, int, int]) -> str:
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in values)


def luminance(hex_color: str) -> float:
    values = [v / 255 for v in rgb(hex_color)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in values]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(foreground: str, background: str) -> float:
    high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def tint(accent: str, white_fraction: float = 0.88) -> str:
    """Return a light tint used only behind dark text."""
    a = rgb(accent)
    w = rgb("#FFFFFF")
    return hex_rgb(tuple(round(white_fraction * w[i] + (1 - white_fraction) * a[i]) for i in range(3)))


def typ_color(hex_color: str) -> str:
    return f'rgb("{hex_color.lstrip("#")}")'


def typ_string(value) -> str:
    # JSON string escaping is compatible with the Typst strings used here.
    return json.dumps(str(value), ensure_ascii=False)


def T(value, size: float, fill: str, weight: str | None = None, font: str | None = None) -> str:
    args = [f"size: {size:g}pt", f"fill: {typ_color(fill)}"]
    if weight:
        args.append(f'weight: "{weight}"')
    if font:
        args.append(f'font: "{font}"')
    args.append(typ_string(value))
    return "#text(" + ", ".join(args) + ")"


def TF(value, size: float, fill: str, weight: str | None = None) -> str:
    return T(value, size, fill, weight, font="DejaVu Serif")


def LB() -> str:
    return "#linebreak()"


def PB() -> str:
    return "#parbreak()"


def placed_block(x: float, y: float, width: float, body: str, fill: str | None = None, inset: float = 0, radius: float | None = None, stroke: str | None = None) -> str:
    options = [f"width: {width:g}mm"]
    if fill:
        options.append(f"fill: {typ_color(fill)}")
    if stroke:
        options.append(f"stroke: 0.6pt + {typ_color(stroke)}")
    if inset:
        options.append(f"inset: {inset:g}mm")
    if radius is not None:
        options.append(f"radius: {radius:g}mm")
    return f"#place(top + left, dx: {x:g}mm, dy: {y:g}mm, block({', '.join(options)})[{body}])"


def placed_image(x: float, y: float, width: float, path: str) -> str:
    # Width only: Typst preserves the source aspect ratio.
    return f'#place(top + left, dx: {x:g}mm, dy: {y:g}mm, image("{path}", width: {width:g}mm))'


def page(body: str, paper: str, accent: str | None = None, label: str = "MERIDIAN · REVIEW EDITION") -> str:
    # Review pages share one institutional accent; level-specific rainbow
    # colours are not part of the selected visual direction.
    accent = DESIGN_GREEN if accent else None
    dark = "00513E"
    green = "006B50"
    white = "FFFFFF"
    ink = "10231F"
    header = (
        f'#place(top + left, rect(width: 210mm, height: 12mm, fill: {typ_color(dark)}))'
        + f'#place(top + left, dy: 12mm, rect(width: 210mm, height: 1.2mm, fill: {typ_color(DESIGN_GOLD)}))'
        + placed_block(16, 3.2, 178,
            T("MERIDIAN · OAK INTERNATIONAL SCHOOL", 7.5, white, "bold")
            + " #h(1fr) " + T(label, 7.5, white, "bold"))
    )
    if accent:
        header += f'#place(top + left, dy: 13.2mm, rect(width: 2mm, height: 260mm, fill: {typ_color(accent)}))'
    footer = placed_block(16, 284, 178,
        f'#line(length: 100%, stroke: 0.5pt + {typ_color(DESIGN_LINE)}) #v(2mm) '
        + T("REVIEW ONLY · NOT FOR PRINT / RÉVISION SEULEMENT", 7.5, green)
        + " #h(1fr) #counter(page).display()")
    return (
        f'#place(top + left, dx: 3mm, dy: 3mm, block(width: 210mm, height: 297mm, '
        f'fill: {typ_color(paper)}, clip: false)[{header}{body}{footer}])'
    )


def body_size(level: int) -> float:
    if level <= 3:
        return 18.0
    if level <= 6:
        return 14.0
    return 13.0


GRADE_EN = {
    "KG": "Kindergarten", "1": "Grade 1", "2": "Grade 2", "3": "Grade 3",
    "4": "Grade 4", "5": "Grade 5", "6": "Grade 6", "7": "Grade 7",
    "8": "Grade 8", "9": "Grade 9",
}


def cover_front(level: dict, book: dict, style: dict) -> str:
    code = level["code"]
    accent = DESIGN_GREEN
    paper = style["paper"]
    ink = style["ink"]
    french = style["french_text"]
    dark = style["oak_dark"]
    white = style["white"]
    tint_color = tint(accent)
    aicb = "../assets/logos/AICB_logo_high_resolution.png"
    oak = "../assets/logos/Oak_logo_candidate.png"
    mascot = "../mascots/mascot.svg"
    grade = GRADE_EN.get(str(level["grade"]), str(level["grade"]))
    benin_class = level["beninese_class"]
    parts = [
        placed_image(16, 20, 42, aicb),
        placed_image(137, 22, 57, oak),
        placed_block(16, 55, 178,
            T("DRAFT — NOT FOR PRINT", 10, ink, "bold") + LB() +
            T("MAQUETTE — NE PAS IMPRIMER", 10, french, "bold")),
        placed_block(16, 72, 178,
            TF("MERIDIAN", 30, white, "bold") + LB() +
            T("Abacus mental Maths Collection", 13, white, "bold") + LB() +
            T("Collection MERIDIAN de calcul mental au boulier", 11, white),
            fill=dark, inset=6, radius=3),
        placed_block(16, 139, 178,
            T("Oak International School", 11, ink, "bold") + LB() +
            T("École internationale Oak", 10, french) + LB() +
            T("Abacus International Center of Benin", 10, ink) + LB() +
            T("Centre international d’abacus du Bénin", 10, french)),
        placed_block(16, 177, 108,
            TF(f"{code} — {grade}", 21, ink, "bold") + LB() +
            T(f"{code} — {benin_class}", 12, french),
            fill=tint_color, inset=4, radius=2),
        placed_block(16, 214, 108,
            T(book["en"], 12, ink, "bold") + LB() + T(book["fr"], 11, french),
            fill=DESIGN_LIGHT, inset=4, radius=2),
        placed_image(137, 184, 57, mascot),
        placed_block(16, 244, 178,
            T("35 weekly sessions / 45 minutes", 10, ink) + LB() +
            T("35 séances hebdomadaires / 45 minutes", 10, french) + LB() +
            T("Six modules", 10, ink) + LB() + T("Six modules", 10, french)),
        placed_block(16, 270, 178,
            T("Created by: SADIKOU MOUKODDIM — Professor of Mathematics and Abacus", 8, ink) + LB() +
            T("Concepteur : SADIKOU MOUKODDIM — Professeur de mathématiques et d’abacus", 8, french) + LB() +
            T("Édition 2027–2028 / Edition 2027–2028", 8, ink)),
    ]
    return page("".join(parts), paper, accent, label="MERIDIAN · COVER REVIEW")


def cover_back(level: dict, book: dict, style: dict) -> str:
    code = level["code"]
    accent = DESIGN_GREEN
    paper = style["paper"]
    ink = style["ink"]
    french = style["french_text"]
    dark = style["oak_dark"]
    white = style["white"]
    aicb = "../assets/logos/AICB_logo_high_resolution.png"
    oak = "../assets/logos/Oak_logo_candidate.png"
    grade = GRADE_EN.get(str(level["grade"]), str(level["grade"]))
    parts = [
        placed_block(16, 22, 178,
            TF("MERIDIAN", 24, white, "bold") + LB() +
            T("Abacus mental Maths Collection", 12, white, "bold") + LB() +
            T("Collection MERIDIAN de calcul mental au boulier — 2027–2028", 10, white),
            fill=dark, inset=5, radius=3),
        placed_image(16, 68, 42, aicb),
        placed_image(137, 70, 57, oak),
        placed_block(16, 108, 178,
            TF(f"{code} — {grade}", 20, ink, "bold") + LB() +
            T(f"{code} — {level['beninese_class']}", 11, french) + LB() +
            T(book["en"], 12, ink, "bold") + LB() + T(book["fr"], 11, french)),
        placed_block(16, 151, 178,
            T("Student book + teacher manual: one bilingual level.", 10, ink) + LB() +
            T("Livre + manuel : un niveau bilingue complet.", 10, french) + PB() +
            T("35 weekly sessions × 45 minutes, setup included.", 10, ink) + LB() +
            T("35 séances hebdomadaires × 45 minutes, installation incluse.", 10, french) + PB() +
            T("6 modules + integrated assessments + home practice.", 10, ink) + LB() +
            T("6 modules + évaluations intégrées + entraînement maison.", 10, french),
            fill=DESIGN_LIGHT, inset=4, radius=2),
        placed_block(16, 215, 178,
            T("Oak International School — Abacus International Center of Benin", 9, ink) + LB() +
            T("École internationale Oak — Centre international d’abacus du Bénin", 9, french)),
        placed_block(16, 237, 178,
            T("Created by SADIKOU MOUKODDIM — Professor of Mathematics and Abacus", 8.5, ink) + LB() +
            T("Concepteur : SADIKOU MOUKODDIM — Professeur de mathématiques et d’abacus", 8.5, french)),
        placed_block(16, 263, 178,
            T("All rights reserved — DRAFT / NOT FOR PRINT", 8.5, ink, "bold") + LB() +
            T("Tous droits réservés — MAQUETTE / NE PAS IMPRIMER", 8.5, french, "bold")),
    ]
    return page("".join(parts), paper, accent, label="MERIDIAN · COVER REVIEW")


def style_page(style: dict, contrast_rows: list[dict]) -> str:
    paper = style["paper"]
    ink = style["ink"]
    french = style["french_text"]
    dark = style["oak_dark"]
    parts = [
        placed_block(16, 18, 178,
            TF("Gate 3 maquette — style and accessibility", 18, ink, "bold") + LB() +
            TF("Maquette Gate 3 — charte et accessibilité", 13, french, "bold") + PB() +
            T("STATUS CANDIDATE — FRESH VISUAL REVIEW PENDING", 9, dark, "bold") + LB() +
            T("STATUT CANDIDAT — NOUVELLE REVUE VISUELLE EN ATTENTE", 9, french, "bold"),
            fill=DESIGN_LIGHT, inset=3, radius=2, stroke=DESIGN_LINE),
        placed_block(16, 70, 178,
            T("English text / Texte anglais", 11, ink, "bold") + LB() +
            T("French text / Texte français", 11, french) + LB() +
            T("Oak working green / Vert Oak de travail : #008968", 10, ink) + LB() +
            T("Accessible French text: #006B50; dark green: #00513E.", 10, french),
            fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE),
    ]
    # Swatches and labels remain separate so no text sits on Oak green.
    swatches = [("Paper", style["paper"]), ("Ink", ink), ("French text", french), ("Oak accent", style["oak_green"]), ("Dark green", dark)]
    for index, (label, color) in enumerate(swatches):
        x = 16 + index * 35
        parts.append(f'#place(top + left, dx: {x}mm, dy: 111mm, rect(width: 28mm, height: 14mm, fill: {typ_color(color)}, stroke: {typ_color(ink)}))')
        parts.append(placed_block(x, 128, 30, T(label, 9, ink)))
    rows = []
    for row in contrast_rows[:5]:
        rows.append(T(f"{row['name']}: {row['ratio']:.2f}:1 — {'PASS' if row['pass'] else 'FAIL'}", 9.5, ink if row["used"] else french) + LB())
    parts.append(placed_block(16, 151, 178, "".join(rows), fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE))
    parts.append(placed_block(16, 207, 178,
        T("A4 safe area: 210 × 297 mm; review PDF includes 3 mm bleed on each side.", 8.5, ink) + LB() +
        T("Zone utile A4 : 210 × 297 mm ; PDF de revue avec 3 mm de fond perdu de chaque côté.", 8.5, french) + LB() +
        T("Review cover typography is level-aware; final print sizes remain pending.", 8.5, ink) + LB() +
        T("Typographie des couvertures de revue adaptée au niveau ; tailles d’impression finales en attente.", 8.5, french) + PB() +
        T("Candidate visual review, crop, bleed, contrast-on-render, and black-and-white review remain pending.", 8.5, dark, "bold") + LB() +
        T("Revue visuelle candidate, recadrage, fonds perdus, contraste du rendu et noir et blanc en attente.", 8.5, french, "bold"),
        fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE))
    return page("".join(parts), paper, style["oak_green"], label="MERIDIAN · STYLE REVIEW")


def contrast_page(style: dict, contrast_rows: list[dict]) -> str:
    paper = style["paper"]
    ink = style["ink"]
    french = style["french_text"]
    dark = style["oak_dark"]
    rows = []
    for row in contrast_rows:
        rows.append(T(
            f"{row['name']}: {row['ratio']:.2f}:1 — {'PASS' if row['pass'] else 'FAIL'}",
            8.5, ink if row["used"] else french,
        ) + LB())
    midpoint = (len(rows) + 1) // 2
    body = placed_block(16, 18, 178,
        TF("Contrast matrix — all specified colour pairs", 18, ink, "bold") + LB() +
        TF("Matrice de contraste — toutes les paires de couleurs", 13, french, "bold") + PB() +
        T("Used pairs must meet 4.5:1; the raw Oak-green diagnostic is intentionally not used for text.", 9, dark) + LB() +
        T("Les paires utilisées doivent atteindre 4.5:1 ; le diagnostic du vert Oak brut n’est pas utilisé pour le texte.", 9, french),
        fill=DESIGN_LIGHT, inset=3, radius=2, stroke=DESIGN_LINE)
    body += placed_block(16, 91, 84, "".join(rows[:midpoint]), fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE)
    body += placed_block(110, 91, 84, "".join(rows[midpoint:]), fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE)
    body += placed_block(16, 242, 178,
        T("Machine-readable evidence: commun/style-report.json", 9, ink) + LB() +
        T("Preuve lisible par machine : commun/style-report.json", 9, french) + LB() +
        T("Candidate rendered-page and grayscale review remain pending.", 9, dark, "bold") + LB() +
        T("Revue candidate du rendu et du noir et blanc en attente.", 9, french, "bold"),
        fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE)
    return page(body, paper, style["accents"]["G2"], label="MERIDIAN · CONTRAST REVIEW")


def soroban_page(style: dict, validation: dict) -> str:
    paper = style["paper"]
    ink = style["ink"]
    french = style["french_text"]
    dark = style["oak_dark"]
    parts = [
        placed_block(16, 18, 178,
            TF("Soroban reference — exact 1:4 construction", 18, ink, "bold") + LB() +
            TF("Référence du soroban — construction exacte 1:4", 13, french, "bold") + PB() +
            T("Three rods; each rod has one upper bead and four lower beads. Example state: 530.", 9.5, ink) + LB() +
            T("Trois tiges ; chaque tige a une bille supérieure et quatre billes inférieures. État exemple : 530.", 9.5, french),
            fill=DESIGN_LIGHT, inset=3, radius=2, stroke=DESIGN_LINE),
        placed_image(35, 75, 140, "../soroban.svg"),
        placed_block(16, 214, 178,
            T("Upper bead = 5 when moved toward the bar; each lower bead = 1 when moved toward the bar.", 8.5, ink) + LB() +
            T("Bille supérieure = 5 quand elle va vers la barre ; chaque bille inférieure = 1 quand elle va vers la barre.", 8.5, french) + LB() +
            T("Arrows and finger labels are review annotations, not generated exercises.", 8.5, ink) + LB() +
            T("Flèches et repères de doigts : annotations de revue, pas des exercices générés.", 8.5, french) + PB() +
            T(f"Programmatic SVG check: {validation['status']} — candidate visual inspection and final print review are pending.", 8.5, dark, "bold") + LB() +
            T(f"Contrôle SVG programmatique : {validation['status']} — inspection visuelle candidate et impression finale en attente.", 8.5, french, "bold"),
            fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE),
    ]
    return page("".join(parts), paper, style["accents"]["G4"], label="MERIDIAN · SOROBAN REVIEW")


def mascot_page(style: dict) -> str:
    paper = style["paper"]
    ink = style["ink"]
    french = style["french_text"]
    dark = style["oak_dark"]
    parts = [
        placed_block(16, 18, 178,
            TF("Mascot reference — one original vector character", 18, ink, "bold") + LB() +
            TF("Référence de la mascotte — un personnage vectoriel original", 13, french, "bold") + PB() +
            T("The same mascot is reused at every level in school, market, and home scenes.", 9.5, ink) + LB() +
            T("La même mascotte est réutilisée à chaque niveau dans des scènes d’école, de marché et de maison.", 9.5, french) + PB() +
            T("STATUS CANDIDATE — character and scene review pending", 9, dark, "bold") + LB() +
            T("STATUT CANDIDAT — revue du personnage et des scènes en attente", 9, french, "bold"),
            fill=DESIGN_LIGHT, inset=3, radius=2, stroke=DESIGN_LINE),
    ]
    scenes = [("School", "École", "../mascots/school.svg"), ("Market", "Marché", "../mascots/market.svg"), ("Home", "Maison", "../mascots/home.svg")]
    for index, (en, fr, path) in enumerate(scenes):
        x = 16 + index * 60
        parts.append(placed_image(x, 112, 52, path))
        parts.append(placed_block(x, 143, 54, T(en, 11, ink, "bold") + LB() + T(fr, 11, french)))
    parts.append(placed_block(16, 185, 178,
        T("Vector source files: mascots/mascot.svg, school.svg, market.svg, and home.svg.", 8.5, ink) + LB() +
        T("Fichiers sources vectoriels : mascots/mascot.svg, school.svg, market.svg et home.svg.", 8.5, french) + LB() +
        T("No raster image generation is used for the mascot or soroban diagrams.", 8.5, ink) + LB() +
        T("Aucune image matricièle n’est générée pour la mascotte ou les diagrammes du soroban.", 8.5, french) + PB() +
        T("Fresh visual review of faces, hands, details, and scene legibility is required before lock.", 8.5, dark, "bold") + LB() +
        T("Nouvelle revue visuelle des visages, des mains, des détails et de la lisibilité requise avant verrouillage.", 8.5, french, "bold"),
        fill="FFFFFF", inset=3, radius=2, stroke=DESIGN_LINE))
    return page("".join(parts), paper, style["accents"]["G1"], label="MERIDIAN · MASCOT REVIEW")


def glossary_terms(document: dict, style: dict) -> list[dict]:
    core = [
        ("Abacus", "Boulier", "abacus"),
        ("Soroban 1:4", "Soroban 1:4", "abacus"),
        ("Rod", "Tige", "abacus"),
        ("Upper bead", "Bille supérieure", "abacus"),
        ("Lower bead", "Bille inférieure", "abacus"),
        ("Bead state", "État des billes", "abacus"),
        ("Finger gesture", "Geste des doigts", "abacus"),
        ("Mental visualisation", "Visualisation mentale", "abacus"),
        ("Dictation", "Dictée", "routine"),
        ("Practice", "Entraînement", "routine"),
        ("Home practice", "Entraînement maison", "routine"),
        ("Module passerelle", "Module passerelle", "structure"),
        ("Entry test", "Test d’entrée", "assessment"),
        ("Module assessment", "Évaluation de module", "assessment"),
        ("Mini-bilan", "Mini-bilan", "assessment"),
        ("Final year bilan", "Bilan final de fin d’année", "assessment"),
        ("Rubric", "Barème", "assessment"),
        ("Answer key", "Corrigé", "assessment"),
        ("Student practice book", "Livre élève d’entraînement", "book"),
        ("Teacher manual", "Manuel de l’enseignant", "book"),
        ("F CFA", "F CFA", "notation"),
        ("English number notation", "Notation anglaise des nombres", "notation"),
        ("Setup and cleanup", "Installation et rangement", "routine"),
        ("Prerequisite review", "Révision des prérequis", "routine"),
    ]
    found: dict[tuple[str, str], set[str]] = {}
    for en, fr, category in core:
        found.setdefault((en, fr), set()).add(category)
    for technique in document["technique_catalog"]:
        found.setdefault((technique["label_en"], technique["label_fr"]), set()).add("abacus")
    for level in document["levels"]:
        for session in level["sessions"]:
            math = session["math"]
            found.setdefault((math["notion_en"], math["notion_fr"]), set()).add("mathematics")
    terms = []
    for index, ((en, fr), categories) in enumerate(sorted(found.items(), key=lambda item: (item[0][0].casefold(), item[0][1].casefold())), start=1):
        terms.append({"id": f"TERM_{index:03d}", "en": en, "fr": fr, "categories": sorted(categories)})
    return terms


def make_glossary(document: dict, style: dict) -> dict:
    terms = glossary_terms(document, style)
    canonical = json.dumps(terms, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {
        "schema_version": "1.0",
        "status": "GATE_3_REVIEW_DRAFT",
        "version": "gate-3-review-1",
        "source": "commun/progression.json",
        "terms": terms,
        "terms_sha256": sha256_bytes(canonical),
        "coverage": {
            "unique_terms": len(terms),
            "mathematics_notion_pairs": len({(s["math"]["notion_en"], s["math"]["notion_fr"]) for l in document["levels"] for s in l["sessions"]}),
            "technique_pairs": len(document["technique_catalog"]),
            "all_progression_math_and_technique_pairs_included": True,
        },
        "lock": {
            "status": "LOCKED_BY_USER_2027-01-01" if GATE_3_USER_APPROVED else "pending_user_approval",
            "locked": GATE_3_USER_APPROVED,
            "approved_at": DATE if GATE_3_USER_APPROVED else None,
            "scope": GATE_3_SCOPE if GATE_3_USER_APPROVED else "Pending Gate 3 user approval",
        },
        "note": "Review glossary derived from the progression; Gate 3 user approval locked the 318 terms on 2027-01-01. Terminology changes require a new review.",
    }


def mascot_markup() -> str:
    return '''<g id="mascot-character">
  <circle cx="160" cy="70" r="42" fill="#FFFDF8" stroke="#10231F" stroke-width="6"/>
  <circle cx="145" cy="62" r="5" fill="#10231F"/><circle cx="175" cy="62" r="5" fill="#10231F"/>
  <path d="M140 82 Q160 98 180 82" fill="none" stroke="#10231F" stroke-width="5" stroke-linecap="round"/>
  <rect x="112" y="112" width="96" height="92" rx="28" fill="#006B50" stroke="#10231F" stroke-width="6"/>
  <path d="M112 140 L70 170 M208 140 L240 170" fill="none" stroke="#10231F" stroke-width="8" stroke-linecap="round"/>
  <path d="M135 204 L125 250 M185 204 L195 250" fill="none" stroke="#10231F" stroke-width="10" stroke-linecap="round"/>
  <path d="M160 124 L170 145 L193 148 L176 164 L180 187 L160 176 L140 187 L144 164 L127 148 L150 145 Z" fill="#FFFDF8" stroke="#10231F" stroke-width="4"/>
</g>'''


def svg_header(width: int, height: int, viewBox: str, title: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="{viewBox}" role="img" aria-label="{title}">
<title>{title}</title>'''


def write_mascots() -> dict:
    MAScot_DIR.mkdir(parents=True, exist_ok=True)
    character = mascot_markup()
    defs = f"<defs>{character}</defs>"
    mascot = svg_header(320, 280, "0 0 320 280", "MERIDIAN original vector mascot") + defs + '<use href="#mascot-character"/></svg>\n'
    (MAScot_DIR / "mascot.svg").write_text(mascot, encoding="utf-8")
    scenes = {
        "school.svg": '''<rect x="315" y="105" width="245" height="150" rx="8" fill="#FFFDF8" stroke="#10231F" stroke-width="6"/>
<path d="M300 110 L438 35 L575 110 Z" fill="#A66A00" stroke="#10231F" stroke-width="6"/>
<rect x="405" y="165" width="65" height="90" fill="#00513E" stroke="#10231F" stroke-width="5"/>
<rect x="340" y="140" width="42" height="42" fill="#006B50" stroke="#10231F" stroke-width="4"/><rect x="493" y="140" width="42" height="42" fill="#006B50" stroke="#10231F" stroke-width="4"/>
<path d="M20 270 H610" stroke="#52645F" stroke-width="6" stroke-linecap="round"/>''',
        "market.svg": '''<path d="M315 115 H585 L555 175 H345 Z" fill="#A66A00" stroke="#10231F" stroke-width="6"/>
<path d="M345 175 V265 M555 175 V265" stroke="#10231F" stroke-width="7"/>
<rect x="365" y="205" width="165" height="60" rx="8" fill="#FFFDF8" stroke="#10231F" stroke-width="5"/>
<circle cx="395" cy="235" r="17" fill="#A66A00"/><circle cx="445" cy="235" r="17" fill="#006B50"/><circle cx="495" cy="235" r="17" fill="#00513E"/>
<path d="M20 270 H610" stroke="#52645F" stroke-width="6" stroke-linecap="round"/>''',
        "home.svg": '''<path d="M320 145 L445 55 L570 145 V265 H320 Z" fill="#FFFDF8" stroke="#10231F" stroke-width="6"/>
<path d="M300 150 L445 45 L590 150" fill="none" stroke="#00513E" stroke-width="14" stroke-linecap="round"/>
<rect x="415" y="175" width="65" height="90" fill="#006B50" stroke="#10231F" stroke-width="5"/>
<rect x="345" y="165" width="45" height="45" fill="#A66A00" stroke="#10231F" stroke-width="4"/>
<path d="M20 270 H610" stroke="#52645F" stroke-width="6" stroke-linecap="round"/>''',
    }
    for filename, scene in scenes.items():
        content = svg_header(640, 300, "0 0 640 300", f"MERIDIAN mascot — {filename}") + defs
        content += f'<g transform="translate(15 5) scale(0.82)"><use href="#mascot-character"/></g>' + scene + '</svg>\n'
        (MAScot_DIR / filename).write_text(content, encoding="utf-8")
    return {"character_reused_in_all_scenes": True, "files": ["mascot.svg", "school.svg", "market.svg", "home.svg"]}


def write_soroban() -> dict:
    # State digits are 5, 3, 0.  Upper bead is active at >=5; lower beads
    # are counted from the bar when active.  Inactive lower beads stay stacked
    # at the bottom, leaving a visible gap between the two groups.
    width, height = 520, 470
    rods = [(120, 5), (260, 3), (400, 0)]
    content = [svg_header(width, height, "0 0 520 470", "Exact 1:4 soroban reference — example 530")]
    content.append('''<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#A66A00"/></marker></defs>''')
    content.append('<rect x="20" y="20" width="480" height="390" rx="12" fill="#FFFDF8" stroke="#10231F" stroke-width="6"/>')
    content.append('<line x1="35" y1="180" x2="485" y2="180" stroke="#10231F" stroke-width="8"/>')
    for index, (x, digit) in enumerate(rods, start=1):
        upper_active = digit >= 5
        lower_active = digit % 5
        content.append(f'<g id="rod-{index}" data-digit="{digit}" data-upper-beads="1" data-lower-beads="4">')
        content.append(f'<line x1="{x}" y1="45" x2="{x}" y2="375" stroke="#52645F" stroke-width="4"/>')
        upper_y = 160 if upper_active else 100
        content.append(f'<circle class="upper-bead" data-active="{str(upper_active).lower()}" cx="{x}" cy="{upper_y}" r="12" fill="#006B50" stroke="#10231F" stroke-width="3"/>')
        inactive_count = 4 - lower_active
        for bead in range(4):
            active = bead < lower_active
            if active:
                y = 200 + bead * 30
            else:
                j = bead - lower_active
                y = 350 - (inactive_count - 1 - j) * 30
            content.append(f'<circle class="lower-bead" data-active="{str(active).lower()}" cx="{x}" cy="{y}" r="12" fill="#00513E" stroke="#10231F" stroke-width="3"/>')
        content.append(f'<text x="{x}" y="405" text-anchor="middle" font-family="DejaVu Sans" font-size="16" fill="#10231F">Rod {index} / Tige {index}</text>')
        content.append(f'<text x="{x}" y="435" text-anchor="middle" font-family="DejaVu Sans" font-size="22" font-weight="bold" fill="#10231F">{digit}</text>')
        content.append('</g>')
    # Movement annotations on the first two rods; they do not alter bead states.
    content.append('<path d="M90 100 L90 150" stroke="#A66A00" stroke-width="4" marker-end="url(#arrow)"/>')
    content.append('<path d="M230 335 L230 215" stroke="#A66A00" stroke-width="4" marker-end="url(#arrow)"/>')
    content.append('<text x="42" y="82" font-family="DejaVu Sans" font-size="13" fill="#10231F">Finger / Doigt</text>')
    content.append('<text x="42" y="385" font-family="DejaVu Sans" font-size="13" fill="#10231F">Finger / Doigt</text>')
    content.append('<text x="260" y="465" text-anchor="middle" font-family="DejaVu Sans" font-size="15" fill="#10231F">Example state / État exemple : 530</text>')
    content.append('</svg>')
    SOROBAN_PATH.write_text("\n".join(content), encoding="utf-8")
    # Independent XML check of the actual generated SVG, not just the input digits.
    root = ET.parse(SOROBAN_PATH).getroot()
    ns = {"s": "http://www.w3.org/2000/svg"}
    rod_nodes = root.findall(".//s:g", ns)
    rod_nodes = [node for node in rod_nodes if node.attrib.get("id", "").startswith("rod-")]
    errors = []
    observed = []
    for node in rod_nodes:
        digit = int(node.attrib["data-digit"])
        upper = [c for c in node.findall("s:circle", ns) if c.attrib.get("class") == "upper-bead"]
        lower = [c for c in node.findall("s:circle", ns) if c.attrib.get("class") == "lower-bead"]
        observed.append(digit)
        if len(upper) != 1 or len(lower) != 4:
            errors.append(f"{node.attrib['id']} does not contain 1 upper + 4 lower beads")
        if not 0 <= digit <= 9:
            errors.append(f"{node.attrib['id']} digit outside 0–9")
        upper_active = [c for c in upper if c.attrib.get("data-active") == "true"]
        lower_active = [c for c in lower if c.attrib.get("data-active") == "true"]
        if len(upper_active) != (1 if digit >= 5 else 0) or len(lower_active) != digit % 5:
            errors.append(f"{node.attrib['id']} active beads do not match digit {digit}")
    if observed != [5, 3, 0]:
        errors.append(f"unexpected example digits {observed}")
    result = {"status": "PASS" if not errors else "FAIL", "errors": errors, "rods": len(rod_nodes), "upper_beads_per_rod": 1, "lower_beads_per_rod": 4, "example_digits": observed, "source": "commun/soroban.svg"}
    write_json(COMMUN / "soroban-validation.json", result)
    return result


def make_contrast_rows(style: dict) -> list[dict]:
    rows = []
    def add(name, fg, bg, used=True):
        ratio = contrast(fg, bg)
        rows.append({"name": name, "foreground": fg, "background": bg, "ratio": round(ratio, 3), "required": 4.5, "pass": ratio >= 4.5, "used": used})
    add("English body on paper", style["ink"], style["paper"])
    add("French body on accessible green on paper", style["french_text"], style["paper"])
    add("White on dark green", style["white"], style["oak_dark"])
    add("Ink on white", style["ink"], style["white"])
    add("Diagnostic only: working Oak green on paper", style["oak_green"], style["paper"], used=False)
    for code, accent in style["accents"].items():
        add(f"Ink on {code} light tint", style["ink"], tint(accent))
        add(f"French on {code} light tint", style["french_text"], tint(accent))
    return rows


def make_style_report(style: dict, rows: list[dict]) -> dict:
    used = [row for row in rows if row["used"]]
    diagnostic = next(row for row in rows if not row["used"])
    return {
        "schema_version": "1.0",
        "status": "PROGRAMMATIC_CHECKS_PASS_INSTITUTIONAL_REDESIGN_VISUAL_REVIEW_APPROVED_FINAL_PRINT_PENDING" if all(row["pass"] for row in used) else "FAIL",
        "minimum_contrast": 4.5,
        "used_pairs": used,
        "all_used_pairs_pass": all(row["pass"] for row in used),
        "diagnostic_raw_oak_green_on_paper": diagnostic,
        "accessible_french_text": style["french_text"],
        "working_oak_green": style["oak_green"],
        "black_and_white_title_check": {
            "foreground": style["ink"], "background": style["paper"],
            "ratio": round(contrast(style["ink"], style["paper"]), 3),
            "pass": contrast(style["ink"], style["paper"]) >= 4.5,
            "note": "Titles use dark ink on a light paper background; colour is not the only level indicator.",
        },
        "scope": "Programmatic colour-pair checks only. The original approve_all_four decision is preserved as history; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs, bound to their current SHA-256 values. The promoted PDFs retain candidate/pending internal labels; any further replacement requires revalidation and fresh visual approval. Rendered grayscale, crop/bleed, final print, and final PDF certification remain pending.",
    }


def typ_header() -> str:
    return '''#set page(width: 216mm, height: 303mm, margin: 0mm)
#set text(font: "DejaVu Sans", size: 14pt)
'''


def build_typst(document: dict, style: dict, glossary: dict, contrast_rows: list[dict], soroban_validation: dict) -> tuple[str, str]:
    books = [
        {"en": "Student practice book", "fr": "Livre élève d’entraînement"},
        {"en": "Teacher manual", "fr": "Manuel de l’enseignant"},
    ]
    pages = []
    for level in document["levels"]:
        for book in books:
            pages.append(cover_front(level, book, style))
            pages.append(cover_back(level, book, style))
    pages.append(style_page(style, contrast_rows))
    pages.append(contrast_page(style, contrast_rows))
    pages.append(soroban_page(style, soroban_validation))
    pages.append(mascot_page(style))
    maquette_typ = typ_header() + "\n#pagebreak()\n".join(pages) + "\n"
    (BASE / "maquette.typ").write_text(maquette_typ, encoding="utf-8")

    # Full review glossary: sixteen individual cards in a two-column grid.
    # Typst sizes each row to its tallest card, preserving every term even
    # when an English title and its French translation wrap onto extra lines.
    terms = glossary["terms"]
    per_page = 16
    glossary_pages = []
    for start in range(0, len(terms), per_page):
        chunk = terms[start:start + per_page]
        body = placed_block(16, 16, 178,
            TF(f"Glossary — terms {start + 1}–{start + len(chunk)} of {len(terms)}", 18, style["ink"], "bold") + LB() +
            T(f"Glossaire — termes {start + 1}–{start + len(chunk)} sur {len(terms)}", 13, style["french_text"]) + LB() +
            T(f"CANDIDATE REVIEW — {len(terms)} TERMS LOCKED; VISUAL REVIEW PENDING", 10.5, style["oak_dark"], "bold"))
        cards = []
        for term in chunk:
            cards.append(
                f'block(width: 84mm, fill: {typ_color("FFFFFF")}, '
                f'stroke: 0.6pt + {typ_color(DESIGN_LINE)}, inset: 2.5mm, radius: 2mm)['
                + TF(term["en"], 11, style["ink"], "bold") + LB()
                + T(term["fr"], 10, style["french_text"]) + ']'
            )
        # Grid rows size themselves to the tallest card.  This is essential for
        # long assessment terms: fixed vertical slots can hide their text.
        body += (
            '#place(top + left, dx: 16mm, dy: 48mm, '
            'grid(columns: (84mm, 84mm), column-gutter: 10mm, row-gutter: 4mm, '
            + ", ".join(cards) + '))'
        )
        glossary_pages.append(page(body, style["paper"], style["oak_green"], label="MERIDIAN · GLOSSARY REVIEW"))
    glossary_typ = typ_header() + "\n#pagebreak()\n".join(glossary_pages) + "\n"
    (BASE / "glossary.typ").write_text(glossary_typ, encoding="utf-8")
    return maquette_typ, glossary_typ


def compile_typst() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    results = {}
    for source, output in [("maquette.typ", "maquette-review.pdf"), ("glossary.typ", "glossary-review.pdf")]:
        target = OUT / output
        completed = subprocess.run(["typst", "compile", "--root", str(EDITION), str(BASE / source), str(target)], cwd=BASE, text=True, capture_output=True)
        results[source] = {"returncode": completed.returncode, "stdout": completed.stdout, "stderr": completed.stderr, "pdf": str(target), "exists": target.exists()}
        if completed.returncode != 0:
            raise RuntimeError(f"Typst compilation failed for {source}: {completed.stderr}")
    return results


def inspect_pdfs() -> dict:
    import pymupdf
    result = {}
    mm = 72 / 25.4
    for filename in ["maquette-review.pdf", "glossary-review.pdf"]:
        path = OUT / filename
        doc = pymupdf.open(path)
        pages = []
        font_records = {}
        for number, pdf_page in enumerate(doc, start=1):
            rect = pdf_page.rect
            safe = pymupdf.Rect(3 * mm, 3 * mm, rect.width - 3 * mm, rect.height - 3 * mm)
            text = pdf_page.get_text()
            for font in pdf_page.get_fonts(full=True):
                xref, font_name = font[0], font[3]
                if xref not in font_records:
                    try:
                        extracted = doc.extract_font(xref)
                        font_records[xref] = {"name": font_name, "embedded": bool(extracted[3]), "bytes": len(extracted[3])}
                    except Exception:
                        font_records[xref] = {"name": font_name, "embedded": False, "bytes": 0}
            blocks = [block for block in pdf_page.get_text("blocks") if block[4].strip()]
            outside = []
            outside_safe = []
            for block in blocks:
                x0, y0, x1, y1 = block[:4]
                box = [round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)]
                if x0 < -0.5 or y0 < -0.5 or x1 > rect.width + 0.5 or y1 > rect.height + 0.5:
                    outside.append(box)
                block_rect = pymupdf.Rect(block[:4])
                if not safe.contains(block_rect):
                    outside_safe.append(box)
            overlaps = []
            for index, first in enumerate(blocks):
                first_rect = pymupdf.Rect(first[:4])
                for second in blocks[index + 1:]:
                    intersection = first_rect & pymupdf.Rect(second[:4])
                    if not intersection.is_empty and intersection.get_area() > 2:
                        overlaps.append({
                            "area_pt2": round(intersection.get_area(), 2),
                            "first": first[4].strip().replace("\n", " | ")[:100],
                            "second": second[4].strip().replace("\n", " | ")[:100],
                        })
            pages.append({
                "page": number,
                "width_mm": round(rect.width / mm, 2),
                "height_mm": round(rect.height / mm, 2),
                "text_characters": len(text),
                "text_blocks_outside_page": outside,
                "text_blocks_outside_safe_area": outside_safe,
                "text_block_overlaps": overlaps,
            })
        result[filename] = {
            "pages": len(doc),
            "page_sizes": sorted({(p["width_mm"], p["height_mm"]) for p in pages}),
            "pages_with_text_outside_page": [p["page"] for p in pages if p["text_blocks_outside_page"]],
            "pages_with_text_outside_safe_area": [p["page"] for p in pages if p["text_blocks_outside_safe_area"]],
            "pages_with_text_overlaps": [p["page"] for p in pages if p["text_block_overlaps"]],
            "fonts": list(font_records.values()),
            "all_fonts_embedded": bool(font_records) and all(font["embedded"] for font in font_records.values()),
            "details": pages,
        }
        doc.close()
    return result


def validate_number_notation(glossary: dict) -> dict:
    decimal_comma = re.compile(r"(?<!\d)\d+,\d{1,2}(?!\d)")
    space_thousands = re.compile(r"(?<!\d)\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)")
    errors = []

    def scan(value: str, label: str) -> None:
        if decimal_comma.search(value):
            errors.append(f"{label}: decimal comma")
        if space_thousands.search(value):
            errors.append(f"{label}: space-separated thousands")

    for term in glossary["terms"]:
        scan(term["en"], f"{term['id']} EN")
        scan(term["fr"], f"{term['id']} FR")
    for source in [BASE / "maquette.typ", BASE / "glossary.typ"]:
        for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), start=1):
            scan(line, f"{source.name}:{number}")
    # SVG path data contains commas and is not prose.  Check only SVG text nodes.
    for source in [SOROBAN_PATH, *sorted(MAScot_DIR.glob("*.svg"))]:
        root = ET.parse(source).getroot()
        for element in root.iter():
            if element.text:
                scan(element.text, f"{source.name} SVG text")
    return {"status": "PASS" if not errors else "FAIL", "errors": errors, "scope": "Glossary, generated Typst source, and SVG text nodes"}


def validate_glossary(document: dict, glossary: dict) -> dict:
    errors = []
    terms = glossary["terms"]
    ids = [term["id"] for term in terms]
    if len(ids) != len(set(ids)):
        errors.append("duplicate glossary IDs")
    for term in terms:
        if not term.get("en", "").strip() or not term.get("fr", "").strip():
            errors.append(f"{term.get('id')} lacks EN/FR")
        for language in ("en", "fr"):
            value = term[language]
            if re.search(r"(?<!\d)\d+,\d{1,2}(?!\d)", value):
                errors.append(f"{term['id']} uses a decimal comma in {language}")
    expected = set()
    for technique in document["technique_catalog"]:
        expected.add((technique["label_en"], technique["label_fr"]))
    for level in document["levels"]:
        for session in level["sessions"]:
            expected.add((session["math"]["notion_en"], session["math"]["notion_fr"]))
    actual = {(term["en"], term["fr"]) for term in terms}
    missing = sorted(expected - actual)
    if missing:
        errors.append(f"missing {len(missing)} progression pairs")
    return {"status": "PASS" if not errors else "FAIL", "errors": errors, "terms": len(terms), "progression_pairs_checked": len(expected), "lock_status": glossary["lock"]["status"]}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-compile", action="store_true", help="Generate sources/reports without invoking Typst")
    args = parser.parse_args()
    document = read_json(PROGRESSION)
    style = read_json(STYLE_PATH)
    mapping_route = document.get("subsequent_approvals", {}).get("curriculum_mapping_school_designed_route", {})
    mapping_route_approved = mapping_route.get("user_approved") is True
    gate4 = document.get("subsequent_approvals", {}).get("ce2_pilot_gate_4", {})
    gate4_approved = gate4.get("user_approved") is True
    pilot_visual_review = document.get("subsequent_approvals", {}).get("pilot_rendered_visual_review", {})
    pilot_visual_review_approved = pilot_visual_review.get("user_approved") is True
    institutional_visual_review = document.get("subsequent_approvals", {}).get("institutional_redesign_visual_review", INSTITUTIONAL_REVIEW_APPROVAL)
    institutional_visual_review_approved = institutional_visual_review.get("user_approved") is True and institutional_visual_review.get("selection") == "approve_visual_candidates"
    pilot_redesigned_visual_review = document.get("subsequent_approvals", {}).get("pilot_redesigned_visual_review", {})
    pilot_redesigned_visual_review_approved = pilot_redesigned_visual_review.get("user_approved") is True and pilot_redesigned_visual_review.get("selection") == "approve_visual_candidates"
    if mapping_route_approved and gate4_approved:
        current_status = "GATE_3_ROUTE_AND_L05_S02_GATE_4_REVIEW_APPROVED_PROMOTED_CANDIDATE_VISUAL_APPROVED_FINAL_REVIEW_PENDING" if institutional_visual_review_approved else "GATE_3_ROUTE_AND_L05_S02_GATE_4_REVIEW_APPROVED_PROMOTED_CANDIDATE_VISUAL_REVIEW_PENDING_FINAL_REVIEW_PENDING"
    elif mapping_route_approved:
        current_status = "GATE_3_AND_SCHOOL_DESIGN_ROUTES_APPROVED_CONTENT_AND_FINAL_REVIEW_PENDING"
    else:
        current_status = "GATE_3_APPROVED_MAPPING_AND_CONTENT_GATES_PENDING"
    if document.get("status") != "APPROVED_STRUCTURAL_DRAFT":
        raise SystemExit("Gate 3 maquette requires the approved structural progression draft")
    glossary = make_glossary(document, style)
    write_json(GLOSSARY_PATH, glossary)
    mascot_result = write_mascots()
    soroban_result = write_soroban()
    contrast_rows = make_contrast_rows(style)
    style_result = make_style_report(style, contrast_rows)
    write_json(COMMUN / "style-report.json", style_result)
    glossary_result = validate_glossary(document, glossary)
    build_typst(document, style, glossary, contrast_rows, soroban_result)
    notation_result = validate_number_notation(glossary)
    compile_result = {"status": "NOT_RUN"}
    pdf_result = {"status": "NOT_RUN"}
    if not args.skip_compile:
        compile_result = compile_typst()
        compile_result["status"] = "PASS"
        pdf_result = inspect_pdfs()
        pdf_result["status"] = "PASS" if all(
            not item["pages_with_text_outside_page"]
            and not item["pages_with_text_outside_safe_area"]
            and not item["pages_with_text_overlaps"]
            and item["all_fonts_embedded"]
            for item in pdf_result.values()
        ) else "FAIL"
    report = {
        "schema_version": "1.0",
        "date": DATE,
        "status": current_status if GATE_3_USER_APPROVED else "GATE_3_DRAFT_PENDING_USER_REVIEW",
        "gate_2_approval": document["approval"],
        "gate_3_approval": {
            "status": "approved_2027-01-01" if GATE_3_USER_APPROVED else "pending",
            "user_approved": GATE_3_USER_APPROVED,
            "approved_at": DATE if GATE_3_USER_APPROVED else None,
            "scope": GATE_3_SCOPE,
        },
        "mapping_route_approval": mapping_route,
        "gate_4_approval": gate4,
        "pilot_visual_review_approval": pilot_visual_review,
        "institutional_redesign_visual_review_approval": institutional_visual_review,
        "scope": "Review maquette plus the separately approved L05-S02 review package. The school-designed mapping route is not official curriculum certification. Only L05-S02 exercises/dictation/answer keys/teacher scripts are generated; the historical pre-redesign pilot PDFs have rendered-visual approval, the original approve_all_four decision is preserved as history, and the later approve_visual_candidates decision plus the promote selection cover the four promoted candidate PDFs for their current hashes. Final print, grayscale/crop/bleed certification, other sessions, final covers/books, audio, and print-ready books remain pending or unauthorized.",
        "pilot_review": {
            "session_id": "L05-S02",
            "student_pdf": "review/ce2-pilot-student-review.pdf",
            "teacher_pdf": "review/ce2-pilot-teacher-review.pdf",
            "validation": "commun/pilot/ce2-pilot-validation.json",
            "status": "GENERATED_SIMULATOR_VERIFIED_REDESIGN_REVIEW_APPROVED_FINAL_PRINT_PENDING" if gate4_approved and pilot_redesigned_visual_review_approved else "GENERATED_SIMULATOR_VERIFIED_REDESIGN_REVIEW_PENDING_FINAL_PRINT_PENDING" if gate4_approved else "NOT_GENERATED",
            "visual_review": pilot_redesigned_visual_review if pilot_redesigned_visual_review_approved else {"status": "PENDING_REDESIGNED_VERSION", "user_approved": False},
            "historical_visual_review": pilot_visual_review,
            "final_print_review": "PENDING",
        },
        "deliverables": {
            "typst_sources": ["commun/maquette/maquette.typ", "commun/maquette/glossary.typ"],
            "pdf_outputs": ["review/maquette-review.pdf", "review/glossary-review.pdf"] if not args.skip_compile else [],
            "cover_designs": len(document["levels"]) * 2,
            "cover_front_back_pages": len(document["levels"]) * 4,
            "glossary_terms": len(glossary["terms"]),
            "mascot_scenes": mascot_result,
        },
        "checks": {
            "typst_compile": compile_result,
            "pdf_page_bounds": pdf_result,
            "soroban": soroban_result,
            "glossary": glossary_result,
            "number_notation": notation_result,
            "contrast": style_result,
        },
        "acceptance_checklist": [
            {"item": "Working Oak green confirmed by user item 2", "status": "PASS_WITH_SCOPE", "evidence": "#008968; exact CSS declaration remains uncertified"},
            {"item": "Used text/background colour pairs meet 4.5:1", "status": "PASS" if style_result["all_used_pairs_pass"] else "FAIL", "evidence": "style-report.json; institutional redesign visual review approved; rendered grayscale/final print review pending"},
            {"item": "Raw #008968 on white is not used for small text", "status": "PASS", "evidence": f"diagnostic ratio {contrast(style['oak_green'], style['paper']):.2f}:1; accessible French text is {style['french_text']}"},
            {"item": "Titles use dark ink on light paper for grayscale legibility", "status": "PASS_PROGRAMMATIC", "evidence": "style-report.json; institutional redesign visual review approved; grayscale/final print review pending"},
            {"item": "Ten levels have student and teacher front/back cover designs", "status": "GENERATED", "evidence": "40 review pages; not final covers"},
            {"item": "PDF text stays inside the page and bleed-safe area without text-block overlaps", "status": pdf_result.get("status", "NOT_RUN"), "evidence": "maquette-report.json pdf_page_bounds; programmatic check, not visual approval"},
            {"item": "Review PDFs embed their fonts", "status": "PASS" if pdf_result.get("maquette-review.pdf", {}).get("all_fonts_embedded") and pdf_result.get("glossary-review.pdf", {}).get("all_fonts_embedded") else "NOT_RUN", "evidence": "maquette-report.json pdf_page_bounds fonts; final print/PDF/X review still pending"},
            {"item": "Soroban is exactly 1:4 on every rod", "status": soroban_result["status"], "evidence": "soroban-validation.json"},
            {"item": "Mascot is original vector code and reused across scenes", "status": "GENERATED", "evidence": "commun/mascots/*.svg; institutional redesign visual review approved; final print review pending"},
            {"item": "Glossary covers all progression math and technique pairs", "status": glossary_result["status"], "evidence": "glossary.json and glossary-validation result in this report"},
            {"item": "English decimal-point and thousands-comma notation is used in both languages", "status": notation_result["status"], "evidence": "maquette-report.json number_notation; generated Typst, glossary, and SVG text scanned"},
            {"item": "Logos copied unchanged and placed by width only", "status": "PASS_SOURCE_HASHES", "evidence": "brand-report.json; institutional redesign visual review approved; final placed-logo/print certification pending"},
            {"item": "Collection name and bilingual designer credit present", "status": "PASS_SOURCE_CHECK", "evidence": "maquette.typ; institutional redesign visual review approved; final print review pending"},
            {"item": "Glossary locked", "status": "LOCKED_BY_USER" if GATE_3_USER_APPROVED else "PENDING_USER_APPROVAL", "evidence": "glossary.json lock.status"},
            {"item": "User maquette approval", "status": "APPROVED_2027-01-01" if GATE_3_USER_APPROVED else "PENDING_USER_REVIEW", "evidence": "Gate 3 user decision; institutional redesign visual review approved separately; final print/PDF review remains separate"},
            {"item": "L05-S02 pre-redesign two-PDF rendered visual review", "status": "APPROVED_HISTORICAL_PRE_REDESIGN_2027-01-01" if pilot_visual_review_approved else "PENDING", "evidence": "Historical pilot-only decision; by itself it does not approve the institutional redesign, maquette, or final print; the separate four-PDF decision is recorded below"},
            {"item": "Institutional redesign visual review of all four promoted candidate PDFs", "status": "APPROVED_VISUAL_ONLY_2027-01-01" if institutional_visual_review_approved else "PENDING", "evidence": "User decision approve_visual_candidates for the promoted student, teacher, maquette, and glossary PDFs; previous approve_all_four original decision preserved in metadata; not final print or books"},
            {"item": "Final grayscale, crop/bleed, and print/PDF review of every maquette page", "status": "PENDING_FINAL_PRINT_PDF_REVIEW", "evidence": "Four promoted candidate PDFs visually approved and promoted; grayscale, crop/bleed, and final print certification remain pending"},
            {"item": "Disclosed school-designed mapping route, including CM2 primary and MYP optional challenge", "status": "APPROVED_2027-01-01" if mapping_route_approved else "PENDING", "evidence": "progression.json subsequent_approvals.curriculum_mapping_school_designed_route; not official certification"},
            {"item": "Current official curriculum certification and official CM2/MYP 1 age/content equivalence", "status": "PENDING", "evidence": "progression.json mapping_gaps; public sources remain limited"},
            {"item": "CE2/Gate 4 pilot review approval and generated content", "status": "APPROVED_L05_S02_REVIEW_ONLY_2027-01-01" if gate4_approved else "PENDING", "evidence": "L05-S02 only; see pilot/ce2-pilot-validation.json; other sessions and final deliverables remain separate"},
        ],
        "next_gate": "Complete final grayscale, crop/bleed, and print/PDF review. The historical pre-redesign approval and original approve_all_four decision are preserved separately; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs for their current hashes. The promoted PDFs retain candidate/pending internal labels; any further replacement requires revalidation and fresh visual approval. Do not generate final books/covers, other sessions, audio, or print-ready PDFs without separate approval; official curriculum certification remains pending.",
    }
    write_json(REPORT_PATH, report)
    lines = [
        "# Gate 3 maquette — review draft",
        "",
        f"**Status:** `{report['status']}`",
        "",
        f"Gate 2 structural approval, Gate 3 maquette/glossary approval, the disclosed school-designed mapping route, and the narrow L05-S02 CE2/Gate 4 review-content approval were recorded on 2027-01-01. {'The historical pre-redesign approval and original approve_all_four decision are preserved separately; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs for their current hashes.' if pilot_visual_review_approved and institutional_visual_review_approved else 'The L05-S02 rendered visual review status must be reconciled.'} The promoted PDFs retain candidate/pending internal labels; any further replacement requires revalidation and fresh visual approval. The glossary is locked for pilot preparation. Final print, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending. This is not a certified curriculum, approval of other sessions, or a print-ready book.",
        "",
        "## Review files",
        "",
        "- `review/maquette-review.pdf` — 40 front/back cover designs for 10 student books and 10 teacher manuals, plus style, contrast, soroban, and mascot references.",
        "- `review/glossary-review.pdf` — full review glossary derived from the progression.",
        "- `commun/glossary.json` — machine-readable glossary; locked by user approval on 2027-01-01 for pilot preparation.",
        "- `commun/style-report.json` — measured colour pairs and the raw-green diagnostic.",
        "- `commun/soroban-validation.json` — independent SVG bead-count/state check.",
        "- `review/ce2-pilot-student-review.pdf` and `review/ce2-pilot-teacher-review.pdf` — L05-S02 review artifacts only; see `commun/pilot/ce2-pilot-validation.json`.",
        "- `review/ce2-pilot-visual-review-approval.md` — historical pre-redesign approval, the original approve_all_four decision preserved as history, and the later approve_visual_candidates decision plus the promote selection for all four promoted candidate PDFs; final print remains pending.",
        "",
        "## Important accessibility finding",
        "",
        f"The working Oak green **{style['oak_green']}** on paper measures **{contrast(style['oak_green'], style['paper']):.2f}:1**, below 4.5:1. It is retained only as a decorative accent. French body text uses **{style['french_text']}**, and white text on dark green **{style['oak_dark']}** is used where needed.",
        "",
        "## Acceptance checklist",
        "",
    ]
    for item in report["acceptance_checklist"]:
        lines.append(f"- [{ 'x' if item['status'].startswith(('PASS', 'GENERATED', 'LOCKED', 'APPROVED')) else ' ' }] **{item['item']}** — `{item['status']}`. {item['evidence']}")
    lines += [
        "",
        "## Explicitly not done",
        "",
        "Only the L05-S02 review exercises, dictation scripts, simulator-verified answers/rubrics, intermediate states, and teacher scripts have been generated. No other CE2 session, assessment key, final cover, finished book, audio, or print-ready PDF has been generated. The historical pre-redesign approval and original approve_all_four decision are preserved separately; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs for their current hashes. The promoted PDFs retain candidate/pending internal labels; any further replacement requires revalidation and fresh visual approval. Official curriculum certification/age equivalence, final print, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending.",
        "",
    ]
    REPORT_MD_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"status": report["status"], "cover_designs": report["deliverables"]["cover_designs"], "glossary_terms": len(glossary["terms"]), "soroban": soroban_result["status"], "glossary_check": glossary_result["status"], "number_notation": notation_result["status"], "contrast_used_pairs": style_result["all_used_pairs_pass"], "compile": compile_result.get("status"), "pdf_bounds": pdf_result.get("status")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
