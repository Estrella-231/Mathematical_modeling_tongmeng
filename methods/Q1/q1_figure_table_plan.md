# Q1 Figure and Table Plan

## 1. Figure Inventory

### Type 3 - Paper Figures (MUST appear in paper)

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status | Caption |
|----|-------|------|-----------------|-----------------|---------------|--------|---------|
| Fig.Q1.1 | Campus road network and assigned OD pressure | network map | The cleaned campus graph can connect all modeled OD pairs and exposes the main pressure corridors for Q1 traffic organization. | `results/Q1/experiments/round1/figures/m1_network_paths.png`; `results/Q1/experiments/round1/tables/m1_od_paths.csv`; `results/Q1/experiments/round1/tables/m1_link_flows.csv` | Results Analysis - Q1 road diversion | exists; needs paper polish | Show the campus network, modeled OD routes, and high-pressure links. Caption must state that geometry is map-estimated and the figure supports relative bottleneck identification, not surveyed flow counts. |
| Fig.Q1.2 | Width sensitivity of reachability and saturation | sensitivity line chart | Q1 route feasibility is stable under road-width perturbation, while saturation magnitude is sensitive to assumed width. | `robustness/Q1/figures/q1_width_sensitivity.png`; `robustness/Q1/q1_width_sensitivity.csv` | Robustness Analysis | exists; needs paper polish | Show reachability and maximum saturation under width scales 0.8-1.2. Caption must emphasize robustness of connectivity and uncertainty of saturation values. |

### Type 2 - Comparison Figures (MAY appear in paper)

| ID | Title | Type | Comparison | Source Artifact | Paper Section (if used) | Status | Caption |
|----|-------|------|------------|-----------------|-------------------------|--------|---------|
| Fig.Q1.C1 | Flow pressure versus conflict bottleneck map | network comparison | M1 route pressure and M2 mixed-flow conflict scores identify overlapping but not identical bottlenecks. | `results/Q1/experiments/round1/figures/m1_network_paths.png`; `results/Q1/experiments/round1/figures/m2_conflict_map.png`; `results/Q1/experiments/round1/tables/m2_bottleneck_rank.csv` | Method Selection or Q1 Results | exists; optional paper use | Compare route-load and conflict-score evidence. Caption must explain that M2 is a validation/support model, not the final diversion optimizer. |
| Fig.Q1.C2 | Draft traffic organization tradeoff curve | tradeoff curve | The candidate organization plan gives a scenario-level objective improvement under selected weights, but should not be treated as a final policy estimate before field confirmation. | `results/Q1/experiments/round1/figures/m3_tradeoff_curve.png`; `results/Q1/experiments/round1/tables/m3_weight_sensitivity.csv` | Method Selection, optional appendix | exists; optional | Caption must label the result as draft and weight-dependent. |

### Type 1 - Diagnostic Figures (Internal use, NOT for paper)

| ID | Title | Type | Diagnostic Purpose | Source Artifact | Status |
|----|-------|------|--------------------|-----------------|--------|
| Fig.Q1.D1 | Link saturation diagnostic | diagnostic bar/map | Check whether saturation proxy is dominated by a few links and whether width assumptions create extreme values. | `results/Q1/experiments/round1/figures/m1_link_saturation.png`; `results/Q1/experiments/round1/tables/m1_link_flows.csv` | exists |
| Fig.Q1.D2 | Selected traffic measures diagnostic | diagnostic bar chart | Inspect which draft organization actions are selected by M3 before using them in narrative form. | `results/Q1/experiments/round1/figures/m3_selected_measures.png`; `results/Q1/experiments/round1/tables/m3_traffic_org_solution.csv` | exists |

### Type 4 - Appendix Figures (Reference from main text)

| ID | Title | Type | Claim Supported | Source Artifact | Status |
|----|-------|------|-----------------|-----------------|--------|
| Fig.Q1.A1 | Conflict-rank sensitivity under width perturbation | appendix sensitivity | Bottleneck rank is partly stable but not fully invariant when road-width assumptions change. | `robustness/Q1/figures/q1_conflict_rank_sensitivity.png`; `robustness/Q1/q1_conflict_rank_sensitivity.csv` | exists; appendix candidate |
| Fig.Q1.A2 | Full conflict-score ranking | appendix bar chart | Detailed edge-level conflict scores support the summarized bottleneck list in the main text. | `results/Q1/experiments/round1/figures/m2_conflict_bar.png`; `results/Q1/experiments/round1/tables/m2_bottleneck_rank.csv` | exists; appendix candidate |

## 2. Table Inventory

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status |
|----|-------|------|-----------------|-----------------|---------------|--------|
| Table Q1.1 | Q1 route assignment summary | model_result_table | All modeled OD pairs are reachable in the current graph and route cost/saturation proxies can be summarized. | `results/Q1/experiments/round1/tables/m1_before_after_metrics.csv`; `results/Q1/experiments/round1/metrics/m1_metrics.json` | Results Analysis - Q1 | exists |
| Table Q1.2 | Top mixed-flow bottleneck links | model_result_table | A small set of links carries the highest modeled conflict pressure and should be prioritized for organization measures. | `results/Q1/experiments/round1/tables/m2_bottleneck_rank.csv` | Results Analysis - Q1 | exists |
| Table Q1.3 | Width sensitivity results | sensitivity_table | Q1 conclusions should be reported with road-width uncertainty because saturation changes with width assumptions. | `robustness/Q1/q1_width_sensitivity.csv` | Robustness Analysis | exists |
| Table Q1.A1 | Draft organization weight sensitivity | sensitivity_table | M3 organization recommendations are weight-dependent and should remain supplementary until field-checked. | `results/Q1/experiments/round1/tables/m3_weight_sensitivity.csv` | Appendix or Method Selection | exists |

## 3. Existing vs Planned Summary

- Existing figures: 8 total (Type 1: 2, Type 2: 2, Type 3: 2, Type 4: 2).
- Planned figures: 2 paper-polished copies under `paper/figures/` (Type 3: 2).
- Existing tables: 4 planned tables listed above.
- Planned tables: paper-ready excerpts from existing CSV/JSON outputs; no new numerical data required.

## 4. Missing Artifacts

| Artifact | Type | Reason Needed | Blocking? |
|----------|------|---------------|-----------|
| `paper/figures/q1_network_pressure.png` | Type 3 | Publication-quality version of Fig.Q1.1 with readable labels and caption. | Yes for final paper, not for planning |
| `paper/figures/q1_width_sensitivity.png` | Type 3 | Publication-quality robustness figure for Q1. | Yes for final paper, not for planning |
| Field-confirmed road widths / conflict locations | source data | Needed before making absolute saturation or engineering design claims. | Yes for final claims |

## 5. Visual Risks

- Network geometry and road widths are estimated from the map image; figures must present relative bottlenecks, not surveyed traffic volumes.
- M3 draft organization improvement is weight- and assumption-dependent; keep it out of final conclusion until methods and field constraints are locked.
- Captions must separate route pressure, conflict pressure, and final policy recommendations.

## 6. Handoff

- Next skill: `final-method-explainer` before `paper-section-writer`.
- Ready figures for paper after polish: Fig.Q1.1, Fig.Q1.2.
- Figures needing generation/improvement: `paper/figures/q1_network_pressure.png`, `paper/figures/q1_width_sensitivity.png`.
- Appendix candidates: Fig.Q1.A1, Fig.Q1.A2.
