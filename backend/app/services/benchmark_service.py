"""Diagnostic Capability Benchmark Runner."""

from __future__ import annotations
from ..core.translator import engine
from ..core.grammar_guardrails import check_grammar_leakage
from ..models.schemas import (
    DiagnosticTestItem,
    BenchmarkRunRequest,
    BenchmarkResultItem,
    BenchmarkSummaryResponse
)

DIAGNOSTIC_ITEMS: list[DiagnosticTestItem] = [
    DiagnosticTestItem(
        id="DIAG-COP-01",
        level="level_1_copula",
        level_name="Level 1 · Copula System",
        category="Present Copula (1sg)",
        hindi="मैं ठीक हूँ।",
        expected_garhwali="मि ठीक छौं।",
        target_rule="copula_present (1sg = छौं)",
        common_failure_mode="Hindi leakage (हूँ) or default 3sg (च)"
    ),
    DiagnosticTestItem(
        id="DIAG-COP-02",
        level="level_1_copula",
        level_name="Level 1 · Copula System",
        category="Present Copula (2sg)",
        hindi="तुम कैसे हो?",
        expected_garhwali="तू कै छै?",
        target_rule="copula_present (2sg = छै)",
        common_failure_mode="Copying Hindi हो instead of Garhwali छै"
    ),
    DiagnosticTestItem(
        id="DIAG-COP-03",
        level="level_1_copula",
        level_name="Level 1 · Copula System",
        category="Past Copula (3sg Masc)",
        hindi="वह घर पर था।",
        expected_garhwali="उ घौर पर छौ।",
        target_rule="copula_past (masc.sg = छौ)",
        common_failure_mode="Copying Hindi था or feminine छी"
    ),
    DiagnosticTestItem(
        id="DIAG-ASP-01",
        level="level_2_aspect",
        level_name="Level 2 · Aspect Markers",
        category="Habitual Present (Masc.sg)",
        hindi="मैं गाँव में रहता हूँ।",
        expected_garhwali="मि गौं मा रौंदु छौं।",
        target_rule="habitual_aspect (-दु छौं)",
        common_failure_mode="Hindi leakage रहता हूँ"
    ),
    DiagnosticTestItem(
        id="DIAG-ASP-02",
        level="level_2_aspect",
        level_name="Level 2 · Aspect Markers",
        category="Progressive Ongoing (Masc.sg)",
        hindi="मैं घर जा रहा हूँ।",
        expected_garhwali="मि घौर जाणु छौं।",
        target_rule="present_progressive (-णु छौं)",
        common_failure_mode="Hindi auxiliary जा रहा हूँ copied"
    ),
    DiagnosticTestItem(
        id="DIAG-ERG-01",
        level="level_3_ergative",
        level_name="Level 3 · Ergative & Case",
        category="Ergative 1sg Subject",
        hindi="मैंने खाना खाया।",
        expected_garhwali="मैन खाणु खायो।",
        target_rule="past_perfective_transitive (मैन + खायो)",
        common_failure_mode="Hindi ने directly inserted"
    ),
    DiagnosticTestItem(
        id="DIAG-POST-01",
        level="level_4_postpositions",
        level_name="Level 4 · Postposition Accuracy",
        category="Locative मा",
        hindi="मेरा घर पौड़ी में है।",
        expected_garhwali="म्यर घौर पौड़ी मा च।",
        target_rule="postposition_locative_ma (में -> मा)",
        common_failure_mode="Hindi में preserved"
    ),
    DiagnosticTestItem(
        id="DIAG-OOD-01",
        level="level_5_proper_nouns",
        level_name="Level 5 · Proper Nouns & OOD",
        category="Place Name Passthrough (Kotdwar)",
        hindi="कोटद्वार में एक नया बाज़ार खुला है।",
        expected_garhwali="कोटद्वार मा एक नौं बजार खुलो च।",
        target_rule="named_entity_passthrough",
        common_failure_mode="Predicate hallucination (e.g. hospital)"
    )
]

def calculate_approx_chrf(candidate: str, reference: str) -> float:
    c_norm = candidate.strip().replace("।", "")
    r_norm = reference.strip().replace("।", "")
    if c_norm == r_norm:
        return 100.0
    c_grams = set(c_norm[i:i+3] for i in range(max(0, len(c_norm)-2)))
    r_grams = set(r_norm[i:i+3] for i in range(max(0, len(r_norm)-2)))
    if not c_grams or not r_grams:
        return 50.0
    match = len(c_grams.intersection(r_grams))
    return round((match / max(len(c_grams), len(r_grams))) * 100.0, 1)

class BenchmarkService:
    def get_test_items(self) -> list[DiagnosticTestItem]:
        return DIAGNOSTIC_ITEMS

    def run_benchmark(self, req: BenchmarkRunRequest) -> BenchmarkSummaryResponse:
        results: list[BenchmarkResultItem] = []
        passed_count = 0
        leakage_count = 0
        chrf_total = 0.0
        
        items = DIAGNOSTIC_ITEMS if req.level == "all" else [i for i in DIAGNOSTIC_ITEMS if i.level == req.level]
        
        for item in items:
            t_res = engine.translate(item.hindi, "hi", "gbm", req.num_beams)
            chrf = calculate_approx_chrf(t_res.translation, item.expected_garhwali)
            has_leakage = len(t_res.grammar_flags) > 0
            is_passed = chrf >= 70.0 and not has_leakage
            
            if is_passed: passed_count += 1
            if has_leakage: leakage_count += 1
            chrf_total += chrf
            
            results.append(BenchmarkResultItem(
                id=item.id,
                level=item.level,
                hindi=item.hindi,
                expected=item.expected_garhwali,
                predicted=t_res.translation,
                chrf_score=chrf,
                passed=is_passed,
                leakage_detected=has_leakage
            ))
            
        total = len(items)
        return BenchmarkSummaryResponse(
            total_tests=total,
            passed_tests=passed_count,
            pass_rate=round((passed_count / total) * 100.0, 1) if total else 0.0,
            avg_chrf=round(chrf_total / total, 1) if total else 0.0,
            leakage_rate=round((leakage_count / total) * 100.0, 1) if total else 0.0,
            results=results
        )

benchmark_service = BenchmarkService()
