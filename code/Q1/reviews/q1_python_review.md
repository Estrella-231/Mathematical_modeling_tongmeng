# Q1 Python Code Review

> **Status**: passed_with_warnings  
> **Reviewer**: python-code-reviewer  
> **Date**: 2026-05-25 14:50:00 +08:00  
> **Scripts reviewed**: `code/Q1/q1_m1_graph_assignment.py`, `code/Q1/q1_m2_conflict_score.py`, `code/Q1/q1_m3_traffic_org.py`, `code/Q1/run_all.py`, shared helpers under `code/common/`

## Pass Items (>=5 REQUIRED - concrete, file:line cited)

1. PASS `code/Q1/q1_m1_graph_assignment.py:24-26` reads only cleaned data files through `read_csv(...)`, matching the Q1 data contract for nodes, edges, and OD scenarios.
2. PASS `code/Q1/q1_m1_graph_assignment.py:90-92` saves OD paths, link flows, and before-after metrics as CSV files under `results/Q1/experiments/round1/tables/`.
3. PASS `code/Q1/q1_m1_graph_assignment.py:95-96` saves Q1 M1 figures to `results/Q1/experiments/round1/figures/`, so outputs are not console-only.
4. PASS `code/Q1/q1_m2_conflict_score.py:22-25` maps M2 to the planned input fields and optionally uses the M1 link-flow table when available.
5. PASS `code/Q1/q1_m2_conflict_score.py:50-55` writes conflict-score tables and figures using the expected round1 output structure.
6. PASS `code/Q1/q1_m3_traffic_org.py:20-27` explicitly depends on M1/M2 outputs, preserving the planned execution order instead of recomputing hidden inputs.
7. PASS `code/Q1/q1_m3_traffic_org.py:52-57` writes the draft traffic-organization solution, sensitivity table, and figures to portable CSV/PNG artifacts.
8. PASS `code/Q1/run_all.py:25-33` generates Q1 `run_summary.json` with method entries and clean-data input references.
9. PASS `code/common/io_utils.py:32-53` centralizes clean-data reads under `workspace/data/data_clean/`; no Q1 script writes to `workspace/data/data_raw/`.
10. PASS Fresh verification ran `python code/Q1/run_all.py` and produced `results/Q1/experiments/round1/run_summary.json` with M1-M3 statuses `success_with_warning`.

## Failed / Repaired Items

| # | File:line | Issue | Action taken | Status |
|---|---|---|---|---|
| 1 | none | No Q1 runtime, path, or artifact-generation failures found during this review. | No code change made by reviewer. | passed |

## Remaining Risks

- `code/Q1/q1_m1_graph_assignment.py:75-81` uses capacity proxies from map-estimated widths; final paper claims require geometry sensitivity.
- `code/Q1/q1_m3_traffic_org.py:29-38` uses a draft intervention threshold scenario; it is useful for screening but not a confirmed traffic-management plan.
- Conflict score in `code/Q1/q1_m2_conflict_score.py:31-37` is a proxy, not microscopic pedestrian/e-bike simulation.

## Run Instructions

```bash
python code/Q1/run_all.py
```

## Expected Outputs

- `results/Q1/experiments/round1/tables/m1_od_paths.csv`
- `results/Q1/experiments/round1/tables/m1_link_flows.csv`
- `results/Q1/experiments/round1/tables/m2_conflict_scores.csv`
- `results/Q1/experiments/round1/tables/m3_traffic_org_solution.csv`
- `results/Q1/experiments/round1/figures/*.png`
- `results/Q1/experiments/round1/run_summary.json`

## Recommended Next Skill

- `robustness-checker`
