"""Original draft data for the MERIDIAN 2027–2028 progression.

The public documents in SOURCES are evidence leads, not permission to copy text or
exercises. ``proposed`` fields are design hypotheses; build_progression.py applies
recorded user approvals without turning them into official equivalences. No current
official year-by-year Beninese/NCERT/CBSE/Oxford equivalence is claimed here.
"""
from __future__ import annotations

CONSULTED_UTC = "2027-01-01"


def S(id, title, authority, year, url, evidence_status, use_limit, local_path=None):
    result = {
        "id": id,
        "title": title,
        "authority": authority,
        "year": year,
        "url": url,
        "consulted_utc": CONSULTED_UTC,
        "evidence_status": evidence_status,
        "use_limit": use_limit,
    }
    if local_path:
        result["local_path"] = local_path
    return result


SOURCES = {s["id"]: s for s in [
    S("BENIN_CEAP_EM_2014", "Module de préparation au CEAP/EM — approches pédagogiques à l’école maternelle", "République du Bénin / MEMP / INFRE", "2014", "https://www.infre-benin.org/formation-distance.html?file=files%2FINFRE%2Fformation%2Fdistance%2FCEAP-EM+2014+Dv.pdf", "fetched_primary_historical", "Historical teacher-training material; not a certified current Maternelle 2 programme."),
    S("BENIN_IFADEM_2013", "Renforcer le français par et pour les mathématiques — livret 5", "IFADEM / MEMP", "2013", "https://www.ifadem.org/storage/drupal/ressources/benin-livret_5-corrige-mathematiques.pdf", "search_metadata_historical", "Historical evidence that mathematics is introduced in Beninese maternelle; not a year-by-year sequence."),
    S("BENIN_CI_GUIDE_2021", "Guide de l’enseignant Mathématique CI", "Les Éditions Tunde / INFRE-hosted", "2021", "https://www.infre-benin.org/repertoire-download.html?file=files%2FINFRE%2Fbiblio%2FGUIDE+MATHEMATIQUES+CI.pdf", "fetched_primary_historical", "CI guide with annual planning and concrete-to-abstract activities; activities are adaptable and are not copied."),
    S("BENIN_CP_ACTIVITIES_2022", "Cahier d’activités Mathématiques CP — quatrième trimestre", "INFRE-hosted", "2022", "https://www.infre-benin.org/repertoire-download.html?file=files%2FINFRE%2Fbiblio%2FCAHIER+D%27ACTIVITES+MATHS+CP+_QUADRI+EDITION+2022_11+04+2024+%281%29.pdf", "partially_fetched_primary", "Chunks 0–1 were read; chunk 2 failed. Numbers, space, solids, money, time and calendar are leads, not a complete current programme."),
    S("BENIN_CE1_2008", "La mathématique CE1", "Les Éditions Tunde / INFRE-hosted", "2008", "https://www.infre-benin.org/repertoire-download.html?file=files%2FINFRE%2Fbiblio%2FManuel+math+CE1+2008.pdf", "fetched_primary_historical", "Historical CE1 manual; use notions only, never reproduce its text or exercises."),
    S("BENIN_CM1_2004", "Manuel de mathématiques CM1", "INFRE-hosted", "2004", "https://www.infre-benin.org/repertoire-download.html?file=files%2FINFRE%2Fbiblio%2FManuel+de+math+CM1+2004.pdf", "fetched_primary_historical", "Historical CM1 manual; not certified as the 2027–2028 programme."),
    S("BENIN_CM2_2004", "Manuel de mathématiques CM2", "INFRE-hosted", "2004", "https://www.infre-benin.org/repertoire-download.html?file=files%2FINFRE%2Fbiblio%2FManuel+Math%C3%A9matiques+CM2+2004_compressed.pdf", "fetched_primary_historical", "Historical CM2 manual; not certified as the 2027–2028 programme."),
    S("BENIN_IFADEM_CM2_2013", "Renforcer le français en mathématiques CM2", "IFADEM / MEMP", "2013", "https://www.ifadem.org/storage/drupal/ressources/benin-livret_5-corrige-mathematiques.pdf", "search_metadata_historical", "Historical language-in-mathematics support; not a complete CM2 mathematics programme."),
    S("BENIN_INFRE_OUTILS_2018", "Outils d’apprentissage — CI à CM2", "INFRE / GIZ / MEMP", "2017–2018 versions", "https://infre-benin.org/outils-apprentissage.html", "fetched_primary_context", "Teacher-made tools and approaches; not a certified current year-by-year curriculum. Adapt original notions/routines only; never copy its exercises."),
    S("BENIN_LAW_2003_17", "Loi n° 2003-17 du 11 novembre 2003 portant Orientation de l’Éducation Nationale en République du Bénin", "République du Bénin", "2003", "https://sgg.gouv.bj/doc/loi-2003-17/download", "fetched_official_legal_structure", "Article 24 confirms the CI–CP–CE1–CE2–CM1–CM2 structure; articles 16–17 assign programme content to the minister. Structure only, not mathematics content certification."),
    S("MEMP_PUBLICATIONS_2026", "Publications officielles and Projets & Programmes", "Ministère des Enseignements Maternel et Primaire, Bénin", "2026 portal consultation", "https://memp.gouv.bj/documentation/publications", "fetched_official_portal_no_complete_maths_programme", "The portal did not expose a complete current year-by-year mathematics programme. This is an access limitation, not proof that no curriculum exists elsewhere."),
    S("IB_MYP_BRIEF_2020", "Middle Years Programme Subject Brief — Mathematics (from 2020, first assessment 2022)", "International Baccalaureate", "2020 framework", "https://www.ibo.org/globalassets/new-structure/brochures-and-infographics/pdfs/myp-brief-mathematics-en.pdf", "fetched_official_framework_not_year_content", "Ages 11–16, four mathematics branches, Standard/Extended pathways, and at least 50 hours per subject area per year; no public year-by-year topic sequence or accreditation claim."),
    S("IB_MYP_OVERVIEW", "Middle Years Programme overview", "International Baccalaureate", "current page consulted 2027-01-01", "https://www.ibo.org/programmes/middle-years-programme/", "fetched_official_overview", "Confirms ages 11–16 and five-year or abbreviated formats; does not certify a specific MYP 1 age or year-specific mathematics content."),
    S("BENIN_GPE_REFORM_2025", "Improving foundational learning in Benin: lessons from science for curricular reform", "World Bank / GPE / INFRE", "2025", "https://www.globalpartnership.org/blog/improving-foundational-learning-benin-lessons-science-curricular-reform", "search_result_context", "Documents early-grade reform context; does not supply a complete mathematics sequence."),
    S("BENIN_EVAL_CP_CM1_2023", "Évaluation nationale des acquis des élèves de CP et de CM1", "INFRE", "2023", "https://infre-benin.org/actualites/evaluation-nationale-des-acquis-scolaires-des-ecoliers-de-cp-et-de-cm1-en-fran%C3%A7ais-et-en-mathematiques-dans-les-ecoles-primaires.html", "search_result_context", "Assessment context only; not a programme alignment source."),
    S("OLD_EDITION_AUDIT", "Old AICB/Oak edition — read-only text audit", "AICB/Oak supplied files", "old edition", "local:OAK File/", "local_read_only", "Local old-edition evidence; not an official curriculum source.", "OAK File/ and .audit/old-edition-audit.md"),
    S("NCERT_CLASS1_2023", "Joyful Mathematics — Class 1", "NCERT", "2023; search result shows reprint 2026–27", "https://ncert.nic.in/textbook/pdf/aejm1ps.pdf", "search_metadata_only_fetch_failed", "Official search metadata lists chapter notions; direct PDF fetch returned HTTP 500. Not a certified KG equivalence."),
    S("NCERT_CLASS2_2023", "Joyful Mathematics — Class 2 (search-result copy)", "NCERT metadata via third-party search result", "2023", "https://ncertbooks.solutions/wp-content/uploads/2024/05/bejm1ps.pdf", "third_party_search_metadata_only", "Chapter list is a lead only; the official English PDF was not retrieved and no official equivalence is certified."),
    S("NCERT_CLASS3_2024", "Maths Mela — Class 3", "NCERT", "2024; search result shows reprint 2026–27", "https://ncert.nic.in/textbook/pdf/cemm1ps.pdf", "search_metadata_only_fetch_failed", "Official search metadata lists broad notions; direct PDF fetch returned HTTP 500. Not a certified CE1 equivalence."),
    S("NCERT_CLASS4_2025", "Maths Mela — Grade 4", "NCERT", "First edition March 2025; search result shows reprint 2026–27", "https://ncert.nic.in/textbook/pdf/demm1ps.pdf", "official_search_excerpt_full_pdf_fetch_failed", "Official search excerpt gives broad notions (whole numbers/operations, fractions, shapes, measurement, data); direct PDF/index fetches returned HTTP 500. Broad notions only; not a certified CE2 equivalence and no text/exercise copying."),
    S("NCERT_CLASS5_2025", "Maths Mela — Grade 5", "NCERT", "2025; search result shows reprint 2026–27", "https://ncert.nic.in/textbook/pdf/eemm1ps.pdf", "search_metadata_only", "Official search metadata lists chapter notions; not a certified CM1 equivalence."),
    S("NCERT_CLASS6_2024", "Ganita Prakash — Grade 6", "NCERT", "2024; search result shows reprint 2026–27", "https://ncert.nic.in/textbook/pdf/fegp1ps.pdf", "search_metadata_only", "Official search metadata lists chapter notions; not a certified CM2/6e equivalence."),
    S("NCERT_CLASS7_2025", "Ganita Prakash — Grade 7 Part II", "NCERT", "2025", "https://ncert.nic.in/textbook/pdf/gegp2ps.pdf", "search_metadata_only_partial", "Part II metadata only; not a complete Grade 7 or Beninese 6e alignment."),
    S("NCERT_CLASS8_2025", "Ganita Prakash — Grade 8 Part I", "NCERT", "2025", "https://ncert.nic.in/textbook/pdf/hegp1ps.pdf", "search_metadata_only_partial", "Part I metadata only; Part II and a complete year-by-year mapping remain unverified."),
    S("NCERT_CLASS9_2026", "Ganita Manjari — Grade 9 Part I", "NCERT", "2026", "https://ncert.nic.in/textbook/pdf/iemh1ps.pdf", "search_metadata_only_partial", "Part I metadata only; not a complete Grade 9 or Beninese 4e alignment."),
    S("IB_MYP_MATH_2017", "MYP mathematics skills framework summary", "IB Research / NFER", "2017", "https://www.ibo.org/globalassets/new-structure/research/pdfs/myp-math-skills-framework-summary-en.pdf", "fetched_official_framework", "MYP ages 11–16 and broad strands; explicitly no specific or suggested year-by-year content."),
    S("IB_MYP_SUBJECT_PAGE", "Mathematics in the Middle Years Programme", "International Baccalaureate", "current page consulted 2027-01-01", "https://www.ibo.org/programmes/middle-years-programme/curriculum/mathematics/", "fetched_official_framework", "Number, algebra, geometry/trigonometry, statistics/probability and Standard/Extended levels; no MYP1–MYP4 content mapping."),
    S("CBSE_CURRICULUM_PORTAL", "CBSE curriculum portal", "CBSE", "current portal lead", "https://www.cbse.gov.in/cbsenew/curriculum.html", "portal_lead_not_class_mapped", "Portal lead only; no complete class-specific CBSE mapping was certified."),
    S("PDA_BENIN_6E_UNOFFICIAL", "PDA-BENIN — classe de sixième", "Third-party resource aggregator", "current page consulted 2027-01-01", "https://sites.google.com/view/pda-benin/math%C3%A9matiques/classe-de-sixi%C3%A8me", "fetched_unofficial_aggregator", "First chunk only; aggregates third-party resources and is not official Beninese curriculum evidence."),
    S("PDA_BENIN_5E_UNOFFICIAL", "PDA-BENIN — classe de cinquième", "Third-party resource aggregator", "current page consulted 2027-01-01", "https://sites.google.com/view/pda-benin/math%C3%A9matiques/classe-de-cinqui%C3%A8me", "fetched_unofficial_aggregator", "First chunk only; aggregates third-party resources and is not official Beninese curriculum evidence."),
    S("PDA_BENIN_4E_UNOFFICIAL", "PDA-BENIN — classe de quatrième", "Third-party resource aggregator", "current page consulted 2027-01-01", "https://sites.google.com/view/pda-benin/math%C3%A9matiques/classe-de-quatri%C3%A8me", "fetched_unofficial_aggregator", "First chunk only; aggregates third-party resources and is not official Beninese curriculum evidence."),
]}


