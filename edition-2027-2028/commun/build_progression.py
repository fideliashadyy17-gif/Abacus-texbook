#!/usr/bin/env python3
"""Generate the Gate 2 progression JSON and its readable Markdown view.

This script plans structure only. It does not generate exercises, dictation audio,
answer keys, teacher scripts, covers, or PDFs; those remain later pipeline stages.
"""
from __future__ import annotations

from copy import deepcopy
import json
import re
from pathlib import Path

from progression_data import (
    CONSULTED_UTC,
    INTRODUCTIONS,
    LEVEL_SPECS,
    SOURCES,
    TECHNIQUES,
    TECHNIQUE_BY_ID,
)

BASE = Path(__file__).resolve().parent
MODULE_COUNTS = [6, 6, 6, 6, 6, 5]
FRONT_MATTER_PAGES = 4
BRIDGE_PAGES = 4
GLOSSARY_PAGES = 4
SESSION_PAGES_PER_BOOK = 35 * 2

# This is a design-route approval, not curriculum certification or content approval.
# Keep it separate from the Gate 2 structural and Gate 3 maquette/glossary approvals.
MAPPING_ROUTE_APPROVAL = {
    "status": "approved_school_designed_route_2027-01-01",
    "user_approved": True,
    "approved_at": "2027-01-01",
    "decision": "disclosed_school_designed_route",
    "scope": (
        "The proposed notions and order are approved as an original Oak/AICB "
        "school-specific sequence using broad public-source notions only; no source "
        "text or exercise is copied. CM2 remains the primary Beninese anchor and MYP "
        "strands are optional challenge/enrichment only. This is not an official "
        "curriculum alignment, certification, or accreditation claim. CE2 pilot/Gate 4 "
        "is a separate approval and this route alone does not authorize content."
    ),
    "official_curriculum_certification": False,
    "content_generation_approved": False,
}

# The user's confirm_approve decision is deliberately narrow. It authorizes the
# L05-S02 review package and simulator verification, not the other 34 CE2 sessions,
# final books/covers, audio, official equivalence, or print-ready PDFs. The later
# rendered-visual decision is recorded separately below.
GATE_4_PILOT_APPROVAL = {
    "status": "approved_l05_s02_review_content_2027-01-01",
    "user_approved": True,
    "approved_at": "2027-01-01",
    "decision": "confirm_approve",
    "session_id": "L05-S02",
    "scope": (
        "Generate and verify original bilingual EN/FR review content for CE2 L05-S02 "
        "only: six core exercises, six dictation scripts, six separated home-practice "
        "items, intermediate soroban states, explicit answer keys/rubrics, and teacher "
        "scripts. Final covers, final books, print-ready PDFs, other sessions, official "
        "curriculum certification, and final print approval are not authorized by this "
        "content decision; the later rendered-visual decision is recorded separately."
    ),
    "content_generation_approved": True,
    "official_curriculum_certification": False,
    "final_covers_books_and_print_ready_pdfs_approved": False,
    "visual_print_approval": False,
    "review_artifact": "commun/pilot/ce2-pilot.json",
}

# A later, explicitly scoped user decision: the two L05-S02 review PDFs were
# rendered and visually reviewed.  This is not final print or book approval.
PILOT_VISUAL_REVIEW_APPROVAL = {
    "status": "approved_rendered_visual_review_2027-01-01",
    "user_approved": True,
    "approved_at": "2027-01-01",
    "decision": "approve_visual_review",
    "session_id": "L05-S02",
    "scope": "Historical rendered visual review of the pre-redesign L05-S02 student and teacher review PDFs only. Final print approval, the maquette's own final print/PDF review, final covers/books, audio, other sessions, and official curriculum certification remain pending or unauthorized; the later institutional redesign visual decision is recorded separately.",
    "final_print_approval": False,
    "final_covers_books_audio_and_other_sessions_approved": False,
    "review_artifacts": ["review/ce2-pilot-student-review.pdf", "review/ce2-pilot-teacher-review.pdf"],
    "applies_to": "pre_redesign_review_PDFs",
}

# Visual approvals are bound to exact PDF bytes. The original four-PDF decision
# is preserved below; the current approval covers the promoted status-label
# candidates. A regenerated or edited PDF must be reviewed again.
PREVIOUS_APPROVED_REVIEW_ARTIFACT_SHA256 = {
    "review/ce2-pilot-student-review.pdf": "30a3ae571ff826be754097f7d29e6ec3be69874a2f7090d23a01acbbb6f84308",
    "review/ce2-pilot-teacher-review.pdf": "3f636250e68ee02b5f7fad11dd1571c97b813e2a1b7552175cdb98e87aa15442",
    "review/maquette-review.pdf": "3bf100837610e223697d05de83e76e04e25a8f334aefd8cc6fedbced6bf58ce9",
    "review/glossary-review.pdf": "0b7cb07fa26f5a9650433e768dfbd550bb87cbcceacf2ac2dab506a0caa26811",
}
APPROVED_REVIEW_ARTIFACT_SHA256 = {
    "review/ce2-pilot-student-review.pdf": "b08776b648951d58a1558cc54df6c973a807aba5236b7848841fe01c1e4ba8a9",
    "review/ce2-pilot-teacher-review.pdf": "4f59362d9e6a2a8c7928674dac3175c1e2b22d974e97e38d3fc094d29b33b6d0",
    "review/maquette-review.pdf": "7ac8b9d2041f0042abf19290c5f6ef1e498a24b54e5f645d01431dc1a6019a64",
    "review/glossary-review.pdf": "0c2b26d0ad2a84872a412312a74035adef3323f5d85403c01bf45cbdc82b19f9",
}

PILOT_REDESIGN_REVIEW_APPROVED = {
    "status": "approved_promoted_candidate_visual_review_2027-01-01",
    "user_approved": True,
    "approved_at": "2027-01-01",
    "decision": "approve_visual_review",
    "selection": "approve_visual_candidates",
    "promotion_decision": "promote",
    "session_id": "L05-S02",
    "scope": "Visual review approved for the two promoted status-label candidate L05-S02 pilot PDFs. The earlier approve_all_four decision for the original four PDFs is preserved in previous_visual_review. Final print, final books/covers, audio, other sessions, and official curriculum certification remain pending or unauthorized.",
    "final_print_approval": False,
    "final_covers_books_audio_and_other_sessions_approved": False,
    "review_artifacts": ["review/ce2-pilot-student-review.pdf", "review/ce2-pilot-teacher-review.pdf"],
    "approved_artifact_sha256": {key: APPROVED_REVIEW_ARTIFACT_SHA256[key] for key in ["review/ce2-pilot-student-review.pdf", "review/ce2-pilot-teacher-review.pdf"]},
    "previous_visual_review": {
        "status": "superseded_original_institutional_redesign_visual_review_2027-01-01",
        "user_approved": True,
        "approved_at": "2027-01-01",
        "decision": "approve_visual_review",
        "selection": "approve_all_four",
        "session_id": "L05-S02",
        "review_artifacts": ["review/ce2-pilot-student-review.pdf", "review/ce2-pilot-teacher-review.pdf"],
        "approved_artifact_sha256": {key: PREVIOUS_APPROVED_REVIEW_ARTIFACT_SHA256[key] for key in ["review/ce2-pilot-student-review.pdf", "review/ce2-pilot-teacher-review.pdf"]},
        "applies_to": "superseded_original_institutional_redesign_pilot_review_PDFs",
        "superseded_by": "pilot_redesigned_visual_review",
    },
    "applies_to": "institutional_redesign_pilot_review_PDFs",
    "approval_binding": "Visual approval applies only to the listed current PDF SHA-256 values. The promoted PDFs retain candidate/pending internal labels because the exact candidate bytes were approved; canonical metadata records the external decision. Any replacement requires revalidation and fresh visual approval.",
    "historical_decision": "approve_visual_review",
}

