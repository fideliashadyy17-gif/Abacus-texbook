#!/usr/bin/env python3
"""Typst page composition for the generated MERIDIAN books.

Presentation only: item wording, answers and verification remain in content.json.
The layout uses explicit page numbers so student and teacher spreads can be
checked mechanically.  No approval or print-ready status is inferred here.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import sys
from typing import Any

COMMUN = Path(__file__).resolve().parent
if str(COMMUN) not in sys.path:
    sys.path.insert(0, str(COMMUN))
from ce2_level import content as cb  # noqa: E402

PAPER = "FFFDF8"
INK = "10231F"
GREEN = "006B50"
DARK = "00513E"
OAK = "008968"
WHITE = "FFFFFF"
LIGHT = "F2F5F0"
LINE = "D8E2DC"
MUTED = "52645F"
RED = "B42318"


def color(value: str) -> str:
    return f'rgb("{value.lstrip("#")}")'


def string(value: Any) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def txt(value: Any, size: float, fill: str = INK, weight: str | None = None, font: str = "DejaVu Sans") -> str:
    options = [f"size: {size:g}pt", f"fill: {color(fill)}", f'font: "{font}"']
    if weight:
        options.append(f'weight: "{weight}"')
    options.append(string(value))
    return "#text(" + ", ".join(options) + ")"


def lb() -> str:
    return "#linebreak()"


def pb() -> str:
    return "#parbreak()"


def v(mm: float) -> str:
    return f"#v({mm:g}mm)"


def rule(width: str = "100%") -> str:
    return f"#line(length: {width}, stroke: 0.5pt + {color(LINE)})"


def card(body: str, fill: str = LIGHT, stroke: str = LINE, inset: float = 3, width: str = "100%") -> str:
    return f"#block(width: {width}, fill: {color(fill)}, stroke: 0.5pt + {color(stroke)}, radius: 2mm, inset: {inset:g}mm)[{body}]"


def grid(left: str, right: str, gutter: float = 5) -> str:
    return f"#grid(columns: (1fr, 1fr), gutter: {gutter:g}mm, [{left}], [{right}])"


def image(path: str, width: float) -> str:
    return f'#image("{path}", width: {width:g}mm)'


def pair_text(value: dict[str, str], size: float, en_weight: str | None = None, fr_weight: str | None = None) -> str:
    return txt(value["en"], size, INK, en_weight) + lb() + txt(value["fr"], size, GREEN, fr_weight) + lb()


def neutral_pair(en: str, fr: str, size: float) -> str:
    return pair_text({"en": en, "fr": fr}, size)


def section_title(en: str, fr: str, size: float, kicker: str | None = None) -> str:
    result = ""
    if kicker:
        result += txt(kicker, size, GREEN, "bold") + lb()
    result += txt(en, size + 1, INK, "bold", "DejaVu Serif") + lb()
    result += txt(fr, size, GREEN, None, "DejaVu Serif") + lb()
    return result


def answer_blank(size: float) -> str:
    # Use a width-relative rule rather than unbreakable underscore characters;
    # underscores can cross a narrow column or the safe page margin.
    return txt("Answer / Réponse :", size, MUTED) + lb() + rule("100%") + v(1)


def answer_text(item: dict[str, Any], size: float) -> str:
    unit = item.get("unit")
    unit_text = (" " + unit["en"] + " / " + unit["fr"]) if unit else ""
    return txt("Answer / Réponse : " + item["answer"] + unit_text, size, RED, "bold") + lb()


_DEFAULT_STATE_IMAGE = object()


def item_block(item: dict[str, Any], body_size: float, show_answer: bool = False, compact: bool = False, state_image: str | None | object = _DEFAULT_STATE_IMAGE, bilingual_columns: bool = False, response_area: bool = True) -> str:
    """Compact student item or teacher answer mirror.

    Operations and schemas are printed once when EN and FR are identical.  A
    student dictation shows only a response area; the spoken script and answer
    are reserved for the teacher manual.  Keeping rows compact is necessary to
    preserve the required font size without clipping a two-page session.
    """
    is_student_dictation = item.get("kind") == "dictation" and not show_answer
    prompt = item["prompt"]
    parts = txt(item["id"] + " · ", body_size, DARK, "bold")
    if bilingual_columns and prompt["en"] != prompt["fr"]:
        parts = ""
    if is_student_dictation:
        parts += rule("100%") + v(1)
    else:
        if prompt["en"] == prompt["fr"]:
            parts += txt(prompt["en"], body_size, INK, "bold" if item.get("kind") == "assessment" else None) + lb()
        elif bilingual_columns:
            parts += f"#grid(columns: (1fr, 1fr), gutter: 3mm, [{txt(item['id'] + ' · ' + prompt['en'], body_size, INK)}], [{txt(prompt['fr'], body_size, GREEN)}])" + v(1)
        else:
            parts += txt(prompt["en"], body_size, INK) + lb() + txt(prompt["fr"], body_size, GREEN) + lb()
        if show_answer and item.get("kind") == "dictation" and item.get("spoken"):
            parts += pair_text(item["spoken"], body_size)
        if show_answer:
            parts += answer_text(item, body_size)
        elif response_area:
            parts += answer_blank(body_size)
    if item.get("operation") == "read" and not is_student_dictation and state_image is _DEFAULT_STATE_IMAGE:
        state_image = f"../assets/states/{item['id']}.svg"
    if state_image is _DEFAULT_STATE_IMAGE:
        state_image = None
    if state_image:
        parts += v(1) + image(state_image, 12 if compact else 24) + v(1)
    return f"#block(width: 100%, inset: 0.6mm)[{parts}]"


def focus_state(record: dict[str, Any]) -> dict[str, Any]:
    items = record["items"]
    if items:
        trace = items[0]["verification"]["state_trace"]
        if trace:
            return trace[-1]
    return {"digits": [0, 0, 0, 0], "decimal_index": 4}


def focus_image_path(record: dict[str, Any]) -> str:
    return f"../assets/states/{record['session']['id']}-focus.svg"


def session_heading(record: dict[str, Any], body_size: float, teacher: bool = False) -> str:
    session = record["session"]
    pages = record["teacher_pages"] if teacher else record["student_pages"]
    kind = "Teacher" if teacher else "Student"
    kind_fr = "Manuel" if teacher else "Élève"
    return txt(f"{kind} / {kind_fr} · {session['id']} · 45 min · pages {pages[0]}–{pages[1]}", body_size, GREEN, "bold") + lb() + txt(session["title_en"], body_size + 1, INK, "bold", "DejaVu Serif") + lb() + txt(session["title_fr"], body_size, GREEN, None, "DejaVu Serif") + lb()


def objective_block(record: dict[str, Any], body_size: float, compact: bool = False) -> str:
    session = record["session"]
    focus_en = cb.technique_label(session["abacus"]["focus_technique"], "en")
    focus_fr = cb.technique_label(session["abacus"]["focus_technique"], "fr")
    objective = cb.pair(
        f"Master {focus_en} and connect it to {session['math']['notion_en']}.",
        f"Maîtriser {focus_fr} et le relier à {session['math']['notion_fr']}.",
    )
    prerequisites = session["math"].get("prerequisites") or session["math"].get("review_of") or []
    body = pair_text(objective, body_size, "bold")
    if not compact:
        prerequisite_pair = cb.bilingual_list(prerequisites, "Review the previous session and bead gestures.", "Révise la séance précédente et les gestes de boulier.")
        body += pair_text(prerequisite_pair, body_size)
    return card(body, fill=LIGHT, inset=2)


def focus_block(record: dict[str, Any], body_size: float, compact: bool = False) -> str:
    session = record["session"]
    focus_en = cb.technique_label(session["abacus"]["focus_technique"], "en")
    focus_fr = cb.technique_label(session["abacus"]["focus_technique"], "fr")
    if compact:
        explanation = cb.pair("Upper = 5; lower = 1 each.", "Supérieure = 5 ; inférieures = 1 chacune.")
        visual_and_text = f"#grid(columns: (16mm, 1fr), gutter: 2mm, [{image(focus_image_path(record), 15)}], [{pair_text(explanation, body_size)}])"
    else:
        explanation = cb.pair(
            "Upper bead = 5; lower beads = 1 each. Cover the beads to calculate.",
            "Bille supérieure = 5 ; billes inférieures = 1 chacune. Cache les billes pour calculer.",
        )
        visual_and_text = f"#grid(columns: (24mm, 1fr), gutter: 2mm, [{image(focus_image_path(record), 22)}], [{pair_text(explanation, body_size)}])"
    return card(visual_and_text, fill=WHITE, inset=2)


def items_by_kind(record: dict[str, Any], kind: str) -> list[dict[str, Any]]:
    return [item for item in record["items"] if item["kind"] == kind]


def core_mental_block(record: dict[str, Any], body_size: float, teacher: bool = False, columns: int = 1, response_area: bool = True) -> str:
    items = items_by_kind(record, "core") + items_by_kind(record, "mental")
    parts = section_title("Discover, train and calculate mentally", "Découvrir, s’entraîner et calculer de tête", body_size)
    if columns == 2:
        rows = [item_block(item, body_size, show_answer=teacher, compact=True, state_image=None, response_area=response_area) for item in items]
        midpoint = (len(rows) + 1) // 2
        parts += grid("".join(rows[:midpoint]), "".join(rows[midpoint:]), gutter=4)
    else:
        for item in items:
            parts += item_block(item, body_size, show_answer=teacher, compact=teacher, state_image=None, response_area=response_area) + v(1)
    return "".join(parts)


def teacher_dictation_prompt(item: dict[str, Any], body_size: float, prompt_scale: float = 1.0) -> str:
    prompt = item["prompt"]
    prompt_size = body_size * prompt_scale
    parts = txt(item["id"] + " · ", body_size, DARK, "bold")
    if prompt["en"] == prompt["fr"]:
        parts += txt(prompt["en"], prompt_size, INK) + lb()
    else:
        parts += txt(prompt["en"], prompt_size, INK) + lb() + txt(prompt["fr"], prompt_size, GREEN) + lb()
    if item.get("spoken"):
        spoken = item["spoken"]
        parts += txt(spoken["en"], body_size, INK) + lb() + txt(spoken["fr"], body_size * 0.9, GREEN) + lb()
    return f"#block(width: 100%, inset: 0.6mm)[{parts}]"


def dictation_block(record: dict[str, Any], body_size: float, teacher: bool = False, compact: bool = False, columns: int = 3, show_answers: bool = True, prompt_scale: float = 1.0) -> str:
    items = items_by_kind(record, "dictation")
    parts = txt("Dictation / Dictée", body_size, INK, "bold") + lb() if compact else section_title("Dictation: listen and write", "Dictée : écoute et écris", body_size)
    if teacher:
        if columns > 1:
            chunks = balanced_chunks(items, columns, (len(items) + columns - 1) // columns)
            if show_answers:
                column_texts = ["".join(item_block(item, body_size, show_answer=True, compact=True) + v(1) for item in chunk) for chunk in chunks]
            else:
                column_texts = ["".join(teacher_dictation_prompt(item, body_size, prompt_scale) + v(1) for item in chunk) for chunk in chunks]
            column_specs = "(" + ", ".join(["1fr"] * columns) + ")"
            parts += f"#grid(columns: {column_specs}, gutter: 3mm, " + ", ".join(f"[{column}]" for column in column_texts) + ")"
        else:
            for item in items:
                parts += item_block(item, body_size, show_answer=show_answers, compact=True) + v(1) if show_answers else teacher_dictation_prompt(item, body_size, prompt_scale) + v(1)
    else:
        if not compact:
            parts += pair_text(cb.pair("Listen to each term and write the answer.", "Ecoute chaque terme et écris la réponse."), body_size)
        if compact:
            chunks = balanced_chunks(items, columns, (len(items) + columns - 1) // columns)
            column_texts = ["".join(item_block(item, body_size, show_answer=False, compact=True) for item in chunk) for chunk in chunks]
            column_specs = "(" + ", ".join(["1fr"] * columns) + ")"
            parts += f"#grid(columns: {column_specs}, gutter: 3mm, " + ", ".join(f"[{column}]" for column in column_texts) + ")"
        else:
            midpoint = (len(items) + 1) // 2
            left = "".join(item_block(item, body_size, show_answer=False, compact=True) for item in items[:midpoint])
            right = "".join(item_block(item, body_size, show_answer=False, compact=True) for item in items[midpoint:])
            parts += grid(left, right, gutter=4)
    return "".join(parts)


def maths_block(record: dict[str, Any], body_size: float, teacher: bool = False, columns: int = 1, show_notion: bool = True, suppress_images: bool = False, response_area: bool = True) -> str:
    items = items_by_kind(record, "maths")
    session = record["session"]
    parts = section_title("Mathematics practice", "Pratique de mathématiques", body_size)
    if teacher:
        if show_notion:
            parts += pair_text(session["math"]["link_to_abacus"], body_size)
    elif show_notion:
        parts += txt(session["math"]["notion_en"] + " / " + session["math"]["notion_fr"], body_size, GREEN) + lb()
    if columns == 2 and not teacher:
        midpoint = (len(items) + 1) // 2
        image_arg = None if suppress_images else _DEFAULT_STATE_IMAGE
        left = "".join(item_block(item, body_size, show_answer=False, compact=True, state_image=image_arg, response_area=response_area) for item in items[:midpoint])
        right = "".join(item_block(item, body_size, show_answer=False, compact=True, state_image=image_arg, response_area=response_area) for item in items[midpoint:])
        parts += grid(left, right, gutter=4)
    else:
        for item in items:
            image_arg = None if suppress_images else _DEFAULT_STATE_IMAGE
            parts += item_block(item, body_size, show_answer=teacher, compact=True, state_image=image_arg, response_area=response_area) + v(1)
    return "".join(parts)


def rubric_block(assessment: dict[str, Any] | None, body_size: float, teacher: bool = False) -> str:
    if not assessment:
        return ""
    rubric = cb.pair(
        f"{assessment['max_points']} points total; 5 points per item: answer/unit 2, method 1, bead/model 1, notation 1.",
        f"{assessment['max_points']} points au total ; 5 points par item : réponse/unité 2, méthode 1, boulier/modèle 1, notation 1.",
    )
    return card(pair_text(rubric, body_size), fill=LIGHT, inset=2)


def assessment_panel(assessment: dict[str, Any], body_size: float, teacher: bool = False) -> str:
    kicker = f"Integrated assessment · {assessment['duration_minutes']} min · {assessment['max_points']} points"
    if teacher:
        parts = section_title(assessment["title_en"], assessment["title_fr"], body_size, kicker)
        parts += pair_text(cb.pair("Show your method and bead/model evidence.", "Montre ta méthode et tes preuves de boulier/modèle."), body_size)
    else:
        parts = txt(kicker, body_size, GREEN, "bold") + lb()
        parts += txt("Show method / Montre ta méthode", body_size, MUTED) + lb()
    items = assessment["items"]
    if not teacher:
        # Short operations benefit from two columns.  Long bilingual word
        # problems stay full width so their French translation is not squeezed.
        long_items = [item for item in items if item["prompt"]["en"] != item["prompt"]["fr"] and len(item["prompt"]["en"]) >= 55]
        short_items = [item for item in items if item not in long_items]
        if len(short_items) == 1:
            parts += item_block(short_items[0], body_size, show_answer=False, compact=True)
        elif short_items:
            midpoint = (len(short_items) + 1) // 2
            left = "".join(item_block(item, body_size, show_answer=False, compact=True) for item in short_items[:midpoint])
            right = "".join(item_block(item, body_size, show_answer=False, compact=True) for item in short_items[midpoint:])
            parts += grid(left, right, gutter=4)
        for item in long_items:
            parts += item_block(item, body_size, show_answer=False, compact=True, bilingual_columns=True) + v(1)
    elif len(items) == 1:
        parts += item_block(items[0], body_size, show_answer=True, compact=True)
    else:
        midpoint = (len(items) + 1) // 2
        left = "".join(item_block(item, body_size, show_answer=True, compact=True) + v(1) for item in items[:midpoint])
        right = "".join(item_block(item, body_size, show_answer=True, compact=True) + v(1) for item in items[midpoint:])
        parts += grid(left, right, gutter=4)
    if teacher:
        parts += rubric_block(assessment, body_size, teacher=True)
    return card("".join(parts), fill=WHITE, inset=2)


def common_errors_block(record: dict[str, Any], body_size: float, bilingual_columns: bool = False) -> str:
    parts = section_title("Common errors and help", "Erreurs fréquentes et aide", body_size)
    for error in record["common_errors"]:
        if bilingual_columns:
            parts += f"#grid(columns: (1fr, 1fr), gutter: 3mm, [{txt(error['en'], body_size, INK)}], [{txt(error['fr'], body_size, GREEN)}])" + v(1)
        else:
            parts += pair_text(error, body_size) + rule() + v(1)
    return "".join(parts)


def compact_script(step: dict[str, Any], record: dict[str, Any]) -> dict[str, str]:
    """Short enough for a readable two-column teacher spread.

    The full script remains in content.json.  These lines retain say/show/do
    actions and session-specific references rather than generic filler.
    """
    session = record["session"]
    title_en = step["title"]["en"]
    # Identify the step by its generated title, not by a language-specific string.
    labels = {
        "Install materials and state the objective": (
            f"Say the objective; check one upper and four lower beads per rod.",
            f"Dis l’objectif ; vérifie une bille supérieure et quatre inférieures par tige.",
        ),
        "Review prerequisites before the new concept": (
            f"Review the prerequisites, then preview {cb.technique_label(session['abacus']['focus_technique'], 'en')}.",
            f"Révise les prérequis, puis annonce {cb.technique_label(session['abacus']['focus_technique'], 'fr')}.",
        ),
        "Demonstrate the finger gesture and bead state": (
            f"Show the gesture; cover the beads; model {(record['items'][0].get('expression') or record['items'][0]['prompt'])['en'] if record['items'] else 'the first item'}.",
            f"Montre le geste ; cache les billes ; modélise {(record['items'][0].get('expression') or record['items'][0]['prompt'])['fr'] if record['items'] else 'le premier item'}.",
        ),
        "Guide the first exercises": (
            "Learners show operands and bead moves; compare with the key; explain one carry or borrow.",
            "Les élèves montrent opérandes et gestes ; comparent au corrigé ; expliquent une retenue ou un emprunt.",
        ),
        "Connect the abacus to mathematics": (
            f"Solve the linked {session['math']['notion_en']} problem; require the unit.",
            f"Résous le problème de {session['math']['notion_fr']} ; exige l’unité.",
        ),
        "Read the dictation and allow response time": (
            f"Read {session['dictation']['terms']} terms; pause after each; hide the answers.",
            f"Lis {session['dictation']['terms']} termes ; marque une pause ; cache les réponses.",
        ),
        "Independent practice and feedback": (
            "Observe independent work; give one correction linked to the objective.",
            "Observe le travail autonome ; donne une correction liée à l’objectif.",
        ),
        "Review errors and check the keys": (
            "Check the keys; correct one common error with a new example.",
            "Vérifie les corrigés ; corrige une erreur avec un nouvel exemple.",
        ),
        "Pack up and assign separated home practice": (
            "Pack the soroban; assign the separate home-practice pages outside class time.",
            "Range le boulier ; attribue les pages maison séparées, hors temps de classe.",
        ),
    }
    if title_en in labels:
        en, fr = labels[title_en]
    elif title_en.startswith("Mini-check") or title_en.startswith("Check your progress") or title_en.startswith("End-of-year"):
        en = f"Administer {title_en}; record 5-point evidence; do not coach."
        fr = f"Administre {step['title']['fr']}; note les preuves de 5 points ; ne guide pas."
    else:
        en, fr = step["script"]["en"], step["script"]["fr"]
    return cb.pair(en, fr)


def script_step_block(step: dict[str, Any], record: dict[str, Any], body_size: float) -> str:
    script = compact_script(step, record)
    timing = f"{step['start_minute']}–{step['end_minute']} min"
    english = timing + " · " + step["title"]["en"] + " — " + script["en"]
    french = script["fr"]
    return txt(english, body_size, INK, "bold") + lb() + txt(french, body_size, GREEN) + lb() + v(0.5)


def teacher_script_block(record: dict[str, Any], body_size: float) -> str:
    steps = record["teacher_script"]
    midpoint = (len(steps) + 1) // 2
    left = "".join(script_step_block(step, record, body_size) for step in steps[:midpoint])
    right = "".join(script_step_block(step, record, body_size) for step in steps[midpoint:])
    return section_title("Timed lesson script", "Déroulement minuté du cours", body_size, "Total: 45 minutes · installation and cleanup included") + grid(left, right, gutter=4)


def student_maths_columns(record: dict[str, Any]) -> int:
    """Use two columns only when both short prompts can share the row."""
    items = items_by_kind(record, "maths")
    if items and all(max(len(item["prompt"]["en"]), len(item["prompt"]["fr"])) <= 55 for item in items):
        return 2
    return 1


def student_page(record: dict[str, Any], side: int, body_size: float) -> str:
    assessments = record["assessments"]
    assessment = assessments[0] if assessments else None
    parts = session_heading(record, body_size)
    if side == 0:
        if assessment and assessment["type"] == "mini_check":
            # Keep the one-item check and the four session exercises at full
            # width.  Nested half-width columns made long bilingual prompts
            # wrap excessively and overflow the left page.
            parts += objective_block(record, body_size, compact=True) + v(2)
            parts += assessment_panel(assessment, body_size) + v(2)
            parts += core_mental_block(record, body_size, columns=2)
        elif assessment and assessment["type"] in {"module", "final"}:
            parts += objective_block(record, body_size, compact=True) + v(2)
            parts += core_mental_block(record, body_size, columns=2) + v(2)
            parts += maths_block(record, body_size, columns=student_maths_columns(record), show_notion=False)
        else:
            parts += objective_block(record, body_size, compact=True) + v(2)
            parts += core_mental_block(record, body_size, columns=2) + v(2)
            parts += focus_block(record, body_size, compact=True)
    else:
        if assessment and assessment["type"] == "module":
            parts += assessment_panel(assessment, body_size) + v(2)
            parts += dictation_block(record, body_size, compact=True, columns=4)
        elif assessment and assessment["type"] == "final":
            # The final dictation has its own first supplement page.
            parts += assessment_panel(assessment, body_size * 0.9)
        else:
            parts += dictation_block(record, body_size, compact=True, columns=4) + v(2)
            parts += maths_block(record, body_size, columns=student_maths_columns(record), show_notion=False)
    return parts


def teacher_page(record: dict[str, Any], side: int, body_size: float) -> str:
    content_size = max(10.0, body_size * 0.8)
    parts = session_heading(record, body_size, teacher=True)
    if side == 0:
        parts += objective_block(record, content_size, compact=True) + v(2)
        core_math = core_mental_block(record, content_size, teacher=False, columns=2, response_area=False) + v(2) + maths_block(record, content_size * 0.8, teacher=False, show_notion=False, suppress_images=True, response_area=False)
        dictation_scale = 0.7 if len(items_by_kind(record, "dictation")) > 6 else 0.8
        prompt_scale = 0.85 if len(items_by_kind(record, "dictation")) > 6 else 1.0
        dictation = dictation_block(record, content_size * dictation_scale, teacher=True, columns=2, show_answers=False, prompt_scale=prompt_scale)
        parts += grid(core_math, dictation, gutter=4)
    else:
        parts += teacher_script_block(record, content_size * 0.8)
    return parts


def instruction_guide(content: dict[str, Any], body_size: float) -> str:
    """List each distinct bilingual direction once in both book types.

    The generator stores an instruction with every item.  Most are repeated
    directions for the same operation, so repeating all of them beside every
    item would make the session spreads unreadable.  This guide preserves the
    complete wording without changing the exercises or their pagination.
    """
    pairs: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()

    def add(item: dict[str, Any]) -> None:
        instruction = item.get("instruction")
        if not isinstance(instruction, dict) or not instruction.get("en") or not instruction.get("fr"):
            return
        key = (instruction["en"], instruction["fr"])
        if key not in seen:
            seen.add(key)
            pairs.append({"en": instruction["en"], "fr": instruction["fr"]})

    for record in content["sessions"]:
        for item in record["items"] + record["home_practice"]:
            add(item)
        for assessment in record["assessments"]:
            for item in assessment["items"]:
                add(item)
    for item in content["consolidation"] + content["entry_test"]["items"]:
        add(item)
    if not pairs:
        return ""
    size = max(9.0, body_size * 0.72)
    midpoint = (len(pairs) + 1) // 2
    left = "".join(pair_text(pair, size) + v(1.5) for pair in pairs[:midpoint])
    right = "".join(pair_text(pair, size) + v(1.5) for pair in pairs[midpoint:])
    return section_title("Instructions and bead methods", "Consignes et méthodes de boulier", size) + \
        txt("These directions apply to the matching exercise prompts throughout this book; repeated directions are listed once. / Ces consignes s’appliquent aux exercices correspondants ; les répétitions sont listées une fois.", size, MUTED) + lb() + v(1) + grid(left, right, gutter=4)


def front_matter_pages(content: dict[str, Any], body_size: float, source_commit: str) -> dict[int, str]:
    level = content["level"]
    code = level["code"]
    pages: dict[int, str] = {}
    collection = "MERIDIAN Abacus mental Maths Collection"
    pages[1] = card(
        txt(collection, body_size + 5, DARK, "bold", "DejaVu Serif") + lb() + lb()
        + txt(f"{code} · {level['beninese_class']}", body_size + 3, INK, "bold") + lb()
        + txt("Student practice book / Livre de l’élève", body_size + 1, GREEN, "bold") + pb()
        + pair_text(cb.pair("Edition 2027–2028", "Édition 2027–2028"), body_size)
        + pair_text(cb.pair("Created by SADIKOU MOUKODDIM, Professor of Mathematics and Abacus", "Créé par SADIKOU MOUKODDIM, Professeur de mathématiques et d’abacus"), body_size)
        + v(4) + card(pair_text(cb.pair("Generated sources; visual and print review pending.", "Sources générées ; révision visuelle et impression en attente."), body_size), fill=WHITE),
        fill=LIGHT, inset=8,
    ) + v(5) + image("../../commun/mascots/mascot.svg", 55)
    pages[2] = section_title("How to use this bilingual book", "Comment utiliser ce livre bilingue", body_size) + \
        pair_text(cb.pair("English appears first; French is immediately below. Numbers use a decimal point and a thousands comma in both languages.", "L’anglais apparaît d’abord ; le français est juste en dessous. Les nombres utilisent un point décimal et une virgule de milliers dans les deux langues."), body_size) + v(2) + \
        pair_text(cb.pair("Each weekly session is one two-page spread and lasts exactly 45 minutes, including setup and cleanup.", "Chaque séance hebdomadaire occupe une double page et dure exactement 45 minutes, installation et rangement compris."), body_size) + v(2) + \
        pair_text(cb.pair(f"Home practice is separate: supplement pages {content['manifest']['final_page_budget']['supplement_start']}–{content['manifest']['final_page_budget']['supplement_end']}. Assessments are integrated; there is no separate assessment book.", f"Entraînement maison séparé : supplément pages {content['manifest']['final_page_budget']['supplement_start']}–{content['manifest']['final_page_budget']['supplement_end']}. Les évaluations sont intégrées ; il n’y a pas de livre d’évaluation séparé."), body_size)
    index_parts = section_title("Session index by module", "Index des séances par module", body_size)
    for module in content["modules"]:
        index_parts += txt(f"Module {module['number']} · {module['title_en']}", body_size, INK, "bold") + lb() + txt(module["title_fr"], body_size, GREEN) + lb()
        refs = []
        for sid in module["session_ids"]:
            record = next(record for record in content["sessions"] if record["session"]["id"] == sid)
            refs.append(f"{sid} ({record['student_pages'][0]}–{record['student_pages'][1]})")
        index_parts += txt(" · ".join(refs), body_size, INK) + lb() + rule() + v(1)
    pages[3] = index_parts
    pages[4] = section_title("Continuity and placement", "Continuité et placement", body_size) + \
        pair_text(cb.pair(f"This level follows {level.get('previous_level') or 'the first level'}. Review prerequisites before every new concept.", f"Ce niveau suit {level.get('previous_level') or 'le premier niveau'}. Révise les prérequis avant chaque nouveau concept."), body_size) + v(2) + \
        pair_text(cb.pair("Official curriculum certification is not claimed. The correspondence register remains not_certified.", "Aucune certification officielle du programme n’est revendiquée. Le registre de correspondance reste not_certified."), body_size) + v(3) + \
        pair_text(cb.pair(f"Source commit: {source_commit}", f"Commit des sources : {source_commit}"), body_size) + lb() + pair_text(cb.pair("Date: 2027-01-01", "Date : 2027-01-01"), body_size) + v(3) + instruction_guide(content, body_size)
    return pages


def bridge_pages(content: dict[str, Any], body_size: float) -> dict[int, str]:
    level = content["level"]
    code = level["code"]
    entry = content["entry_test"]
    pages: dict[int, str] = {}
    pages[5] = section_title(content["bridge"]["title_en"], content["bridge"]["title_fr"], body_size, "Outside the 35 weekly sessions") + \
        pair_text(cb.pair("Essential gestures: one upper bead and four lower beads on every rod; clear, complement to 5, complement to 10.", "Gestes essentiels : une bille supérieure et quatre billes inférieures par tige ; effacer, complément à 5, complément à 10."), body_size) + v(2) + \
        pair_text(cb.pair("Review place value, addition, subtraction and the previous level’s bead gestures before placement.", "Révise la valeur de position, l’addition, la soustraction et les gestes de boulier du niveau précédent avant le placement."), body_size) + v(3) + image("../../commun/mascots/school.svg", 65)
    pages[6] = section_title("Bridge guided practice", "Pratique guidée de la passerelle", body_size) + \
        pair_text(cb.pair("Teacher demonstrates; learners copy the bead state, then explain each digit aloud in English and French.", "L’enseignant démontre ; les élèves copient l’état du boulier puis expliquent chaque chiffre à l’anglais et en français."), body_size) + v(2) + \
        card(pair_text(cb.pair("No score is awarded on these pages. The entry test follows on pages 7–8.", "Aucun point n’est attribué à ces pages. Le test d’entrée suit aux pages 7–8."), body_size), fill=WHITE) + v(3) + image("../../commun/mascots/home.svg", 55)
    entry_items = entry["items"]
    pages[7] = section_title("Entry test — items 1–2", "Test d’entrée — items 1–2", body_size, "Outside the 35 sessions · 5 points per item") + "".join(item_block(item, body_size) + v(2) for item in entry_items[:2])
    pages[8] = section_title("Entry test — items 3–4 and placement", "Test d’entrée — items 3–4 et placement", body_size, "20 points total") + "".join(item_block(item, body_size) + v(2) for item in entry_items[2:]) + rubric_block({"max_points": 20, "duration_minutes": 0}, body_size) + v(2) + \
        "".join(pair_text(band["action"], body_size) + rule() + v(1) for band in entry["placement_bands"])
    return pages


def teacher_bridge_pages(content: dict[str, Any], body_size: float) -> dict[int, str]:
    entry = content["entry_test"]
    previous = content["level"].get("previous_level") or "first level"
    pages: dict[int, str] = {}
    pages[5] = section_title("Placement guide", "Guide de placement", body_size, "Teacher manual · bridge module") + \
        pair_text(cb.pair(f"Review {previous} foundations before placing a new learner. Use the previous level’s session pages and bead states.", f"Révise les fondamentaux de {previous} avant de placer un nouvel élève. Utilise les pages et états de boulier du niveau précédent."), body_size) + v(2) + \
        pair_text(cb.pair("Demonstrate clearing, complement to 5 and complement to 10 with the code-drawn 1:4 soroban.", "Démontre l’effacement, le complément à 5 et le complément à 10 avec le boulier 1:4 dessiné en code."), body_size) + v(2) + common_errors_block({"common_errors": [cb.pair("If a rod does not contain one upper and four lower beads, stop and rebuild it.", "Si une tige ne contient pas une bille supérieure et quatre inférieures, arrête et reconstruis-la.") ]}, body_size)
    pages[6] = section_title("Prerequisite checklist", "Liste de contrôle des prérequis", body_size) + "".join(pair_text(cb.pair(text, text_fr), body_size) + rule() + v(1) for text, text_fr in [
        ("Read every rod and identify its digit.", "Lis chaque tige et identifie son chiffre."),
        ("Clear and rebuild a rod without moving the decimal marker.", "Efface et reconstruis une tige sans déplacer le marqueur décimal."),
        ("Use complement to 5 and complement to 10 in a column.", "Utilise le complément à 5 et le complément à 10 dans une colonne."),
        ("Explain addition and subtraction with a bead model.", "Explique l’addition et la soustraction avec un modèle de billes."),
    ])
    pages[7] = section_title("Entry test key — items 1–2", "Corrigé du test d’entrée — items 1–2", body_size) + "".join(item_block(item, body_size, show_answer=True, compact=True) + v(2) for item in entry["items"][:2]) + rubric_block({"max_points": 20}, body_size, True)
    pages[8] = section_title("Entry test key — items 3–4 and placement", "Corrigé du test d’entrée — items 3–4 et placement", body_size) + "".join(item_block(item, body_size, show_answer=True, compact=True) + v(2) for item in entry["items"][2:]) + \
        "".join(pair_text(band["action"], body_size) + rule() + v(1) for band in entry["placement_bands"])
    return pages


def module_overview_page(content: dict[str, Any], module: dict[str, Any], body_size: float, teacher: bool = False) -> str:
    parts = section_title(module["title_en"], module["title_fr"], body_size, f"Module {module['number']} · overview page {module['overview_page']}")
    techniques = cb.bilingual_list([{"en": cb.technique_label(t, "en"), "fr": cb.technique_label(t, "fr")} for t in module["abacus_focus"]], "Review the previous module.", "Révise le module précédent.")
    parts += pair_text(techniques, body_size) + v(2)
    for sid in module["session_ids"]:
        record = next(record for record in content["sessions"] if record["session"]["id"] == sid)
        session = record["session"]
        parts += txt(f"{sid} · pages {record['student_pages'][0]}–{record['student_pages'][1]}", body_size, INK, "bold") + lb() + txt(session["title_en"], body_size, INK) + lb() + txt(session["title_fr"], body_size, GREEN) + lb()
    assessment = next((a for a in content["assessments"] if a["id"] == module["assessment_id"]), None)
    if assessment:
        parts += v(2) + pair_text(cb.pair(f"Integrated assessment: {assessment['title_en']} on page {assessment['student_page']}.", f"Évaluation intégrée : {assessment['title_fr']} page {assessment['student_page']}."), body_size)
    parts += v(2) + image("../../commun/mascots/market.svg" if module["number"] % 2 else "../../commun/mascots/school.svg", 48)
    # The module overview stays within its fixed page in both book types.
    # Teacher prerequisites and assessment evidence are already covered by the
    # session scripts and the dedicated correction pages.
    return parts


def balanced_chunks(items: list[Any], page_count: int, capacity: int) -> list[list[Any]]:
    """Spread items over the allocated pages without exceeding a page's capacity."""
    if page_count * capacity < len(items):
        raise ValueError(f"Content capacity exceeded: {len(items)} items, {page_count} pages, capacity {capacity} per page")
    base, extra = divmod(len(items), page_count)
    chunks: list[list[Any]] = []
    start = 0
    for index in range(page_count):
        size = base + (1 if index < extra else 0)
        if size > capacity:
            raise ValueError("Balanced chunk exceeds page capacity")
        chunks.append(items[start:start + size])
        start += size
    return chunks