TECHNIQUES = [
    {"id": "read_soroban", "order": 1, "label_en": "Read a 1:4 soroban rod", "label_fr": "Lire une tige de soroban 1:4", "prerequisites": []},
    {"id": "direct_addition", "order": 2, "label_en": "Direct addition", "label_fr": "Addition directe", "prerequisites": ["read_soroban"]},
    {"id": "direct_subtraction", "order": 3, "label_en": "Direct subtraction", "label_fr": "Soustraction directe", "prerequisites": ["read_soroban", "direct_addition"]},
    {"id": "complement_5", "order": 4, "label_en": "Complement to 5 — small friends", "label_fr": "Complément à 5 — petits amis", "prerequisites": ["direct_subtraction"]},
    {"id": "mental_visualisation", "order": 5, "label_en": "Basic mental visualisation", "label_fr": "Visualisation mentale de base", "prerequisites": ["read_soroban", "direct_addition"]},
    {"id": "two_rod_addition", "order": 6, "label_en": "Two-rod addition without crossing", "label_fr": "Addition à deux tiges sans franchissement", "prerequisites": ["direct_addition", "mental_visualisation"]},
    {"id": "two_rod_subtraction", "order": 7, "label_en": "Two-rod subtraction without crossing", "label_fr": "Soustraction à deux tiges sans franchissement", "prerequisites": ["two_rod_addition", "direct_subtraction"]},
    {"id": "complement_10", "order": 8, "label_en": "Complement to 10 — big friends", "label_fr": "Complément à 10 — grands amis", "prerequisites": ["complement_5", "two_rod_subtraction"]},
    {"id": "multi_digit_addition", "order": 9, "label_en": "Multi-rod addition", "label_fr": "Addition sur plusieurs tiges", "prerequisites": ["two_rod_addition", "complement_10"]},
    {"id": "multi_digit_subtraction", "order": 10, "label_en": "Multi-rod subtraction", "label_fr": "Soustraction sur plusieurs tiges", "prerequisites": ["two_rod_subtraction", "multi_digit_addition"]},
    {"id": "basic_multiplication", "order": 11, "label_en": "Basic abacus multiplication", "label_fr": "Multiplication de base au boulier", "prerequisites": ["multi_digit_addition"]},
    {"id": "basic_division", "order": 12, "label_en": "Basic abacus division", "label_fr": "Division de base au boulier", "prerequisites": ["basic_multiplication", "two_rod_subtraction"]},
    {"id": "multi_digit_multiplication", "order": 13, "label_en": "Multi-digit abacus multiplication", "label_fr": "Multiplication au boulier sur plusieurs chiffres", "prerequisites": ["basic_multiplication", "multi_digit_addition"]},
    {"id": "multi_digit_division", "order": 14, "label_en": "Multi-digit abacus division", "label_fr": "Division au boulier sur plusieurs chiffres", "prerequisites": ["basic_division", "multi_digit_subtraction"]},
    {"id": "decimal_notation", "order": 15, "label_en": "Decimal point on the abacus", "label_fr": "Point décimal sur le boulier", "prerequisites": ["read_soroban", "multi_digit_addition"]},
    {"id": "decimal_addition", "order": 16, "label_en": "Decimal addition", "label_fr": "Addition de nombres décimaux", "prerequisites": ["decimal_notation", "multi_digit_addition"]},
    {"id": "decimal_subtraction", "order": 17, "label_en": "Decimal subtraction", "label_fr": "Soustraction de nombres décimaux", "prerequisites": ["decimal_notation", "multi_digit_subtraction"]},
    {"id": "decimal_multiplication", "order": 18, "label_en": "Decimal multiplication", "label_fr": "Multiplication de nombres décimaux", "prerequisites": ["decimal_addition", "decimal_subtraction", "multi_digit_multiplication"]},
    {"id": "decimal_division", "order": 19, "label_en": "Decimal division", "label_fr": "Division de nombres décimaux", "prerequisites": ["decimal_subtraction", "multi_digit_division"]},
    {"id": "advanced_mental_operations", "order": 20, "label_en": "Advanced mental operations", "label_fr": "Opérations mentales avancées", "prerequisites": ["mental_visualisation", "decimal_division"]},
]
TECHNIQUE_BY_ID = {t["id"]: t for t in TECHNIQUES}

