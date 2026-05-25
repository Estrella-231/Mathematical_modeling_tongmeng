# Q4 Robustness and Sensitivity Report

## 1. Summary

- **Status**: blocked_by_upstream_results
- **Overall finding**: Q4 is a recommendation synthesis task and cannot be robustly checked until Q1-Q3 final result tables and sensitivity ranges are frozen.
- **Recommended next skill**: `figure-table-planner` for Q1-Q3; Q4 remains blocked.

## 2. Claims Under Test

| # | Claim | Source | Importance |
|---|-------|--------|------------|
| 1 | Q4 recommendations must cite Q1-Q3 outputs only. | `methods/Q4/q4_method_candidates.md` | high |
| 2 | Q4 must not invent capacity, fleet, cost, or improvement numbers. | `planning/model_assumptions.md` | high |

## 3. Baseline Comparison

### 3.1 Comparison Setup
- **Baseline**: not applicable.
- **Main model**: Q4 evidence-traceability recommendation template.
- **Comparison metric**: traceability completeness after Q1-Q3 result freeze.

### 3.2 Comparison Results

| Metric | Baseline | Main Model | Improvement | Meaningful? |
|--------|----------|------------|-------------|-------------|
| Traceable quantitative claims | not available | blocked until Q1-Q3 final outputs exist | not yet testable | not yet |

### 3.3 Baseline Comparison Verdict
- Q4 robustness cannot be completed in round1.
- This is expected and safe: Q4 should wait rather than create unsupported policy claims.

## 4. Robustness Checks

### 4.1 Traceability Check

- **Description**: Verify every Q4 number cites a Q1/Q2/Q3 final result row.
- **Status**: planned.
- **Artifact**: planned `paper/sections/q4_traceability_table.md`.
- **Figure**: not applicable.
- **Finding**: not run because upstream final result tables do not yet exist.
- **Conclusion stability**: not yet testable.
- **Figure recommendation**: not needed.

## 5. Supported Conclusions

| # | Conclusion | Supporting Check | Confidence |
|---|-----------|------------------|------------|
| 1 | Q4 should remain blocked before upstream freeze. | Q4 method candidate pool and assumptions document | high |

## 6. Fragile Conclusions

| # | Conclusion | Why Fragile | Boundary Condition | Recommended Qualification |
|---|------------|-------------|-------------------|--------------------------|
| 1 | Any one-page management recommendation written now. | It would lack frozen Q1-Q3 numerical evidence. | Valid only after final result analysis exists. | Do not write final Q4 text yet. |

## 7. Conclusion Boundaries

| Conclusion | Valid When | May Fail When | Paper Guidance |
|-----------|------------|--------------|----------------|
| Q4 can synthesize Q1-Q3. | Q1-Q3 result tables and robustness ranges are frozen. | Upstream results remain draft or warning-only. | Build a traceability table before writing prose. |

## 8. Figure Placement Recommendations

| Figure | Content | Recommended Placement | Reason |
|--------|---------|----------------------|--------|
| none | Q4 has no robustness figure yet. | not needed | Wait for Q1-Q3 final evidence. |

## 9. Remaining Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Q4 written before Q1-Q3 freeze. | Unsupported management recommendation. | Keep Q4 blocked until final result analysis and solution package exist. |

## 10. Generated Artifacts

- `robustness/Q4/q4_robustness_report.md`

## 11. Handoff

- **Next skill**: `figure-table-planner` for Q1-Q3.
- **Supported conclusions**: Q4 must wait for upstream result freeze.
- **Fragile conclusions**: any Q4 numerical recommendation before final result analysis.
