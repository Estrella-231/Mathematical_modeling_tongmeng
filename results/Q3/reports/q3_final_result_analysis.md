# Q3 Final Result Analysis

## 1. Method Selection Summary

- **Final selected method**: M1 Set-Covering Stop Selection + Loop Route as the spatial core, with M2 Timetable/Fleet Sizing Guard as the service-planning framework.
- **Final status**: spatial route/stop results are ready with warnings; final fleet size and final headway are not ready.
- **Selection criteria**: stop coverage, route feasibility, timetable traceability, no-false-fleet safeguard, and robustness under stop-count sensitivity.

### Candidate Method Outcomes

| Method | Final Status | Evidence-Based Reason |
|--------|--------------|----------------------|
| M1 Set-Covering Stop Selection + Loop Route | CHOSEN for spatial plan | Selects 5 stops, reaches 0.5402 proxy coverage, and constructs a graph-based loop route. |
| M2 Scenario-Based Timetable/Fleet Sizing | CHOSEN as guarded framework; final fleet BLOCKED | Computes route and cycle-time basis but correctly reports `INVALID_UNCALIBRATED_DEMAND` without calibrated shuttle boardings. |
| M3 Hub-Spoke Screening | BACKUP | Shows all 14 candidate stops are reachable from hub ST01, but remains a backup structure rather than final route plan. |

## 2. Final Results

### Key Numerical Outputs

| Result | Value | Interpretation |
|--------|-------|----------------|
| Selected stops | ST01, ST09, ST10, ST07, ST08 | Draft stop set; all stop feasibility labels remain pending. |
| Selected stop count | 5 | Current main spatial plan size. |
| Coverage ratio | 0.5402 | Covers 54.02% of proxy demand under current coverage table. |
| Route cost proxy | 4748.0 m | Graph-based loop route effort proxy. |
| Route length for timetable | 4.748 km | Used for cycle-time calculation. |
| Cycle time | 19.244 min | Route travel plus dwell-time framework. |
| Raw peak OD pressure | 9150.0 persons/hour | Not shuttle boarding demand; cannot be used directly for fleet sizing. |
| Fleet estimate status | `INVALID_UNCALIBRATED_DEMAND` | Correct final status until capture rate or boarding data exist. |
| Hub backup | ST01 | M3 backup hub; reaches 14/14 candidate stops. |
| Average hub distance | 839.707 m | Backup structure diagnostic, not selected-route result. |

### Stop-Count Robustness

| Max Stops | Coverage Ratio | Selected Stops |
|-----------|---------------:|----------------|
| 3 | 0.3739 | ST01, ST09, ST10 |
| 4 | 0.4670 | ST01, ST09, ST10, ST07 |
| 5 | 0.5402 | ST01, ST09, ST10, ST07, ST08 |
| 6 | 0.6130 | ST01, ST09, ST10, ST07, ST08, ST05 |
| 7 | 0.6821 | ST01, ST09, ST10, ST07, ST08, ST05, ST02 |

The 5-stop plan is a balanced draft point, not a field-final stop plan.

### Fleet Demand Guard

| Capture Rate | Assumed Shuttle Demand (persons/hour) | Required Buses | Status |
|--------------|---------------------------------------:|---------------:|--------|
| missing | - | - | `INVALID_UNCALIBRATED_DEMAND` |
| 0.02 | 183.0 | 5 | hypothetical_not_final |
| 0.05 | 457.5 | 13 | hypothetical_not_final |
| 0.10 | 915.0 | 25 | hypothetical_not_final |

These bus counts are appendix-only sensitivity examples. They are not final fleet sizes.

### Final Figures

- `results/Q3/experiments/round1/figures/m1_stop_coverage.png`: shows marginal contribution of selected stops; supports the draft stop selection result.
- `results/Q3/experiments/round1/figures/m1_route_map.png`: shows the selected-stop loop over the road graph; supports the route design sketch.
- `robustness/Q3/figures/q3_stop_count_sensitivity.png`: shows coverage improves from 0.3739 to 0.6821 as max stops increase from 3 to 7; supports coverage-cost tradeoff.
- `results/Q3/experiments/round1/figures/m2_cycle_time_components.png`: internal/diagnostic figure for cycle-time arithmetic.
- `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png`: appendix-only figure explaining why final fleet size needs calibrated demand.

