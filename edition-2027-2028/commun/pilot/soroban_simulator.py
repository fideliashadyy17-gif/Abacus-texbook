#!/usr/bin/env python3
"""Deterministic, original soroban arithmetic simulator for the CE2 review pilot.

The simulator uses integer-scaled multiplication. It does not copy a publisher's
algorithm: scaled integers are added repeatedly, then the decimal point is placed.
Every rod is a 1:4 soroban state (one upper bead and four lower beads), and every
bead action is recorded so it can be checked independently.
"""
from __future__ import annotations

from decimal import Decimal
import re
from typing import Any


class SimulationError(ValueError):
    """Raised when an arithmetic or bead-state invariant cannot be satisfied."""


def decimal_places(text: str) -> int:
    if not re.fullmatch(r"\d+(?:\.\d+)?", text):
        raise SimulationError(f"Unsupported number notation: {text!r}")
    return len(text.partition(".")[2])


def parse_number(text: str) -> Decimal:
    decimal_places(text)
    return Decimal(text)


def format_number(value: Decimal | int, places: int | None = None) -> str:
    value = Decimal(value)
    if places is not None:
        quantum = Decimal(1).scaleb(-places)
        return f"{value.quantize(quantum):.{places}f}"
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def padded_digits(value: int, rod_count: int) -> list[int]:
    if value < 0:
        raise SimulationError("The pilot simulator handles non-negative values only")
    text = str(value)
    if len(text) > rod_count:
        raise SimulationError(f"{value} does not fit in {rod_count} rods")
    return [int(character) for character in text.zfill(rod_count)]


def bead_counts(digit: int) -> tuple[int, int]:
    if not 0 <= digit <= 9:
        raise SimulationError(f"Invalid rod digit: {digit}")
    return (1 if digit >= 5 else 0, digit % 5)


