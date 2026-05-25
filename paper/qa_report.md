# QA Report

## Overall Status

- **QA Status**: failed
- **Final Assembly Allowed**: false
- **Date**: 2026-05-25 16:58:00 +08:00
- **Scope**: pre-submission QA for `paper/sections/`, `paper/figures/`, Q1-Q3 frozen results, and workflow dashboard.

This QA pass cannot approve final assembly because the two sibling audit reports required by Gate G6 are missing. The report still records concrete preflight checks so the next audit steps can proceed without losing context.

## Sibling Auditor Status (Gate G6 prerequisite)

| Auditor | Report Path | Verdict |
|---|---|---|
| consistency-auditor | `paper/audits/cross_media_consistency_audit.md` | MISSING |
| completeness-auditor | `paper/audits/completeness_audit.md` | MISSING |
| quality-assurance-auditor | `paper/qa_report.md` | FAILED |

**Cross-auditor verdict**: ONE_OR_MORE_FAILED. Final assembly is blocked.

## Pass Items

1. Q1-Q3 figure generation is traceable and render-checked: `planning/progress_dashboard.md:80` records nine Type 3 figures under `paper/figures/`, and `paper/figures/figure_table_mapping.md:24` states all nine render-log entries passed.
2. Q1 paper figures have explicit source lineage: `paper/figures/figure_table_mapping.md:12` maps Fig.Q1.1 to `results/Q1/experiments/round1/tables/m1_link_flows.csv`.
3. Q2 paper figures preserve the confirmed-vs-pending capacity distinction: `paper/figures/figure_table_mapping.md:14` maps Fig.Q2.1 to the zone capacity table and states the separation claim.
4. Q3 does not report final fleet size: `paper/sections/q3.md:39` keeps `INVALID_UNCALIBRATED_DEMAND` and states that final vehicle count and headway are not reported.
5. Q1-Q3 writer gates exist in the writing summary: `paper/sections/writing_summary.json:21`, `:28`, and `:35` show final method explanations are present for Q1-Q3.
6. Q4 is explicitly not treated as a gated final model section: `paper/sections/writing_summary.json:42` records missing Q4 final method explanation, and `paper/sections/section_artifact_mapping.md:23` labels the Q4 package as missing.
7. The workflow dashboard keeps G5 non-final: `planning/progress_dashboard.md:95` marks `FIGURES_READY_WITH_GAPS`, not final submission-ready.

## Workflow Completeness Check

| Check | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Candidate method pool | PASS | PASS | PASS | PASS |
| Method iteration log | PASS | PASS | PASS | PASS |
| Experiment report(s) | PASS | PASS | PASS | JUSTIFIED EXCEPTION: synthesis only |
| Final method explanation | PASS | PASS | PASS | FAIL |
| Final result analysis | PASS | PASS | PASS | FAIL |
| Solution package | PASS | PASS | PASS | FAIL |
| Robustness report | PASS | PASS | PASS | PASS: traceability robustness |
| Figure-table plan | PASS | PASS | PASS | PASS |
| Paper section | PASS | PASS | PASS | PARTIAL SYNTHESIS ONLY |

## Three Critical Rules Check

| Rule | Q1 | Q2 | Q3 | Q4 | Status |
|---|---|---|---|---|---|
| Rule 1: Paper method matches final method explanation | PASS | PASS | PASS | FAIL: no Q4 final method explanation | BLOCKING |
| Rule 2: Paper results come from final result analysis | PASS | PASS | PASS | FAIL: no Q4 final result analysis | BLOCKING |
| Rule 3: Solution package exists and was used | PASS | PASS | PASS | FAIL: no Q4 solution package | BLOCKING |

## Subquestion Coverage

| Subquestion | Answered in paper | Model exists | Results exist | Robustness exists | Status |
|---|---|---|---|---|---|
| Q1 | YES | YES | YES | YES | Complete with geometry warnings |
| Q2 | YES | YES | YES | YES | Complete with parking confirmation warnings |
| Q3 | YES | YES for spatial route | YES for route/coverage; fleet blocked | YES | Partial for fleet/headway |
| Q4 | YES as management synthesis | NO independent final model | NO independent final result | YES traceability report | Partial synthesis only |

