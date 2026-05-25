# Model Code Analysis

> Generated: 2026-05-25 14:28:20 +08:00  
> Skill: `model-code-analyzer`  
> Status: READY FOR PYTHON CODE GENERATION WITH WARNINGS  
> Scope: Q1-Q3 round1 executable experiment plan. Q4 remains blocked until Q1-Q3 results are frozen.

## 1. Implementation Target

| Item | Setting |
|---|---|
| Language | Python |
| Round | `round1` |
| Purpose | First reproducible implementation of the PoC-validated Q1-Q3 method route |
| Rationale | Existing PoC scripts are Python; current environment check confirmed Python and scientific packages. |
| Random seed | `2026` |
| Runtime expectation | Under 5 minutes for Q1-Q3 on draft campus data. |
| Core dependencies | `python`, `pandas`, `numpy`, `matplotlib`; use standard-library `heapq`, `json`, `csv`, `logging` where possible. |

Warnings that must be preserved in code outputs:

| Warning | Required code behavior |
|---|---|
| Road length/width are map estimates. | Expose geometry and capacity sensitivity parameters. |
| Parking zones include confirmed, pending, and no-parking records. | Produce confirmed-only and draft/scenario capacity summaries separately. |
| Candidate stops are `pending_confirm`. | Allow selected stops to be filtered/excluded by feasibility and interference fields. |
| Shuttle demand is not calibrated. | Do not calculate final fleet size unless shuttle capture rate or calibrated boarding demand exists. |
| `cost_per_km` is blank. | Use vehicle-km or relative cost only; no currency operating cost. |
| Q4 has no frozen upstream results. | Do not generate final Q4 recommendation in round1. |

## 2. Shared Data Contract

Clean data root: `workspace/data/data_clean/`

| File | Required columns | Used by |
|---|---|---|
| `network_nodes.csv` | `node_id`, `name`, `type`, `x`, `y`, `zone` | Q1, Q3 |
| `road_edges.csv` | `edge_id`, `from_node`, `to_node`, `length_m`, `width_m`, `direction`, `passable_modes`, `bottleneck_flag` | Q1, Q3 |
| `od_demand_scenarios.csv` | `scenario_id`, `period`, `origin`, `destination`, `demand_low`, `demand_mid`, `demand_high` | Q1, Q3 |
| `building_demand.csv` | `building_id`, `name`, `type`, `population_proxy`, `peak_period_weight`, `main_periods` | Q2, Q3 |
| `parking_zones.csv` | `zone_id`, `name`, `area_m2`, `excluded_area_m2`, `effective_area_m2`, `nearest_building`, `fire_lane_clear`, `service_radius_m` | Q2 |
| `candidate_stops.csv` | `stop_id`, `node_id`, `name`, `x`, `y`, `feasible`, `interference_level`, `covered_buildings`, `service_radius_m` | Q3 |
| `shuttle_params.csv` | `param`, `value`, `unit`, `confidence` | Q3 |
| `class_schedule.csv` | `period_id`, `start_time`, `end_time`, `duration_min` | Q1, Q3 narrative/context |

Shared helper logic should be placed in `code/common/` if implementation creates reusable functions:

| Helper | Responsibility |
|---|---|
| `io_utils.py` | read CSV, write CSV/JSON, create round folders, write logs |
| `graph_utils.py` | build graph from nodes/edges, shortest path, path length, edge lookup |
| `metrics_utils.py` | save metrics, scenario summaries, warning registry |
| `plot_utils.py` | common map scatter/edge plotting and bar charts |

## 3. Required Output Structure

Every subquestion must write results under:

