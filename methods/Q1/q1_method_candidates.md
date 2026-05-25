# Q1 Method Candidate Pool

> Generated: 2026-05-24 22:39:11 +08:00  
> Status: POC VALIDATED WITH DATA WARNINGS - all Q1 candidate PoCs ran on `workspace/data/data_clean/`.  
> Gate note: Q1 has runnable PoCs and feasibility numbers, but road lengths/widths remain map-based assumptions.

## 1. Subquestion Summary

- **Goal**: Analyze peak mixed pedestrian/e-bike traffic on core campus roads, design diversion and traffic organization measures, and quantify efficiency improvement.
- **Problem type**: optimization + graph-routing + scenario simulation.
- **Required output**: core-road traffic-flow features, specific diversion plans for 25号楼/16号楼 to canteen/dormitory, traffic organization scheme, quantified before-after improvement.
- **Input data available**: problem parse, campus map screenshot, population screenshot, peak-period assumptions, literature analysis, standard summaries.
- **Dependencies**: none upstream; provides road topology and bottleneck constraints to Q2 and Q3.
- **Constraints**: route schemes must cover morning/noon/evening peaks, preserve safety, avoid new bottlenecks, and keep assumptions transparent.

## 2. Candidate Method Pool

### Candidate M1: Link-Cost Graph Assignment + Before-After Scenario Simulation [CHOSEN]

- **Math idea**: Abstract the campus as a directed graph. Each edge has length, width, mode permission, capacity proxy, and peak demand; OD flows are assigned to shortest generalized-cost routes before and after interventions. Compare average OD travel time, maximum saturation, and main-road load reduction across scenarios.
- **Why it fits this subquestion**: It directly produces route-level diversion plans for specified OD pairs and remains explainable under limited data.
- **Strengths**:
  - Transparent and easy to validate from a map.
  - Produces concrete path recommendations and before-after metrics.
- **Weaknesses**:
  - Requires extracted node-edge table and OD demand assumptions.
  - Link-cost coefficients need sensitivity testing.
- **Expected programmer outputs**:
  - Result files: `results/Q1/q1_graph_assignment.csv`, `results/Q1/q1_before_after_metrics.csv`, `results/Q1/q1_diversion_paths.csv`
  - Figures: `paper/figures/q1_network_scheme.png`, `paper/figures/q1_link_saturation_before_after.png`
  - Metrics: average OD travel time, max link saturation, specified OD detour ratio, main-road load reduction.
- **Evaluation criteria**: Improves key OD travel efficiency without raising secondary-road saturation above threshold.
- **Implementation difficulty**: medium
- **First-round priority**: high
- **Data requirements**: node table, edge table, edge length/width, allowed direction, OD demand by peak period, intervention scenarios.
- **Literature support**: Q1-4 campus congestion model; Q1-1 delay trade-off; STD-1 slow-traffic constraints.
- **Estimated implementation time**: 4-6 hours after data audit.
- **PoC script**: `methods/Q1/poc/m1_graph_assignment_poc.py` - 21 lines; runs on `road_edges.csv` and `od_demand_scenarios.csv`.
- **Feasibility number**: `reachable=144/144, avg_path_m=693.1, max_path_m=1820.0`.
- **PoC verdict**: PASS - graph is connected for all draft OD scenarios; proceed to full implementation with road-geometry sensitivity checks.

### Candidate M2: Mixed-Flow Conflict Score on Bottleneck Links [BACKUP]

- **Math idea**: Compute a conflict score for each road segment using pedestrian flow, e-bike flow, available width, speed, and separation status. Interventions are evaluated by the reduction in aggregate conflict score and by whether bottleneck segments move below a safety threshold.
- **Why it fits this subquestion**: The problem emphasizes human-vehicle mixing and safety, not only travel distance.
- **Strengths**:
  - Captures mixed-flow risk using interpretable indicators.
  - Strong literature support from cellular-automata/TTC conflict references without needing full microscopic simulation.
- **Weaknesses**:
  - Conflict weights are proxy parameters unless field observation exists.
  - Does not by itself construct full diversion routes.
- **Expected programmer outputs**:
  - Result files: `results/Q1/q1_conflict_scores.csv`, `results/Q1/q1_bottleneck_rank.csv`
  - Figures: `paper/figures/q1_conflict_heatmap.png`, `paper/figures/q1_conflict_reduction.png`
  - Metrics: total conflict index, top-5 bottleneck score, percentage conflict reduction.
