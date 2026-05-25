# Q3 Experiment Report - Round 1

## 1. Execution Summary

- **Methods run**: M1 set-covering stop selection + loop heuristic; M2 timetable/fleet sizing guard; M3 hub-spoke screening.
- **Execution record**: `results/Q3/experiments/round1/run_summary.json`
- **Input data used**: `candidate_stops.csv`, `building_demand.csv`, `network_nodes.csv`, `road_edges.csv`, `shuttle_params.csv`, `od_demand_scenarios.csv`.
- **Overall status**: spatial stop/route planning is usable as a draft; fleet sizing is intentionally blocked because shuttle boarding demand is not calibrated.

The round produced 9 result tables, 5 figures, 3 metrics files, 3 logs, and a run summary.

## 2. Per-Method Results

### Method M1: Set-Covering Stop Selection + Loop Route  [CHOSEN]

- **Key outputs**: selected 5 stops; coverage ratio `0.5402`; selected stops are `ST01`, `ST09`, `ST10`, `ST07`, `ST08`; route cost proxy is `4748.0`.
- **Metrics**: M1 gives the draft spatial backbone for Q3. All selected stops remain `pending_confirm`, so the stop plan is preliminary.
- **Figures generated**:
  - `figures/m1_stop_coverage.png`: shows marginal demand contribution of selected stops.
  - `figures/m1_route_map.png`: shows the draft loop route over the road graph.
- **Tables generated**:
  - `tables/m1_selected_stops.csv`: stop IDs, nodes, names, feasibility status, covered buildings, and marginal demand proxy.
  - `tables/m1_route_sequence.csv`: stop-to-stop route sequence and path edges.
  - `tables/m1_coverage_metrics.csv`: total selected stops, covered demand proxy, and route cost proxy.
- **Verdict**: `[CHOSEN]`
- **Reason**: It directly supplies the stop and route design required by Q3, with transparent coverage logic.

### Method M2: Timetable and Fleet Sizing Guard  [CHOSEN - BLOCKED FOR FINAL FLEET]

- **Key outputs**: route length `4.748 km`; cycle time `19.244 min`; raw peak OD pressure `9150.0 persons/hour`; fleet estimate status `INVALID_UNCALIBRATED_DEMAND`.
- **Metrics**: M2 correctly refuses to compute a final fleet size because raw OD pressure is not shuttle boarding demand.
- **Figures generated**:
  - `figures/m2_cycle_time_components.png`: separates running time and dwell-time components in the route cycle.
- **Tables generated**:
  - `tables/m2_timetable.csv`: route cycle and headway status by period; headway remains unavailable without calibrated demand.
  - `tables/m2_fleet_sizing.csv`: raw OD pressure and fleet-estimate status by period.
  - `tables/m2_load_factor.csv`: placeholder load-factor structure; final values blocked by missing boarding demand.
  - `tables/m2_demand_calibration_required.csv`: states the missing parameter and why raw OD pressure cannot be treated as boardings.
- **Verdict**: `[CHOSEN]`
- **Reason**: It is the correct service-planning module, but its final fleet output is blocked. Keeping it prevents the earlier erroneous 204-bus type of result from reappearing.

### Method M3: Hub-Spoke Screening  [BACKUP]

- **Key outputs**: hub stop `ST01`; reachable stops `14/14`; average hub distance `839.707 m`; maximum hub distance `1895.6 m`.
- **Metrics**: M3 shows that all candidate stops are reachable from a high-coverage hub, but it is a backup screening structure rather than the selected shuttle plan.
- **Figures generated**:
  - `figures/m3_hub_spoke_scheme.png`: shows hub-to-stop connection intensity.
  - `figures/m3_coverage_vs_cost.png`: compares hub distance by stop.
- **Tables generated**:
  - `tables/m3_hub_route_assignment.csv`: hub-to-stop paths and reachability.
  - `tables/m3_route_costs.csv`: aggregate hub distance summary.
- **Verdict**: `[BACKUP]`
- **Reason**: It helps diagnose whether a hub/branch structure might be useful, but M1 is more directly aligned with the required stop-loop output.

## 3. Cross-Method Comparison

| Criterion | M1 Stop+Loop | M2 Timetable/Fleet Guard | M3 Hub-Spoke Screening | Best |
|-----------|--------------|--------------------------|------------------------|------|
| Stop selection | yes | no | hub only | M1 |
| Route sequence | yes | consumes M1 route | screening paths | M1 |
| Fleet/headway | blocked pending calibrated demand | correctly blocked | no | M2 guard |
| Avoids false vehicle count | yes | yes, explicitly | not applicable | M2 |
| Backup structure insight | limited | no | yes | M3 |
| Main limitation | stop feasibility pending | demand calibration missing | backup heuristic | M1 for spatial, M2 for service guard |

## 4. Overall Assessment

- **Round verdict**: proceed with caution; do not freeze Q3 fleet size.
- **Recommended retained route**: M1 for draft stop/route design, M2 for timetable framework and demand-calibration guard, M3 as backup route-structure screening.
- **Reason**: The spatial plan is interpretable, but service frequency and fleet cannot be finalized without a shuttle capture rate or calibrated boarding demand.
- **No methods rejected**: M2 is blocked for final fleet output, not rejected. It remains necessary because it enforces the no-false-fleet rule.

## 5. Paper-Ready Materials

- **Can use now**:
  - Claim: "A 5-stop draft plan covers about `54.02%` of proxy demand" with stop-feasibility warning.
  - Figure: `figures/m1_stop_coverage.png` for stop contribution.
  - Figure: `figures/m1_route_map.png` for route sketch.
  - Claim: "No final fleet size is reported because shuttle boarding demand is not calibrated" supported by `m2_demand_calibration_required.csv`.
- **Needs improvement**:
  - Candidate stops need manual feasibility and interference confirmation.
  - Timetable/headway table needs calibrated shuttle-demand scenarios before final use.
  - Route map needs visual refinement for paper layout.
- **Not yet supported**:
  - Any exact fleet count.
  - Any exact operating cost.
  - Any final claim that selected stops are physically feasible.

## 6. Recommended Next Step

- **Next action**: use `figure-table-planner` to place stop coverage, route map, cycle-time component, and robustness figures.
- **Then**: use `final-method-explainer` to lock Q3's spatial model while clearly marking fleet sizing as demand-calibration dependent.
