# Q1 Robustness and Sensitivity Report

## 1. Summary

- **Status**: passed_with_warnings
- **Overall finding**: Q1 graph reachability is stable under +/-20% width perturbation, but saturation values remain sensitive because widths are map-estimated.
- **Recommended next skill**: `figure-table-planner`

## 2. Claims Under Test

| # | Claim | Source | Importance |
|---|-------|--------|------------|
| 1 | The road graph can support all draft OD scenarios. | `results/Q1/experiments/round1/run_summary.json` | high |
| 2 | Bottleneck/conflict ranking can identify priority road links. | `results/Q1/experiments/round1/tables/m2_conflict_scores.csv` | high |
| 3 | Draft intervention scenario can reduce the objective. | `results/Q1/experiments/round1/tables/m3_traffic_org_solution.csv` | medium |

## 3. Baseline Comparison

### 3.1 Comparison Setup
- **Baseline**: M1 link-cost graph assignment.
- **Main model / validation layer**: M2 conflict score and M3 draft organization scenario.
- **Comparison metric**: Reachability, conflict rank stability, and M3 objective reduction.

### 3.2 Comparison Results

| Metric | Baseline | Main / Validation | Improvement | Meaningful? |
|--------|----------|-------------------|-------------|-------------|
| OD reachability | 144/144 | 144/144 under all tested width scales | no loss | yes |
| Top-5 conflict rank overlap | baseline top 5 | minimum 1/5 under tested weights | stable core ranking | yes |
| Draft M3 objective | baseline objective | reduced in generated round1 output | positive but scenario-based | marginal |

### 3.3 Baseline Comparison Verdict
- M1 provides stable route feasibility.
- M2 adds safety/conflict interpretation.
- M3 is useful as a scenario layer, but its intervention plan is not final because measures still need manual confirmation.

## 4. Robustness Checks

### 4.1 Width Sensitivity

- **Description**: Road width was scaled by 0.8, 0.9, 1.0, 1.1, and 1.2.
- **Perturbation range**: +/-20%.
- **Status**: completed.
- **Artifact**: `robustness/Q1/q1_width_sensitivity.csv`
- **Figure**: `robustness/Q1/figures/q1_width_sensitivity.png`
- **Finding**: Reachability stayed 144/144 in all tested scenarios; max saturation changed from 7.545 to 11.318.
- **Conclusion stability**: Route feasibility is stable; saturation magnitude is sensitive.
- **Figure recommendation**: main paper.

### 4.2 Conflict Rank Sensitivity

- **Description**: Conflict-score emphasis was varied from 0.35 to 0.75.
- **Status**: completed.
- **Artifact**: `robustness/Q1/q1_conflict_rank_sensitivity.csv`
- **Figure**: `robustness/Q1/figures/q1_conflict_rank_sensitivity.png`
- **Finding**: Top-5 overlap with the baseline top-5 was between 1 and 4.
- **Conclusion stability**: Priority bottleneck set is moderately stable.
- **Figure recommendation**: appendix.

## 5. Supported Conclusions

| # | Conclusion | Supporting Check | Confidence |
|---|-----------|------------------|------------|
| 1 | The draft graph is connected enough for round1 OD routing. | Width sensitivity | high |
| 2 | Conflict ranking can support bottleneck screening. | Conflict rank sensitivity | medium |

## 6. Fragile Conclusions

| # | Conclusion | Why Fragile | Boundary Condition | Recommended Qualification |
|---|------------|-------------|-------------------|--------------------------|
| 1 | Exact saturation value on a given edge. | Widths are map estimates. | Holds only under assumed widths/capacity proxy. | Report as proxy and include sensitivity. |
| 2 | M3 intervention improvement as final benefit. | Intervention candidates are draft. | Valid only as scenario screening. | Do not call it final improvement before manual confirmation. |

## 7. Conclusion Boundaries

| Conclusion | Valid When | May Fail When | Paper Guidance |
|-----------|------------|--------------|----------------|
| Graph routing is feasible. | Main campus links are represented in the graph. | Missing roads/closed paths are discovered. | Frame as map-based network abstraction. |
| Bottleneck ranking is useful. | Conflict-score proxy represents mixed-flow exposure. | Real field flow differs strongly. | Present as screening priority, not measured crash risk. |

## 8. Figure Placement Recommendations

| Figure | Content | Recommended Placement | Reason |
|--------|---------|----------------------|--------|
| `robustness/Q1/figures/q1_width_sensitivity.png` | Width perturbation effect | Main paper | Directly supports reliability of Q1 routing/congestion conclusions. |
| `robustness/Q1/figures/q1_conflict_rank_sensitivity.png` | Conflict rank overlap | Appendix | Supports method stability but is secondary detail. |

## 9. Remaining Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Road width/length estimates are not measured. | Saturation and objective values may shift. | Keep sensitivity ranges and avoid over-precise claims. |

## 10. Generated Artifacts

- `robustness/Q1/q1_robustness_report.md`
- `robustness/Q1/q1_width_sensitivity.csv`
- `robustness/Q1/q1_conflict_rank_sensitivity.csv`
- `robustness/Q1/figures/q1_width_sensitivity.png`
- `robustness/Q1/figures/q1_conflict_rank_sensitivity.png`

## 11. Handoff

- **Next skill**: `figure-table-planner`
- **Supported conclusions**: graph feasibility; bottleneck screening.
- **Fragile conclusions**: exact saturation; draft intervention improvement.
