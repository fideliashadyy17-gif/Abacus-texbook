#!/usr/bin/env python3
"""Build the approved CE2 L05-S02 review pilot.

This creates original review content and Typst sources. It does not create final
covers, finished books, audio, or print-ready PDFs. All arithmetic and bead states
come from soroban_simulator.py and are checked again by validate_ce2_pilot.py.
"""
from __future__ import annotations

import argparse
from decimal import Decimal
import hashlib
import html
import json
from pathlib import Path
import subprocess
import sys

from soroban_simulator import (
    Soroban,
    decimal_places,
    format_number,
    parse_number,
    simulate_multiplication,
    validate_simulation,
)

BASE = Path(__file__).resolve().parent
COMMUN = BASE.parent
EDITION = COMMUN.parent
REVIEW = EDITION / "review"
PROGRESSION = COMMUN / "progression.json"
GLOSSARY = COMMUN / "glossary.json"
STATES = BASE / "states"
if str(COMMUN) not in sys.path:
    sys.path.insert(0, str(COMMUN))
from review_design import (  # noqa: E402
    DARK as DESIGN_DARK,
    GOLD as DESIGN_GOLD,
    GREEN as DESIGN_GREEN,
    INK as DESIGN_INK,
    LIGHT as DESIGN_LIGHT,
    LINE as DESIGN_LINE,
    PAPER as DESIGN_PAPER,
    WHITE as DESIGN_WHITE,
    card as design_card,
    color as design_color,
    linebreak as design_lb,
    parbreak as design_pb,
    paragraph as design_paragraph,
    text as design_text,
)
DATE = "2027-01-01"
SESSION_ID = "L05-S02"
STATUS = "GATE_4_PILOT_REVIEW_GENERATED_PROMOTED_CANDIDATE_REVIEW_APPROVED_PRINT_PENDING"
VISUAL_REVIEW_APPROVAL = {
    "status": "approved_rendered_visual_review_2027-01-01",
    "user_approved": True,
    "approved_at": DATE,
    "decision": "approve_visual_review",
    "session_id": SESSION_ID,
    "scope": "Historical rendered visual review of the pre-redesign L05-S02 student and teacher review PDFs only. Final print approval, the maquette's own final print/PDF review, final covers/books, audio, other sessions, and official curriculum certification remain pending or unauthorized; the later institutional redesign visual decision is recorded separately.",
    "final_print_approval": False,
    "final_covers_books_audio_and_other_sessions_approved": False,
    "review_artifacts": [
        "review/ce2-pilot-student-review.pdf",
        "review/ce2-pilot-teacher-review.pdf",
    ],
    "applies_to": "pre_redesign_review_PDFs",
}

# Bind each visual decision to exact approved PDF bytes. The original pilot
# decision is preserved below; the current approval covers the promoted candidates.
PREVIOUS_APPROVED_PILOT_ARTIFACT_SHA256 = {
    "review/ce2-pilot-student-review.pdf": "30a3ae571ff826be754097f7d29e6ec3be69874a2f7090d23a01acbbb6f84308",
    "review/ce2-pilot-teacher-review.pdf": "3f636250e68ee02b5f7fad11dd1571c97b813e2a1b7552175cdb98e87aa15442",
}
APPROVED_PILOT_ARTIFACT_SHA256 = {
    "review/ce2-pilot-student-review.pdf": "b08776b648951d58a1558cc54df6c973a807aba5236b7848841fe01c1e4ba8a9",
    "review/ce2-pilot-teacher-review.pdf": "4f59362d9e6a2a8c7928674dac3175c1e2b22d974e97e38d3fc094d29b33b6d0",
}
REDESIGN_REVIEW_APPROVAL = {
    "status": "approved_promoted_candidate_visual_review_2027-01-01",
    "user_approved": True,
    "approved_at": DATE,
    "decision": "approve_visual_review",
    "selection": "approve_visual_candidates",
    "promotion_decision": "promote",
    "session_id": SESSION_ID,
    "scope": "Visual review approved for the two promoted status-label candidate L05-S02 pilot PDFs. The earlier approve_all_four decision for the original four PDFs is preserved in previous_visual_review. Final print, final books/covers, audio, other sessions, and official curriculum certification remain pending or unauthorized.",
    "final_print_approval": False,
    "final_covers_books_audio_and_other_sessions_approved": False,
    "review_artifacts": [
        "review/ce2-pilot-student-review.pdf",
        "review/ce2-pilot-teacher-review.pdf",
    ],
    "approved_artifact_sha256": dict(APPROVED_PILOT_ARTIFACT_SHA256),
    "previous_visual_review": {
        "status": "superseded_original_institutional_redesign_visual_review_2027-01-01",
        "user_approved": True,
        "approved_at": DATE,
        "decision": "approve_visual_review",
        "selection": "approve_all_four",
        "session_id": SESSION_ID,
        "review_artifacts": [
            "review/ce2-pilot-student-review.pdf",
            "review/ce2-pilot-teacher-review.pdf",
        ],
        "approved_artifact_sha256": dict(PREVIOUS_APPROVED_PILOT_ARTIFACT_SHA256),
        "applies_to": "superseded_original_institutional_redesign_pilot_review_PDFs",
        "superseded_by": "pilot_redesigned_visual_review",
    },
    "applies_to": "institutional_redesign_pilot_review_PDFs",
    "approval_binding": "Visual approval applies only to the listed current PDF SHA-256 values. The promoted PDFs retain candidate/pending internal labels because the exact candidate bytes were approved; canonical metadata records the external decision. Any replacement requires revalidation and fresh visual approval.",
    "historical_decision": "approve_visual_review",
}

