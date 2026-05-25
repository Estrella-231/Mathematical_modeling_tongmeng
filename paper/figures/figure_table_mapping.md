# Paper Figure Mapping

> Generated at: 2026-05-25 16:47:00 +08:00  
> Script: `paper/figures/generate_paper_figures.py`  
> Manifest: `paper/figures/figure_manifest.json`  
> Render log: `paper/figures/render_check.log`

## Type 3 Paper Figures

| Figure ID | File | Paper section | Core claim | Primary source |
|---|---|---|---|---|
| Fig.Q1.1 | `paper/figures/q1_network_pressure.svg` / `.png` | Q1 Results | The cleaned graph identifies E024 as the priority pressure edge under proxy data. | `results/Q1/experiments/round1/tables/m1_link_flows.csv` |
| Fig.Q1.2 | `paper/figures/q1_width_sensitivity.svg` / `.png` | Robustness | OD reachability is stable while saturation magnitude changes under width perturbation. | `robustness/Q1/q1_width_sensitivity.csv` |
| Fig.Q2.1 | `paper/figures/q2_capacity_by_zone.svg` / `.png` | Q2 Results | Confirmed capacity and pending draft capacity must be separated. | `results/Q2/experiments/round1/tables/m1_zone_capacity.csv` |
| Fig.Q2.2 | `paper/figures/q2_capacity_footprint_sensitivity.svg` / `.png` | Robustness | Parking capacity should be reported as a range under footprint assumptions. | `robustness/Q2/q2_capacity_footprint_sensitivity.csv` |
| Fig.Q2.3 | `paper/figures/q2_parking_pressure_distribution.svg` / `.png` | Q2 Results | PZ004 is the highest proxy-pressure zone for field verification. | `results/Q2/experiments/round1/tables/m3_hotspot_pressure.csv` |
| Fig.Q3.1 | `paper/figures/q3_stop_coverage.svg` / `.png` | Q3 Results | The five selected stops provide 54.02% proxy coverage, conditional on field feasibility. | `results/Q3/experiments/round1/tables/m1_selected_stops.csv` |
| Fig.Q3.2 | `paper/figures/q3_route_map.svg` / `.png` | Q3 Results | A draft loop can connect the selected stops on the modeled road graph. | `results/Q3/experiments/round1/tables/m1_route_sequence.csv` |
| Fig.Q3.3 | `paper/figures/q3_stop_count_sensitivity.svg` / `.png` | Robustness | Coverage increases as more stops are allowed, supporting the five-stop tradeoff. | `robustness/Q3/q3_stop_count_sensitivity.csv` |
| Fig.Q4.1 | `paper/figures/q4_governance_roadmap.svg` / `.png` | Q4 Integrated Governance | Q4 recommendations integrate Q1-Q3 evidence without new unsupported numbers. | Q1-Q3 final result analyses and `paper/sections/q4.md` |

## Render Check Summary

All nine Type 3 paper figures have entries in `paper/figures/render_check.log` with `"passed": true`.

## Caption Notes

- Q1 figures must be described as route-pressure and sensitivity figures based on map-estimated geometry.
- Q2 figures must distinguish confirmed capacity from pending draft capacity.
- Q3 figures must state that stop feasibility and shuttle boarding demand remain unconfirmed.
- Q4 roadmap must be described as a traceability and governance figure, not an independent numerical model.