class Soroban:
    """A fixed row of rods with a movable decimal-point marker.

    ``decimal_index`` is the number of rods to the left of the decimal point.
    Thus ``rod_count - decimal_index`` is the number of fractional digits. Moving
    the marker does not move beads; it only changes place-value notation.
    """

    def __init__(self, rod_count: int, digits: list[int] | None = None, decimal_index: int | None = None):
        if rod_count < 1:
            raise SimulationError("A soroban needs at least one rod")
        self.rod_count = rod_count
        self.digits = list(digits) if digits is not None else [0] * rod_count
        if len(self.digits) != rod_count or any(not isinstance(d, int) or not 0 <= d <= 9 for d in self.digits):
            raise SimulationError("Rod digits must be integers from 0 to 9")
        self.decimal_index = rod_count if decimal_index is None else decimal_index
        if not 0 <= self.decimal_index <= rod_count:
            raise SimulationError("Decimal index is outside the rod row")

    @property
    def scale(self) -> int:
        return self.rod_count - self.decimal_index

    def value(self) -> Decimal:
        result = Decimal(0)
        for index, digit in enumerate(self.digits):
            exponent = self.decimal_index - 1 - index
            result += Decimal(digit) * (Decimal(10) ** exponent)
        return result

    def display(self) -> str:
        """Display without leading integer zeroes, retaining fractional zeroes."""
        integer_digits = self.digits[:self.decimal_index] or [0]
        first = next((i for i, digit in enumerate(integer_digits) if digit), len(integer_digits) - 1)
        integer_text = "".join(str(digit) for digit in integer_digits[first:]) or "0"
        if self.scale == 0:
            return integer_text
        fractional_text = "".join(str(digit) for digit in self.digits[self.decimal_index:])
        return f"{integer_text}.{fractional_text}"

    def rods(self) -> list[dict[str, Any]]:
        result = []
        for index, digit in enumerate(self.digits, start=1):
            upper, lower = bead_counts(digit)
            result.append({
                "rod": index,
                "digit": digit,
                "upper_beads": 1,
                "lower_beads": 4,
                "upper_active": upper,
                "lower_active": lower,
                "upper_position": "toward_bar" if upper else "away_from_bar",
                "lower_position": "toward_bar" if lower else "away_from_bar",
            })
        return result

    def snapshot(self, label: str, kind: str = "state", **extra: Any) -> dict[str, Any]:
        result = {
            "label": label,
            "kind": kind,
            "rod_count": self.rod_count,
            "digits": list(self.digits),
            "decimal_index": self.decimal_index,
            "decimal_places": self.scale,
            "value": self.display(),
            "numeric_value": format_number(self.value()),
            "rods": self.rods(),
        }
        result.update(extra)
        return result

    def with_decimal_index(self, decimal_index: int) -> "Soroban":
        return Soroban(self.rod_count, self.digits, decimal_index)

    def _record_action(self, rod: int, before: int, gesture: str, actions: list[dict[str, Any]]) -> None:
        upper, lower = bead_counts(self.digits[rod])
        after = self.digits[rod]
        actions.append({
            "rod": rod + 1,
            "from_digit": before,
            "to_digit": after,
            "gesture": gesture,
            "upper_before": bead_counts(before)[0],
            "lower_before": bead_counts(before)[1],
            "upper_after": upper,
            "lower_after": lower,
        })

    def _set_beads(self, rod: int, upper: int, lower: int, gesture: str, actions: list[dict[str, Any]]) -> None:
        before = self.digits[rod]
        if upper not in (0, 1) or not 0 <= lower <= 4:
            raise SimulationError("Invalid bead configuration")
        self.digits[rod] = upper * 5 + lower
        self._record_action(rod, before, gesture, actions)

    def _clear_rod(self, rod: int, actions: list[dict[str, Any]]) -> None:
        upper, lower = bead_counts(self.digits[rod])
        while lower:
            lower -= 1
            self._set_beads(rod, upper, lower, "lower_bead_away_from_bar", actions)
        if upper:
            self._set_beads(rod, 0, 0, "upper_bead_away_from_bar", actions)

    def _build_from_zero(self, rod: int, target: int, actions: list[dict[str, Any]]) -> None:
        if self.digits[rod] != 0:
            raise SimulationError("Build operation requires a cleared rod")
        if target >= 5:
            self._set_beads(rod, 1, 0, "upper_bead_toward_bar", actions)
            for _ in range(target - 5):
                self._set_beads(rod, 1, self.digits[rod] % 5 + 1, "lower_bead_toward_bar", actions)
        else:
            for _ in range(target):
                self._set_beads(rod, 0, self.digits[rod] + 1, "lower_bead_toward_bar", actions)

    def set_digit(self, rod: int, target: int, carry: bool = False) -> list[dict[str, Any]]:
        """Move one rod to ``target`` using only legal bead gestures.

        A carry uses a clear-and-rebuild transition. Other transitions use direct
        bead movements and explicit complement-to-5 gestures for 4 <-> 5.
        """
        if not 0 <= rod < self.rod_count or not 0 <= target <= 9:
            raise SimulationError("Invalid rod or target digit")
        old = self.digits[rod]
        actions: list[dict[str, Any]] = []
        if carry and target <= old:
            self._clear_rod(rod, actions)
            if target:
                self._build_from_zero(rod, target, actions)
        else:
            current = old
            while current != target:
                upper, lower = bead_counts(current)
                if current < target:
                    if current == 4:
                        self._set_beads(rod, 1, 0, "complement_to_5_up", actions)
                        current = 5
                    elif current == 0 and target >= 5:
                        self._set_beads(rod, 1, 0, "upper_bead_toward_bar", actions)
                        current = 5
                    else:
                        self._set_beads(rod, upper, lower + 1, "lower_bead_toward_bar", actions)
                        current += 1
                else:
                    if current == 0:
                        raise SimulationError("Cannot decrement a zero rod without a borrow")
                    if current == 5 and target == 0:
                        self._set_beads(rod, 0, 0, "upper_bead_away_from_bar", actions)
                        current = 0
                    elif current == 5:
                        self._set_beads(rod, 0, 4, "complement_to_5_down", actions)
                        current = 4
                    else:
                        self._set_beads(rod, upper, lower - 1, "lower_bead_away_from_bar", actions)
                        current -= 1
        if self.digits[rod] != target:
            raise SimulationError(f"Rod {rod + 1} ended at {self.digits[rod]}, expected {target}")
        return actions

    def add_integer(self, addend: int, label: str, technique: str) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
        """Add a non-negative integer using column arithmetic and legal bead moves.

        Every column is recorded, including an unchanged column.  The action
        offsets are local to the returned action list; the multiplication driver
        converts them to offsets in its complete action stream.  In particular,
        a carry with ``new == old`` must still be audited: it can represent a
        complement-to-ten transition whose net rod digit is unchanged.
        """
        if self.scale != 0:
            raise SimulationError("Integer addition is performed before decimal placement")
        if addend < 0:
            raise SimulationError("Negative addends are outside this pilot")
        before_value = self.value()
        add_digits = padded_digits(addend, self.rod_count)
        carry = 0
        column_states: list[dict[str, Any]] = []
        actions: list[dict[str, Any]] = []
        for index in range(self.rod_count - 1, -1, -1):
            old = self.digits[index]
            add_digit = add_digits[index]
            incoming_carry = carry
            total = old + add_digit + incoming_carry
            new = total % 10
            carry = total // 10
            action_start = len(actions)
            # A carry is an operation even when the resulting digit equals the
            # old digit.  set_digit uses a legal clear/rebuild sequence in that
            # case; an already-zero rod needs no physical bead movement.
            if new != old or carry:
                actions.extend(self.set_digit(index, new, carry=bool(carry)))
            column_states.append(self.snapshot(
                f"{label} — column {index + 1}", "column",
                column=index + 1, column_total=total, carry=carry,
                before_digit=old, add_digit=add_digit,
                incoming_carry=incoming_carry, result_digit=new,
                action_start=action_start, action_end=len(actions),
            ))
        if carry:
            raise SimulationError("Rod row overflow; increase the rod count")
        if self.value() != before_value + addend:
            raise SimulationError("Column addition does not match integer arithmetic")
        after = self.snapshot(label, "addition", technique=technique, addend=addend)
        return after, column_states, actions


