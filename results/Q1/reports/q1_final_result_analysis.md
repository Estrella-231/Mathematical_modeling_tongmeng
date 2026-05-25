# Q1 Final Result Analysis

## 1. Method Selection Summary

- **Final selected method**: M1 Link-Cost Graph Assignment as the core route-pressure model, with M2 Mixed-Flow Conflict Score as the safety/bottleneck validation layer.
- **Final status**: ready for paper use with geometry warnings.
- **Selection criteria**: OD reachability, route/diversion output, bottleneck interpretability, robustness under width uncertainty, and paper traceability.

### Candidate Method Outcomes

| Method | Final Status | Evidence-Based Reason |
|--------|--------------|----------------------|
| M1 Link-Cost Graph Assignment | CHOSEN | Reached all 144/144 modeled OD scenarios and produces OD paths, link flows, and pressure maps. |
| M2 Mixed-Flow Conflict Score | CHOSEN as validation | Identifies high-conflict links using the M1 flow table; top conflict edge is also E024, aligning with the saturation screen. |
| M3 Multi-Objective Traffic Organization | BACKUP scenario | Gives a draft 5.8843% objective reduction, but intervention candidates are not field-confirmed, so it cannot be used as final policy benefit. |

## 2. Final Results

### Key Numerical Outputs

| Result | Value | Interpretation |
|--------|-------|----------------|
| Reachable OD scenarios | 144 / 144 | The cleaned graph is connected enough for all modeled Q1 OD assignments. |
| Average path cost proxy | 779.807 | Relative route-effort indicator under the current map-based graph. |
| Maximum path cost proxy | 2002.6 | Longest modeled route-effort proxy among OD scenarios. |
| Maximum saturation proxy | 9.0545 | Screening signal for bottleneck intensity, not a measured traffic ratio. |
| Top saturation edge | E024 | Main priority link under the M1 pressure screen. |
| Total conflict score | 3605.0856 | Link-level mixed-flow conflict proxy from M2. |
| Top conflict edge | E024 | M2 validates E024 as a shared pressure/safety priority. |
| Top-5 conflict share | 0.2222 | Top five links account for 22.22% of total conflict score. |
| Draft M3 objective improvement | 5.8843% | Scenario-only evidence; not a final implemented benefit. |

### Final Figures

- `results/Q1/experiments/round1/figures/m1_network_paths.png`: shows modeled OD route pressure over the campus graph; supports the claim that route pressure can be mapped and bottleneck corridors can be screened.
- `robustness/Q1/figures/q1_width_sensitivity.png`: shows reachability remains 144/144 for width scales 0.8-1.2, while maximum saturation changes from 11.3181 to 7.5454; supports the claim that connectivity is stable but saturation magnitude is width-sensitive.
- `results/Q1/experiments/round1/figures/m2_conflict_map.png`: shows conflict-score intensity over the network; supports safety-oriented bottleneck validation.
- `robustness/Q1/figures/q1_conflict_rank_sensitivity.png`: appendix figure showing top-5 bottleneck overlap ranging from 1 to 4 under conflict-weight changes.

### Final Tables

- `results/Q1/experiments/round1/tables/m1_od_paths.csv`: confirms all OD paths are reachable and records path edge sequences.
- `results/Q1/experiments/round1/tables/m1_link_flows.csv`: aggregates assigned OD pressure by edge and identifies high-pressure links.
- `results/Q1/experiments/round1/tables/m2_bottleneck_rank.csv`: ranks mixed-flow bottlenecks and supports the priority-link list.
- `robustness/Q1/q1_width_sensitivity.csv`: records width-scale sensitivity; main robustness table.
- `results/Q1/experiments/round1/tables/m3_weight_sensitivity.csv`: scenario-only appendix table for draft organization sensitivity.

## 3. Result Quality Assessment

- **Confidence level**: medium.
- **Stable findings**:
  - The graph is connected for the modeled OD set.
  - E024 is a consistent priority link across M1 saturation and M2 conflict scoring.
  - Reachability is stable under tested width perturbations.
- **Limitations**:
  - Road geometry, width, and capacity are map-estimated.
  - Saturation and conflict are proxy metrics, not field observations.
  - M3's 5.8843% improvement is a draft scenario and must not be written as final policy effectiveness.
- **Stability evidence**:
  - Width scale 0.8-1.2 keeps reachability at 144/144.
  - Top saturation edge remains E024 under all tested width scales.
  - Conflict top-5 overlap varies, so detailed lower-ranked bottlenecks need qualification.

## 4. Paper Writing Support

### Supported Claims

- The cleaned campus road graph supports all 144 modeled OD scenarios - supported by `m1_od_paths.csv` and `q1_width_sensitivity.csv`.
- E024 should be treated as the main Q1 priority bottleneck in the current model - supported by M1 top saturation and M2 top conflict edge.
- Q1 route-pressure conclusions are usable as relative screening results - supported by M1 outputs and robustness sensitivity.

### Claims to Avoid or Qualify

- Do not claim exact measured congestion or observed traffic volume.
- Do not claim M3's 5.8843% improvement as final intervention benefit.
- Do not claim the bottleneck list is complete without field confirmation of road widths and actual peak flows.

### Figure Placement Suggestions

- `results/Q1/experiments/round1/figures/m1_network_paths.png` -> Q1 Results Analysis.
- `robustness/Q1/figures/q1_width_sensitivity.png` -> Robustness Analysis.
- `results/Q1/experiments/round1/figures/m2_conflict_map.png` -> Q1 Results or Appendix as validation.
- `robustness/Q1/figures/q1_conflict_rank_sensitivity.png` -> Appendix.

### Table Placement Suggestions

- `results/Q1/experiments/round1/tables/m1_before_after_metrics.csv` -> Q1 result summary table.
- `results/Q1/experiments/round1/tables/m2_bottleneck_rank.csv` -> Q1 priority-bottleneck table.
- `robustness/Q1/q1_width_sensitivity.csv` -> robustness table or summarized in text.

## 5. Handoff

- **Ready for**: `solution-package-builder`.
- **Pending items**:
  - Paper-quality copies of Q1 figures under `paper/figures/`.
  - Field confirmation of road widths and bottleneck locations before making engineering-level claims.
  - Q4 synthesis should use only relative Q1 conclusions unless field data are added.