def supplement_pages(content: dict[str, Any], body_size: float, teacher: bool = False) -> dict[int, str]:
    pagination = content["manifest"]["final_page_budget"]
    items = []
    for record in content["sessions"]:
        items.extend(record["home_practice"])
    items.extend(content["consolidation"])
    per_page = 4
    has_final_dictation = "final_dictation_page" in pagination
    home_page_count = pagination.get("home_practice_pages", pagination["supplement_pages"])
    chunks = balanced_chunks(items, home_page_count, per_page)
    pages: dict[int, str] = {}
    for offset in range(pagination["supplement_pages"]):
        page_number = pagination["supplement_start"] + offset
        if has_final_dictation and offset == 0:
            final_record = content["sessions"][-1]
            if teacher:
                parts = section_title("Final review dictation key", "Corrigé de la dictée du bilan final", body_size, f"Supplement page {page_number} · answers in red")
                parts += dictation_block(final_record, body_size, teacher=True)
            else:
                parts = section_title("Final review dictation", "Dictée du bilan final", body_size, f"Supplement page {page_number}")
                parts += dictation_block(final_record, body_size, compact=True)
            pages[page_number] = parts
            continue
        chunk_index = offset - 1 if has_final_dictation else offset
        chunk = chunks[chunk_index] if chunk_index < len(chunks) else []
        if teacher:
            parts = section_title("Home practice and consolidation keys", "Corrigés de l’entraînement maison et de la consolidation", body_size, f"Supplement page {page_number} · answers in red")
            if chunk:
                parts += "".join(item_block(item, body_size, show_answer=True, compact=True) + v(1) for item in chunk)
            else:
                parts += card(pair_text(cb.pair("Placement support: revisit the indicated previous-level session and repeat the bead model before new practice.", "Aide au placement : reprends la séance du niveau précédent indiquée et refais le modèle de billes avant de nouveaux exercices."), body_size), fill=LIGHT)
        else:
            parts = section_title("Home practice and consolidation", "Entraînement maison et consolidation", body_size, f"Separate from class time · supplement page {page_number}")
            if chunk:
                parts += "".join(item_block(item, body_size, compact=True) + v(2) for item in chunk)
            else:
                parts += card(pair_text(cb.pair("Additional practice is optional; ask the teacher to select the next session.", "Un entraînement supplémentaire est facultatif ; demande à l’enseignant de choisir la séance suivante."), body_size), fill=LIGHT)
        pages[page_number] = parts
    return pages