INSTITUTIONAL_REVIEW_APPROVAL = {
    "status": "approved_promoted_candidate_visual_review_2027-01-01",
    "user_approved": True,
    "approved_at": "2027-01-01",
    "decision": "approve_visual_review",
    "selection": "approve_visual_candidates",
    "promotion_decision": "promote",
    "scope": "Rendered visual review approved for the four promoted status-label candidate review PDFs: pilot student, pilot teacher, maquette, and glossary. The earlier approve_all_four decision for the original four PDFs is preserved in previous_visual_review. The 318-term glossary lock and simulator-verified answers are unchanged. This is not final print approval, final books/covers, audio, other sessions, official curriculum certification, or authorization for print-ready PDFs. Grayscale, crop/bleed, and final print/PDF review remain separate pending gates.",
    "final_print_approval": False,
    "final_covers_books_audio_and_other_sessions_approved": False,
    "review_artifacts": [
        "review/ce2-pilot-student-review.pdf",
        "review/ce2-pilot-teacher-review.pdf",
        "review/maquette-review.pdf",
        "review/glossary-review.pdf",
    ],
    "approved_artifact_sha256": dict(APPROVED_REVIEW_ARTIFACT_SHA256),
    "previous_visual_review": {
        "status": "superseded_original_institutional_redesign_visual_review_2027-01-01",
        "user_approved": True,
        "approved_at": "2027-01-01",
        "decision": "approve_visual_review",
        "selection": "approve_all_four",
        "review_artifacts": [
            "review/ce2-pilot-student-review.pdf",
            "review/ce2-pilot-teacher-review.pdf",
            "review/maquette-review.pdf",
            "review/glossary-review.pdf",
        ],
        "approved_artifact_sha256": dict(PREVIOUS_APPROVED_REVIEW_ARTIFACT_SHA256),
        "applies_to": "superseded_original_institutional_redesign_review_PDFs",
        "superseded_by": "institutional_redesign_visual_review",
    },
    "applies_to": "institutional_redesign_review_PDFs",
    "approval_binding": "Visual approval applies only to the listed current PDF SHA-256 values. The promoted PDFs retain candidate/pending internal labels because the exact candidate bytes were approved; canonical metadata records the user's external decision. Any replacement requires revalidation and fresh visual approval.",
    "historical_decision": "approve_visual_review",
}


def pair(en: str, fr: str) -> dict[str, str]:
    return {"en": en, "fr": fr}


def topic_pair(topic: dict) -> dict[str, str]:
    return pair(topic["en"], topic["fr"])


def coerce_pairs(items) -> list[dict[str, str]]:
    result = []
    for item in items or []:
        if isinstance(item, dict):
            result.append(pair(item["en"], item["fr"]))
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            result.append(pair(item[0], item[1]))
        else:
            # The data file currently uses pairs for continuity reviews.  Keep a
            # explicit fallback for a future hand-authored English-only note rather
            # than silently dropping it.
            result.append(pair(str(item), f"Révision : {item}"))
    return result


def unique(items):
    return list(dict.fromkeys(items))


def module_number_max(level: int, ceiling: int, module: int):
    if level == 1:
        return [9, 20, 50, 99, 99, 99][module - 1]
    if level == 2:
        return [99, 99, 999, 999, 999, 999][module - 1]
    if level == 3:
        return [999, 999, 9999, 9999, 9999, 9999][module - 1]
    if level == 4:
        return [99.99, 999.99, 9999, 99999, 99999, 99999][module - 1]
    values = [10 ** (level - 1), 10 ** level, 10 ** (level + 1),
              10 ** (level + 2), 10 ** (level + 3), ceiling]
    return [min(ceiling, value) for value in values][module - 1]


def digit_count(value) -> int:
    text = str(value).replace(",", "").replace(".", "")
    return max(1, len(text.lstrip("0")))


def technique_label(technique_id: str, language: str) -> str:
    technique = TECHNIQUE_BY_ID[technique_id]
    return technique[f"label_{language}"]


def technique_pairs(technique_ids) -> list[dict[str, str]]:
    return [pair(technique_label(t, "en"), technique_label(t, "fr")) for t in technique_ids]


def focus_for_module(module_spec: dict, introduced: set[str], module_index: int, local: int) -> str:
    available = [t for t in module_spec["abacus_focus"] if t in introduced]
    if not available:
        raise ValueError(f"No introduced abacus focus available for module {module_index + 1}")
    return available[(module_index + local) % len(available)]


