# Q2 Method Candidate Pool

> Generated: 2026-05-24 22:39:11 +08:00  
> Status: POC VALIDATED WITH PARKING WARNINGS - all Q2 candidate PoCs ran on `workspace/data/data_clean/`.  
> Gate note: Q2 has runnable PoCs and feasibility numbers, but parking-zone areas and fire-lane status remain partly unconfirmed.

## 1. Subquestion Summary

- **Goal**: Estimate campus electric-bike/non-motorized carrying capacity under traffic-smoothness and fire-safety constraints.
- **Problem type**: evaluation + optimization.
- **Required output**: maximum managed capacity, zone-level capacity/allocation, total-volume control basis, safety constraint explanation.
- **Input data available**: problem parse, campus map screenshot, population screenshot, standard summaries, Q2 literature analysis.
- **Dependencies**: depends on Q1 road-space constraints and must remain consistent with Q3 demand substitution.
- **Constraints**: fire lanes and emergency space are hard exclusions; raw area division is insufficient.

## 2. Candidate Method Pool

### Candidate M1: Hard-Constraint Spatial Capacity Accounting [CHOSEN]

- **Math idea**: Partition the campus into candidate parking zones. For each zone, subtract fire lanes, road-clearance buffers, entrance buffers, and unsuitable space, then divide effective area by standard per-bike parking footprint plus maneuvering coefficient. Sum feasible zone capacities to get campus carrying capacity.
- **Why it fits this subquestion**: It directly answers "maximum capacity" and respects the hard no-fire-lane constraint.
- **Strengths**:
  - Most transparent capacity calculation.
  - Easy to audit and explain to management.
- **Weaknesses**:
  - Sensitive to effective-area extraction and per-bike footprint assumptions.
  - Does not by itself optimize demand-zone matching.
- **Expected programmer outputs**:
  - Result files: `results/Q2/q2_zone_capacity.csv`, `results/Q2/q2_capacity_sensitivity.csv`
  - Figures: `paper/figures/q2_parking_zone_map.png`, `paper/figures/q2_capacity_by_zone.png`
  - Metrics: legal capacity, effective area, excluded area, capacity sensitivity range.
- **Evaluation criteria**: Every capacity number traces to effective area and hard exclusions; sensitivity range is reported.
- **Implementation difficulty**: easy-medium
- **First-round priority**: high
- **Data requirements**: parking-zone polygons/areas, fire-lane exclusions, road buffers, vehicle footprint, aisle/spacing parameters.
- **Literature support**: STD-2 fire-lane constraints; STD-1 parking service radius; Q2-1 facility demand context.
- **Estimated implementation time**: 3-5 hours after data audit.
- **PoC script**: `methods/Q2/poc/m1_spatial_capacity_poc.py` - 8 lines; runs on `parking_zones.csv`.
- **Feasibility number**: `zones=13, confirmed_capacity=3010, draft_capacity=4329, no_parking_zones=2`.
- **PoC verdict**: PASS WITH WARNING - capacity accounting runs, but draft capacity depends on pending parking-zone confirmation.

### Candidate M2: Capacity Allocation + Service-Radius Optimization [BACKUP]

- **Math idea**: Use the physical capacities from M1 as upper bounds, then allocate parking supply to nearby building demand under service-radius, overload, and safety constraints. The objective minimizes unmet demand and walking/access cost while respecting zone capacity.
- **Why it fits this subquestion**: It turns capacity into an actionable allocation policy instead of a single campus total.
- **Strengths**:
  - Identifies local shortage and overflow risk.
  - Bridges Q2 capacity control and Q3 shuttle-demand justification.
- **Weaknesses**:
  - Requires building-level demand estimates and distance matrix.
  - Can look falsely precise if demand scenarios are weak.
- **Expected programmer outputs**:
  - Result files: `results/Q2/q2_capacity_allocation.csv`, `results/Q2/q2_zone_overload.csv`
  - Figures: `paper/figures/q2_supply_demand_map.png`, `paper/figures/q2_overload_ratio.png`
  - Metrics: unmet demand, overload ratio, service-radius coverage, allocation utilization.