CORE_SPECS = [
    {
        "suffix": "E01", "left": "12", "right": "2", "technique": "multi_digit_multiplication", "kind": "review",
        "prompt_en": "12 × 2 = ?", "prompt_fr": "12 × 2 = ?",
        "instruction_en": "Review multi-digit multiplication: scale the integers, add 12 twice, and check the bead states.",
        "instruction_fr": "Réviser la multiplication sur plusieurs chiffres : transformer en entiers, additionner 12 deux fois et vérifier les états des billes.",
    },
    {
        "suffix": "E02", "left": "1.2", "right": "2", "technique": "decimal_multiplication", "kind": "new",
        "prompt_en": "1.2 × 2 = ?", "prompt_fr": "1.2 × 2 = ?",
        "instruction_en": "Scale 1.2 to 12, add 12 twice, then place one decimal digit.",
        "instruction_fr": "Transformer 1.2 en 12, additionner 12 deux fois, puis placer le point décimal après un chiffre.",
    },
    {
        "suffix": "E03", "left": "2.5", "right": "3", "technique": "decimal_multiplication", "kind": "new",
        "prompt_en": "2.5 × 3 = ?", "prompt_fr": "2.5 × 3 = ?",
        "instruction_en": "Scale 2.5 to 25, add 25 three times, then place one decimal digit.",
        "instruction_fr": "Transformer 2.5 en 25, additionner 25 trois fois, puis placer le point décimal après un chiffre.",
    },
    {
        "suffix": "E04", "left": "1.25", "right": "4", "technique": "decimal_multiplication", "kind": "new",
        "prompt_en": "1.25 × 4 = ?", "prompt_fr": "1.25 × 4 = ?",
        "instruction_en": "Scale 1.25 to 125, add 125 four times, then place two decimal digits. Watch the carries.",
        "instruction_fr": "Transformer 1.25 en 125, additionner 125 quatre fois, puis placer le point décimal après deux chiffres. Surveiller les retenues.",
    },
    {
        "suffix": "E05", "left": "0.6", "right": "5", "technique": "decimal_multiplication", "kind": "new",
        "prompt_en": "0.6 × 5 = ?", "prompt_fr": "0.6 × 5 = ?",
        "instruction_en": "Scale 0.6 to 6, add 6 five times, then place one decimal digit.",
        "instruction_fr": "Transformer 0.6 en 6, additionner 6 cinq fois, puis placer le point décimal après un chiffre.",
    },
    {
        "suffix": "E06", "left": "1.2", "right": "0.5", "technique": "decimal_multiplication", "kind": "new",
        "prompt_en": "1.2 × 0.5 = ?", "prompt_fr": "1.2 × 0.5 = ?",
        "instruction_en": "Scale the factors to 12 and 5, add 12 five times, then place two decimal digits.",
        "instruction_fr": "Transformer les facteurs en 12 et 5, additionner 12 cinq fois, puis placer le point décimal après deux chiffres.",
    },
]

HOME_SPECS = [
    ("H01", "3.2", "2"), ("H02", "1.5", "2"), ("H03", "2.4", "3"),
    ("H04", "0.8", "5"), ("H05", "1.1", "4"), ("H06", "2.2", "0.5"),
]

DICTATION_WORDS = [
    ("Twelve times two.", "Douze fois deux.", "twenty-four", "vingt-quatre"),
    ("One point two times two.", "Un point deux fois deux.", "two point four", "deux point quatre"),
    ("Two point five times three.", "Deux point cinq fois trois.", "seven point five", "sept point cinq"),
    ("One point two five times four.", "Un point deux cinq fois quatre.", "five point zero zero", "cinq point zéro zéro"),
    ("Zero point six times five.", "Zéro point six fois cinq.", "three point zero", "trois point zéro"),
    ("One point two times zero point five.", "Un point deux fois zéro point cinq.", "zero point six zero", "zéro point six zéro"),
]


def pair(en: str, fr: str) -> dict[str, str]:
    return {"en": en, "fr": fr}


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def typ_text(value: str, size: float = 10, fill: str = "10231F", weight: str | None = None) -> str:
    options = [f"size: {size:g}pt", f'fill: rgb("{fill}")']
    if weight:
        options.append(f'weight: "{weight}"')
    return f"#text({', '.join(options)}, {json.dumps(str(value), ensure_ascii=False)})"


def LB() -> str:
    return "#linebreak()"


def PB() -> str:
    return "#parbreak()"


def typ_paragraph(value: str, size: float = 10, fill: str = "10231F", weight: str | None = None) -> str:
    return typ_text(value, size, fill, weight) + PB()


def point_label(points: int) -> str:
    return f"{points} pt" if points == 1 else f"{points} pts"


def premium_page_setup(label: str, footer_label: str) -> str:
    header = (
        design_text("MERIDIAN · OAK INTERNATIONAL SCHOOL", 7.5, DESIGN_DARK, "bold")
        + " #h(1fr) "
        + design_text(label, 7.5, DESIGN_GREEN, "bold")
    )
    footer = (
        f'#v(-5mm) #line(length: 100%, stroke: 0.5pt + {design_color(DESIGN_LINE)}) #v(1.5mm) '
        + design_text(footer_label, 7.5, DESIGN_GREEN)
        + " #h(1fr) #counter(page).display()"
    )
    return (
        f'#set page(width: 210mm, height: 297mm, margin: 15mm, fill: {design_color(DESIGN_PAPER)}, '
        f'header: [{header}], footer: [{footer}])\n'
        f'#set text(font: "DejaVu Sans", size: 9.5pt, fill: {design_color(DESIGN_INK)})\n'
        '#set par(leading: 1.1em)\n'
    )


def premium_heading(title_en: str, title_fr: str, kicker: str = "REVIEW SECTION") -> str:
    body = (
        design_text(kicker, 8, DESIGN_GREEN, "bold") + design_lb()
        + design_text(title_en, 17, DESIGN_INK, "bold", "DejaVu Serif") + design_lb()
        + design_text(title_fr, 13, DESIGN_GREEN, font="DejaVu Serif") + design_pb()
    )
    return design_card(body)


def premium_cover(title_en: str, title_fr: str, subtitle: str) -> str:
    hero = (
        design_text("MERIDIAN · EDITION 2027–2028", 9, DESIGN_WHITE, "bold") + design_lb()
        + design_text(title_en, 23, DESIGN_WHITE, "bold", "DejaVu Serif") + design_lb()
        + design_text(title_fr, 16, DESIGN_WHITE, font="DejaVu Serif") + design_pb()
        + design_text(subtitle, 9, DESIGN_WHITE, "bold")
    )
    details = (
        design_text("OAK INTERNATIONAL SCHOOL × AICB", 9, DESIGN_DARK, "bold") + design_lb()
        + design_text("REVIEW ONLY · NOT FOR PRINT / RÉVISION SEULEMENT · NE PAS IMPRIMER", 9, DESIGN_GREEN, "bold") + design_pb()
        + design_text("L05-S02 · Decimal multiplication / Multiplication de nombres décimaux", 10, DESIGN_INK)
    )
    return design_card(hero, fill=DESIGN_DARK, stroke=DESIGN_DARK, inset=6) + " #v(5mm) " + design_card(details)