def choose_focus(topic: dict, level: int, session_number: int, introduced: set[str], module_spec: dict) -> str:
    """Choose a relevant already-taught technique for a non-new session.

    New techniques are handled separately by INTRODUCTIONS.  These rules only choose
    among techniques that have actually been introduced; they are not a claim about
    an official curriculum sequence.
    """
    text = topic["en"].lower()

    def pick(candidates):
        return next((candidate for candidate in candidates if candidate in introduced), None)

    # Mental strategy lessons need the advanced mental technique once it exists.
    if "mental multiplication" in text or "mental division" in text or "mental strategies" in text:
        result = pick(["advanced_mental_operations", "mental_visualisation", "basic_multiplication", "basic_division"])
        if result:
            return result

    if any(word in text for word in ["complement", "number bonds", "small friends", "big friends"]):
        if "20" in text:
            result = pick(["two_rod_subtraction", "complement_5", "direct_subtraction"])
        elif "10" in text or "big friends" in text or level >= 2:
            result = pick(["complement_10", "complement_5", "two_rod_subtraction", "direct_subtraction"])
        else:
            result = pick(["complement_5", "direct_subtraction", "direct_addition"])
        if result:
            return result

    if any(word in text for word in ["multiplication", "multiply", "times", "tables", "arrays", "equal groups", "repeated addition"]):
        if "decimal" in text:
            result = pick(["decimal_multiplication", "multi_digit_multiplication", "basic_multiplication"])
        elif level >= 6:
            result = pick(["advanced_mental_operations", "multi_digit_multiplication", "basic_multiplication"])
        elif level >= 3:
            result = pick(["multi_digit_multiplication", "basic_multiplication"])
        else:
            result = pick(["basic_multiplication", "multi_digit_addition", "direct_addition"])
        if result:
            return result

    if any(word in text for word in ["division", "divide", "sharing", "share equally", "quotient", "remainder"]):
        if "decimal" in text:
            result = pick(["decimal_division", "multi_digit_division", "basic_division"])
        elif level >= 6:
            result = pick(["advanced_mental_operations", "multi_digit_division", "basic_division"])
        elif level >= 3:
            result = pick(["multi_digit_division", "basic_division"])
        else:
            result = pick(["basic_division", "basic_multiplication", "multi_digit_subtraction"])
        if result:
            return result

    if "addition" in text or "add " in text or "sum" in text:
        if "decimal" in text:
            result = pick(["decimal_addition", "multi_digit_addition", "direct_addition"])
        elif level >= 6:
            result = pick(["advanced_mental_operations", "multi_digit_addition", "direct_addition"])
        elif level >= 2:
            result = pick(["multi_digit_addition", "two_rod_addition", "direct_addition"])
        elif session_number >= 21:
            result = pick(["two_rod_addition", "direct_addition"])
        else:
            result = pick(["direct_addition", "read_soroban"])
        if result:
            return result

    if any(word in text for word in ["subtraction", "subtract", "difference", "remaining"]):
        if "decimal" in text:
            result = pick(["decimal_subtraction", "multi_digit_subtraction", "direct_subtraction"])
        elif level >= 6:
            result = pick(["advanced_mental_operations", "multi_digit_subtraction", "direct_subtraction"])
        elif level >= 2:
            result = pick(["multi_digit_subtraction", "two_rod_subtraction", "direct_subtraction"])
        elif session_number >= 26:
            result = pick(["two_rod_subtraction", "direct_subtraction"])
        else:
            result = pick(["direct_subtraction", "read_soroban"])
        if result:
            return result

    if "decimal" in text or "tenths" in text or "hundredths" in text:
        result = pick(["decimal_notation", "decimal_addition", "decimal_subtraction", "multi_digit_addition", "read_soroban"])
        if result:
            return result

    if "operation" in text:
        if level >= 6:
            result = pick(["advanced_mental_operations", "decimal_multiplication", "decimal_division"])
        elif level == 5:
            result = pick(["decimal_multiplication", "decimal_division", "multi_digit_multiplication", "multi_digit_division"])
        elif level >= 3:
            result = pick(["multi_digit_multiplication", "multi_digit_division", "multi_digit_addition", "multi_digit_subtraction"])
        elif level == 2:
            result = pick(["multi_digit_addition", "multi_digit_subtraction", "basic_multiplication", "basic_division"])
        else:
            result = pick(["two_rod_addition", "two_rod_subtraction", "direct_addition", "direct_subtraction", "read_soroban"])
        if result:
            return result

    if re.search(r"\b(fractions?|ratios?|proportion|proportional|equivalent)\b", text):
        if level >= 5:
            result = pick(["decimal_multiplication", "decimal_division", "multi_digit_multiplication", "multi_digit_division"])
        elif level >= 3:
            result = pick(["multi_digit_division", "multi_digit_multiplication", "basic_division", "basic_multiplication"])
        else:
            result = pick(["basic_division", "basic_multiplication", "direct_subtraction", "direct_addition"])
        if result:
            return result

    if "compar" in text:
        if level == 1:
            result = pick(["read_soroban", "two_rod_addition", "two_rod_subtraction", "mental_visualisation"])
        elif level == 2:
            result = pick(["complement_10", "read_soroban", "multi_digit_addition", "mental_visualisation"])
        elif level == 3:
            result = pick(["multi_digit_addition", "read_soroban", "mental_visualisation"])
        elif level == 4:
            result = pick(["decimal_notation", "read_soroban", "mental_visualisation"])
        else:
            result = pick(["advanced_mental_operations", "mental_visualisation", "read_soroban"])
        if result:
            return result

    if "pattern" in text:
        if level == 1:
            result = pick(["mental_visualisation", "two_rod_addition", "read_soroban"])
        elif level >= 6:
            result = pick(["advanced_mental_operations", "mental_visualisation", "decimal_multiplication"])
        else:
            result = pick(["multi_digit_addition", "mental_visualisation", "multi_digit_multiplication"])
        if result:
            return result

    if any(word in text for word in ["length", "mass", "capacity", "measurement", "measure", "time", "calendar"]):
        result = pick(["mental_visualisation", "advanced_mental_operations", "multi_digit_multiplication", "multi_digit_division", "read_soroban"])
        if result:
            return result

    if any(word in text for word in ["mental", "visual", "pictures", "bead-state"]):
        result = pick(["mental_visualisation", "read_soroban", "two_rod_addition", "two_rod_subtraction"])
        if result:
            return result

    if any(word in text for word in ["shape", "geometry", "angle", "triangle", "area", "perimeter", "volume", "coordinate", "symmetry", "transform", "circle", "mensuration", "vector"]):
        result = pick(["mental_visualisation", "advanced_mental_operations", "decimal_multiplication", "decimal_division", "multi_digit_multiplication", "multi_digit_division", "read_soroban"])
        if result:
            return result

    if any(word in text for word in ["money", "market", "finance", "shopping", "recipe"]):
        if level >= 6:
            result = pick(["advanced_mental_operations", "decimal_multiplication", "decimal_division"])
        elif level == 5:
            result = pick(["decimal_multiplication", "decimal_division", "multi_digit_multiplication", "multi_digit_division"])
        elif level == 4:
            result = pick(["decimal_addition", "decimal_subtraction", "multi_digit_multiplication", "multi_digit_division"])
        elif level == 3:
            result = pick(["multi_digit_addition", "multi_digit_subtraction", "multi_digit_multiplication", "multi_digit_division"])
        else:
            result = pick(["multi_digit_addition", "multi_digit_subtraction", "basic_multiplication", "basic_division", "read_soroban"])
        if result:
            return result

    if any(word in text for word in ["data", "pictograph", "chart", "statistic", "probability", "sampling"]):
        if level >= 6:
            result = pick(["advanced_mental_operations", "mental_visualisation", "decimal_multiplication", "decimal_division"])
        elif level >= 3:
            result = pick(["mental_visualisation", "multi_digit_multiplication", "multi_digit_division", "multi_digit_addition"])
        else:
            result = pick(["mental_visualisation", "read_soroban", "multi_digit_addition", "basic_multiplication"])
        if result:
            return result

    if any(word in text for word in ["number", "quantit", "count", "place value", "reading", "rod", "compare", "collection"]):
        if level == 1:
            result = pick(["two_rod_addition", "two_rod_subtraction", "direct_addition", "direct_subtraction", "read_soroban"]) if session_number >= 21 else pick(["read_soroban", "direct_addition", "direct_subtraction"])
        elif level == 2:
            result = pick(["multi_digit_addition", "multi_digit_subtraction", "complement_10", "two_rod_addition", "read_soroban"])
        elif level == 3:
            result = pick(["multi_digit_addition", "multi_digit_subtraction", "multi_digit_multiplication", "multi_digit_division", "read_soroban"])
        elif level == 4:
            result = pick(["decimal_notation", "decimal_addition", "decimal_subtraction", "multi_digit_addition", "multi_digit_subtraction"])
        else:
            result = pick(["advanced_mental_operations", "decimal_multiplication", "decimal_division", "multi_digit_multiplication", "multi_digit_division", "mental_visualisation"])
        if result:
            return result

    # Fallback for integration/review topics: prefer the module's authored track,
    # then a level-appropriate technique, always filtered by introduction state.
    result = pick(module_spec["abacus_focus"])
    if result:
        return result
    fallback = {
        1: ["read_soroban", "direct_addition", "direct_subtraction", "two_rod_addition", "two_rod_subtraction", "mental_visualisation"],
        2: ["multi_digit_addition", "multi_digit_subtraction", "basic_multiplication", "basic_division", "complement_10", "read_soroban"],
        3: ["multi_digit_multiplication", "multi_digit_division", "mental_visualisation", "basic_multiplication", "basic_division"],
        4: ["decimal_addition", "decimal_subtraction", "multi_digit_multiplication", "multi_digit_division", "decimal_notation"],
        5: ["decimal_multiplication", "decimal_division", "multi_digit_multiplication", "multi_digit_division"],
    }.get(level, ["advanced_mental_operations", "decimal_multiplication", "decimal_division", "multi_digit_multiplication", "multi_digit_division", "mental_visualisation"])
    result = pick(fallback)
    if result:
        return result
    raise ValueError(f"No introduced focus for level {level}, session {session_number}")


def rods_for(level: int, technique_id: str) -> dict[str, int]:
    max_rods = {1: 2, 2: 3, 3: 4, 4: 5, 5: 6, 6: 6, 7: 6, 8: 7, 9: 7, 10: 8}[level]
    if technique_id in {"read_soroban", "direct_addition", "direct_subtraction", "complement_5", "complement_10", "mental_visualisation"}:
        minimum, maximum = 1, min(2, max_rods)
    elif technique_id in {"two_rod_addition", "two_rod_subtraction"}:
        minimum, maximum = 2, min(3, max_rods)
    else:
        minimum, maximum = 2, max_rods
    return {"min": minimum, "max": maximum}


def make_bridge(level: int) -> dict:
    if level == 1:
        actions = [
            pair("Use the KG entry diagnostic and begin with foundational counting.", "Utiliser le diagnostic KG et commencer par le comptage fondamental."),
            pair("Review counting and one-rod reading before direct operations.", "Réviser le comptage et la lecture d’une tige avant les opérations directes."),
            pair("Place in the KG pathway after checking prior school experience.", "Placer dans le parcours KG après vérification de l’expérience scolaire."),
        ]
    else:
        actions = [
            pair(f"Repeat Level {level - 1} foundations before starting this level.", f"Reprendre les fondamentaux du niveau {level - 1} avant de commencer ce niveau."),
            pair(f"Review the indicated Level {level - 1} sessions and abacus prerequisites.", f"Réviser les séances indiquées du niveau {level - 1} et les prérequis du boulier."),
            pair(f"Place in Level {level} after the teacher checks the evidence.", f"Placer au niveau {level} après vérification des preuves par l’enseignant."),
        ]
    return {
        "title_en": "Bridge module and entry test",
        "title_fr": "Module passerelle et test d’entrée",
        "outside_35_sessions": True,
        "module_passerelle_pages": [5, 6],
        "entry_test": {
            "pages": [7, 8],
            "outside_35_sessions": True,
            "max_points": 20,
            "items_generated": False,
            "status": "proposed_not_generated",
            "placement_bands": [
                {"min_points": 0, "max_points": 7, "action": actions[0]},
                {"min_points": 8, "max_points": 13, "action": actions[1]},
                {"min_points": 14, "max_points": 20, "action": actions[2]},
            ],
            "rubric_status": "proposed_not_validated",
        },
    }