```text
results/Qx/experiments/round1/
|-- figures/
|   |-- m1_*.png
|   |-- m2_*.png
|   |-- m3_*.png
|   `-- comparison_*.png
|-- tables/
|   |-- m1_*.csv
|   |-- m2_*.csv
|   |-- m3_*.csv
|   `-- comparison_table.csv
|-- metrics/
|   |-- m1_metrics.json
|   |-- m2_metrics.json
|   |-- m3_metrics.json
|   `-- comparison_metrics.json
|-- logs/
|   |-- m1_run.log
|   |-- m2_run.log
|   `-- m3_run.log
`-- run_summary.json
```

If a method is not executed because a required parameter is missing, still record a metrics JSON with:

```json
{
  "status": "blocked",
  "reason": "missing_required_parameter",
  "missing": ["shuttle_capture_rate_mid"],
  "warnings": []
}
```

## 4. `run_summary.json` Schema

Each `results/Qx/experiments/round1/run_summary.json` must contain:

```json
{
  "question": "Qx",
  "round": "round1",
  "execution_timestamp": "ISO-8601 timestamp with +08:00 offset",
  "implementation_target": "python",
  "random_seed": 2026,
  "methods": [
    {
      "method_id": "M1",
      "method_name": "method_name",
      "role": "chosen|backup|blocked",
      "script": "code/Qx/script_name.py",
      "status": "success|success_with_warning|blocked|failed",
      "execution_time_seconds": 0.0,
      "input_files": [],
      "output_files": [],
      "figure_files": [],
      "metrics_summary": {},
      "errors": [],
      "warnings": []
    }
  ],
  "comparison": {},
  "data_inputs": [],
  "environment": {
    "python_version": "",
    "key_dependencies": ["pandas", "numpy", "matplotlib"]
  },
  "data_warnings": [],
  "source_documents": [
    "planning/model_assumptions.md",
    "planning/symbol_table.md",
    "workspace/data/data_clean/data_quality_audit.md"
  ]
}
```

## 5. Code Folder Layout

```text
code/
|-- common/
|   |-- io_utils.py
|   |-- graph_utils.py
|   |-- metrics_utils.py
|   `-- plot_utils.py
|-- Q1/
|   |-- README.md
|   |-- q1_m1_graph_assignment.py
|   |-- q1_m2_conflict_score.py
|   |-- q1_m3_traffic_org.py
|   `-- run_all.py
|-- Q2/
|   |-- README.md
|   |-- q2_m1_spatial_capacity.py
|   |-- q2_m2_capacity_allocation.py
|   |-- q2_m3_hotspot_pressure.py
|   `-- run_all.py
|-- Q3/
|   |-- README.md
|   |-- q3_m1_stop_loop.py
|   |-- q3_m2_timetable_fleet.py
|   |-- q3_m3_hub_spoke.py
|   `-- run_all.py
`-- model-code-analyzer.md
```

Do not create Q4 executable code in round1. Q4 can receive only a placeholder README stating that it waits for frozen Q1-Q3 outputs.

## 6. Q1 Code Logic - Road Network Diversion And Mixed Traffic

### Methods To Implement In Round1

| Method | Role | Script |
|---|---|---|
| M1 Link-Cost Graph Assignment + Before-After Scenario Simulation | chosen baseline/main | `code/Q1/q1_m1_graph_assignment.py` |
| M2 Mixed-Flow Conflict Score on Bottleneck Links | backup / validation layer | `code/Q1/q1_m2_conflict_score.py` |
| M3 Multi-Objective Traffic Organization Optimization | backup / scenario layer | `code/Q1/q1_m3_traffic_org.py` |

### Q1-M1: Link-Cost Graph Assignment

1. Input:
   - `network_nodes.csv`: node coordinates and names.
   - `road_edges.csv`: edge topology, length, width, direction, passable modes, bottleneck flag.
   - `od_demand_scenarios.csv`: OD demand by period and scenario.
2. Processing:
   - Validate that all OD nodes exist in the graph.
   - Build directed graph. Respect `direction` if possible; otherwise use both directions with a warning.
   - Compute baseline generalized edge cost from length, width, bottleneck flag, and mode penalty.
   - For each OD-period-demand scenario, compute shortest path and assigned flow.
   - Aggregate link flow, saturation proxy, OD path length, and unreachable OD count.
   - Apply a small predefined scenario layer only if it is explicitly encoded in parameters; otherwise record baseline-only status.
