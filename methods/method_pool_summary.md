# Method Pool Summary

> Generated: 2026-05-24 22:39:11 +08:00  
> Status: DRAFT - candidate ideas are structured, but PoC validation is blocked until `data-auditor-cleaner` produces cleaned data slices.

## Summary Table

| Subquestion | Type | Draft candidates | Baseline | First-round priority | Rejected / avoided |
|-------------|------|------------------|----------|----------------------|--------------------|
| Q1 | optimization + graph-routing | 3 | M1 graph assignment under current network | M1, then M2 | full-campus CA, pure shortest path, black-box prediction |
| Q2 | evaluation + optimization | 3 | M1 hard-constraint spatial capacity | M1, then M3 | raw area division, RL dispatch, pure survey evaluation |
| Q3 | graph-routing + optimization | 3 | M1 stop-loop + M2 timetable | M1 and M2 together | route-only loop, Benders, heavy demand prediction, ACO main method |
| Q4 | synthesis / recommendation | 2 | M1 traceability template | wait for Q1-Q3 results | independent Q4 model, technical derivation, writing now |

## Gate G2 Status

| Requirement | Current status | Reason |
|-------------|----------------|--------|
| Per-question candidate files | Created | `methods/Q1` to `methods/Q4` candidate files exist. |
| Baselines designated | Created | Each file designates a baseline. |
| PoC scripts | Blocked | Cleaned data slices do not exist yet. |
| Feasibility numbers | Blocked | Running PoCs now would require fabricated or synthetic data. |
| At least one `[CHOSEN]` candidate per subquestion with PoC PASS | Not satisfied | Candidates are draft-priority only until PoCs run. |

## Data Auditor Handoff

The next workflow step should be `data-auditor-cleaner`, focused on producing these minimal data tables:

| Table | Needed by | Minimum fields |
|-------|-----------|----------------|
| `workspace/data/road_edges.csv` | Q1, Q3 | edge_id, from_node, to_node, length_m, width_m, direction, passable_modes, bottleneck_flag |
| `workspace/data/network_nodes.csv` | Q1, Q3 | node_id, name, type, x, y, zone |
| `workspace/data/od_demand_scenarios.csv` | Q1, Q3 | period, origin, destination, demand_low, demand_mid, demand_high |
| `workspace/data/parking_zones.csv` | Q2 | zone_id, name, area_m2, excluded_area_m2, effective_area_m2, nearest_building, fire_lane_clear |
| `workspace/data/building_demand.csv` | Q2, Q3 | building_id, name, type, population_proxy, peak_period_weight |
| `workspace/data/candidate_stops.csv` | Q3 | stop_id, node_id, name, feasible, interference_level, covered_buildings |
| `workspace/data/shuttle_params.csv` | Q3 | vehicle_capacity, speed_kmh, dwell_time_min, max_wait_min, cost_per_km |

## Recommended Next Skill

`data-auditor-cleaner`

Purpose: turn the campus map, population screenshot, problem assumptions, and standard constraints into the cleaned data slices required by PoC scripts.