## Blocking Issues

| # | Issue | Affects | Why it matters | Repair skill |
|---|---|---|---|---|
| 1 | `paper/audits/cross_media_consistency_audit.md` is missing. | Gate G6 | QA is not allowed to substitute for the cross-media number/file/symbol audit. | `consistency-auditor` |
| 2 | `paper/audits/completeness_audit.md` is missing. | Gate G6 | QA cannot approve final assembly until the completeness auditor confirms claimed artifacts exist and are substantive. | `completeness-auditor` |
| 3 | Q4 has no independent final method explanation, final result analysis, or solution package. | Q4 finalization | Current Q4 is correctly written as traceable synthesis only, but it cannot satisfy the full delivery chain as a final model section. | `final-method-explainer`, `result-report-generator`, `solution-package-builder` for Q4, or keep Q4 explicitly as non-model synthesis |

## Minor Issues

| # | Issue | Affects | Repair skill |
|---|---|---|---|
| 1 | `paper/sections/section_artifact_mapping.md` still needs periodic refresh after future figure or audit changes. | Paper packaging | `paper-section-writer` or `quality-assurance-auditor` rerun |
| 2 | The final Word document has not been assembled, so figures are generated but not inserted into the `.docx` template. | Submission packaging | `solution-package-builder` or document assembly workflow |

## Unsupported Claims

No new unsupported numerical claims were detected in this QA preflight. Important downgraded claims remain in place:

| Claim area | Status |
|---|---|
| Q1 saturation and conflict scores | Reported as proxy metrics, not field measurements. |
| Q2 draft capacity | Kept separate from confirmed capacity. |
| Q3 fleet/headway | Blocked by `INVALID_UNCALIBRATED_DEMAND`; no final vehicle count is reported. |
| Q4 roadmap | Framed as traceable governance synthesis, not an independent numerical model. |

## Fabrication Risks

| # | Risk | Location | Evidence |
|---|---|---|---|
| 1 | False final-assembly approval if QA ignores sibling auditors. | Gate G6 | Both sibling reports are missing. |
| 2 | Treating Q4 roadmap as a final independent model. | `paper/sections/q4.md`; `paper/sections/writing_summary.json` | Q4 lacks final method/result/package gates. |

## Artifact Traceability Spot Check

| Paper claim | Source artifact | Traceable? |
|---|---|---|
| `E024` is the priority Q1 pressure edge. | `results/Q1/reports/frozen_numbers.json`; `paper/figures/q1_network_pressure.png`; `paper/figures/figure_table_mapping.md` | YES |
| Confirmed parking capacity is `3009` bikes and draft capacity is `4325` bikes. | `results/Q2/reports/frozen_numbers.json`; `paper/figures/q2_capacity_by_zone.png` | YES |
| Q2 capacity range is `2407-3439` confirmed and `3460-4945` draft. | `results/Q2/reports/frozen_numbers.json`; `paper/figures/q2_capacity_footprint_sensitivity.png` | YES |
| Q3 selected stops are `ST01, ST09, ST10, ST07, ST08`. | `results/Q3/reports/frozen_numbers.json`; `paper/figures/q3_stop_coverage.png`; `paper/figures/q3_route_map.png` | YES |
| Q3 final fleet size cannot be reported. | `results/Q3/reports/frozen_numbers.json`; `paper/sections/q3.md:39` | YES |

## Repair Plan

1. **BLOCKING**: Run `consistency-auditor` to create `paper/audits/cross_media_consistency_audit.md`.
2. **BLOCKING**: Run `completeness-auditor` to create `paper/audits/completeness_audit.md`.
3. **BLOCKING / DECISION**: Either keep Q4 explicitly as traceable synthesis in the final paper, or build full Q4 final artifacts using `final-method-explainer`, `result-report-generator`, and `solution-package-builder`.
4. **AFTER REPAIRS**: Rerun `quality-assurance-auditor`.
5. **ONLY IF ALL THREE AUDITORS PASS**: Proceed to final Word assembly.

## Recommended Next Skill

- **Next**: `consistency-auditor`
- **Then**: `completeness-auditor`
- **Then**: rerun `quality-assurance-auditor`