def premium_answer_box(label: str) -> str:
    return design_card(design_text(label, 11, DESIGN_INK, "bold"), fill="FFFFFF", inset=4)


def working_area() -> str:
    rules = "".join(
        f'#line(length: 100%, stroke: 0.5pt + {design_color(DESIGN_LINE)}) #v(9mm)'
        for _ in range(3)
    )
    body = (
        design_text("Show your working / Montrez votre méthode", 10, DESIGN_DARK, "bold")
        + " #v(5mm) " + rules
    )
    return (
        f'#block(width: 100%, height: 58mm, fill: {design_color("FFFFFF")}, '
        f'stroke: 0.6pt + {design_color(DESIGN_LINE)}, inset: 4mm, radius: 2mm)[{body}]'
    )


def svg_text(value: str, x: float, y: float, size: int = 16, fill: str = "10231F", weight: str = "normal", anchor: str = "start") -> str:
    return f'<text x="{x:g}" y="{y:g}" font-family="DejaVu Sans" font-size="{size}" font-weight="{weight}" fill="#{fill}" text-anchor="{anchor}">{html.escape(str(value))}</text>'


def render_state_svg(states: list[dict], title: str, path: Path, single: bool = False) -> None:
    """Render inspectable 1:4 vector states without raster imagery.

    Teacher states use a two-column grid so each bead remains large enough to
    see in an A4 review PDF.  The single blank student diagram uses a wider
    cell.  Numeric data attributes remain unchanged for independent replay.
    """
    columns = 1 if single else 2
    cell_width = 600 if single else 500
    cell_height = 300 if single else 220
    width = cell_width * columns
    header = 50 if single else 60
    rows = (len(states) + columns - 1) // columns
    height = header + rows * cell_height + 10
    rod_positions = [60 + i * 120 for i in range(5)] if single else [90 + i * 85 for i in range(5)]
    spacing = rod_positions[1] - rod_positions[0]
    bar_y = 80 if single else 72
    rod_top = 45 if single else 40
    rod_bottom = 265 if single else 190
    upper_away = 50 if single else 45
    upper_toward = 65 if single else 60
    lower_start = 110 if single else 96
    lower_step = 30 if single else 24
    lower_bottom = 250 if single else 180
    label_y = 290 if single else 207
    marker_y = 265 if single else 190
    bead_radius = 12 if single else 10
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<title>Original 1:4 soroban review states</title>',
        '<desc>One upper bead and four lower beads per rod. Active beads are toward the bar; inactive beads are away. The gold dot is the decimal marker, not a bead.</desc>',
        '<rect width="100%" height="100%" fill="#FFFDF8"/>',
        svg_text(title, 20, 23, 18 if single else 20, "10231F", "bold"),
        svg_text("Upper bead: 5 toward bar. Lower beads: 1 each toward bar. Gold dot: decimal point.", 20, 43, 13, "006B50"),
    ]
    for state_index, state in enumerate(states):
        column = state_index % columns
        row = state_index // columns
        offset_x = column * cell_width
        offset_y = header + row * cell_height
        digits = state["digits"]
        decimal_index = state["decimal_index"]
        state_attrs = f'data-state-index="{state_index}" data-digits="{"".join(map(str, digits))}" data-decimal-index="{decimal_index}"'
        parts.append(f'<g {state_attrs} transform="translate({offset_x} {offset_y})">')
        label = state.get("short_label", state.get("label", state.get("kind", "state")))
        parts.append(svg_text(label, 20, 18, 18 if single else 14, "10231F", "bold"))
        parts.append(svg_text(f"Value: {state.get('value', '')}", 20, 36, 18 if single else 14, "006B50"))
        for rod_index, digit in enumerate(digits):
            x = rod_positions[rod_index]
            upper, lower = (1 if digit >= 5 else 0, digit % 5)
            parts.append(f'<g data-rod="{rod_index + 1}" data-digit="{digit}">')
            parts.append(f'<line x1="{x}" y1="{rod_top}" x2="{x}" y2="{rod_bottom}" stroke="#52645F" stroke-width="3"/>')
            parts.append(f'<line x1="{x - 28}" y1="{bar_y}" x2="{x + 28}" y2="{bar_y}" stroke="#10231F" stroke-width="4"/>')
            upper_y = upper_toward if upper else upper_away
            upper_position = "toward_bar" if upper else "away_from_bar"
            upper_fill = "#006B50" if upper else "#D8E2DC"
            parts.append(
                f'<circle class="bead upper" data-bead-type="upper" data-bead-index="1" '
                f'data-position="{upper_position}" data-active="{upper}" cx="{x}" cy="{upper_y}" r="{bead_radius}" '
                f'fill="{upper_fill}" stroke="#10231F" stroke-width="0.8"/>'
            )
            inactive_count = 4 - lower
            for bead in range(4):
                active = bead < lower
                if active:
                    cy = lower_start + bead * lower_step
                    position = "toward_bar"
                else:
                    inactive_index = bead - lower
                    cy = lower_bottom - (inactive_count - 1 - inactive_index) * lower_step
                    position = "away_from_bar"
                lower_fill = "#00513E" if active else "#D8E2DC"
                parts.append(
                    f'<circle class="bead lower" data-bead-type="lower" data-bead-index="{bead + 1}" '
                    f'data-position="{position}" data-active="{1 if active else 0}" cx="{x}" cy="{cy}" r="{bead_radius}" '
                    f'fill="{lower_fill}" stroke="#10231F" stroke-width="0.8"/>'
                )
            parts.append(svg_text(f"R{rod_index + 1}: {digit}", x, label_y, 15 if single else 13, "10231F", "normal", "middle"))
            parts.append('</g>')
        marker_x = rod_positions[0] + (decimal_index - 0.5) * spacing
        # A decimal point after the last rod must remain inside the SVG cell.
        marker_x = min(max(marker_x, 12), cell_width - 12)
        marker_radius = 5 if single else 4
        parts.append(f'<circle class="decimal-marker" cx="{marker_x}" cy="{marker_y}" r="{marker_radius}" fill="#A66A00"/>')
        parts.append('</g>')
    parts.append('</svg>')
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def visual_states(simulation: dict) -> list[dict]:
    states = [simulation["initial_state"]]
    for step in simulation["addition_steps"]:
        state = dict(step["state"])
        state["short_label"] = f"+ {step['addend']} -> running {step['running_total']}"
        states.append(state)
    carry = next((column for column in simulation["column_states"] if column.get("carry")), None)
    if carry:
        carry = dict(carry)
        carry["short_label"] = f"Carry audit — column {carry['column']} (total {carry['column_total']}; intermediate)"
        # This is an audit snapshot, not an additional repeated-addition step.
        states.append(carry)
    final = dict(simulation["final_state"])
    final["short_label"] = (
        f"No decimal shift -> {final['value']}" if simulation["decimal_places"] == 0
        else f"Decimal placement -> {final['value']}"
    )
    states.append(final)
    return states


