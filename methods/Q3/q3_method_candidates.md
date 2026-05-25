# Q3 Method Candidate Pool

> Generated: 2026-05-24 22:39:11 +08:00  
> Status: POC VALIDATED WITH STOP/DEMAND WARNINGS - all Q3 candidate PoCs ran on `workspace/data/data_clean/`.  
> Gate note: Q3 has runnable PoCs and feasibility numbers, but candidate-stop feasibility and demand scale remain unconfirmed.

## 1. Subquestion Summary

- **Goal**: Design campus shuttle route(s), station locations, vehicle count, and peak-period timetable to reduce private e-bike dependence.
- **Problem type**: graph-routing + optimization + scenario simulation.
- **Required output**: route plan, stop plan, vehicle deployment, dispatch timetable, demand-cost trade-off explanation.
- **Input data available**: problem parse, campus map screenshot, population screenshot, Q3 literature analysis.
- **Dependencies**: depends on Q1 topology/bottlenecks and Q2 capacity-control context.
- **Constraints**: route must cover key demand zones, stops cannot seriously obstruct traffic, timetable must reflect tidal demand and cost.

## 2. Candidate Method Pool

### Candidate M1: Set-Covering Stop Selection + Shortest-Loop Route Heuristic [CHOSEN]

- **Math idea**: Select a minimum or weighted set of candidate stops that covers key buildings/demand within a walking radius. Then construct a shuttle loop through selected stops using shortest-path distances and improve the order by a simple nearest-neighbor or 2-opt heuristic.
- **Why it fits this subquestion**: It jointly handles station coverage and route construction with transparent calculations.
- **Strengths**:
  - Directly produces stop locations and route order.
  - Scales well for a campus-sized network.
- **Weaknesses**:
  - Route may be heuristic rather than globally optimal.
  - Requires candidate stops and coverage radius.
- **Expected programmer outputs**:
  - Result files: `results/Q3/q3_selected_stops.csv`, `results/Q3/q3_route_sequence.csv`, `results/Q3/q3_coverage_metrics.csv`
  - Figures: `paper/figures/q3_stop_coverage_map.png`, `paper/figures/q3_route_map.png`
  - Metrics: coverage rate, max walking distance, route length, cycle time.
- **Evaluation criteria**: Covers target demand while keeping route length and stop interference acceptable.
- **Implementation difficulty**: medium
- **First-round priority**: high
- **Data requirements**: network graph, candidate stops, demand nodes, stop feasibility flag, distance matrix, coverage radius.
- **Literature support**: Q3-5 stop clustering/routing; Q3-6 transit network design taxonomy.
- **Estimated implementation time**: 5-7 hours after data audit.
- **PoC script**: `methods/Q3/poc/m1_setcover_loop_poc.py` - 16 lines; runs on `candidate_stops.csv` and `building_demand.csv`.
- **Feasibility number**: `selected=5, demand_coverage=0.522, chosen=ST05/ST03/ST10/ST07/ST08`.
- **PoC verdict**: PASS WITH WARNING - greedy coverage works on draft stops; final use requires feasibility confirmation and distance-based coverage.

### Candidate M2: Scenario-Based Timetable And Fleet Sizing [CHOSEN]

- **Math idea**: Given one or more candidate routes, compute cycle time from route length, speed, dwell time, and stop count. For each peak-period demand scenario, calculate required departures, headway, load factor, and minimum fleet size under vehicle capacity and maximum-wait constraints.
- **Why it fits this subquestion**: It directly answers vehicle deployment and timetable, which route-only methods cannot.
- **Strengths**:
  - Highly interpretable and easy to convert to a schedule table.
  - Works under scenario demand when historical demand is unavailable.
- **Weaknesses**:
  - Depends on route candidates from M1 or another route model.
  - Ignores stochastic arrivals unless simulation is added.
- **Expected programmer outputs**:
  - Result files: `results/Q3/q3_fleet_sizing.csv`, `results/Q3/q3_timetable.csv`, `results/Q3/q3_load_factor.csv`
  - Figures: `paper/figures/q3_headway_by_period.png`, `paper/figures/q3_fleet_cost_tradeoff.png`
  - Metrics: required vehicles, headway, waiting time proxy, load factor, operating cost.
