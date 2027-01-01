#!/usr/bin/env python3
"""Reproducible MERIDIAN content -> SVG -> Typst -> PDF build.

Example:
  python3 edition-2027-2028/commun/build_books.py G4
  python3 edition-2027-2028/commun/build_books.py KG G1 G2 G3 G4 G5 G6 G7 G8 G9

The build writes new-edition sources and books only.  It never writes OAK File/
or edition-2027-2028/review/.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Any

BASE = Path(__file__).resolve().parent
EDITION = BASE.parent
ROOT = EDITION.parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))
from ce2_level import content as content_builder  # noqa: E402
import book_layout as layout  # noqa: E402

TYPST = Path("/tmp/abacus-tools/node_modules/.bin/typst")
DATE = "2027-01-01"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def body_size(level: dict[str, Any]) -> float:
    if level["code"] in {"KG", "G1", "G2", "G3", "G4", "G5", "G6"}:
        return 14.0
    return 13.0


def svg_soroban(state: dict[str, Any], accent: str, path: Path) -> None:
    """Draw an exact 1:4 soroban with no rasterization or external assets."""
    digits = list(state["digits"])
    decimal_index = int(state.get("decimal_index", len(digits)))
    rods = len(digits)
    width = max(300, rods * 82 + 70)
    height = 300
    bar_y = 110
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" data-ratio="1:4" data-rods="{rods}" data-decimal-index="{decimal_index}">',
        f'<rect width="{width}" height="{height}" rx="18" fill="#FFFDF8"/>',
        f'<rect x="20" y="{bar_y - 4}" width="{width - 40}" height="8" rx="4" fill="#10231F"/>',
    ]
    for index, digit in enumerate(digits):
        x = 55 + index * 82
        upper, lower = (1 if digit >= 5 else 0), digit % 5
        parts.append(f'<g data-rod="{index + 1}" data-digit="{digit}" data-upper-beads="1" data-lower-beads="4">')
        parts.append(f'<line x1="{x}" y1="25" x2="{x}" y2="275" stroke="#52645F" stroke-width="4"/>')
        upper_y = 82 if upper else 40
        parts.append(f'<circle class="upper-bead" data-active="{upper}" cx="{x}" cy="{upper_y}" r="13" fill="{accent}" stroke="#10231F" stroke-width="2"/>')
        for bead in range(lower):
            y = 140 + bead * 22
            parts.append(f'<circle class="lower-bead active" data-active="1" cx="{x}" cy="{y}" r="11" fill="{accent}" stroke="#10231F" stroke-width="2"/>')
        inactive_start = 170 + lower * 22
        for bead in range(4 - lower):
            y = inactive_start + bead * 22
            parts.append(f'<circle class="lower-bead" data-active="0" cx="{x}" cy="{y}" r="11" fill="#FFFDF8" stroke="#10231F" stroke-width="2"/>')
        parts.append('</g>')
    if 1 <= decimal_index < rods:
        marker_x = 55 + (decimal_index - 1) * 82 + 41
        parts.append(f'<path d="M {marker_x} 98 L {marker_x + 9} 110 L {marker_x} 122 L {marker_x - 9} 110 Z" fill="#A66A00" data-decimal-marker="true"/>')
    parts.append('</svg>')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def iter_items(content: dict[str, Any]):
    for record in content["sessions"]:
        yield from record["items"]
        yield from record["home_practice"]
        for assessment in record["assessments"]:
            yield from assessment["items"]
    yield from content["consolidation"]
    yield from content["entry_test"]["items"]


def generate_assets(content: dict[str, Any], level_dir: Path) -> None:
    accent = content["accent"].lstrip("#")
    states_dir = level_dir / "assets" / "states"
    states_dir.mkdir(parents=True, exist_ok=True)
    for record in content["sessions"]:
        state = layout.focus_state(record)
        svg_soroban(state, accent, states_dir / f"{record['session']['id']}-focus.svg")
    for item in iter_items(content):
        if item.get("operation") == "read":
            state = item.get("state") or item["verification"]["state_trace"][-1]
            svg_soroban(state, accent, states_dir / f"{item['id']}.svg")
    cover_state = {"digits": [0, 5, 2, 7], "decimal_index": 4}
    svg_soroban(cover_state, accent, level_dir / "assets" / "cover-soroban.svg")


def source_commit() -> str:
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        return "unknown"


def typst_compile(source: Path, output: Path, books_dir: Path) -> None:
    if not TYPST.exists():
        raise FileNotFoundError(f"Typst CLI not found at {TYPST}; install typst@0.10.0-8 in /tmp/abacus-tools")
    output.parent.mkdir(parents=True, exist_ok=True)
    command = [str(TYPST), "compile", "--root", str(EDITION), str(source), str(output)]
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(f"Typst failed for {source}:\n{result.stdout}\n{result.stderr}")
    if not output.exists() or output.stat().st_size == 0:
        raise RuntimeError(f"Typst did not create {output}")


def generate_level(code: str, compile_pdf: bool = True, books_dir: Path | None = None) -> dict[str, Any]:
    code = code.upper()
    content = content_builder.build_level(code)
    charte = content_builder.read_json(BASE / "charte.json")
    content["accent"] = charte["accents"][code]
    commit = source_commit()
    content["source_commit"] = commit
    level_dir = EDITION / code
    source_dir = level_dir / "sources"
    source_dir.mkdir(parents=True, exist_ok=True)
    content_path = source_dir / "content.json"
    content_builder.write_json(content_path, content)
    generate_assets(content, level_dir)
    size = body_size(content["level"])
    build_info = {
        "level": code,
        "date": DATE,
        "source_commit": commit,
        "content_sha256": sha256(content_path),
        "body_font_pt": size,
        "page_budget": content["manifest"]["final_page_budget"],
        "status": "sources_generated_pdf_visual_and_print_review_pending",
        "official_curriculum_certification": False,
    }
    (source_dir / "build-info.json").write_text(json.dumps(build_info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    artifacts: dict[str, str] = {"content": str(content_path.relative_to(ROOT))}
    if books_dir is None:
        books_dir = ROOT / "books"
    for book_type, directory, filename in [
        ("student", "eleve", f"{code}_student.typ"),
        ("teacher", "manuel", f"{code}_teacher.typ"),
    ]:
        directory_path = level_dir / directory
        directory_path.mkdir(parents=True, exist_ok=True)
        source = directory_path / filename
        source.write_text(layout.typst_document(content, size, teacher=book_type == "teacher", source_commit=commit), encoding="utf-8")
        artifacts[f"{book_type}_source"] = str(source.relative_to(ROOT))
        if compile_pdf:
            output_name = f"MERIDIAN_2027-2028_{code}_{'Livre_Eleve' if book_type == 'student' else 'Manuel_Enseignant'}.pdf"
            output = books_dir / output_name
            typst_compile(source, output, books_dir)
            artifacts[f"{book_type}_pdf"] = str(output.relative_to(ROOT))
            artifacts[f"{book_type}_pdf_sha256"] = sha256(output)
    cover_dir = level_dir / "couverture"
    cover_dir.mkdir(parents=True, exist_ok=True)
    for book_type in ["student", "teacher"]:
        source = cover_dir / f"{code}_{book_type}_cover.typ"
        document, spine_mm = layout.cover_typst(content, size, book_type, commit)
        source.write_text(document, encoding="utf-8")
        artifacts[f"{book_type}_cover_source"] = str(source.relative_to(ROOT))
        artifacts[f"{book_type}_spine_mm"] = spine_mm
        if compile_pdf:
            output_name = f"MERIDIAN_2027-2028_{code}_Couverture_{'Livre_Eleve' if book_type == 'student' else 'Manuel_Enseignant'}.pdf"
            output = books_dir / output_name
            typst_compile(source, output, books_dir)
            artifacts[f"{book_type}_cover_pdf"] = str(output.relative_to(ROOT))
            artifacts[f"{book_type}_cover_pdf_sha256"] = sha256(output)
    (source_dir / "artifacts.json").write_text(json.dumps(artifacts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"level": code, "content": str(content_path), "pages": content["manifest"]["final_page_budget"]["total_pages"], "body_font_pt": size, "artifacts": artifacts}, ensure_ascii=False))
    return {"content": content, "artifacts": artifacts, "build_info": build_info}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("levels", nargs="*", default=["G4"])
    parser.add_argument("--skip-compile", action="store_true")
    parser.add_argument("--books-dir", type=Path, default=ROOT / "books")
    args = parser.parse_args()
    for code in args.levels:
        generate_level(code, compile_pdf=not args.skip_compile, books_dir=args.books_dir)


if __name__ == "__main__":
    main()