def assessment_key_pages(content: dict[str, Any], body_size: float) -> dict[int, str]:
    pagination = content["manifest"]["final_page_budget"]
    assessments = content["assessments"]
    mini = [assessment for assessment in assessments if assessment["type"] == "mini_check"]
    others = [assessment for assessment in assessments if assessment["type"] != "mini_check"]
    # Pair only the one-item mini-checks; every module/final assessment gets
    # its own page so long bilingual prompts and rubrics cannot be clipped.
    chunks = [mini[:2]] + [[assessment] for assessment in mini[2:] + others]
    if len(chunks) != pagination["assessment_key_pages"]:
        raise ValueError(f"Assessment key page map mismatch: {len(chunks)} chunks for {pagination['assessment_key_pages']} pages")
    size = max(10.0, body_size * 0.8)
    pages: dict[int, str] = {}
    for offset, chunk in enumerate(chunks):
        page_number = pagination["assessment_key_start"] + offset
        parts = section_title("Assessment answer keys", "Corrigés des évaluations", size, f"Teacher supplement · page {page_number}")
        for assessment in chunk:
            parts += assessment_panel(assessment, size, teacher=True) + v(2)
        pages[page_number] = parts
    return pages


def regular_answer_key_pages(content: dict[str, Any], body_size: float) -> dict[int, str]:
    pagination = content["manifest"]["final_page_budget"]
    items: list[dict[str, Any]] = []
    for record in content["sessions"]:
        items.extend(record["items"])
        items.extend(record["home_practice"])
    items.extend(content["consolidation"])
    items.extend(content["entry_test"]["items"])
    page_count = pagination["regular_key_pages"]
    chunks = balanced_chunks(items, page_count, (len(items) + page_count - 1) // page_count)
    size = max(9.0, body_size * 0.7)
    pages: dict[int, str] = {}
    for offset, chunk in enumerate(chunks):
        page_number = pagination["regular_key_start"] + offset
        parts = section_title("Session answer keys by item ID", "Corrigés des séances par identifiant", size, f"Teacher supplement · page {page_number}")
        parts += pair_text(cb.pair("Prompts and dictation scripts are on the session pages; use the item ID to find each answer.", "Les énoncés et scripts de dictée sont sur les pages de séance ; utilisez l’identifiant pour trouver chaque réponse."), size)
        def entry(item: dict[str, Any]) -> str:
            unit = item.get("unit")
            unit_text = (" " + unit["en"] + " / " + unit["fr"]) if unit else ""
            return txt(item["id"] + " · " + str(item.get("answer", "")) + unit_text, size, RED, "bold") + lb()
        midpoint = (len(chunk) + 1) // 2
        left = "".join(entry(item) for item in chunk[:midpoint])
        right = "".join(entry(item) for item in chunk[midpoint:])
        parts += grid(left, right, gutter=4)
        pages[page_number] = parts
    return pages


def common_error_pages(content: dict[str, Any], body_size: float) -> dict[int, str]:
    pagination = content["manifest"]["final_page_budget"]
    notes: list[tuple[str, dict[str, str]]] = []
    for record in content["sessions"]:
        sid = record["session"]["id"]
        notes.extend((sid, error) for error in record["common_errors"])
    page_count = pagination["common_error_pages"]
    chunks = balanced_chunks(notes, page_count, (len(notes) + page_count - 1) // page_count)
    size = max(9.0, body_size * 0.7)
    pages: dict[int, str] = {}
    for offset, chunk in enumerate(chunks):
        page_number = pagination["common_error_start"] + offset
        parts = section_title("Common errors and help", "Erreurs fréquentes et aide", size, f"Teacher supplement · page {page_number}")
        for sid, error in chunk:
            parts += f"#grid(columns: (1fr, 1fr), gutter: 3mm, [{txt(sid + ' · ' + error['en'], size, INK)}], [{txt(error['fr'], size, GREEN)}])" + v(1)
        pages[page_number] = parts
    return pages


def glossary_pages(content: dict[str, Any], body_size: float, teacher: bool = False) -> dict[int, str]:
    pagination = content["manifest"]["final_page_budget"]
    glossary_start = pagination.get("teacher_glossary_start", pagination["glossary_start"]) if teacher else pagination["glossary_start"]
    terms = content["glossary"]["terms"]
    per_page = 12 if body_size >= 18 else 20
    chunks = balanced_chunks(terms, pagination["glossary_pages"], per_page)
    pages: dict[int, str] = {}
    # Two columns of complete EN/FR term pairs are substantially more compact
    # than alternating English and French cells in twenty separate rows.  The
    # slightly smaller glossary size keeps all 318 locked terms visible.
    size = 9.0
    for offset in range(pagination["glossary_pages"]):
        page_number = glossary_start + offset
        chunk = chunks[offset] if offset < len(chunks) else []
        parts = section_title("English–French glossary", "Glossaire anglais–français", size, f"Locked 318-term glossary · page {page_number}")
        if chunk:
            midpoint = (len(chunk) + 1) // 2
            def term_cell(term: dict[str, str]) -> str:
                return txt(term["en"], size, INK, "bold") + lb() + txt(term["fr"], size, GREEN) + v(0.5)
            left = "".join(term_cell(term) for term in chunk[:midpoint])
            right = "".join(term_cell(term) for term in chunk[midpoint:])
            parts += grid(left, right, gutter=4)
        else:
            parts += card(pair_text(cb.pair("Terminology lock: 318 terms; no variation is permitted without a new review.", "Verrouillage terminologique : 318 termes ; aucune variation sans nouvelle révision."), size), fill=LIGHT)
        pages[page_number] = parts
    return pages


def make_book_pages(content: dict[str, Any], body_size: float, teacher: bool = False, source_commit: str = "") -> dict[int, str]:
    pagination = content["manifest"]["final_page_budget"]
    pages = front_matter_pages(content, body_size, source_commit)
    if teacher:
        pages.update(teacher_bridge_pages(content, body_size))
    else:
        pages.update(bridge_pages(content, body_size))
    for module in content["modules"]:
        pages[module["overview_page"]] = module_overview_page(content, module, body_size, teacher=teacher)
    for record in content["sessions"]:
        # Attach the actual supplement range for explicit student references.
        record["supplement_page_range"] = [pagination["supplement_start"], pagination["supplement_end"]]
        left, right = record["student_pages"] if not teacher else record["teacher_pages"]
        pages[left] = teacher_page(record, 0, body_size) if teacher else student_page(record, 0, body_size)
        pages[right] = teacher_page(record, 1, body_size) if teacher else student_page(record, 1, body_size)
    pages.update(supplement_pages(content, body_size, teacher=teacher))
    if teacher:
        pages.update(assessment_key_pages(content, body_size))
        pages.update(regular_answer_key_pages(content, body_size))
        pages.update(common_error_pages(content, body_size))
    pages.update(glossary_pages(content, body_size, teacher=teacher))
    expected_total = pagination.get("teacher_total_pages", pagination["total_pages"]) if teacher else pagination["total_pages"]
    expected = set(range(1, expected_total + 1))
    if set(pages) != expected:
        missing = sorted(expected - set(pages))
        extra = sorted(set(pages) - expected)
        raise ValueError(f"Page map mismatch: missing={missing[:10]}, extra={extra[:10]}, count={len(pages)}")
    return pages


def typst_document(content: dict[str, Any], body_size: float, teacher: bool = False, source_commit: str = "") -> str:
    level = content["level"]
    pages = make_book_pages(content, body_size, teacher=teacher, source_commit=source_commit)
    accent = content.get("accent", "008968")
    header = txt("MERIDIAN · OAK INTERNATIONAL SCHOOL", 8, DARK, "bold") + " #h(1fr) " + txt(("MANUEL · " if teacher else "ÉLÈVE · ") + level["code"], 8, GREEN, "bold")
    footer = txt("Édition 2027–2028 · révision visuelle/impression en attente", 8, GREEN) + " #h(1fr) " + "#counter(page).display()"
    # A4 trim plus 3 mm bleed on every side.  The safe content area remains A4
    # with 14 mm margins; page fill extends through the bleed.
    setup = (
        f"#set page(width: 216mm, height: 303mm, margin: 17mm, fill: {color(PAPER)}, header: [{header}], footer: [{footer}])\n"
        f"#set text(font: \"DejaVu Sans\", size: {body_size:g}pt, fill: {color(INK)})\n"
        "#set par(leading: 0.95em)\n"
        f"#set page(numbering: \"1\")\n"
    )
    chunks = [setup]
    for page_number in sorted(pages):
        chunks.append(f"#place(top + left, dx: 0mm, dy: 0mm, block(width: 182mm, height: 269mm, clip: false)[{pages[page_number]}])")
        if page_number < len(pages):
            chunks.append("#pagebreak()")
    return "\n".join(chunks) + "\n"


def cover_pages(content: dict[str, Any], body_size: float, book_type: str, source_commit: str) -> list[str]:
    """Return front, spine and back cover page bodies (without page setup)."""
    level = content["level"]
    code = level["code"]
    pagination = content["manifest"]["final_page_budget"]
    total = pagination.get("teacher_total_pages", pagination["total_pages"]) if book_type == "teacher" else pagination["total_pages"]
    spine_mm = round(math.ceil(total / 2) * 0.1 + 2, 1)
    accent = content.get("accent", "008968")
    type_en = "Student practice book" if book_type == "student" else "Teacher manual"
    type_fr = "Livre de l’élève" if book_type == "student" else "Manuel de l’enseignant"
    collection = "MERIDIAN Abacus mental Maths Collection"
    front = (
        txt("OAK INTERNATIONAL SCHOOL × Abacus International Center of Benin", body_size, DARK, "bold") + lb() + lb()
        + txt(collection, body_size + 7, WHITE, "bold", "DejaVu Serif") + lb() + lb()
        + txt(f"{code} · {level['beninese_class']}", body_size + 4, WHITE, "bold") + lb()
        + txt(type_en, body_size + 2, WHITE, "bold") + lb() + txt(type_fr, body_size + 1, WHITE) + pb()
        + v(4) + image("../assets/cover-soroban.svg", 85) + v(3)
        + txt("Édition 2027–2028", body_size + 1, WHITE, "bold")
    )
    spine_size = max(6.5, body_size * 0.5)
    spine_label = f"MERIDIAN · {code} · {type_en} / {type_fr} · Édition 2027–2028 · dos {spine_mm:g} mm"
    spine = f"#place(center + horizon, rotate(90deg, block(width: 280mm, align(center)[{txt(spine_label, spine_size, WHITE, 'bold')}])))"
    back = (
        txt("Abacus International Center of Benin × Oak International School", body_size, DARK, "bold") + lb() + lb()
        + pair_text(cb.pair("Created by SADIKOU MOUKODDIM, Professor of Mathematics and Abacus", "Créé par SADIKOU MOUKODDIM, Professeur de mathématiques et d’abacus"), body_size) + v(3)
        + pair_text(cb.pair("All rights reserved. Edition 2027–2028.", "Tous droits réservés. Édition 2027–2028."), body_size) + v(2)
        + pair_text(cb.pair(f"Source commit: {source_commit}", f"Commit des sources : {source_commit}"), body_size) + v(2)
        + card(pair_text(cb.pair("Visual and print review pending; not a certification of official curriculum alignment.", "Révision visuelle et impression en attente ; aucune certification officielle du programme."), body_size), fill=WHITE)
    )
    return [front, spine, back]


def cover_typst(content: dict[str, Any], body_size: float, book_type: str, source_commit: str) -> tuple[str, float]:
    level = content["level"]
    pagination = content["manifest"]["final_page_budget"]
    total = pagination.get("teacher_total_pages", pagination["total_pages"]) if book_type == "teacher" else pagination["total_pages"]
    spine_mm = round(math.ceil(total / 2) * 0.1 + 2, 1)
    pages = cover_pages(content, body_size, book_type, source_commit)
    accent = content.get("accent", "008968")
    # Full-bleed dark front/back, light spine.  Images keep their aspect ratio.
    front_setup = f"#set page(width: 216mm, height: 303mm, margin: 17mm, fill: {color(DARK)})\n#set text(font: \"DejaVu Sans\", size: {body_size:g}pt)\n"
    spine_setup = f"#set page(width: {spine_mm + 6:g}mm, height: 303mm, margin: 1mm, fill: {color(ACCENT_SAFE(accent))})\n#set text(font: \"DejaVu Sans\", size: {body_size:g}pt, fill: {color(WHITE)})\n"
    back_setup = f"#set page(width: 216mm, height: 303mm, margin: 17mm, fill: {color(PAPER)})\n#set text(font: \"DejaVu Sans\", size: {body_size:g}pt, fill: {color(INK)})\n"
    # Front text is white on dark; back text uses the normal ink/green palette.
    front_body = pages[0]
    spine_body = pages[1]
    back_body = pages[2]
    return front_setup + front_body + "\n#pagebreak()\n" + spine_setup + spine_body + "\n#pagebreak()\n" + back_setup + back_body + "\n", spine_mm


def ACCENT_SAFE(accent: str) -> str:
    # Accent is decorative; dark green provides the spine background while the
    # level accent is printed as a rule/label elsewhere.
    return DARK
