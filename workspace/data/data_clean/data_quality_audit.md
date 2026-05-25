# Data Quality Audit

> Generated: 2026-05-25 14:00:06 +08:00  
> Skill: `data-auditor-cleaner`  
> Status: STRUCTURAL PASS / MODELING READINESS WITH WARNINGS

## Structural Checks

| Check | Result |
|---|---|
| Duplicate node IDs | 0 |
| Duplicate edge IDs | 0 |
| Duplicate stop IDs | 0 |
| Duplicate parking-zone IDs | 0 |
| Edge references to missing nodes | 0 |
| Candidate-stop references to missing nodes | 0 |
| Parking-zone references to missing nodes | 0 |
| Building-demand references to missing nodes | 0 |
| OD scenario references to missing nodes | 0 |

## Row Counts

| Clean file | Rows |
|---|---:|
| `network_nodes.csv` | 48 |
| `road_edges.csv` | 61 |
| `building_demand.csv` | 48 |
| `od_demand_scenarios.csv` | 144 |
| `parking_zones.csv` | 13 |
| `candidate_stops.csv` | 14 |
| `shuttle_params.csv` | 8 |
| `class_schedule.csv` | 13 |
| `student_population_overall.csv` | 14 |

## Remaining Warnings

| Area | Warning | Impact |
|---|---|---|
| Road edges | Length and width are map/scale assumptions, not measured engineering data. | Q1/Q3 PoCs can run, but final results need sensitivity analysis. |
| Candidate stops | All 14 stops still have `feasible = pending_confirm` and `interference_level = unknown`. | Q3 stop-selection results must be treated as preliminary until feasibility is reviewed. |
| Parking zones | 4 zones are confirmed, 7 are pending, 2 are no-parking; 6 records remain low confidence. | Q2 carrying capacity can be explored, but final capacity must rely on confirmed zones or scenario bands. |
| Shuttle cost | `cost_per_km` is blank. | Q3 can use relative vehicle-km cost, but not currency cost. |
| College population | College-level exact values are still missing. | Building/college demand weights remain proxy-based. |

## Readiness Judgment

```json
{
  "overall_readiness": "ready_for_poc_with_warnings",
  "final_modeling_readiness": "not_final",
  "reason": "Tables are structurally consistent and can support PoC scripts, but several critical fields remain assumptions or pending confirmation.",
  "recommended_next_skill": "method-selector",
  "recommended_next_action": "Run PoC scripts for draft candidates using data_clean, while marking Q2/Q3 outputs as preliminary until parking and stop feasibility are confirmed."
}
```