def simulate_multiplication(left_text: str, right_text: str, technique: str, rod_count: int = 5) -> dict[str, Any]:
    """Simulate ``left_text × right_text`` by integer scaling and repeated addition."""
    left = parse_number(left_text)
    right = parse_number(right_text)
    left_places = decimal_places(left_text)
    right_places = decimal_places(right_text)
    left_integer = int(left * (10 ** left_places))
    right_integer = int(right * (10 ** right_places))
    if right_integer < 0:
        raise SimulationError("Negative multipliers are outside this pilot")
    expected_integer = left_integer * right_integer
    # Five rods are enough for the selected pilot items. Keep a general guard so
    # a future item cannot silently overflow the approved six-rod maximum.
    required_rods = max(rod_count, len(str(expected_integer)) + 1, left_places + right_places + 1)
    if required_rods > 6:
        raise SimulationError("Pilot item exceeds the approved six-rod maximum")
    rod_count = required_rods
    current = Soroban(rod_count)
    states = [current.snapshot("Initial zero state", "initial")]
    addition_steps: list[dict[str, Any]] = []
    column_states: list[dict[str, Any]] = []
    bead_actions: list[dict[str, Any]] = []
    for repetition in range(1, right_integer + 1):
        action_start = len(bead_actions)
        column_start = len(column_states)
        after, columns, actions = current.add_integer(
            left_integer,
            f"Repeated addition {repetition} of {left_integer}",
            technique,
        )
        for column in columns:
            column["addition_step"] = repetition
            column["action_start"] += action_start
            column["action_end"] += action_start
        for action in actions:
            action["addition_step"] = repetition
        addition_steps.append({
            "repetition": repetition,
            "addend": left_integer,
            "running_total": format_number(current.value()),
            "state": after,
            "bead_action_start": action_start,
            "bead_action_end": len(bead_actions) + len(actions),
            "column_state_start": column_start,
            "column_state_end": len(column_states) + len(columns),
        })
        states.append(after)
        column_states.extend(columns)
        bead_actions.extend(actions)
    integer_product = int(current.value())
    if integer_product != expected_integer:
        raise SimulationError("Repeated addition produced the wrong integer product")
    places = left_places + right_places
    final_index = rod_count - places
    if final_index < 1:
        raise SimulationError("Decimal point would leave no integer rod")
    final = current.with_decimal_index(final_index)
    expected = left * right
    if final.value() != expected:
        raise SimulationError("Decimal placement does not match the expected product")
    final_state = final.snapshot(
        f"No decimal shift needed; product is {integer_product}" if places == 0
        else f"Place decimal point {places} place{'s' if places != 1 else ''} left",
        "final" if places == 0 else "decimal_shift",
        decimal_places=places,
        integer_product=str(integer_product),
    )
    states.append(final_state)
    return {
        "left": left_text,
        "right": right_text,
        "left_integer": left_integer,
        "right_integer": right_integer,
        "left_decimal_places": left_places,
        "right_decimal_places": right_places,
        "decimal_places": places,
        "rod_count": rod_count,
        "integer_product": str(integer_product),
        "expected": final.display(),
        "expected_numeric": format_number(expected),
        "initial_state": states[0],
        "states": states,
        "addition_steps": addition_steps,
        "column_states": column_states,
        "bead_actions": bead_actions,
        "final_state": final_state,
        "checks": {
            "integer_arithmetic": "PASS",
            "decimal_place": "PASS",
            "rod_bounds": "PASS",
            "bead_format": "PASS",
        },
    }


