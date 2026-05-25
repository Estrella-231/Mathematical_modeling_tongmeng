# Q4 Figure and Table Plan

## 1. Figure Inventory

### Type 3 - Paper Figures (MUST appear in paper)

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status | Caption |
|----|-------|------|-----------------|-----------------|---------------|--------|---------|
| Fig.Q4.1 | Integrated micro-traffic governance roadmap | workflow / policy diagram | Q4 recommendations should integrate Q1 road diversion, Q2 parking governance, and Q3 shuttle service into a staged campus governance plan. | Planned from final Q1-Q3 result analysis; source files missing: `results/Q1/reports/q1_final_result_analysis.md`, `results/Q2/reports/q2_final_result_analysis.md`, `results/Q3/reports/q3_final_result_analysis.md` | Integrated Governance / Q4 | planned; blocked | Caption must trace each recommendation to an upstream result and avoid adding unsupported new numbers. |

### Type 2 - Comparison Figures (MAY appear in paper)

| ID | Title | Type | Comparison | Source Artifact | Paper Section (if used) | Status | Caption |
|----|-------|------|------------|-----------------|-------------------------|--------|---------|
| Fig.Q4.C1 | Scenario comparison: baseline, infrastructure, organization, shuttle | comparison schematic | Compares policy bundles qualitatively once Q1-Q3 results are frozen. | Planned from final Q1-Q3 result tables and final method explanations. | Q4 Method Selection or Appendix | planned; blocked | Caption must state whether the comparison is qualitative or quantitatively supported. |

### Type 1 - Diagnostic Figures (Internal use, NOT for paper)

| ID | Title | Type | Diagnostic Purpose | Source Artifact | Status |
|----|-------|------|--------------------|-----------------|--------|
| Fig.Q4.D1 | Evidence coverage diagnostic | diagnostic matrix | Check whether every Q4 recommendation has at least one upstream evidence source. | Planned from `planning/model_assumptions.md`, `methods/Q1/q1_figure_table_plan.md`, `methods/Q2/q2_figure_table_plan.md`, `methods/Q3/q3_figure_table_plan.md`, and final result analyses. | planned; blocked by final results |

### Type 4 - Appendix Figures (Reference from main text)

| ID | Title | Type | Claim Supported | Source Artifact | Status |
|----|-------|------|-----------------|-----------------|--------|
| Fig.Q4.A1 | Full recommendation dependency graph | appendix workflow | Supplementary traceability from Q4 actions back to Q1-Q3 models, data warnings, and robustness evidence. | Planned from final Q1-Q3 result reports and `planning/model_assumptions.md`. | planned; blocked |

## 2. Table Inventory

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status |
|----|-------|------|-----------------|-----------------|---------------|--------|
| Table Q4.1 | Evidence traceability matrix for governance actions | comparison_table | Every governance action must trace to Q1, Q2, or Q3 evidence and show its data-confidence level. | Planned from final Q1-Q3 result analysis files and current figure-table plans. | Q4 Integrated Results | planned; blocked |
| Table Q4.2 | Staged implementation policy matrix | model_result_table | The final answer should separate immediate low-risk actions, data-dependent actions, and long-term infrastructure actions. | Planned from frozen Q1-Q3 recommendations and limitations. | Q4 Recommendation Section | planned; blocked |
| Table Q4.3 | Data-confidence and implementation-risk register | data_summary_table | Q4 must preserve warnings about map-estimated geometry, pending parking zones, and uncalibrated shuttle demand. | `workspace/data/data_clean/data_quality_audit.md`; `planning/model_assumptions.md`; `robustness/Q4/q4_robustness_report.md` | Model Limitations / Q4 | exists as source; table not rendered |

## 3. Existing vs Planned Summary

- Existing figures: 0 final Q4 figures.
- Planned figures: 4 total (Type 1: 1, Type 2: 1, Type 3: 1, Type 4: 1), all blocked by final Q1-Q3 result freeze.
- Existing tables: 0 final Q4 tables; source warning documents exist.
- Planned tables: 3 tables, all dependent on frozen Q1-Q3 outputs.

## 4. Missing Artifacts

| Artifact | Type | Reason Needed | Blocking? |
|----------|------|---------------|-----------|
| `results/Q1/reports/q1_final_result_analysis.md` | source report | Needed to trace road-diversion actions into Q4. | Yes |
| `results/Q2/reports/q2_final_result_analysis.md` | source report | Needed to trace parking actions into Q4. | Yes |
| `results/Q3/reports/q3_final_result_analysis.md` | source report | Needed to trace shuttle actions into Q4. | Yes |
| `paper/figures/q4_governance_roadmap.png` | Type 3 | Final integrated policy figure for the paper. | Yes for final paper |
| `paper/tables/q4_evidence_traceability.csv` or equivalent | comparison_table | Ensures Q4 does not introduce unsupported recommendations. | Yes for final Q4 writing |

## 5. Visual Risks

- Q4 has no independent numerical model result yet; all visuals must be traceability and integration visuals until Q1-Q3 final analyses exist.
- A decorative roadmap without upstream evidence would weaken the paper. Use a traceable matrix/roadmap instead.
- Do not introduce final fleet size, final parking capacity, or final road-control benefit in Q4 unless those values are frozen upstream.

## 6. Handoff

- Next skill: `final-method-explainer` before `paper-section-writer`.
- Ready figures for paper: none.
- Figures needing generation/improvement: `paper/figures/q4_governance_roadmap.png`, after Q1-Q3 final result analyses exist.
- Blocking condition: Q4 table/figure generation should wait for final method explanations and final result analyses for Q1-Q3.