3. Tables:
   - `results/Q1/experiments/round1/tables/m1_od_paths.csv`
   - `results/Q1/experiments/round1/tables/m1_link_flows.csv`
   - `results/Q1/experiments/round1/tables/m1_before_after_metrics.csv`
4. Metrics:
   - `m1_metrics.json`: reachability, average path length, max path length, max saturation proxy, warning count.
5. Figures:
   - `figures/m1_network_paths.png`
   - `figures/m1_link_saturation.png`
6. Log:
   - `logs/m1_run.log`

### Q1-M2: Mixed-Flow Conflict Score

1. Input:
   - `road_edges.csv`.
   - Optional Q1-M1 link flow table if available.
2. Processing:
   - Compute width factor, bottleneck factor, mode-mix factor, and length exposure.
   - If M1 flow exists, use assigned flow as exposure; otherwise use proxy exposure from bottleneck and length.
   - Rank edges by conflict score and summarize top bottlenecks.
3. Tables:
   - `tables/m2_conflict_scores.csv`
   - `tables/m2_bottleneck_rank.csv`
4. Metrics:
   - `metrics/m2_metrics.json`: total conflict score, top edge, top score, top-5 share.
5. Figures:
   - `figures/m2_conflict_bar.png`
   - `figures/m2_conflict_map.png`

### Q1-M3: Multi-Objective Traffic Organization

1. Input:
   - Q1-M1 path/link-flow outputs.
   - Q1-M2 conflict outputs.
   - Optional intervention candidate parameters; if absent, use a clearly labeled draft scenario, not a final plan.
2. Processing:
   - Define objective as weighted travel/capacity/conflict score.
   - Evaluate candidate changes such as separation or edge penalty reduction only where encoded.
   - Produce before-after comparison and weight-sensitivity table.
3. Tables:
   - `tables/m3_traffic_org_solution.csv`
   - `tables/m3_weight_sensitivity.csv`
4. Metrics:
   - `metrics/m3_metrics.json`: objective base, objective plan, improvement percent, changed edges.
5. Figures:
   - `figures/m3_tradeoff_curve.png`
   - `figures/m3_selected_measures.png`

## 7. Q2 Code Logic - Parking Capacity And Pressure

### Methods To Implement In Round1

| Method | Role | Script |
|---|---|---|
| M1 Hard-Constraint Spatial Capacity Accounting | chosen baseline/main | `code/Q2/q2_m1_spatial_capacity.py` |
| M2 Capacity Allocation + Service-Radius Optimization | backup | `code/Q2/q2_m2_capacity_allocation.py` |
| M3 Hotspot Pressure Evaluation And Zone Grading | backup / reporting layer | `code/Q2/q2_m3_hotspot_pressure.py` |

### Q2-M1: Hard-Constraint Spatial Capacity

1. Input:
   - `parking_zones.csv`.
   - parking footprint parameters: baseline from problem statement, plus compact/conservative sensitivity.
2. Processing:
   - Exclude records with `fire_lane_clear = no_parking`.
   - Compute capacity from `effective_area_m2 / footprint`.
   - Separate confirmed capacity from draft capacity including `pending_confirm`.
   - Run footprint sensitivity.
3. Tables:
   - `tables/m1_zone_capacity.csv`
   - `tables/m1_capacity_sensitivity.csv`
4. Metrics:
   - `metrics/m1_metrics.json`: confirmed capacity, draft capacity, no-parking count, sensitivity bounds.
5. Figures:
   - `figures/m1_capacity_by_zone.png`
   - `figures/m1_capacity_sensitivity.png`

### Q2-M2: Capacity Allocation + Service Radius

1. Input:
   - Q2-M1 capacity output.
   - `building_demand.csv`.
   - `parking_zones.csv`.
2. Processing:
   - Use `nearest_building` and service radius as draft allocation proxy.
   - Allocate demand to feasible zones without exceeding capacity.
   - Record unmet demand, served demand, overload status, and service coverage.
   - If distance matrix is unavailable, mark output as proxy-based.
