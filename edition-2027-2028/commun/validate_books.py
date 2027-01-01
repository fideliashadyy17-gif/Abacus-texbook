#!/usr/bin/env python3
"""Independent structural, text and geometry QC for generated MERIDIAN PDFs.

This validator never writes a book or review PDF.  It checks the generated
JSON against the actual PDF pages, including page-specific text (so a repeated
prompt elsewhere cannot hide a local clipping error), safe body geometry,
cover spines, the locked glossary and the four approved review hashes.

A programmatic PASS is not visual or print approval.  The books remain
candidates until the user reviews them and the final print/PDF gates are done.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
from pathlib import Path
import unicodedata
from typing import Any

import fitz  # PyMuPDF; use the project's /tmp/abacus-venv environment.

BASE = Path(__file__).resolve().parent
EDITION = BASE.parent
ROOT = EDITION.parent
LEVELS = ["KG", "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9"]
BOOKS_DIR = ROOT / "books"
REVIEW_HASHES = {
    "ce2-pilot-student-review.pdf": "b08776b648951d58a1558cc54df6c973a807aba5236b7848841fe01c1e4ba8a9",
    "ce2-pilot-teacher-review.pdf": "4f59362d9e6a2a8c7928674dac3175c1e2b22d974e97e38d3fc094d29b33b6d0",
    "maquette-review.pdf": "7ac8b9d2041f0042abf19290c5f6ef1e498a24b54e5f645d01431dc1a6019a64",
    "glossary-review.pdf": "0c2b26d0ad2a84872a412312a74035adef3323f5d85403c01bf45cbdc82b19f9",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm(value: Any) -> str:
    text = unicodedata.normalize("NFKD", str(value).replace("ﬁ", "fi").replace("ﬀ", "ff").replace("ﬂ", "fl")).casefold()
    return "".join(char for char in text if char.isalnum())


class Report:
    def __init__(self) -> None:
        self.rows: list[dict[str, Any]] = []

    def check(self, rule: str, ok: bool, evidence: str) -> None:
        self.rows.append({"rule": rule, "status": "OK" if ok else "FAIL", "evidence": evidence})

    @property
    def failed(self) -> list[dict[str, Any]]:
        return [row for row in self.rows if row["status"] == "FAIL"]


def collect_items(document: dict[str, Any]) -> list[tuple[dict[str, Any], str, str, dict[str, Any] | None]]:
    result: list[tuple[dict[str, Any], str, str, dict[str, Any] | None]] = []
    for record in document["sessions"]:
        sid = record["session"]["id"]
        result.extend((item, "session", sid, record) for item in record["items"])
        result.extend((item, "home", sid, record) for item in record["home_practice"])
        for assessment in record["assessments"]:
            result.extend((item, "assessment", assessment["id"], record) for item in assessment["items"])
    result.extend((item, "consolidation", item["session_id"], None) for item in document["consolidation"])
    result.extend((item, "entry", "entry", None) for item in document["entry_test"]["items"])
    return result


def page_range(start: int, count: int) -> list[int]:
    return list(range(start, start + count))


def validate_text(document: dict[str, Any], code: str, kind: str, report: Report) -> None:
    pagination = document["manifest"]["final_page_budget"]
    suffix = "Livre_Eleve" if kind == "student" else "Manuel_Enseignant"
    path = BOOKS_DIR / f"MERIDIAN_2027-2028_{code}_{suffix}.pdf"
    if not path.exists():
        report.check(f"{code} {kind} PDF", False, str(path))
        return
    doc = fitz.open(path)
    texts = [norm(page.get_text()) for page in doc]
    expected_pages = pagination["total_pages"] if kind == "student" else pagination["teacher_total_pages"]
    report.check(f"{code} {kind} page count", len(doc) == expected_pages, f"actual={len(doc)}, expected={expected_pages}")

    def has(pages: list[int], value: Any) -> bool:
        needle = norm(value)
        return bool(needle) and any(0 < page <= len(texts) and needle in texts[page - 1] for page in pages)

    misses: dict[str, list[Any]] = collections.defaultdict(list)
    tested: dict[str, int] = collections.defaultdict(int)

    def miss(field: str, value: Any) -> None:
        misses[field].append(value)

    for item, category, owner, record in collect_items(document):
        iid = item["id"]
        prompt = item.get("prompt", {})
        is_dictation = item.get("kind") == "dictation"
        if category == "session":
            pages = list(record["student_pages"] if kind == "student" else record["teacher_pages"])
            if kind == "teacher":
                pages = pages[:1]
            if is_dictation and record["session"]["id"] == document["sessions"][-1]["session"]["id"]:
                pages.append(pagination["supplement_start"])
            tested["id"] += 1
            if not has(pages, iid):
                miss("id", (iid, pages))
            # Student dictation is intentionally an audio/response activity;
            # its ID and writing rule are visible, while the teacher reads the
            # complete spoken script.  Other prompts are checked in both books.
            if not (kind == "student" and is_dictation):
                for language in ["en", "fr"]:
                    field = f"prompt_{language}"
                    tested[field] += 1
                    if not has(pages, prompt.get(language, "")):
                        miss(field, (iid, pages))
            if kind == "teacher" and is_dictation:
                for language in ["en", "fr"]:
                    field = f"spoken_{language}"
                    tested[field] += 1
                    if not has(pages, item.get("spoken", {}).get(language, "")):
                        miss(field, (iid, pages))
        elif category in {"home", "consolidation"}:
            pages = page_range(pagination["supplement_start"], pagination["supplement_pages"])
            tested["id"] += 1
            if not has(pages, iid):
                miss("id", (iid, pages))
            for language in ["en", "fr"]:
                field = f"prompt_{language}"
                tested[field] += 1
                if not has(pages, prompt.get(language, "")):
                    miss(field, (iid, pages))
        elif category == "assessment":
            if kind == "student":
                pages = list(record["student_pages"])
            else:
                pages = page_range(pagination["assessment_key_start"], pagination["assessment_key_pages"])
            tested["id"] += 1
            if not has(pages, iid):
                miss("id", (iid, pages))
            for language in ["en", "fr"]:
                field = f"prompt_{language}"
                tested[field] += 1
                if not has(pages, prompt.get(language, "")):
                    miss(field, (iid, pages))
        elif category == "entry":
            pages = [7, 8]
            tested["id"] += 1
            if not has(pages, iid):
                miss("id", (iid, pages))
            for language in ["en", "fr"]:
                field = f"prompt_{language}"
                tested[field] += 1
                if not has(pages, prompt.get(language, "")):
                    miss(field, (iid, pages))
        if kind == "teacher":
            if category == "assessment":
                pages = page_range(pagination["assessment_key_start"], pagination["assessment_key_pages"])
            else:
                pages = page_range(pagination["regular_key_start"], pagination["regular_key_pages"])
            tested["answer"] += 1
            if not has(pages, item.get("answer", "")):
                miss("answer", (iid, pages))

    instructions = {
        (item["instruction"]["en"], item["instruction"]["fr"])
        for item, _, _, _ in collect_items(document) if item.get("instruction")
    }
    for english, french in instructions:
        for language, text in [("en", english), ("fr", french)]:
            field = f"instruction_{language}"
            tested[field] += 1
            if not has([4], text):
                miss(field, text)

    for field in sorted(tested):
        examples = misses.get(field, [])[:4]
        report.check(
            f"{code} {kind} {field}",
            not misses.get(field),
            f"tested={tested[field]}, missing={len(misses.get(field, []))}, examples={examples}",
        )

    # The complete locked glossary must be on the glossary pages, not merely
    # somewhere else in the book.
    glossary_start = pagination["glossary_start"] if kind == "student" else pagination["teacher_glossary_start"]
    glossary_end = pagination["glossary_end"] if kind == "student" else pagination["teacher_glossary_end"]
    glossary_pages = list(range(glossary_start, glossary_end + 1))
    glossary_misses: list[Any] = []
    for term in document["glossary"]["terms"]:
        for language in ["en", "fr"]:
            if not has(glossary_pages, term[language]):
                glossary_misses.append((term["en"], language))
    report.check(f"{code} {kind} glossary pages", not glossary_misses, f"terms=318, missing={len(glossary_misses)}, pages={glossary_start}-{glossary_end}, examples={glossary_misses[:4]}")

    if kind == "teacher":
        error_pages = page_range(pagination["common_error_start"], pagination["common_error_pages"])
        error_misses: list[Any] = []
        for record in document["sessions"]:
            for error in record["common_errors"]:
                for language in ["en", "fr"]:
                    if not has(error_pages, error[language]):
                        error_misses.append((record["session"]["id"], language))
        report.check(f"{code} teacher common-error pages", not error_misses, f"errors=105, missing={len(error_misses)}, pages={error_pages[0]}-{error_pages[-1]}, examples={error_misses[:4]}")

    # With clip:false, any body text outside the safe rectangle is a real
    # overflow, not something hidden by the composer.
    geometry_issues: list[Any] = []
    for page_number, page in enumerate(doc, 1):
        for block in page.get_text("dict")["blocks"]:
            if "lines" not in block:
                continue
            for line in block["lines"]:
                for span in line["spans"]:
                    x0, y0, x1, y1 = span["bbox"]
                    text = span["text"].strip()
                    if text and y0 >= 45 and y0 <= 815 and (x0 < 47 or x1 > 566 or y1 > 812):
                        geometry_issues.append((page_number, text[:50], tuple(round(v, 1) for v in span["bbox"])))
    report.check(f"{code} {kind} safe geometry", not geometry_issues, f"issues={len(geometry_issues)}, examples={geometry_issues[:4]}")


def validate_covers(document: dict[str, Any], code: str, report: Report) -> None:
    pagination = document["manifest"]["final_page_budget"]
    for book_type in ["student", "teacher"]:
        suffix = "Livre_Eleve" if book_type == "student" else "Manuel_Enseignant"
        path = BOOKS_DIR / f"MERIDIAN_2027-2028_{code}_Couverture_{suffix}.pdf"
        if not path.exists():
            report.check(f"{code} {book_type} cover", False, str(path))
            continue
        doc = fitz.open(path)
        issues: list[Any] = []
        if len(doc) != 3:
            issues.append(f"page count {len(doc)}")
        for page_number, page in enumerate(doc, 1):
            for block in page.get_text("dict")["blocks"]:
                if "lines" not in block:
                    continue
                for line in block["lines"]:
                    for span in line["spans"]:
                        x0, y0, x1, y1 = span["bbox"]
                        if span["text"].strip() and (x0 < -0.5 or y0 < -0.5 or x1 > page.rect.width + 0.5 or y1 > page.rect.height + 0.5):
                            issues.append((page_number, span["text"][:40], span["bbox"]))
        total = pagination["total_pages"] if book_type == "student" else pagination["teacher_total_pages"]
        spine_mm = math.ceil(total / 2) * 0.1 + 2
        expected_spine_width = (spine_mm + 6) / 25.4 * 72
        if len(doc) >= 2 and abs(doc[1].rect.width - expected_spine_width) > 0.6:
            issues.append(f"spine width {doc[1].rect.width} != {expected_spine_width}")
        spine_text = norm(doc[1].get_text()) if len(doc) >= 2 else ""
        if "meridian" not in spine_text or code.casefold() not in spine_text or "dos" not in spine_text:
            issues.append("incomplete spine text")
        report.check(f"{code} {book_type} cover", not issues, f"pages={len(doc)}, spine_mm={spine_mm}, issues={issues[:4]}")


def validate_review_hashes(report: Report) -> None:
    for filename, expected in REVIEW_HASHES.items():
        path = EDITION / "review" / filename
        actual = sha256(path) if path.exists() else "missing"
        report.check(f"approved review {filename}", actual == expected, f"expected={expected}, actual={actual}")


def validate_level(code: str) -> Report:
    report = Report()
    content_path = EDITION / code / "sources" / "content.json"
    if not content_path.exists():
        report.check(f"{code} content JSON", False, str(content_path))
        return report
    document = json.loads(content_path.read_text(encoding="utf-8"))
    pagination = document["manifest"]["final_page_budget"]
    report.check(f"{code} derived student/teacher budgets", pagination["student_pages"] == pagination["total_pages"] and pagination["teacher_pages"] == pagination["teacher_total_pages"], f"student={pagination['student_pages']}, teacher={pagination['teacher_pages']}")
    for kind in ["student", "teacher"]:
        validate_text(document, code, kind, report)
    validate_covers(document, code, report)
    # The composer must not reintroduce hidden clipping.
    for book_type, directory, filename in [("student", "eleve", f"{code}_student.typ"), ("teacher", "manuel", f"{code}_teacher.typ")]:
        source = EDITION / code / directory / filename
        text = source.read_text(encoding="utf-8") if source.exists() else ""
        report.check(f"{code} {book_type} no forced clipping", bool(text) and "clip: true" not in text and "clip: false" in text, str(source))
    return report


def main() -> None:
    global BOOKS_DIR
    parser = argparse.ArgumentParser()
    parser.add_argument("levels", nargs="*", default=LEVELS)
    parser.add_argument("--books-dir", type=Path, default=BOOKS_DIR, help="Directory containing the 40 generated PDFs")
    parser.add_argument("--json", type=Path)
    parser.add_argument("--markdown", type=Path)
    args = parser.parse_args()
    BOOKS_DIR = args.books_dir.resolve()
    codes = [code.upper() for code in args.levels]
    reports = {code: validate_level(code) for code in codes}
    review_report = Report()
    validate_review_hashes(review_report)
    all_rows = [{"level": code, **row} for code, report in reports.items() for row in report.rows]
    all_rows += [{"level": "review", **row} for row in review_report.rows]
    failures = [row for row in all_rows if row["status"] == "FAIL"]
    result = {
        "status": "PASS" if not failures else "FAIL",
        "levels": codes,
        "checks": len(all_rows),
        "failures": len(failures),
        "visual_and_print_approval": "pending_user_review",
        "official_curriculum_certification": False,
        "books": {code: {"student_pages": json.loads((EDITION / code / "sources" / "content.json").read_text(encoding="utf-8"))["manifest"]["final_page_budget"]["total_pages"], "teacher_pages": json.loads((EDITION / code / "sources" / "content.json").read_text(encoding="utf-8"))["manifest"]["final_page_budget"]["teacher_total_pages"]} for code in codes},
        "failed_checks": failures,
        "checks_detail": all_rows,
    }
    for code, report in reports.items():
        print(f"{code}: {len(report.rows) - len(report.failed)}/{len(report.rows)} PASS; failures={len(report.failed)}")
        for row in report.failed[:12]:
            print(f"  FAIL {row['rule']}: {row['evidence']}")
    print(f"review hashes: {len(review_report.rows) - len(review_report.failed)}/{len(review_report.rows)} PASS")
    print(f"TOTAL: {len(all_rows) - len(failures)}/{len(all_rows)} PASS; failures={len(failures)}")
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.markdown:
        lines = [
            "# MERIDIAN generated-book QC",
            "",
            f"**Status: {result['status']} — {len(failures)} failure(s).**",
            "",
            "Programmatic checks do not constitute visual, print, curriculum or final-delivery approval.",
            "The four approved review PDFs are hash-checked and are never rebuilt by this validator.",
            "",
            "| Level | Student pages | Teacher pages | Checks | Failures |",
            "| --- | ---: | ---: | ---: | ---: |",
        ]
        for code, report in reports.items():
            pages = result["books"][code]
            lines.append(f"| {code} | {pages['student_pages']} | {pages['teacher_pages']} | {len(report.rows)} | {len(report.failed)} |")
        lines += ["", "## Failed checks", ""]
        if not failures:
            lines.append("None.")
        for row in failures:
            lines.append(f"- **{row['level']} / {row['rule']}:** {row['evidence']}")
        args.markdown.parent.mkdir(parents=True, exist_ok=True)
        args.markdown.write_text("\n".join(lines) + "\n", encoding="utf-8")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