### Final Tables

- `results/Q3/experiments/round1/tables/m1_selected_stops.csv`: selected stop table, with feasibility status and covered buildings.
- `results/Q3/experiments/round1/tables/m1_route_sequence.csv`: loop route sequence and path edges.
- `results/Q3/experiments/round1/tables/m1_coverage_metrics.csv`: selected-stop count, coverage ratio, and route cost.
- `results/Q3/experiments/round1/tables/m2_demand_calibration_required.csv`: documents why fleet sizing is blocked.
- `robustness/Q3/q3_stop_count_sensitivity.csv`: stop-count robustness table.
- `robustness/Q3/q3_hypothetical_capture_sensitivity.csv`: appendix-only hypothetical fleet sensitivity.

## 3. Result Quality Assessment

- **Confidence level**: medium for spatial stop/route screening; high confidence that final fleet must remain blocked.
- **Stable findings**:
  - A 5-stop draft plan gives 0.5402 proxy coverage.
  - Coverage increases monotonically with more stops in the tested range.
  - M2 correctly blocks final fleet output when shuttle boarding demand is missing.
- **Limitations**:
  - All candidate stops remain pending confirmation.
  - Stop interference level is unknown.
  - Shuttle capture rate and calibrated boarding demand are missing.
  - `cost_per_km` is blank, so currency operating cost cannot be reported.
- **Stability evidence**:
  - Stop-count sensitivity shows a clear coverage-cost tradeoff.
  - Fleet sensitivity shows vehicle count is highly dependent on capture-rate assumption, so exact bus counts are not stable without demand calibration.

## 4. Paper Writing Support

### Supported Claims

- A draft 5-stop shuttle loop can be constructed on the modeled campus graph - supported by `m1_selected_stops.csv` and `m1_route_sequence.csv`.
- The selected 5-stop plan covers 54.02% of proxy demand - supported by `m1_coverage_metrics.csv`.
- Increasing stop count improves coverage from 37.39% at 3 stops to 68.21% at 7 stops - supported by `q3_stop_count_sensitivity.csv`.
- No final fleet size should be reported yet - supported by `m2_demand_calibration_required.csv` and `INVALID_UNCALIBRATED_DEMAND`.

### Claims to Avoid or Qualify

- Do not report any final number of shuttle vehicles.
- Do not present 5, 13, or 25 buses as final; they are hypothetical capture-rate sensitivity only.
- Do not claim selected stops are physically feasible until field confirmation is complete.
- Do not report currency operating cost without `cost_per_km`.

### Figure Placement Suggestions

- `results/Q3/experiments/round1/figures/m1_stop_coverage.png` -> Q3 Stop Selection Results.
- `results/Q3/experiments/round1/figures/m1_route_map.png` -> Q3 Route Design Results.
- `robustness/Q3/figures/q3_stop_count_sensitivity.png` -> Robustness Analysis.
- `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png` -> Appendix only.

### Table Placement Suggestions

- `results/Q3/experiments/round1/tables/m1_selected_stops.csv` -> Q3 stop selection table.
- `results/Q3/experiments/round1/tables/m1_route_sequence.csv` -> appendix route sequence or summarized in text.
- `results/Q3/experiments/round1/tables/m2_demand_calibration_required.csv` -> model limitation / demand calibration note.
- `robustness/Q3/q3_stop_count_sensitivity.csv` -> robustness table.

## 5. Handoff

- **Ready for**: `solution-package-builder`.
- **Pending items**:
  - Paper-quality copies of Q3 stop coverage, route map, and stop-count sensitivity figures.
  - Manual confirmation of selected-stop feasibility and interference.
  - Calibrated shuttle boarding demand or an explicitly justified capture-rate scenario before fleet/headway results.
  - Q4 synthesis must say the shuttle result is a draft spatial plan, not a final fleet plan.
