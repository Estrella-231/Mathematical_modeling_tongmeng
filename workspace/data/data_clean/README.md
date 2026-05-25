# Cleaned Data Directory

> Updated: 2026-05-25 14:00:06 +08:00  
> Status: PoC-ready draft data, not final measured data.

The CSV files in this directory were promoted from annotation templates and raw transcriptions after structural audit.

## Files

| File | Rows | Use | Readiness |
|---|---:|---|---|
| `network_nodes.csv` | 48 | Q1/Q3 graph nodes | Draft usable |
| `road_edges.csv` | 61 | Q1/Q3 graph edges | Draft usable; length/width are assumptions |
| `building_demand.csv` | 48 | Q1/Q2/Q3 demand proxy | Draft usable; not observed counts |
| `od_demand_scenarios.csv` | 144 | Q1/Q3 OD scenarios | Draft usable; scenario assumptions |
| `parking_zones.csv` | 13 | Q2 capacity zones | Draft only; fire-lane status partly unconfirmed |
| `candidate_stops.csv` | 14 | Q3 candidate stops | Draft only; feasibility unconfirmed |
| `shuttle_params.csv` | 8 | Q3 shuttle parameters | Draft usable; cost missing |
| `class_schedule.csv` | 13 | Q1/Q3 class-transition periods | Usable after transcription review |
| `student_population_overall.csv` | 14 | Demand scale reference | Usable as dashboard transcription |

## Important

These files are clean enough for PoC scripts and internal feasibility checks, but not final enough for paper claims. Parking-zone areas, fire-lane clearance, stop feasibility, and road geometry need confirmation before final modeling.