def make_working(simulation: dict) -> tuple[str, str]:
    left_integer = simulation["left_integer"]
    running = 0
    steps = []
    for step in simulation["addition_steps"]:
        previous = running
        running += left_integer
        steps.append(f"{previous} + {left_integer} = {running}")
    integer_product = simulation["integer_product"]
    places = simulation["decimal_places"]
    expected = simulation["expected"]
    en = "Repeated addition: " + "; ".join(steps) + f". Integer product = {integer_product}. "
    fr = "Addition répétitive : " + "; ".join(steps) + f". Produit entier = {integer_product}. "
    if places:
        en += f"Move the decimal point {places} place{'s' if places != 1 else ''} left: {expected}."
        fr += f"Déplacer le point décimal de {places} chiffre{'s' if places != 1 else ''} vers la gauche : {expected}."
    else:
        en += f"No decimal shift is needed: {expected}."
        fr += f"Aucun déplacement du point décimal n’est nécessaire : {expected}."
    return en, fr


def make_rubric(total_points: int, home: bool = False) -> list[dict]:
    if home:
        criteria = [
            ("Correct product and decimal placement", "Produit et placement décimal corrects", 1),
            ("Working and bead/decimal explanation shown", "Méthode et explication des billes/décimales montrées", 1),
        ]
    elif total_points == 5:
        criteria = [
            ("Correct scaled-integer product", "Produit entier correctement calculé", 2),
            ("Correct decimal placement", "Placement correct du point décimal", 1),
            ("Valid 1:4 bead state and finger sequence", "État 1:4 et séquence de doigts valides", 1),
            ("English number notation in both languages", "Notation décimale anglaise dans les deux langues", 1),
        ]
    else:
        criteria = [("Correct product and decimal placement", "Produit et placement décimal corrects", total_points)]
    if sum(item[2] for item in criteria) != total_points:
        raise ValueError("Rubric points do not add up to the declared total")
    return [pair(en, fr) | {"points": points} for en, fr, points in criteria]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skip-compile", action="store_true", help="Write review sources without compiling PDFs")
    args = parser.parse_args()
    STATES.mkdir(parents=True, exist_ok=True)
    REVIEW.mkdir(parents=True, exist_ok=True)
    progression = read_json(PROGRESSION)
    glossary = read_json(GLOSSARY)
    level = next(item for item in progression["levels"] if item["code"] == "G4")
    session = next(item for item in level["sessions"] if item["id"] == SESSION_ID)
    catalog = {item["id"]: item for item in progression["technique_catalog"]}
    # Techniques introduced before this session, plus the new technique introduced
    # in this session itself. This is a prerequisite check, not a new syllabus claim.
    introduced: set[str] = set()
    for candidate_level in progression["levels"]:
        for candidate in candidate_level["sessions"]:
            if (candidate_level["number"], candidate["session"]) < (level["number"], session["session"]):
                new = candidate["abacus"].get("new_technique")
                if new:
                    introduced.add(new)
    if session["abacus"].get("new_technique"):
        introduced.add(session["abacus"]["new_technique"])
    allowed = set(session["abacus"]["techniques_allowed"])
    max_value = session["abacus"]["number_bounds"]["max"]
    max_places = session["abacus"]["number_bounds"]["decimal_places_max"]
    min_rods = session["abacus"]["rod_count"]["min"]
    max_rods = session["abacus"]["rod_count"]["max"]

    def make_exercise(spec: dict, home: bool = False) -> dict:
        suffix = spec["suffix"]
        exercise_id = f"{SESSION_ID}-{'H' if home else 'E'}{suffix[1:]}" if home else f"{SESSION_ID}-{suffix}"
        technique = spec.get("technique", "decimal_multiplication")
        if technique not in allowed:
            raise ValueError(f"{exercise_id} uses technique {technique}, not allowed by the session")
        required = [technique, *catalog[technique]["prerequisites"]]
        missing = [item for item in required if item not in introduced]
        if missing:
            raise ValueError(f"{exercise_id} has untaught prerequisites: {missing}")
        simulation = simulate_multiplication(spec["left"], spec["right"], technique)
        validation = validate_simulation(
            simulation, max_value=max_value, max_decimal_places=max_places,
            min_rods=min_rods, max_rods=max_rods,
        )
        if validation["status"] != "PASS":
            raise ValueError(f"{exercise_id} simulation failed: {validation['errors']}")
        for operand in (spec["left"], spec["right"], simulation["expected"]):
            if abs(parse_number(operand)) > max_value or decimal_places(operand) > max_places:
                raise ValueError(f"{exercise_id} exceeds session number/decimal bounds: {operand}")
        working_en, working_fr = make_working(simulation)
        points = 2 if home else 5
        if home:
            prompt_en = f"{spec['left']} × {spec['right']} = ?"
            prompt_fr = prompt_en
            instruction_en = "Home practice: use the same integer-scaling routine. Show your working; this is outside the 45-minute session."
            instruction_fr = "Entraînement maison : utiliser la même routine de transformation en entiers. Montrer la méthode ; ce travail est en dehors des 45 minutes."
        else:
            prompt_en, prompt_fr = spec["prompt_en"], spec["prompt_fr"]
            instruction_en, instruction_fr = spec["instruction_en"], spec["instruction_fr"]
        exercise = {
            "id": exercise_id,
            "session_id": SESSION_ID,
            "kind": "home_practice" if home else spec["kind"],
            "technique": technique,
            "technique_label": pair(catalog[technique]["label_en"], catalog[technique]["label_fr"]),
            "prerequisite_check": {
                "status": "PASS",
                "required_techniques": required,
                "supporting_prerequisites": [pair(catalog[item]["label_en"], catalog[item]["label_fr"]) for item in catalog[technique]["prerequisites"]],
                "introduced_before_or_in_session": sorted(introduced),
            },
            "prompt": pair(prompt_en, prompt_fr),
            "instruction": pair(instruction_en, instruction_fr),
            "operands": {"left": spec["left"], "right": spec["right"]},
            "simulation": simulation,
            "simulation_validation": validation,
            "answer": {
                "value": simulation["expected"],
                "numeric_value": simulation["expected_numeric"],
                "working": pair(working_en, working_fr),
                "rubric": make_rubric(points, home=home),
                "status": "simulator_verified_review_not_externally_certified",
            },
            "content_status": "generated_simulator_verified_review_not_final",
        }
        if not home:
            exercise["state_svg"] = f"states/{exercise_id}.svg"
            render_state_svg(visual_states(simulation), f"{exercise_id} — teacher review states", STATES / f"{exercise_id}.svg")
        return exercise

    core = [make_exercise(spec) for spec in CORE_SPECS]
    home = [make_exercise({"suffix": suffix, "left": left, "right": right}, home=True) for suffix, left, right in HOME_SPECS]
    # A blank, original vector workspace for student pages; it contains no answer.
    blank = Soroban(5).snapshot("Blank practice workspace", "blank")
    blank["short_label"] = "Your bead state"
    render_state_svg([blank], "Blank 1:4 soroban — student practice", STATES / "blank_soroban.svg", single=True)

    dictation_items = []
    for index, (exercise, words) in enumerate(zip(core, DICTATION_WORDS), start=1):
        spoken_en, spoken_fr, target_en, target_fr = words
        dictation_items.append({
            "id": f"{SESSION_ID}-D{index:02d}",
            "exercise_id": exercise["id"],
            "spoken": pair(spoken_en, spoken_fr),
            "operation": pair(exercise["prompt"]["en"].replace(" = ?", ""), exercise["prompt"]["fr"].replace(" = ?", "")),
            "target": exercise["answer"]["value"],
            "target_words": pair(target_en, target_fr),
            "seconds": 12,
            "answer_status": "simulator_verified_review_not_externally_certified",
        })

    timing = [
        (0, 3, "Install materials and state the objective", "Installer le matériel et annoncer l’objectif", [
            "Place one upper bead and four lower beads on each rod.", "Place une bille supérieure et quatre billes inférieures sur chaque tige.",
        ]),
        (3, 10, "Review E01, decimals, and complements", "Réviser E01, les décimaux et les compléments", [
            "Review 12 × 2 = 24; then review 4 <-> 5 and a column carry of 10.", "Réviser 12 × 2 = 24 ; puis 4 <-> 5 et une retenue de colonne de 10.",
        ]),
        (10, 20, "Demonstrate E02 with finger gestures", "Démontrer E02 avec les gestes des doigts", [
            "Show each simulator state, then cover the beads and ask for a mental picture.", "Montrer chaque état du simulateur, puis cacher les billes et demander une image mentale.",
        ]),
        (20, 30, "Guided practice E03–E04", "Pratique guidée E03–E04", [
            "Check every column total of 10 and every decimal placement against the teacher key.", "Vérifier chaque total de colonne de 10 et chaque placement décimal avec le corrigé enseignant.",
        ]),
        (30, 37, "Dictation D01–D06", "Dictée D01–D06", [
            "Read each spoken prompt once at the planned pace; allow response time after the 72 seconds of speech.", "Lire chaque consigne orale une fois au rythme prévu ; laisser du temps de réponse après les 72 secondes de parole.",
        ]),
        (37, 42, "Independent practice E05–E06", "Pratique autonome E05–E06", [
            "Ask the learner to explain the integer product and decimal placement before checking the key.", "Demander à l’élève d’expliquer le produit entier et le placement décimal avant de vérifier le corrigé.",
        ]),
        (42, 45, "Review, pack up, and assign home practice", "Révision, rangement et entraînement maison", [
            "Pack away the soroban and assign the six separated home-practice items.", "Ranger le boulier et attribuer les six items d’entraînement maison séparés.",
        ]),
    ]
    timing_records = []
    for start, end, title_en, title_fr, steps in timing:
        timing_records.append({
            "start_minute": start, "end_minute": end, "duration_minutes": end - start,
            "title": pair(title_en, title_fr), "steps": pair(steps[0], steps[1]),
        })
    if sum(item["duration_minutes"] for item in timing_records) != 45:
        raise ValueError("Teacher timing does not total 45 minutes")

    teacher_script = {
        "status": "generated_review_not_final_teacher_manual",
        "timing": timing_records,
        "total_minutes": 45,
        "installation_and_packup_included": True,
        "finger_gestures": {
            "upper": pair("Move the upper bead toward the bar for 5; move it away for 0.", "Déplacer la bille supérieure vers la barre pour 5 ; l’éloigner pour 0."),
            "lower": pair("Move each lower bead toward the bar for one unit; move it away when clearing or subtracting.", "Déplacer chaque bille inférieure vers la barre pour une unité ; l’éloigner pour effacer ou soustraire."),
            "complement_to_5": pair("For 4 <-> 5, exchange the upper bead and four lower beads exactly as shown in the simulator states.", "Pour 4 <-> 5, échanger la bille supérieure et les quatre billes inférieures exactement comme dans les états du simulateur."),
            "complement_to_10": pair("When a column total reaches 10, clear that rod and carry 1 to the next rod.", "Quand un total de colonne atteint 10, effacer cette tige et retenir 1 vers la tige suivante."),
        },
        "mental_visualisation": pair(
            "Show the bead state, cover it, and ask the learner to picture the same state before writing the answer.",
            "Montrer l’état des billes, le cacher et demander à l’élève de se représenter le même état avant d’écrire la réponse.",
        ),
        "common_errors": [
            pair("Decimal point in the wrong place: count the total decimal places in the two scaled factors.", "Point décimal mal placé : compter le nombre total de chiffres décimaux des deux facteurs transformés."),
            pair("Missing carry: inspect every column total of 10 and carry 1.", "Retenue oubliée : inspecter chaque total de colonne de 10 et retenir 1."),
            pair("Invalid bead state: each rod must have one upper bead and four lower beads.", "État des billes invalide : chaque tige doit avoir une bille supérieure et quatre billes inférieures."),
        ],
        "answer_key_reference": "Teacher review answer keys for E01–E06, D01–D06, and H01–H06",
    }

    document = {
        "schema_version": "1.0",
        "date": DATE,
        "status": STATUS,
        "gate_4": {
            "user_approved": True,
            "approved_at": DATE,
            "decision": "confirm_approve",
            "scope": "Generate and verify only the L05-S02 CE2 pilot review package, including six core exercises, six dictation scripts, six home-practice items, answer keys/rubrics, and teacher scripts.",
            "official_curriculum_certification": False,
            "final_covers_books_and_print_ready_pdfs_approved": False,
            "audio_generated": False,
        },
        "source": {
            "progression": "commun/progression.json",
            "progression_sha256": hashlib.sha256(PROGRESSION.read_bytes()).hexdigest(),
            "session_id": SESSION_ID,
            "level": "G4 / CE2 / Grade 4",
            "session_title": pair(session["title_en"], session["title_fr"]),
            "session_pages": session["pages"],
        },
        "method": {
            "name": "Original integer-scaled multiplication review",
            "soroban": "1:4 — one upper bead and four lower beads per rod",
            "pedagogy": "Original content following the requested UCMAS method; no UCMAS branding or accreditation claim",
            "number_notation": "Decimal point and thousands comma in English and French",
            "mental_visualisation_stage": session["abacus"]["mental_visualisation_stage"],
        },
        "glossary_lock": {
            "status": glossary["lock"]["status"], "locked": glossary["lock"]["locked"],
            "terms_sha256": glossary["terms_sha256"], "modified": False,
        },
        "core_exercises": core,
        "dictation": {
            "status": "generated_review_scripts_not_audio",
            "terms": len(dictation_items),
            "seconds_per_term": 12,
            "duration_seconds": sum(item["seconds"] for item in dictation_items),
            "allowed_techniques": session["abacus"]["techniques_allowed"],
            "audio_generated": False,
            "items": dictation_items,
        },
        "home_practice": {
            "minutes": session["home_practice"]["minutes"],
            "separation": session["home_practice"]["separation"],
            "items_generated": True,
            "items": home,
        },
        "teacher_script": teacher_script,
        "final_deliverables": {
            "student_review_pdf": "review/ce2-pilot-student-review.pdf",
            "teacher_review_pdf": "review/ce2-pilot-teacher-review.pdf",
            "final_covers_generated": False,
            "finished_books_generated": False,
            "print_ready_pdfs_generated": False,
            "other_sessions_generated": False,
            "bridge_and_entry_test_items_generated": False,
        },
        "visual_review": dict(REDESIGN_REVIEW_APPROVAL),
        "historical_visual_review": dict(VISUAL_REVIEW_APPROVAL),
        "visual_print_review": "PROMOTED_CANDIDATE_VERSION_VISUAL_REVIEW_APPROVED_FINAL_PRINT_PENDING",
        "final_print_review": "PENDING",
    }

    # Write machine-readable content before rendering the human review sources.
    write_json(BASE / "ce2-pilot.json", document)

    student_parts = [
        premium_page_setup("STUDENT REVIEW · NOT FOR PRINT", "L05-S02 · Student review · final print pending"),
        premium_cover(
            "CE2 / G4 Pilot — Student Review",
            "Révision de l’élève — CE2 / G4",
            "CANDIDATE REVIEW — NOT FOR PRINT / RÉVISION CANDIDATE — NE PAS IMPRIMER",
        ),
        " #v(4mm) ",
        design_card(
            design_paragraph("Write your answers in the blank spaces. The teacher review contains the verified keys.", 9)
            + design_paragraph("Écrivez vos réponses dans les espaces vides. La révision enseignant contient les corrigés vérifiés.", 9, DESIGN_GREEN)
            + design_paragraph("Soroban: one upper bead and four lower beads per rod / Soroban : une bille supérieure et quatre billes inférieures par tige.", 9),
        ),
    ]
    for exercise in core:
        student_parts += [
            "#pagebreak()",
            premium_heading(
                f"{exercise['id']} — {exercise['prompt']['en']}",
                f"{exercise['id']} — {exercise['prompt']['fr']}",
                f"EXERCICE {exercise['id'].rsplit('-', 1)[-1]} / EXERCICE {exercise['id'].rsplit('-', 1)[-1]}",
            ),
            " #v(4mm) ",
            design_card(
                design_paragraph(exercise["instruction"]["en"], 9)
                + design_paragraph(exercise["instruction"]["fr"], 9, DESIGN_GREEN)
                + '#image("states/blank_soroban.svg", width: 150mm)'
                + premium_answer_box("Your answer: ____________________ / Votre réponse : ____________________"),
                fill="FFFFFF",
            ),
            " #v(4mm) ",
            working_area(),
        ]
    student_parts += [
        "#pagebreak()",
        premium_heading(
            "Dictation — listen and write only the product",
            "Dictée — écoutez et écrivez seulement le produit",
            "DICTATION / DICTION",
        ),
        " #v(4mm) ",
        design_card(
            design_paragraph("The teacher reads the spoken prompts. Do not look for the answers in this student review.", 9)
            + design_paragraph("L’enseignant lit les consignes orales. Ne cherchez pas les réponses dans cette révision élève.", 9, DESIGN_GREEN)
            + "".join(design_paragraph(f"{item['id']}: ____________________", 11) + " #v(5mm) " for item in dictation_items),
            fill="FFFFFF",
        ),
    ]
    student_parts += [
        "#pagebreak()",
        premium_heading(
            "Home practice — outside the 45-minute session",
            "Entraînement maison — en dehors des 45 minutes",
            "HOME PRACTICE / TRAVAIL MAISON",
        ),
        " #v(4mm) ",
        design_card(
            design_paragraph("Complete all six items and show your working. / Terminez les six items et montrez votre méthode.", 10)
            + "".join(
                design_paragraph(f"{exercise['id']} — EN: {exercise['prompt']['en']}", 10.5)
                + design_paragraph(f"{exercise['id']} — FR : {exercise['prompt']['fr']}", 10.5, DESIGN_GREEN)
                + design_paragraph("Working / Méthode : ____________________", 9.5)
                + " #v(3mm) "
                for exercise in home
            ),
            fill="FFFFFF",
        ),
        " #v(4mm) ",
        working_area(),
    ]
    (BASE / "ce2-pilot-student.typ").write_text("\n".join(student_parts) + "\n", encoding="utf-8")

    teacher_parts = [
        premium_page_setup("TEACHER REVIEW · NOT FOR PRINT", "L05-S02 · Teacher review · final print pending"),
        premium_cover(
            "CE2 / G4 Pilot — Teacher Review",
            "Révision enseignant — CE2 / G4",
            "GATE 4 APPROVED 2027-01-01 — REVIEW ONLY / GATE 4 APPROUVÉ LE 2027-01-01 — RÉVISION SEULEMENT",
        ),
        " #v(3mm) ",
        design_card(
            design_paragraph("No final cover, finished book, audio, or print-ready PDF is approved by this package.", 8.5)
            + design_paragraph("Ce paquet n’approuve ni couverture finale, ni livre terminé, ni audio, ni PDF prêt à imprimer.", 8.5, DESIGN_GREEN)
            + design_paragraph("Candidate: fresh visual review and final print pending; original-PDF approval unchanged. / Candidat : nouvelle revue visuelle et impression finale en attente ; approbation des PDF originaux inchangée.", 8.5, DESIGN_DARK, "bold")
            + design_text("Teacher timing — 45 minutes including installation and pack-up / Temps enseignant — 45 minutes avec installation et rangement.", 10.5, DESIGN_DARK, "bold", "DejaVu Serif") + design_pb()
            + "".join(
                design_paragraph(f"{item['start_minute']}–{item['end_minute']} min — {item['title']['en']} / {item['title']['fr']}", 8.5, DESIGN_DARK, "bold")
                + design_paragraph(item["steps"]["en"], 8)
                + design_paragraph(item["steps"]["fr"], 8, DESIGN_GREEN)
                for item in timing_records
            ),
            fill="FFFFFF",
            inset=3,
        ),
    ]
    teacher_parts += [
        "#pagebreak()",
        premium_heading(
            "Finger gestures and mental visualisation",
            "Gestes des doigts et visualisation mentale",
            "TEACHER ROUTINE / ROUTINE ENSEIGNANT",
        ),
        " #v(4mm) ",
        design_card(
            "".join(
                design_paragraph(f"{key}: {value['en']} / {value['fr']}", 9)
                for key, value in teacher_script["finger_gestures"].items()
            )
            + design_paragraph(teacher_script["mental_visualisation"]["en"] + " / " + teacher_script["mental_visualisation"]["fr"], 9),
            fill="FFFFFF",
        ),
    ]
    for exercise in core:
        teacher_parts += [
            "#pagebreak()",
            premium_heading(
                f"{exercise['id']} — teacher key and states",
                f"{exercise['id']} — corrigé et états",
                f"TEACHER KEY {exercise['id'].rsplit('-', 1)[-1]} / CORRIGÉ {exercise['id'].rsplit('-', 1)[-1]}",
            ),
            " #v(3mm) ",
            design_card(
                design_paragraph(f"Prompt / Consigne : {exercise['prompt']['en']} / {exercise['prompt']['fr']}", 9)
                + design_paragraph(f"Verified answer: {exercise['answer']['value']}", 12, DESIGN_DARK, "bold")
                + design_paragraph(exercise["answer"]["working"]["en"], 8)
                + design_paragraph(exercise["answer"]["working"]["fr"], 8, DESIGN_GREEN)
                + f'#image("states/{exercise["id"]}.svg", width: 145mm)'
                + "".join(
                    design_paragraph(f"Rubric — {criterion['en']} / {criterion['fr']}: {point_label(criterion['points'])}", 8.5)
                    for criterion in exercise["answer"]["rubric"]
                ),
                fill="FFFFFF",
                inset=3,
            ),
        ]
    teacher_parts += [
        "#pagebreak()",
        premium_heading(
            "Dictation teacher script and key",
            "Script et corrigé de la dictée",
            "DICTATION KEY / CORRIGÉ DICTION",
        ),
        " #v(4mm) ",
        design_card(
            design_paragraph("Read only the spoken prompt, then reveal the target after the learner responds.", 9)
            + "".join(
                design_paragraph(f"{item['id']} — EN: {item['spoken']['en']}", 10)
                + design_paragraph(f"FR: {item['spoken']['fr']}", 10, DESIGN_GREEN)
                + design_paragraph(f"Target: {item['target']} — {item['target_words']['en']} / {item['target_words']['fr']}", 10, DESIGN_DARK, "bold")
                + " #v(2mm) "
                for item in dictation_items
            ),
            fill="FFFFFF",
        ),
    ]
    teacher_parts += [
        "#pagebreak()",
        premium_heading(
            "Home-practice answer key",
            "Corrigé de l’entraînement maison",
            "HOME PRACTICE KEY / CORRIGÉ MAISON",
        ),
        " #v(3mm) ",
        design_card(
            "".join(
                design_paragraph(f"{exercise['id']} — EN: {exercise['prompt']['en']} Answer: {exercise['answer']['value']}", 8.5)
                + design_paragraph(f"{exercise['id']} — FR : {exercise['prompt']['fr']} Réponse : {exercise['answer']['value']}", 8.5, DESIGN_GREEN)
                + design_paragraph(exercise["answer"]["working"]["en"], 7.5)
                + "".join(
                    design_paragraph(f"Rubric — {criterion['en']} / {criterion['fr']}: {point_label(criterion['points'])}", 7.5)
                    for criterion in exercise["answer"]["rubric"]
                )
                for exercise in home
            ),
            fill="FFFFFF",
            inset=3,
        ),
    ]
    teacher_parts += [
        "#pagebreak()",
        premium_heading("Review status", "Statut de la revue", "REVIEW EVIDENCE / PREUVES DE REVUE"),
        " #v(5mm) ",
        design_card(
            design_paragraph("Arithmetic and bead-state checks passed. Candidate labels updated; fresh visual review and final print review remain pending.", 10, DESIGN_DARK, "bold")
            + design_paragraph("Les vérifications arithmétiques et des états des billes sont réussies. Libellés candidats mis à jour ; nouvelle revue visuelle et impression finale en attente.", 9, DESIGN_GREEN),
            fill="FFFFFF",
        ),
    ]
    (BASE / "ce2-pilot-teacher.typ").write_text("\n".join(teacher_parts) + "\n", encoding="utf-8")

    compile_results = {"status": "NOT_RUN"}
    if not args.skip_compile:
        compile_results = {"status": "PASS", "sources": {}}
        for source, target in [
            ("ce2-pilot-student.typ", REVIEW / "ce2-pilot-student-review.pdf"),
            ("ce2-pilot-teacher.typ", REVIEW / "ce2-pilot-teacher-review.pdf"),
        ]:
            completed = subprocess.run(
                ["typst", "compile", "--root", str(EDITION), str(BASE / source), str(target)],
                cwd=BASE, text=True, capture_output=True,
            )
            compile_results["sources"][source] = {
                "returncode": completed.returncode, "stdout": completed.stdout,
                "stderr": completed.stderr, "pdf": str(target), "exists": target.exists(),
            }
            if completed.returncode != 0:
                compile_results["status"] = "FAIL"
                raise RuntimeError(f"Typst compilation failed for {source}: {completed.stderr}")
    document["typst_compile"] = compile_results
    write_json(BASE / "ce2-pilot.json", document)

    # A readable teacher/review view. It intentionally contains answers and is not
    # a student handout.
    md = [
        "# CE2 / G4 pilot — teacher and review package",
        "",
        f"**Status:** `{document['status']}` — {DATE}",
        "",
        "Gate 4 approval covers only session L05-S02 review content. The earlier rendered visual approval applies to the pre-redesign PDFs; the 2027-01-01 `approve_visual_candidates` decision visually approved the four promoted status-label candidate PDFs for their current recorded SHA-256 values; the earlier `approve_all_four` decision for the original PDFs is preserved separately; final print approval remains pending. The promoted PDFs retain candidate/pending internal labels; any replacement requires revalidation and fresh visual approval. This package is not a finished book, final cover set, audio production, official curriculum certification, or print-ready PDF.",
        "",
        "## Simulator-verified core exercises and answer key",
        "",
    ]
    for exercise in core:
        md += [
            f"### {exercise['id']} — {exercise['prompt']['en']} / {exercise['prompt']['fr']}",
            "",
            f"- Technique: {exercise['technique_label']['en']} / {exercise['technique_label']['fr']}",
            f"- Verified answer: **{exercise['answer']['value']}**",
            f"- Working EN: {exercise['answer']['working']['en']}",
            f"- Working FR: {exercise['answer']['working']['fr']}",
            f"- Simulator: `{exercise['simulation_validation']['status']}`; rods: {exercise['simulation']['rod_count']}; intermediate states: {len(exercise['simulation']['states'])}; bead actions: {len(exercise['simulation']['bead_actions'])}",
            "- Rubric: " + "; ".join(f"{c['en']} ({c['points']} pts)" for c in exercise["answer"]["rubric"]),
            "",
        ]
    md += ["## Dictation scripts and key", ""]
    for item in dictation_items:
        md += [
            f"### {item['id']}",
            "",
            f"- EN: {item['spoken']['en']}",
            f"- FR: {item['spoken']['fr']}",
            f"- Target: {item['target']} — {item['target_words']['en']} / {item['target_words']['fr']}",
            "",
        ]
    md += ["## Home practice and key", ""]
    for exercise in home:
        md += [
            f"- **{exercise['id']}** {exercise['prompt']['en']} — answer {exercise['answer']['value']} — simulator `{exercise['simulation_validation']['status']}`",
            f"  - FR: {exercise['prompt']['fr']} — réponse {exercise['answer']['value']}",
        ]
    md += [
        "",
        "## Teacher sequence",
        "",
        "| Minutes | EN | FR |",
        "|---|---|---|",
    ]
    for item in timing_records:
        md.append(f"| {item['start_minute']}–{item['end_minute']} | {item['title']['en']}: {item['steps']['en']} | {item['title']['fr']}: {item['steps']['fr']} |")
    md += [
        "",
        "## Review files",
        "",
        "- `ce2-pilot.json` — content, simulations, bead actions, answer keys, rubrics, and approval scope.",
        "- `ce2-pilot-student.typ` / `review/ce2-pilot-student-review.pdf` — student review without answer keys.",
        "- `ce2-pilot-teacher.typ` / `review/ce2-pilot-teacher-review.pdf` — teacher scripts, states, and keys.",
        "- `states/` — original vector soroban state diagrams.",
        "- `ce2-pilot-validation.json` / `.md` — independent validation report.",
        "",
        "No other CE2 session, bridge/entry-test item, final cover, finished book, audio, or print-ready PDF has been generated.",
        "",
    ]
    (BASE / "ce2-pilot.md").write_text("\n".join(md), encoding="utf-8")
    report = [
        "# CE2 pilot build report",
        "",
        f"**Status:** `{document['status']}`",
        "",
        f"- Session: `{SESSION_ID}` only",
        f"- Core exercises: {len(core)}",
        f"- Dictation scripts: {len(dictation_items)} ({document['dictation']['duration_seconds']} seconds of planned speech)",
        f"- Home-practice items: {len(home)}",
        f"- Teacher timing: {teacher_script['total_minutes']} minutes",
        f"- Typst compile: `{compile_results['status']}`",
        "- Simulator checks: PASS for every generated item",
        "- Current promoted candidates: VISUAL_REVIEW_APPROVED_2027-01-01 (`approve_visual_candidates`; exact PDF SHA-256 values recorded); previous original decision: `approve_all_four` preserved; historical pre-redesign approval: APPROVED_2027-01-01; final print pending",
        "- Final print review: PENDING",
        "- Final covers, finished books, audio, other sessions, bridge/test items, and print-ready PDFs: NOT GENERATED",
        "",
    ]
    (BASE / "ce2-pilot-report.md").write_text("\n".join(report), encoding="utf-8")
    print(json.dumps({
        "status": document["status"], "session": SESSION_ID,
        "core_exercises": len(core), "dictation_items": len(dictation_items),
        "home_items": len(home), "typst_compile": compile_results["status"],
        "student_pdf": str(REVIEW / "ce2-pilot-student-review.pdf"),
        "teacher_pdf": str(REVIEW / "ce2-pilot-teacher-review.pdf"),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
