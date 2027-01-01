#!/usr/bin/env python3
"""Validate the Gate 2 progression draft without changing its canonical JSON."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
EXPECTED_CODES = ["KG", "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9"]
EXPECTED_CLASSES = ["Maternelle 2", "CI", "CP", "CE1", "CE2", "CM1", "CM2", "6e", "5e", "4e"]
MODULE_COUNTS = [6, 6, 6, 6, 6, 5]


class Checks:
    def __init__(self):
        self.errors = {}

    def expect(self, category, condition, message):
        if not condition:
            self.errors.setdefault(category, []).append(message)

    def report(self):
        categories = [
            "global_structure", "sources_and_correspondence", "sessions_and_bilingual_fields",
            "technique_progression", "prerequisite_and_spiral_review", "dictation_bounds",
            "assessments", "page_budget_and_mirror",
        ]
        result = []
        for category in categories:
            errors = self.errors.get(category, [])
            result.append({
                "check": category,
                "status": "PASS" if not errors else "FAIL",
                "error_count": len(errors),
                "errors": errors,
            })
        return result


def is_pair(value):
    return isinstance(value, dict) and isinstance(value.get("en"), str) and bool(value["en"].strip()) and isinstance(value.get("fr"), str) and bool(value["fr"].strip())


def check_pairs(checks, category, value, label):
    checks.expect(category, is_pair(value), f"{label} must be a non-empty EN/FR pair")


def check_global(document, checks):
    c = "global_structure"
    params = document.get("global_parameters", {})
    levels = document.get("levels", [])
    checks.expect(c, document.get("schema_version") == "1.0.0-draft", "schema version is not the draft version")
    status = document.get("status")
    approval = document.get("approval", {})
    checks.expect(c, status in {"DRAFT_FOR_USER_APPROVAL", "APPROVED_STRUCTURAL_DRAFT"}, "document has an unknown approval status")
    if status == "APPROVED_STRUCTURAL_DRAFT":
        checks.expect(c, approval.get("user_approved") is True, "approved structural draft must record user approval")
        checks.expect(c, approval.get("gate") == 2 and approval.get("approved_at") == "2027-01-01", "Gate 2 approval metadata is incomplete")
        checks.expect(c, "not a certified curriculum" in approval.get("scope", "") or "Curriculum certification" in approval.get("scope", ""), "approval scope does not preserve curriculum uncertainty")
    else:
        checks.expect(c, approval.get("user_approved") is False, "draft must not claim user approval")
    gate3 = document.get("subsequent_approvals", {}).get("gate_3_maquette_and_glossary")
    if gate3:
        checks.expect(c, gate3.get("user_approved") is True and gate3.get("approved_at") == "2027-01-01", "Gate 3 approval metadata is incomplete")
        checks.expect(c, "curriculum certification" in gate3.get("scope", "").lower() or "visual/print" in gate3.get("scope", ""), "Gate 3 scope does not preserve remaining gates")
    mapping_route = document.get("subsequent_approvals", {}).get("curriculum_mapping_school_designed_route")
    checks.expect(c, isinstance(mapping_route, dict), "disclosed school-designed mapping-route approval is missing")
    if isinstance(mapping_route, dict):
        checks.expect(c, mapping_route.get("user_approved") is True and mapping_route.get("approved_at") == "2027-01-01", "mapping-route approval metadata is incomplete")
        checks.expect(c, mapping_route.get("decision") == "disclosed_school_designed_route", "mapping-route decision identifier is wrong")
        checks.expect(c, mapping_route.get("official_curriculum_certification") is False, "mapping-route approval must not certify official curriculum alignment")
        checks.expect(c, mapping_route.get("content_generation_approved") is False, "mapping-route approval must not approve generated content")
        checks.expect(c, "CE2 pilot" in mapping_route.get("scope", "") and "Gate 4" in mapping_route.get("scope", ""), "mapping-route scope does not preserve CE2/Gate 4")
    gate4 = document.get("subsequent_approvals", {}).get("ce2_pilot_gate_4")
    checks.expect(c, isinstance(gate4, dict), "narrow CE2/Gate 4 pilot approval is missing")
    if isinstance(gate4, dict):
        checks.expect(c, gate4.get("user_approved") is True and gate4.get("approved_at") == "2027-01-01" and gate4.get("decision") == "confirm_approve", "Gate 4 approval metadata is incomplete")
        checks.expect(c, gate4.get("session_id") == "L05-S02" and gate4.get("content_generation_approved") is True, "Gate 4 approval is not restricted to L05-S02 content generation")
        checks.expect(c, gate4.get("official_curriculum_certification") is False and gate4.get("final_covers_books_and_print_ready_pdfs_approved") is False and gate4.get("visual_print_approval") is False, "Gate 4 approval exceeds its review-only scope")
        checks.expect(c, "L05-S02" in gate4.get("scope", "") and "other sessions" in gate4.get("scope", ""), "Gate 4 scope does not preserve the single-session limit")
    visual_review = document.get("subsequent_approvals", {}).get("pilot_rendered_visual_review")
    checks.expect(c, isinstance(visual_review, dict), "separate L05-S02 rendered visual review approval is missing")
    if isinstance(visual_review, dict):
        checks.expect(c, visual_review.get("user_approved") is True and visual_review.get("approved_at") == "2027-01-01" and visual_review.get("decision") == "approve_visual_review", "Rendered visual review approval metadata is incomplete")
        checks.expect(c, visual_review.get("session_id") == "L05-S02" and visual_review.get("final_print_approval") is False, "Rendered visual approval must not approve final print")
        checks.expect(c, visual_review.get("final_covers_books_audio_and_other_sessions_approved") is False, "Rendered visual approval exceeds its scope")
        checks.expect(c, len(visual_review.get("review_artifacts", [])) == 2, "Rendered visual approval must name exactly the two pilot review PDFs")
        checks.expect(c, visual_review.get("applies_to") == "pre_redesign_review_PDFs", "Historical visual approval must be limited to the pre-redesign PDFs")
    redesigned_review = document.get("subsequent_approvals", {}).get("pilot_redesigned_visual_review")
    checks.expect(c, isinstance(redesigned_review, dict), "redesigned-version visual review metadata is missing")
    if isinstance(redesigned_review, dict):
        checks.expect(c, redesigned_review.get("user_approved") is True and redesigned_review.get("approved_at") == "2027-01-01" and redesigned_review.get("decision") == "approve_visual_review" and redesigned_review.get("selection") == "approve_visual_candidates" and redesigned_review.get("promotion_decision") == "promote", "Promoted pilot visual approval metadata is incomplete")
        checks.expect(c, redesigned_review.get("applies_to") == "institutional_redesign_pilot_review_PDFs" and redesigned_review.get("session_id") == "L05-S02", "Redesigned visual approval must be limited to the L05-S02 institutional redesign")
        checks.expect(c, len(redesigned_review.get("review_artifacts", [])) == 2 and len(redesigned_review.get("approved_artifact_sha256", {})) == 2, "Redesigned pilot visual approval must bind exactly two PDF artifacts")
        previous = redesigned_review.get("previous_visual_review", {})
        checks.expect(c, previous.get("selection") == "approve_all_four" and len(previous.get("approved_artifact_sha256", {})) == 2, "Original two-PDF institutional decision must be preserved")
        checks.expect(c, redesigned_review.get("final_print_approval") is False and redesigned_review.get("final_covers_books_audio_and_other_sessions_approved") is False, "Redesigned review exceeds its scope")
    institutional_review = document.get("subsequent_approvals", {}).get("institutional_redesign_visual_review")
    checks.expect(c, isinstance(institutional_review, dict), "four-PDF institutional visual review approval is missing")
    if isinstance(institutional_review, dict):
        checks.expect(c, institutional_review.get("user_approved") is True and institutional_review.get("approved_at") == "2027-01-01" and institutional_review.get("decision") == "approve_visual_review" and institutional_review.get("selection") == "approve_visual_candidates" and institutional_review.get("promotion_decision") == "promote", "Promoted institutional four-PDF visual approval metadata is incomplete")
        checks.expect(c, institutional_review.get("applies_to") == "institutional_redesign_review_PDFs", "Institutional visual approval must be limited to the redesign review PDFs")
        checks.expect(c, len(institutional_review.get("review_artifacts", [])) == 4 and len(institutional_review.get("approved_artifact_sha256", {})) == 4, "Institutional visual approval must bind exactly four PDF artifacts")
        previous = institutional_review.get("previous_visual_review", {})
        checks.expect(c, previous.get("selection") == "approve_all_four" and len(previous.get("approved_artifact_sha256", {})) == 4, "Original four-PDF institutional decision must be preserved")
        checks.expect(c, institutional_review.get("final_print_approval") is False and institutional_review.get("final_covers_books_audio_and_other_sessions_approved") is False, "Institutional visual review exceeds its scope")
    checks.expect(c, len(levels) == 10, f"expected 10 levels, found {len(levels)}")
    checks.expect(c, [l.get("code") for l in levels] == EXPECTED_CODES, "level codes do not match KG/G1–G9")
    checks.expect(c, [l.get("beninese_class") for l in levels] == EXPECTED_CLASSES, "Beninese class map changed")
    checks.expect(c, params.get("levels") == 10 and params.get("books") == 20, "level/book counts are not 10/20")
    checks.expect(c, params.get("planned_sessions") == 350, "planned session total is not 350")
    checks.expect(c, params.get("sessions_per_level") == 35, "sessions per level is not 35")
    checks.expect(c, params.get("modules_per_level") == 6, "modules per level is not 6")
    checks.expect(c, params.get("module_session_counts") == MODULE_COUNTS, "module session counts are not 6,6,6,6,6,5")
    checks.expect(c, params.get("session_duration_minutes") == 45, "session duration is not 45 minutes")
    checks.expect(c, params.get("weekly_frequency") == "Once per week", "weekly frequency is missing")
    checks.expect(c, params.get("minutes_per_level") == 1575 and params.get("planned_minutes") == 15750, "planned minute totals are wrong")
    checks.expect(c, "UCMAS" in params.get("pedagogy", "") and "no UCMAS branding" in params.get("pedagogy", ""), "method/no-branding wording is missing")
    checks.expect(c, len(document.get("mapping_gaps", [])) == 5, "mapping gap register is incomplete")
    cm2_gap = next((g for g in document.get("mapping_gaps", []) if g.get("area") == "CM2 versus MYP 1 age alignment"), {})
    checks.expect(c, "design_route_approved" in cm2_gap.get("status", "") and cm2_gap.get("official_equivalence") == "not_certified", "CM2/MYP 1 design approval and official uncertainty are not distinguished")
    checks.expect(c, sum(len(l.get("sessions", [])) for l in levels) == 350, "actual session total is not 350")
    checks.expect(c, "1:4" in params.get("soroban", ""), "soroban format is not 1:4")
    checks.expect(c, "Decimal point" in params.get("number_notation", "") and "thousands comma" in params.get("number_notation", ""), "English number notation is not fixed")
    checks.expect(c, params.get("bridge_and_entry_test") == "Outside the 35 sessions", "bridge/test is not outside the 35 sessions")


def check_sources(document, checks):
    c = "sources_and_correspondence"
    sources = {s.get("id"): s for s in document.get("sources", [])}
    checks.expect(c, len(sources) == len(document.get("sources", [])), "duplicate source IDs")
    required = {"id", "title", "authority", "year", "url", "consulted_utc", "evidence_status", "use_limit"}
    for source_id, source in sources.items():
        checks.expect(c, required <= set(source), f"source {source_id} lacks required metadata")
        checks.expect(c, source.get("consulted_utc") == "2027-01-01", f"source {source_id} has wrong consultation date")
        checks.expect(c, bool(source.get("url")), f"source {source_id} has no URL/local reference")
        checks.expect(c, source.get("evidence_status") != "certified_current_official_complete", f"source {source_id} makes an unsupported certification claim")
    for level in document.get("levels", []):
        label = f"Level {level.get('number')}"
        correspondence = level.get("correspondence", {})
        for field in ["common_notions_proposed", "benin_only_proposed", "international_only_proposed", "retained_order_proposed"]:
            checks.expect(c, isinstance(correspondence.get(field), list) and bool(correspondence[field]), f"{label} lacks {field}")
        checks.expect(c, "proposed" in correspondence.get("mapping_status", ""), f"{label} correspondence is not labelled proposed")
        checks.expect(c, "not_certified" in correspondence.get("mapping_status", "") or "age_gap" in correspondence.get("mapping_status", ""), f"{label} correspondence is not labelled uncertified")
        checks.expect(c, correspondence.get("design_route_status") == "approved_school_designed_not_certified_2027-01-01", f"{label} lacks the approved school-design route marker")
        checks.expect(c, bool(level.get("uncertainty", "").strip()), f"{label} has no uncertainty statement")
        checks.expect(c, bool(level.get("source_ids")), f"{label} has no source IDs")
        for source_id in level.get("source_ids", []):
            checks.expect(c, source_id in sources, f"{label} references missing source {source_id}")
        check_pairs(checks, c, level.get("continuity_review", [None])[0] if level.get("continuity_review") else None, f"{label} continuity review")
        if level.get("number") == 7:
            age_note = correspondence.get("age_note", "")
            checks.expect(c, "10–11" in age_note and "11–12" in age_note, "CM2/MYP 1 age gap is not explicit")
            checks.expect(c, "MYP 1" in age_note, "CM2/MYP 1 age note does not name MYP 1")


def check_sessions(document, checks):
    c = "sessions_and_bilingual_fields"
    all_ids = set()
    decimal_comma = re.compile(r"(?<!\d)\d+,\d{1,2}(?!\d)")
    space_thousands = re.compile(r"(?<!\d)\d{1,3}(?:[ \u00a0]\d{3})+(?!\d)")

    def scan_number_notation(value, path):
        if isinstance(value, dict):
            for key, child in value.items():
                scan_number_notation(child, f"{path}/{key}")
        elif isinstance(value, list):
            for index, child in enumerate(value):
                scan_number_notation(child, f"{path}/{index}")
        elif isinstance(value, str):
            checks.expect(c, not decimal_comma.search(value), f"{path} uses a decimal comma instead of a decimal point: {value}")
            checks.expect(c, not space_thousands.search(value), f"{path} uses space-separated thousands instead of a comma: {value}")

    for level in document.get("levels", []):
        label = f"Level {level.get('number')}"
        sessions = level.get("sessions", [])
        checks.expect(c, len(sessions) == 35, f"{label} does not have 35 sessions")
        checks.expect(c, [s.get("session") for s in sessions] == list(range(1, 36)), f"{label} session numbers are not 1–35")
        checks.expect(c, len(level.get("modules", [])) == 6, f"{label} does not have six modules")
        checks.expect(c, [len(m.get("session_ids", [])) for m in level.get("modules", [])] == MODULE_COUNTS, f"{label} module session counts are wrong")
        for session in sessions:
            sid = session.get("id", "?")
            checks.expect(c, sid not in all_ids, f"duplicate session ID {sid}")
            all_ids.add(sid)
            for field in ["title_en", "title_fr", "objective_en", "objective_fr"]:
                checks.expect(c, isinstance(session.get(field), str) and bool(session[field].strip()), f"{sid} lacks {field}")
            checks.expect(c, session.get("duration_minutes") == 45, f"{sid} duration is not 45")
            checks.expect(c, session.get("week") == session.get("session") and session.get("frequency") == "once_per_week", f"{sid} weekly label is wrong")
            checks.expect(c, session.get("abacus", {}).get("method") == "original_ucmas_method_no_branding", f"{sid} method identifier is wrong")
            checks.expect(c, session.get("installation_and_packup_included") is True, f"{sid} does not include installation/pack-up")
            checks.expect(c, session.get("one_main_objective") is True, f"{sid} does not declare one main objective")
            checks.expect(c, session.get("student_spread_pages") == 2 and session.get("teacher_spread_pages") == 2, f"{sid} is not a double page in both books")
            is_pilot = sid == "L05-S02"
            expected_content_status = "pilot_review_generated_simulator_verified_redesigned_visual_review_approved_print_pending" if is_pilot else "plan_only_exercises_not_generated"
            checks.expect(c, session.get("content_status") == expected_content_status, f"{sid} has an incorrect content-generation status")
            math = session.get("math", {})
            checks.expect(c, isinstance(math.get("notion_en"), str) and bool(math["notion_en"].strip()), f"{sid} lacks math notion EN")
            checks.expect(c, isinstance(math.get("notion_fr"), str) and bool(math["notion_fr"].strip()), f"{sid} lacks math notion FR")
            checks.expect(c, isinstance(math.get("new_concept"), bool), f"{sid} new_concept is not boolean")
            check_pairs(checks, c, math.get("link_to_abacus"), f"{sid} abacus/math link")
            checks.expect(c, "Decimal point" in math.get("number_notation", ""), f"{sid} lacks number notation rule")
            home = session.get("home_practice", {})
            for field in ["title_en", "title_fr", "task_en", "task_fr"]:
                checks.expect(c, isinstance(home.get(field), str) and bool(home[field].strip()), f"{sid} home practice lacks {field}")
            checks.expect(c, home.get("separation") == "home_only_not_counted_in_the_45_minutes", f"{sid} home practice is not separated")
            checks.expect(c, home.get("items_generated") is is_pilot, f"{sid} home-practice generation status is incorrect")
            if is_pilot:
                checks.expect(c, session.get("dictation", {}).get("script_status") == "generated_review_scripts_simulator_verified_not_audio", f"{sid} pilot dictation status is incorrect")
                checks.expect(c, bool(session.get("pilot_review", {}).get("artifact")), f"{sid} lacks its pilot review artifact reference")
                checks.expect(c, session.get("pilot_review", {}).get("visual_review", {}).get("decision") == "approve_visual_review" and session.get("pilot_review", {}).get("visual_review", {}).get("selection") == "approve_visual_candidates", f"{sid} must record the approved promoted-candidate visual review")
                checks.expect(c, session.get("pilot_review", {}).get("historical_visual_review", {}).get("decision") == "approve_visual_review", f"{sid} must preserve the historical pre-redesign visual approval")
                checks.expect(c, session.get("pilot_review", {}).get("final_print_review") == "PENDING", f"{sid} must keep final print review pending")
            check_pairs(checks, c, session.get("dictation", {}).get("pace"), f"{sid} dictation pace")
            check_pairs(checks, c, session.get("page_reference"), f"{sid} mirror page reference")
            for assessment_id in session.get("assessment_ids", []):
                checks.expect(c, isinstance(assessment_id, str) and bool(assessment_id), f"{sid} has invalid assessment ID")
            scan_number_notation(session, sid)
        for module in level.get("modules", []):
            module_sessions = [s for s in sessions if s.get("module") == module.get("number")]
            checks.expect(c, bool(module_sessions) and module_sessions[0].get("topic_kind") == "review", f"{label} module {module.get('number')} does not open with review")
            checks.expect(c, module.get("overview_page") is not None, f"{label} module {module.get('number')} lacks overview page")


def check_techniques(document, checks):
    c = "technique_progression"
    catalog = {t["id"]: t for t in document.get("technique_catalog", [])}
    checks.expect(c, len(catalog) == len(document.get("technique_catalog", [])), "duplicate technique IDs")
    seen = set()
    introductions = []
    for level in document.get("levels", []):
        for session in level.get("sessions", []):
            sid = session.get("id", "?")
            abacus = session.get("abacus", {})
            new = abacus.get("new_technique")
            allowed = abacus.get("techniques_allowed", [])
            checks.expect(c, bool(allowed), f"{sid} has no allowed techniques")
            checks.expect(c, len(allowed) == len(set(allowed)), f"{sid} repeats an allowed technique")
            for technique in allowed:
                checks.expect(c, technique in catalog, f"{sid} uses unknown technique {technique}")
                checks.expect(c, technique in seen or technique == new, f"{sid} uses technique {technique} before introduction")
            checks.expect(c, session.get("dictation", {}).get("allowed_techniques") == allowed, f"{sid} dictation techniques differ from abacus techniques")
            if new is not None:
                checks.expect(c, new in catalog, f"{sid} introduces unknown technique {new}")
                if new in catalog:
                    checks.expect(c, new not in seen, f"{sid} introduces {new} more than once")
                    checks.expect(c, all(p in seen for p in catalog[new]["prerequisites"]), f"{sid} introduces {new} before its prerequisites")
                    checks.expect(c, abacus.get("focus_technique") == new, f"{sid} new technique is not the focus")
                    checks.expect(c, new in allowed, f"{sid} does not allow its new technique")
                    checks.expect(c, abacus.get("catalog_prerequisites") == catalog[new]["prerequisites"], f"{sid} prerequisite metadata differs from catalog")
                    introductions.append((new, catalog[new]["order"], sid))
                seen.add(new)
            else:
                checks.expect(c, abacus.get("catalog_prerequisites") == [], f"{sid} has prerequisites without a new technique")
            checks.expect(c, abacus.get("bead_format", {}).get("upper_beads_per_rod") == 1 and abacus.get("bead_format", {}).get("lower_beads_per_rod") == 4, f"{sid} soroban is not 1:4")
            rods = abacus.get("rod_count", {})
            checks.expect(c, isinstance(rods.get("min"), int) and isinstance(rods.get("max"), int) and 1 <= rods["min"] <= rods["max"], f"{sid} has invalid rod bounds")
    checks.expect(c, len(introductions) == len(catalog), f"expected {len(catalog)} technique introductions, found {len(introductions)}")
    checks.expect(c, {x[0] for x in introductions} == set(catalog), "not every catalog technique is introduced")
    orders = [x[1] for x in introductions]
    checks.expect(c, orders == sorted(orders) and len(orders) == len(set(orders)), "technique introductions do not follow catalog order")


def check_review(document, checks):
    c = "prerequisite_and_spiral_review"
    for level in document.get("levels", []):
        label = f"Level {level.get('number')}"
        sessions = level.get("sessions", [])
        checks.expect(c, level.get("previous_level") == (level.get("number") - 1 if level.get("number") > 1 else None), f"{label} previous-level link is wrong")
        checks.expect(c, bool(level.get("continuity_review")), f"{label} lacks continuity review")
        checks.expect(c, bool(sessions) and bool(sessions[0].get("math", {}).get("review_of")), f"{label} does not open with prior review")
        for session in sessions:
            sid = session.get("id", "?")
            math = session.get("math", {})
            if math.get("new_concept"):
                checks.expect(c, bool(session.get("prerequisite_review")), f"{sid} introduces a new concept without prerequisite review")
                checks.expect(c, bool(math.get("prerequisites")), f"{sid} new concept has no declared prerequisites")
            if session.get("topic_kind") == "review":
                checks.expect(c, bool(math.get("review_of")), f"{sid} review session has no review target")
            checks.expect(c, bool(session.get("prerequisite_review")), f"{sid} has no prerequisite/review record")


def check_dictation(document, checks):
    c = "dictation_bounds"
    for level in document.get("levels", []):
        for session in level.get("sessions", []):
            sid = session.get("id", "?")
            d = session.get("dictation", {})
            terms = d.get("terms")
            digits = d.get("digits_per_term", {})
            seconds = d.get("seconds_per_term")
            checks.expect(c, isinstance(terms, int) and 1 <= terms <= 8, f"{sid} dictation terms are not bounded 1–8")
            checks.expect(c, isinstance(digits.get("min"), int) and isinstance(digits.get("max"), int) and 1 <= digits["min"] <= digits["max"] <= 12, f"{sid} has invalid digits-per-term bounds")
            checks.expect(c, isinstance(seconds, int) and 8 <= seconds <= 30, f"{sid} has invalid seconds/term")
            checks.expect(c, d.get("duration_seconds") == terms * seconds if isinstance(terms, int) and isinstance(seconds, int) else False, f"{sid} dictation duration is inconsistent")
            checks.expect(c, isinstance(d.get("duration_seconds"), int) and d["duration_seconds"] <= 600, f"{sid} dictation exceeds ten minutes")
            checks.expect(c, isinstance(d.get("number_min"), (int, float)) and d["number_min"] >= 0, f"{sid} has invalid minimum number")
            checks.expect(c, isinstance(d.get("number_max"), (int, float)) and d["number_max"] >= d["number_min"], f"{sid} has invalid maximum number")
            checks.expect(c, d.get("number_max") <= session.get("abacus", {}).get("number_bounds", {}).get("max", -1), f"{sid} dictation exceeds session number bound")
            checks.expect(c, d.get("decimal_places_max") == session.get("abacus", {}).get("number_bounds", {}).get("decimal_places_max"), f"{sid} decimal bound differs from abacus bound")
            rods = d.get("rod_count", {})
            checks.expect(c, rods == session.get("abacus", {}).get("rod_count"), f"{sid} dictation rods differ from abacus rods")
            expected_script_status = "generated_review_scripts_simulator_verified_not_audio" if sid == "L05-S02" else "not_generated_simulator_required"
            checks.expect(c, d.get("script_status") == expected_script_status, f"{sid} dictation script status is incorrect")


def check_assessments(document, checks):
    c = "assessments"
    all_assessment_ids = set()
    for level in document.get("levels", []):
        label = f"Level {level.get('number')}"
        sessions = level.get("sessions", [])
        by_id = {s["id"]: s for s in sessions}
        assessments = level.get("assessments", [])
        counts = {kind: sum(a.get("type") == kind for a in assessments) for kind in ["module", "mini_check", "final"]}
        checks.expect(c, counts == {"module": 6, "mini_check": 6, "final": 1}, f"{label} assessment counts are {counts}")
        checks.expect(c, len(assessments) == 13, f"{label} does not have 13 assessment placements")
        for assessment in assessments:
            aid = assessment.get("id", "?")
            checks.expect(c, aid not in all_assessment_ids, f"duplicate assessment ID {aid}")
            all_assessment_ids.add(aid)
            sid = assessment.get("session_id")
            checks.expect(c, sid in by_id, f"{aid} references missing session {sid}")
            if sid not in by_id:
                continue
            session = by_id[sid]
            checks.expect(c, aid in session.get("assessment_ids", []), f"{aid} is not referenced by its session")
            checks.expect(c, assessment.get("outside_35_sessions") is False, f"{aid} is incorrectly outside the 35 sessions")
            checks.expect(c, assessment.get("within_45_minutes") is True, f"{aid} is not embedded in a session")
            checks.expect(c, assessment.get("max_points", 0) > 0, f"{aid} has no positive point value")
            checks.expect(c, assessment.get("student_book") == "integrated_not_separate", f"{aid} is not integrated")
            checks.expect(c, assessment.get("method") == "original_ucmas_method_no_branding", f"{aid} method identifier is wrong")
            checks.expect(c, assessment.get("rubric_status") == "planned_not_generated" and assessment.get("answer_key_status") == "planned_not_generated", f"{aid} incorrectly claims a rubric/key")
            checks.expect(c, bool(assessment.get("covers_session_ids")), f"{aid} has no coverage sessions")
            checks.expect(c, all(x in by_id for x in assessment.get("covers_session_ids", [])), f"{aid} coverage references a missing session")
            checks.expect(c, bool(assessment.get("math_coverage")), f"{aid} has no mathematics coverage")
            checks.expect(c, bool(assessment.get("technique_coverage")), f"{aid} has no technique coverage")
            check_pairs(checks, c, {"en": assessment.get("title_en", ""), "fr": assessment.get("title_fr", "")}, f"{aid} title")
            page = assessment.get("student_page")
            checks.expect(c, page == assessment.get("teacher_page"), f"{aid} student/teacher answer page differs")
            checks.expect(c, page in session.get("pages", {}).get("student", []), f"{aid} page is outside its session spread")
            if assessment.get("type") == "mini_check":
                checks.expect(c, page == session["pages"]["student"][0], f"{aid} mini-check is not on the first page of its embedded spread")
                checks.expect(c, session.get("module") == assessment.get("module"), f"{aid} mini-check module mismatch")
                checks.expect(c, session.get("module_session") == 3, f"{aid} mini-check is not at module midpoint")
                checks.expect(c, sid in assessment["covers_session_ids"], f"{aid} does not cover its own session")
            else:
                checks.expect(c, page == session["pages"]["student"][1], f"{aid} assessment is not on the second page of its spread")
            if assessment.get("type") == "module":
                module = next(m for m in level["modules"] if m["number"] == assessment.get("module"))
                # Module 6 has a separate final-review session after its module check.
                expected_coverage = module["session_ids"][:-1] if module.get("final_session_id") else module["session_ids"]
                checks.expect(c, sid == module.get("assessment_session_id"), f"{aid} is not at the end of its instructional module")
                checks.expect(c, set(assessment["covers_session_ids"]) == set(expected_coverage), f"{aid} does not cover the whole instructional module")
                checks.expect(c, session.get("session_kind") == "module_assessment", f"{aid} session kind is wrong")
            elif assessment.get("type") == "final":
                checks.expect(c, sid == "L%02d-S35" % level["number"], f"{aid} is not in session 35")
                checks.expect(c, set(assessment["covers_session_ids"]) == set(by_id), f"{aid} does not cover all 35 sessions")
                checks.expect(c, session.get("session_kind") == "final_review", f"{aid} final session kind is wrong")
        # Every mini-check must be embedded in an existing session, never an extra one.
        mini_sessions = [a["session_id"] for a in assessments if a["type"] == "mini_check"]
        checks.expect(c, len(mini_sessions) == len(set(mini_sessions)) == 6, f"{label} mini-checks are not six distinct existing sessions")


def check_pages(document, checks):
    c = "page_budget_and_mirror"
    for level in document.get("levels", []):
        label = f"Level {level.get('number')}"
        budget = level.get("page_budget", {})
        total = budget.get("total_pages")
        breakdown = budget.get("breakdown", {})
        checks.expect(c, isinstance(total, int) and total > 0 and total % 4 == 0, f"{label} page budget is not a positive multiple of four")
        checks.expect(c, budget.get("student_pages") == total and budget.get("teacher_pages") == total, f"{label} student/teacher budgets differ")
        checks.expect(c, sum(breakdown.values()) == total, f"{label} page breakdown does not sum to total")
        checks.expect(c, breakdown.get("session_spreads") == 70 and budget.get("session_pages_per_book") == 70, f"{label} does not allocate 70 session pages")
        checks.expect(c, budget.get("cover_pages_excluded") is True and budget.get("bleed_mm") == 3, f"{label} cover/bleed parameters are wrong")
        checks.expect(c, budget.get("front_matter_pages") == [1, 4], f"{label} front matter pages are wrong")
        checks.expect(c, budget.get("bridge_entry_test_pages") == [5, 8], f"{label} bridge/test pages are wrong")
        bridge = level.get("bridge", {})
        checks.expect(c, bridge.get("outside_35_sessions") is True and bridge.get("module_passerelle_pages") == [5, 6], f"{label} bridge module is not outside sessions")
        checks.expect(c, bridge.get("entry_test", {}).get("outside_35_sessions") is True and bridge.get("entry_test", {}).get("pages") == [7, 8], f"{label} entry test is not outside sessions")
        checks.expect(c, bridge.get("entry_test", {}).get("items_generated") is False, f"{label} entry test claims generated items")
        bands = bridge.get("entry_test", {}).get("placement_bands", [])
        checks.expect(c, len(bands) == 3 and all(is_pair(b.get("action")) for b in bands), f"{label} placement bands are incomplete")
        sessions = level.get("sessions", [])
        modules = level.get("modules", [])
        # Recompute the exact layout independently of the generator's page fields.
        page = 9
        occupied = set(range(1, 9))
        for module in modules:
            checks.expect(c, module.get("overview_page") == page, f"{label} module {module.get('number')} overview page is wrong")
            occupied.add(page)
            page += 1
            module_sessions = [s for s in sessions if s.get("module") == module.get("number")]
            for session in module_sessions:
                expected = [page, page + 1]
                checks.expect(c, session.get("pages", {}).get("student") == expected, f"{session.get('id')} student page range is wrong")
                checks.expect(c, session.get("pages", {}).get("teacher") == expected, f"{session.get('id')} teacher page range is wrong")
                checks.expect(c, not occupied.intersection(expected), f"{session.get('id')} overlaps another page region")
                occupied.update(expected)
                page += 2
        glossary_start = page
        page += 4
        supplement_start = page
        supplement = breakdown.get("supplement", 0)
        page += supplement
        checks.expect(c, budget.get("glossary_pages") == [glossary_start, glossary_start + 3], f"{label} glossary pages are wrong")
        checks.expect(c, budget.get("supplement_pages") == [supplement_start, supplement_start + supplement - 1], f"{label} supplement pages are wrong")
        checks.expect(c, page - 1 == total, f"{label} computed final page does not equal budget")
        for session in sessions:
            reference = session.get("page_reference", {})
            checks.expect(c, str(session["pages"]["student"][0]) in reference.get("en", "") and str(session["pages"]["student"][1]) in reference.get("en", ""), f"{session.get('id')} EN mirror reference lacks pages")
            checks.expect(c, str(session["pages"]["student"][0]) in reference.get("fr", "") and str(session["pages"]["student"][1]) in reference.get("fr", ""), f"{session.get('id')} FR mirror reference lacks pages")


def check_promotion_artifacts(document, checks):
    """Verify the promoted bytes and the preserved pre-promotion history."""
    c = "global_structure"
    edition = BASE.parent
    review = document.get("subsequent_approvals", {}).get("institutional_redesign_visual_review", {})
    current = review.get("approved_artifact_sha256", {})
    previous = review.get("previous_visual_review", {}).get("approved_artifact_sha256", {})
    checks.expect(c, review.get("selection") == "approve_visual_candidates" and review.get("promotion_decision") == "promote", "Current approval must identify the candidate approval and promotion")
    checks.expect(c, set(current) == set(previous) and len(current) == 4, "Current and previous approvals must name the same four artifacts")
    for relative, current_hash in current.items():
        name = Path(relative).name
        current_path = edition / relative
        candidate_path = edition / "review" / "candidates" / name
        original_path = edition / "review" / "history" / "pre-promotion" / name
        checks.expect(c, current_path.is_file() and hashlib.sha256(current_path.read_bytes()).hexdigest() == current_hash, f"Promoted PDF does not match its current approved hash: {relative}")
        checks.expect(c, candidate_path.is_file() and hashlib.sha256(candidate_path.read_bytes()).hexdigest() == current_hash, f"Candidate copy does not match the promoted PDF: {name}")
        previous_hash = previous.get(relative)
        checks.expect(c, isinstance(previous_hash, str) and previous_hash != current_hash, f"Previous and promoted hashes must be distinct: {name}")
        checks.expect(c, original_path.is_file() and hashlib.sha256(original_path.read_bytes()).hexdigest() == previous_hash, f"Original-byte history does not match its preserved hash: {name}")
    report_path = edition / "review" / "candidates" / "candidate-review.json"
    checks.expect(c, report_path.is_file(), "Candidate review report is missing")
    if report_path.is_file():
        report = json.loads(report_path.read_text(encoding="utf-8"))
        original = report.get("original_visual_approval", {})
        promoted = report.get("promoted_candidate_approval", {})
        checks.expect(c, report.get("status") == "APPROVED_AND_PROMOTED_FINAL_PRINT_PENDING", "Candidate report must record the completed promotion")
        checks.expect(c, original.get("selection") == "approve_all_four" and original.get("approved_artifact_sha256") == previous, "Candidate report must preserve the original decision and hashes separately")
        checks.expect(c, promoted.get("selection") == "approve_visual_candidates" and promoted.get("promotion_decision") == "promote" and promoted.get("approved_artifact_sha256") == current, "Candidate report must record the current approval and promotion")
        records = report.get("candidates", [])
        checks.expect(c, len(records) == 4 and all(record.get("promotion_status") == "PROMOTED" for record in records), "Candidate report must mark exactly four promoted artifacts")


def main():
    document = json.loads((BASE / "progression.json").read_text(encoding="utf-8"))
    checks = Checks()
    check_global(document, checks)
    check_sources(document, checks)
    check_sessions(document, checks)
    check_techniques(document, checks)
    check_review(document, checks)
    check_dictation(document, checks)
    check_assessments(document, checks)
    check_pages(document, checks)
    check_promotion_artifacts(document, checks)
    check_results = checks.report()
    failed = [c for c in check_results if c["status"] == "FAIL"]
    progression_approved = document.get("status") == "APPROVED_STRUCTURAL_DRAFT" and document.get("approval", {}).get("user_approved") is True
    maquette_approved = document.get("subsequent_approvals", {}).get("gate_3_maquette_and_glossary", {}).get("user_approved") is True
    mapping_route_approved = document.get("subsequent_approvals", {}).get("curriculum_mapping_school_designed_route", {}).get("user_approved") is True
    gate4_approved = document.get("subsequent_approvals", {}).get("ce2_pilot_gate_4", {}).get("user_approved") is True
    visual_review_approved = document.get("subsequent_approvals", {}).get("pilot_rendered_visual_review", {}).get("user_approved") is True
    redesigned_review_approved = document.get("subsequent_approvals", {}).get("pilot_redesigned_visual_review", {}).get("user_approved") is True
    institutional_review_approved = document.get("subsequent_approvals", {}).get("institutional_redesign_visual_review", {}).get("user_approved") is True
    report = {
        "schema_version": "1.0",
        "document": "progression.json",
        "validated_utc": "2027-01-01",
        "structural_status": "PASS" if not failed else "FAIL",
        "summary": {
            "checks": len(check_results),
            "passed": len(check_results) - len(failed),
            "failed": len(failed),
            "levels": len(document.get("levels", [])),
            "sessions": sum(len(l.get("sessions", [])) for l in document.get("levels", [])),
            "assessments": sum(len(l.get("assessments", [])) for l in document.get("levels", [])),
        },
        "checks": check_results,
        "pending_external_gates": [
            {"gate": "user_progression_approval", "status": "APPROVED_2027-01-01" if progression_approved else "PENDING"},
            {"gate": "glossary_and_maquette", "status": "APPROVED_2027-01-01" if maquette_approved else "PENDING"},
            {"gate": "school_designed_mapping_route", "status": "APPROVED_2027-01-01" if mapping_route_approved else "PENDING"},
            {"gate": "CM2_MYP1_age_gap_resolution", "status": "APPROVED_AS_SCHOOL_DESIGN_2027-01-01" if mapping_route_approved else "PENDING"},
            {"gate": "current_official_curriculum_certification", "status": "PENDING"},
            {"gate": "CM2_MYP1_official_age_equivalence", "status": "PENDING"},
            {"gate": "ce2_pilot_and_gate_4_approval", "status": "APPROVED_L05_S02_REVIEW_ONLY_2027-01-01" if gate4_approved else "PENDING"},
            {"gate": "exercise_dictation_simulator_and_answer_keys", "status": "L05_S02_REVIEW_GENERATED_VALIDATION_IN_PILOT_REPORT" if gate4_approved else "PENDING"},
            {"gate": "L05_S02_pre_redesign_rendered_visual_review", "status": "HISTORICAL_APPROVAL_2027-01-01" if visual_review_approved else "PENDING"},
            {"gate": "L05_S02_promoted_candidate_rendered_visual_review", "status": "APPROVED_AND_PROMOTED_2027-01-01_VISUAL_ONLY" if redesigned_review_approved else "PENDING"},
            {"gate": "institutional_redesign_four_promoted_candidate_PDFs", "status": "APPROVED_AND_PROMOTED_2027-01-01_VISUAL_ONLY" if institutional_review_approved else "PENDING"},
            {"gate": "original_institutional_approve_all_four_decision", "status": "PRESERVED_AS_SUPERSEDED_HISTORY" if institutional_review_approved else "PENDING"},
            {"gate": "final_print_PDF_review", "status": "PENDING"},
            {"gate": "grayscale_crop_bleed_and_final_print_certification", "status": "PENDING"},
            {"gate": "maquette_final_print_and_PDF_review", "status": "PENDING"},
            {"gate": "other_CE2_sessions_final_books_covers_and_audio", "status": "NOT_AUTHORIZED_OR_NOT_GENERATED"},
        ],
        "note": "PASS covers structural checks, artifact-byte history, and recorded design approvals only. It does not certify official curriculum alignment, final print quality, other generated content, final books/covers, audio, or print readiness. The separate pilot report covers L05-S02 only; the historical pre-redesign approval, original approve_all_four decision, and current promoted-candidate approval remain separate.",
    }
    (BASE / "progression-validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Gate 2 progression validation",
        "",
        f"**Structural status: {report['structural_status']}**",
        "",
        "This report validates the draft structure and the preserved promotion byte history only. It does not certify curriculum alignment, other generated content, final print quality, or print readiness. The separate pilot report covers L05-S02; the historical pre-redesign approval, original approve_all_four decision, and current promoted-candidate approval are separate decisions.",
        "",
        "| Check | Status | Errors |",
        "|---|---|---|",
    ]
    for result in check_results:
        lines.append(f"| {result['check']} | {result['status']} | {result['error_count']} |")
    lines += ["", "## Failure details", ""]
    for result in check_results:
        if result["errors"]:
            lines += [f"### {result['check']}", ""]
            lines += [f"- {error}" for error in result["errors"]]
            lines.append("")
    if not failed:
        lines += ["No structural errors found.", ""]
    lines += [
        "## Gate 2 decision and remaining external gates",
        "",
        f"- [{'x' if progression_approved else ' '}] User progression approval{' — approved 2027-01-01 for Gate 3 structural development' if progression_approved else ''}",
        f"- [{'x' if maquette_approved else ' '}] Glossary and maquette{' — approved and locked 2027-01-01; the maquette final print/PDF review remains separate' if maquette_approved else ''}",
        f"- [{'x' if mapping_route_approved else ' '}] Disclosed school-designed mapping route{' — approved 2027-01-01; not an official curriculum certification' if mapping_route_approved else ''}",
        f"- [{'x' if mapping_route_approved else ' '}] CM2/MYP 1 design treatment{' — CM2 primary; MYP optional challenge only; official age/content equivalence remains uncertified' if mapping_route_approved else ''}",
        "- [ ] Current official curriculum certification and official CM2/MYP 1 age/content equivalence",
        f"- [{'x' if gate4_approved else ' '}] CE2/Gate 4 approval{' — L05-S02 review content only; other 34 CE2 sessions remain unauthorized' if gate4_approved else ' before generated content'}",
        f"- [{'x' if gate4_approved else ' '}] L05-S02 exercise/dictation simulator and answer keys{' — see pilot/ce2-pilot-validation.json; final print review remains separate' if gate4_approved else ''}",
        f"- [{'x' if visual_review_approved else ' '}] L05-S02 pre-redesign rendered visual review{' — historical approval 2027-01-01' if visual_review_approved else ''}",
        f"- [{'x' if redesigned_review_approved else ' '}] L05-S02 promoted-candidate rendered visual review{' — approved 2027-01-01 with approve_visual_candidates and promote' if redesigned_review_approved else ' — pending'}; final print remains pending",
        f"- [{'x' if institutional_review_approved else ' '}] Institutional redesign visual review of all four promoted candidate PDFs{' — approved 2027-01-01 for the exact current PDF hashes' if institutional_review_approved else ' — pending'}",
        f"- [{'x' if institutional_review_approved else ' '}] Previous original institutional approve_all_four decision{' — preserved in previous_visual_review and superseded by the promoted-candidate approval' if institutional_review_approved else ' — metadata missing'}",
        "- [ ] Final grayscale, crop/bleed, print/PDF review, and the maquette's own final print/PDF review",
        "- [ ] Other CE2 sessions, final books/covers, audio, and print-ready PDFs",
        "",
        "Gate 2, Gate 3, mapping-route, narrow L05-S02 Gate 4, the historical pre-redesign rendered-visual approval, and the institutional redesign visual approval do not close the official-certification, other-content, final-book/cover, audio, final-print, grayscale/crop/bleed, or maquette final-print/PDF gates.",
        "",
    ]
    (BASE / "progression-validation.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(report["summary"], ensure_ascii=False))
    print("Structural status:", report["structural_status"])
    for result in failed:
        print("FAIL", result["check"], result["error_count"])
        for error in result["errors"][:10]:
            print("  -", error)
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