# Introduction points are deliberate design decisions, not claims about an official
# UCMAS syllabus.  A session can introduce only one technique.
INTRODUCTIONS = {
    (1, 1): "read_soroban",
    (1, 8): "direct_addition",
    (1, 9): "direct_subtraction",
    (1, 14): "complement_5",
    (1, 17): "mental_visualisation",
    (1, 21): "two_rod_addition",
    (1, 26): "two_rod_subtraction",
    (2, 2): "complement_10",
    (2, 8): "multi_digit_addition",
    (2, 9): "multi_digit_subtraction",
    (2, 21): "basic_multiplication",
    (2, 26): "basic_division",
    (3, 3): "multi_digit_multiplication",
    (3, 8): "multi_digit_division",
    (4, 2): "decimal_notation",
    (4, 8): "decimal_addition",
    (4, 14): "decimal_subtraction",
    (5, 2): "decimal_multiplication",
    (5, 8): "decimal_division",
    (6, 2): "advanced_mental_operations",
}


def T(en, fr, kind="new", prereq=None, review_of=None):
    return {"en": en, "fr": fr, "kind": kind, "prereq": prereq or [], "review_of": review_of or []}


def M(en, fr, topics, abacus):
    return {"title_en": en, "title_fr": fr, "topics": topics, "abacus_focus": abacus}


