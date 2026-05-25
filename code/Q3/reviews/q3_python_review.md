# Q3 Python Code Review

> **Status**: passed_with_warnings  
> **Reviewer**: python-code-reviewer  
> **Date**: 2026-05-25 14:50:00 +08:00  
> **Scripts reviewed**: `code/Q3/q3_m1_stop_loop.py`, `code/Q3/q3_m2_timetable_fleet.py`, `code/Q3/q3_m3_hub_spoke.py`, `code/Q3/run_all.py`, shared helpers under `code/common/`

## Pass Items (>=5 REQUIRED - concrete, file:line cited)

1. PASS `code/Q3/q3_m1_stop_loop.py:28-31` reads only cleaned candidate-stop, building-demand, node, and edge tables.
2. PASS `code/Q3/q3_m1_stop_loop.py:49-74` implements greedy stop selection from `covered_buildings` and building demand proxy, matching the planned Q3 M1 set-cover heuristic.
3. PASS `code/Q3/q3_m1_stop_loop.py:77-99` builds a route order using graph shortest paths rather than arbitrary straight-line ordering.
4. PASS `code/Q3/q3_m1_stop_loop.py:110-116` saves selected stops, route sequence, coverage metrics, and figures under `results/Q3/experiments/round1/`.
5. PASS `code/Q3/q3_m2_timetable_fleet.py:27-28` reads shuttle parameters and OD scenarios from clean data only.
6. PASS `code/Q3/q3_m2_timetable_fleet.py:42-73` explicitly separates raw OD pressure from shuttle boarding demand and blocks fleet estimation when no capture rate or calibrated demand exists.
7. PASS `code/Q3/q3_m2_timetable_fleet.py:87-93` writes timetable, fleet-status, load-factor, and calibration-required tables even when fleet sizing is blocked.
8. PASS `code/Q3/q3_m2_timetable_fleet.py:103-110` records `fleet_estimate_status = INVALID_UNCALIBRATED_DEMAND` and missing calibration fields in metrics.
9. PASS `code/Q3/q3_m3_hub_spoke.py:27-29` reads candidate stops and the shared road graph, keeping the backup hub-spoke screening tied to Q1 topology.
10. PASS `code/Q3/run_all.py:25-36` writes Q3 `run_summary.json` and records Q3 M2 as blocked rather than producing a false vehicle count.
11. PASS Fresh verification ran `python code/Q3/run_all.py`; `results/Q3/experiments/round1/run_summary.json` reports Q3 M2 as `blocked` with `INVALID_UNCALIBRATED_DEMAND`.

## Failed / Repaired Items

| # | File:line | Issue | Action taken | Status |
|---|---|---|---|---|
| 1 | none | No Q3 runtime, path, or artifact-generation failures found during this review. | No code change made by reviewer. | passed |

## Remaining Risks

- `code/Q3/q3_m1_stop_loop.py:27` keeps `pending_confirm` stops with a warning; selected stops still require manual feasibility and interference review.
- `code/Q3/q3_m2_timetable_fleet.py:42-73` correctly blocks fleet sizing, so final vehicle count remains unavailable until shuttle capture rate or calibrated boarding demand is supplied.
- `code/Q3/q3_m3_hub_spoke.py:32-35` chooses a hub by covered-building count; this is a backup screening heuristic, not a final network design.
- Shuttle `cost_per_km` is still missing from clean data, so monetary operating cost is not computed.

## Run Instructions

```bash
python code/Q3/run_all.py
```

## Expected Outputs

- `results/Q3/experiments/round1/tables/m1_selected_stops.csv`
- `results/Q3/experiments/round1/tables/m1_route_sequence.csv`
- `results/Q3/experiments/round1/tables/m2_demand_calibration_required.csv`
- `results/Q3/experiments/round1/tables/m3_hub_route_assignment.csv`
- `results/Q3/experiments/round1/figures/*.png`
- `results/Q3/experiments/round1/run_summary.json`

## Recommended Next Skill

- `robustness-checker`
