#!/usr/bin/env python3
"""Create non-destructive print-review copies with explicit PDF page boxes.

The visual candidate PDFs in books/ are left byte-for-byte untouched.  The
copies in books/print-review/ have a 3 mm bleed on every side, an A4 TrimBox
for full-size pages, and the corresponding trimmed spine box for cover spines.
This is a prepress preparation step, not final print approval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import pymupdf as fitz

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "books"
OUTPUT = SOURCE / "print-review"
MANIFEST = ROOT / "edition-2027-2028" / "commun" / "print-review-manifest.json"
MM = 72 / 25.4


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pixel_digest(page: fitz.Page, scale: float = 0.25) -> str:
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)
    return hashlib.sha256(pix.samples).hexdigest()


def prepare(source: Path, output: Path, verify: bool = True) -> dict:
    document = fitz.open(source)
    source_hashes = [pixel_digest(page) for page in document] if verify else []
    source_text = [page.get_text() for page in document] if verify else []
    for page in document:
        rect = fitz.Rect(page.rect)
        trim = fitz.Rect(3 * MM, 3 * MM, rect.width - 3 * MM, rect.height - 3 * MM)
        # Keep the full bleed visible in viewers/printing while declaring the
        # actual A4 trim and artwork rectangles explicitly.
        page.set_cropbox(rect)
        page.set_bleedbox(rect)
        page.set_trimbox(trim)
        page.set_artbox(trim)
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + ".tmp")
    document.save(temporary, garbage=4, deflate=True)
    document.close()
    temporary.replace(output)
    result = {
        "file": output.name,
        "source": str(source.relative_to(ROOT)),
        "output": str(output.relative_to(ROOT)),
        "source_sha256": sha256(source),
        "output_sha256": sha256(output),
        "pages": len(fitz.open(output)),
        "trim_mm": [210, 297],
        "bleed_mm_each_side": 3,
        "status": "print_review_copy_not_final_approval",
    }
    if verify:
        checked = fitz.open(output)
        result["text_identical"] = source_text == [page.get_text() for page in checked]
        result["pixel_identical_at_0_25_scale"] = source_hashes == [pixel_digest(page) for page in checked]
        checked.close()
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-verify", action="store_true")
    args = parser.parse_args()
    sources = sorted(SOURCE.glob("*.pdf"))
    if not sources:
        raise SystemExit(f"No candidate PDFs found in {SOURCE}")
    rows = [prepare(path, OUTPUT / path.name, verify=not args.no_verify) for path in sources]
    failed = [row for row in rows if row.get("text_identical") is False or row.get("pixel_identical_at_0_25_scale") is False]
    manifest = {
        "status": "print_review_copies_not_final_approval",
        "scope": "Metadata/page-box preparation only; visual candidates in books/ are unchanged.",
        "source_directory": "books/",
        "output_directory": "books/print-review/",
        "files": rows,
        "verification_failures": failed,
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"files": len(rows), "verification_failures": len(failed), "manifest": str(MANIFEST)}, ensure_ascii=False))
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