LEVEL_SPECS = [
    {
        "number": 1, "code": "KG", "beninese_class": "Maternelle 2", "grade": "KG",
        "page_total": 96, "number_ceiling": 99,
        "international_reference": "NCERT Class 1 is an adjacent reference only; no certified KG equivalence.",
        "continuity_review": [["Entry diagnostic: counting objects, shapes and prior classroom experience", "Diagnostic d’entrée : compter des objets, les formes et l’expérience scolaire"]],
        "source_ids": ["BENIN_CEAP_EM_2014", "BENIN_IFADEM_2013", "NCERT_CLASS1_2023", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Counting and number bonds", "Shapes and spatial language", "Addition and subtraction", "Measurement, time and patterns"],
            "benin_only_proposed": ["F CFA market contexts", "Beninese classroom and calendar language"],
            "international_only_proposed": ["NCERT play-based chapter organisation"],
            "retained_order_proposed": ["Prerequisite review", "Concrete quantities before beads", "Direct operations before complements", "Mental pictures after guided practice"],
            "age_note": "KG/Maternelle 2 placement must be confirmed by the entry test; no MYP claim is made at this level."
        },
        "uncertainty": "No current official Maternelle 2 year-by-year mathematics sequence was certified. The CEAP/EM and IFADEM documents are historical; the NCERT Class 1 PDF fetch failed and is only search metadata. The KG/NCERT age correspondence is therefore a design hypothesis.",
        "modules": [
            M("First beads and quantities", "Premières billes et quantités", [
                T("Counting objects to 5", "Compter des objets jusqu’à 5", "review"),
                T("Reading one rod", "Lire une tige"),
                T("Numbers 1 to 5", "Nombres de 1 à 5"),
                T("Comparing quantities", "Comparer des quantités"),
                T("Bead-state pictures", "Images des états des billes", "practice"),
            ], ["read_soroban", "direct_addition", "direct_subtraction", "complement_5", "mental_visualisation"]),
            M("Direct addition and subtraction", "Addition et soustraction directes", [
                T("Quantities to 5 and bead states", "Quantités jusqu’à 5 et états des billes", "review"),
                T("Addition within 5", "Addition jusqu’à 5"),
                T("Subtraction within 5", "Soustraction jusqu’à 5"),
                T("Addition within 10", "Addition jusqu’à 10"),
                T("Addition and subtraction stories", "Histoires d’addition et de soustraction", "integration"),
            ], ["read_soroban", "direct_addition", "direct_subtraction", "complement_5"]),
            M("Small friends: complements to 5", "Petits amis : compléments à 5", [
                T("Addition and subtraction within 10", "Addition et soustraction jusqu’à 10", "review"),
                T("Complement to 5: small friends", "Complément à 5 : petits amis"),
                T("Subtract using complements to 5", "Soustraire avec les compléments à 5"),
                T("Number bonds to 10", "Compléments à 10"),
                T("Market quantities", "Quantités au marché", "practice"),
            ], ["complement_5", "direct_subtraction", "mental_visualisation"]),
            M("Direct operations on two rods", "Opérations directes sur deux tiges", [
                T("Complements to 5 and quantities to 10", "Compléments à 5 et quantités jusqu’à 10", "review"),
                T("Two-rod numbers", "Nombres à deux tiges"),
                T("Two-rod addition", "Addition à deux tiges"),
                T("Comparing two-rod numbers", "Comparer les nombres à deux tiges"),
                T("School and home quantities", "Quantités à l’école et à la maison", "integration"),
            ], ["read_soroban", "direct_addition", "two_rod_addition"]),
            M("Two-rod subtraction and mental pictures", "Soustraction à deux tiges et images mentales", [
                T("Two-rod addition", "Addition à deux tiges", "review"),
                T("Two-rod subtraction", "Soustraction à deux tiges"),
                T("Mental pictures of beads", "Images mentales des billes"),
                T("Number bonds to 20", "Compléments à 20"),
                T("Classroom collections", "Collections de la classe", "practice"),
            ], ["two_rod_addition", "two_rod_subtraction", "mental_visualisation"]),
            M("Consolidation and year review", "Consolidation et bilan de l’année", [
                T("Two-rod operations and mental pictures", "Opérations à deux tiges et images mentales", "review"),
                T("Patterns with quantities", "Motifs avec des quantités"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["two_rod_addition", "two_rod_subtraction", "mental_visualisation"]),
        ],
    },
    {
        "number": 2, "code": "G1", "beninese_class": "CI", "grade": "1",
        "page_total": 96, "number_ceiling": 999,
        "international_reference": "NCERT Class 2 is a public search lead only; exact official English PDF and CI equivalence are not certified.",
        "continuity_review": [["KG two-rod operations and mental pictures", "Opérations à deux tiges et images mentales du KG"], ["Number bonds to 20", "Compléments à 20"]],
        "source_ids": ["BENIN_CI_GUIDE_2021", "BENIN_GPE_REFORM_2025", "NCERT_CLASS2_2023", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Numbers to 100", "Place value", "Addition and subtraction", "Equal groups and sharing", "Measurement, time, money and data"],
            "benin_only_proposed": ["F CFA market contexts", "CI annual planning and integration routines"],
            "international_only_proposed": ["NCERT thematic play and grouping chapters"],
            "retained_order_proposed": ["Review KG two-rod operations", "Complements to 10", "Numbers and place value", "Operations before equal groups", "Data after operations"],
            "age_note": "CI/G1 is treated as a foundational-stage bridge; the entry test determines whether a learner needs KG techniques first."
        },
        "uncertainty": "The CI guide is a 2021 historical resource and the GPE article describes reform context, not a complete current CI mathematics programme. The Class 2 chapter list comes from a third-party search result; no certified CI/NCERT year mapping or Oxford/CBSE mapping is claimed.",
        "modules": [
            M("Complements to 10 and numbers to 100", "Compléments à 10 et nombres jusqu’à 100", [
                T("Number bonds to 20", "Compléments à 20", "review"),
                T("Complements to 10: big friends", "Compléments à 10 : grands amis"),
                T("Numbers to 100", "Nombres jusqu’à 100"),
                T("Place value: tens and ones", "Valeur de position : dizaines et unités"),
                T("Counting in tens", "Comptage par dizaines", "practice"),
            ], ["complement_10", "complement_5", "two_rod_subtraction"]),
            M("Addition and subtraction to 100", "Addition et soustraction jusqu’à 100", [
                T("Numbers to 100 and place value", "Nombres jusqu’à 100 et valeur de position", "review"),
                T("Two-digit addition", "Addition de nombres à deux chiffres"),
                T("Two-digit subtraction", "Soustraction de nombres à deux chiffres"),
                T("Addition with regrouping", "Addition avec retenue"),
                T("Market money problems", "Problèmes d’argent au marché", "integration"),
            ], ["multi_digit_addition", "complement_10", "two_rod_addition"]),
            M("Multi-digit operations", "Opérations sur plusieurs chiffres", [
                T("Two-digit operations", "Opérations sur deux chiffres", "review"),
                T("Numbers to 999", "Nombres jusqu’à 999"),
                T("Multi-digit addition", "Addition sur plusieurs chiffres"),
                T("Multi-digit subtraction", "Soustraction sur plusieurs chiffres"),
                T("Estimation and checking", "Estimation et vérification", "practice"),
            ], ["multi_digit_addition", "multi_digit_subtraction", "complement_10"]),
            M("Equal groups", "Groupes égaux", [
                T("Multi-digit operations", "Opérations sur plusieurs chiffres", "review"),
                T("Repeated addition", "Addition répétitive"),
                T("Basic multiplication", "Multiplication de base"),
                T("Arrays and equal groups", "Tableaux et groupes égaux"),
                T("Sharing and equal groups", "Partage en groupes égaux", "integration"),
            ], ["basic_multiplication", "multi_digit_addition", "mental_visualisation"]),
            M("Division and number patterns", "Division et motifs numériques", [
                T("Arrays and equal groups", "Tableaux et groupes égaux", "review"),
                T("Basic division", "Division de base"),
                T("Division as sharing", "Division comme partage"),
                T("Number patterns", "Motifs numériques"),
                T("Multiplication and division review", "Révision de multiplication et division", "practice"),
            ], ["basic_division", "basic_multiplication", "multi_digit_subtraction"]),
            M("Consolidation", "Consolidation", [
                T("Division and number patterns", "Division et motifs numériques", "review"),
                T("Data collection and pictographs", "Collecte de données et pictogrammes"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["basic_division", "basic_multiplication", "mental_visualisation"]),
        ],
    },
    {
        "number": 3, "code": "G2", "beninese_class": "CP", "grade": "2",
        "page_total": 100, "number_ceiling": 9999,
        "international_reference": "NCERT Class 3 is a broad foundational-stage comparison, not a certified CP/G2 equivalence.",
        "continuity_review": [["CI numbers to 999 and multi-digit operations", "Nombres CI jusqu’à 999 et opérations sur plusieurs chiffres"], ["Equal groups, division and data collection", "Groupes égaux, division et collecte de données"]],
        "source_ids": ["BENIN_CP_ACTIVITIES_2022", "BENIN_INFRE_OUTILS_2018", "NCERT_CLASS3_2024", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Numbers to 1,000", "Multiplication and division", "Fractions and equal shares", "Shapes and spatial language", "Measurement, money and data"],
            "benin_only_proposed": ["CP activity-sheet integration routines", "F CFA money and Beninese calendar contexts"],
            "international_only_proposed": ["NCERT Maths Mela thematic chapters and manipulatives"],
            "retained_order_proposed": ["Review CI operations", "Larger-number multiplication before division", "Equal shares before fractions", "Shapes and measurement before data", "Problem solving throughout"],
            "age_note": "CP/G2 placement and prior abacus experience remain entry-test decisions; no age-based official equivalence is asserted."
        },
        "uncertainty": "The INFRE CP cahier is a 2022 fourth-quarter resource, only partly fetched, and is not a complete current CP programme. NCERT Class 3 is search metadata only; no certified CP/NCERT/CBSE/Oxford mapping is claimed. The proposed fractions and larger-number order is an approved school-design choice, not an official sequence.",
        "modules": [
            M("Operations with larger numbers", "Opérations avec les nombres plus grands", [
                T("Numbers to 100 and place value", "Nombres jusqu’à 100 et valeur de position", "review"),
                T("Numbers to 1,000", "Nombres jusqu’à 1,000"),
                T("Multi-digit multiplication", "Multiplication sur plusieurs chiffres"),
                T("Multiplication with regrouping", "Multiplication avec retenue"),
                T("Tables and equal groups", "Tables et groupes égaux", "practice"),
            ], ["multi_digit_multiplication", "basic_multiplication", "multi_digit_addition"]),
            M("Division with larger numbers", "Division avec les nombres plus grands", [
                T("Multiplication and equal groups", "Multiplication et groupes égaux", "review"),
                T("Multi-digit division", "Division sur plusieurs chiffres"),
                T("Division with remainders", "Division avec reste"),
                T("Estimating quotients", "Estimation des quotients"),
                T("Sharing objects fairly", "Partage équitable des objets", "integration"),
            ], ["multi_digit_division", "basic_division", "multi_digit_subtraction"]),
            M("Fractions and shapes", "Fractions et formes", [
                T("Division and estimation", "Division et estimation", "review"),
                T("Equal shares and fractions", "Parts égales et fractions"),
                T("Unit fractions", "Fractions unitaires"),
                T("2D shapes and lines", "Formes planes et lignes"),
                T("Solid shapes and spatial language", "Solides et langage spatial", "practice"),
            ], ["multi_digit_multiplication", "multi_digit_division", "mental_visualisation"]),
            M("Measurement", "Mesures", [
                T("Fractions and shapes", "Fractions et formes", "review"),
                T("Length and standard units", "Longueur et unités standard"),
                T("Mass and capacity", "Masse et capacité"),
                T("Time and calendar", "Temps et calendrier"),
                T("Measuring in the school environment", "Mesures dans l’environnement scolaire", "integration"),
            ], ["multi_digit_division", "multi_digit_multiplication", "mental_visualisation"]),
            M("Money and data", "Argent et données", [
                T("Measurement and time", "Mesures et temps", "review"),
                T("Money to 1,000 F CFA", "Argent jusqu’à 1,000 F CFA"),
                T("Addition and subtraction of money", "Addition et soustraction d’argent"),
                T("Tables and pictographs", "Tableaux et pictogrammes"),
                T("Simple bar charts", "Graphiques en barres simples", "practice"),
            ], ["multi_digit_multiplication", "multi_digit_division", "basic_multiplication"]),
            M("Consolidation", "Consolidation", [
                T("Money and data", "Argent et données", "review"),
                T("Problem-solving with operations", "Résolution de problèmes avec les opérations"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["multi_digit_multiplication", "multi_digit_division", "mental_visualisation"]),
        ],
    },
    {
        "number": 4, "code": "G3", "beninese_class": "CE1", "grade": "3",
        "page_total": 100, "number_ceiling": 99999,
        "international_reference": "NCERT Classes 3–4 are adjacent references only; no certified CE1/G3 equivalence.",
        "continuity_review": [["CP larger-number operations, fractions and measurement", "Opérations sur les grands nombres, fractions et mesures au CP"], ["Money, data and problem solving", "Argent, données et résolution de problèmes"]],
        "source_ids": ["BENIN_CE1_2008", "NCERT_CLASS3_2024", "NCERT_CLASS4_2025", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Decimal notation and place value", "Whole-number operations", "Fractions and equivalence", "Geometry and measurement", "Data and simple probability"],
            "benin_only_proposed": ["CE1 learning-situation routines", "Local measurement and money contexts"],
            "international_only_proposed": ["NCERT concrete-to-pictorial-to-abstract chapter design"],
            "retained_order_proposed": ["Review CP operations", "Decimal notation after place value", "Decimal addition before subtraction", "Whole-number operations before fractions/decimals equivalence", "Data last"],
            "age_note": "CE1/G3 learners enter through the bridge test; any missing earlier abacus technique triggers targeted review rather than acceleration."
        },
        "uncertainty": "The CE1 manual is from 2008 and is historical. NCERT Classes 3 and 4 are only public search metadata, with failed direct fetches for the first two; no certified CE1/NCERT/CBSE/Oxford mapping exists in this draft. Decimal placement is proposed, not officially certified.",
        "modules": [
            M("Decimal notation and place value", "Notation décimale et valeur de position", [
                T("Whole-number operations and place value", "Opérations entières et valeur de position", "review"),
                T("Decimal notation", "Notation décimale"),
                T("Tenths and hundredths", "Dixièmes et centièmes"),
                T("Comparing decimals", "Comparer les nombres décimaux"),
                T("Decimal number lines", "Droites graduées décimales", "practice"),
            ], ["decimal_notation", "multi_digit_addition", "read_soroban"]),
            M("Decimal addition", "Addition de nombres décimaux", [
                T("Tenths and hundredths", "Dixièmes et centièmes", "review"),
                T("Decimal addition", "Addition de nombres décimaux"),
                T("Estimating decimal sums", "Estimer les sommes décimales"),
                T("Decimal addition problems", "Problèmes d’addition décimale"),
                T("Measurement with decimals", "Mesures avec des décimaux", "integration"),
            ], ["decimal_addition", "decimal_notation", "multi_digit_addition"]),
            M("Decimal subtraction", "Soustraction de nombres décimaux", [
                T("Decimal addition", "Addition de nombres décimaux", "review"),
                T("Decimal subtraction", "Soustraction de nombres décimaux"),
                T("Decimal number lines with subtraction", "Droites graduées et soustraction décimale"),
                T("Decimal subtraction problems", "Problèmes de soustraction décimale"),
                T("Reviewing whole-number operations", "Révision des opérations entières", "practice"),
            ], ["decimal_subtraction", "decimal_addition", "multi_digit_subtraction"]),
            M("Multiplication and division", "Multiplication et division", [
                T("Decimal subtraction", "Soustraction décimale", "review"),
                T("Multi-digit multiplication", "Multiplication sur plusieurs chiffres"),
                T("Multi-digit division", "Division sur plusieurs chiffres"),
                T("Factors and multiples", "Diviseurs et multiples"),
                T("Operation problem solving", "Résolution de problèmes avec les opérations", "integration"),
            ], ["multi_digit_multiplication", "multi_digit_division", "decimal_subtraction"]),
            M("Fractions, geometry and data", "Fractions, géométrie et données", [
                T("Operations", "Opérations", "review"),
                T("Equivalent fractions and decimals", "Fractions équivalentes et décimaux"),
                T("Angles and symmetry", "Angles et symétrie"),
                T("Tables and bar charts", "Tableaux et graphiques en barres"),
                T("Simple probability", "Probabilité simple", "practice"),
            ], ["decimal_addition", "decimal_subtraction", "multi_digit_division"]),
            M("Consolidation", "Consolidation", [
                T("Data and geometry", "Données et géométrie", "review"),
                T("Multi-step decimal problems", "Problèmes décimaux à plusieurs étapes"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["decimal_addition", "decimal_subtraction", "mental_visualisation"]),
        ],
    },
    {
        "number": 5, "code": "G4", "beninese_class": "CE2", "grade": "4",
        "page_total": 104, "number_ceiling": 999999,
        "international_reference": "NCERT Grade 4 is an adjacent comparison only; no certified CE2/G4 equivalence.",
        "continuity_review": [["CE1 decimal operations and whole-number multiplication/division", "Opérations décimales et multiplication/division entières au CE1"], ["Fractions, geometry and data", "Fractions, géométrie et données"]],
        "source_ids": ["OLD_EDITION_AUDIT", "BENIN_INFRE_OUTILS_2018", "BENIN_CE1_2008", "NCERT_CLASS4_2025"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Decimal multiplication and division", "Equivalent fractions and ratios", "Area, volume and angles", "Data, mean and probability"],
            "benin_only_proposed": ["CE2 problem-solving routines", "F CFA and local measurement contexts"],
            "international_only_proposed": ["NCERT Grade 4 thematic measurement and data chapters"],
            "retained_order_proposed": ["Review CE1 decimals", "Decimal multiplication before division", "Fractions/ratios after decimal operations", "Geometry and measurement before data", "Multi-step problems at year end"],
            "age_note": "CE2/G4 is the pilot level. The disclosed school-designed mapping route, the narrow L05-S02 Gate 4 review-content approval, the historical pre-redesign visual approval, the original institutional approve_all_four decision, and the later approve_visual_candidates decision for the four promoted candidate PDFs were recorded; its entry test, final page budget, other sessions, final print review, grayscale/crop/bleed certification, and the maquette's own final print/PDF review remain pending."
        },
        "uncertainty": "The old G4 files are an audit source, not an official programme. INFRE tools are contextual and the NCERT Grade 4 source is search metadata only. No current official CE2 programme or certified CE2/NCERT/CBSE/Oxford mapping was found; the decimal order is an approved school-design choice, not an official mapping.",
        "modules": [
            M("Decimal multiplication", "Multiplication de nombres décimaux", [
                T("Decimal addition and subtraction", "Addition et soustraction décimales", "review"),
                T("Decimal multiplication", "Multiplication de nombres décimaux"),
                T("Multiplying by whole numbers", "Multiplication par des nombres entiers"),
                T("Multiplying by decimals", "Multiplication par des décimaux"),
                T("Decimal measurement problems", "Problèmes de mesures décimales", "practice"),
            ], ["decimal_multiplication", "multi_digit_multiplication", "decimal_addition"]),
            M("Decimal division", "Division de nombres décimaux", [
                T("Decimal multiplication", "Multiplication décimale", "review"),
                T("Decimal division", "Division de nombres décimaux"),
                T("Dividing by whole numbers", "Division par des nombres entiers"),
                T("Dividing by decimals", "Division par des décimaux"),
                T("Sharing and measurement problems", "Partage et problèmes de mesures", "integration"),
            ], ["decimal_division", "multi_digit_division", "decimal_subtraction"]),
            M("Fractions and ratios", "Fractions et ratios", [
                T("Decimal operations", "Opérations décimales", "review"),
                T("Equivalent fractions", "Fractions équivalentes"),
                T("Fractions and decimals", "Fractions et décimaux"),
                T("Ratios", "Ratios"),
                T("Proportional reasoning", "Raisonnement de proportionnalité", "practice"),
            ], ["decimal_multiplication", "decimal_division", "multi_digit_multiplication"]),
            M("Geometry and measurement", "Géométrie et mesures", [
                T("Fractions and ratios", "Fractions et ratios", "review"),
                T("Area and perimeter", "Aire et périmètre"),
                T("Volume and capacity", "Volume et capacité"),
                T("Angles and polygons", "Angles et polygones"),
                T("Designing with shapes", "Conception avec des formes", "integration"),
            ], ["decimal_division", "decimal_multiplication", "mental_visualisation"]),
            M("Data and probability", "Données et probabilité", [
                T("Geometry and measurement", "Géométrie et mesures", "review"),
                T("Tables and charts", "Tableaux et graphiques"),
                T("Mean and range", "Moyenne et amplitude"),
                T("Simple probability", "Probabilité simple"),
                T("Interpreting data", "Interprétation des données", "practice"),
            ], ["decimal_division", "decimal_multiplication", "mental_visualisation"]),
            M("Consolidation", "Consolidation", [
                T("Data and probability", "Données et probabilité", "review"),
                T("Multi-step problems", "Problèmes à plusieurs étapes"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["decimal_multiplication", "decimal_division", "mental_visualisation"]),
        ],
    },
    {
        "number": 6, "code": "G5", "beninese_class": "CM1", "grade": "5",
        "page_total": 108, "number_ceiling": 9999999,
        "international_reference": "NCERT Grade 5 is an adjacent comparison only; no certified CM1/G5 equivalence.",
        "continuity_review": [["CE2 decimal multiplication/division and ratios", "Multiplication/division décimales et ratios au CE2"], ["Geometry, measurement, data and multi-step problems", "Géométrie, mesures, données et problèmes à plusieurs étapes"]],
        "source_ids": ["BENIN_CM1_2004", "BENIN_EVAL_CP_CM1_2023", "NCERT_CLASS5_2025", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Advanced mental operations", "Fractions, decimals and ratios", "Algebraic thinking", "Geometry and measurement", "Statistics and probability"],
            "benin_only_proposed": ["CM1 evaluation context", "Local market, recipe and mapping contexts"],
            "international_only_proposed": ["NCERT Grade 5 fractions, angles, maps and data chapters"],
            "retained_order_proposed": ["Review CE2 decimal operations", "Mental strategies and estimation", "Fractions/ratios before algebra", "Geometry before statistics", "Modelling and review at year end"],
            "age_note": "CM1/G5 remains in the primary/Indian-reference design; the MYP age caveat begins at the next level."
        },
        "uncertainty": "The CM1 manual is from 2004 and the 2023 evaluation report is assessment context, not a current programme. NCERT Grade 5 is search metadata only. No certified CM1/NCERT/CBSE/Oxford mapping or current official CM1 sequence is claimed; algebraic and mental-math placement is proposed.",
        "modules": [
            M("Advanced mental operations", "Opérations mentales avancées", [
                T("Decimal operations", "Opérations décimales", "review"),
                T("Mental multiplication strategies", "Stratégies mentales de multiplication"),
                T("Mental division strategies", "Stratégies mentales de division"),
                T("Estimation and checking", "Estimation et vérification"),
                T("Number sense with large numbers", "Sens des nombres avec les grands nombres", "practice"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_division"]),
            M("Fractions, decimals and ratios", "Fractions, décimaux et ratios", [
                T("Estimation and checking", "Estimation et vérification", "review"),
                T("Equivalent fractions", "Fractions équivalentes"),
                T("Fraction–decimal conversion", "Conversion entre fractions et décimaux"),
                T("Ratio and proportion", "Ratio et proportionnalité"),
                T("Market and recipe problems", "Problèmes de marché et de recettes", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "decimal_division"]),
            M("Algebraic thinking", "Pensée algébrique", [
                T("Fractions, decimals and ratios", "Fractions, décimaux et ratios", "review"),
                T("Number patterns", "Motifs numériques"),
                T("Expressions with unknowns", "Expressions avec inconnues"),
                T("Simple equations", "Équations simples"),
                T("Balancing unknowns", "Équilibre des inconnues", "practice"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_multiplication"]),
            M("Geometry", "Géométrie", [
                T("Simple equations", "Équations simples", "review"),
                T("Area and volume", "Aire et volume"),
                T("Coordinates and position", "Coordonnées et position"),
                T("Transformations", "Transformations"),
                T("Mapping and design", "Cartographie et conception", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Statistics and probability", "Statistiques et probabilité", [
                T("Geometry", "Géométrie", "review"),
                T("Data collection", "Collecte de données"),
                T("Measures of centre", "Mesures de tendance centrale"),
                T("Probability and chance", "Probabilité et hasard"),
                T("Interpreting charts", "Interprétation des graphiques", "practice"),
            ], ["advanced_mental_operations", "decimal_division", "mental_visualisation"]),
            M("Consolidation", "Consolidation", [
                T("Statistics and probability", "Statistiques et probabilité", "review"),
                T("Multi-step problem solving", "Résolution de problèmes à plusieurs étapes"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "decimal_division"]),
        ],
    },
    {
        "number": 7, "code": "G6", "beninese_class": "CM2", "grade": "6",
        "page_total": 112, "number_ceiling": 99999999,
        "international_reference": "NCERT Grade 6 is adjacent; IB MYP 1 is an optional framework challenge only. The approved school design keeps CM2 as the Beninese anchor; no official MYP 1 equivalence is claimed.",
        "continuity_review": [["CM1 mental operations, fractions/ratios and simple equations", "Opérations mentales, fractions/ratios et équations simples au CM1"], ["Geometry, statistics and multi-step problem solving", "Géométrie, statistiques et résolution à plusieurs étapes"]],
        "source_ids": ["BENIN_CM2_2004", "BENIN_IFADEM_CM2_2013", "IB_MYP_MATH_2017", "IB_MYP_SUBJECT_PAGE", "NCERT_CLASS6_2024", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified_age_gap",
            "common_notions_proposed": ["Integers and operations", "Fractions, decimals and percentages", "Algebraic expressions and equations", "Geometry and measurement", "Statistics and probability"],
            "benin_only_proposed": ["Historical CM2 language-in-mathematics support", "Local finance and problem-solving contexts"],
            "international_only_proposed": ["MYP strands and Standard/Extended challenge", "NCERT Grade 6 patterns, prime numbers and fractions"],
            "retained_order_proposed": ["Review CM1 prerequisites", "Number operations before algebra", "Algebra before geometry", "Geometry before statistics", "Modelling at year end"],
            "age_note": "The project specification describes CM2 as approximately 10–11 years and MYP 1 as ages 11–12; these planning ages are not independently certified equivalences. On 2027-01-01 the user approved the disclosed school-designed route: CM2 remains the primary class, MYP strands are optional challenge/enrichment only, and the entry test plus teacher review govern placement. No standard is silently lowered and no MYP 1 content or accreditation is claimed."
        },
        "uncertainty": "CM2 and IFADEM sources are historical. The IB summary explicitly provides no specific or suggested year-by-year content, and complete MYP guides are reserved. NCERT Grade 6 is search metadata only. The approved school-designed route resolves the design treatment of the CM2/MYP 1 gap; it does not certify an official age or content correspondence.",
        "modules": [
            M("Numbers and operations", "Nombres et opérations", [
                T("Large numbers and mental strategies", "Grands nombres et stratégies mentales", "review"),
                T("Integers and operations", "Nombres entiers et opérations"),
                T("Factors and multiples", "Diviseurs et multiples"),
                T("Prime numbers", "Nombres premiers"),
                T("Number theory problems", "Problèmes de théorie des nombres", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "multi_digit_multiplication"]),
            M("Fractions, decimals and percentages", "Fractions, décimaux et pourcentages", [
                T("Factors and multiples", "Diviseurs et multiples", "review"),
                T("Fraction operations", "Opérations sur les fractions"),
                T("Decimal operations", "Opérations décimales"),
                T("Percentages", "Pourcentages"),
                T("Finance and shopping problems", "Problèmes de finances et d’achats", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "decimal_division"]),
            M("Algebra", "Algèbre", [
                T("Percentages", "Pourcentages", "review"),
                T("Algebraic expressions", "Expressions algébriques"),
                T("Equations and inequalities", "Équations et inéquations"),
                T("Functions and patterns", "Fonctions et motifs"),
                T("Unknowns and relationships", "Inconnues et relations", "practice"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_division"]),
            M("Geometry and measurement", "Géométrie et mesures", [
                T("Functions and patterns", "Fonctions et motifs", "review"),
                T("Area and volume", "Aire et volume"),
                T("Coordinates", "Coordonnées"),
                T("Transformations and symmetry", "Transformations et symétrie"),
                T("Geometric design", "Conception géométrique", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Statistics and probability", "Statistiques et probabilité", [
                T("Geometry and measurement", "Géométrie et mesures", "review"),
                T("Data representation", "Représentation des données"),
                T("Measures of spread", "Mesures de dispersion"),
                T("Probability", "Probabilité"),
                T("Data investigation", "Investigation sur les données", "practice"),
            ], ["advanced_mental_operations", "decimal_division", "mental_visualisation"]),
            M("Consolidation", "Consolidation", [
                T("Statistics and probability", "Statistiques et probabilité", "review"),
                T("Multi-step mathematical modelling", "Modélisation mathématique à plusieurs étapes"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "decimal_division"]),
        ],
    },
    {
        "number": 8, "code": "G7", "beninese_class": "6e", "grade": "7",
        "page_total": 112, "number_ceiling": 999999999,
        "international_reference": "NCERT Grade 7 Part II is partial; IB MYP 2 is a framework reference only. No certified 6e/G7 mapping.",
        "continuity_review": [["CM2 integers, percentages and equations", "Nombres entiers, pourcentages et équations au CM2"], ["Geometry, statistics and mathematical modelling", "Géométrie, statistiques et modélisation mathématique"]],
        "source_ids": ["PDA_BENIN_6E_UNOFFICIAL", "NCERT_CLASS7_2025", "IB_MYP_MATH_2017", "IB_MYP_SUBJECT_PAGE", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Rational numbers and operations", "Algebraic reasoning", "Geometry and measurement", "Functions and proportionality", "Statistics and probability"],
            "benin_only_proposed": ["Unverified third-party 6e guide leads", "Local problem contexts; not certified curriculum content"],
            "international_only_proposed": ["MYP 2 framework challenge", "NCERT Grade 7 Part II topics"],
            "retained_order_proposed": ["Review CM2 prerequisites", "Rational numbers before algebra", "Algebra before geometry", "Functions/proportionality before statistics", "Modelling at year end"],
            "age_note": "6e/G7 may overlap the MYP age band, but overlap is not an official MYP 2 content mapping; placement remains entry-test based."
        },
        "uncertainty": "A third-party Beninese 6e guide lead mentioning a revised October 2020 edition was not certified. PDA-BENIN is an unofficial aggregator read only in its first chunk. NCERT Grade 7 evidence is Part II metadata only; MYP provides no year-by-year content. No complete current official Beninese/NCERT/CBSE/Oxford mapping is claimed.",
        "modules": [
            M("Number systems and operations", "Systèmes de nombres et opérations", [
                T("Integers and number theory", "Nombres entiers et théorie des nombres", "review"),
                T("Rational numbers", "Nombres rationnels"),
                T("Operations with rational numbers", "Opérations avec les nombres rationnels"),
                T("Order of operations", "Priorité des opérations"),
                T("Estimation and reasoning", "Estimation et raisonnement", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "multi_digit_multiplication"]),
            M("Algebraic reasoning", "Raisonnement algébrique", [
                T("Rational numbers", "Nombres rationnels", "review"),
                T("Algebraic expressions", "Expressions algébriques"),
                T("Linear equations", "Équations du premier degré"),
                T("Inequalities", "Inéquations"),
                T("Real-life equations", "Équations de situations réelles", "integration"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_division"]),
            M("Geometry and measurement", "Géométrie et mesures", [
                T("Linear equations", "Équations du premier degré", "review"),
                T("Angles and triangles", "Angles et triangles"),
                T("Area and volume", "Aire et volume"),
                T("Congruence and similarity", "Congruence et similitude"),
                T("Geometric reasoning", "Raisonnement géométrique", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Functions and proportionality", "Fonctions et proportionnalité", [
                T("Geometry and measurement", "Géométrie et mesures", "review"),
                T("Ratios and rates", "Ratios et taux"),
                T("Proportional relationships", "Relations de proportionnalité"),
                T("Linear functions", "Fonctions linéaires"),
                T("Graphs and models", "Graphiques et modèles", "integration"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_multiplication"]),
            M("Statistics and probability", "Statistiques et probabilité", [
                T("Functions and proportionality", "Fonctions et proportionnalité", "review"),
                T("Data collection and sampling", "Collecte et échantillonnage"),
                T("Measures of centre and spread", "Tendances centrales et dispersion"),
                T("Probability models", "Modèles de probabilité"),
                T("Interpreting investigations", "Interprétation des investigations", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Consolidation", "Consolidation", [
                T("Statistics and probability", "Statistiques et probabilité", "review"),
                T("Mathematical modelling", "Modélisation mathématique"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "decimal_division"]),
        ],
    },
    {
        "number": 9, "code": "G8", "beninese_class": "5e", "grade": "8",
        "page_total": 112, "number_ceiling": 9999999999,
        "international_reference": "NCERT Grade 8 parts are partial; IB MYP 3 is a framework reference only. No certified 5e/G8 mapping.",
        "continuity_review": [["6e rational numbers, equations and proportional relationships", "Nombres rationnels, équations et proportionnalité en 6e"], ["Geometry, functions, statistics and modelling", "Géométrie, fonctions, statistiques et modélisation"]],
        "source_ids": ["PDA_BENIN_5E_UNOFFICIAL", "NCERT_CLASS8_2025", "IB_MYP_MATH_2017", "IB_MYP_SUBJECT_PAGE", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Rational numbers and algebra", "Functions and proportions", "Geometry and trigonometry", "Mensuration and coordinates", "Statistics and probability"],
            "benin_only_proposed": ["Unverified third-party 5e guide leads", "Local contexts; not certified curriculum content"],
            "international_only_proposed": ["MYP 3 framework challenge", "NCERT Grade 8 proportional reasoning and algebra"],
            "retained_order_proposed": ["Review 6e prerequisites", "Algebra before functions", "Functions before geometry", "Trigonometry after similarity", "Statistics and modelling at year end"],
            "age_note": "5e/G8 is treated as an MYP 3 framework comparison only; no official year-specific MYP content or age equivalence is asserted."
        },
        "uncertainty": "The 5e guide lead dates to July 2006 in third-party material and is not certified. PDA-BENIN is unofficial and only partly read. NCERT Grade 8 evidence is partial, and MYP supplies no MYP 3 content sequence. Trigonometry and other placement choices are approved school-design choices only; official sources and certified correspondences remain pending.",
        "modules": [
            M("Rational numbers and algebra", "Nombres rationnels et algèbre", [
                T("Rational numbers and equations", "Nombres rationnels et équations", "review"),
                T("Operations with fractions and decimals", "Opérations sur les fractions et décimaux"),
                T("Algebraic manipulation", "Manipulation algébrique"),
                T("Systems of equations", "Systèmes d’équations"),
                T("Reasoning with unknowns", "Raisonnement avec les inconnues", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "multi_digit_multiplication"]),
            M("Functions and proportions", "Fonctions et proportions", [
                T("Systems of equations", "Systèmes d’équations", "review"),
                T("Ratios and rates", "Ratios et taux"),
                T("Direct proportion", "Proportionnalité directe"),
                T("Linear functions", "Fonctions linéaires"),
                T("Graphing relationships", "Graphiques des relations", "integration"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_division"]),
            M("Geometry and trigonometry", "Géométrie et trigonométrie", [
                T("Linear functions", "Fonctions linéaires", "review"),
                T("Triangles and congruence", "Triangles et congruence"),
                T("Similarity", "Similitude"),
                T("Introduction to trigonometry", "Introduction à la trigonométrie"),
                T("Measuring with ratios", "Mesures avec les ratios", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Mensuration and coordinates", "Mensuration et coordonnées", [
                T("Trigonometry introduction", "Introduction à la trigonométrie", "review"),
                T("Area and surface area", "Aire et aire de surface"),
                T("Volume", "Volume"),
                T("Coordinates and distance", "Coordonnées et distance"),
                T("Spatial problem solving", "Résolution de problèmes spatiaux", "integration"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_multiplication"]),
            M("Statistics and probability", "Statistiques et probabilité", [
                T("Mensuration and coordinates", "Mensuration et coordonnées", "review"),
                T("Sampling and bias", "Échantillonnage et biais"),
                T("Measures of centre and spread", "Tendances centrales et dispersion"),
                T("Conditional probability introduction", "Introduction à la probabilité conditionnelle"),
                T("Data analysis", "Analyse de données", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Consolidation", "Consolidation", [
                T("Statistics and probability", "Statistiques et probabilité", "review"),
                T("Mathematical modelling", "Modélisation mathématique"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "decimal_division"]),
        ],
    },
    {
        "number": 10, "code": "G9", "beninese_class": "4e", "grade": "9",
        "page_total": 116, "number_ceiling": 99999999999,
        "international_reference": "NCERT Grade 9 Part I is partial; CBSE portal and IB MYP 4 do not provide a certified year mapping.",
        "continuity_review": [["5e algebra, functions and trigonometry", "Algèbre, fonctions et trigonométrie en 5e"], ["Mensuration, coordinates, statistics and modelling", "Mensuration, coordonnées, statistiques et modélisation"]],
        "source_ids": ["PDA_BENIN_4E_UNOFFICIAL", "NCERT_CLASS9_2026", "CBSE_CURRICULUM_PORTAL", "IB_MYP_MATH_2017", "IB_MYP_SUBJECT_PAGE", "OLD_EDITION_AUDIT"],
        "correspondence": {
            "mapping_status": "proposed_not_certified",
            "common_notions_proposed": ["Algebra and number", "Functions and graphs", "Geometry and trigonometry", "Mensuration and vectors", "Statistics and probability"],
            "benin_only_proposed": ["Unverified third-party 4e guide leads", "Local contexts; not certified curriculum content"],
            "international_only_proposed": ["MYP 4 framework challenge", "NCERT Grade 9 polynomials, circles, mensuration and probability"],
            "retained_order_proposed": ["Review 5e prerequisites", "Algebra before functions", "Functions before geometry", "Geometry/mensuration before statistics", "Integrated modelling at year end"],
            "age_note": "4e/G9 is compared with the MYP 4 framework only; no official MYP 4 content sequence, CBSE class mapping or Oxford equivalence is asserted."
        },
        "uncertainty": "The 4e guide lead is not certified; PDA-BENIN is unofficial and only partly read. NCERT Grade 9 evidence is Part I metadata only, the CBSE portal has no certified class mapping, and MYP provides no year-by-year content. No complete current official Beninese/NCERT/CBSE/Oxford mapping is claimed; polynomial, quadratic and vector placement is an approved school-design choice only.",
        "modules": [
            M("Algebra and number", "Algèbre et nombres", [
                T("Algebra and rational numbers", "Algèbre et nombres rationnels", "review"),
                T("Polynomial expressions", "Expressions polynomiales"),
                T("Factorisation", "Factorisation"),
                T("Quadratic equations introduction", "Introduction aux équations du second degré"),
                T("Algebraic reasoning", "Raisonnement algébrique", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "multi_digit_multiplication"]),
            M("Functions and graphs", "Fonctions et graphiques", [
                T("Polynomial expressions and factorisation", "Expressions polynomiales et factorisation", "review"),
                T("Quadratic functions", "Fonctions du second degré"),
                T("Graph transformations", "Transformations de graphiques"),
                T("Systems and models", "Systèmes et modèles"),
                T("Graphing and interpretation", "Graphiques et interprétation", "integration"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_division"]),
            M("Geometry and trigonometry", "Géométrie et trigonométrie", [
                T("Quadratic functions", "Fonctions du second degré", "review"),
                T("Triangles and similarity", "Triangles et similitude"),
                T("Trigonometric ratios", "Ratios trigonométriques"),
                T("Circle geometry", "Géométrie du cercle"),
                T("Geometric proofs and applications", "Démonstrations et applications géométriques", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Mensuration and vectors", "Mensuration et vecteurs", [
                T("Trigonometry and circles", "Trigonométrie et cercles", "review"),
                T("Area and volume", "Aire et volume"),
                T("Coordinates and vectors", "Coordonnées et vecteurs"),
                T("Distance and direction", "Distance et direction"),
                T("Spatial models", "Modèles spatiaux", "integration"),
            ], ["advanced_mental_operations", "decimal_division", "multi_digit_multiplication"]),
            M("Statistics and probability", "Statistiques et probabilité", [
                T("Mensuration and vectors", "Mensuration et vecteurs", "review"),
                T("Data analysis", "Analyse de données"),
                T("Probability and distributions introduction", "Introduction à la probabilité et aux distributions"),
                T("Decision making with data", "Prise de décision avec les données"),
                T("Statistical investigations", "Investigations statistiques", "practice"),
            ], ["advanced_mental_operations", "decimal_multiplication", "mental_visualisation"]),
            M("Consolidation", "Consolidation", [
                T("Statistics and probability", "Statistiques et probabilité", "review"),
                T("Integrated mathematical modelling", "Modélisation mathématique intégrée"),
                T("Mixed review and final preparation", "Révision mixte et préparation du bilan", "integration"),
            ], ["advanced_mental_operations", "decimal_multiplication", "decimal_division"]),
        ],
    },
]
