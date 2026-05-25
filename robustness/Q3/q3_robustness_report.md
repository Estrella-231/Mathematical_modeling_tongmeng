# Q3 Robustness and Sensitivity Report

## 1. Summary

- **Status**: needs_caution
- **Overall finding**: Stop coverage improves monotonically with more stops, but fleet sizing remains blocked without calibrated shuttle boarding demand.
- **Recommended next skill**: `figure-table-planner`

## 2. Claims Under Test

| # | Claim | Source | Importance |
|---|-------|--------|------------|
| 1 | Selected stops provide a draft spatial shuttle baseline. | `results/Q3/experiments/round1/tables/m1_selected_stops.csv` | high |
| 2 | Fleet size must not be computed from raw OD pressure. | `results/Q3/experiments/round1/metrics/m2_metrics.json` | high |
| 3 | Hub-spoke screening is backup evidence only. | `results/Q3/experiments/round1/tables/m3_hub_route_assignment.csv` | medium |

## 3. Baseline Comparison

### 3.1 Comparison Setup
- **Baseline**: M1 set-cover stop-loop route.
- **Main service model**: M2 timetable/fleet sizing guard.
- **Backup model**: M3 hub-spoke screening.
- **Comparison metric**: stop coverage, route feasibility, and demand calibration status.

### 3.2 Comparison Results

| Metric | Baseline | Main / Backup | Improvement | Meaningful? |
|--------|----------|---------------|-------------|-------------|
| Stop coverage at 5 stops | 0.540 | improves with more stops up to 0.682 | coverage-cost tradeoff visible | yes |
| Fleet status | not estimated | `INVALID_UNCALIBRATED_DEMAND` without capture rate | prevents false fleet claim | yes |
| Hypothetical capture sensitivity | not final | computed only for 2%, 5%, 10% capture examples | boundary illustration | medium |

### 3.3 Baseline Comparison Verdict
- M1 gives a usable spatial baseline.
- M2 correctly blocks false vehicle counts.
- M3 is a backup screening method and should not replace M1 unless final route comparison shows poor coverage.

## 4. Robustness Checks

### 4.1 Stop Count Sensitivity

- **Description**: Maximum selected stops varied from 3 to 7.
- **Status**: completed.
- **Artifact**: `robustness/Q3/q3_stop_count_sensitivity.csv`
- **Figure**: `robustness/Q3/figures/q3_stop_count_sensitivity.png`
- **Finding**: Coverage ranges from 0.374 to 0.682.
- **Conclusion stability**: More stops improve coverage, but physical feasibility remains unconfirmed.
- **Figure recommendation**: main paper.

### 4.2 Hypothetical Capture-Rate Sensitivity

- **Description**: Shuttle capture rate was tested at 2%, 5%, and 10% only as hypothetical scenarios.
- **Status**: completed with caution.
- **Artifact**: `robustness/Q3/q3_hypothetical_capture_sensitivity.csv`
- **Figure**: `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png`
- **Finding**: Without a capture rate the status remains `INVALID_UNCALIBRATED_DEMAND`; with hypothetical capture rates required buses range from 5 to 25.
- **Conclusion stability**: Fleet size is highly demand-assumption dependent.
- **Figure recommendation**: appendix, unless the final paper discusses demand calibration.

## 5. Supported Conclusions

| # | Conclusion | Supporting Check | Confidence |
|---|-----------|------------------|------------|
| 1 | Stop selection is useful for a draft spatial shuttle plan. | Stop count sensitivity | medium |
| 2 | No final fleet number should be reported yet. | Capture-rate sensitivity guard | high |

## 6. Fragile Conclusions

| # | Conclusion | Why Fragile | Boundary Condition | Recommended Qualification |
|---|------------|-------------|-------------------|--------------------------|
| 1 | Exact selected stop set is final. | All stops are pending confirmation. | Holds only after stop feasibility review. | Call it draft candidate stop set. |
| 2 | Any specific fleet size. | Depends on shuttle capture rate or calibrated demand. | Holds only with observed/calibrated boarding demand. | Do not report final fleet size yet. |

## 7. Conclusion Boundaries

| Conclusion | Valid When | May Fail When | Paper Guidance |
|-----------|------------|--------------|----------------|
| Stop plan improves coverage. | Candidate stops are physically feasible. | Stops interfere with roads or cannot be used. | State selected stops are preliminary. |
| Fleet sizing is blocked. | No shuttle capture or boarding demand exists. | A credible capture rate is supplied. | Present fleet as future calibrated calculation. |

## 8. Figure Placement Recommendations

| Figure | Content | Recommended Placement | Reason |
|--------|---------|----------------------|--------|
| `robustness/Q3/figures/q3_stop_count_sensitivity.png` | Stop count vs coverage | Main paper | Supports route/stop tradeoff. |
| `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png` | Hypothetical demand capture vs vehicles | Appendix | Boundary illustration, not final result. |

## 9. Remaining Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Stop feasibility is pending. | Selected stops may be infeasible. | Manual review or field confirmation. |
| Shuttle capture rate is missing. | Fleet and headway cannot be finalized. | Calibrate with survey, trial data, or defensible scenario. |

## 10. Generated Artifacts

- `robustness/Q3/q3_robustness_report.md`
- `robustness/Q3/q3_stop_count_sensitivity.csv`
- `robustness/Q3/q3_hypothetical_capture_sensitivity.csv`
- `robustness/Q3/figures/q3_stop_count_sensitivity.png`
- `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png`

## 11. Handoff

- **Next skill**: `figure-table-planner`
- **Supported conclusions**: stop coverage tradeoff; no final fleet number.
- **Fragile conclusions**: exact stop set; any vehicle count.
