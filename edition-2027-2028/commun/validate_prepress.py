#!/usr/bin/env python3
"""Validate print-review PDF page boxes, fonts, images and page geometry.

Run against books/print-review/, not the visual-candidate directory.  A PASS
means programmatic prepress checks passed; it is not physical print, grayscale,
crop, bleed, curriculum, or final-delivery certification.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[2]
EDITION = ROOT / "edition-2027-2028"
MM = 72 / 25.4
LEVELS = ["KG", "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def close_rect(actual: fitz.Rect, expected: fitz.Rect, tolerance: float = 0.25) -> bool:
    return all(abs(a - b) <= tolerance for a, b in zip(actual, expected))


def expected_pages(code: str, kind: str) -> int:
    document = json.loads((EDITION / code / "sources" / "content.json").read_text(encoding="utf-8"))
    budget = document["manifest"]["final_page_budget"]
    return budget["total_pages"] if kind == "student" else budget["teacher_total_pages"]


def expected_spine_width(code: str, kind: str) -> float:
    pages = expected_pages(code, kind)
    spine_mm = math.ceil(pages / 2) * 0.1 + 2
    return (spine_mm + 6) * MM


def validate_file(path: Path, books_dir: Path) -> dict[str, Any]:
    name = path.name
    code = next((level for level in LEVELS if f"_{level}_" in name), None)
    kind = "teacher" if "Manuel_Enseignant" in name else "student"
    is_cover = "Couverture" in name
    issues: list[dict[str, Any]] = []
    document = fitz.open(path)
    expected_count = 3 if is_cover else expected_pages(code, kind)  # type: ignore[arg-type]
    if len(document) != expected_count:
        issues.append({"rule": "page_count", "actual": len(document), "expected": expected_count})
    raster_count = 0
    for page_number, page in enumerate(document, 1):
        rect = fitz.Rect(page.rect)
        expected_width = expected_spine_width(code, kind) if is_cover and page_number == 2 else 216 * MM  # type: ignore[arg-type]
        if abs(rect.width - expected_width) > 0.8 or abs(rect.height - 303 * MM) > 0.8:
            issues.append({"rule": "page_size", "page": page_number, "actual": [rect.width, rect.height], "expected": [expected_width, 303 * MM]})
        trim = fitz.Rect(3 * MM, 3 * MM, rect.width - 3 * MM, rect.height - 3 * MM)
        for box_name, actual, expected in [
            ("trimbox", page.trimbox, trim),
            ("artbox", page.artbox, trim),
            ("bleedbox", page.bleedbox, rect),
            ("cropbox", page.cropbox, rect),
        ]:
            if not close_rect(actual, expected):
                issues.append({"rule": box_name, "page": page_number, "actual": list(actual), "expected": list(expected)})
        for block in page.get_text("dict")["blocks"]:
            if "lines" not in block:
                continue
            for line in block["lines"]:
                for span in line["spans"]:
                    if not span["text"].strip():
                        continue
                    x0, y0, x1, y1 = span["bbox"]
                    if x0 < -0.5 or y0 < -0.5 or x1 > rect.width + 0.5 or y1 > rect.height + 0.5:
                        issues.append({"rule": "text_outside_page", "page": page_number, "text": span["text"][:60]})
                    if is_cover:
                        # Cover pages have their own trim geometry; in particular,
                        # the narrow spine must not be checked against the A4
                        # body rectangle used by the interior manuals.
                        if x0 < trim.x0 - 0.5 or y0 < trim.y0 - 0.5 or x1 > trim.x1 + 0.5 or y1 > trim.y1 + 0.5:
                            issues.append({"rule": "cover_text_outside_trim", "page": page_number, "text": span["text"][:60], "bbox": list(span["bbox"])})
                    else:
                        # Header/footer live outside the body rectangle.  Any body
                        # span crossing the safe side/bottom boundary is an issue.
                        if 45 <= y0 <= 815 and (x0 < 47 or x1 > 566 or y1 > 812):
                            issues.append({"rule": "body_safe_geometry", "page": page_number, "text": span["text"][:60], "bbox": list(span["bbox"])})
        for font in page.get_fonts(full=True):
            try:
                extracted = document.extract_font(font[0])
                if not extracted or not extracted[3]:
                    issues.append({"rule": "font_not_embedded", "page": page_number, "font": font[3]})
            except Exception as exc:
                issues.append({"rule": "font_check_error", "page": page_number, "font": font[3], "error": str(exc)})
        for image in page.get_image_info(xrefs=True):
            raster_count += 1
            bbox = fitz.Rect(image["bbox"])
            width_inches = max(bbox.width, 1) / 72
            height_inches = max(bbox.height, 1) / 72
            dpi = min(image["width"] / width_inches, image["height"] / height_inches)
            if dpi < 300:
                issues.append({"rule": "raster_below_300dpi", "page": page_number, "dpi": dpi})
    result = {
        "file": name,
        "directory": str(books_dir),
        "pages": len(document),
        "expected_pages": expected_count,
        "raster_images": raster_count,
        "sha256": sha256(path),
        "issues": issues,
    }
    document.close()
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--books-dir", type=Path, default=ROOT / "books" / "print-review")
    parser.add_argument("--json", type=Path)
    parser.add_argument("--markdown", type=Path)
    args = parser.parse_args()
    books_dir = args.books_dir.resolve()
    paths = sorted(books_dir.glob("*.pdf"))
    rows = [validate_file(path, books_dir) for path in paths]
    expected_names = {path.name for path in (ROOT / "books").glob("*.pdf")}
    actual_names = {path.name for path in paths}
    summary_issues: list[dict[str, Any]] = []
    if actual_names != expected_names:
        summary_issues.append({"rule": "file_set", "missing": sorted(expected_names - actual_names), "extra": sorted(actual_names - expected_names)})
    manifest_path = EDITION / "commun" / "print-review-manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for row in manifest.get("files", []):
            source = ROOT / row["source"]
            if not source.exists() or sha256(source) != row["source_sha256"]:
                summary_issues.append({"rule": "source_candidate_changed", "file": row["file"]})
            if not row.get("text_identical") or not row.get("pixel_identical_at_0_25_scale"):
                summary_issues.append({"rule": "print_copy_render_mismatch", "file": row["file"]})
    else:
        summary_issues.append({"rule": "print_review_manifest", "error": "missing"})
    failures = [{"file": row["file"], **issue} for row in rows for issue in row["issues"]] + summary_issues
    result = {
        "status": "PASS" if not failures else "FAIL",
        "books_dir": str(books_dir),
        "files": len(rows),
        "pages": sum(row["pages"] for row in rows),
        "raster_images": sum(row["raster_images"] for row in rows),
        "failures": len(failures),
        "visual_and_print_approval": "pending_user_review",
        "official_curriculum_certification": False,
        "failed_checks": failures,
        "files_detail": rows,
    }
    print(json.dumps({"status": result["status"], "files": len(rows), "pages": result["pages"], "raster_images": result["raster_images"], "failures": len(failures)}, ensure_ascii=False))
    for failure in failures[:20]:
        print("FAIL", failure)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.markdown:
        lines = [
            "# MERIDIAN prepress review",
            "",
            f"**Programmatic status: {result['status']} — {len(failures)} failure(s).**",
            "",
            f"Checked **{len(rows)} PDFs / {result['pages']} pages** in `{books_dir}`.",
            "",
            "This is not physical print approval, grayscale/crop/bleed certification, official curriculum certification, audio approval, or final delivery approval.",
            "",
            "| Check | Result |",
            "| --- | --- |",
            f"| PDF files | {len(rows)} |",
            f"| Pages | {result['pages']} |",
            f"| Raster images below 300 dpi | {sum(1 for row in rows for issue in row['issues'] if issue['rule'] == 'raster_below_300dpi')} |",
            f"| Page-box, font, geometry, and file-set failures | {len(failures)} |",
            "",
            "The visual-candidate PDFs in `books/` remain unchanged; `print-review-manifest.json` records their hashes and the text/pixel identity checks.",
            "",
            "## Failed checks",
            "",
        ]
        if not failures:
            lines.append("None.")
        for failure in failures:
            lines.append(f"- `{failure}`")
        args.markdown.parent.mkdir(parents=True, exist_ok=True)
        args.markdown.write_text("\n".join(lines) + "\n", encoding="utf-8")
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
