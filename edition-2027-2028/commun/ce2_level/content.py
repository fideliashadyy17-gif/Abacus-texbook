#!/usr/bin/env python3
"""Deterministic, original bilingual content for the MERIDIAN collection.

All arithmetic is generated from the canonical progression and the 1:4 soroban
primitives in commun/pilot/soroban_simulator.py.  The JSON delivered with each
level contains compact state traces and hashes of the complete bead-action
streams.  The validator can regenerate and replay those streams from the
operands; it does not trust a pre-written answer key.

This module generates content only.  It never certifies an official programme,
approves a PDF visually, or marks a book print-ready.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation, localcontext
import hashlib
import json
import math
from pathlib import Path
import random
import sys
from typing import Any, Iterable

BASE = Path(__file__).resolve().parent
COMMUN = BASE.parent
EDITION = COMMUN.parent
PILOT = COMMUN / "pilot"
if str(PILOT) not in sys.path:
    sys.path.insert(0, str(PILOT))

from soroban_simulator import (  # noqa: E402
    Soroban,
    SimulationError,
    bead_counts,
    decimal_places,
    format_number,
    padded_digits,
    validate_action,
)

DATE = "2027-01-01"
SCHEMA_VERSION = "1.0"
_TECHNIQUE_CATALOG = {entry["id"]: entry for entry in json.loads((COMMUN / "progression.json").read_text(encoding="utf-8"))["technique_catalog"]} if (COMMUN / "progression.json").exists() else {}


def technique_label(technique: str, language: str) -> str:
    entry = _TECHNIQUE_CATALOG.get(technique, {})
    return entry.get(f"label_{language}", technique.replace("_", " "))


def pair(en: str, fr: str) -> dict[str, str]:
    return {"en": en, "fr": fr}


def bilingual_list(items: list[dict[str, str]] | None, fallback_en: str, fallback_fr: str) -> dict[str, str]:
    if not items:
        return pair(fallback_en, fallback_fr)
    return pair("; ".join(item["en"] for item in items), "; ".join(item["fr"] for item in items))


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256_value(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def plain(value: Decimal | str | int) -> str:
    value = Decimal(value)
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def fixed(value: Decimal | str | int, places: int) -> str:
    value = Decimal(value)
    quantum = Decimal(1).scaleb(-places)
    return f"{value.quantize(quantum):.{places}f}"


def display(value: Decimal | str | int, places: int | None = None) -> str:
    """English notation in both languages: point and thousands comma."""
    value = Decimal(value)
    text = fixed(value, places) if places is not None else plain(value)
    if "." in text:
        integer, fraction = text.split(".", 1)
    else:
        integer, fraction = text, None
    sign = ""
    if integer.startswith("-"):
        sign, integer = "-", integer[1:]
    groups: list[str] = []
    while len(integer) > 3:
        groups.insert(0, integer[-3:])
        integer = integer[:-3]
    groups.insert(0, integer or "0")
    result = sign + ",".join(groups)
    if fraction is not None:
        result += "." + fraction
    return result


def _en_below_100(number: int) -> str:
    ones = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    if number < 20:
        return ones[number]
    if number < 100:
        ten, unit = divmod(number, 10)
        return tens[ten] + (("-" + ones[unit]) if unit else "")
    raise ValueError(number)


def en_integer(number: int) -> str:
    if number < 100:
        return _en_below_100(number)
    if number < 1000:
        hundred, rest = divmod(number, 100)
        return _en_below_100(hundred) + " hundred" + ((" " + en_integer(rest)) if rest else "")
    if number < 1000000:
        thousand, rest = divmod(number, 1000)
        return en_integer(thousand) + " thousand" + ((" " + en_integer(rest)) if rest else "")
    raise ValueError(number)


def _fr_below_20(number: int) -> str:
    values = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze", "treize", "quatorze", "quinze", "seize", "dix-sept", "dix-huit", "dix-neuf"]
    return values[number]


def _fr_below_100(number: int) -> str:
    if number < 20:
        return _fr_below_20(number)
    if number < 70:
        ten, unit = divmod(number, 10)
        base = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante"}[ten]
        if not unit:
            return base
        if unit == 1:
            return base + " et un"
        return base + "-" + _fr_below_20(unit)
    if number < 80:
        unit = number - 60
        if unit == 10:
            return "soixante-dix"
        if unit == 11:
            return "soixante-et-onze"
        return "soixante-" + _fr_below_20(unit)
    if number < 90:
        unit = number - 80
        if unit == 0:
            return "quatre-vingts"
        return "quatre-vingt-" + _fr_below_20(unit)
    unit = number - 80
    if unit == 10:
        return "quatre-vingt-dix"
    return "quatre-vingt-" + _fr_below_20(unit)


def fr_integer(number: int) -> str:
    if number < 100:
        return _fr_below_100(number)
    if number < 1000:
        hundred, rest = divmod(number, 100)
        if hundred == 1:
            base = "cent"
        else:
            base = _fr_below_20(hundred) + " cent" + ("s" if rest == 0 else "")
        return base + ((" " + fr_integer(rest)) if rest else "")
    if number < 1000000:
        thousand, rest = divmod(number, 1000)
        if thousand == 1:
            base = "mille"
        else:
            thousand_text = fr_integer(thousand)
            # cent takes no s before another numeral such as mille.
            if thousand % 100 == 0 and thousand >= 200 and thousand_text.endswith("cents"):
                thousand_text = thousand_text[:-1]
            base = thousand_text + " mille"
        return base + ((" " + fr_integer(rest)) if rest else "")
    raise ValueError(number)


def words(value: Decimal | str | int, language: str, places: int | None = None) -> str:
    value = Decimal(value)
    text = fixed(value, places) if places is not None else plain(value)
    if "." in text:
        integer_text, fraction_text = text.split(".", 1)
    else:
        integer_text, fraction_text = text, ""
    integer = abs(int(integer_text))
    if language == "en":
        result = en_integer(integer)
        if fraction_text:
            result += " point " + " ".join(_en_below_100(int(digit)) for digit in fraction_text)
        return result
    result = fr_integer(integer)
    if fraction_text:
        result += " point " + " ".join(_fr_below_20(int(digit)) for digit in fraction_text)
    return result


def compact_state(state: dict[str, Any]) -> dict[str, Any]:
    result = {key: state[key] for key in ["label", "kind", "digits", "decimal_index", "value", "numeric_value"] if key in state}
    result["rod_count"] = len(state["digits"])
    return result


def state_digest(states: Iterable[dict[str, Any]]) -> str:
    return sha256_value([compact_state(state) for state in states])


def actions_digest(actions: Iterable[dict[str, Any]]) -> str:
    return sha256_value(list(actions))


def state_from_value(value: Decimal, rods: int, places: int, label: str, kind: str = "final") -> dict[str, Any]:
    if rods < 1 or places < 0 or rods - places < 1:
        raise ValueError("A soroban needs an integer rod and enough rods for the decimal places")
    scaled = int(value * (10 ** places))
    if scaled < 0 or len(str(scaled)) > rods:
        raise ValueError("Value does not fit the requested rod row")
    current = Soroban(rods, padded_digits(scaled, rods), rods - places)
    if current.value() != value:
        raise ValueError("State value does not match the requested decimal value")
    return current.snapshot(label, kind)


def validate_state(state: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    digits = state.get("digits", [])
    rods = state.get("rod_count", len(digits))
    if rods != len(digits) or not 1 <= rods <= 8:
        errors.append("Inconsistent rod count")
    if any(not isinstance(digit, int) or not 0 <= digit <= 9 for digit in digits):
        errors.append("Invalid rod digit")
    index = state.get("decimal_index", rods)
    if not 1 <= index <= rods:
        errors.append("Decimal marker leaves no integer rod")
    for digit in digits:
        upper, lower = bead_counts(digit)
        if (upper, lower) != (1 if digit >= 5 else 0, digit % 5):
            errors.append("Invalid 1:4 bead configuration")
    try:
        current = Soroban(rods, digits, index)
        if plain(current.value()) != plain(state["numeric_value"]):
            errors.append("State numeric value differs from its rods")
        if Decimal(str(state["numeric_value"])) < 0:
            errors.append("Negative intermediate state")
    except (KeyError, SimulationError, InvalidOperation, ValueError) as exc:
        errors.append(f"State validation failed: {exc}")
    return errors


def validate_action_stream(initial: dict[str, Any], final: dict[str, Any], actions: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    replay = list(initial["digits"])
    for action in actions:
        errors.extend(validate_action(action))
        rod = int(action.get("rod", 0)) - 1
        if not 0 <= rod < len(replay):
            errors.append("Action references an invalid rod")
            continue
        if replay[rod] != action.get("from_digit"):
            errors.append(f"Discontinuous bead action at rod {rod + 1}")
        replay[rod] = action.get("to_digit")
    if replay != final["digits"]:
        errors.append("Bead-action replay does not end at the final rod state")
    return errors


def bounds_for(session: dict[str, Any], dictation: bool = False) -> dict[str, Any]:
    abacus = session["abacus"]
    result = {
        "min_rods": abacus["rod_count"]["min"],
        "max_rods": abacus["rod_count"]["max"],
        "max_value": abacus["number_bounds"]["max"],
        "max_decimal_places": abacus["number_bounds"]["decimal_places_max"],
    }
    if dictation:
        dictation_data = session["dictation"]
        result["min_rods"] = max(result["min_rods"], dictation_data["rod_count"]["min"])
        result["max_rods"] = min(result["max_rods"], dictation_data["rod_count"]["max"])
        result["max_value"] = min(result["max_value"], dictation_data["number_max"])
        result["max_decimal_places"] = min(result["max_decimal_places"], dictation_data["decimal_places_max"])
        result["min_digits"] = dictation_data["digits_per_term"]["min"]
        result["max_digits"] = dictation_data["digits_per_term"]["max"]
    return result


def significant_digits(text: str) -> int:
    digits = "".join(character for character in str(text) if character.isdigit())
    return len(digits.lstrip("0")) or 1


def check_bounds(simulation: dict[str, Any], bounds: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    values = [Decimal(str(simulation["left"])), Decimal(str(simulation["expected_numeric"]))]
    if simulation.get("right"):
        values.append(Decimal(str(simulation["right"])))
    if any(abs(value) > Decimal(bounds["max_value"]) for value in values):
        errors.append("A value exceeds the session/dictation bound")
    if any(decimal_places(plain(value)) > bounds["max_decimal_places"] for value in values):
        errors.append("A value exceeds the decimal-place bound")
    if not bounds["min_rods"] <= simulation["rod_count"] <= bounds["max_rods"]:
        errors.append("Simulation rod count is outside the allowed bounds")
    if "min_digits" in bounds:
        for value in values:
            if not bounds["min_digits"] <= significant_digits(plain(value)) <= bounds["max_digits"]:
                errors.append("A dictation term exceeds its digit bound")
    for state in simulation.get("states", []):
        errors.extend(validate_state(state))
    return errors


def run_add_or_subtract(left_text: str, right_text: str, operation: str, technique: str, rods: int | None = None) -> dict[str, Any]:
    """Column addition/subtraction on scaled integers, with legal bead gestures."""
    if operation not in {"add", "subtract"}:
        raise ValueError(operation)
    left, right = Decimal(left_text), Decimal(right_text)
    if left < 0 or right < 0:
        raise ValueError("Negative operands are outside this collection")
    places = max(decimal_places(left_text), decimal_places(right_text))
    left_scaled = int(left * (10 ** places))
    right_scaled = int(right * (10 ** places))
    expected = left + right if operation == "add" else left - right
    if expected < 0:
        raise ValueError("Negative subtraction results are outside this collection")
    result_scaled = int(expected * (10 ** places))
    if rods is None:
        rods = max(2, len(str(max(left_scaled, right_scaled, result_scaled))), places + 1)
    if rods < 1 or rods > 8 or rods - places < 1:
        raise ValueError("Insufficient rods for column arithmetic")
    if len(str(max(left_scaled, right_scaled, result_scaled))) > rods:
        raise ValueError("Operand or result exceeds the rod row")
    current = Soroban(rods, padded_digits(left_scaled, rods), rods)
    initial = current.snapshot("Initial operand state", "initial")
    states = [initial]
    actions: list[dict[str, Any]] = []
    columns: list[dict[str, Any]] = []
    if operation == "add":
        after, column_states, column_actions = current.add_integer(right_scaled, "Add the scaled integers", technique)
        base = len(actions)
        for column in column_states:
            column["action_start"] += base
            column["action_end"] += base
        actions.extend(column_actions)
        columns.extend(column_states)
    else:
        right_digits = padded_digits(right_scaled, rods)
        borrow = 0
        for index in range(rods - 1, -1, -1):
            old = current.digits[index]
            subtract_digit = right_digits[index]
            total = old - subtract_digit - borrow
            if total < 0:
                new = total + 10
                next_borrow = 1
            else:
                new = total
                next_borrow = 0
            start = len(actions)
            if new != old or next_borrow:
                actions.extend(current.set_digit(index, new, carry=bool(next_borrow)))
            columns.append(current.snapshot(
                f"Subtract column {index + 1}", "column", column=index + 1,
                before_digit=old, subtract_digit=subtract_digit,
                borrow_in=borrow, result_digit=new, borrow_out=next_borrow,
                action_start=start, action_end=len(actions), digits_after=list(current.digits),
            ))
            borrow = next_borrow
        if borrow:
            raise ValueError("Subtraction borrow overflow")
        after = current.snapshot("Subtract the scaled integers", "subtraction", technique=technique)
    states.append(after)
    if current.value() != (left_scaled + right_scaled if operation == "add" else left_scaled - right_scaled):
        raise ValueError("Column arithmetic does not match scaled integer arithmetic")
    final = current.with_decimal_index(rods - places)
    if final.value() != expected:
        raise ValueError("Decimal placement does not match the arithmetic result")
    final_state = final.snapshot(f"{operation} result", "final")
    states.append(final_state)
    errors = validate_action_stream(initial, final_state, actions)
    if errors:
        raise ValueError("; ".join(errors))
    for state in states:
        errors.extend(validate_state(state))
    if errors:
        raise ValueError("; ".join(errors))
    return {
        "left": left_text, "right": right_text, "operation": operation,
        "expected": fixed(expected, places), "expected_numeric": plain(expected),
        "decimal_places": places, "rod_count": rods,
        "states": states, "column_states": columns, "bead_actions": actions,
        "initial_state": initial, "final_state": final_state,
        "checks": {"column_arithmetic": "PASS", "decimal_place": "PASS", "rod_bounds": "PASS", "bead_format": "PASS", "action_replay": "PASS"},
    }


def run_product(left_text: str, right_text: str, technique: str, rods: int | None = None) -> dict[str, Any]:
    """Multiply by scaled repeated addition, retaining every intermediate state."""
    left, right = Decimal(left_text), Decimal(right_text)
    if left < 0 or right < 0:
        raise ValueError("Negative multipliers are outside this collection")
    left_places, right_places = decimal_places(left_text), decimal_places(right_text)
    left_integer = int(left * (10 ** left_places))
    right_integer = int(right * (10 ** right_places))
    if right_integer > 100:
        raise ValueError("Multiplier is too large for a concise repeated-addition trace")
    expected_integer = left_integer * right_integer
    places = left_places + right_places
    if rods is None:
        rods = max(2, len(str(expected_integer)) if expected_integer else 1, places + 1)
    if rods < 1 or rods > 8 or rods - places < 1 or len(str(expected_integer)) > rods:
        raise ValueError("Product does not fit the requested rod row")
    current = Soroban(rods)
    initial = current.snapshot("Initial zero state", "initial")
    states = [initial]
    columns: list[dict[str, Any]] = []
    actions: list[dict[str, Any]] = []
    addition_steps: list[dict[str, Any]] = []
    running = 0
    for repetition in range(1, right_integer + 1):
        action_start = len(actions)
        column_start = len(columns)
        after, column_states, column_actions = current.add_integer(left_integer, f"Repeated addition {repetition}", technique)
        for column in column_states:
            column["addition_step"] = repetition
            column["action_start"] += action_start
            column["action_end"] += action_start
        for action in column_actions:
            action["addition_step"] = repetition
        actions.extend(column_actions)
        columns.extend(column_states)
        running += left_integer
        if current.value() != running or running != repetition * left_integer:
            raise ValueError("Repeated-addition total is wrong")
        addition_steps.append({"repetition": repetition, "addend": left_integer, "running_total": plain(running), "state": compact_state(after), "bead_action_start": action_start, "bead_action_end": len(actions), "column_state_start": column_start, "column_state_end": len(columns)})
        states.append(after)
    if running != expected_integer:
        raise ValueError("Repeated addition produced the wrong integer product")
    final = current.with_decimal_index(rods - places)
    expected = left * right
    if final.value() != expected:
        raise ValueError("Decimal placement does not match the expected product")
    final_state = final.snapshot(f"Product {fixed(expected, places)}", "final" if places == 0 else "decimal_shift", decimal_places=places, integer_product=str(expected_integer))
    states.append(final_state)
    errors = validate_action_stream(initial, final_state, actions)
    if errors:
        raise ValueError("; ".join(errors))
    for state in states:
        errors.extend(validate_state(state))
    if errors:
        raise ValueError("; ".join(errors))
    if states[-2]["digits"] != final_state["digits"]:
        raise ValueError("Decimal placement unexpectedly moved beads")
    return {
        "left": left_text, "right": right_text, "operation": "multiply",
        "expected": fixed(expected, places), "expected_numeric": plain(expected),
        "decimal_places": places, "rod_count": rods,
        "states": states, "column_states": columns, "bead_actions": actions,
        "addition_steps": addition_steps, "initial_state": initial, "final_state": final_state,
        "integer_product": str(expected_integer),
        "checks": {"integer_arithmetic": "PASS", "decimal_place": "PASS", "rod_bounds": "PASS", "bead_format": "PASS", "action_replay": "PASS"},
    }


def run_division(dividend_text: str, divisor_text: str, technique: str, rods: int | None = None) -> dict[str, Any]:
    """Verify an exact quotient by inverse multiplication on the soroban."""
    dividend, divisor = Decimal(dividend_text), Decimal(divisor_text)
    if divisor == 0 or dividend < 0 or divisor < 0:
        raise ValueError("Invalid division operands")
    with localcontext() as context:
        context.prec = 60
        quotient = dividend / divisor
    quotient_text = plain(quotient)
    if Decimal(quotient_text) * divisor != dividend:
        raise ValueError("Quotient is not an exact finite decimal")
    places = decimal_places(quotient_text)
    inverse = run_product(quotient_text, divisor_text, technique, rods=rods)
    if Decimal(inverse["expected_numeric"]) != dividend:
        raise ValueError("Inverse multiplication does not reproduce the dividend")
    quotient_state = state_from_value(quotient, inverse["rod_count"], places, "Quotient state", "final")
    # The inverse trace proves dividend = quotient × divisor.  The quotient
    # state is separate because the inverse product state represents dividend.
    return {
        "left": dividend_text, "right": divisor_text, "operation": "divide",
        "expected": fixed(quotient, places), "expected_numeric": plain(quotient),
        "decimal_places": places, "rod_count": inverse["rod_count"],
        "states": [quotient_state], "column_states": inverse["column_states"],
        "bead_actions": [], "inverse": inverse, "initial_state": quotient_state,
        "final_state": quotient_state, "quotient_state": quotient_state,
        "checks": {"inverse_multiplication": "PASS", "decimal_place": "PASS", "rod_bounds": "PASS", "bead_format": "PASS", "action_replay": "PASS"},
    }


def run_read(value_text: str, technique: str, rods: int | None = None, decimal_notation: bool = False) -> dict[str, Any]:
    """Build and verify a readable 1:4 state, optionally moving only the marker."""
    value = Decimal(value_text)
    if value < 0:
        raise ValueError("Negative reading values are outside this collection")
    places = decimal_places(value_text)
    if rods is None:
        rods = max(2, len(str(int(value * (10 ** places)))) or 1, places + 1)
    final_state = state_from_value(value, rods, places, "Soroban state", "final")
    current = Soroban(rods)
    initial = current.snapshot("Initial zero state", "initial")
    actions: list[dict[str, Any]] = []
    for index, digit in enumerate(final_state["digits"]):
        if digit:
            actions.extend(current.set_digit(index, digit))
    if current.digits != final_state["digits"]:
        raise ValueError("Could not build the requested soroban state")
    errors = validate_action_stream(initial, final_state, actions)
    if errors:
        raise ValueError("; ".join(errors))
    states = [initial]
    if decimal_notation and places:
        integer_state = Soroban(rods, final_state["digits"], rods).snapshot("Integer marker before decimal placement", "decimal_shift")
        states.append(integer_state)
    states.append(final_state)
    for state in states:
        errors.extend(validate_state(state))
    if errors:
        raise ValueError("; ".join(errors))
    return {
        "left": value_text, "right": "", "operation": "read", "expected": fixed(value, places),
        "expected_numeric": plain(value), "decimal_places": places, "rod_count": rods,
        "states": states, "column_states": [], "bead_actions": actions,
        "initial_state": initial, "final_state": final_state,
        "checks": {"state_construction": "PASS", "bead_format": "PASS", "action_replay": "PASS", "decimal_marker": "PASS" if decimal_notation else "NOT_APPLICABLE"},
    }


# ---------------------------------------------------------------------------
# Technique-aware item generation


def operation_candidates(technique: str) -> list[str]:
    if technique in {"read_soroban", "decimal_notation"}:
        return ["read"]
    if technique in {"direct_addition", "complement_5", "complement_10", "two_rod_addition", "multi_digit_addition", "decimal_addition"}:
        return ["add", "subtract"] if technique == "complement_5" else ["add"]
    if technique in {"direct_subtraction", "two_rod_subtraction", "multi_digit_subtraction", "decimal_subtraction"}:
        return ["subtract"]
    if technique in {"basic_multiplication", "multi_digit_multiplication", "decimal_multiplication"}:
        return ["multiply"]
    if technique in {"basic_division", "multi_digit_division", "decimal_division"}:
        return ["divide"]
    if technique in {"mental_visualisation", "advanced_mental_operations"}:
        return ["add", "subtract", "multiply", "divide"]
    raise ValueError(f"Unknown technique: {technique}")


def decimal_for(operation: str, technique: str, attempt: int) -> bool:
    if technique.startswith("decimal_"):
        return True
    if technique in {"basic_multiplication", "basic_division", "multi_digit_multiplication", "multi_digit_division", "multi_digit_addition", "multi_digit_subtraction", "direct_addition", "direct_subtraction", "two_rod_addition", "two_rod_subtraction"}:
        return False
    if operation in {"add", "subtract"}:
        return attempt % 3 == 2
    return attempt % 2 == 1


def operand_pool(operation: str, decimal: bool, attempt: int, session: dict[str, Any]) -> list[tuple[str, str]]:
    """Small deterministic pools; the search below adds systematic variants."""
    n = session["session"] + attempt
    if operation == "add":
        if decimal:
            pools = [["1.2", "2.3"], ["2.5", "1.1"], ["3.2", "0.5"], ["4.25", "1.75"], ["10.5", "2.2"], ["12.25", "3.5"], ["20.4", "1.1"], ["7.25", "4.2"]]
        else:
            pools = [["1", "2"], ["2", "3"], ["3", "2"], ["4", "1"], ["8", "2"], ["9", "3"], ["12", "2"], ["20", "5"], ["35", "12"], ["48", "7"], ["60", "18"], ["75", "25"], ["120", "30"], ["200", "45"]]
    elif operation == "subtract":
        if decimal:
            pools = [["5.5", "1.2"], ["7.25", "1.75"], ["10.5", "2.3"], ["12.5", "4.2"], ["20.4", "1.1"], ["30.75", "3.5"], ["15.5", "3.5"], ["50.5", "2.25"]]
        else:
            pools = [["5", "1"], ["6", "2"], ["8", "3"], ["9", "2"], ["10", "1"], ["12", "5"], ["20", "3"], ["50", "12"], ["75", "25"], ["90", "18"], ["120", "30"], ["200", "45"], ["60", "7"]]
    elif operation == "multiply":
        if decimal:
            pools = [["1.2", "2"], ["2.5", "3"], ["1.25", "4"], ["0.6", "5"], ["1.2", "0.5"], ["2.4", "0.2"], ["3.2", "2"], ["1.5", "4"], ["2.2", "0.5"]]
        else:
            pools = [["2", "3"], ["3", "4"], ["4", "5"], ["5", "6"], ["6", "7"], ["7", "8"], ["8", "9"], ["9", "2"], ["12", "2"], ["15", "3"], ["24", "4"], ["25", "2"], ["32", "3"], ["45", "2"]]
    else:
        if decimal:
            pools = [["2.4", "2"], ["7.5", "3"], ["5", "0.5"], ["3.6", "0.2"], ["4.8", "4"], ["9", "0.5"], ["6.25", "2.5"], ["12", "0.5"]]
        else:
            pools = [["6", "2"], ["8", "2"], ["9", "3"], ["12", "3"], ["20", "4"], ["24", "6"], ["30", "5"], ["42", "7"], ["56", "8"], ["72", "9"], ["48", "2"], ["72", "3"], ["96", "4"], ["120", "5"], ["144", "6"], ["180", "9"]]
    pool = pools[n % len(pools)]
    # Systematic variants avoid repeating the same exercise in a session while
    # retaining small, simulator-friendly multipliers.
    if operation == "multiply" and not decimal:
        left, right = map(Decimal, pool)
        if right <= 9:
            left += Decimal((n // len(pools)) % 7)
            pool = [plain(left), plain(right)]
    if operation == "divide" and not decimal:
        dividend, divisor = map(Decimal, pool)
        if divisor and dividend / divisor == (dividend / divisor).to_integral_value():
            quotient = dividend / divisor
            divisor += Decimal((n // len(pools)) % 3)
            if divisor and dividend % divisor == 0:
                pool = [plain(dividend), plain(divisor)]
    return [tuple(pool)]


def generated_operands(operation: str, decimal: bool, attempt: int, session: dict[str, Any]) -> Iterable[tuple[str, str]]:
    """Yield bounded variants, including technique-specific complement cases."""
    n = session["session"] + attempt
    # Explicit cases make the named complement technique observable.
    if operation == "add" and not decimal:
        if attempt % 11 == 0:
            yield "4", "1"  # complement to 5
        if attempt % 11 == 1:
            yield "4", "2"
        if attempt % 11 == 2:
            yield "8", "2"  # complement to 10 / carry
        if attempt % 11 == 3:
            yield "9", "3"
    if operation == "subtract" and not decimal:
        if attempt % 11 == 0:
            yield "5", "1"  # complement to 5
        if attempt % 11 == 1:
            yield "10", "1"  # complement to 10 / borrow
        if attempt % 11 == 2:
            yield "20", "3"
    pool = list(operand_pool(operation, decimal, attempt, session))
    if pool:
        base_left, base_right = pool[0]
        variant = attempt % 24 + 1
        # Put a seed-dependent variant first.  Returning the first valid pool
        # item before these variants would make every seed collapse to the same
        # eight expressions.
        if decimal:
            delta = Decimal(variant) / Decimal(10)
            if operation == "divide" and Decimal(base_right) != 0:
                quotient = Decimal(base_left) / Decimal(base_right)
                yield plain((quotient + delta) * Decimal(base_right)), base_right
            else:
                yield plain(Decimal(base_left) + delta), base_right
        elif operation in {"add", "subtract", "multiply"}:
            yield plain(Decimal(base_left) + variant), base_right
        elif operation == "divide" and Decimal(base_right) != 0:
            quotient = Decimal(base_left) / Decimal(base_right)
            yield plain((quotient + variant) * Decimal(base_right)), base_right
    yield from pool
    if pool:
        base_left, base_right = pool[0]
        if decimal:
            # Decimal variants retain at most two places and are filtered by
            # the simulator/bounds before they can enter a book.
            for step in range(1, 25):
                delta = Decimal(step) / Decimal(10)
                yield plain(Decimal(base_left) + delta), base_right
                if operation != "divide":
                    yield base_left, plain(Decimal(base_right) + delta)
                else:
                    # Vary the quotient, then derive an exact dividend.
                    quotient = Decimal(base_left) / Decimal(base_right) if Decimal(base_right) else Decimal(0)
                    if quotient:
                        yield plain((quotient + delta) * Decimal(base_right)), base_right
        elif operation in {"add", "subtract"}:
            base = 10 + (n * 7) % 80
            other = 1 + (n * 3) % 9
            for step in range(1, 25):
                yield str(base + step), str(other)
                yield str(base), str(other + step)
            if operation == "subtract":
                yield str(base + other), str(other)
        elif operation == "multiply":
            left = 2 + (n * 3) % 17
            right = 2 + (n * 5) % 8
            for step in range(1, 25):
                yield str(left + step), str(right)
                yield str(left), str(2 + (right + step) % 8)
        elif operation == "divide":
            divisor = 2 + (n * 3) % 8
            quotient = 2 + (n * 5) % 12
            for step in range(1, 25):
                yield plain(Decimal(divisor) * Decimal(quotient + step)), str(divisor)
                yield plain(Decimal(divisor + step) * Decimal(quotient)), str(divisor + step)


def technique_errors(simulation: dict[str, Any], technique: str, operation: str, left: str, right: str) -> list[str]:
    errors: list[str] = []
    op = simulation["operation"]
    if technique in {"direct_addition", "two_rod_addition", "multi_digit_addition", "decimal_addition"} and op != "add":
        errors.append("Technique/operation mismatch")
    if technique in {"direct_subtraction", "two_rod_subtraction", "multi_digit_subtraction", "decimal_subtraction"} and op != "subtract":
        errors.append("Technique/operation mismatch")
    if technique in {"basic_multiplication", "multi_digit_multiplication", "decimal_multiplication"} and op != "multiply":
        errors.append("Technique/operation mismatch")
    if technique in {"basic_division", "multi_digit_division", "decimal_division"} and op != "divide":
        errors.append("Technique/operation mismatch")
    if technique == "direct_addition":
        if any(column.get("carry") for column in simulation.get("column_states", [])):
            errors.append("Direct addition unexpectedly uses a carry")
        if any(action.get("gesture") == "complement_to_5_up" for action in simulation.get("bead_actions", [])):
            errors.append("Direct addition unexpectedly uses complement to 5")
    if technique == "direct_subtraction":
        if any(column.get("borrow_out") for column in simulation.get("column_states", [])):
            errors.append("Direct subtraction unexpectedly uses a borrow")
        if any(action.get("gesture") == "complement_to_5_down" for action in simulation.get("bead_actions", [])):
            errors.append("Direct subtraction unexpectedly uses complement to 5")
    if technique == "complement_5":
        gestures = {action.get("gesture") for action in simulation.get("bead_actions", [])}
        if op == "add" and "complement_to_5_up" not in gestures:
            errors.append("Complement-to-5 addition was not exercised")
        if op == "subtract" and "complement_to_5_down" not in gestures:
            errors.append("Complement-to-5 subtraction was not exercised")
    if technique == "complement_10":
        if op == "add" and not any(column.get("carry") for column in simulation.get("column_states", [])):
            errors.append("Complement-to-10 addition did not cross ten")
        if op == "subtract" and not any(column.get("borrow_out") for column in simulation.get("column_states", [])):
            errors.append("Complement-to-10 subtraction did not borrow")
    if technique in {"two_rod_addition", "two_rod_subtraction"}:
        if simulation["rod_count"] > 2:
            errors.append("Two-rod technique exceeds two rods")
        if technique == "two_rod_addition" and any(column.get("carry") for column in simulation.get("column_states", [])):
            errors.append("Two-rod addition crosses a column")
        if technique == "two_rod_subtraction" and any(column.get("borrow_out") for column in simulation.get("column_states", [])):
            errors.append("Two-rod subtraction crosses a column")
    if technique.startswith("multi_digit_") and max(significant_digits(left), significant_digits(right)) < 2:
        errors.append("Multi-digit technique uses only one-digit operands")
    if technique.startswith("decimal_") and simulation["decimal_places"] == 0:
        errors.append("Decimal technique has no decimal place")
    if technique == "basic_multiplication" and (Decimal(left) >= 10 or Decimal(right) >= 10 or decimal_places(left) or decimal_places(right)):
        errors.append("Basic multiplication is not a one-digit integer product")
    if technique == "basic_division" and (Decimal(left) < 10 or Decimal(right) >= 10 or decimal_places(left) or decimal_places(right)):
        errors.append("Basic division is not a basic integer division")
    if technique == "multi_digit_multiplication" and (decimal_places(left) or decimal_places(right) or max(Decimal(left), Decimal(right)) < 10):
        errors.append("Multi-digit multiplication is not a multi-digit integer product")
    if technique == "multi_digit_division" and (decimal_places(left) or decimal_places(right) or Decimal(left) < 10):
        errors.append("Multi-digit division is not a multi-digit integer division")
    return errors


def simulate_for(operation: str, left: str, right: str, technique: str, session: dict[str, Any], dictation: bool = False, rods: int | None = None) -> dict[str, Any]:
    bounds = bounds_for(session, dictation)
    if operation == "read":
        simulation = run_read(left, technique, rods=rods, decimal_notation=technique == "decimal_notation")
    elif operation == "add" or operation == "subtract":
        simulation = run_add_or_subtract(left, right, operation, technique, rods=rods)
    elif operation == "multiply":
        simulation = run_product(left, right, technique, rods=rods)
    elif operation == "divide":
        simulation = run_division(left, right, technique, rods=rods)
    else:
        raise ValueError(operation)
    errors = check_bounds(simulation, bounds)
    if operation != "read":
        errors.extend(technique_errors(simulation, technique, operation, left, right))
    if errors:
        raise ValueError("; ".join(errors))
    return simulation


def generic_instruction(operation: str) -> dict[str, str]:
    if operation == "read":
        return pair("Read each rod and write the number in English notation.", "Lis chaque tige et écris le nombre avec la notation anglaise.")
    if operation == "add":
        return pair("Add using the bead columns. Show each carry or complement step.", "Additionne avec les colonnes du boulier. Montre chaque retenue ou complément.")
    if operation == "subtract":
        return pair("Subtract using the bead columns. Check the borrow before writing the answer.", "Soustrais avec les colonnes du boulier. Vérifie la retenue avant d’écrire la réponse.")
    if operation == "multiply":
        return pair("Scale the factors if needed, use repeated addition, then place the decimal point.", "Transforme les facteurs si nécessaire, utilise l’addition répétitive, puis place le point décimal.")
    return pair("Use inverse multiplication to check the quotient and its decimal placement.", "Utilise la multiplication inverse pour vérifier le quotient et son placement décimal.")


def context_instruction(session: dict[str, Any], operation: str, left: str, right: str, answer: Decimal) -> tuple[dict[str, str], dict[str, str] | None]:
    """Return an original word problem and its unit, matched to the calculation."""
    notion = session["math"]["notion_en"].lower()
    l, r = display(left), display(right)
    unit = pair("items", "objets")
    if "area" in notion and operation == "multiply":
        return pair(f"A rectangle is {l} m long and {r} m wide. What is its area in m²?", f"Un rectangle mesure {l} m de long et {r} m de large. Quelle est son aire en m² ?"), pair("m²", "m²")
    if "volume" in notion and operation == "multiply":
        return pair(f"A box has a base area of {l} cm² and a height of {r} cm. What is its volume in cm³?", f"Une boîte a une aire de base de {l} cm² et une hauteur de {r} cm. Quel est son volume en cm³ ?"), pair("cm³", "cm³")
    if "mean" in notion and operation == "divide":
        return pair(f"A class has a total of {l} points shared equally among {r} learners. What is the mean number of points per learner?", f"Une classe a un total de {l} points répartis également entre {r} apprenants. Quelle est la moyenne de points par apprenant ?"), pair("points per learner", "points par apprenant")
    if "range" in notion and operation == "subtract":
        return pair(f"The highest score is {l} and the lowest score is {r}. What is the range?", f"Le score le plus élevé est {l} et le plus faible est {r}. Quelle est l’amplitude ?"), pair("points", "points")
    if "probability" in notion and operation == "divide":
        # The caller swaps the operands so left/right are green/total.
        return pair(f"A bag contains {r} counters in total, of which {l} are green. What decimal fraction of the counters are green?", f"Un sac contient {r} jetons au total, dont {l} sont verts. Quelle fraction décimale des jetons est verte ?"), pair("of the counters", "des jetons")
    if "angle" in notion and operation == "add":
        return pair(f"Two angles measure {l}° and {r}°. What is their sum?", f"Deux angles mesurent {l}° et {r}°. Quelle est leur somme ?"), pair("degrees", "degrés")
    if "perimeter" in notion and operation == "add":
        return pair(f"Two path sections measure {l} m and {r} m. What is their total length in metres?", f"Deux sections de chemin mesurent {l} m et {r} m. Quelle est leur longueur totale en mètres ?"), pair("m", "m")
    if "tables" in notion or "data" in notion:
        if operation == "add":
            return pair(f"Two school stalls recorded {l} and {r} visitors. How many visitors were recorded altogether?", f"Deux stands scolaires ont reçu {l} et {r} visiteurs. Combien de visiteurs ont été reçus au total ?"), pair("visitors", "visiteurs")
        if operation == "subtract":
            return pair(f"A market had {l} visitors and {r} visitors left. How many visitors remain?", f"Un marché comptait {l} visiteurs et {r} visiteurs sont partis. Combien reste-t-il de visiteurs ?"), pair("visitors", "visiteurs")
        if operation == "divide":
            return pair(f"A total of {l} items is arranged equally into {r} rows. How many items are in each row?", f"Un total de {l} objets est disposé également en {r} rangées. Combien d’objets y a-t-il par rangée ?"), pair("items per row", "objets par rangée")
    if "fraction" in notion or "ratio" in notion or "proportional" in notion:
        if operation == "multiply":
            return pair(f"A recipe uses {l} units of an ingredient for each portion and makes {r} portions. How many units are needed?", f"Une recette utilise {l} unités d’un ingrédient par portion et prépare {r} portions. Combien d’unités faut-il ?"), pair("units", "unités")
        if operation == "divide":
            return pair(f"A quantity of {l} is shared equally among {r} parts. What is the value of one part?", f"Une quantité de {l} est partagée également entre {r} parts. Quelle est la valeur d’une part ?"), pair("units per part", "unités par part")
    if operation == "multiply":
        return pair(f"There are {l} groups with {r} items in each group. How many items are there altogether?", f"Il y a {l} groupes de {r} objets chacun. Combien y a-t-il d’objets au total ?"), unit
    if operation == "divide":
        return pair(f"A total of {l} items is shared equally among {r} learners. How many items does each learner receive?", f"Un total de {l} objets est partagé également entre {r} apprenants. Combien chaque apprenant reçoit-il ?"), pair("items per learner", "objets par apprenant")
    if operation == "add":
        return pair(f"A learner has {l} items and receives {r} more. How many items does the learner have now?", f"Un élève a {l} objets et en reçoit {r} autres. Combien en a-t-il maintenant ?"), unit
    return pair(f"A learner has {l} items and uses {r} items. How many items remain?", f"Un élève a {l} objets et en utilise {r}. Combien lui en reste-t-il ?"), unit


def rubric_for(kind: str) -> list[dict[str, Any]]:
    if kind in {"assessment", "entry_test"}:
        return [
            {"points": 2, "label": pair("Correct answer and unit", "Réponse et unité correctes")},
            {"points": 1, "label": pair("Valid method and working", "Méthode et travail montrés valides")},
            {"points": 1, "label": pair("Correct 1:4 bead state or model", "État 1:4 ou modèle correct")},
            {"points": 1, "label": pair("English number notation in both languages", "Notation des nombres anglaise dans les deux langues")},
        ]
    return [
        {"points": 2, "label": pair("Correct answer", "Réponse correcte")},
        {"points": 1, "label": pair("Correct method", "Méthode correcte")},
        {"points": 1, "label": pair("Valid bead/model evidence", "Preuve du boulier ou du modèle valide")},
    ]


def make_verification(simulation: dict[str, Any], operation: str) -> dict[str, Any]:
    states = simulation.get("states", [])
    actions = simulation.get("bead_actions", [])
    inverse = simulation.get("inverse")
    result = {
        "status": "PASS",
        "method": "inverse_soroban_simulator" if operation == "divide" else "soroban_simulator",
        "operation": operation,
        "expected": simulation["expected"],
        "actual": simulation["expected"],
        "rod_count": simulation["rod_count"],
        "decimal_places": simulation["decimal_places"],
        "state_trace_sha256": state_digest(states),
        "state_trace": [compact_state(state) for state in states],
        "column_state_count": len(simulation.get("column_states", [])),
        "bead_action_count": len(actions),
        "bead_action_sha256": actions_digest(actions),
        "checks": simulation["checks"],
    }
    if inverse:
        result["inverse_verification"] = {
            "status": "PASS", "left": inverse["left"], "right": inverse["right"],
            "product": inverse["expected"], "state_trace_sha256": state_digest(inverse["states"]),
            "bead_action_count": len(inverse["bead_actions"]),
            "bead_action_sha256": actions_digest(inverse["bead_actions"]),
            "state_trace": [compact_state(state) for state in inverse["states"]],
        }
    return result


def make_arithmetic_item(session: dict[str, Any], level: dict[str, Any], item_id: str, kind: str, techniques: list[str], seed: int, context: bool = False, points: int | None = None, dictation: bool = False) -> dict[str, Any]:
    """Search deterministic operands until every arithmetic/bead rule passes."""
    errors_seen: list[str] = []
    attempt = seed
    while attempt < seed + 180:
        local_attempt = attempt - seed
        technique = techniques[local_attempt % len(techniques)]
        operations = operation_candidates(technique)
        operation = operations[(local_attempt // len(techniques)) % len(operations)]
        decimal = decimal_for(operation, technique, attempt)
        # Probability problems need green/total rather than total/green.
        swap_probability = context and "probability" in session["math"]["notion_en"].lower() and operation == "divide"
        candidates = generated_operands(operation, decimal, attempt, session)
        for left, right in candidates:
            if swap_probability:
                left, right = right, left
            try:
                simulation = simulate_for(operation, left, right, technique, session, dictation=dictation)
            except (ValueError, SimulationError, InvalidOperation, OverflowError) as exc:
                errors_seen.append(f"{technique}/{operation}/{left}/{right}: {exc}")
                continue
            answer_value = Decimal(simulation["expected_numeric"])
            answer_places = simulation["decimal_places"]
            answer = display(answer_value, answer_places)
            expression_symbol = {"add": "+", "subtract": "−", "multiply": "×", "divide": "÷"}[operation]
            expression = f"{display(left)} {expression_symbol} {display(right)} = ?"
            instruction = generic_instruction(operation)
            unit = None
            prompt = pair(expression, expression)
            if context:
                prompt, unit = context_instruction(session, operation, left, right, answer_value)
            item: dict[str, Any] = {
                "id": item_id, "session_id": session["id"], "kind": kind,
                "technique": technique, "operation": operation,
                "prompt": prompt, "instruction": instruction,
                "expression": pair(expression, expression),
                "operands": {"left": left, "right": right},
                "answer": answer, "answer_numeric": plain(answer_value),
                "answer_places": answer_places,
                "answer_words": pair(words(answer_value, "en", answer_places), words(answer_value, "fr", answer_places)),
                "rubric": rubric_for(kind), "verification": make_verification(simulation, operation),
            }
            if unit:
                item["unit"] = unit
            if points is not None:
                item["points"] = points
            if kind == "dictation":
                symbol_en = {"add": "plus", "subtract": "minus", "multiply": "times", "divide": "divided by"}[operation]
                symbol_fr = {"add": "plus", "subtract": "moins", "multiply": "fois", "divide": "dividé par"}[operation]
                left_places, right_places = decimal_places(left), decimal_places(right)
                item["spoken"] = pair(
                    f"{words(Decimal(left), 'en', left_places)} {symbol_en} {words(Decimal(right), 'en', right_places)}.",
                    f"{words(Decimal(left), 'fr', left_places)} {symbol_fr} {words(Decimal(right), 'fr', right_places)}.",
                )
                item["target_words"] = item["answer_words"]
                item["seconds"] = session["dictation"]["seconds_per_term"]
            return item
        attempt += 1
    raise ValueError(f"Could not generate {item_id}; last errors: {errors_seen[-8:]}")


def make_read_item(session: dict[str, Any], level: dict[str, Any], item_id: str, kind: str, technique: str, seed: int, dictation: bool = False, points: int | None = None) -> dict[str, Any]:
    bounds = bounds_for(session, dictation)
    rng = random.Random(9100 + seed * 37 + level["number"] * 101 + session["session"])
    errors_seen: list[str] = []
    for attempt in range(160):
        places = rng.randint(0, bounds["max_decimal_places"]) if technique == "decimal_notation" else 0
        rods = rng.randint(bounds["min_rods"], bounds["max_rods"])
        if rods - places < 1:
            continue
        # Generate a scaled integer that fits the row and the number bound.
        max_scaled = int(Decimal(bounds["max_value"]) * (10 ** places))
        if max_scaled <= 0:
            continue
        scaled = rng.randint(0, min(max_scaled, 10 ** rods - 1))
        value = Decimal(scaled) / (Decimal(10) ** places)
        value_text = fixed(value, places)
        if "min_digits" in bounds and not bounds["min_digits"] <= significant_digits(plain(value)) <= bounds["max_digits"]:
            continue
        try:
            simulation = simulate_for("read", value_text, "", technique, session, dictation=dictation, rods=rods)
        except (ValueError, SimulationError, InvalidOperation) as exc:
            errors_seen.append(str(exc))
            continue
        answer_value = Decimal(simulation["expected_numeric"])
        answer = display(answer_value, places)
        item: dict[str, Any] = {
            "id": item_id, "session_id": session["id"], "kind": kind,
            "technique": technique, "operation": "read",
            "prompt": pair("Read the number shown on the soroban.", "Lis le nombre affiché sur le boulier."),
            "instruction": generic_instruction("read"),
            "state": compact_state(simulation["final_state"]),
            "answer": answer, "answer_numeric": plain(answer_value), "answer_places": places,
            "answer_words": pair(words(answer_value, "en", places), words(answer_value, "fr", places)),
            "rubric": rubric_for(kind), "verification": make_verification(simulation, "read"),
        }
        if points is not None:
            item["points"] = points
        if kind == "dictation":
            item["spoken"] = pair(words(answer_value, "en", places) + ".", words(answer_value, "fr", places) + ".")
            item["target_words"] = item["answer_words"]
            item["seconds"] = session["dictation"]["seconds_per_term"]
        return item
    raise ValueError(f"Could not generate reading item {item_id}: {errors_seen[-5:]}")


def make_item(session: dict[str, Any], level: dict[str, Any], item_id: str, kind: str, techniques: list[str], seed: int, context: bool = False, points: int | None = None, dictation: bool = False) -> dict[str, Any]:
    if any(technique in {"read_soroban", "decimal_notation"} for technique in techniques):
        # Reading and decimal-notation sessions use reading items; mixed
        # assessments can still request an arithmetic technique explicitly.
        if len(techniques) == 1 and techniques[0] in {"read_soroban", "decimal_notation"}:
            return make_read_item(session, level, item_id, kind, techniques[0], seed, dictation=dictation, points=points)
    return make_arithmetic_item(session, level, item_id, kind, techniques, seed, context=context, points=points, dictation=dictation)


def item_signature(item: dict[str, Any]) -> str:
    if item.get("operation") == "read" and item.get("state"):
        state = item["state"]
        return "read:" + json.dumps([state["digits"], state["decimal_index"]], ensure_ascii=False)
    return "prompt:" + item["prompt"]["en"]


def make_unique_item(session: dict[str, Any], level: dict[str, Any], item_id: str, kind: str, techniques: list[str], seed: int, used: set[str], context: bool = False, points: int | None = None, dictation: bool = False) -> dict[str, Any]:
    last_error: Exception | None = None
    for offset in range(120):
        try:
            item = make_item(session, level, item_id, kind, techniques, seed + offset * 1009, context=context, points=points, dictation=dictation)
        except (ValueError, SimulationError, InvalidOperation) as exc:
            last_error = exc
            continue
        signature = item_signature(item)
        if signature not in used:
            used.add(signature)
            return item
    raise ValueError(f"Could not make a unique item {item_id}: {last_error}")


def operation_rank(session: dict[str, Any]) -> list[str]:
    focus = session["abacus"]["focus_technique"]
    notion = (session["math"]["notion_en"] + " " + session["title_en"]).lower()
    if "division" in focus or any(word in notion for word in ["division", "sharing", "mean", "probability"]):
        return ["divide", "multiply", "subtract", "add"]
    if "multiplication" in focus or any(word in notion for word in ["multiplication", "area", "volume", "ratio", "proportional"]):
        return ["multiply", "divide", "add", "subtract"]
    if "addition" in focus or any(word in notion for word in ["addition", "perimeter", "angles", "data"]):
        return ["add", "subtract", "multiply", "divide"]
    if "subtraction" in focus or "range" in notion:
        return ["subtract", "add", "divide", "multiply"]
    return ["multiply", "add", "divide", "subtract"]


def session_techniques(session: dict[str, Any]) -> list[str]:
    abacus = session["abacus"]
    result = [abacus["focus_technique"]]
    for technique in abacus.get("techniques_allowed", []) + abacus.get("technique_review", []):
        if technique not in result:
            result.append(technique)
    if abacus.get("new_technique") and abacus["new_technique"] not in result:
        result.append(abacus["new_technique"])
    return result


def make_timing(session: dict[str, Any], assessment: dict[str, Any] | None) -> list[dict[str, Any]]:
    if assessment is None:
        durations = [3, 4, 6, 7, 6, 2, 7, 8, 2]
        labels = ["install", "prerequisites", "demonstrate", "guided", "maths", "dictation", "independent", "review", "packup"]
    elif assessment["type"] == "mini_check":
        durations = [3, 3, 4, 6, 3, 3, 8, 5, 8, 2]
        labels = ["install", "prerequisites", "demonstrate", "guided", "maths", "dictation", "independent", "assessment", "review", "packup"]
    elif assessment["type"] == "module":
        durations = [3, 3, 4, 4, 3, 3, 2, 15, 6, 2]
        labels = ["install", "prerequisites", "demonstrate", "guided", "maths", "dictation", "independent", "assessment", "review", "packup"]
    else:
        durations = [2, 2, 3, 3, 2, 2, 2, 25, 2, 2]
        labels = ["install", "prerequisites", "demonstrate", "guided", "maths", "dictation", "independent", "assessment", "review", "packup"]
    if sum(durations) != 45:
        raise ValueError(f"Teacher timing does not total 45 minutes: {sum(durations)}")
    if assessment and durations[labels.index("assessment")] != assessment["duration_minutes"]:
        raise ValueError("Assessment timing differs from the progression")
    focus = session["abacus"]["focus_technique"]
    focus_en, focus_fr = technique_label(focus, "en"), technique_label(focus, "fr")
    first_item = session.get("_first_item", {})
    default_prompt = pair("the first generated exercise", "le premier exercice généré")
    prompt_pair = first_item.get("expression", default_prompt)
    dictation_count = session["dictation"]["terms"]
    assessment_title = pair(assessment["title_en"], assessment["title_fr"]) if assessment else pair("Independent practice", "Pratique autonome")
    prerequisites = session["math"].get("prerequisites") or session["math"].get("review_of") or []
    prerequisite_pair = bilingual_list(prerequisites, "Review the previous session and its bead gestures.", "Révise la séance précédente et ses gestes de boulier.")
    titles = {
        "install": pair("Install materials and state the objective", "Installer le matériel et annoncer l’objectif"),
        "prerequisites": pair("Review prerequisites before the new concept", "Réviser les prérequis avant le nouveau concept"),
        "demonstrate": pair("Demonstrate the finger gesture and bead state", "Démontrer le geste des doigts et l’état des billes"),
        "guided": pair("Guide the first exercises", "Guider les premiers exercices"),
        "maths": pair("Connect the abacus to mathematics", "Relier le boulier aux mathématiques"),
        "dictation": pair("Read the dictation and allow response time", "Lire la dictée et laisser du temps de réponse"),
        "independent": pair("Independent practice and feedback", "Pratique autonome et retour"),
        "assessment": assessment_title,
        "review": pair("Review errors and check the keys", "Revoir les erreurs et vérifier les corrigés"),
        "packup": pair("Pack up and assign separated home practice", "Ranger et attribuer l’entraînement maison séparé"),
    }
    scripts = {
        "install": pair(f"Say: {session['title_en']}. Show one upper and four lower beads on each rod. Have learners check their own 1:4 row.", f"Dis : {session['title_fr']}. Montre une bille supérieure et quatre billes inférieures sur chaque tige. Fais vérifier chaque rangée 1:4."),
        "prerequisites": pair(f"Review: {prerequisite_pair['en']}. Use the previous session pages before teaching {focus_en}.", f"Révise : {prerequisite_pair['fr']}. Utilise les pages précédentes avant d’enseigner {focus_fr}."),
        "demonstrate": pair(f"Show the {focus_en} gesture slowly; cover the beads and ask for a mental image. Model {prompt_pair['en']}", f"Montre lentement le geste {focus_fr} ; cache les billes et demande une image mentale. Modélise {prompt_pair['fr']}"),
        "guided": pair("Have learners show each operand, make the bead moves, then compare with the generated key. Ask one learner to explain a carry or borrow.", "Fais montrer chaque opérande, réaliser les gestes, puis comparer avec le corrigé. Demande à un élève d’expliquer une retenue ou un emprunt."),
        "maths": pair(f"Read the linked problem about {session['math']['notion_en']}. Require the unit and one sentence explaining the link to {focus_en}.", f"Lis le problème lié à {session['math']['notion_fr']}. Exige l’unité et une phrase expliquant le lien avec {focus_fr}."),
        "dictation": pair(f"Read {dictation_count} dictation terms at the planned pace. Allow time after each term; do not show the answer words.", f"Lis {dictation_count} termes de dictée au rythme prévu. Laisse du temps après chaque terme ; ne montre pas les mots-réponses."),
        "independent": pair("Observe independent work and give one specific correction linked to the session objective.", "Observe le travail autonome et donne une correction précise liée à l’objectif de la séance."),
        "assessment": pair(f"Administer {assessment_title['en']}. Record evidence for every 5-point item and do not coach during the assessment.", f"Administre {assessment_title['fr']}. Note les preuves pour chaque item de 5 points et ne guide pas pendant l’évaluation."),
        "review": pair("Compare answers with the keys, identify one common error, and correct it with a new example.", "Compare les réponses aux corrigés, identifie une erreur fréquente et corrige-la avec un nouvel exemple."),
        "packup": pair("Pack away the soroban. Assign the separated home-practice pages; they are outside the 45 minutes.", "Range le boulier. Attribue les pages séparées d’entraînement maison ; elles sont en dehors des 45 minutes."),
    }
    result = []
    start = 0
    for duration, label in zip(durations, labels):
        result.append({"start_minute": start, "end_minute": start + duration, "duration_minutes": duration, "title": titles[label], "script": scripts[label]})
        start += duration
    return result


def common_errors(session: dict[str, Any]) -> list[dict[str, str]]:
    focus = session["abacus"]["focus_technique"]
    focus_en, focus_fr = technique_label(focus, "en"), technique_label(focus, "fr")
    return [
        pair(f"Bead count or position does not match {focus_en}; rebuild the rod before calculating.", f"Le nombre ou la position des billes ne correspond pas à {focus_fr} ; reconstruis la tige avant de calculer."),
        pair("Decimal point or unit is missing; check place value and write the unit.", "Le point décimal ou l’unité manque ; vérifie la valeur de position et écris l’unité."),
        pair("Answer copied without working; ask for the column and one bead gesture.", "Réponse copiée sans travail ; demande la colonne et un geste de bille."),
    ]


def session_pages(level: dict[str, Any], session: dict[str, Any]) -> tuple[int, int, int]:
    number = session["session"]
    module = (number - 1) // 6
    within = (number - 1) % 6
    overview = 9 + module * 13
    left = overview + 1 + within * 2
    return left, left + 1, overview


def supplement_and_glossary_pages(level: dict[str, Any]) -> dict[str, int]:
    """Derived pagination keeps the full locked glossary at the end of each book.

    The canonical page budget is proposed, not validated.  Session and assessment
    references through page 84 stay fixed.  The reference supplement follows the
    sessions and the complete glossary follows the supplement, so the glossary is
    genuinely at the end rather than being truncated to four pages.
    """
    code = level["code"]
    # One derived, uniform budget keeps the collection easy to navigate.  The
    # first supplement page is the final dictation; the other twenty-seven carry
    # four home-practice/consolidation items per page.  The full-width glossary
    # uses sixteen compact two-column pages (at most twenty terms per page).  The canonical proposal
    # remains proposed, not validated; the total remains a multiple of four.
    supplement, glossary = 28, 16
    supplement_start = 85
    supplement_end = supplement_start + supplement - 1
    glossary_start = supplement_end + 1
    total = glossary_start + glossary - 1
    if total % 4:
        raise ValueError(f"Derived page count is not a multiple of four for {code}: {total}")
    return {"total_pages": total, "teacher_total_pages": total + 36, "supplement_start": supplement_start, "supplement_end": supplement_end, "supplement_pages": supplement, "final_dictation_page": supplement_start, "home_practice_start": supplement_start + 1, "home_practice_pages": supplement - 1, "assessment_key_start": glossary_start, "assessment_key_pages": 12, "regular_key_start": glossary_start + 12, "regular_key_pages": 16, "common_error_start": glossary_start + 28, "common_error_pages": 8, "teacher_glossary_start": glossary_start + 36, "teacher_glossary_end": total + 36, "glossary_start": glossary_start, "glossary_end": total, "glossary_pages": glossary}


def make_entry_test(plan: dict[str, Any], level: dict[str, Any]) -> dict[str, Any]:
    previous = next((item for item in plan["levels"] if item["number"] == level["number"] - 1), None)
    if previous:
        source_session = previous["sessions"][-1]
        source_level = previous
    else:
        source_session = level["sessions"][0]
        source_level = level
    techniques = session_techniques(source_session)
    # Entry tests assess foundations, not the new focus of the current level.
    if not techniques:
        techniques = ["read_soroban"]
    items = []
    used: set[str] = set()
    for index in range(4):
        technique = techniques[index % len(techniques)]
        item = make_unique_item(source_session, source_level, f"{level['code']}-ENTRY-A{index + 1:02d}", "entry_test", [technique], 300 + index, used, points=5)
        item["source_level_code"] = source_level["code"]
        item["source_session_id"] = source_session["id"]
        item["session_id"] = level["sessions"][0]["id"]
        items.append(item)
    entry = dict(level["bridge"]["entry_test"])
    entry.update({"items": items, "items_generated": True, "status": "GENERATED_AND_VERIFIED", "rubric_status": "generated_verified", "answer_key_status": "generated_verified", "source_level": source_level["code"], "source_session": source_session["id"]})
    return entry


def build_level(level_code: str) -> dict[str, Any]:
    plan = read_json(COMMUN / "progression.json")
    level = dict(next(item for item in plan["levels"] if item["code"] == level_code))
    level["content_generation"] = {
        "status": "ALL_35_SESSIONS_GENERATED_AND_SIMULATOR_CHECKED",
        "exercises": "generated_from_canonical_progression",
        "dictation_scripts": "generated_all_sessions_no_audio",
        "answer_keys_and_rubrics": "generated_for_all_items_and_assessments",
        "teacher_scripts": "generated_all_sessions_45_minutes",
        "pdf": "sources_pending_typst_build_visual_and_print_review",
    }
    glossary = read_json(COMMUN / "glossary.json")
    sessions: list[dict[str, Any]] = []
    assessments: list[dict[str, Any]] = []
    assessments_by_session: dict[str, list[dict[str, Any]]] = {}
    used_by_session: dict[str, set[str]] = {}
    all_items: list[dict[str, Any]] = []

    for assessment in level["assessments"]:
        session = next(item for item in level["sessions"] if item["id"] == assessment["session_id"])
        coverage = list(assessment.get("technique_coverage", [])) or session_techniques(session)
        count = 1 if assessment["type"] == "mini_check" else 4 if assessment["type"] == "module" else 6
        if assessment["max_points"] != count * 5:
            raise ValueError(f"Assessment points do not match item count: {assessment['id']}")
        items = []
        used = used_by_session.setdefault(session["id"], set())
        for index in range(count):
            technique = coverage[index % len(coverage)]
            item = make_unique_item(session, level, f"{assessment['id']}-A{index + 1:02d}", "assessment", [technique], 500 + index + session["session"] * 10, used, context=index % 2 == 1, points=5)
            items.append(item)
        record = dict(assessment)
        record.update({"items": items, "rubric_status": "generated_verified", "answer_key_status": "generated_verified", "status": "GENERATED_AND_VERIFIED", "rubric": rubric_for("assessment"), "total_points": assessment["max_points"]})
        assessments.append(record)
        assessments_by_session.setdefault(session["id"], []).append(record)
        all_items.extend(items)

    for session in level["sessions"]:
        techniques = session_techniques(session)
        used = used_by_session.setdefault(session["id"], set())
        items: list[dict[str, Any]] = []
        # Two discovery/training items and two mental items, all using only
        # techniques allowed or reviewed in this session.
        for index in range(2):
            technique = techniques[index % len(techniques)]
            items.append(make_unique_item(session, level, f"{session['id']}-E{index + 1:02d}", "core", [technique], 100 + index + session["session"] * 10, used))
        mental_techniques = [technique for technique in techniques if technique in {"mental_visualisation", "advanced_mental_operations"}]
        if not mental_techniques:
            mental_techniques = techniques
        for index in range(2):
            technique = mental_techniques[index % len(mental_techniques)]
            items.append(make_unique_item(session, level, f"{session['id']}-M{index + 1:02d}", "mental", [technique], 200 + index + session["session"] * 10, used))
        # Dictation has exactly the canonical number of terms.
        dictation_count = session["dictation"]["terms"]
        if session["dictation"]["duration_seconds"] != dictation_count * session["dictation"]["seconds_per_term"]:
            raise ValueError(f"Dictation duration mismatch in {session['id']}")
        for index in range(dictation_count):
            technique = techniques[index % len(techniques)]
            items.append(make_unique_item(session, level, f"{session['id']}-D{index + 1:02d}", "dictation", [technique], 300 + index + session["session"] * 10, used, dictation=True))
        # Two linked mathematics problems use the same generated operation and
        # numbers as an abacus item, with a realistic unit where appropriate.
        for index in range(2):
            technique = techniques[(index + 1) % len(techniques)]
            items.append(make_unique_item(session, level, f"{session['id']}-X{index + 1:02d}", "maths", [technique], 400 + index + session["session"] * 10, used, context=True))
        # Home practice is generated separately and is not counted in class time.
        home_items = []
        for index in range(2):
            technique = techniques[index % len(techniques)]
            home_items.append(make_unique_item(session, level, f"{session['id']}-H{index + 1:02d}", "home_practice", [technique], 600 + index + session["session"] * 10, used, context=True))
        session_record = {
            "session": session,
            "items": items,
            "home_practice": home_items,
            "assessments": assessments_by_session.get(session["id"], []),
            "common_errors": common_errors(session),
            "student_pages": list(session_pages(level, session)[:2]),
            "teacher_pages": list(session_pages(level, session)[:2]),
            "module_overview_page": session_pages(level, session)[2],
        }
        timing_session = dict(session)
        timing_session["_first_item"] = items[0] if items else {}
        session_record["teacher_script"] = make_timing(timing_session, session_record["assessments"][0] if session_record["assessments"] else None)
        sessions.append(session_record)
        all_items.extend(items)
        all_items.extend(home_items)

    # A separate consolidation bank supplements, rather than replaces, the 35
    # weekly sessions.  It is explicitly outside class time.
    consolidation = []
    for index in range(32):
        session = level["sessions"][index % len(level["sessions"])]
        techniques = session_techniques(session)
        item = make_unique_item(session, level, f"{level['code']}-C{index + 1:02d}", "consolidation", [techniques[index % len(techniques)]], 800 + index, used_by_session.setdefault(session["id"], set()), context=index % 3 == 0)
        consolidation.append(item)
    all_items.extend(consolidation)

    entry_test = make_entry_test(plan, level)
    all_items.extend(entry_test["items"])
    pagination = supplement_and_glossary_pages(level)
    manifest = {
        "level": level["code"], "class": level["beninese_class"], "grade": level["grade"],
        "edition": "2027-2028", "date": DATE, "schema_version": SCHEMA_VERSION,
        "status": "CONTENT_AND_SOURCES_GENERATED_VISUAL_AND_PRINT_REVIEW_PENDING",
        "official_curriculum_certification": False,
        "official_equivalence": "not_certified",
        "canonical_proposed_page_budget": level["page_budget"],
        "final_page_budget": {
            **pagination,
            "student_pages": pagination["total_pages"], "teacher_pages": pagination["teacher_total_pages"],
            "multiple_of": 4, "bleed_mm": 3, "trim_mm": [210, 297],
            "front_matter": [1, 4], "bridge_entry_test": [5, 8],
            "session_spreads": [10, 84],
            "reason": "The locked 318-term glossary is included in full in compact two-column pages at the end. Session and assessment references through page 84 are unchanged; the proposed canonical budget is not represented as validated.",
            "status": "derived_layout_generated_visual_and_user_print_review_pending",
        },
        "session_count": 35, "module_count": 6, "assessment_count": len(assessments),
        "mini_assessment_count": sum(a["type"] == "mini_check" for a in assessments),
        "module_assessment_count": sum(a["type"] == "module" for a in assessments),
        "final_assessment_count": sum(a["type"] == "final" for a in assessments),
        "item_count": len(all_items), "home_practice_items": 70, "consolidation_items": 32,
        "glossary_terms": len(glossary["terms"]), "glossary_sha256": glossary["terms_sha256"],
        "audio_generated": False, "final_print_approval": False, "fresh_visual_approval_required": True,
    }
    return {
        "schema_version": SCHEMA_VERSION, "date": DATE, "level": level,
        "bridge": {**level["bridge"], "entry_test": {key: value for key, value in entry_test.items() if key != "items"}},
        "entry_test": entry_test,
        "modules": level["modules"], "sessions": sessions,
        "assessments": assessments, "consolidation": consolidation,
        "glossary": glossary, "manifest": manifest,
    }


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("levels", nargs="*", default=["G4"])
    parser.add_argument("--output-root", default=str(COMMUN / "generated"))
    args = parser.parse_args()
    root = Path(args.output_root)
    for code in args.levels:
        content = build_level(code.upper())
        output_dir = root / code.upper()
        output_dir.mkdir(parents=True, exist_ok=True)
        output = output_dir / "content.json"
        write_json(output, content)
        digest = hashlib.sha256(output.read_bytes()).hexdigest()
        print(json.dumps({"output": str(output), "level": code.upper(), "sessions": len(content["sessions"]), "items": content["manifest"]["item_count"], "assessments": len(content["assessments"]), "pages": content["manifest"]["final_page_budget"]["total_pages"], "sha256": digest}, ensure_ascii=False))


if __name__ == "__main__":
    main()
