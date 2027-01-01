#!/usr/bin/env python3
"""Independent content QC for generated MERIDIAN level JSON files.

The validator reloads the JSON, reconstructs each simulation from its operands,
and compares answers, state/action hashes, technique rules, bilingual pairs,
assessment points, page references and teacher timings.  It does not modify the
canonical progression, glossary, old editions or approved review PDFs.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any

BASE = Path(__file__).resolve().parent
COMMUN = BASE.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))
import content as c  # noqa: E402


class Report:
    def __init__(self) -> None:
        self.rows: list[dict[str, Any]] = []

    def check(self, rule: str, ok: bool, evidence: str) -> None:
        self.rows.append({"rule": rule, "status": "OK" if ok else "FAIL", "evidence": evidence})

    @property
    def failed(self) -> list[dict[str, Any]]:
        return [row for row in self.rows if row["status"] == "FAIL"]


def all_items(document: dict[str, Any]) -> list[tuple[dict[str, Any], dict[str, Any], Any]]:
    """Return item, canonical session, and source level for every generated item."""
    plan = c.read_json(COMMUN / "progression.json")
    result: list[tuple[dict[str, Any], dict[str, Any], Any]] = []
    levels = {level["code"]: level for level in plan["levels"]}
    for session_record in document["sessions"]:
        session = session_record["session"]
        level = document["level"]
        for item in session_record["items"] + session_record["home_practice"]:
            result.append((item, session, level))
        for assessment in session_record["assessments"]:
            for item in assessment["items"]:
                result.append((item, session, level))
    for item in document["consolidation"]:
        session = next(s for s in document["level"]["sessions"] if s["id"] == item["session_id"])
        result.append((item, session, document["level"]))
    entry = document["entry_test"]
    source_level = levels[entry["source_level"]]
    source_session = next(s for s in source_level["sessions"] if s["id"] == entry["source_session"])
    for item in entry["items"]:
        result.append((item, source_session, source_level))
    return result


def check_pairs(value: Any, path: str, errors: list[str]) -> None:
    if isinstance(value, dict):
        if "en" in value or "fr" in value:
            if set(value) != {"en", "fr"}:
                errors.append(f"{path}: pair must have exactly en/fr keys")
            else:
                if not isinstance(value["en"], str) or not value["en"].strip():
                    errors.append(f"{path}.en: missing/empty English text")
                if not isinstance(value["fr"], str) or not value["fr"].strip():
                    errors.append(f"{path}.fr: missing/empty French text")
        for key, child in value.items():
            check_pairs(child, f"{path}.{key}", errors)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            check_pairs(child, f"{path}[{index}]", errors)


def prose_values(item: dict[str, Any]) -> list[str]:
    result: list[str] = []
    for key in ["prompt", "instruction", "expression", "spoken", "answer_words", "unit"]:
        value = item.get(key)
        if isinstance(value, dict):
            result.extend(str(value.get(language, "")) for language in ["en", "fr"])
        elif isinstance(value, str):
            result.append(value)
    result.append(str(item.get("answer", "")))
    return result


def validate_item(item: dict[str, Any], session: dict[str, Any], level: dict[str, Any], report: Report) -> None:
    item_id = item.get("id", "<missing>")
    try:
        operation = item["operation"]
        technique = item["technique"]
        left = str(item["operands"]["left"]) if operation != "read" else str(item["verification"]["state_trace"][-1]["numeric_value"])
        # Reading items store the value in answer_numeric; using that canonical
        # generated value avoids reconstructing trailing zeroes from a display.
        if operation == "read":
            left = str(item["answer_numeric"])
            if item["answer_places"]:
                left = c.fixed(left, item["answer_places"])
            right = ""
        else:
            right = str(item["operands"]["right"])
        simulation = c.simulate_for(operation, left, right, technique, session, dictation=item["kind"] == "dictation", rods=item["verification"]["rod_count"] if operation == "read" else None)
        expected = Decimal(simulation["expected_numeric"])
        if Decimal(str(item["answer_numeric"])) != expected:
            raise ValueError(f"answer_numeric {item['answer_numeric']} != regenerated {expected}")
        if item["answer"] != c.display(expected, simulation["decimal_places"]):
            raise ValueError(f"answer display {item['answer']} != regenerated {c.display(expected, simulation['decimal_places'])}")
        verification = item["verification"]
        if verification.get("status") != "PASS":
            raise ValueError("stored verification is not PASS")
        if verification.get("expected") != simulation["expected"] or verification.get("actual") != simulation["expected"]:
            raise ValueError("stored expected/actual differs from regenerated simulation")
        if verification.get("state_trace_sha256") != c.state_digest(simulation["states"]):
            raise ValueError("state trace hash differs")
        if verification.get("bead_action_sha256") != c.actions_digest(simulation["bead_actions"]):
            raise ValueError("bead action hash differs")
        if verification.get("bead_action_count") != len(simulation["bead_actions"]):
            raise ValueError("bead action count differs")
        inverse = simulation.get("inverse")
        stored_inverse = verification.get("inverse_verification")
        if bool(inverse) != bool(stored_inverse):
            raise ValueError("inverse verification presence differs")
        if inverse and stored_inverse:
            if stored_inverse.get("state_trace_sha256") != c.state_digest(inverse["states"]):
                raise ValueError("inverse state trace hash differs")
            if stored_inverse.get("bead_action_sha256") != c.actions_digest(inverse["bead_actions"]):
                raise ValueError("inverse bead action hash differs")
            if Decimal(stored_inverse["product"]) != Decimal(str(item["operands"]["left"])):
                raise ValueError("inverse product does not reproduce dividend")
        if technique not in c.session_techniques(session):
            raise ValueError(f"technique {technique} is not allowed/reviewed in {session['id']}")
        if item["kind"] == "dictation":
            if not item.get("spoken") or not item.get("target_words"):
                raise ValueError("dictation lacks spoken script or target words")
            if item.get("seconds") != session["dictation"]["seconds_per_term"]:
                raise ValueError("dictation pace differs from progression")
        if not item.get("rubric") or sum(rule["points"] for rule in item["rubric"]) != (5 if item["kind"] in {"assessment", "entry_test"} else 4):
            raise ValueError("item rubric is missing or has wrong points")
        pair_errors: list[str] = []
        check_pairs(item, item_id, pair_errors)
        if pair_errors:
            raise ValueError("; ".join(pair_errors))
        # A comma followed by one or two digits is not valid thousands notation;
        # English notation requires a point for decimals in both languages.
        for text in prose_values(item):
            if re.search(r"(?<![\d,])\d+,\d{1,2}(?!\d)", text):
                raise ValueError(f"possible French decimal comma in {text!r}")
        report.check(f"item {item_id}", True, f"PASS {operation}/{technique}; answer={item['answer']}; states/actions regenerated")
    except Exception as exc:  # report every item failure, then continue
        report.check(f"item {item_id}", False, str(exc))


def validate_document(document: dict[str, Any], report: Report) -> None:
    level = document["level"]
    code = level["code"]
    report.check(f"{code} structure", len(document["sessions"]) == 35 and len(level["modules"]) == 6, f"sessions={len(document['sessions'])}, modules={len(level['modules'])}")
    assessments = document["assessments"]
    counts = {kind: sum(a["type"] == kind for a in assessments) for kind in ["mini_check", "module", "final"]}
    report.check(f"{code} assessments", counts == {"mini_check": 6, "module": 6, "final": 1} and len(assessments) == 13, str(counts))
    report.check(f"{code} entry test", document["entry_test"]["outside_35_sessions"] is True and len(document["entry_test"]["items"]) == 4 and document["entry_test"]["max_points"] == 20, "outside 35 sessions; four 5-point items; 20 points")
    report.check(f"{code} certification", document["manifest"]["official_curriculum_certification"] is False and document["manifest"]["official_equivalence"] == "not_certified", "official certification remains false/not_certified")
    report.check(f"{code} print status", document["manifest"]["final_print_approval"] is False and document["manifest"]["fresh_visual_approval_required"] is True, "visual and print approval remain pending")

    for item, session, source_level in all_items(document):
        validate_item(item, session, source_level, report)

    # Assessment keys, points, and rubrics.
    for assessment in assessments:
        aid = assessment["id"]
        expected_count = 1 if assessment["type"] == "mini_check" else 4 if assessment["type"] == "module" else 6
        points_ok = len(assessment["items"]) == expected_count and all(item.get("points") == 5 for item in assessment["items"]) and sum(item["points"] for item in assessment["items"]) == assessment["max_points"]
        rubric_ok = sum(rule["points"] for rule in assessment["rubric"]) == 5 and assessment["answer_key_status"] == "generated_verified" and assessment["rubric_status"] == "generated_verified"
        report.check(f"assessment {aid}", points_ok and rubric_ok, f"items={len(assessment['items'])}, max_points={assessment['max_points']}, rubric_points=5")
        session = next(s for s in level["sessions"] if s["id"] == assessment["session_id"])
        coverage = set(assessment.get("technique_coverage", []))
        allowed = set(c.session_techniques(session))
        report.check(f"assessment technique {aid}", coverage <= allowed, f"coverage={sorted(coverage)}; allowed={sorted(allowed)}")
        expected_page = assessment["student_page"]
        actual_pages = c.session_pages(level, session)
        report.check(f"assessment mirror {aid}", assessment["teacher_page"] == expected_page and expected_page in actual_pages[:2], f"student/teacher page {expected_page}; session spread {actual_pages[:2]}")

    # Teacher timings and page mirror.
    for record in document["sessions"]:
        session = record["session"]
        sid = session["id"]
        timing = record["teacher_script"]
        total = sum(step["duration_minutes"] for step in timing)
        contiguous = all(step["start_minute"] == index and step["end_minute"] == step["start_minute"] + step["duration_minutes"] for index, step in enumerate(timing)) if False else all(
            step["start_minute"] == (timing[index - 1]["end_minute"] if index else 0)
            for index, step in enumerate(timing)
        )
        report.check(f"timing {sid}", total == 45 and contiguous and timing[-1]["end_minute"] == 45, f"total={total}, final={timing[-1]['end_minute']}, steps={len(timing)}")
        expected_pages = list(c.session_pages(level, session)[:2])
        report.check(f"mirror {sid}", record["student_pages"] == expected_pages and record["teacher_pages"] == expected_pages, f"student/teacher={expected_pages}")
        for assessment in record["assessments"]:
            expected_duration = assessment["duration_minutes"]
            actual = next((step["duration_minutes"] for step in timing if step["title"] == assessment["title_en"] or step["title"].get("en") == assessment["title_en"]), None)
            # The assessment step title is a bilingual pair; check by duration
            # and type as well as by its generated title.
            duration_ok = any(step["duration_minutes"] == expected_duration and step["title"].get("en") == assessment["title_en"] for step in timing)
            report.check(f"assessment timing {assessment['id']}", duration_ok, f"expected={expected_duration}, actual={actual}")
        dictation = [item for item in record["items"] if item["kind"] == "dictation"]
        dictation_ok = len(dictation) == session["dictation"]["terms"] and sum(item["seconds"] for item in dictation) == session["dictation"]["duration_seconds"]
        report.check(f"dictation {sid}", dictation_ok, f"terms={len(dictation)}, seconds={sum(item['seconds'] for item in dictation)}")
        # No duplicate displayed prompt/state within a session, including home
        # practice and integrated assessments.  Spiral repetition across sessions
        # is intentional and is reported separately, not treated as a failure.
        session_items = record["items"] + record["home_practice"] + [item for a in record["assessments"] for item in a["items"]]
        session_items += [item for item in document["consolidation"] if item["session_id"] == sid]
        signatures = [c.item_signature(item) for item in session_items]
        duplicates = sorted({signature for signature in signatures if signatures.count(signature) > 1})
        report.check(f"duplicates {sid}", not duplicates, f"items={len(signatures)}, duplicates={len(duplicates)}")

    # Glossary lock and complete pair coverage.
    glossary = document["glossary"]
    canonical = json.dumps(glossary["terms"], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    report.check(f"{code} glossary", len(glossary["terms"]) == 318 and digest == glossary["terms_sha256"] == document["manifest"]["glossary_sha256"], f"terms={len(glossary['terms'])}, sha256={digest}")
    glossary_pairs = {(term["en"], term["fr"]) for term in glossary["terms"]}
    required_pairs = {(s["math"]["notion_en"], s["math"]["notion_fr"]) for l in c.read_json(COMMUN / "progression.json")["levels"] for s in l["sessions"]}
    required_pairs |= {(t["label_en"], t["label_fr"]) for t in c.read_json(COMMUN / "progression.json")["technique_catalog"]}
    report.check(f"{code} glossary coverage", required_pairs <= glossary_pairs, f"required={len(required_pairs)}, missing={len(required_pairs - glossary_pairs)}")

    # Pagination is derived, not silently inherited from the proposed budget.
    pagination = document["manifest"]["final_page_budget"]
    total = pagination["total_pages"]
    report.check(f"{code} pagination", total % 4 == 0 and pagination["glossary_end"] == total and pagination["glossary_start"] == pagination["supplement_end"] + 1 and pagination["session_spreads"] == [10, 84], f"total={total}, supplement={pagination['supplement_start']}-{pagination['supplement_end']}, glossary={pagination['glossary_start']}-{pagination['glossary_end']}")
    teacher_total = pagination["teacher_total_pages"]
    teacher_pagination_ok = (
        teacher_total % 4 == 0
        and pagination["teacher_pages"] == teacher_total
        and pagination["student_pages"] == total
        and pagination["assessment_key_start"] == pagination["supplement_end"] + 1
        and pagination["regular_key_start"] == pagination["assessment_key_start"] + pagination["assessment_key_pages"]
        and pagination["common_error_start"] == pagination["regular_key_start"] + pagination["regular_key_pages"]
        and pagination["teacher_glossary_start"] == pagination["common_error_start"] + pagination["common_error_pages"]
        and pagination["teacher_glossary_end"] == teacher_total
        and pagination["assessment_key_pages"] == 12
        and pagination["regular_key_pages"] == 16
        and pagination["common_error_pages"] == 8
        and pagination["glossary_pages"] == 16
    )
    report.check(f"{code} teacher pagination", teacher_pagination_ok, f"teacher_total={teacher_total}, assessment={pagination['assessment_key_start']}+{pagination['assessment_key_pages']}, regular={pagination['regular_key_start']}+{pagination['regular_key_pages']}, common={pagination['common_error_start']}+{pagination['common_error_pages']}, glossary={pagination['teacher_glossary_start']}-{pagination['teacher_glossary_end']}")
    report.check(f"{code} derived budget disclosure", document["manifest"]["canonical_proposed_page_budget"]["status"] == "proposed_not_validated" and pagination["status"].startswith("derived_layout"), "canonical proposal retained; derived layout explicitly pending review")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("content", nargs="+", type=Path)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--markdown", type=Path)
    args = parser.parse_args()
    failures = 0
    all_rows: list[dict[str, Any]] = []
    for path in args.content:
        document = c.read_json(path)
        report = Report()
        validate_document(document, report)
        failed = report.failed
        failures += len(failed)
        print(f"{path}: {len(report.rows) - len(failed)}/{len(report.rows)} PASS; failures={len(failed)}")
        for row in failed[:25]:
            print(f"  FAIL {row['rule']}: {row['evidence']}")
        all_rows.extend({"content": str(path), **row} for row in report.rows)
    result = {"status": "PASS" if failures == 0 else "FAIL", "failures": failures, "checks": all_rows}
    if args.json:
        args.json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.markdown:
        lines = ["# Generated content QC", "", f"**Status: {result['status']} — {failures} failure(s).**", "", "| Rule | Status | Evidence |", "| --- | --- | --- |"]
        for row in all_rows:
            lines.append(f"| {row['rule'].replace('|', '/')} | {row['status']} | {row['evidence'].replace('|', '/')} |")
        args.markdown.write_text("\n".join(lines) + "\n", encoding="utf-8")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
