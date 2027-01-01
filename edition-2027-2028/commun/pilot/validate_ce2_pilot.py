#!/usr/bin/env python3
"""Independent validation of the L05-S02 CE2 review pilot.

This script intentionally does not call the simulator's own validate_simulation()
or the pilot generator.  It recomputes arithmetic with Decimal, replays every
recorded bead action by column, checks the SVG bead elements, verifies dictation
word forms, and inspects the two Typst-produced review PDFs.  A PASS is evidence
for review generation only; it is not official curriculum certification, final
print approval, or approval of the maquette's own final print/PDF review.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

import pymupdf

BASE = Path(__file__).resolve().parent
COMMUN = BASE.parent
EDITION = COMMUN.parent
REVIEW = EDITION / "review"
PILOT_JSON = BASE / "ce2-pilot.json"
PROGRESSION = COMMUN / "progression.json"
GLOSSARY = COMMUN / "glossary.json"
DATE = "2027-01-01"
SESSION_ID = "L05-S02"
DECIMAL_COMMA = re.compile(r"(?<!\d)\d+,\d{1,2}(?!\d)")
SPACE_THOUSANDS = re.compile(r"(?<!\d)\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)")
NUMBER_RE = re.compile(r"\d+(?:\.\d+)?")


class Checks:
    def __init__(self):
        self.errors: dict[str, list[str]] = {}
        self.counts: dict[str, int] = {}

    def expect(self, category: str, condition: bool, message: str):
        if not condition:
            self.errors.setdefault(category, []).append(message)

    def count(self, category: str, amount: int = 1):
        self.counts[category] = self.counts.get(category, 0) + amount

    def report(self):
        categories = [
            "approval_and_scope",
            "exercise_arithmetic_and_bounds",
            "prerequisites_and_techniques",
            "soroban_state_invariants",
            "bead_action_replay_and_columns",
            "dictation_terms_and_keys",
            "bilingual_notation_and_rubrics",
            "contrast_and_brand_evidence",
            "svg_1_to_4_and_visual_data",
            "typst_pdf_bounds_fonts_and_answer_separation",
            "unauthorized_deliverables",
        ]
        results = []
        for category in categories:
            errors = self.errors.get(category, [])
            results.append({
                "check": category,
                "status": "PASS" if not errors else "FAIL",
                "error_count": len(errors),
                "errors": errors,
            })
        return results


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def places(text: str) -> int:
    if not NUMBER_RE.fullmatch(text):
        raise ValueError(f"Unsupported number notation: {text!r}")
    return len(text.partition(".")[2])


def decimal(text: str) -> Decimal:
    places(text)
    return Decimal(text)


def bead_counts(digit: int) -> tuple[int, int]:
    if not isinstance(digit, int) or not 0 <= digit <= 9:
        raise ValueError(f"Invalid rod digit {digit!r}")
    return (1 if digit >= 5 else 0, digit % 5)


def display_digits(digits: list[int], decimal_index: int) -> str:
    integer_digits = digits[:decimal_index] or [0]
    first = next((i for i, digit in enumerate(integer_digits) if digit), len(integer_digits) - 1)
    integer_text = "".join(str(digit) for digit in integer_digits[first:]) or "0"
    if decimal_index == len(digits):
        return integer_text
    return integer_text + "." + "".join(str(digit) for digit in digits[decimal_index:])


def state_value(digits: list[int], decimal_index: int) -> Decimal:
    value = Decimal(0)
    for index, digit in enumerate(digits):
        value += Decimal(digit) * (Decimal(10) ** (decimal_index - 1 - index))
    return value


def check_state(checks: Checks, state: dict, label: str):
    category = "soroban_state_invariants"
    try:
        digits = state["digits"]
        rods = state["rods"]
        rod_count = state["rod_count"]
        decimal_index = state["decimal_index"]
        checks.expect(category, isinstance(digits, list) and len(digits) == rod_count, f"{label}: rod count/digit length mismatch")
        checks.expect(category, isinstance(rods, list) and len(rods) == rod_count, f"{label}: rod records mismatch")
        checks.expect(category, 0 <= decimal_index <= rod_count, f"{label}: decimal index outside rod row")
        if len(digits) != rod_count or len(rods) != rod_count or not 0 <= decimal_index <= rod_count:
            return
        checks.expect(category, state.get("decimal_places") == rod_count - decimal_index, f"{label}: decimal-place count mismatch")
        checks.expect(category, state.get("value") == display_digits(digits, decimal_index), f"{label}: display does not match digits/decimal index")
        actual_value = state_value(digits, decimal_index)
        checks.expect(category, Decimal(str(state["numeric_value"])) == actual_value, f"{label}: numeric value mismatch")
        for index, (digit, rod) in enumerate(zip(digits, rods), start=1):
            upper, lower = bead_counts(digit)
            checks.expect(category, rod.get("rod") == index and rod.get("digit") == digit, f"{label}: rod {index} digit mismatch")
            checks.expect(category, rod.get("upper_beads") == 1 and rod.get("lower_beads") == 4, f"{label}: rod {index} is not exactly 1:4")
            checks.expect(category, (rod.get("upper_active"), rod.get("lower_active")) == (upper, lower), f"{label}: rod {index} active bead counts mismatch")
            checks.expect(category, rod.get("upper_position") == ("toward_bar" if upper else "away_from_bar"), f"{label}: rod {index} upper position mismatch")
            checks.expect(category, rod.get("lower_position") == ("toward_bar" if lower else "away_from_bar"), f"{label}: rod {index} lower position mismatch")
        checks.count(category, 1)
    except (KeyError, TypeError, ValueError, InvalidOperation) as exc:
        checks.expect(category, False, f"{label}: malformed state: {exc}")


def replay_action(checks: Checks, action: dict, replay: list[int], label: str, expected_rod: int | None = None):
    category = "bead_action_replay_and_columns"
    try:
        rod = action["rod"] - 1
        before = action["from_digit"]
        after = action["to_digit"]
        checks.expect(category, isinstance(rod, int) and 0 <= rod < len(replay), f"{label}: invalid action rod")
        if not isinstance(rod, int) or not 0 <= rod < len(replay):
            return
        if expected_rod is not None:
            checks.expect(category, rod + 1 == expected_rod, f"{label}: action changed the wrong column")
        checks.expect(category, replay[rod] == before, f"{label}: discontinuous action at rod {rod + 1}")
        ub, lb = bead_counts(before)
        ua, la = bead_counts(after)
        checks.expect(category, (action["upper_before"], action["lower_before"], action["upper_after"], action["lower_after"]) == (ub, lb, ua, la), f"{label}: bead counts do not match from/to digits")
        gesture = action.get("gesture")
        if gesture == "lower_bead_toward_bar":
            legal = ub == ua and lb + 1 == la and after == before + 1
        elif gesture == "lower_bead_away_from_bar":
            legal = ub == ua and lb - 1 == la and after == before - 1
        elif gesture == "upper_bead_toward_bar":
            legal = lb == la == 0 and ub == 0 and ua == 1 and after == before + 5
        elif gesture == "upper_bead_away_from_bar":
            legal = lb == la == 0 and ub == 1 and ua == 0 and after == before - 5
        elif gesture == "complement_to_5_up":
            legal = (before, after, ub, lb, ua, la) == (4, 5, 0, 4, 1, 0)
        elif gesture == "complement_to_5_down":
            legal = (before, after, ub, lb, ua, la) == (5, 4, 1, 0, 0, 4)
        else:
            legal = False
        checks.expect(category, legal, f"{label}: illegal/unknown bead gesture {gesture!r}")
        replay[rod] = after
        checks.count(category, 1)
    except (KeyError, TypeError, ValueError) as exc:
        checks.expect(category, False, f"{label}: malformed action: {exc}")


def small_number_words(number: int, language: str) -> str:
    """Words needed by this pilot's dictation integer parts (0 through 99)."""
    if not 0 <= number <= 99:
        raise ValueError("The independent dictation checker currently expects integer parts below 100")
    en = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    fr = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize", "dix-sept", "dix-huit", "dix-neuf"]
    if number < 20:
        return (en if language == "en" else fr)[number]
    if language == "en":
        tens = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}
        base = tens[number // 10 * 10]
        return base + (f"-{en[number % 10]}" if number % 10 else "")
    tens = {20: "vingt", 30: "trente", 40: "quarante", 50: "cinquante", 60: "soixante"}
    if number >= 70:
        raise ValueError("French dictation checker only needs the pilot's 20–69 range")
    base = tens[number // 10 * 10]
    return base + (f"-{fr[number % 10]}" if number % 10 else "")


def number_words(text: str, language: str) -> str:
    places(text)
    integer, dot, fractional = text.partition(".")
    result = small_number_words(int(integer), language)
    if dot:
        digits = en_digits = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
        fr_digits = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf"]
        chosen = digits if language == "en" else fr_digits
        result += " point " + " ".join(chosen[int(digit)] for digit in fractional)
    return result


def luminance(hex_color: str) -> float:
    values = [int(hex_color[index:index + 2], 16) / 255 for index in (0, 2, 4)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in values]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(foreground: str, background: str) -> float:
    high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def introduced_before(progression: dict, target_id: str) -> tuple[set[str], str | None]:
    seen: set[str] = set()
    for level in progression["levels"]:
        for session in level["sessions"]:
            if session["id"] == target_id:
                return seen, session["abacus"].get("new_technique")
            new = session["abacus"].get("new_technique")
            if new:
                seen.add(new)
    raise ValueError(f"Session {target_id} not found")


def validate_exercise(checks: Checks, exercise: dict, session: dict, catalog: dict, seen: set[str], current_new: str | None):
    eid = exercise.get("id", "unknown")
    sim = exercise["simulation"]
    category = "exercise_arithmetic_and_bounds"
    try:
        left_text = sim["left"]
        right_text = sim["right"]
        left = decimal(left_text)
        right = decimal(right_text)
        left_places = places(left_text)
        right_places = places(right_text)
        left_integer = int(left * (Decimal(10) ** left_places))
        right_integer = int(right * (Decimal(10) ** right_places))
        expected = left * right
        expected_integer = left_integer * right_integer
        total_places = left_places + right_places
        expected_fixed = f"{expected:.{total_places}f}" if total_places else str(int(expected))
        checks.expect(category, sim["left_integer"] == left_integer and sim["right_integer"] == right_integer, f"{eid}: scaled integer operands are wrong")
        checks.expect(category, sim["left_decimal_places"] == left_places and sim["right_decimal_places"] == right_places, f"{eid}: operand decimal places are wrong")
        checks.expect(category, sim["decimal_places"] == total_places, f"{eid}: total decimal places are wrong")
        checks.expect(category, sim["integer_product"] == str(expected_integer), f"{eid}: integer product is wrong")
        checks.expect(category, sim["expected"] == expected_fixed, f"{eid}: expected display is wrong; expected {expected_fixed}")
        checks.expect(category, Decimal(sim["expected_numeric"]) == expected, f"{eid}: expected numeric value is wrong")
        checks.expect(category, exercise["answer"]["value"] == expected_fixed, f"{eid}: answer key differs from exact arithmetic")
        checks.expect(category, Decimal(str(exercise["answer"]["numeric_value"])) == expected, f"{eid}: answer numeric value differs from exact arithmetic")
        checks.expect(category, len(sim["addition_steps"]) == right_integer, f"{eid}: repeated-addition count does not match scaled multiplier")
        final = sim["final_state"]
        checks.expect(category, final["decimal_index"] == sim["rod_count"] - total_places, f"{eid}: final decimal index is wrong")
        checks.expect(category, final["digits"] == [int(c) for c in str(expected_integer).zfill(sim["rod_count"])], f"{eid}: final beads do not encode the integer product")
        checks.expect(category, final["value"] == expected_fixed, f"{eid}: final state display is wrong")
        checks.expect(category, Decimal(final["numeric_value"]) == expected, f"{eid}: final state numeric value is wrong")
        checks.expect(category, sim["states"] == [sim["initial_state"], *[step["state"] for step in sim["addition_steps"]], final], f"{eid}: state sequence is incomplete or out of order")
        bounds = session["abacus"]["number_bounds"]
        for operand in [left_text, right_text, expected_fixed]:
            value = decimal(operand)
            checks.expect(category, Decimal(str(bounds["min"])) <= value <= Decimal(str(bounds["max"])), f"{eid}: operand/answer {operand} exceeds number bounds")
            checks.expect(category, places(operand) <= bounds["decimal_places_max"], f"{eid}: operand/answer {operand} exceeds decimal bound")
        rods = session["abacus"]["rod_count"]
        checks.expect(category, rods["min"] <= sim["rod_count"] <= rods["max"], f"{eid}: rod count exceeds session bounds")
        checks.expect(category, len(str(expected_integer)) <= sim["rod_count"], f"{eid}: product does not fit the rod row")
        checks.expect(category, exercise["answer"]["status"] == "simulator_verified_review_not_externally_certified", f"{eid}: answer has an unsupported certification status")
        checks.count(category, 1)
    except (KeyError, TypeError, ValueError, InvalidOperation) as exc:
        checks.expect(category, False, f"{eid}: arithmetic validation could not complete: {exc}")
        return

    # Check every recorded state, including every intermediate column snapshot.
    for state in sim["states"]:
        check_state(checks, state, f"{eid}/{state.get('label', 'state')}")
    for column in sim["column_states"]:
        check_state(checks, column, f"{eid}/column-{column.get('column')}/step-{column.get('addition_step')}")

    # Independently replay the action stream and all column arithmetic.  The
    # action and column ranges must be contiguous and cover the complete streams.
    category = "bead_action_replay_and_columns"
    try:
        replay = list(sim["initial_state"]["digits"])
        work = list(replay)
        rod_count = sim["rod_count"]
        add_digits = [int(c) for c in str(left_integer).zfill(rod_count)]
        actions = sim["bead_actions"]
        columns = sim["column_states"]
        action_cursor = 0
        column_cursor = 0
        running = 0
        for step in sim["addition_steps"]:
            repetition = step["repetition"]
            running += left_integer
            start = step["bead_action_start"]
            end = step["bead_action_end"]
            checks.expect(category, start == action_cursor and end >= start, f"{eid}/step-{repetition}: non-contiguous action range")
            checks.expect(category, step["column_state_start"] == column_cursor, f"{eid}/step-{repetition}: non-contiguous column range")
            checks.expect(category, Decimal(step["running_total"]) == running, f"{eid}/step-{repetition}: running total is wrong")
            checks.expect(category, Decimal(step["state"]["numeric_value"]) == running, f"{eid}/step-{repetition}: state total is wrong")
            step_columns = columns[step["column_state_start"]:step["column_state_end"]]
            checks.expect(category, len(step_columns) == rod_count, f"{eid}/step-{repetition}: not every column was recorded")
            checks.expect(category, [c["column"] for c in step_columns] == list(range(rod_count, 0, -1)), f"{eid}/step-{repetition}: columns are not right-to-left")
            incoming = 0
            for column in step_columns:
                rod_number = column["column"]
                index = rod_number - 1
                old = work[index]
                add_digit = add_digits[index]
                total = old + add_digit + incoming
                new = total % 10
                outgoing = total // 10
                checks.expect(category, column["addition_step"] == repetition, f"{eid}/column-{rod_number}: wrong addition-step label")
                checks.expect(category, (column["before_digit"], column["add_digit"], column["incoming_carry"]) == (old, add_digit, incoming), f"{eid}/step-{repetition}/column-{rod_number}: column inputs are wrong")
                checks.expect(category, (column["column_total"], column["result_digit"], column["carry"]) == (total, new, outgoing), f"{eid}/step-{repetition}/column-{rod_number}: column arithmetic is wrong")
                action_start = column["action_start"]
                action_end = column["action_end"]
                checks.expect(category, action_start == action_cursor and action_end >= action_start, f"{eid}/step-{repetition}/column-{rod_number}: non-contiguous action range")
                for action in actions[action_cursor:action_end]:
                    checks.expect(category, action.get("addition_step") == repetition, f"{eid}/step-{repetition}/column-{rod_number}: action has wrong step")
                    replay_action(checks, action, replay, f"{eid}/step-{repetition}/column-{rod_number}", expected_rod=rod_number)
                action_cursor = action_end
                work[index] = new
                checks.expect(category, replay == work, f"{eid}/step-{repetition}/column-{rod_number}: bead replay differs from column result")
                checks.expect(category, column["digits"] == work, f"{eid}/step-{repetition}/column-{rod_number}: column snapshot differs from result")
                incoming = outgoing
            checks.expect(category, incoming == 0, f"{eid}/step-{repetition}: unhandled final carry")
            checks.expect(category, action_cursor == end, f"{eid}/step-{repetition}: not all step actions were assigned to columns")
            checks.expect(category, work == step["state"]["digits"] and replay == step["state"]["digits"], f"{eid}/step-{repetition}: addition state differs from replay")
            column_cursor = step["column_state_end"]
        checks.expect(category, action_cursor == len(actions) and column_cursor == len(columns), f"{eid}: action/column streams have uncovered entries")
        checks.expect(category, replay == final["digits"] and work == final["digits"], f"{eid}: final replay does not match final beads")
        checks.expect(category, Decimal(running) == expected_integer, f"{eid}: repeated additions do not produce the integer product")
    except (KeyError, TypeError, ValueError, InvalidOperation, IndexError) as exc:
        checks.expect(category, False, f"{eid}: independent replay could not complete: {exc}")

    # Technique and prerequisite checks are independent of the generator's own
    # prerequisite_check flag.
    category = "prerequisites_and_techniques"
    technique = exercise["technique"]
    allowed = session["abacus"]["techniques_allowed"]
    checks.expect(category, technique in allowed, f"{eid}: technique {technique} is not allowed in the session")
    required = [technique, *catalog[technique]["prerequisites"]]
    for required_technique in required:
        checks.expect(category, required_technique in seen or required_technique == current_new, f"{eid}: {required_technique} was not introduced before/in this session")
    checks.expect(category, exercise["prerequisite_check"]["required_techniques"] == required, f"{eid}: recorded prerequisite list is incomplete")
    checks.expect(category, exercise["prerequisite_check"]["status"] == "PASS", f"{eid}: recorded prerequisite check is not PASS")
    checks.expect(category, current_new is None or current_new in allowed, f"{eid}: new technique is not allowed")
    checks.count(category, 1)


def validate_svg(checks: Checks, path: Path, expected_states: list[dict], label: str):
    category = "svg_1_to_4_and_visual_data"
    try:
        root = ET.parse(path).getroot()
        groups = [element for element in root.iter() if element.tag.endswith("g") and "data-state-index" in element.attrib]
        checks.expect(category, len(groups) == len(expected_states), f"{label}: SVG state count differs from expected visual states")
        for index, (group, state) in enumerate(zip(groups, expected_states)):
            digits = state["digits"]
            decimal_index = state["decimal_index"]
            checks.expect(category, group.attrib.get("data-digits") == "".join(map(str, digits)), f"{label}/state-{index}: SVG digits differ")
            checks.expect(category, group.attrib.get("data-decimal-index") == str(decimal_index), f"{label}/state-{index}: SVG decimal index differs")
            rods = [child for child in list(group) if child.tag.endswith("g") and "data-rod" in child.attrib]
            checks.expect(category, len(rods) == len(digits), f"{label}/state-{index}: SVG rod count differs")
            all_beads = [element for element in group.iter() if "data-bead-type" in element.attrib]
            checks.expect(category, len(all_beads) == len(digits) * 5, f"{label}/state-{index}: SVG does not contain exactly five beads per rod")
            for rod_index, (rod_group, digit) in enumerate(zip(rods, digits), start=1):
                upper, lower = bead_counts(digit)
                checks.expect(category, rod_group.attrib.get("data-rod") == str(rod_index) and rod_group.attrib.get("data-digit") == str(digit), f"{label}/state-{index}/rod-{rod_index}: SVG rod metadata differs")
                beads = [child for child in list(rod_group) if "data-bead-type" in child.attrib]
                upper_beads = [bead for bead in beads if bead.attrib.get("data-bead-type") == "upper"]
                lower_beads = [bead for bead in beads if bead.attrib.get("data-bead-type") == "lower"]
                checks.expect(category, len(upper_beads) == 1 and len(lower_beads) == 4, f"{label}/state-{index}/rod-{rod_index}: SVG is not 1:4")
                if len(upper_beads) == 1:
                    bead = upper_beads[0]
                    expected_position = "toward_bar" if upper else "away_from_bar"
                    checks.expect(category, bead.attrib.get("data-position") == expected_position and bead.attrib.get("data-active") == str(upper), f"{label}/state-{index}/rod-{rod_index}: upper bead position differs")
                if len(lower_beads) == 4:
                    ordered = sorted(lower_beads, key=lambda bead: int(bead.attrib["data-bead-index"]))
                    expected_active = [1] * lower + [0] * (4 - lower)
                    checks.expect(category, [int(bead.attrib["data-active"]) for bead in ordered] == expected_active, f"{label}/state-{index}/rod-{rod_index}: lower active beads differ")
                    for bead in ordered:
                        expected_position = "toward_bar" if bead.attrib["data-active"] == "1" else "away_from_bar"
                        checks.expect(category, bead.attrib.get("data-position") == expected_position, f"{label}/state-{index}/rod-{rod_index}: lower bead position differs")
            markers = [child for child in list(group) if child.attrib.get("class") == "decimal-marker"]
            checks.expect(category, len(markers) == 1, f"{label}/state-{index}: SVG must have one separate decimal marker")
            checks.count(category, 1)
    except (OSError, ET.ParseError, KeyError, TypeError, ValueError) as exc:
        checks.expect(category, False, f"{label}: SVG validation could not complete: {exc}")


def pdf_text_and_checks(checks: Checks, path: Path, expected_pages: int, label: str) -> str:
    category = "typst_pdf_bounds_fonts_and_answer_separation"
    try:
        document = pymupdf.open(path)
        checks.expect(category, len(document) == expected_pages, f"{label}: expected {expected_pages} pages, found {len(document)}")
        text_parts = []
        margin = 3 / 25.4 * 72
        for page_number, page in enumerate(document, start=1):
            checks.expect(category, abs(page.rect.width - 595.276) < 1 and abs(page.rect.height - 841.89) < 1, f"{label}/page-{page_number}: not A4 review dimensions")
            safe = pymupdf.Rect(margin, margin, page.rect.width - margin, page.rect.height - margin)
            blocks = [block for block in page.get_text("blocks") if block[4].strip()]
            for block in blocks:
                rect = pymupdf.Rect(block[:4])
                checks.expect(category, safe.contains(rect), f"{label}/page-{page_number}: text outside 3 mm safe area: {block[4][:50]!r}")
            for index, first in enumerate(blocks):
                for second in blocks[index + 1:]:
                    intersection = pymupdf.Rect(first[:4]) & pymupdf.Rect(second[:4])
                    checks.expect(category, intersection.is_empty or intersection.get_area() <= 2, f"{label}/page-{page_number}: overlapping text blocks")
            for drawing in page.get_drawings():
                checks.expect(category, page.rect.contains(drawing["rect"]), f"{label}/page-{page_number}: vector drawing outside page")
            for font in page.get_fonts(full=True):
                try:
                    extracted = document.extract_font(font[0])
                    checks.expect(category, bool(extracted[3]), f"{label}/page-{page_number}: font is not embedded: {font[3]}")
                except Exception as exc:
                    checks.expect(category, False, f"{label}/page-{page_number}: font inspection failed: {exc}")
            text_parts.append(page.get_text())
        document.close()
        checks.count(category, 1)
        return "\n".join(text_parts)
    except Exception as exc:
        checks.expect(category, False, f"{label}: PDF validation could not complete: {exc}")
        return ""


def main() -> None:
    checks = Checks()
    pilot = read_json(PILOT_JSON)
    progression = read_json(PROGRESSION)
    glossary = read_json(GLOSSARY)
    session = next(item for level in progression["levels"] for item in level["sessions"] if item["id"] == SESSION_ID)
    catalog = {item["id"]: item for item in progression["technique_catalog"]}

    # Approval and scope metadata.
    category = "approval_and_scope"
    gate = pilot.get("gate_4", {})
    checks.expect(category, gate.get("user_approved") is True and gate.get("approved_at") == DATE and gate.get("decision") == "confirm_approve", "Gate 4 conversational approval is not recorded")
    checks.expect(category, gate.get("official_curriculum_certification") is False, "Gate 4 pilot must not claim official certification")
    checks.expect(category, gate.get("final_covers_books_and_print_ready_pdfs_approved") is False, "Gate 4 pilot must not claim final deliverable approval")
    checks.expect(category, pilot.get("source", {}).get("session_id") == SESSION_ID, "Pilot is not restricted to L05-S02")
    checks.expect(category, pilot.get("source", {}).get("progression_sha256") == hashlib.sha256(PROGRESSION.read_bytes()).hexdigest(), "Pilot progression hash is stale")
    checks.expect(category, pilot.get("status") == "GATE_4_PILOT_REVIEW_GENERATED_PROMOTED_CANDIDATE_REVIEW_APPROVED_PRINT_PENDING", "Pilot status must identify the approved promoted candidate with final print pending")
    checks.expect(category, pilot.get("visual_print_review") == "PROMOTED_CANDIDATE_VERSION_VISUAL_REVIEW_APPROVED_FINAL_PRINT_PENDING", "Pilot must record promoted-candidate visual approval with final print pending")
    visual_review = pilot.get("visual_review", {})
    checks.expect(category, visual_review.get("user_approved") is True and visual_review.get("approved_at") == DATE and visual_review.get("decision") == "approve_visual_review" and visual_review.get("selection") == "approve_visual_candidates" and visual_review.get("promotion_decision") == "promote", "Promoted pilot visual approval metadata is incomplete")
    checks.expect(category, visual_review.get("session_id") == SESSION_ID and visual_review.get("review_artifacts") == ["review/ce2-pilot-student-review.pdf", "review/ce2-pilot-teacher-review.pdf"], "Redesigned visual review must name exactly the two L05-S02 review PDFs")
    checks.expect(category, visual_review.get("applies_to") == "institutional_redesign_pilot_review_PDFs", "Pilot visual approval must be limited to the institutional redesign")
    checks.expect(category, visual_review.get("final_print_approval") is False and visual_review.get("final_covers_books_audio_and_other_sessions_approved") is False, "Redesigned visual review exceeds its scope")
    approved_hashes = visual_review.get("approved_artifact_sha256", {})
    checks.expect(category, set(approved_hashes) == {"review/ce2-pilot-student-review.pdf", "review/ce2-pilot-teacher-review.pdf"}, "Pilot visual approval must bind its two exact PDF hashes")
    previous_pilot_review = visual_review.get("previous_visual_review", {})
    checks.expect(category, previous_pilot_review.get("selection") == "approve_all_four" and len(previous_pilot_review.get("approved_artifact_sha256", {})) == 2, "Original two-PDF institutional decision must be preserved")
    for relative, expected_hash in approved_hashes.items():
        artifact = EDITION / relative
        checks.expect(category, artifact.is_file() and hashlib.sha256(artifact.read_bytes()).hexdigest() == expected_hash, f"Approved pilot PDF changed or is missing: {relative}; fresh visual approval is required")
    institutional_review = progression.get("subsequent_approvals", {}).get("institutional_redesign_visual_review", {})
    institutional_hashes = institutional_review.get("approved_artifact_sha256", {})
    checks.expect(category, institutional_review.get("user_approved") is True and institutional_review.get("selection") == "approve_visual_candidates" and institutional_review.get("promotion_decision") == "promote" and len(institutional_hashes) == 4, "Canonical promoted four-PDF institutional visual approval is missing or incomplete")
    previous_institutional_review = institutional_review.get("previous_visual_review", {})
    checks.expect(category, previous_institutional_review.get("selection") == "approve_all_four" and len(previous_institutional_review.get("approved_artifact_sha256", {})) == 4, "Original four-PDF institutional decision must be preserved")
    checks.expect(category, institutional_review.get("final_print_approval") is False and institutional_review.get("final_covers_books_audio_and_other_sessions_approved") is False, "Institutional visual approval exceeds its scope")
    for relative, expected_hash in institutional_hashes.items():
        artifact = EDITION / relative
        checks.expect(category, artifact.is_file() and hashlib.sha256(artifact.read_bytes()).hexdigest() == expected_hash, f"Approved institutional PDF changed or is missing: {relative}; fresh visual approval is required")
    historical_review = pilot.get("historical_visual_review", {})
    checks.expect(category, historical_review.get("user_approved") is True and historical_review.get("decision") == "approve_visual_review" and historical_review.get("approved_at") == DATE, "Historical pre-redesign visual approval is not preserved")
    checks.expect(category, historical_review.get("applies_to") == "pre_redesign_review_PDFs", "Historical visual approval must be explicitly limited to the pre-redesign PDFs")
    checks.expect(category, pilot.get("final_print_review") == "PENDING", "Final print review must remain pending")
    checks.expect(category, pilot.get("glossary_lock", {}).get("locked") is True and pilot.get("glossary_lock", {}).get("status") == glossary["lock"]["status"], "Glossary lock metadata differs")
    canonical_terms = json.dumps(glossary["terms"], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    checks.expect(category, hashlib.sha256(canonical_terms).hexdigest() == glossary["terms_sha256"], "Locked glossary term hash does not verify")
    checks.expect(category, pilot.get("glossary_lock", {}).get("terms_sha256") == glossary["terms_sha256"], "Pilot glossary hash differs from locked glossary")
    checks.expect(category, len(glossary["terms"]) == 318, "The locked glossary no longer has 318 terms")
    checks.count(category, 1)

    seen, current_new = introduced_before(progression, SESSION_ID)
    core = pilot["core_exercises"]
    home = pilot["home_practice"]["items"]
    dictation = pilot["dictation"]["items"]
    checks.expect("approval_and_scope", len(core) == 6 and len(home) == 6 and len(dictation) == 6, "Pilot must contain six core, six home, and six dictation items")
    for exercise in [*core, *home]:
        validate_exercise(checks, exercise, session, catalog, seen, current_new)

    # Dictation scripts, exact numeric word forms, and corresponding keys.
    category = "dictation_terms_and_keys"
    core_by_id = {item["id"]: item for item in core}
    checks.expect(category, len({item["id"] for item in dictation}) == 6, "Dictation IDs are not unique")
    checks.expect(category, pilot["dictation"]["duration_seconds"] == session["dictation"]["duration_seconds"] == 72, "Dictation duration differs from the approved session bound")
    checks.expect(category, pilot["dictation"]["audio_generated"] is False, "Pilot must not claim audio was generated")
    for index, item in enumerate(dictation, start=1):
        expected_id = f"{SESSION_ID}-D{index:02d}"
        checks.expect(category, item["id"] == expected_id and item["exercise_id"] in core_by_id, f"{item.get('id')}: invalid dictation link")
        exercise = core_by_id.get(item["exercise_id"])
        if exercise is None:
            continue
        checks.expect(category, item["target"] == exercise["answer"]["value"], f"{item['id']}: dictation target differs from exercise key")
        checks.expect(category, item["operation"]["en"] == exercise["prompt"]["en"].replace(" = ?", "") and item["operation"]["fr"] == exercise["prompt"]["fr"].replace(" = ?", ""), f"{item['id']}: spoken operation differs from prompt")
        checks.expect(category, item["seconds"] == session["dictation"]["seconds_per_term"] == 12, f"{item['id']}: seconds per term differs")
        expected_words = {
            "en": number_words(item["target"], "en"),
            "fr": number_words(item["target"], "fr"),
        }
        checks.expect(category, item["target_words"] == expected_words, f"{item['id']}: bilingual number words are wrong; expected {expected_words}")
        checks.expect(category, bool(item["spoken"]["en"].strip()) and bool(item["spoken"]["fr"].strip()), f"{item['id']}: spoken script is incomplete")
        checks.expect(category, item["answer_status"] == "simulator_verified_review_not_externally_certified", f"{item['id']}: unsupported answer status")
        checks.count(category, 1)

    # Rubrics, EN/FR pairs, and English decimal notation in both languages.
    category = "bilingual_notation_and_rubrics"
    for exercise in [*core, *home]:
        eid = exercise["id"]
        rubric = exercise["answer"]["rubric"]
        expected_points = 5 if exercise in core else 2
        checks.expect(category, sum(item["points"] for item in rubric) == expected_points, f"{eid}: rubric points do not add up")
        checks.expect(category, len(rubric) == (4 if exercise in core else 2), f"{eid}: rubric criteria count is wrong")
        for field in ["prompt", "instruction"]:
            checks.expect(category, isinstance(exercise[field], dict) and bool(exercise[field].get("en", "").strip()) and bool(exercise[field].get("fr", "").strip()), f"{eid}: missing bilingual {field}")
        checks.expect(category, isinstance(exercise["answer"]["working"], dict) and bool(exercise["answer"]["working"].get("en", "").strip()) and bool(exercise["answer"]["working"].get("fr", "").strip()), f"{eid}: missing bilingual working")
        checks.count(category, 1)
    timing = pilot["teacher_script"]["timing"]
    checks.expect(category, sum(item["duration_minutes"] for item in timing) == 45 and pilot["teacher_script"]["total_minutes"] == 45, "Teacher sequence does not total 45 minutes")
    checks.expect(category, pilot["teacher_script"]["installation_and_packup_included"] is True, "Teacher sequence omits installation/pack-up")
    for item in timing:
        checks.expect(category, item["end_minute"] - item["start_minute"] == item["duration_minutes"], "Teacher timing interval is inconsistent")
        checks.expect(category, bool(item["title"].get("en")) and bool(item["title"].get("fr")) and bool(item["steps"].get("en")) and bool(item["steps"].get("fr")), "Teacher timing lacks bilingual content")
    def scan_notation(value, path="pilot"):
        if isinstance(value, dict):
            for key, child in value.items():
                scan_notation(child, f"{path}/{key}")
        elif isinstance(value, list):
            for index, child in enumerate(value):
                scan_notation(child, f"{path}/{index}")
        elif isinstance(value, str):
            checks.expect(category, not DECIMAL_COMMA.search(value), f"{path}: decimal comma found in {value!r}")
            checks.expect(category, not SPACE_THOUSANDS.search(value), f"{path}: space-separated thousands found in {value!r}")
    scan_notation(pilot)
    checks.count(category, 1)

    # Text contrast and unchanged supplied-logo evidence.  Bead fill colours are
    # graphical objects with dark strokes, not small text; only text fills are
    # subjected to the 4.5:1 text threshold here.
    category = "contrast_and_brand_evidence"
    paper = "FFFDF8"
    text_colors = {"10231F", "006B50", "00513E"}
    contrast_values = {}
    for color in sorted(text_colors):
        ratio = contrast_ratio(color, paper)
        contrast_values[color] = round(ratio, 3)
        checks.expect(category, ratio >= 4.5, f"Pilot text colour #{color} on paper has contrast {ratio:.3f}:1")
        checks.count(category, 1)
    for path in sorted((BASE / "states").glob("*.svg")):
        root = ET.parse(path).getroot()
        for element in root.iter():
            if not element.tag.endswith("text"):
                continue
            color = element.attrib.get("fill", "").lstrip("#").upper()
            checks.expect(category, color in text_colors, f"{path.name}: unexpected text colour #{color}")
            if color in text_colors:
                checks.expect(category, contrast_ratio(color, paper) >= 4.5, f"{path.name}: SVG text contrast failure for #{color}")
    brand = read_json(COMMUN / "brand-report.json")
    for asset in brand.get("assets", []):
        asset_path = EDITION.parent / asset["file"]
        actual_hash = hashlib.sha256(asset_path.read_bytes()).hexdigest()
        checks.expect(category, actual_hash == asset["expected_sha256"] == asset["destination_sha256"], f"{asset['role']}: supplied logo hash changed")
        checks.expect(category, asset.get("hash_matches_expected") is True and asset.get("copy_matches_upload") is True, f"{asset['role']}: brand copy evidence is incomplete")
        checks.expect(category, asset.get("conservative_nominal_300dpi_pass") is True and asset.get("fits_conservative_216x303mm_bound") is True, f"{asset['role']}: nominal resolution/bound check failed")
        checks.count(category, 1)
    checks.expect(category, brand.get("final_placement", {}).get("status") == "pending_final_maquette", "Final logo placement must remain pending")
    checks.expect(category, "visual_review" in brand and "next_step" in brand, "Brand report lacks visual-review/next-step limits")

    # SVG drawings are checked against the simulator's recorded states, not just
    # against a visual impression.
    for exercise in core:
        sim = exercise["simulation"]
        expected_states = [sim["initial_state"], *[step["state"] for step in sim["addition_steps"]]]
        carry = next((column for column in sim["column_states"] if column.get("carry")), None)
        if carry:
            expected_states.append(carry)
        expected_states.append(sim["final_state"])
        validate_svg(checks, BASE / exercise["state_svg"], expected_states, exercise["id"])
    blank_state = {"digits": [0] * 5, "decimal_index": 5}
    validate_svg(checks, BASE / "states/blank_soroban.svg", [blank_state], "blank_soroban")

    # Typst/PDF structural checks and answer separation.
    student_path = REVIEW / "ce2-pilot-student-review.pdf"
    teacher_path = REVIEW / "ce2-pilot-teacher-review.pdf"
    checks.expect("typst_pdf_bounds_fonts_and_answer_separation", pilot.get("typst_compile", {}).get("status") == "PASS", "Typst compile report is not PASS")
    student_text = pdf_text_and_checks(checks, student_path, 9, "student review")
    teacher_text = pdf_text_and_checks(checks, teacher_path, 11, "teacher review")
    # Typst/PDF extraction can use Unicode ligatures (for example, ﬁ in
    # "Verified").  NFKC makes key checks independent of that extraction detail.
    student_flat = " ".join(unicodedata.normalize("NFKC", student_text).split())
    teacher_flat = " ".join(unicodedata.normalize("NFKC", teacher_text).split())
    for forbidden in ["Verified answer:", "Answer:", "Target:", "teacher key and states", "Corrigé de l’entraînement maison"]:
        checks.expect("typst_pdf_bounds_fonts_and_answer_separation", forbidden not in student_flat, f"Student review leaks answer-key text: {forbidden}")
    for exercise in [*core, *home]:
        answer = exercise["answer"]["value"]
        # A value may legitimately be another item's operand (H03 uses 2.4),
        # so only explicit key/assignment patterns are evidence of leakage.
        answer_pattern = rf"(?:=|Answer:|Verified answer:|Target:)\s*{re.escape(answer)}(?![\d.])"
        checks.expect("typst_pdf_bounds_fonts_and_answer_separation", not re.search(answer_pattern, student_flat), f"{exercise['id']}: explicit answer value {answer} appears in the student review")
    for exercise in core:
        checks.expect("typst_pdf_bounds_fonts_and_answer_separation", f"Verified answer: {exercise['answer']['value']}" in teacher_flat, f"{exercise['id']}: teacher key missing from PDF")
        checks.expect("typst_pdf_bounds_fonts_and_answer_separation", exercise["prompt"]["en"] in student_flat, f"{exercise['id']}: student prompt missing from PDF")
    for exercise in home:
        checks.expect("typst_pdf_bounds_fonts_and_answer_separation", f"Answer: {exercise['answer']['value']}" in teacher_flat, f"{exercise['id']}: home key missing from PDF")
    for item in dictation:
        checks.expect("typst_pdf_bounds_fonts_and_answer_separation", item["id"] in student_flat and item["id"] in teacher_flat, f"{item['id']}: dictation ID missing from a review PDF")
        checks.expect("typst_pdf_bounds_fonts_and_answer_separation", item["target_words"]["en"] not in student_flat and item["target_words"]["fr"] not in student_flat, f"{item['id']}: dictation answer words leak into student PDF")
    student_source = (BASE / "ce2-pilot-student.typ").read_text(encoding="utf-8")
    checks.expect("typst_pdf_bounds_fonts_and_answer_separation", "states/L05-S02-" not in student_source, "Student Typst source includes a teacher state diagram")

    # Explicitly reject accidental final/audio deliverables.
    category = "unauthorized_deliverables"
    final = pilot.get("final_deliverables", {})
    for key in ["final_covers_generated", "finished_books_generated", "print_ready_pdfs_generated", "other_sessions_generated", "bridge_and_entry_test_items_generated"]:
        checks.expect(category, final.get(key) is False, f"Unauthorized deliverable flag is not false: {key}")
    audio_extensions = {".mp3", ".wav", ".ogg", ".opus", ".flac", ".aac", ".m4a", ".aiff"}
    audio_files = [str(path) for path in BASE.rglob("*") if path.is_file() and path.suffix.lower() in audio_extensions]
    checks.expect(category, not audio_files, f"Unexpected pilot audio files: {audio_files}")
    checks.expect(category, not list(REVIEW.glob("ce2-pilot-final*")), "A final CE2 pilot deliverable was unexpectedly created")
    checks.count(category, 1)

    results = checks.report()
    failed = [result for result in results if result["status"] == "FAIL"]
    report = {
        "schema_version": "1.0",
        "validated_utc": DATE,
        "status": "PASS" if not failed else "FAIL",
        "scope": "L05-S02 CE2 pilot review generation and simulator verification only, with text-contrast/supplied-logo hash evidence. The historical pre-redesign visual approval and the original institutional approve_all_four decision are preserved separately; the later approve_visual_candidates decision and promote decision cover the four promoted status-label candidate PDFs, bound to their current SHA-256 values. The promoted PDFs retain candidate/pending internal labels because the exact candidate bytes were approved; canonical metadata records the external decision. Any replacement requires revalidation and fresh visual approval. Not official curriculum certification, final books/covers, audio, final logo placement, final print approval, grayscale/crop/bleed certification, or the maquette's own final print/PDF review.",
        "session_id": SESSION_ID,
        "summary": {
            "checks": len(results),
            "passed": len(results) - len(failed),
            "failed": len(failed),
            "core_exercises": len(core),
            "home_practice_items": len(home),
            "dictation_scripts": len(dictation),
            "teacher_minutes": pilot["teacher_script"]["total_minutes"],
            "bead_actions_replayed": checks.counts.get("bead_action_replay_and_columns", 0),
            "states_checked": checks.counts.get("soroban_state_invariants", 0),
            "svg_states_checked": checks.counts.get("svg_1_to_4_and_visual_data", 0),
            "contrast_text_ratios_on_paper": contrast_values,
            "brand_assets_checked": len(brand.get("assets", [])),
            "student_review_pages": 9,
            "teacher_review_pages": 11,
        },
        "checks": results,
        "pending_external_gates": [
            {"gate": "official_curriculum_certification", "status": "PENDING"},
            {"gate": "final_covers_books_and_print_ready_pdfs", "status": "NOT_AUTHORIZED"},
            {"gate": "L05_S02_pre_redesign_rendered_visual_review", "status": "HISTORICAL_APPROVAL_2027-01-01"},
            {"gate": "L05_S02_redesigned_rendered_visual_review", "status": "APPROVED_2027-01-01_VISUAL_ONLY"},
            {"gate": "institutional_redesign_four_PDF_visual_review", "status": "APPROVED_2027-01-01_VISUAL_ONLY"},
            {"gate": "final_print_review", "status": "PENDING"},
            {"gate": "grayscale_crop_bleed_and_final_print_certification", "status": "PENDING"},
            {"gate": "maquette_final_print_and_PDF_review", "status": "PENDING"},
            {"gate": "other_CE2_sessions_and_assessments", "status": "NOT_GENERATED"},
        ],
    }
    write_json(BASE / "ce2-pilot-validation.json", report)
    lines = [
        "# CE2 L05-S02 pilot — independent validation",
        "",
        f"**Status: `{report['status']}`** — {DATE}",
        "",
        report["scope"],
        "",
        "| Check | Status | Errors |",
        "|---|---|---|",
    ]
    for result in results:
        lines.append(f"| {result['check']} | {result['status']} | {result['error_count']} |")
    lines += ["", "## Summary", ""]
    for key, value in report["summary"].items():
        lines.append(f"- {key}: {value}")
    lines += ["", "## Failure details", ""]
    for result in results:
        if result["errors"]:
            lines += [f"### {result['check']}", ""]
            lines += [f"- {error}" for error in result["errors"]]
            lines.append("")
    if not failed:
        lines += ["No independent arithmetic, prerequisite, bead-action, dictation, SVG, notation, or PDF structural errors were found.", ""]
    lines += [
        "## Remaining approval limits",
        "",
        "- Official curriculum equivalence/certification and final placed-logo approval remain pending.",
        "- Final covers, finished books, audio, other CE2 sessions, bridge/entry-test items, and print-ready PDFs are not generated or authorized by this pilot.",
        "- The earlier approval covers only the pre-redesign L05-S02 PDFs. The original institutional approve_all_four decision is preserved in previous_visual_review; the later approve_visual_candidates decision and promotion cover the four promoted candidate PDFs for their exact current hashes. Their candidate/pending internal labels were not edited after approval. Any replacement requires revalidation and fresh visual approval. Final print, grayscale, crop/bleed, and the maquette's own final print/PDF review remain pending. Programmatic PDF checks are not print approval.",
        "",
    ]
    (BASE / "ce2-pilot-validation.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"status": report["status"], "summary": report["summary"]}, ensure_ascii=False))
    for result in failed:
        print("FAIL", result["check"], result["error_count"])
        for error in result["errors"][:12]:
            print("  -", error)
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
