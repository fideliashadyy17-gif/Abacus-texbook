#!/usr/bin/env python3
"""Create the curriculum-mapping decision record from the approved plan.

The report does not certify an official alignment or generate content.  It records
the separate, narrow L05-S02 Gate 4 review approval without expanding its scope.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROGRESSION = ROOT / "edition-2027-2028/commun/progression.json"
OUT_MD = ROOT / ".audit/curriculum-mapping-review.md"
OUT_JSON = ROOT / ".audit/curriculum-mapping-review.json"
DATE = "2027-01-01"

EVIDENCE = [
    {
        "id": "BENIN_LAW_2003_17",
        "title": "Loi n° 2003-17 du 11 novembre 2003 portant Orientation de l’Éducation Nationale en République du Bénin",
        "authority": "République du Bénin",
        "year": "2003",
        "url": "https://sgg.gouv.bj/doc/loi-2003-17/download",
        "consulted_utc": DATE,
        "evidence_status": "fetched_official_legal_structure",
        "finding": "Article 24 confirms a six-year primary sequence: CI, CP, CE1, CE2, CM1, CM2. Articles 16–17 assign programme content to the minister; the law does not supply a year-by-year mathematics sequence.",
        "use_limit": "Structure only; not mathematics content certification.",
    },
    {
        "id": "MEMP_PUBLICATIONS_2026",
        "title": "Publications officielles and Projets & Programmes",
        "authority": "Ministère des Enseignements Maternel et Primaire, Bénin",
        "year": "2026 portal consultation",
        "url": "https://memp.gouv.bj/documentation/publications",
        "consulted_utc": DATE,
        "evidence_status": "fetched_official_portal_no_complete_maths_programme",
        "finding": "The publications page listed a CONFEMEN call, a 2025 sector-review memo, and a 2026 educational-resources dissemination plan; the projects page said no projects were available. No complete current year-by-year mathematics programme was found there.",
        "use_limit": "Evidence of an access limitation, not proof that no curriculum exists elsewhere.",
    },
    {
        "id": "BENIN_INFRE_OUTILS_2018",
        "title": "Outils d’apprentissage — CI à CM2",
        "authority": "INFRE / GIZ / MEMP",
        "year": "2017–2018 versions",
        "url": "https://infre-benin.org/outils-apprentissage.html",
        "consulted_utc": DATE,
        "evidence_status": "fetched_official_hosted_historical_teacher_tools",
        "finding": "The collection contains adaptable mathematics activities and explicitly asks teachers to adapt them to learners and the programme. It is not a current complete programme and its exercises must not be copied.",
        "use_limit": "Historical/contextual notions and routines only.",
    },
    {
        "id": "NCERT_CLASS4_2025",
        "title": "Maths Mela — Textbook of Mathematics for Grade 4",
        "authority": "NCERT",
        "year": "First edition March 2025; search excerpt shows reprint 2026–27",
        "url": "https://ncert.nic.in/textbook/pdf/demm1ps.pdf",
        "consulted_utc": DATE,
        "evidence_status": "official_search_excerpt_full_pdf_fetch_failed",
        "finding": "The official search excerpt describes whole numbers and operations, fractions, shapes and spatial relationships, measurement, and data handling. Its table of contents visibly includes Chapter 13 The Transport Museum and Chapter 14 Data Handling; other chapter titles were not reliably established from the accessible excerpt.",
        "use_limit": "Broad notions only. Direct PDF and index fetches returned HTTP 500; no CE2 equivalence or copying is claimed.",
    },
    {
        "id": "IB_MYP_BRIEF_2020",
        "title": "Middle Years Programme Subject Brief — Mathematics (from 2020, first assessment 2022)",
        "authority": "International Baccalaureate",
        "year": "2020 framework; consulted 2027-01-01",
        "url": "https://www.ibo.org/globalassets/new-structure/brochures-and-infographics/pdfs/myp-brief-mathematics-en.pdf",
        "consulted_utc": DATE,
        "evidence_status": "fetched_official_framework_not_year_content",
        "finding": "The brief states MYP ages 11–16, four mathematics branches, Standard and Extended pathways, and at least 50 hours per subject area per year. It points to resource-centre/store guides and does not provide a public year-by-year topic sequence.",
        "use_limit": "Framework only; no MYP 1–4 content mapping or accreditation claim.",
    },
    {
        "id": "IB_MYP_OVERVIEW",
        "title": "Middle Years Programme overview",
        "authority": "International Baccalaureate",
        "year": "current page consulted 2027-01-01",
        "url": "https://www.ibo.org/programmes/middle-years-programme/",
        "consulted_utc": DATE,
        "evidence_status": "fetched_official_overview",
        "finding": "The official overview states ages 11–16 and five-year or abbreviated formats. It does not independently confirm the specification’s specific MYP 1 age statement of 11–12 or supply year-specific mathematics content.",
        "use_limit": "Official CM2/MYP 1 age/content equivalence remains uncertified; the approved school-design treatment is separate.",
    },
    {
        "id": "BENIN_DECREE_2020_323",
        "title": "Décret n° 2020-323 du 24 juin 2020 portant attributions, organisation et fonctionnement du MEMP",
        "authority": "République du Bénin",
        "year": "2020",
        "url": "https://sgg.gouv.bj/doc/decret-2020-323/download",
        "consulted_utc": DATE,
        "evidence_status": "fetched_official_legal_framework",
        "finding": "Articles 3, 7 and 9 assign programme development, follow-up and certification to the ministry and competent structures. The decree does not supply a complete current year-by-year mathematics programme or certify this school's route.",
        "use_limit": "Legal/institutional context only; not evidence that certification has occurred.",
    },
    {
        "id": "BENIN_INFRE_REPERTOIRE",
        "title": "Répertoire des ressources téléchargeables",
        "authority": "INFRE Bénin",
        "year": "catalogue consulted 2027-01-01",
        "url": "https://www.infre-benin.org/repertoire-download.html",
        "consulted_utc": DATE,
        "evidence_status": "fetched_official_hosted_resource_catalogue",
        "finding": "The catalogue lists historical manuals, studies, evaluations and resources, including CI/CP materials and a Programme EM revision. No complete current official year-by-year primary mathematics programme was established from the catalogue.",
        "use_limit": "Resource leads only; individual documents must be checked for date, level and completeness before use.",
    },
    {
        "id": "SEED_ONG_PROGRAMME_UNOFFICIAL",
        "title": "Programme Scolaire du CI au CM2",
        "authority": "SEED-ONG (third party)",
        "year": "current page consulted 2027-01-01",
        "url": "https://www.secourseducatif.com/programme-scolaire",
        "consulted_utc": DATE,
        "evidence_status": "fetched_unofficial_aggregator_not_certification",
        "finding": "The page presents a six-level, five-discipline, three-trimester support reference. It is not an official ministry programme or a certification of this collection.",
        "use_limit": "Excluded as authoritative certification evidence; no content or equivalence is inferred from it.",
    },
]


def esc(value) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def main():
    document = json.loads(PROGRESSION.read_text(encoding="utf-8"))
    route_approval = document.get("subsequent_approvals", {}).get("curriculum_mapping_school_designed_route", {})
    route_approved = route_approval.get("user_approved") is True
    gate4_approval = document.get("subsequent_approvals", {}).get("ce2_pilot_gate_4", {})
    gate4_approved = gate4_approval.get("user_approved") is True
    visual_review_approval = document.get("subsequent_approvals", {}).get("pilot_rendered_visual_review", {})
    visual_review_approved = visual_review_approval.get("user_approved") is True
    levels = []
    for level in document["levels"]:
        correspondence = level["correspondence"]
        levels.append({
            "level": level["number"],
            "code": level["code"],
            "beninese_class": level["beninese_class"],
            "grade": level["grade"],
            "mapping_status": correspondence.get("mapping_status"),
            "common_notions_proposed": correspondence.get("common_notions_proposed", []),
            "benin_only_proposed": correspondence.get("benin_only_proposed", []),
            "international_only_proposed": correspondence.get("international_only_proposed", []),
            "retained_order_proposed": correspondence.get("retained_order_proposed", []),
            "age_note": correspondence.get("age_note", ""),
            "uncertainty": level.get("uncertainty", ""),
            "certification": "SCHOOL DESIGN APPROVED; OFFICIAL EQUIVALENCE NOT CERTIFIED" if route_approved else "NOT_CERTIFIED",
        })
    alignment_levels = [
        {
            "level": level["level"],
            "code": level["code"],
            "beninese_class": level["beninese_class"],
            "grade": level["grade"],
            "mapping_status": level["mapping_status"],
            "official_program_alignment": "not_certified",
            "official_curriculum_certification": False,
        }
        for level in levels
    ]
    report = {
        "schema_version": "1.0",
        "date": DATE,
        "status": "MAPPING_ROUTE_AND_L05_S02_GATE_4_REVIEW_APPROVED_FINAL_REVIEW_PENDING" if route_approved and gate4_approved else "MAPPING_ROUTE_APPROVED_CE2_GATE_4_PENDING" if route_approved else "BLOCKING_CONTENT_GENERATION_PENDING_USER_DECISION",
        "scope": "Decision record plus the separately approved L05-S02 review package. Gate 2, Gate 3, the school-designed route, and Gate 4 do not certify official curriculum alignment. Only L05-S02 review exercises, dictation, answer keys/rubrics, and teacher scripts are generated; the two pilot PDFs have rendered-visual approval, while final print, the maquette's own visual/print review, other sessions, and final deliverables remain separate.",
        "mapping_route_approval": route_approval,
        "gate_4_approval": gate4_approval,
        "pilot_visual_review_approval": visual_review_approval,
        "evidence": EVIDENCE,
        "official_program_alignment": {
            "requested_decision_id": "certify_alignment",
            "status": "NOT_CERTIFIED_EVIDENCE_INCOMPLETE",
            "official_curriculum_certification": False,
            "government_certification": False,
            "international_equivalence": "not_certified",
            "certification_authority": "not_established",
            "user_certification_decision_recorded": False,
            "scope": "Requested certification of alignment to the official Beninese year-by-year mathematics programme. This register records the requested scope only; it does not record approval or certification.",
            "planning_structure": "10 levels × 35 sessions = 350 planned sessions; only the L05-S02 review package is generated. The law confirms the six primary classes CI–CP–CE1–CE2–CM1–CM2, but not this collection's content alignment.",
            "levels": alignment_levels,
            "evidence_gaps": [
                "No complete current official Beninese year-by-year mathematics programme was established from the sources consulted.",
                "Exact official level, notion, order and session reconciliation remains incomplete for every level.",
                "NCERT/CBSE, Oxford and IB MYP correspondences require separate authoritative sources and scope checks.",
                "School-designed route approvals, visual approvals and third-party pages are not government certification.",
            ],
            "required_before_certification": [
                "Obtain the authoritative complete current programme with edition/date and all required class coverage.",
                "Reconcile each level and session against that programme and record exact source references.",
                "Obtain the relevant competent-authority decision if governmental certification is claimed.",
                "Verify each international correspondence independently; do not infer it from the Beninese route.",
            ],
        },
        "levels": levels,
        "cm2_myp1": {
            "status": "DESIGN_ROUTE_APPROVED_OFFICIAL_EQUIVALENCE_NOT_CERTIFIED" if route_approved else "OPEN",
            "user_specification": "The project specification describes CM2 as approximately 10–11 years and MYP 1 as ages 11–12; these planning ages are not independent evidence of either curriculum’s placement.",
            "official_public_evidence": "Retrieved IB pages confirm the overall 11–16 MYP band and framework, but not the specific MYP 1 age statement or year-by-year content.",
            "design_decision": "CM2 remains the primary Beninese class; MYP strands are optional challenge/enrichment only; no MYP 1 content or accreditation is claimed; entry test and teacher review govern placement; no standard is silently lowered.",
            "official_equivalence": "not_certified",
        },
        "decision_options": [
            {
                "id": "disclosed_school_designed_route",
                "selected": route_approved,
                "label": "Approve a disclosed school-designed route",
                "meaning": "Use the proposed notions/order as an original Oak/AICB school-specific sequence informed by the disclosed public sources, explicitly marked not certified. This is not an official programme alignment and no protected text or exercise is copied.",
            },
            {
                "id": "hold",
                "label": "Hold content generation",
                "meaning": "Hold all content generation, including any future sessions, until further direction; keep all current uncertainties pending.",
            },
            {
                "id": "revise",
                "label": "Revise the mapping first",
                "meaning": "Specify the level(s), notions, order, or CM2/MYP treatment to change before any content generation.",
            },
        ],
        "recommended_option": "disclosed_school_designed_route",
        "recommendation_reason": "The specification permits best public sources when official documents are unavailable, provided uncertainty is disclosed and nothing is copied or presented as certified. The user selected this route on 2027-01-01." if route_approved else "The specification permits best public sources when official documents are unavailable, provided uncertainty is disclosed and nothing is copied or presented as certified. The user must still explicitly approve this route.",
        "next_step": (
            "Complete final print/PDF review and the maquette's own visual/print review. The L05-S02 rendered visual review is approved only for its two PDFs; other sessions, final books/covers, audio, and print-ready PDFs require separate approval, and official curriculum certification remains pending."
            if route_approved and gate4_approved and visual_review_approved
            else "Present the L05-S02 student and teacher review PDFs for rendered visual review; other sessions, final books/covers, audio, and print-ready PDFs require separate approval, and official curriculum certification remains pending."
            if route_approved and gate4_approved
            else "Obtain CE2 pilot/Gate 4 approval before generating pilot content; official curriculum certification and final visual/print review remain pending."
            if route_approved
            else "Wait for explicit user decision before updating certification statuses or generating pilot content."
        ),
    }
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Curriculum mapping review — school-designed route recorded",
        "",
        f"**Status:** `{report['status']}` — {DATE}",
        "",
        f"Gate 2 structural approval, Gate 3 maquette/glossary approval, the disclosed school-designed mapping route, and the narrow L05-S02 CE2/Gate 4 review-content approval do **not** certify official curriculum alignment. {'The separate L05-S02 rendered visual review approval covers only the two pilot review PDFs.' if visual_review_approved else 'The L05-S02 rendered visual review is pending.'} Only L05-S02 review exercises, dictation, answer keys/rubrics, and teacher scripts have been generated; other sessions and final deliverables remain separate.",
        "",
        "## Evidence register",
        "",
        "All sources were consulted on 2027-01-01. Broad notions/objectives only are recorded; no source text or exercise is reproduced.",
        "",
        "| ID | Title / authority / year | Evidence and finding | Use limit | Link |",
        "|---|---|---|---|---|",
    ]
    for source in EVIDENCE:
        lines.append(f"| {source['id']} | {esc(source['title'])} — {esc(source['authority'])} — {esc(source['year'])} | `{source['evidence_status']}`. {esc(source['finding'])} | {esc(source['use_limit'])} | [source]({source['url']}) |")
    lines += [
        "",
        "### Search-result citations",
        "",
        "The following numeric citations reproduce the relevant search-tool results; direct fetch limitations are stated above.",
        "",
        "- Benin legal structure: [1](https://sgg.gouv.bj/doc/loi-2003-17/download)",
        "- NCERT Grade 4 official search excerpt: [1](https://ncert.nic.in/textbook/pdf/demm1ps.pdf)",
        "- IB Mathematics subject brief: [2](https://www.ibo.org/globalassets/new-structure/brochures-and-infographics/pdfs/myp-brief-mathematics-en.pdf)",
        "- IB MYP overview: [4](https://www.ibo.org/programmes/middle-years-programme/)",
        "- INFRE teacher-tools collection: [1](https://infre-benin.org/outils-apprentissage.html)",
        "",
        "## Official-program alignment register — `certify_alignment` not certified",
        "",
        "**Status:** `NOT_CERTIFIED_EVIDENCE_INCOMPLETE`. The requested scope is recorded, but no explicit `certify_alignment` approval is present in the available decision record. `official_curriculum_certification` remains `false`; governmental certification and international equivalence are not established.",
        "",
        "The plan has 10 levels × 35 sessions = 350 planned sessions; only the L05-S02 review package is generated. The law confirms CI–CP–CE1–CE2–CM1–CM2 as the six primary classes, not the content alignment of this collection.",
        "",
        "| Level | Code | Beninese anchor / grade | Mapping status | Official alignment |",
        "|---|---|---|---|---|",
    ]
    for level in alignment_levels:
        lines.append(f"| {level['level']} | {esc(level['code'])} | {esc(level['beninese_class'])} / {esc(level['grade'])} | {esc(level['mapping_status'])} | `not_certified` |")
    lines += [
        "",
        "**Evidence gaps:** no complete current official Beninese year-by-year mathematics programme was established; exact level/session reconciliation is incomplete; NCERT/CBSE, Oxford and IB MYP correspondences require separate authoritative sources. School-designed route approvals, visual approvals and third-party pages are not government certification.",
        "",
        "Before certification, obtain the authoritative programme with edition/date and complete class coverage, reconcile every level/session against it, and obtain the relevant competent-authority decision for any governmental claim.",
        "",
        "## Per-level correspondence — approved school design, not certified equivalences",
        "",
        "The user approved the proposed notions/order for the disclosed school-designed route on 2027-01-01. The table does not turn them into official programme content.",
        "",
        "| Level | Beninese anchor / grade | Common notions proposed | Benin-only / local proposed | International reference proposed | Retained order proposed | Certification |",
        "|---|---|---|---|---|---|---|",
    ]
    for level in levels:
        lines.append("| {level} {code} | {beninese_class} / {grade} | {common} | {benin} | {international} | {order} | {certification} |".format(
            level=level["level"], code=level["code"], beninese_class=esc(level["beninese_class"]), grade=esc(level["grade"]),
            common=esc("; ".join(level["common_notions_proposed"])),
            benin=esc("; ".join(level["benin_only_proposed"])),
            international=esc("; ".join(level["international_only_proposed"])),
            order=esc("; ".join(level["retained_order_proposed"])),
            certification=esc(level["certification"]),
        ))
    lines += [
        "",
        "## CM2 / MYP 1 design decision",
        "",
        "- The project specification describes CM2 as approximately 10–11 years and MYP 1 as ages 11–12; these planning ages are not independent evidence of either curriculum’s age placement.",
        "- The retrieved official IB pages confirm the overall MYP age band of 11–16 and the framework, but do not independently confirm the specific MYP 1 age statement or a year-by-year mathematics sequence.",
        "- **Approved school-design treatment:** keep CM2 as the primary Beninese class; use MYP strands only as optional challenge/enrichment; make no MYP 1 content or accreditation claim; use the entry test and teacher review for placement; do not silently lower expectations.",
        "- **Still not certified:** an official CM2/MYP 1 age or content equivalence.",
        "",
        "## Decision recorded and next gate",
        "",
        "- [x] **Disclosed school-designed route selected on 2027-01-01:** original Oak/AICB school-specific notions/order, broad public-source notions only, no copied text/exercises, and no official alignment or accreditation claim.",
        "- [x] **L05-S02 CE2/Gate 4 review approval on 2027-01-01:** `confirm_approve` authorizes only the L05-S02 review package and simulator verification; it is not approval of the other 34 CE2 sessions or final books/covers.",
        f"- [{'x' if visual_review_approved else ' '}] **L05-S02 rendered visual review:** {'approved 2027-01-01 for the two pilot review PDFs only (`approve_visual_review`); final print remains pending' if visual_review_approved else 'pending'}. The maquette's own visual/print review remains separate.",
        "- [ ] **Other CE2 sessions, final books/covers, audio, and print-ready PDFs:** remain unauthorized or not generated.",
        "- [ ] **`certify_alignment`:** remains `not_certified`; the requested official-program scope is registered, but authoritative complete-program evidence, exact level/session reconciliation, and any required competent-authority decision are still missing.",
        "- [ ] **Official curriculum certification, final print/PDF review, and the maquette's own visual/print review:** remain pending independently of this route and pilot approvals.",
        "",
        "The mapping-route and narrow L05-S02 Gate 4 approvals do not authorize other content generation. The pilot's rendered visual review, if approved, is limited to its two PDFs; final print and the maquette's own visual/print review remain separate.",
        "",
    ]
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"status": report["status"], "levels": len(levels), "evidence_sources": len(EVIDENCE), "markdown": str(OUT_MD), "json": str(OUT_JSON)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
