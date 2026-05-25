# Q3 Solution Package for Paper Writer

> **Status**: Ready for Writer for spatial route/stop plan; final fleet remains blocked  
> **Package built**: 2026-05-25 15:55:00 +08:00  
> **Sources**: `methods/Q3/q3_final_method_explanation.md`; `results/Q3/reports/q3_final_result_analysis.md`; `robustness/Q3/q3_robustness_report.md`; `methods/Q3/q3_figure_table_plan.md`

---

## 0. Quick Reference

- **Subquestion**: Q3 designs draft shuttle stops, loop route, and service-planning framework.
- **Final method**: M1 set-covering stop selection + loop route, with M2 timetable/fleet guard.
- **Key result**: a 5-stop draft loop covers 54.02% of proxy demand; final fleet and headway are blocked by missing boarding-demand calibration.
- **Confidence**: medium for spatial plan, high for no-final-fleet warning.
- **Estimated paper pages**: about 1 page.

---

## 1. Subquestion Goal and Context

Q3 asks for shuttle route, stop locations, vehicle deployment, and timetable. The current evidence supports a draft spatial stop/route plan and a cycle-time framework, but not final fleet size because raw campus OD pressure is not shuttle ridership.

## 2. Method Overview

### 2.1 Final Method: Stop Coverage + Loop Route + Fleet Guard

Select candidate stops by demand coverage, construct a loop route through selected stops on the campus graph, compute route length and cycle time, then stop before fleet sizing unless calibrated shuttle boarding demand is available.

### 2.2 Method Selection Narrative

M1 was selected because it directly produces stops and route sequence. M2 is selected as a guarded service framework because it prevents invalid fleet claims. M3 remains a hub-spoke backup and should not replace the loop unless later evidence shows the loop is infeasible.

### 2.3 Relationship to Other Subquestions

Q3 depends on Q1's road graph and bottleneck constraints and Q2's parking/no-parking constraints. Q3 outputs a draft shuttle plan for Q4, but Q4 must not claim final vehicle count or final headway.

---

## 3. Content for Paper Sections

### 3A. For "Model Construction" Section

**What to write**:
- Ready to write as-is: define candidate stops \(\mathcal{S}\), buildings \(\mathcal{B}\), coverage sets \(\Gamma_s\), selected-stop variable \(x_s^{\mathrm{stop}}\), and coverage variable \(z_b\).
- Ready to write as-is: present stop selection as a set-covering / coverage maximization problem.
- Ready to write as-is: present route cycle time from route length, speed, dwell time, and layover.
- Needs adaptation: make the no-false-fleet rule explicit and prominent.

**Key formulas to include**:
1. \(\max \sum_bN_bz_b-\lambda_s\sum_sx_s^{\mathrm{stop}}\) - stop coverage objective.
2. \(z_b\le\sum_{s:b\in\Gamma_s}x_s^{\mathrm{stop}}\) - coverage activation.
3. \(\hat{T}_r=60L_r/v_{\mathrm{bus}}+\tau_{\mathrm{dwell}}|\mathcal{S}_r|+\tau_{\mathrm{layover}}\) - cycle-time formula.
4. \(\hat{D}_{rt}^{\mathrm{bus}}=\mathrm{missing}\Rightarrow F_3=\mathrm{INVALID\_UNCALIBRATED\_DEMAND}\) - no false fleet rule.

**Writer notes**:
- Avoid any final bus-count wording.
- Describe selected stops as "draft candidate stops" because all stop feasibility labels remain pending.

### 3B. For "Results Analysis" Section

**What to write**:
- Ready to write as-is: selected stops are ST01, ST09, ST10, ST07, and ST08.
- Ready to write as-is: the 5-stop plan has 0.5402 proxy coverage and a 4748.0 m route cost proxy.
- Ready to write as-is: route length is 4.748 km and cycle time is 19.244 min.
- Ready to write as-is: final fleet status is `INVALID_UNCALIBRATED_DEMAND`.

**Writer notes**:
- The route result is usable as a spatial plan.
- The timetable formula is usable, but fleet/headway outputs are not final.

### 3C. For "Robustness and Sensitivity" Section

**What to write**:
- Ready to write as-is: stop-count sensitivity shows coverage increases from 0.3739 at 3 stops to 0.6821 at 7 stops.
- Ready to write as-is: the 5-stop plan sits between low-coverage compact plans and higher-coverage longer plans.
- For reference only: hypothetical capture-rate examples give 5, 13, and 25 buses, but all are appendix-only and not final.

### 3D. For "Conclusion" (per-subquestion portion)

**What to write**:
- Direct answer: Q3 provides a draft 5-stop loop route and identifies the missing demand calibration needed for fleet planning.
- Key numbers to cite: 5 selected stops; 54.02% proxy coverage; 4.748 km route; 19.244 min cycle time; `INVALID_UNCALIBRATED_DEMAND` fleet status.
- Limitation: no final fleet, headway, or cost can be claimed until shuttle boarding demand is calibrated.

