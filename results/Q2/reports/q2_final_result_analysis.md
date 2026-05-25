# Q2 Final Result Analysis

## 1. Method Selection Summary

- **Final selected method**: M1 Hard-Constraint Spatial Capacity Accounting as the core capacity model, with M3 Hotspot Pressure Zone Grading as supporting management analysis.
- **Final status**: ready for paper use with parking-zone confirmation warnings.
- **Selection criteria**: hard safety constraints, capacity traceability, confirmed/draft separation, hotspot usefulness, and robustness to slot-footprint assumptions.

### Candidate Method Outcomes

| Method | Final Status | Evidence-Based Reason |
|--------|--------------|----------------------|
| M1 Hard-Constraint Spatial Capacity | CHOSEN | Directly computes carrying capacity from effective area and separates confirmed, pending, and no-parking zones. |
| M2 Capacity Allocation / Service-Radius Proxy | BACKUP | Helps show local shortage, but relies on nearest-building proxy rather than full zone-building distances. |
| M3 Hotspot Pressure Zone Grading | CHOSEN as support | Identifies priority pressure zones such as PZ004 and remains useful for governance communication. |

## 2. Final Results

### Key Numerical Outputs

| Result | Value | Interpretation |
|--------|-------|----------------|
| Baseline slot area | 2.4 m2/bike | Main footprint assumption for baseline capacity. |
| Confirmed capacity | 3009 bikes | Conservative capacity using confirmed zones only. |
| Draft capacity including pending zones | 4325 bikes | Scenario capacity if pending zones are later confirmed; not a final legal capacity. |
| Pending zones | 7 | Major data-warning source. |
| No-parking zones | 2 | Hard exclusions from capacity. |
| M2 served demand proxy | 3740.0 | Proxy-based local assignment result. |
| M2 local demand proxy | 10495.0 | Proxy demand basis, not observed parking demand. |
| M2 coverage ratio | 0.3564 | Shows substantial proxy shortage under current allocation assumptions. |
| M3 overloaded zones | 8 | Hotspot-screening result under current proxy thresholds. |
| Maximum pressure ratio | 9.6154 | Highest proxy pressure intensity. |
| Top hotspot | PZ004 | Main priority zone under the current proxy model. |

### Capacity Robustness

| Slot area (m2/bike) | Confirmed Capacity | Draft Capacity Including Pending |
|--------------------|-------------------:|---------------------------------:|
| 2.1 | 3439 | 4945 |
| 2.4 | 3009 | 4325 |
| 2.7 | 2674 | 3843 |
| 3.0 | 2407 | 3460 |

The confirmed capacity band is therefore 2407-3439 bikes under the tested footprint range, and the draft scenario band is 3460-4945 bikes.

### Final Figures

- `results/Q2/experiments/round1/figures/m1_capacity_by_zone.png`: shows zone-level capacity distribution; supports identifying capacity-contributing areas.
- `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png`: shows confirmed and draft capacity under different footprint assumptions; supports interval reporting.
- `results/Q2/experiments/round1/figures/m3_pressure_distribution.png`: shows pressure ratios by zone; supports hotspot screening.
- `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png`: appendix figure showing PZ004 remains the top zone under overload thresholds 0.8, 1.0, 1.2, and 1.5.

### Final Tables

- `results/Q2/experiments/round1/tables/m1_zone_capacity.csv`: zone capacity table with confirmed, pending, and no-parking labels.
- `robustness/Q2/q2_capacity_footprint_sensitivity.csv`: capacity band table for footprint sensitivity.
- `results/Q2/experiments/round1/tables/m3_zone_grade.csv`: hotspot grading table for management priority.
- `results/Q2/experiments/round1/tables/m2_capacity_allocation.csv`: backup allocation table; usable only as proxy shortage evidence.

## 3. Result Quality Assessment

- **Confidence level**: medium with caution.
- **Stable findings**:
  - Confirmed and draft capacities are computable and must be separated.
  - PZ004 is stable as the top pressure hotspot under tested overload thresholds.
  - Capacity should be reported as a band rather than one exact number.
- **Limitations**:
  - Seven zones are pending confirmation.
  - Parking areas and fire-lane status are partly unconfirmed.
  - Demand and pressure values are proxy-based, not observed parking counts.
- **Stability evidence**:
  - Confirmed capacity remains between 2407 and 3439 bikes across tested footprints.
  - Draft capacity remains between 3460 and 4945 bikes across tested footprints.
  - Overloaded-zone count remains 8 across tested thresholds; top zone remains PZ004.

## 4. Paper Writing Support

### Supported Claims

- The conservative confirmed capacity is 3009 bikes under the baseline 2.4 m2/bike footprint - supported by `m1_zone_capacity.csv`.
- A more robust capacity statement is a confirmed capacity band of 2407-3439 bikes - supported by `q2_capacity_footprint_sensitivity.csv`.
- Draft capacity including pending zones is 4325 bikes at baseline, but must be labeled scenario capacity - supported by M1 outputs.
- PZ004 is the top proxy pressure hotspot under the current model - supported by M3 outputs and threshold sensitivity.

### Claims to Avoid or Qualify

- Do not report 4325 as final confirmed capacity.
- Do not claim exact observed parking demand or observed overload.
- Do not use M2 allocation as a final service-radius optimization before a complete distance matrix is available.
- Do not merge no-parking zones into capacity calculations.

### Figure Placement Suggestions

- `results/Q2/experiments/round1/figures/m1_capacity_by_zone.png` -> Q2 Results Analysis.
- `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png` -> Robustness Analysis.
- `results/Q2/experiments/round1/figures/m3_pressure_distribution.png` -> Q2 Hotspot Analysis.
- `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png` -> Appendix.

### Table Placement Suggestions

- `results/Q2/experiments/round1/tables/m1_zone_capacity.csv` -> Q2 capacity table.
- `robustness/Q2/q2_capacity_footprint_sensitivity.csv` -> robustness/capacity interval table.
- `results/Q2/experiments/round1/tables/m3_zone_grade.csv` -> hotspot priority table.

## 5. Handoff

- **Ready for**: `solution-package-builder`.
- **Pending items**:
  - Paper-quality copies of Q2 figures under `paper/figures/`.
  - Manual confirmation of pending parking zones and fire-lane exclusions.
  - Q4 synthesis must preserve confirmed vs draft capacity separation.