- **Evaluation criteria**: Demand is covered within service radius without violating hard capacities.
- **Implementation difficulty**: medium
- **First-round priority**: medium
- **Data requirements**: M1 outputs, building demand by period, zone-building distance matrix, service-radius threshold.
- **Literature support**: Q2-2 capacity allocation; Q2-1 walking distance; STD-1 service radius.
- **Estimated implementation time**: 5-7 hours after data audit.
- **PoC script**: `methods/Q2/poc/m2_capacity_allocation_poc.py` - 12 lines; runs on `parking_zones.csv` and `building_demand.csv`.
- **Feasibility number**: `usable_zones=11, served_demand=2545.3, local_demand=3673.2, coverage=0.693`.
- **PoC verdict**: PASS WITH WARNING - nearest-building allocation is feasible, but service-radius/distance matrix should replace this proxy later.

### Candidate M3: Hotspot Pressure Evaluation And Zone Grading [BACKUP]

- **Math idea**: Compute parking pressure as demand divided by legal capacity for each zone, then classify zones into overloaded, tight, balanced, and spare categories. Combine pressure with site suitability indicators to prioritize governance actions.
- **Why it fits this subquestion**: It helps explain where capacity control should be strictest and supports policy communication.
- **Strengths**:
  - Very interpretable and visually useful.
  - Good as a robustness layer against M1/M2 results.
- **Weaknesses**:
  - Requires demand estimation.
  - Classification thresholds need justification.
- **Expected programmer outputs**:
  - Result files: `results/Q2/q2_hotspot_pressure.csv`, `results/Q2/q2_zone_grade.csv`
  - Figures: `paper/figures/q2_hotspot_grade_map.png`, `paper/figures/q2_pressure_distribution.png`
  - Metrics: pressure ratio, zone grade, top hotspot list.
- **Evaluation criteria**: Hotspot ranking is stable under demand and footprint sensitivity.
- **Implementation difficulty**: easy
- **First-round priority**: medium
- **Data requirements**: zone capacity, zone demand, site suitability indicators, pressure thresholds.
- **Literature support**: Q2-4 congestion density/hotspot analysis; Q2-3 site evaluation.
- **Estimated implementation time**: 3-4 hours after data audit.
- **PoC script**: `methods/Q2/poc/m3_hotspot_pressure_poc.py` - 12 lines; runs on `parking_zones.csv` and `building_demand.csv`.
- **Feasibility number**: `zones=11, overloaded=6, max_pressure=3.36, top_zone=PZ004`.
- **PoC verdict**: PASS WITH WARNING - hotspot grading is feasible; pressure values are scenario proxies, not observed demand.

## 3. Rejected Methods

| Method | Reason for Rejection |
|--------|---------------------|
| Raw total area divided by vehicle footprint | Violates fire-lane and traffic-smoothness requirements; can overstate capacity. |
| Reinforcement-learning bike dispatch | Overkill for carrying-capacity estimation; no dynamic relocation data. |
| Pure satisfaction survey model | Cannot answer physical maximum capacity or safety feasibility. |

## 4. Baseline Designation

- **Baseline**: M1 hard-constraint spatial capacity accounting.
- **Why this baseline**: The required answer is first a legal/physical capacity number; all richer methods must respect it.

## 5. First-Round Execution Recommendation

- **Implement first**: M1, then M3 if demand estimates are available.
- **Reason**: M1 establishes the capacity ceiling; M3 identifies where the ceiling is locally binding.
- **When to try others**: Try M2 when a credible building-zone distance matrix and demand scenario are ready.
- **What to look for in round 1**: Whether capacity is dominated by a few large areas, and whether fire-lane exclusions materially change the total.

## 6. Cross-Method Comparison Matrix

| Criterion | M1 Spatial Capacity | M2 Allocation Optimization | M3 Hotspot Grading |
|-----------|---------------------|----------------------------|--------------------|
| Interpretability | High | Medium | High |
| Data requirement satisfaction | Medium | Low | Medium |
| Implementation complexity | Medium | Medium-High | Low |
| Literature support | High | High | High |
| Expected accuracy/fit | Medium | High if demand reliable | Medium |
| Robustness potential | High | Medium | High |

## 7. Handoff

- **Next skill**: `data-auditor-cleaner`
- **Required inputs for next skill**:
  - Candidate parking zones and approximate areas.
  - Fire-lane, emergency, entrance, and road-clearance exclusions.
  - Electric-bike footprint and spacing parameters.
  - Building/zone demand proxy and zone-building distance matrix.
  - Service-radius and parking-compliance assumptions.
