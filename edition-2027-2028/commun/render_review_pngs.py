#!/usr/bin/env python3
"""Render the current review PDFs as page-by-page PNG images.

Only the four current review artifacts are processed. Old-edition PDFs are never
read or modified. PyMuPDF is required; Typst is not needed by this script.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pymupdf

COMMUN = Path(__file__).resolve().parent
REVIEW = COMMUN.parent / "review"
PDF_NAMES = [
    "ce2-pilot-student-review.pdf",
    "ce2-pilot-teacher-review.pdf",
    "maquette-review.pdf",
    "glossary-review.pdf",
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scale", type=float, default=2.0, help="Pixel scale; 2.0 is approximately 144 dpi")
    args = parser.parse_args()
    if args.scale <= 0:
        raise SystemExit("--scale must be positive")
    output_root = REVIEW / "png"
    for filename in PDF_NAMES:
        source = REVIEW / filename
        if not source.exists():
            raise SystemExit(f"Missing review PDF: {source}")
        output_dir = output_root / source.stem
        output_dir.mkdir(parents=True, exist_ok=True)
        # Remove only stale generated page images in this dedicated folder.
        for old_page in output_dir.glob("page-*.png"):
            old_page.unlink()
        with pymupdf.open(source) as document:
            for index, page in enumerate(document, start=1):
                pixmap = page.get_pixmap(matrix=pymupdf.Matrix(args.scale, args.scale), alpha=False)
                pixmap.save(output_dir / f"page-{index:02d}.png")
            print(f"{filename}: {len(document)} pages -> {output_dir}")


if __name__ == "__main__":
    main()
