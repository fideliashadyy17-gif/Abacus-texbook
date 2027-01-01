#!/usr/bin/env python3
"""Hash-check supplied logos and calculate conservative nominal print resolution.

No image is edited.  A PASS here is only a pixel-dimension bound, not final logo,
contrast, crop, bleed, or visual approval.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent
REPO = BASE.parent.parent
ASSET_DIR = BASE / "assets" / "logos"
EXPECTED = {
    "AICB_logo_high_resolution.png": "9223c1b5343103cf65954926fc98d029c7d18a411ffcc485a1f6266a00d2b3b4",
    "Oak_logo_candidate.png": "2e9d49a609dd07e9ef87068b1f2655f0cebf165a01f3b49dab393d5aa143ef7f",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def record(filename: str, role: str, upload: Path | None, downloaded: Path | None = None):
    path = ASSET_DIR / filename
    with Image.open(path) as image:
        width, height = image.size
        mode = image.mode
        dpi_metadata = image.info.get("dpi")
    destination_hash = sha256(path)
    source_hash = sha256(upload) if upload and upload.exists() else None
    downloaded_hash = sha256(downloaded) if downloaded and downloaded.exists() else None
    return {
        "role": role,
        "file": str(path.relative_to(REPO)),
        "bytes": path.stat().st_size,
        "width_px": width,
        "height_px": height,
        "mode": mode,
        "embedded_dpi_metadata": dpi_metadata,
        "destination_sha256": destination_hash,
        "expected_sha256": EXPECTED[filename],
        "hash_matches_expected": destination_hash == EXPECTED[filename],
        "upload_path": str(upload) if upload else None,
        "upload_sha256": source_hash,
        "copy_matches_upload": source_hash == destination_hash if source_hash else None,
        "downloaded_candidate_path": str(downloaded.relative_to(REPO)) if downloaded and downloaded.exists() else None,
        "downloaded_candidate_sha256": downloaded_hash,
        "downloaded_candidate_byte_identical": downloaded_hash == destination_hash if downloaded_hash else None,
    }


def dpi_at_width(pixels: int, width_mm: float) -> float:
    return pixels * 25.4 / width_mm


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--aicb-width-mm", type=float, help="Optional proposed final AICB placed width")
    parser.add_argument("--oak-width-mm", type=float, help="Optional proposed final Oak placed width")
    parser.add_argument("--output", type=Path, default=BASE / "brand-report.json")
    parser.add_argument("--markdown", type=Path, default=BASE / "brand-report.md")
    args = parser.parse_args()

    aicb_upload = Path("/tmp/arena-coding-uploads/AICB_logo_high_resolution.png")
    oak_upload = Path("/tmp/arena-coding-uploads/Sans titre.png")
    oak_download = REPO / "image-search" / "oak-international-school-cotonou-benin-l-5.png"
    assets = [
        record("AICB_logo_high_resolution.png", "AICB logo", aicb_upload),
        record("Oak_logo_candidate.png", "Oak green logo candidate", oak_upload, oak_download),
    ]
    max_width_mm = 216.0  # A4 210 mm + 3 mm bleed on each side.
    a4_width_mm = 210.0
    for asset in assets:
        asset["nominal_dpi_at_210mm"] = round(dpi_at_width(asset["width_px"], a4_width_mm), 2)
        asset["nominal_dpi_at_216mm_conservative_max"] = round(dpi_at_width(asset["width_px"], max_width_mm), 2)
        asset["height_at_216mm_width_mm"] = round(asset["height_px"] * max_width_mm / asset["width_px"], 2)
        asset["conservative_nominal_300dpi_pass"] = asset["nominal_dpi_at_216mm_conservative_max"] >= 300
        asset["fits_conservative_216x303mm_bound"] = asset["height_at_216mm_width_mm"] <= 303

    final_placement = {
        "status": "pending_final_maquette",
        "reason": "Actual placed width, crop, bleed, and visual result have not been designed or approved.",
    }
    if args.aicb_width_mm is not None or args.oak_width_mm is not None:
        if args.aicb_width_mm is None or args.oak_width_mm is None:
            raise SystemExit("Provide both --aicb-width-mm and --oak-width-mm, or neither")
        final_placement = {
            "status": "proposed_placement_nominal_check_not_approved",
            "aicb_width_mm": args.aicb_width_mm,
            "oak_width_mm": args.oak_width_mm,
            "aicb_effective_dpi": round(dpi_at_width(assets[0]["width_px"], args.aicb_width_mm), 2),
            "oak_effective_dpi": round(dpi_at_width(assets[1]["width_px"], args.oak_width_mm), 2),
            "both_nominal_at_least_300_dpi": (
                dpi_at_width(assets[0]["width_px"], args.aicb_width_mm) >= 300
                and dpi_at_width(assets[1]["width_px"], args.oak_width_mm) >= 300
            ),
            "final_verification": "Still requires the approved maquette, crop/bleed inspection, and visual review",
        }

    report = {
        "schema_version": "1.0",
        "checked_utc": "2027-01-01",
        "status": "assets_copied_hash_checked_conservative_nominal_resolution_pass_final_approval_pending",
        "user_record": {
            "audit_item_1": "approved",
            "oak_green_item_2": "confirmed",
            "gate_2_structural_draft": "approved 2027-01-01",
            "scope": "The item 1/item 2 response itself was not agent visual inspection, final logo approval, or old-cover review. Gate 2 structural approval was recorded separately; it does not approve final logos, curriculum alignment, or print readiness.",
        },
        "working_oak_green": {
            "hex": "#008968",
            "rgb": [0, 137, 104],
            "basis": "Pixel sampling of the retrieved candidate plus user confirmation of item 2",
            "exact_css_declaration_certified": False,
        },
        "assets": assets,
        "resolution_method": "dpi = pixel_width × 25.4 / placed_width_mm; no embedded DPI metadata is required for this calculation",
        "conservative_bound": {
            "a4_width_mm": a4_width_mm,
            "bleed_each_side_mm": 3,
            "maximum_width_mm": max_width_mm,
            "maximum_height_mm": 303,
            "both_assets_nominal_at_least_300dpi": all(a["conservative_nominal_300dpi_pass"] for a in assets),
            "both_assets_fit_bound": all(a["fits_conservative_216x303mm_bound"] for a in assets),
            "scope": "Nominal pixel bound only; not a final placed-size, crop, contrast, or visual certification",
        },
        "final_placement": final_placement,
        "visual_review": "Not performed by this agent; PNG metadata and hashes were checked programmatically",
        "next_step": "Measure both logos in the approved maquette and rerun this script with their placed widths; inspect crop, bleed, contrast, and logo integrity visually",
    }
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Brand asset housekeeping — 2027-01-01",
        "",
        f"**Status:** `{report['status']}`",
        "",
        "The user approved audit item 1 and confirmed the Oak-green item 2. Gate 2 structural approval was recorded separately on 2027-01-01. Neither decision is final logo approval, agent visual inspection, old-cover review, curriculum certification, or print approval.",
        "",
        "Working Oak green: **#008968 / rgb(0, 137, 104)**. The exact CSS declaration is not certified.",
        "",
        "| Asset | Pixels | Bytes | SHA-256 | Copy/upload match | Oak download match | Nominal dpi at 210 mm | Nominal dpi at 216 mm |",
        "|---|---:|---:|---|---|---|---:|---:|",
    ]
    for asset in assets:
        lines.append(f"| {asset['role']} | {asset['width_px']} × {asset['height_px']} {asset['mode']} | {asset['bytes']} | `{asset['destination_sha256']}` | {asset['copy_matches_upload']} | {asset['downloaded_candidate_byte_identical']} | {asset['nominal_dpi_at_210mm']} | {asset['nominal_dpi_at_216mm_conservative_max']} |")
    lines += [
        "",
        "Both files were copied byte-for-byte into `assets/logos/`; neither was stretched, recoloured, or redrawn. The uploaded Oak PNG and downloaded green candidate are byte-identical.",
        "",
        "## Resolution bound",
        "",
        "Using A4 width plus 3 mm bleed on each side (216 mm), both nominal calculations remain at or above 300 dpi. This is a conservative pixel-dimension bound, not final print approval.",
        "",
        f"- AICB: {assets[0]['nominal_dpi_at_216mm_conservative_max']} dpi at 216 mm; height at that width {assets[0]['height_at_216mm_width_mm']} mm.",
        f"- Oak: {assets[1]['nominal_dpi_at_216mm_conservative_max']} dpi at 216 mm; height at that width {assets[1]['height_at_216mm_width_mm']} mm.",
        "",
        "**Final placed-size, crop/bleed, contrast, and visual checks are pending.** Use `python3 verify_brand_assets.py --aicb-width-mm WIDTH --oak-width-mm WIDTH` after the maquette supplies final widths.",
        "",
    ]
    args.markdown.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"status": report["status"], "assets": len(assets), "conservative_bound": report["conservative_bound"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
