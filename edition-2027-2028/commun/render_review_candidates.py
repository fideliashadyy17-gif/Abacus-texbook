#!/usr/bin/env python3
"""Build separate, unapproved status-label candidates for visual review.

This is the pre-promotion candidate builder. The four PDFs in
edition-2027-2028/review/ are never overwritten by this script. Candidate PDFs
are written to review/candidates/ and remain PENDING_FRESH_VISUAL_REVIEW until
the user makes a new decision. After the explicit candidate promotion, the
script refuses to run so it cannot overwrite the promoted copies or their
history. This is review preparation only: no final books, covers, audio,
print-ready PDFs, or curriculum certification are generated.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import pymupdf

BASE = Path(__file__).resolve().parent
EDITION = BASE.parent
REVIEW = EDITION / "review"
CANDIDATES = REVIEW / "candidates"
DATE = "2027-01-01"
FILENAMES = [
    "ce2-pilot-student-review.pdf",
    "ce2-pilot-teacher-review.pdf",
    "maquette-review.pdf",
    "glossary-review.pdf",
]
EXPECTED_PAGES = {
    "ce2-pilot-student-review.pdf": 9,
    "ce2-pilot-teacher-review.pdf": 11,
    "maquette-review.pdf": 44,
    "glossary-review.pdf": 20,
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count == 0 and text.count(new) == 1:
        # The candidate labels may already have been promoted into the source.
        return
    if count != 1:
        raise RuntimeError(f"Expected one candidate replacement in {path}, found {count}: {old[:100]}")
    path.write_text(text.replace(old, new), encoding="utf-8")


def apply_candidate_labels(root: Path) -> None:
    pilot = root / "commun/pilot/build_ce2_pilot.py"
    replace_once(
        pilot,
        "REVIEW PILOT — NOT FOR PRINT / RÉVISION — NE PAS IMPRIMER",
        "CANDIDATE REVIEW — NOT FOR PRINT / RÉVISION CANDIDATE — NE PAS IMPRIMER",
    )
    replace_once(
        pilot,
        "Earlier rendered visual approval applies to the pre-redesign PDFs; the institutional redesign awaits visual review; final print review pending. / L’approbation visuelle antérieure concerne les PDF avant refonte ; la nouvelle refonte attend une revue visuelle ; revue d’impression finale en attente.",
        "Candidate: fresh visual review and final print pending; original-PDF approval unchanged. / Candidat : nouvelle revue visuelle et impression finale en attente ; approbation des PDF originaux inchangée.",
    )
    replace_once(
        pilot,
        "Arithmetic and bead-state checks passed. Institutional redesign generated; new rendered visual review and final print review remain pending.",
        "Arithmetic and bead-state checks passed. Candidate labels updated; fresh visual review and final print review remain pending.",
    )
    replace_once(
        pilot,
        "Les vérifications arithmétiques et des états des billes sont réussies. La refonte institutionnelle est générée ; la nouvelle revue visuelle et la revue d’impression finale restent en attente.",
        "Les vérifications arithmétiques et des états des billes sont réussies. Libellés candidats mis à jour ; nouvelle revue visuelle et impression finale en attente.",
    )

    maquette = root / "commun/maquette/build_maquette.py"
    replacements = [
        (
            "STATUS: REVIEW DRAFT — VISUAL APPROVAL PENDING",
            "STATUS CANDIDATE — FRESH VISUAL REVIEW PENDING",
        ),
        (
            "STATUT : BROUILLON À VALIDER — APPROBATION VISUELLE EN ATTENTE",
            "STATUT CANDIDAT — NOUVELLE REVUE VISUELLE EN ATTENTE",
        ),
        (
            "Visual, crop, bleed, contrast-on-render, and black-and-white review remain pending.",
            "Candidate visual review, crop, bleed, contrast-on-render, and black-and-white review remain pending.",
        ),
        (
            "Revue visuelle, recadrage, fonds perdus, contraste du rendu et noir et blanc en attente.",
            "Revue visuelle candidate, recadrage, fonds perdus, contraste du rendu et noir et blanc en attente.",
        ),
        (
            "Rendered-page and grayscale review remain pending.",
            "Candidate rendered-page and grayscale review remain pending.",
        ),
        (
            "Revue du rendu et du noir et blanc en attente.",
            "Revue candidate du rendu et du noir et blanc en attente.",
        ),
        (
            "Programmatic SVG check: {validation['status']} — final visual inspection of bead positions and arrows is pending.",
            "Programmatic SVG check: {validation['status']} — candidate visual inspection and final print review are pending.",
        ),
        (
            "Contrôle SVG programmatique : {validation['status']} — inspection visuelle finale des billes et des flèches en attente.",
            "Contrôle SVG programmatique : {validation['status']} — inspection visuelle candidate et impression finale en attente.",
        ),
        (
            "REVIEW DRAFT — character and scene approval pending",
            "STATUS CANDIDATE — character and scene review pending",
        ),
        (
            "BROUILLON À VALIDER — approbation du personnage et des scènes en attente",
            "STATUT CANDIDAT — revue du personnage et des scènes en attente",
        ),
        (
            "Check faces, hands, small details, and scene legibility visually before lock.",
            "Fresh visual review of faces, hands, details, and scene legibility is required before lock.",
        ),
        (
            "Vérifier visuellement les visages, les mains, les détails et la lisibilité avant verrouillage.",
            "Nouvelle revue visuelle des visages, des mains, des détails et de la lisibilité requise avant verrouillage.",
        ),
        (
            "GATE 3 REVIEW DRAFT — {len(terms)} TERMS LOCKED 2027-01-01",
            "CANDIDATE REVIEW — {len(terms)} TERMS LOCKED; VISUAL REVIEW PENDING",
        ),
    ]
    for old, new in replacements:
        replace_once(maquette, old, new)


def run(command: list[str], cwd: Path, env: dict[str, str]) -> str:
    completed = subprocess.run(command, cwd=cwd, env=env, text=True, capture_output=True)
    if completed.returncode:
        raise RuntimeError(
            f"Command failed: {' '.join(command)}\nSTDOUT:\n{completed.stdout}\nSTDERR:\n{completed.stderr}"
        )
    return completed.stdout


def validate_candidates(root: Path, candidate_hashes: dict[str, str]) -> dict:
    """Run the existing independent checks against candidates in the temp copy.

    Only the temporary copy's hash bindings are changed so the existing
    validator can inspect the new PDFs.  These temporary metadata changes are
    never copied to the workspace and do not constitute approval.
    """
    progression_path = root / "commun/progression.json"
    progression = read_json(progression_path)
    approvals = progression["subsequent_approvals"]
    for key in ["pilot_redesigned_visual_review", "institutional_redesign_visual_review"]:
        record = approvals[key]
        record["approved_artifact_sha256"] = {
            relative: candidate_hashes[Path(relative).name]
            for relative in record["review_artifacts"]
        }
    write_json(progression_path, progression)

    pilot_path = root / "commun/pilot/ce2-pilot.json"
    pilot = read_json(pilot_path)
    pilot["source"]["progression_sha256"] = sha256(progression_path)
    pilot["visual_review"]["approved_artifact_sha256"] = {
        relative: candidate_hashes[Path(relative).name]
        for relative in pilot["visual_review"]["review_artifacts"]
    }
    write_json(pilot_path, pilot)

    env = os.environ.copy()
    typst_bin = Path("/tmp/typst-npm/node_modules/.bin")
    if typst_bin.exists():
        env["PATH"] = str(typst_bin) + os.pathsep + env.get("PATH", "")
    output = run([sys.executable, str(root / "commun/pilot/validate_ce2_pilot.py")], root, env)
    validation = read_json(root / "commun/pilot/ce2-pilot-validation.json")
    if validation.get("status") != "PASS":
        raise RuntimeError(f"Candidate pilot validation did not pass: {output}")

    maquette = read_json(root / "commun/maquette-report.json")
    checks = maquette.get("checks", {})
    for key in ["typst_compile", "pdf_page_bounds", "soroban", "glossary", "number_notation"]:
        if checks.get(key, {}).get("status") != "PASS":
            raise RuntimeError(f"Candidate maquette check failed: {key}")
    if checks.get("contrast", {}).get("all_used_pairs_pass") is not True:
        raise RuntimeError("Candidate maquette contrast check failed")
    return {
        "pilot_validation": validation["status"],
        "pilot_checks": validation["summary"]["checks"],
        "maquette_compile": checks["typst_compile"]["status"],
        "maquette_pdf_bounds": checks["pdf_page_bounds"]["status"],
        "maquette_soroban": checks["soroban"]["status"],
        "maquette_glossary": checks["glossary"]["status"],
        "maquette_number_notation": checks["number_notation"]["status"],
        "maquette_contrast_used_pairs": checks["contrast"]["all_used_pairs_pass"],
    }


def main() -> None:
    progression = read_json(BASE / "progression.json")
    approval = progression["subsequent_approvals"]["institutional_redesign_visual_review"]
    if approval.get("promotion_decision") == "promote":
        raise RuntimeError(
            "The four candidates are already approved and promoted. Do not regenerate or overwrite them; "
            "use a new candidate workflow and obtain fresh visual approval for any changed PDF."
        )
    original_hashes = approval["approved_artifact_sha256"]
    expected_original = {Path(relative).name: digest for relative, digest in original_hashes.items()}
    if set(expected_original) != set(FILENAMES):
        raise RuntimeError("Canonical approval does not name exactly the four review PDFs")
    for name in FILENAMES:
        if sha256(REVIEW / name) != expected_original[name]:
            raise RuntimeError(f"Approved original changed before candidate generation: {name}")

    env = os.environ.copy()
    typst_bin = Path("/tmp/typst-npm/node_modules/.bin")
    if typst_bin.exists():
        env["PATH"] = str(typst_bin) + os.pathsep + env.get("PATH", "")
    if shutil.which("typst", path=env["PATH"]) is None:
        raise RuntimeError("Typst is required; install typst@0.10.0-8 under /tmp/typst-npm or add it to PATH")

    with tempfile.TemporaryDirectory(prefix="abacus-candidates-") as temporary:
        root = Path(temporary) / "edition-2027-2028"
        shutil.copytree(EDITION, root, ignore=shutil.ignore_patterns("__pycache__"))
        apply_candidate_labels(root)
        run([sys.executable, str(root / "commun/build_progression.py")], root, env)
        run([sys.executable, str(root / "commun/pilot/build_ce2_pilot.py")], root, env)
        run([sys.executable, str(root / "commun/maquette/build_maquette.py")], root, env)

        candidate_hashes = {name: sha256(root / "review" / name) for name in FILENAMES}
        validation = validate_candidates(root, candidate_hashes)
        for name in FILENAMES:
            with pymupdf.open(root / "review" / name) as document:
                if document.page_count != EXPECTED_PAGES[name]:
                    raise RuntimeError(f"Candidate page count changed for {name}: {document.page_count}")

        CANDIDATES.mkdir(parents=True, exist_ok=True)
        for name in FILENAMES:
            shutil.copy2(root / "review" / name, CANDIDATES / name)

    # Confirm that candidate generation never touched the approved originals.
    for name in FILENAMES:
        if sha256(REVIEW / name) != expected_original[name]:
            raise RuntimeError(f"Approved original was modified: {name}")

    candidate_records = []
    for name in FILENAMES:
        path = CANDIDATES / name
        with pymupdf.open(path) as document:
            pages = document.page_count
        candidate_records.append({
            "path": f"review/candidates/{name}",
            "pages": pages,
            "sha256": sha256(path),
            "structural_validation": "PASS",
        })

    report = {
        "schema_version": "1.0",
        "date": DATE,
        "status": "PENDING_FRESH_VISUAL_REVIEW",
        "scope": "Separate status-label candidates only. The four current approved PDFs and their SHA-256 bindings are unchanged. These candidates are not approved and must not replace the current approved PDFs until the user explicitly reviews and approves them.",
        "original_visual_approval": {
            "decision": approval.get("decision"),
            "selection": approval.get("selection"),
            "promotion_decision": approval.get("promotion_decision"),
            "approved_artifact_sha256": original_hashes,
            "previous_visual_review": approval.get("previous_visual_review"),
        },
        "candidates": candidate_records,
        "validation": validation,
        "remaining_gates": {
            "fresh_visual_review_of_candidates": "PENDING",
            "final_print_grayscale_crop_bleed_and_logo_certification": "PENDING",
            "final_books_covers_audio_other_sessions": "NOT_AUTHORIZED",
            "official_curriculum_certification": "PENDING",
        },
    }
    write_json(CANDIDATES / "candidate-review.json", report)
    lines = [
        "# Status-label candidates — fresh visual review required",
        "",
        "**Status:** `PENDING_FRESH_VISUAL_REVIEW`",
        "",
        "The four source PDFs are preserved unchanged by this pre-promotion candidate build. These candidates only update internal status labels; they are not approved and do not authorize final print, books, covers, audio, other sessions, or curriculum certification.",
        "",
        "| Candidate | Pages | SHA-256 | Structural validation |",
        "|---|---:|---|---|",
    ]
    for record in candidate_records:
        lines.append(f"| `{record['path']}` | {record['pages']} | `{record['sha256']}` | {record['structural_validation']} |")
    lines += [
        "",
        "Validation in the temporary candidate build: "
        + ", ".join(f"{key}={value}" for key, value in validation.items()) + ".",
        "",
        "Next step: the user must explicitly approve or request changes to these candidate versions. Final print, grayscale, crop/bleed, final placed-logo certification, final books/covers, audio, other sessions, and official curriculum certification remain separate pending or unauthorized gates.",
        "",
    ]
    (CANDIDATES / "candidate-review.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"status": report["status"], "candidates": candidate_records, "validation": validation}, ensure_ascii=False))


if __name__ == "__main__":
    main()