def make_session_base(level_spec: dict, module_spec: dict, module_index: int,
                      local: int, session_number: int, topic: dict | None,
                      session_kind: str) -> dict:
    level = level_spec["number"]
    topic_kind = topic["kind"] if topic else ("final" if session_kind == "final_review" else "assessment")
    return {
        "id": f"L{level:02d}-S{session_number:02d}",
        "level": level,
        "level_code": level_spec["code"],
        "beninese_class": level_spec["beninese_class"],
        "grade": level_spec["grade"],
        "session": session_number,
        "week": session_number,
        "frequency": "once_per_week",
        "module": module_index + 1,
        "module_session": local,
        "session_kind": session_kind,
        "topic_kind": topic_kind,
        "duration_minutes": 45,
        "installation_and_packup_included": True,
        "one_main_objective": True,
        "student_spread_pages": 2,
        "teacher_spread_pages": 2,
        "content_status": "plan_only_exercises_not_generated",
        "_topic": topic,
    }


def fill_topic_session(session: dict, level_spec: dict, module_spec: dict,
                       module_index: int, topic_index: int, introduced: set[str]):
    topic = session["_topic"]
    level = level_spec["number"]
    session_number = session["session"]
    new_technique = INTRODUCTIONS.get((level, session_number))
    if new_technique:
        if new_technique in introduced:
            raise ValueError(f"Duplicate technique introduction: {new_technique}")
        prerequisites = TECHNIQUE_BY_ID[new_technique]["prerequisites"]
        missing = [t for t in prerequisites if t not in introduced]
        if missing:
            raise ValueError(f"Technique {new_technique} introduced before prerequisites: {missing}")
        focus = new_technique
        review = [prerequisites[-1]] if prerequisites else []
        allowed = unique(review + [new_technique])
    else:
        focus = choose_focus(topic, level, session_number, introduced, module_spec)
        review = [focus]
        allowed = [focus]

    # A review topic opens each module.  Its review target comes from the previous
    # module, or from the previous level/entry diagnostic at the start of a book.
    review_pairs = coerce_pairs(topic.get("review_of") or [])
    if topic["kind"] == "review" and not review_pairs:
        if module_index == 0 and topic_index == 0:
            review_pairs = coerce_pairs(level_spec["continuity_review"])
        elif topic_index == 0:
            previous_module = level_spec["modules"][module_index - 1]
            review_pairs = [topic_pair(previous_module["topics"][-1])]
        else:
            review_pairs = [topic_pair(module_spec["topics"][topic_index - 1])]
    # Practice and integration sessions also carry a short review of the preceding
    # notion. This makes the spiral routine explicit instead of leaving a blank field.
    if not review_pairs and topic["kind"] in {"practice", "integration"}:
        if topic_index > 0:
            review_pairs = [topic_pair(module_spec["topics"][topic_index - 1])]
        elif module_index > 0:
            review_pairs = [topic_pair(level_spec["modules"][module_index - 1]["topics"][-1])]
        else:
            review_pairs = coerce_pairs(level_spec["continuity_review"])[:1]

    prerequisite_pairs = coerce_pairs(topic.get("prereq") or [])
    if topic["kind"] == "new" and not prerequisite_pairs:
        if topic_index > 0:
            prerequisite_pairs = [topic_pair(module_spec["topics"][topic_index - 1])]
        elif module_index > 0:
            prerequisite_pairs = [topic_pair(level_spec["modules"][module_index - 1]["topics"][-1])]
        else:
            prerequisite_pairs = coerce_pairs(level_spec["continuity_review"])[:1]

    abacus_prerequisite_pairs = technique_pairs(TECHNIQUE_BY_ID[new_technique]["prerequisites"]) if new_technique else []
    session["prerequisite_review"] = unique_pairs(abacus_prerequisite_pairs + prerequisite_pairs + review_pairs)
    session["title_en"] = {
        "new": "Explore", "review": "Review", "practice": "Practise", "integration": "Integrate",
    }[topic["kind"]] + ": " + topic["en"]
    session["title_fr"] = {
        "new": "Découvrir", "review": "Révision", "practice": "Entraînement", "integration": "Intégration",
    }[topic["kind"]] + " : " + topic["fr"]
    if topic["kind"] == "review":
        session["objective_en"] = f"Review {topic['en']} and consolidate {technique_label(focus, 'en')}."
        session["objective_fr"] = f"Réviser {topic['fr']} et consolider {technique_label(focus, 'fr')}."
    elif topic["kind"] == "practice":
        session["objective_en"] = f"Practise {topic['en']} using {technique_label(focus, 'en')}."
        session["objective_fr"] = f"S’entraîner à {topic['fr']} avec {technique_label(focus, 'fr')}."
    elif topic["kind"] == "integration":
        session["objective_en"] = f"Integrate {topic['en']} with {technique_label(focus, 'en')}."
        session["objective_fr"] = f"Intégrer {topic['fr']} avec {technique_label(focus, 'fr')}."
    else:
        session["objective_en"] = f"Explore {topic['en']} through {technique_label(focus, 'en')}."
        session["objective_fr"] = f"Découvrir {topic['fr']} avec {technique_label(focus, 'fr')}."

    module_max = module_number_max(level, level_spec["number_ceiling"], module_index + 1)
    decimal_max = 0 if level < 4 else 2
    digit_cap = [2, 3, 4, 5, 6, 6, 7, 8, 8, 9][level - 1]
    dict_cap = [99, 999, 9999, 9999.99, 99999, 999999, 9999999, 99999999, 999999999, 9999999999][level - 1]
    dict_max = min(module_max, dict_cap)
    max_digits = max(1, min(digit_cap, digit_count(dict_max)))
    base_terms = min(8, 4 + (level - 1) // 2)
    is_mini = session["module_session"] == 3
    terms = max(3, base_terms - 1) if is_mini else base_terms
    seconds = max(8, 22 - 2 * level - (module_index // 2))
    pace = pair("Slow" if seconds >= 18 else "Steady" if seconds >= 12 else "Brisk",
                "Lent" if seconds >= 18 else "Régulier" if seconds >= 12 else "Soutenu")
    rods = rods_for(level, focus)
    session["abacus"] = {
        "method": "original_ucmas_method_no_branding",
        "new_technique": new_technique,
        "focus_technique": focus,
        "technique_review": review,
        "techniques_allowed": allowed,
        "catalog_prerequisites": TECHNIQUE_BY_ID[new_technique]["prerequisites"] if new_technique else [],
        "rod_count": rods,
        "bead_format": {"upper_beads_per_rod": 1, "lower_beads_per_rod": 4, "ratio": "1:4"},
        "number_bounds": {"min": 0, "max": module_max, "decimal_places_max": decimal_max},
        "mental_visualisation_stage": "guided" if level <= 2 else "fading_support" if level <= 5 else "independent",
    }
    session["math"] = {
        "notion_en": topic["en"],
        "notion_fr": topic["fr"],
        "new_concept": topic["kind"] == "new",
        "prerequisites": prerequisite_pairs,
        "review_of": review_pairs,
        "link_to_abacus": pair(
            f"{technique_label(focus, 'en')} provides a visual model for {topic['en']}.",
            f"{technique_label(focus, 'fr')} fournit un modèle visuel pour {topic['fr']}.",
        ),
        "number_notation": "Decimal point and thousands comma in both English and French.",
    }
    session["dictation"] = {
        "terms": terms,
        "digits_per_term": {"min": 1, "max": max_digits},
        "seconds_per_term": seconds,
        "duration_seconds": terms * seconds,
        "pace": pace,
        "number_min": 0,
        "number_max": dict_max,
        "decimal_places_max": decimal_max,
        "rod_count": deepcopy(rods),
        "allowed_techniques": deepcopy(allowed),
        "script_status": "not_generated_simulator_required",
    }
    minutes = 10 if level <= 3 else 15 if level <= 6 else 20
    session["home_practice"] = {
        "minutes": minutes,
        "separation": "home_only_not_counted_in_the_45_minutes",
        "title_en": f"Home practice: {topic['en']}",
        "title_fr": f"Entraînement maison : {topic['fr']}",
        "task_en": f"Complete six short items using {technique_label(focus, 'en')} and {topic['en']}; show your working.",
        "task_fr": f"Terminez six items courts avec {technique_label(focus, 'fr')} et {topic['fr']} ; montrez votre méthode.",
        "items_generated": False,
    }
    session["assessment_ids"] = []
    session["_new_technique_for_introduction"] = new_technique
    session["_module_max"] = module_max
    session["_dict_max"] = dict_max
    session["_max_digits"] = max_digits
    session["_base_terms"] = base_terms
    session["_seconds"] = seconds
    session["_pace"] = pace
    session["_rods"] = rods
    session["_allowed"] = allowed
    session["_review"] = review
    session["_focus"] = focus


def unique_pairs(items):
    result = []
    seen = set()
    for item in items:
        key = (item["en"], item["fr"])
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result


def fill_assessment_session(session: dict, level_spec: dict, module_spec: dict,
                            module_index: int, final: bool, introduced: set[str],
                            level_introductions: list[str]):
    level = level_spec["number"]
    module_number = module_index + 1
    if final:
        title_en = "End-of-year final review"
        title_fr = "Bilan final de fin d’année"
        objective_en = "Review the year’s abacus techniques and mathematics notions."
        objective_fr = "Réviser les techniques de boulier et les notions de mathématiques de l’année."
        notion_en = "Integrated end-of-year review"
        notion_fr = "Bilan intégré de fin d’année"
        coverage_topics = [topic_pair(t) for m in level_spec["modules"] for t in m["topics"]]
        technique_coverage = level_introductions or [t for t in ["advanced_mental_operations", "decimal_multiplication", "decimal_division"] if t in introduced]
        session_kind = "final_review"
    else:
        title_en = f"Check your progress — Module {module_number}"
        title_fr = f"Je fais le point — Module {module_number}"
        objective_en = f"Assess Module {module_number}: {module_spec['title_en']}."
        objective_fr = f"Évaluer le module {module_number} : {module_spec['title_fr']}."
        notion_en = f"Module {module_number} assessment: {module_spec['title_en']}"
        notion_fr = f"Évaluation du module {module_number} : {module_spec['title_fr']}"
        coverage_topics = [topic_pair(t) for t in module_spec["topics"]]
        technique_coverage = [t for t in module_spec["abacus_focus"] if t in introduced]
        if not technique_coverage:
            raise ValueError(f"No assessment techniques introduced for level {level}, module {module_number}")
        session_kind = "module_assessment"
    technique_coverage = unique(technique_coverage)
    focus = technique_coverage[0]
    session["session_kind"] = session_kind
    session["topic_kind"] = "final" if final else "assessment"
    session["title_en"] = title_en
    session["title_fr"] = title_fr
    session["objective_en"] = objective_en
    session["objective_fr"] = objective_fr
    session["prerequisite_review"] = coverage_topics[:3]
    module_max = module_number_max(level, level_spec["number_ceiling"], module_number)
    decimal_max = 0 if level < 4 else 2
    digit_cap = [2, 3, 4, 5, 6, 6, 7, 8, 8, 9][level - 1]
    dict_cap = [99, 999, 9999, 9999.99, 99999, 999999, 9999999, 99999999, 999999999, 9999999999][level - 1]
    dict_max = min(module_max, dict_cap)
    max_digits = max(1, min(digit_cap, digit_count(dict_max)))
    base_terms = min(8, 4 + (level - 1) // 2)
    terms = min(8, base_terms + 1) if final else base_terms
    seconds = max(8, 22 - 2 * level - (module_index // 2))
    pace = pair("Slow" if seconds >= 18 else "Steady" if seconds >= 12 else "Brisk",
                "Lent" if seconds >= 18 else "Régulier" if seconds >= 12 else "Soutenu")
    rods = rods_for(level, focus)
    session["abacus"] = {
        "method": "original_ucmas_method_no_branding",
        "new_technique": None,
        "focus_technique": focus,
        "technique_review": technique_coverage,
        "techniques_allowed": technique_coverage,
        "catalog_prerequisites": [],
        "rod_count": rods,
        "bead_format": {"upper_beads_per_rod": 1, "lower_beads_per_rod": 4, "ratio": "1:4"},
        "number_bounds": {"min": 0, "max": module_max, "decimal_places_max": decimal_max},
        "mental_visualisation_stage": "independent_review",
    }
    session["math"] = {
        "notion_en": notion_en,
        "notion_fr": notion_fr,
        "new_concept": False,
        "prerequisites": [],
        "review_of": coverage_topics,
        "link_to_abacus": pair(
            f"Assess the linked abacus and mathematics notions: {notion_en}.",
            f"Évaluer les notions de boulier et de mathématiques liées : {notion_fr}.",
        ),
        "number_notation": "Decimal point and thousands comma in both English and French.",
    }
    session["dictation"] = {
        "terms": terms,
        "digits_per_term": {"min": 1, "max": max_digits},
        "seconds_per_term": seconds,
        "duration_seconds": terms * seconds,
        "pace": pace,
        "number_min": 0,
        "number_max": dict_max,
        "decimal_places_max": decimal_max,
        "rod_count": deepcopy(rods),
        "allowed_techniques": technique_coverage,
        "script_status": "not_generated_simulator_required",
    }
    session["home_practice"] = {
        "minutes": 15 if level <= 6 else 20,
        "separation": "home_only_not_counted_in_the_45_minutes",
        "title_en": f"Home review: {notion_en}",
        "title_fr": f"Révision maison : {notion_fr}",
        "task_en": "Review the module or year evidence and correct one error with a teacher or adult.",
        "task_fr": "Réviser les preuves du module ou de l’année et corriger une erreur avec un enseignant ou un adulte.",
        "items_generated": False,
    }
    session["assessment_ids"] = []
    session["_coverage_topics"] = coverage_topics
    session["_technique_coverage"] = technique_coverage
    session["_final"] = final


def make_assessment(session: dict, level: int, module: int | None, kind: str,
                    coverage_topics, technique_coverage) -> dict:
    if kind == "module":
        assessment_id = f"L{level:02d}-M{module:02d}-POINT"
        title_en = f"Check your progress — Module {module}"
        title_fr = f"Je fais le point — Module {module}"
        points, minutes = 20, 15
    elif kind == "mini_check":
        assessment_id = f"L{level:02d}-M{module:02d}-MINI"
        title_en = f"Mini-check — Module {module}"
        title_fr = f"Mini-bilan — Module {module}"
        points, minutes = 5, 5
    else:
        assessment_id = f"L{level:02d}-FINAL"
        title_en = "End-of-year final review"
        title_fr = "Bilan final de fin d’année"
        points, minutes = 30, 25
    return {
        "id": assessment_id,
        "type": kind,
        "module": module,
        "session_id": session["id"],
        "title_en": title_en,
        "title_fr": title_fr,
        "duration_minutes": minutes,
        "within_45_minutes": True,
        "outside_35_sessions": False,
        "max_points": points,
        "covers_session_ids": [],
        "math_coverage": deepcopy(coverage_topics),
        "technique_coverage": list(technique_coverage),
        "student_page": None,
        "teacher_page": None,
        "student_book": "integrated_not_separate",
        "method": "original_ucmas_method_no_branding",
        "rubric_status": "planned_not_generated",
        "answer_key_status": "planned_not_generated",
    }


def build_level(level_spec: dict) -> dict:
    level = level_spec["number"]
    sessions = []
    modules = []
    assessments = []
    session_number = 0
    # Introduction state is shared across levels, just as it will be by the simulator.
    # The caller attaches the global state through this temporary attribute.
    introduced = build_level.introduced
    level_introductions = [t for (l, _s), t in INTRODUCTIONS.items() if l == level]
    level_introductions.sort(key=lambda t: TECHNIQUE_BY_ID[t]["order"])

    for module_index, module_spec in enumerate(level_spec["modules"]):
        module_number = module_index + 1
        expected_topics = 5 if module_number < 6 else 3
        if len(module_spec["topics"]) != expected_topics:
            raise ValueError(f"Level {level} module {module_number} has wrong topic count")
        module_record = {
            "number": module_number,
            "title_en": module_spec["title_en"],
            "title_fr": module_spec["title_fr"],
            "abacus_focus": list(module_spec["abacus_focus"]),
            "session_ids": [],
            "overview_page": None,
            "assessment_id": None,
            "assessment_session_id": None,
            "final_session_id": None,
        }
        modules.append(module_record)
        module_session_records = []
        for topic_index, topic in enumerate(module_spec["topics"]):
            session_number += 1
            local = topic_index + 1
            session = make_session_base(level_spec, module_spec, module_index, local, session_number, topic, "topic")
            fill_topic_session(session, level_spec, module_spec, module_index, topic_index, introduced)
            new_technique = session["_new_technique_for_introduction"]
            if new_technique:
                introduced.add(new_technique)
            sessions.append(session)
            module_session_records.append(session)
            module_record["session_ids"].append(session["id"])
            if local == 3:
                mini = make_assessment(session, level, module_number, "mini_check",
                                       [topic_pair(t) for t in module_spec["topics"][:topic_index + 1]],
                                       session["abacus"]["techniques_allowed"])
                mini["covers_session_ids"] = [s["id"] for s in module_session_records]
                assessments.append(mini)
                session["assessment_ids"].append(mini["id"])

        # The module assessment occupies the last session of modules 1–5 and the
        # penultimate session of module 6; the final review is the last session.
        session_number += 1
        local = len(module_spec["topics"]) + 1
        assessment_session = make_session_base(level_spec, module_spec, module_index, local, session_number, None, "module_assessment")
        fill_assessment_session(assessment_session, level_spec, module_spec, module_index, False, introduced, level_introductions)
        sessions.append(assessment_session)
        module_session_records.append(assessment_session)
        module_record["session_ids"].append(assessment_session["id"])
        module_assessment = make_assessment(assessment_session, level, module_number, "module",
                                            [topic_pair(t) for t in module_spec["topics"]],
                                            assessment_session["abacus"]["techniques_allowed"])
        module_assessment["covers_session_ids"] = [s["id"] for s in module_session_records]
        assessments.append(module_assessment)
        module_record["assessment_id"] = module_assessment["id"]
        module_record["assessment_session_id"] = assessment_session["id"]
        assessment_session["assessment_ids"].append(module_assessment["id"])

        if module_number == 6:
            session_number += 1
            local += 1
            final_session = make_session_base(level_spec, module_spec, module_index, local, session_number, None, "final_review")
            fill_assessment_session(final_session, level_spec, module_spec, module_index, True, introduced, level_introductions)
            sessions.append(final_session)
            module_session_records.append(final_session)
            module_record["session_ids"].append(final_session["id"])
            module_record["final_session_id"] = final_session["id"]
            final_assessment = make_assessment(final_session, level, None, "final",
                                               final_session["_coverage_topics"],
                                               final_session["abacus"]["techniques_allowed"])
            final_assessment["covers_session_ids"] = [s["id"] for s in sessions if s["level"] == level]
            assessments.append(final_assessment)
            final_session["assessment_ids"].append(final_assessment["id"])

    if session_number != 35:
        raise ValueError(f"Level {level} generated {session_number} sessions, expected 35")
    if [len(m["session_ids"]) for m in modules] != MODULE_COUNTS:
        raise ValueError(f"Level {level} module counts are wrong")

    # Page layout: front matter 1–4, bridge/test 5–8, then one overview page and
    # two-page session spreads per module, followed by glossary and supplement.
    page = FRONT_MATTER_PAGES + BRIDGE_PAGES + 1
    for module_index, module_record in enumerate(modules):
        module_record["overview_page"] = page
        page += 1
        for session in [s for s in sessions if s["module"] == module_index + 1]:
            start, end = page, page + 1
            session["pages"] = {"student": [start, end], "teacher": [start, end]}
            session["page_reference"] = pair(
                f"Student book pp. {start}–{end}; teacher manual pp. {start}–{end}.",
                f"Livre de l’élève p. {start}–{end} ; manuel de l’enseignant p. {start}–{end}.",
            )
            page += 2
    glossary_start = page
    page += GLOSSARY_PAGES
    supplement_start = page
    supplement_pages = level_spec["page_total"] - (FRONT_MATTER_PAGES + BRIDGE_PAGES + len(modules) + SESSION_PAGES_PER_BOOK + GLOSSARY_PAGES)
    page += supplement_pages
    if page - 1 != level_spec["page_total"]:
        raise ValueError(f"Page budget mismatch for level {level}: {page - 1}")

    for assessment in assessments:
        session = next(s for s in sessions if s["id"] == assessment["session_id"])
        page_number = session["pages"]["student"][0] if assessment["type"] == "mini_check" else session["pages"]["student"][1]
        assessment["student_page"] = page_number
        assessment["teacher_page"] = page_number

    # Remove generator-only working fields before writing the canonical JSON.
    for session in sessions:
        for key in list(session):
            if key.startswith("_"):
                del session[key]

    total = level_spec["page_total"]
    breakdown = {
        "front_matter": FRONT_MATTER_PAGES,
        "module_passerelle_and_entry_test": BRIDGE_PAGES,
        "module_overview": len(modules),
        "session_spreads": SESSION_PAGES_PER_BOOK,
        "glossary": GLOSSARY_PAGES,
        "supplement": supplement_pages,
    }
    result = {
        "number": level,
        "code": level_spec["code"],
        "beninese_class": level_spec["beninese_class"],
        "grade": level_spec["grade"],
        "status": "approved_structural_draft_proposed_not_certified",
        "previous_level": level - 1 if level > 1 else None,
        "continuity_review": coerce_pairs(level_spec["continuity_review"]),
        "international_reference": level_spec["international_reference"],
        "source_ids": list(level_spec["source_ids"]),
        "correspondence": {
            **deepcopy(level_spec["correspondence"]),
            "design_route_status": "approved_school_designed_not_certified_2027-01-01",
        },
        "uncertainty": level_spec["uncertainty"],
        "bridge": make_bridge(level),
        "page_budget": {
            "format": "A4",
            "total_pages": total,
            "student_pages": total,
            "teacher_pages": total,
            "multiple_of": 4,
            "status": "proposed_not_validated",
            "cover_pages_excluded": True,
            "bleed_mm": 3,
            "breakdown": breakdown,
            "front_matter_pages": [1, FRONT_MATTER_PAGES],
            "bridge_entry_test_pages": [FRONT_MATTER_PAGES + 1, FRONT_MATTER_PAGES + BRIDGE_PAGES],
            "glossary_pages": [glossary_start, glossary_start + GLOSSARY_PAGES - 1],
            "supplement_pages": [supplement_start, supplement_start + supplement_pages - 1],
            "session_pages_per_book": SESSION_PAGES_PER_BOOK,
            "student_supplement": pair("Home practice and consolidation", "Entraînement maison et consolidation"),
            "teacher_supplement": pair("Assessment keys and placement support", "Corrigés des évaluations et aide au placement"),
        },
        "glossary": {"status": "pending_maquette_lock", "terms_generated": False},
        "modules": modules,
        "sessions": sessions,
        "assessments": assessments,
        "content_generation": {
            "exercises": "not_generated",
            "dictation_scripts": "not_generated",
            "answer_keys_and_rubrics": "not_generated",
            "teacher_scripts": "not_generated",
            "pdf": "not_generated",
        },
    }
    return result


def md_escape(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def pair_md(value: dict) -> str:
    return f"EN: {md_escape(value['en'])}<br>FR: {md_escape(value['fr'])}"


def list_md(values) -> str:
    return md_escape("; ".join(str(v) for v in values)) or "—"


def render_markdown(document: dict) -> str:
    lines = [
        "# MERIDIAN Abacus mental Maths Collection — 2027–2028",
        "## Gate 2 progression — APPROVED STRUCTURAL DRAFT",
        "",
        "**Status:** `APPROVED_STRUCTURAL_DRAFT`. Gate 2 structure, Gate 3 maquette/glossary, the disclosed school-designed mapping route, and the narrow L05-S02 CE2/Gate 4 review-content approval were recorded on 2027-01-01. The earlier rendered visual approval applies only to the pre-redesign pilot PDFs; the 2027-01-01 `approve_visual_candidates` decision visually approved the four promoted status-label candidate PDFs for their current recorded SHA-256 values. The earlier `approve_all_four` decision for the original four PDFs is preserved in `previous_visual_review`. The promoted PDFs retain candidate/pending internal labels; any replacement requires revalidation and fresh visual approval. Final print review, official curriculum alignment, other sessions, final books/covers, and print-ready PDFs remain pending or unauthorized.",
        "",
        "The JSON is the machine-readable source of truth. This view is generated from the same document; do not edit one without regenerating the other.",
        "",
        "## Fixed planning parameters",
        "",
        "| Parameter | Draft value |",
        "|---|---|",
    ]
    for key, value in document["global_parameters"].items():
        lines.append(f"| {md_escape(key)} | {md_escape(value)} |")
    lines += [
        "",
        "## Source register and evidence limits",
        "",
        "Search metadata, historical documents, unofficial aggregators, and official framework pages are labelled separately. No source text or exercise is copied into this plan.",
        "",
        "| ID | Title / authority / year | Evidence status | URL | Use limit |",
        "|---|---|---|---|---|",
    ]
    for source in document["sources"]:
        lines.append("| " + " | ".join([
            md_escape(source["id"]),
            md_escape(f"{source['title']} — {source['authority']} — {source['year']}"),
            md_escape(source["evidence_status"]),
            md_escape(source["url"]),
            md_escape(source["use_limit"]),
        ]) + " |")
    lines += ["", "## Per-level correspondence — approved school design, not certified equivalences", "",
              "The user approved the proposed notions/order for the disclosed school-designed route on 2027-01-01. Official equivalences remain uncertified; no source text or exercise is copied."]
    for level in document["levels"]:
        lines += [
            f"### Level {level['number']} — {level['beninese_class']} / {level['code']}",
            "",
            f"**International reference:** {md_escape(level['international_reference'])}",
            "",
            f"**Sources:** {md_escape(', '.join(level['source_ids']))}",
            "",
            "| Correspondence field | Proposed value |",
            "|---|---|",
        ]
        for key, value in level["correspondence"].items():
            if isinstance(value, list):
                value = list_md(value)
            lines.append(f"| {md_escape(key)} | {md_escape(value)} |")
        lines += ["", f"**Uncertainty:** {md_escape(level['uncertainty'])}", ""]

    for level in document["levels"]:
        budget = level["page_budget"]
        lines += [
            f"## Level {level['number']} — {level['beninese_class']} / {level['code']} — 35 sessions",
            "",
            f"**Page budget:** {budget['total_pages']} pages per book (proposed; divisible by 4). Session spreads: {budget['session_pages_per_book']} pages; supplement: {budget['breakdown']['supplement']} pages. Covers are separate.",
            "",
            f"**Bridge/test:** pages {level['bridge']['module_passerelle_pages']} and {level['bridge']['entry_test']['pages']}, outside the 35 sessions. Entry-test items and placement rubric are not generated yet.",
            "",
            "| Session | Module | Objective EN / FR | Abacus new / review | Rods | Number max | Dictation: terms; digits; seconds/term | Mathematics EN / FR | Assessment | Pages student / teacher |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        assessment_by_session = {}
        for assessment in level["assessments"]:
            assessment_by_session.setdefault(assessment["session_id"], []).append(assessment)
        for session in level["sessions"]:
            abacus = session["abacus"]
            new = technique_label(abacus["new_technique"], "en") if abacus["new_technique"] else "—"
            review = list_md([technique_label(t, "en") for t in abacus["technique_review"]])
            dictation = session["dictation"]
            assessments = assessment_by_session.get(session["id"], [])
            assessment_text = list_md([f"{a['type']} {a['id']} ({a['max_points']} pts)" for a in assessments]) or "—"
            lines.append("| " + " | ".join([
                f"{session['session']:02d}",
                str(session["module"]),
                pair_md(pair(session["objective_en"], session["objective_fr"])),
                md_escape(f"New: {new}<br>Review: {review}"),
                f"{abacus['rod_count']['min']}–{abacus['rod_count']['max']}",
                md_escape(str(session["abacus"]["number_bounds"]["max"])),
                md_escape(f"{dictation['terms']}; {dictation['digits_per_term']['min']}–{dictation['digits_per_term']['max']}; {dictation['seconds_per_term']}"),
                pair_md(pair(session["math"]["notion_en"], session["math"]["notion_fr"])),
                md_escape(assessment_text),
                f"{session['pages']['student'][0]}–{session['pages']['student'][1]} / {session['pages']['teacher'][0]}–{session['pages']['teacher'][1]}",
            ]) + " |")
        lines += [
            "",
            "### Assessments in this level",
            "",
            "| Type | ID | Session | Page | Points | Coverage |",
            "|---|---|---|---|---|---|",
        ]
        for assessment in level["assessments"]:
            lines.append("| " + " | ".join([
                md_escape(assessment["type"]), md_escape(assessment["id"]), md_escape(assessment["session_id"]),
                str(assessment["student_page"]), str(assessment["max_points"]),
                md_escape(f"{len(assessment['covers_session_ids'])} sessions; {len(assessment['math_coverage'])} notions; {len(assessment['technique_coverage'])} techniques"),
            ]) + " |")
        lines.append("")

    lines += [
        "## Gate 4 — narrow CE2 pilot review approval",
        "",
        "The user's `confirm_approve` decision on 2027-01-01 authorizes original bilingual review content and simulator verification for **L05-S02 only**. The generated package contains six core exercises, six dictation scripts, six separated home-practice items, intermediate soroban states, answer keys/rubrics, and teacher scripts. It is not the whole 35-session CE2 pilot and is not a finished book.",
        "",
        "Artifacts: `commun/pilot/ce2-pilot.json`, `commun/pilot/ce2-pilot-validation.json`, `review/ce2-pilot-student-review.pdf`, and `review/ce2-pilot-teacher-review.pdf`. The user’s earlier rendered visual approval covered the pre-redesign versions of those two PDFs. The 2027-01-01 `approve_visual_candidates` decision visually approved the four promoted status-label candidate PDFs for their current recorded SHA-256 values; the earlier `approve_all_four` decision for the original PDFs is preserved separately; final print approval remains pending. Final covers, final books, audio, other sessions, bridge/entry-test items, and official curriculum certification remain separate and pending or unauthorized.",
        "",
        "## Gate 2 decision and remaining acceptance checklist",
        "",
        "- [x] User approved the 10-level, 350-session structural draft on 2027-01-01 for Gate 3 development.",
        "- [x] Structural validator passes; see `progression-validation.json` and `progression-validation.md`.",
        "- [x] User approved the Gate 3 maquette and 318-term glossary on 2027-01-01; the glossary is locked for pilot preparation. The maquette's own final print/PDF review remains separate.",
        "- [x] User approved the disclosed school-designed mapping route on 2027-01-01: original school-specific notions/order, broad public-source notions only, and no copied text/exercises.",
        "- [x] User approved the L05-S02 CE2/Gate 4 review-content generation and simulator-verification scope on 2027-01-01; this does not approve the other 34 CE2 sessions or final books/covers.",
        "- [x] Historical decision: user approved the rendered visual review of the pre-redesign L05-S02 student and teacher review PDFs on 2027-01-01 (`approve_visual_review`).",
        "- [x] The 2027-01-01 `approve_visual_candidates` decision visually approved all four promoted status-label candidate PDFs for their exact current SHA-256 values; final print approval remains pending. Changed artifacts require fresh visual approval.",
        "- [x] The earlier `approve_all_four` decision for the original four institutional-redesign PDFs is preserved in `previous_visual_review`; it is superseded by the promoted-candidate approval.",
        "- [ ] Official curriculum certification remains pending for Beninese year-by-year programmes and NCERT/CBSE/Oxford/MYP correspondences; the approved route does not certify them.",
        "- [x] CM2/MYP 1 design treatment is resolved for school design: CM2 stays primary, MYP is optional challenge only, and entry test/teacher review govern placement. Official age/content equivalence remains uncertified.",
        "- [ ] Final page budgets/thicknesses are validated after the maquette and content layout.",
        "- [ ] Complete final print/PDF review before any book is presented as finished; other content requires separate authorization. The maquette's own final print/PDF review remains separate.",
        "",
        "**The L05-S02 Gate 4 content approval is limited to review content and simulator verification. The earlier rendered visual approval covers only the pre-redesign review PDFs; the 2027-01-01 `approve_visual_candidates` decision covers the four promoted candidate PDFs for their exact current hashes, not final print or final books. The earlier `approve_all_four` decision for the original PDFs is preserved in `previous_visual_review`. The promoted PDFs retain candidate/pending internal labels; any replacement requires revalidation and fresh visual approval. Neither decision certifies official curriculum alignment or authorizes final covers, finished books, audio, other sessions, or print-ready PDFs.**",
        "",
    ]
    return "\n".join(lines)


def apply_subsequent_approval_metadata(document: dict) -> dict:
    """Record approvals without turning the structural plan into a finished book."""
    approvals = document["subsequent_approvals"]
    approvals["ce2_pilot_gate_4"] = deepcopy(GATE_4_PILOT_APPROVAL)
    approvals["pilot_rendered_visual_review"] = deepcopy(PILOT_VISUAL_REVIEW_APPROVAL)
    approvals["pilot_redesigned_visual_review"] = deepcopy(PILOT_REDESIGN_REVIEW_APPROVED)
    approvals["institutional_redesign_visual_review"] = deepcopy(INSTITUTIONAL_REVIEW_APPROVAL)
    document["approval"]["scope"] = (
        "The 10-level / 35-session structural plan is approved as the basis for Gate 3. "
        "Curriculum certification, final page budgets, final books/covers, other generated "
        "content, final print review, and the maquette's own final print/PDF review remain pending. "
        "The earlier pre-redesign visual approval and original approve_all_four decision are preserved separately; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs, bound to their current SHA-256 values. The promoted PDFs retain candidate/pending internal labels; any further replacement requires revalidation and fresh visual approval."
    )
    document["approval"]["required_decision"] = (
        "Gate 2, Gate 3, and the school-designed route remain structural/design approvals. "
        "Gate 4 is approved only for the L05-S02 review package. The pre-redesign rendered visual approval and original approve_all_four decision are preserved separately; the later approve_visual_candidates decision and the promote selection cover the four promoted candidate PDFs; "
        "final print review, official curriculum certification, other sessions, and final books/covers remain separate and pending."
    )
    document["global_parameters"]["content_status"] = (
        "L05-S02 pilot review content generated and simulator-verified; the four promoted status-label candidate PDFs were visually approved and promoted on 2027-01-01; "
        "all other sessions remain plan-only; final print, books/covers, audio, official certification, "
        "and the maquette's own final print/PDF review remain pending"
    )
    for level in document["levels"]:
        # Reflect the already recorded Gate 3 terminology lock in the canonical
        # plan; this does not alter any glossary term.
        level["glossary"] = {
            "status": "locked_by_user_2027-01-01",
            "terms_generated": True,
            "terms": 318,
            "locked": True,
        }
        if level["number"] != 5:
            continue
        target = next(session for session in level["sessions"] if session["id"] == "L05-S02")
        target["content_status"] = "pilot_review_generated_simulator_verified_redesigned_visual_review_approved_print_pending"
        target["dictation"]["script_status"] = "generated_review_scripts_simulator_verified_not_audio"
        target["home_practice"]["items_generated"] = True
        target["home_practice"]["content_status"] = "generated_review_not_final"
        target["pilot_review"] = {
            "status": "generated_simulator_verified_redesigned_visual_review_approved_final_print_pending",
            "visual_review": deepcopy(PILOT_REDESIGN_REVIEW_APPROVED),
            "historical_visual_review": deepcopy(PILOT_VISUAL_REVIEW_APPROVAL),
            "final_print_review": "PENDING",
            "artifact": "commun/pilot/ce2-pilot.json",
            "validation": "commun/pilot/ce2-pilot-validation.json",
            "student_review_pdf": "review/ce2-pilot-student-review.pdf",
            "teacher_review_pdf": "review/ce2-pilot-teacher-review.pdf",
            "core_exercises": 6,
            "dictation_scripts": 6,
            "home_practice_items": 6,
            "scope": "Review package only; not the whole 35-session CE2 pilot or a finished book.",
        }
        level["content_generation"] = {
            "status": "L05_S02_REVIEW_GENERATED_OTHER_SESSIONS_PENDING",
            "pilot_session_id": "L05-S02",
            "exercises": "L05-S02 review generated; all other sessions not_generated",
            "dictation_scripts": "L05-S02 review generated; all other sessions not_generated; no audio",
            "answer_keys_and_rubrics": "L05-S02 review generated; assessment keys remain planned_not_generated",
            "teacher_scripts": "L05-S02 review generated; all other sessions not_generated",
            "pdf": "L05-S02 review PDFs redesigned for institutional review; rendered visual review approved 2027-01-01; final print review pending; final books and print-ready PDFs not_generated",
        }
    return document


def main():
    # Global introduction state is intentionally shared across the ten levels.
    build_level.introduced = set()
    levels = [build_level(spec) for spec in LEVEL_SPECS]
    document = {
        "schema_version": "1.0.0-draft",
        "generated_utc": CONSULTED_UTC,
        "status": "APPROVED_STRUCTURAL_DRAFT",
        "approval": {
            "gate": 2,
            "status": "approved_structural_draft",
            "user_approved": True,
            "approved_at": "2027-01-01",
            "scope": "The 10-level / 35-session structural plan is approved as the basis for Gate 3. Curriculum certification, final page budgets, other generated content, final print review, and the maquette's own final print/PDF review remain pending; the historical L05-S02 rendered visual approval and the 2027-01-01 institutional redesign visual approval are recorded separately below.",
            "required_decision": "Gate 3 and the disclosed school-designed mapping route are approved; the narrow L05-S02 Gate 4 review approval, historical rendered visual approval, and institutional redesign visual approval are recorded separately. Other content, official curriculum certification, final print review, and final books/covers remain pending.",
        },
        "subsequent_approvals": {
            "gate_3_maquette_and_glossary": {
                "status": "approved_2027-01-01",
                "user_approved": True,
                "approved_at": "2027-01-01",
                "scope": "The review maquette and 318-term glossary are approved for pilot preparation and the glossary is locked. The maquette's own final print/PDF review and curriculum certification remain pending; the narrow L05-S02 Gate 4 review-content approval, the historical pre-redesign visual approval, and the 2027-01-01 institutional redesign visual approval are recorded separately.",
            },
            "curriculum_mapping_school_designed_route": deepcopy(MAPPING_ROUTE_APPROVAL),
        },
        "global_parameters": {
            "collection": "MERIDIAN Abacus mental Maths Collection",
            "edition": "2027-2028",
            "designer": "SADIKOU MOUKODDIM — Professeur de mathématiques et d’abacus / Professor of Mathematics and Abacus",
            "levels": 10,
            "books": 20,
            "planned_sessions": 350,
            "sessions_per_level": 35,
            "modules_per_level": 6,
            "module_session_counts": MODULE_COUNTS,
            "session_duration_minutes": 45,
            "weekly_frequency": "Once per week",
            "minutes_per_level": 1575,
            "planned_minutes": 15750,
            "session_format": "One double page in each book; installation and pack-up included",
            "pedagogy": "Original content following the requested UCMAS method; no UCMAS branding or accreditation claim",
            "soroban": "1:4 — one upper bead and four lower beads per rod",
            "number_notation": "Decimal point and thousands comma in English and French",
            "format": "A4; 3 mm bleed; cover files separate",
            "assessments_per_level": "6 module assessments + 6 embedded mini-checks + 1 final review",
            "bridge_and_entry_test": "Outside the 35 sessions",
            "content_status": "L05-S02 pilot review content and simulator verification approved; institutional redesign generated and visually approved on 2027-01-01; all other sessions, final books, final print, and the maquette's own final print/PDF review remain pending",
        },
        "source_policy": "Align on notions and objectives only; never copy source text or exercises. Search leads and historical documents are not represented as current official programmes. The 2027-01-01 school-designed route is a disclosed design decision, not official certification.",
        "mapping_gaps": [
            {"area": "Current official Beninese year-by-year programmes", "status": "not_certified", "school_design_route": "approved_2027-01-01", "official_equivalence": "not_certified"},
            {"area": "NCERT/CBSE class-by-class correspondence", "status": "partial_search_leads_only", "school_design_route": "approved_2027-01-01", "official_equivalence": "not_certified"},
            {"area": "Oxford correspondence", "status": "no_official_source_certified", "school_design_route": "approved_2027-01-01", "official_equivalence": "not_certified"},
            {"area": "IB MYP year-by-year content", "status": "reserved_or_not_public", "school_design_route": "approved_2027-01-01", "official_equivalence": "not_certified"},
            {
                "area": "CM2 versus MYP 1 age alignment",
                "status": "design_route_approved_official_age_equivalence_not_certified",
                "school_design_route": "approved_2027-01-01",
                "design_resolution": "CM2 remains the primary Beninese class; MYP strands are optional challenge/enrichment only; entry test and teacher review govern placement.",
                "official_equivalence": "not_certified",
            },
        ],
        "sources": [deepcopy(s) for s in SOURCES.values()],
        "technique_catalog": deepcopy(TECHNIQUES),
        "levels": levels,
    }
    document = apply_subsequent_approval_metadata(document)
    (BASE / "progression.json").write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (BASE / "progression.md").write_text(render_markdown(document), encoding="utf-8")
    print(f"Wrote {len(levels)} levels, {sum(len(l['sessions']) for l in levels)} sessions, {sum(len(l['assessments']) for l in levels)} assessments")
    print(f"Wrote {BASE / 'progression.json'}")
    print(f"Wrote {BASE / 'progression.md'}")


if __name__ == "__main__":
    main()