def validate_action(action: dict[str, Any]) -> list[str]:
    """Return errors for one recorded bead action."""
    errors: list[str] = []
    try:
        before = int(action["from_digit"])
        after = int(action["to_digit"])
        ub = int(action["upper_before"])
        lb = int(action["lower_before"])
        ua = int(action["upper_after"])
        la = int(action["lower_after"])
    except (KeyError, TypeError, ValueError) as exc:
        return [f"Malformed bead action: {exc}"]
    gesture = action.get("gesture", "")
    if (ub, lb) != bead_counts(before) or (ua, la) != bead_counts(after):
        errors.append(f"Bead counts do not match digits in {action}")
    if gesture == "lower_bead_toward_bar":
        valid = ub == ua and lb + 1 == la and after == before + 1
    elif gesture == "lower_bead_away_from_bar":
        valid = ub == ua and lb - 1 == la and after == before - 1
    elif gesture == "upper_bead_toward_bar":
        valid = lb == la == 0 and ub == 0 and ua == 1 and after == before + 5
    elif gesture == "upper_bead_away_from_bar":
        valid = lb == la == 0 and ub == 1 and ua == 0 and after == before - 5
    elif gesture == "complement_to_5_up":
        valid = (before, after, ub, lb, ua, la) == (4, 5, 0, 4, 1, 0)
    elif gesture == "complement_to_5_down":
        valid = (before, after, ub, lb, ua, la) == (5, 4, 1, 0, 0, 4)
    else:
        valid = False
    if not valid:
        errors.append(f"Illegal or unknown bead gesture: {action}")
    return errors


def validate_simulation(simulation: dict[str, Any], *, max_value: int = 10000, max_decimal_places: int = 2, min_rods: int = 2, max_rods: int = 6) -> dict[str, Any]:
    """Independently check arithmetic, state continuity, bead gestures, and bounds."""
    errors: list[str] = []
    try:
        left = parse_number(str(simulation["left"]))
        right = parse_number(str(simulation["right"]))
        expected = left * right
        final = simulation["final_state"]
        if Decimal(str(final["numeric_value"])) != expected:
            errors.append("Final numeric value differs from operand multiplication")
        if final["value"] != simulation["expected"]:
            errors.append("Final display differs from the recorded expected answer")
        if final["decimal_places"] != simulation["decimal_places"]:
            errors.append("Final decimal-place count is wrong")
        if final["decimal_places"] > max_decimal_places:
            errors.append("Final answer exceeds decimal-place bound")
        if not min_rods <= final["rod_count"] <= max_rods:
            errors.append("Simulation rod count is outside session bounds")
        if abs(expected) > max_value:
            errors.append("Product exceeds session number bound")
        # Check every recorded state has a valid 1:4 rod representation.
        for state in simulation["states"]:
            if state["rod_count"] != len(state["digits"]):
                errors.append(f"State {state.get('label')} has inconsistent rod count")
            for rod in state["rods"]:
                digit = rod["digit"]
                if rod["upper_beads"] != 1 or rod["lower_beads"] != 4:
                    errors.append(f"State {state.get('label')} is not 1:4")
                if (rod["upper_active"], rod["lower_active"]) != bead_counts(digit):
                    errors.append(f"State {state.get('label')} has invalid bead positions")
        # Replay bead actions and require continuous rod states.
        replay = list(simulation["initial_state"]["digits"])
        for action in simulation["bead_actions"]:
            errors.extend(validate_action(action))
            rod = int(action["rod"]) - 1
            if not 0 <= rod < len(replay):
                errors.append(f"Action references invalid rod {action.get('rod')}")
                continue
            if replay[rod] != action["from_digit"]:
                errors.append(f"Bead action is discontinuous at rod {rod + 1}: {action}")
            replay[rod] = action["to_digit"]
        if replay != final["digits"]:
            errors.append("Bead-action replay does not end at the final rod state")
        # Each repeated-addition step must match exact integer arithmetic.
        running = 0
        left_integer = int(left * (10 ** simulation["left_decimal_places"]))
        for step in simulation["addition_steps"]:
            running += left_integer
            if running != int(Decimal(str(step["running_total"]))):
                errors.append(f"Repeated-addition total is wrong at step {step.get('repetition')}")
            if Decimal(str(step["state"]["numeric_value"])) != running:
                errors.append(f"Repeated-addition state is wrong at step {step.get('repetition')}")
        if running != int(simulation["integer_product"]):
            errors.append("Recorded integer product does not match repeated additions")
        # Decimal movement changes notation only, never bead positions.
        if simulation["states"][-2]["digits"] != final["digits"]:
            errors.append("Decimal placement unexpectedly moved beads")
    except (KeyError, TypeError, ValueError, SimulationError) as exc:
        errors.append(f"Simulation validation could not complete: {exc}")
    return {"status": "PASS" if not errors else "FAIL", "errors": errors}