3. Tables:
   - `tables/m2_capacity_allocation.csv`
   - `tables/m2_zone_overload.csv`
4. Metrics:
   - `metrics/m2_metrics.json`: served demand, unmet demand, coverage ratio, proxy warning.
5. Figures:
   - `figures/m2_supply_demand.png`
   - `figures/m2_overload_ratio.png`

### Q2-M3: Hotspot Pressure And Zone Grading

1. Input:
   - Q2-M1 capacity output.
   - `building_demand.csv`.
   - Optional Q2-M2 allocation output.
2. Processing:
   - Compute pressure ratio for each zone.
   - Grade zones as overloaded/tight/balanced/spare using documented thresholds.
   - Rank hotspots and identify zones needing strict management.
3. Tables:
   - `tables/m3_hotspot_pressure.csv`
   - `tables/m3_zone_grade.csv`
4. Metrics:
   - `metrics/m3_metrics.json`: overloaded count, maximum pressure, top zone, threshold definitions.
5. Figures:
   - `figures/m3_pressure_distribution.png`
   - `figures/m3_hotspot_grade.png`

## 8. Q3 Code Logic - Shuttle Stops, Routes, Fleet, And Timetable

### Methods To Implement In Round1

| Method | Role | Script |
|---|---|---|
| M1 Set-Covering Stop Selection + Shortest-Loop Route Heuristic | chosen spatial baseline | `code/Q3/q3_m1_stop_loop.py` |
| M2 Scenario-Based Timetable And Fleet Sizing | chosen service baseline, fleet blocked until demand calibrated | `code/Q3/q3_m2_timetable_fleet.py` |
| M3 Simplified Hub-and-Spoke / Loop-Plus-Branch Screening | backup | `code/Q3/q3_m3_hub_spoke.py` |

### Q3-M1: Set-Covering Stop Selection + Loop Heuristic

1. Input:
   - `candidate_stops.csv`.
   - `building_demand.csv`.
   - `network_nodes.csv`, `road_edges.csv`.
2. Processing:
   - Parse `covered_buildings` into stop-building incidence.
   - Filter infeasible stops if field is set to `no`; keep `pending_confirm` with warning.
   - Greedily select stops to maximize covered demand subject to stop count or marginal gain.
   - Build a loop order using shortest-path distances between selected stop nodes.
3. Tables:
   - `tables/m1_selected_stops.csv`
   - `tables/m1_route_sequence.csv`
   - `tables/m1_coverage_metrics.csv`
4. Metrics:
   - `metrics/m1_metrics.json`: selected stop count, coverage ratio, selected stop IDs, route length proxy.
5. Figures:
   - `figures/m1_stop_coverage.png`
   - `figures/m1_route_map.png`

### Q3-M2: Timetable And Fleet Sizing

1. Input:
   - Q3-M1 route sequence and selected stops.
   - `shuttle_params.csv`: capacity, speed, dwell time, max wait.
   - `od_demand_scenarios.csv`.
   - Optional calibrated parameters: `shuttle_capture_rate_low/mid/high` or direct shuttle boarding demand.
2. Processing:
   - Compute route length and cycle time from selected route.
   - Compute raw OD pressure by period, but never treat it directly as shuttle boardings.
   - If no shuttle capture rate or calibrated boarding demand exists, output blocked fleet metrics:
     `fleet_estimate=INVALID_UNCALIBRATED_DEMAND`.
   - If calibrated demand exists, compute headway, departures, load factor, and minimum vehicle count.
   - Use relative vehicle-km cost if `cost_per_km` is missing.
3. Tables:
   - `tables/m2_timetable.csv`
   - `tables/m2_fleet_sizing.csv`
   - `tables/m2_load_factor.csv`
   - `tables/m2_demand_calibration_required.csv` if blocked.
4. Metrics:
   - `metrics/m2_metrics.json`: cycle time, raw OD pressure, calibrated shuttle demand status, fleet estimate status.
