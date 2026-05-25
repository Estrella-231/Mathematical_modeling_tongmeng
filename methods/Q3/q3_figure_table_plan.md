# Q3 Figure and Table Plan

## 1. Figure Inventory

### Type 3 - Paper Figures (MUST appear in paper)

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status | Caption |
|----|-------|------|-----------------|-----------------|---------------|--------|---------|
| Fig.Q3.1 | Candidate stop coverage under selected stops | stop coverage map/chart | The draft stop set covers a meaningful share of modeled demand-weighted nodes, but coverage remains conditional on stop feasibility confirmation. | `results/Q3/experiments/round1/figures/m1_stop_coverage.png`; `results/Q3/experiments/round1/tables/m1_selected_stops.csv`; `results/Q3/experiments/round1/tables/m1_coverage_metrics.csv` | Results Analysis - Q3 stop selection | exists; needs paper polish | Caption must list selected stops and state that all stop feasibility labels remain pending confirmation. |
| Fig.Q3.2 | Draft shuttle loop route map | route map | A feasible loop can be constructed through selected stops on the modeled road graph, giving a route-length basis for timetable analysis. | `results/Q3/experiments/round1/figures/m1_route_map.png`; `results/Q3/experiments/round1/tables/m1_route_sequence.csv` | Results Analysis - Q3 route design | exists; needs paper polish | Caption must state route length is graph-estimated and not a final traffic-control plan. |
| Fig.Q3.3 | Stop-count sensitivity of coverage and route cost | sensitivity line chart | Increasing the number of stops improves coverage but increases route cost, supporting the selected-stop tradeoff discussion. | `robustness/Q3/figures/q3_stop_count_sensitivity.png`; `robustness/Q3/q3_stop_count_sensitivity.csv` | Robustness Analysis | exists; needs paper polish | Caption must explain the stop-count range and the coverage-cost tradeoff. |

### Type 2 - Comparison Figures (MAY appear in paper)

| ID | Title | Type | Comparison | Source Artifact | Paper Section (if used) | Status | Caption |
|----|-------|------|------------|-----------------|-------------------------|--------|---------|
| Fig.Q3.C1 | Hub-spoke backup scheme | comparison map | Compares the main loop-stop design with a hub-spoke backup concept. | `results/Q3/experiments/round1/figures/m3_hub_spoke_scheme.png`; `results/Q3/experiments/round1/tables/m3_hub_route_assignment.csv` | Method Selection or Appendix | exists; optional paper use | Caption must label the hub-spoke scheme as a backup concept, not the selected route. |
| Fig.Q3.C2 | Hub-spoke coverage versus cost | comparison curve | Shows the tradeoff behind the backup M3 hub-spoke design. | `results/Q3/experiments/round1/figures/m3_coverage_vs_cost.png`; `results/Q3/experiments/round1/tables/m3_route_costs.csv` | Method Selection or Appendix | exists; optional | Caption must describe why M1 is preferred for the current paper narrative. |

### Type 1 - Diagnostic Figures (Internal use, NOT for paper)

| ID | Title | Type | Diagnostic Purpose | Source Artifact | Status |
|----|-------|------|--------------------|-----------------|--------|
| Fig.Q3.D1 | Cycle-time component diagnostic | diagnostic bar chart | Check timetable arithmetic for route travel, dwell, layover, and cycle-time components. | `results/Q3/experiments/round1/figures/m2_cycle_time_components.png`; `results/Q3/experiments/round1/tables/m2_timetable.csv` | exists |

### Type 4 - Appendix Figures (Reference from main text)

| ID | Title | Type | Claim Supported | Source Artifact | Status |
|----|-------|------|-----------------|-----------------|--------|
| Fig.Q3.A1 | Hypothetical shuttle capture sensitivity | appendix sensitivity | Fleet size is not reportable without calibrated boarding demand; hypothetical capture rates only show what extra data would determine. | `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png`; `robustness/Q3/q3_hypothetical_capture_sensitivity.csv`; `results/Q3/experiments/round1/tables/m2_demand_calibration_required.csv` | exists; appendix only |

## 2. Table Inventory

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status |
|----|-------|------|-----------------|-----------------|---------------|--------|
| Table Q3.1 | Selected candidate stops and coverage metrics | model_result_table | The draft selected-stop set and its coverage should be transparent and reproducible. | `results/Q3/experiments/round1/tables/m1_selected_stops.csv`; `results/Q3/experiments/round1/tables/m1_coverage_metrics.csv` | Results Analysis - Q3 | exists |
| Table Q3.2 | Shuttle loop route sequence | model_result_table | The selected stops are connected into a graph-based loop route. | `results/Q3/experiments/round1/tables/m1_route_sequence.csv` | Results Analysis - Q3 or Appendix | exists |
| Table Q3.3 | Demand calibration requirement for fleet sizing | parameter_table | Fleet size and headway cannot be finalized until OD pressure is converted into calibrated shuttle boarding demand. | `results/Q3/experiments/round1/tables/m2_demand_calibration_required.csv`; `results/Q3/experiments/round1/tables/m2_fleet_sizing.csv` | Model Limitations / Results Analysis - Q3 | exists |
| Table Q3.4 | Stop-count sensitivity results | sensitivity_table | The selected number of stops should be justified by the coverage-cost tradeoff. | `robustness/Q3/q3_stop_count_sensitivity.csv` | Robustness Analysis | exists |
| Table Q3.A1 | Hypothetical capture-rate sensitivity | sensitivity_table | Hypothetical bus counts are scenario checks only and must not be reported as final fleet size. | `robustness/Q3/q3_hypothetical_capture_sensitivity.csv` | Appendix | exists |

## 3. Existing vs Planned Summary

- Existing figures: 7 total (Type 1: 1, Type 2: 2, Type 3: 3, Type 4: 1).
- Planned figures: 3 paper-polished copies under `paper/figures/` (Type 3: 3).
- Existing tables: 5 planned tables listed above.
- Planned tables: paper-ready excerpts from existing CSV outputs; no final fleet table until calibrated demand is available.

## 4. Missing Artifacts

| Artifact | Type | Reason Needed | Blocking? |
|----------|------|---------------|-----------|
| `paper/figures/q3_stop_coverage.png` | Type 3 | Publication-quality selected-stop coverage figure. | Yes for final paper, not for planning |
| `paper/figures/q3_route_map.png` | Type 3 | Publication-quality route map. | Yes for final paper, not for planning |
| `paper/figures/q3_stop_count_sensitivity.png` | Type 3 | Publication-quality robustness figure. | Yes for final paper, not for planning |
| Calibrated shuttle boarding demand or capture-rate evidence | source data | Required before final fleet size/headway claims. | Yes for fleet sizing |
| Field-confirmed stop feasibility and curb/interference status | source data | Required before final stop implementation claims. | Yes for final stop plan |

## 5. Visual Risks

- All candidate stops are still marked pending confirmation; figures must call the route and stop set draft.
- The M2 fleet output is deliberately blocked by `INVALID_UNCALIBRATED_DEMAND`; do not include raw bus-count estimates in the main paper.
- Hypothetical capture-rate sensitivity is useful only as an appendix/data-need explanation.

## 6. Handoff

- Next skill: `final-method-explainer` before `paper-section-writer`.
- Ready figures for paper after polish: Fig.Q3.1, Fig.Q3.2, Fig.Q3.3.
- Figures needing generation/improvement: `paper/figures/q3_stop_coverage.png`, `paper/figures/q3_route_map.png`, `paper/figures/q3_stop_count_sensitivity.png`.
- Appendix candidate: Fig.Q3.A1 only; it must remain explicitly hypothetical.