- **Evaluation criteria**: High-conflict links are reduced without excessive travel-time penalty.
- **Implementation difficulty**: easy-medium
- **First-round priority**: medium
- **Data requirements**: link width, mode mix, pedestrian/e-bike flow estimates, separation/intervention flag, speed assumptions.
- **Literature support**: Q1-2 mixed-flow CA/TTC logic; Q1-1 pedestrian-vehicle delay trade-off.
- **Estimated implementation time**: 3-4 hours after data audit.
- **PoC script**: `methods/Q1/poc/m2_conflict_score_poc.py` - 11 lines; runs on `road_edges.csv`.
- **Feasibility number**: `edges=61, total_conflict=4884.4, top_edge=E053, top_score=210.0`.
- **PoC verdict**: PASS - conflict scoring is computationally feasible; use as safety/bottleneck validation layer.

### Candidate M3: Multi-Objective Traffic Organization Optimization [BACKUP]

- **Math idea**: Treat one-way direction, time-window restriction, and separation decisions as binary or discrete variables. Minimize a weighted objective combining travel time, conflict score, and maximum saturation under route feasibility and safety constraints.
- **Why it fits this subquestion**: It turns governance measures into explicit decisions and can compare several intervention packages systematically.
- **Strengths**:
  - Closest to a formal optimization model.
  - Can produce trade-off curves between efficiency and safety.
- **Weaknesses**:
  - Higher implementation risk and more parameter sensitivity.
  - Needs a stable candidate intervention set; otherwise decision space becomes vague.
- **Expected programmer outputs**:
  - Result files: `results/Q1/q1_traffic_org_solution.csv`, `results/Q1/q1_weight_sensitivity.csv`
  - Figures: `paper/figures/q1_tradeoff_curve.png`, `paper/figures/q1_selected_measures_map.png`
  - Metrics: objective value, travel-time change, conflict reduction, max saturation, intervention count.
- **Evaluation criteria**: Dominates the baseline on at least two metrics and remains interpretable.
- **Implementation difficulty**: hard
- **First-round priority**: low-medium
- **Data requirements**: M1 and M2 data plus candidate management measures and feasible direction/time restrictions.
- **Literature support**: Q1-1 mixed delay objective; Q1-4 before-after management simulation.
- **Estimated implementation time**: 8-12 hours after data audit.
- **PoC script**: `methods/Q1/poc/m3_multiobjective_org_poc.py` - 13 lines; runs on `road_edges.csv`.
- **Feasibility number**: `changed_edges=9, objective_gain_pct=2.37, base=976.2, scenario=953.1`.
- **PoC verdict**: PASS - simple intervention objective can be evaluated; keep as backup until interventions are explicitly confirmed.

## 3. Rejected Methods

| Method | Reason for Rejection |
|--------|---------------------|
| Full-campus microscopic cellular automata | Data-hungry and time-heavy; useful as literature support but risky as the main contest model. |
| Pure shortest-path routing | Ignores capacity, mixed-flow conflict, and safety constraints. |
| Black-box traffic prediction | No historical labeled traffic series; weak interpretability for governance decisions. |

## 4. Baseline Designation

- **Baseline**: M1 current-network graph assignment under existing directions and no separation measures.
- **Why this baseline**: It is the simplest route-level reference that can still evaluate specified OD paths and congestion transfer.

## 5. First-Round Execution Recommendation

- **Implement first**: M1, then M2 as safety/conflict validation.
- **Reason**: M1 produces the necessary diversion plan; M2 checks whether the plan actually reduces human-vehicle mixing risk.
- **When to try others**: Try M3 only after the road graph, OD demand, and intervention candidate set are stable.
- **What to look for in round 1**: Whether improvements for 25号楼/16号楼 OD pairs do not create a new high-saturation secondary bottleneck.

## 6. Cross-Method Comparison Matrix

| Criterion | M1 Graph Assignment | M2 Conflict Score | M3 Multi-Objective |
|-----------|---------------------|-------------------|--------------------|
| Interpretability | High | High | Medium |
| Data requirement satisfaction | Medium | Medium | Low |
| Implementation complexity | Medium | Medium | High |
| Literature support | High | High | Medium |
| Expected accuracy/fit | Medium | Medium | High if calibrated |
| Robustness potential | High | High | Medium |

## 7. Handoff

- **Next skill**: `data-auditor-cleaner`
- **Required inputs for next skill**:
  - Campus map image.
  - Building/intersection node list.
  - Edge list with length, width, direction, passability, and mode permission.
  - OD demand scenarios for 25号楼/16号楼 to canteen/dormitory and other major zones.
  - Candidate intervention list: one-way, time-window restriction, separation, traffic calming.