5. Figures:
   - `figures/m2_headway_by_period.png` only if calibrated demand exists.
   - `figures/m2_cycle_time_components.png`.

### Q3-M3: Hub-Spoke / Loop-Plus-Branch Screening

1. Input:
   - `candidate_stops.csv`.
   - `network_nodes.csv`, `road_edges.csv`.
   - Optional Q3-M1 selected stops and route metrics.
2. Processing:
   - Choose one or more candidate hubs from central stops or high-coverage stops.
   - Compute graph distances from hubs to candidate stops.
   - Summarize access distance, uncovered stops/buildings, and route screening metrics.
3. Tables:
   - `tables/m3_hub_route_assignment.csv`
   - `tables/m3_route_costs.csv`
4. Metrics:
   - `metrics/m3_metrics.json`: reachable stop count, average hub distance, max hub distance.
5. Figures:
   - `figures/m3_hub_spoke_scheme.png`
   - `figures/m3_coverage_vs_cost.png`

## 9. Q4 Handling

Q4 is not implemented as an executable numerical model in round1.

Allowed artifact:

```text
code/Q4/README.md
```

The README should state:

- Q4 waits for frozen Q1-Q3 result tables and sensitivity ranges.
- Q4 may later generate `paper/sections/q4_traceability_table.md`.
- No capacity, fleet, improvement, or cost number may be created directly in Q4.

## 10. Round1 Execution Order

```text
1. Q1 M1 graph assignment
2. Q1 M2 conflict score
3. Q1 M3 traffic organization scenario
4. Q2 M1 spatial capacity
5. Q2 M2 capacity allocation
6. Q2 M3 hotspot pressure
7. Q3 M1 stop-loop selection
8. Q3 M2 timetable/fleet status
9. Q3 M3 hub-spoke screening
10. Write per-question run_summary.json files
```

Q3 M2 must not produce a final fleet number unless calibrated shuttle demand exists.

## 11. Reproducibility Requirements

| Requirement | Rule |
|---|---|
| Seed | Use `2026` in every script that uses randomness. |
| Paths | Use paths relative to repository root; no absolute user-only paths inside generated scripts. |
| Logs | Every script writes a log under `results/Qx/experiments/round1/logs/`. |
| Warnings | Data warnings must appear in metrics JSON and `run_summary.json`. |
| Idempotence | Re-running scripts should overwrite only `results/Qx/experiments/round1/`, never raw or clean data. |
| Traceability | Each output table should include source IDs such as `edge_id`, `zone_id`, `stop_id`, or `scenario_id`. |

## 12. Validation Checklist For Code Generator

Before calling the implementation complete, verify:

| Check | Required evidence |
|---|---|
| Q1 scripts run | `results/Q1/experiments/round1/run_summary.json` exists with M1-M3 entries. |
| Q2 scripts run | `results/Q2/experiments/round1/run_summary.json` exists with M1-M3 entries. |
| Q3 scripts run safely | `results/Q3/experiments/round1/run_summary.json` exists; M2 is blocked or calibrated, not falsely final. |
| Output structure exists | Each Q1-Q3 round folder has `figures`, `tables`, `metrics`, `logs`. |
| Warnings preserved | Geometry, parking, stop feasibility, and shuttle demand warnings appear in summaries. |
| No Q4 overclaiming | Q4 has no independent numerical results. |

## 13. Handoff

Recommended next skill: `python-model-code-generator`.

Handoff package:

| Artifact | Path |
|---|---|
| Code analysis | `code/model-code-analyzer.md` |
| Method pools | `methods/Q1/q1_method_candidates.md`, `methods/Q2/q2_method_candidates.md`, `methods/Q3/q3_method_candidates.md`, `methods/Q4/q4_method_candidates.md` |
| Clean data | `workspace/data/data_clean/` |
| Data audit | `workspace/data/data_clean/data_quality_audit.md` |
| Symbol table | `planning/symbol_table.md` |
| Assumptions | `planning/model_assumptions.md` |

The generator should implement Python scripts only after preserving the invalid-fleet guard for Q3 M2.
