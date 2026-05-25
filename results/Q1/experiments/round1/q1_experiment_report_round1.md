# Q1 Experiment Report - Round 1

## 1. Execution Summary

- **Methods run**: M1 link-cost graph assignment; M2 mixed-flow conflict score; M3 draft multi-objective traffic organization.
- **Execution record**: `results/Q1/experiments/round1/run_summary.json`
- **Input data used**: `network_nodes.csv`, `road_edges.csv`, `od_demand_scenarios.csv`.
- **Overall status**: usable for round1 interpretation with geometry warnings. Road length and width are map-scale assumptions, so congestion and saturation values must be treated as proxy values.

The round produced 7 result tables, 6 figures, 3 metrics files, 3 logs, and a run summary.

## 2. Per-Method Results

### Method M1: Link-Cost Graph Assignment  [CHOSEN]

- **Key outputs**: all 144 OD scenarios are reachable; average path cost proxy is `779.807`; maximum path cost proxy is `2002.6`; maximum saturation proxy is `9.0545`, with top saturated edge `E024`.
- **Metrics**: M1 meets the primary requirement of producing route-level OD assignment and link-flow outputs. The high saturation proxy should not be read as a measured congestion ratio; it is a screening signal.
- **Figures generated**:
  - `figures/m1_network_paths.png`: shows assigned link-flow intensity on the campus graph; useful for explaining where route pressure concentrates.
  - `figures/m1_link_saturation.png`: shows the highest saturation-proxy edges; useful for identifying priority bottlenecks.
- **Tables generated**:
  - `tables/m1_od_paths.csv`: gives every OD path, path edge sequence, and reachability status; confirms no draft OD pair is disconnected.
  - `tables/m1_link_flows.csv`: aggregates assigned midpoint demand by edge; identifies `E024` as the top saturation edge.
  - `tables/m1_before_after_metrics.csv`: records the baseline current-network summary; no final intervention comparison is claimed here.
- **Verdict**: `[CHOSEN]`
- **Reason**: It directly answers Q1's route/diversion requirement and provides the baseline needed by M2 and M3.

### Method M2: Mixed-Flow Conflict Score  [BACKUP]

- **Key outputs**: total conflict score is `3605.0856`; top conflict edge is `E024`; top score is `191.763`; top-5 conflict links account for `22.22%` of total conflict score.
- **Metrics**: M2 is an interpretable safety-risk validation layer, not a microscopic mixed-flow simulator.
- **Figures generated**:
  - `figures/m2_conflict_bar.png`: ranks the highest conflict-score links; supports bottleneck screening.
  - `figures/m2_conflict_map.png`: overlays conflict intensity on the network; useful as a visual safety-priority map.
- **Tables generated**:
  - `tables/m2_conflict_scores.csv`: edge-level conflict scores with width, bottleneck, and assigned-flow proxies.
  - `tables/m2_bottleneck_rank.csv`: top-ranked conflict links; top five are `E024`, `E013`, `E054`, `E036`, and `E055`.
- **Verdict**: `[BACKUP]`
- **Reason**: It does not produce diversion paths by itself, but it validates whether M1/M3 plans address high-risk mixed-flow links.

### Method M3: Multi-Objective Traffic Organization  [BACKUP]

- **Key outputs**: base objective `6603.5906`; draft plan objective `6215.0124`; improvement `5.8843%`; changed edges `10`.
- **Metrics**: M3 demonstrates that a weighted organization objective can be evaluated, but the intervention set is still draft.
- **Figures generated**:
  - `figures/m3_selected_measures.png`: shows candidate links selected by the draft intervention threshold.
  - `figures/m3_tradeoff_curve.png`: shows how improvement changes under different conflict weights.
- **Tables generated**:
  - `tables/m3_traffic_org_solution.csv`: edge-level draft measure candidates and before-after objective terms.
  - `tables/m3_weight_sensitivity.csv`: objective improvement under three conflict-weight settings.
- **Verdict**: `[BACKUP]`
- **Reason**: It adds optimization-style comparison, but should not be treated as the final traffic-management plan until candidate interventions are manually confirmed.

## 3. Cross-Method Comparison

| Criterion | M1 Graph Assignment | M2 Conflict Score | M3 Draft Organization | Best |
|-----------|---------------------|-------------------|-----------------------|------|
| Route/diversion output | OD paths for 144/144 scenarios | none | depends on M1/M2 | M1 |
| Safety/bottleneck interpretation | saturation proxy | conflict proxy and ranking | objective reduction | M2 |
| Optimization comparison | baseline only | validation only | draft before-after objective | M3 |
| Paper readiness | usable with geometry warning | usable as bottleneck screen | scenario only | M1 + M2 |
| Main limitation | map-based widths | proxy conflict score | unconfirmed intervention measures | none fully final |

## 4. Overall Assessment

- **Round verdict**: proceed with warnings.
- **Recommended retained route**: M1 as the core Q1 model, M2 as the safety/bottleneck validation layer, M3 as a scenario/backup optimization check.
- **Reason**: M1 supplies the required route outputs; M2 supports safety interpretation; M3 is informative but too dependent on unconfirmed traffic-management actions to be the main result.
- **No methods rejected**: no outputs are archived in this round.

## 5. Paper-Ready Materials

- **Can use now**:
  - Claim: "The draft graph supports all OD scenarios" supported by `m1_od_paths.csv` and robustness width sensitivity.
  - Figure: `figures/m1_network_paths.png` as a network-flow figure.
  - Table: `tables/m2_bottleneck_rank.csv` as a priority bottleneck table.
- **Needs improvement**:
  - `figures/m3_selected_measures.png` needs final intervention confirmation before main-paper use.
  - Saturation values need wording as "proxy" rather than measured congestion.
- **Not yet supported**:
  - Exact travel-time reduction.
  - Final diversion policy effect percentage.
  - Any claim that M3's `5.8843%` improvement is an implemented or final plan.

## 6. Recommended Next Step

- **Next action**: use `figure-table-planner` to decide which Q1 network, saturation, conflict, and robustness figures belong in the paper or appendix.
- **Then**: use `final-method-explainer` to lock M1+M2 as the Q1 method route.
