# Section Artifact Mapping

| Section Draft | Primary Sources | Numerical Source |
|---|---|---|
| `paper/sections/abstract.md` | Q1-Q3 solution packages; final result analyses | Q1/Q2/Q3 `frozen_numbers.json` |
| `paper/sections/problem_restatement.md` | Problem parse; solution packages | none |
| `paper/sections/problem_analysis.md` | Problem classification; model assumptions; solution packages | none |
| `paper/sections/assumptions.md` | `planning/model_assumptions.md`; Q1-Q3 method explanations | none |
| `paper/sections/symbols.md` | `planning/symbol_table.md`; Q1-Q3 method explanations | none |
| `paper/sections/data_preprocessing.md` | `workspace/data/data_report.md`; `workspace/data/data_clean/data_quality_audit.md` | none |
| `paper/sections/q1.md` | `results/Q1/reports/q1_solution_package_for_writer.md`; `methods/Q1/q1_final_method_explanation.md`; `robustness/Q1/q1_robustness_report.md` | `results/Q1/reports/frozen_numbers.json` |
| `paper/sections/q2.md` | `results/Q2/reports/q2_solution_package_for_writer.md`; `methods/Q2/q2_final_method_explanation.md`; `robustness/Q2/q2_robustness_report.md` | `results/Q2/reports/frozen_numbers.json` |
| `paper/sections/q3.md` | `results/Q3/reports/q3_solution_package_for_writer.md`; `methods/Q3/q3_final_method_explanation.md`; `robustness/Q3/q3_robustness_report.md` | `results/Q3/reports/frozen_numbers.json` |
| `paper/sections/q4.md` | Q1-Q3 solution packages only | Q1/Q2/Q3 `frozen_numbers.json` |
| `paper/sections/robustness.md` | Q1-Q3 robustness reports | Q1/Q2/Q3 `frozen_numbers.json` |
| `paper/sections/strengths_limitations.md` | Model assumptions; solution packages; robustness reports | Q3 `frozen_numbers.json` for invalid fleet status |
| `paper/sections/conclusion.md` | Q1-Q3 solution packages; frozen numbers | Q1/Q2/Q3 `frozen_numbers.json` |

## Incomplete or Risky Items

| Item | Status | Action |
|---|---|---|
| Q4 final gated package | missing | Current Q4 section is a traceable synthesis draft, not a fully gated final Q4 model section. |
| Paper-ready figures under `paper/figures/` | ready | Nine Type 3 paper figures have been generated as SVG+PNG; see `paper/figures/figure_manifest.json`. |
| `paper/figures/render_check.log` | ready | Render check has been run for all nine paper figures; all entries are marked passed. |
| Exact college-level population counts | missing | Do not use college bar-chart values as exact demand weights. |
| Shuttle fleet size | blocked | Requires calibrated shuttle boarding demand; keep `INVALID_UNCALIBRATED_DEMAND`. |
