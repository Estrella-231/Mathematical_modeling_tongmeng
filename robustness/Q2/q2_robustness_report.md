# Q2 Robustness and Sensitivity Report

## 1. Summary

- **Status**: needs_caution
- **Overall finding**: Confirmed capacity remains computable under footprint sensitivity, but draft capacity depends strongly on pending parking-zone confirmation.
- **Recommended next skill**: `figure-table-planner`

## 2. Claims Under Test

| # | Claim | Source | Importance |
|---|-------|--------|------------|
| 1 | Confirmed capacity and draft capacity must be reported separately. | `results/Q2/experiments/round1/run_summary.json` | high |
| 2 | PZ004 is a major pressure hotspot under current proxy demand. | `results/Q2/experiments/round1/tables/m3_zone_grade.csv` | medium |

## 3. Baseline Comparison

### 3.1 Comparison Setup
- **Baseline**: M1 hard-constraint spatial capacity.
- **Main/validation model**: M3 hotspot pressure grading.
- **Comparison metric**: Capacity bands and overload count.

### 3.2 Comparison Results

| Metric | Baseline | Main / Validation | Improvement | Meaningful? |
|--------|----------|-------------------|-------------|-------------|
| Confirmed capacity | 3009 | used as hard upper bound | safety traceability | yes |
| Draft capacity | 4325 | used only as scenario | prevents overclaiming | yes |
| Top pressure zone | M2/M3 proxy | PZ004 across thresholds | stable top hotspot | medium |

### 3.3 Baseline Comparison Verdict
- M1 is the reliable capacity ceiling method.
- M3 helps identify local pressure but depends on proxy demand and pending-zone assumptions.

## 4. Robustness Checks

### 4.1 Footprint Sensitivity

- **Description**: Per-bike area was varied from 2.1 to 3.0 m2.
- **Status**: completed.
- **Artifact**: `robustness/Q2/q2_capacity_footprint_sensitivity.csv`
- **Figure**: `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png`
- **Finding**: Confirmed capacity ranges from 2407 to 3439; draft capacity ranges from 3460 to 4945.
- **Conclusion stability**: Capacity order is stable, but exact number is footprint-sensitive.
- **Figure recommendation**: main paper.

### 4.2 Pressure Threshold Sensitivity

- **Description**: Overload threshold was varied from 0.8 to 1.5.
- **Status**: completed.
- **Artifact**: `robustness/Q2/q2_pressure_threshold_sensitivity.csv`
- **Figure**: `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png`
- **Finding**: Overloaded-zone count ranges from 8 to 8; top zone remains PZ004.
- **Conclusion stability**: Hotspot count is threshold-sensitive, while the strongest hotspot is stable under tested thresholds.
- **Figure recommendation**: appendix.

## 5. Supported Conclusions

| # | Conclusion | Supporting Check | Confidence |
|---|-----------|------------------|------------|
| 1 | Confirmed capacity can be reported as a conservative capacity band. | Footprint sensitivity | medium |
| 2 | Draft capacity must be labeled as scenario capacity. | Pending-share calculation | high |
| 3 | PZ004 is a priority hotspot in the current proxy model. | Pressure threshold sensitivity | medium |

## 6. Fragile Conclusions

| # | Conclusion | Why Fragile | Boundary Condition | Recommended Qualification |
|---|------------|-------------|-------------------|--------------------------|
| 1 | A single exact campus capacity value. | Depends on per-bike area and pending-zone confirmation. | Holds only for selected slot-area assumption. | Report a capacity band. |
| 2 | Exact overload count. | Changes with pressure threshold and proxy demand. | Holds only under current demand proxy. | Use hotspot category as planning signal. |

## 7. Conclusion Boundaries

| Conclusion | Valid When | May Fail When | Paper Guidance |
|-----------|------------|--------------|----------------|
| Confirmed capacity is conservative. | Confirmed zones remain legal and usable. | Field review changes areas/fire-lane clearance. | State data source and sensitivity band. |
| Pending zones increase draft capacity. | Pending zones are later confirmed. | Pending zones are rejected. | Keep separate confirmed and draft totals. |

## 8. Figure Placement Recommendations

| Figure | Content | Recommended Placement | Reason |
|--------|---------|----------------------|--------|
| `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png` | Capacity vs footprint | Main paper | Directly supports capacity claim. |
| `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png` | Overload count vs threshold | Appendix | Useful detail for hotspot interpretation. |

## 9. Remaining Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Parking areas and fire-lane status are partly pending. | Draft capacity may overstate feasible supply. | Field/manual confirmation before final claim. |
| Building demand is proxy-based. | Hotspot pressure may shift. | Treat as screening rather than observed count. |

## 10. Generated Artifacts

- `robustness/Q2/q2_robustness_report.md`
- `robustness/Q2/q2_capacity_footprint_sensitivity.csv`
- `robustness/Q2/q2_pressure_threshold_sensitivity.csv`
- `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png`
- `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png`

## 11. Handoff

- **Next skill**: `figure-table-planner`
- **Supported conclusions**: conservative capacity band; PZ004 hotspot screening.
- **Fragile conclusions**: exact capacity number; exact overload count.