- **Evaluation criteria**: Meets peak demand and maximum waiting threshold with minimal fleet/cost.
- **Implementation difficulty**: easy-medium
- **First-round priority**: high
- **Data requirements**: route length/cycle time, stop count, vehicle capacity, speed, dwell time, demand by period, cost coefficients.
- **Literature support**: Q3-2 predictive optimization structure; Q3-3 headway/waiting validation.
- **Estimated implementation time**: 3-5 hours after route data exists.
- **PoC script**: `methods/Q3/poc/m2_timetable_fleet_poc.py` - 12 lines; runs on `road_edges.csv`, `candidate_stops.csv`, `shuttle_params.csv`, and `od_demand_scenarios.csv`.
- **Feasibility number**: `route_km=0.66, cycle_min=16.0, raw_peak_od_h=9150, fleet_estimate=INVALID_UNCALIBRATED_DEMAND`.
- **PoC verdict**: PASS FOR PIPELINE / INVALID FOR FLEET SIZE - the timetable formula is runnable, but the previous fleet-size output was an erroneous artifact caused by treating total campus OD pressure as shuttle boardings. Fleet size must wait for an explicit shuttle capture rate or calibrated shuttle-demand scenario.

### Candidate M3: Simplified Hub-and-Spoke / Loop-Plus-Branch Optimization [BACKUP]

- **Math idea**: Define one or two hub nodes and candidate branch/loop route segments. Assign demand zones to routes while minimizing weighted travel time, access distance, fleet cost, and uncovered demand under route feasibility constraints.
- **Why it fits this subquestion**: Campus shuttle systems often benefit from loop-plus-branch or hub structures when demand is uneven.
- **Strengths**:
  - Can improve service for remote dormitory or teaching zones.
  - Strong literature support from campus bus redesign and hub-shuttle models.
- **Weaknesses**:
  - More complex and harder to explain than a single loop.
  - Requires enough route candidates to avoid arbitrary choices.
- **Expected programmer outputs**:
  - Result files: `results/Q3/q3_hub_route_assignment.csv`, `results/Q3/q3_route_costs.csv`
  - Figures: `paper/figures/q3_hub_spoke_scheme.png`, `paper/figures/q3_coverage_vs_cost.png`
  - Metrics: access distance, in-vehicle time, route cost, coverage, equity gap.
- **Evaluation criteria**: Improves coverage/cost trade-off versus M1 without becoming too complex.
- **Implementation difficulty**: hard
- **First-round priority**: low-medium
- **Data requirements**: route candidates, hubs, demand-zone assignment, cost weights, coverage/equity thresholds.
- **Literature support**: Q3-1 UMich campus bus redesign; Q3-4 hub-shuttle MIP; Q3-7 equity/access constraints.
- **Estimated implementation time**: 8-12 hours after data audit.
- **PoC script**: `methods/Q3/poc/m3_hub_spoke_poc.py` - 20 lines; runs on `road_edges.csv` and `candidate_stops.csv`.
- **Feasibility number**: `reachable_stops=14/14, avg_hub_dist_m=479.3, max_hub_dist_m=1210.0`.
- **PoC verdict**: PASS - hub-distance screening is feasible; use if single-loop coverage/cycle time is poor.

## 3. Rejected Methods

| Method | Reason for Rejection |
|--------|---------------------|
| Route-only shortest loop | Does not answer station selection, fleet size, or timetable. |
| Full Benders decomposition | Excessive for campus-scale contest data unless normal heuristics fail. |
| Heavy stochastic demand prediction | No historical passenger request series; scenario demand is more defensible. |
| Ant colony as main method | Adds randomness and tuning burden; useful only as backup route heuristic. |

## 4. Baseline Designation

- **Baseline**: M1 single-loop stop coverage route plus M2 deterministic timetable.
- **Why this baseline**: Together they produce all required Q3 outputs with transparent assumptions.

## 5. First-Round Execution Recommendation

- **Implement first**: M1 and M2 as a paired route-service baseline.
- **Reason**: Q3 requires both spatial design and timetable; neither alone is sufficient.
- **When to try others**: Try M3 if the single loop has poor coverage, excessive cycle time, or unfair service to dormitory/teaching zones.
- **What to look for in round 1**: Coverage rate, maximum walking distance, peak headway, required vehicle count, and whether stops interfere with Q1 bottlenecks.

## 6. Cross-Method Comparison Matrix

| Criterion | M1 Stop+Loop | M2 Timetable+Fleet | M3 Hub/Branch |
|-----------|--------------|--------------------|---------------|
| Interpretability | High | High | Medium |
| Data requirement satisfaction | Medium | Medium | Low |
| Implementation complexity | Medium | Medium | High |
| Literature support | High | High | High |
| Expected accuracy/fit | Medium | Medium | High if data supports |
| Robustness potential | High | High | Medium |

## 7. Handoff

- **Next skill**: `data-auditor-cleaner`
- **Required inputs for next skill**:
  - Network graph inherited from Q1.
  - Candidate stops with coordinates, feasibility, and stop-interference flags.
  - Demand nodes/zones and peak-period scenario demand.
  - Shuttle capacity, speed, dwell time, cost, and maximum acceptable waiting time.
  - Q1 bottleneck links and Q2 parking-control assumptions.