---

## 4. Figure and Table Assignments

### Figures

| Figure File | Paper Section | Claim Supported | Draft Caption | Status |
|------------|---------------|-----------------|---------------|--------|
| `results/Q3/experiments/round1/figures/m1_stop_coverage.png` | Q3 Stop Selection Results | Selected stops cover a meaningful share of proxy demand. | Marginal demand coverage of selected draft shuttle stops. | exists; needs paper polish |
| `results/Q3/experiments/round1/figures/m1_route_map.png` | Q3 Route Design Results | A loop route can be constructed through selected stops. | Draft shuttle loop route over the campus graph. | exists; needs paper polish |
| `robustness/Q3/figures/q3_stop_count_sensitivity.png` | Robustness | Coverage improves as stop count increases. | Stop-count sensitivity of proxy coverage for candidate shuttle plans. | exists; needs paper polish |
| `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png` | Appendix | Fleet size depends on calibrated shuttle capture. | Appendix-only hypothetical capture-rate sensitivity; not a final fleet result. | exists |

### Tables

| Table File | Paper Section | Claim Supported | Draft Caption | Status |
|-----------|---------------|-----------------|---------------|--------|
| `results/Q3/experiments/round1/tables/m1_selected_stops.csv` | Q3 Results | Selected stops and coverage contributions are transparent. | Selected draft shuttle stops and demand-coverage attributes. | exists |
| `results/Q3/experiments/round1/tables/m1_route_sequence.csv` | Q3 Results or Appendix | Stops are connected into a route sequence. | Draft loop route sequence between selected stops. | exists |
| `results/Q3/experiments/round1/tables/m2_demand_calibration_required.csv` | Limitations / Q3 Results | Fleet cannot be finalized without calibrated boardings. | Demand calibration requirement for shuttle fleet sizing. | exists |
| `robustness/Q3/q3_stop_count_sensitivity.csv` | Robustness | Coverage-cost tradeoff depends on stop count. | Stop-count sensitivity for the draft shuttle stop model. | exists |

---

## 5. Supported Claims Inventory

### Claims Ready for Paper (with evidence)

| # | Claim | Evidence | Confidence |
|---|-------|----------|------------|
| 1 | A draft 5-stop loop can be constructed on the graph. | `m1_selected_stops.csv`; `m1_route_sequence.csv` | medium |
| 2 | The 5-stop plan covers 54.02% of proxy demand. | `m1_coverage_metrics.csv`; `run_summary.json` | medium |
| 3 | Stop coverage increases as stop count rises. | `q3_stop_count_sensitivity.csv` | medium |
| 4 | No final fleet size should be reported. | `m2_demand_calibration_required.csv`; `INVALID_UNCALIBRATED_DEMAND` | high |

### Claims to Downgrade or Avoid

| # | Claim | Why Not Fully Supported | Suggested Alternative |
|---|-------|------------------------|----------------------|
| 1 | The campus needs a specific number of shuttle vehicles. | Shuttle boarding demand is not calibrated. | Fleet sizing is blocked pending demand calibration. |
| 2 | Selected stops are physically final. | Feasibility and interference are pending. | Selected stops are draft candidates. |
| 3 | 5, 13, or 25 buses are final. | These are hypothetical capture-rate examples. | Use them only as appendix sensitivity. |

### Claims from Eliminated Methods

| # | Method | Finding | Can Mention in Paper? |
|---|--------|---------|----------------------|
| 1 | Route-only shortest loop | Misses stop selection and timetable. | yes, briefly |
| 2 | Full Benders decomposition | Too complex for current data. | optional |
| 3 | Heavy stochastic prediction | No passenger request series. | yes, briefly |
| 4 | Ant colony as main method | Adds randomness/tuning burden. | optional |

---

## 6. Paper Writing Sequence Suggestion

1. Start with stop coverage formulation.
2. Then write selected stops and route map result.
3. Add cycle-time formula and immediately explain fleet calibration blocker.
4. Put hypothetical capture-rate sensitivity in appendix only.

---

## 7. Cross-References

- Final method explanation: `methods/Q3/q3_final_method_explanation.md`
- Final result analysis: `results/Q3/reports/q3_final_result_analysis.md`
- Robustness report: `robustness/Q3/q3_robustness_report.md`
- Candidate methods: `methods/Q3/q3_method_candidates.md`
- Iteration log: `methods/Q3/q3_method_iteration_log.md`
- Experiment outputs: `results/Q3/experiments/round1/`
- Global symbol table: `planning/symbol_table.md`
- Frozen numbers: `results/Q3/reports/frozen_numbers.json`

---

## 8. Package Completeness Checklist

- [x] Method explained
- [x] Results analyzed
- [x] Figures and tables assigned
- [x] Claims inventoried
- [x] Robustness addressed
- [x] Paper section mapping complete
- [x] Writer has all needed information - YES for spatial plan; NO for final fleet/headway until demand calibration.
