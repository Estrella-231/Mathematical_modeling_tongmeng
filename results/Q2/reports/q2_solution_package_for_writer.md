# Q2 Solution Package for Paper Writer

> **Status**: Ready for Writer with parking-zone warnings  
> **Package built**: 2026-05-25 15:55:00 +08:00  
> **Sources**: `methods/Q2/q2_final_method_explanation.md`; `results/Q2/reports/q2_final_result_analysis.md`; `robustness/Q2/q2_robustness_report.md`; `methods/Q2/q2_figure_table_plan.md`

---

## 0. Quick Reference

- **Subquestion**: Q2 estimates legal/managed non-motorized parking capacity and priority parking-pressure zones.
- **Final method**: M1 hard-constraint spatial capacity accounting, supported by M3 hotspot pressure grading.
- **Key result**: confirmed baseline capacity is 3009 bikes, while draft capacity including pending zones is 4325 bikes and must not be treated as confirmed.
- **Confidence**: medium with parking confirmation caution.
- **Estimated paper pages**: about 1 page.

---

## 1. Subquestion Goal and Context

Q2 asks for the maximum campus carrying capacity for e-bikes/non-motorized parking under safety and traffic-smoothness constraints. The model computes effective parking area after exclusions, converts usable area to capacity, and uses pressure ratios to identify priority management zones.

## 2. Method Overview

### 2.1 Final Method: Hard-Constraint Spatial Capacity + Hotspot Grading

For each parking zone, subtract excluded area and enforce no-parking/fire-lane restrictions before computing capacity. Confirmed zones and pending zones are reported separately. M3 pressure grading is used only to support management prioritization.

### 2.2 Method Selection Narrative

M1 was selected because it directly answers the carrying-capacity question while respecting hard safety constraints. M2 remains a backup because it uses nearest-building proxy allocation. M3 is selected as support because it turns capacity and demand proxy into a practical hotspot list.

### 2.3 Relationship to Other Subquestions

Q2 consumes Q1 road-space and emergency-access constraints. Q2 outputs parking capacity, no-parking warnings, and hotspots that Q3 and Q4 can use when discussing shuttle substitution and governance.

---

## 3. Content for Paper Sections

### 3A. For "Model Construction" Section

**What to write**:
- Ready to write as-is: define parking zones \(\mathcal{Z}\), gross area \(A_z\), excluded area \(A_z^{\mathrm{ex}}\), and status \(f_z\).
- Ready to write as-is: capacity is computed only from effective usable area.
- Ready to write as-is: confirmed capacity and draft capacity are separate outputs.
- Needs adaptation: clearly label pressure ratios as proxy values.

**Key formulas to include**:
1. \(A_z^{\mathrm{eff}}=\max(A_z-A_z^{\mathrm{ex}},0)\) - converts spatial constraints into usable area.
2. \(\hat{C}_z=\lfloor A_z^{\mathrm{eff}}/(a_{\mathrm{bike}}\beta_{\mathrm{park}})\rfloor\) - central zone-capacity formula.
3. \(C_{\mathrm{conf}}=\sum_{f_z=\mathrm{confirmed}}\hat{C}_z\) - conservative capacity.
4. \(B_z=\hat{U}_z/\max(\hat{C}_z,1)\) - hotspot pressure ratio.

**Writer notes**:
- Do not combine confirmed and pending zones in the same final-capacity statement.
- Use capacity bands in the robustness section instead of one isolated number.

### 3B. For "Results Analysis" Section

**What to write**:
- Ready to write as-is: baseline confirmed capacity is 3009 bikes at 2.4 m2/bike.
- Ready to write as-is: draft capacity including pending zones is 4325 bikes, but this is a scenario value.
- Ready to write as-is: there are 7 pending zones and 2 no-parking zones.
- Ready to write as-is: PZ004 is the top pressure hotspot under the proxy model.

**Writer notes**:
- Emphasize "confirmed lower bound" and "draft expansion scenario".
- Avoid claiming observed parking demand.

### 3C. For "Robustness and Sensitivity" Section

**What to write**:
- Ready to write as-is: confirmed capacity ranges from 2407 to 3439 bikes under tested slot-area assumptions.
- Ready to write as-is: draft capacity ranges from 3460 to 4945 bikes under the same footprint range.
- Ready to write as-is: PZ004 remains the top hotspot under overload thresholds from 0.8 to 1.5.

### 3D. For "Conclusion" (per-subquestion portion)

**What to write**:
- Direct answer: Q2 provides a conservative confirmed carrying capacity and a draft expansion capacity.
- Key numbers to cite: 3009 confirmed bikes; 4325 draft bikes; confirmed sensitivity band 2407-3439; top hotspot PZ004.
- Limitation: pending zones and demand proxies prevent a single final absolute capacity or observed-overload claim.

---

## 4. Figure and Table Assignments

### Figures

| Figure File | Paper Section | Claim Supported | Draft Caption | Status |
|------------|---------------|-----------------|---------------|--------|
| `results/Q2/experiments/round1/figures/m1_capacity_by_zone.png` | Q2 Results | Capacity is distributed unevenly across zones. | Zone-level managed parking capacity under hard spatial constraints. | exists; needs paper polish |
| `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png` | Robustness | Capacity should be reported as a band. | Confirmed and draft parking capacity under different per-bike footprint assumptions. | exists; needs paper polish |
| `results/Q2/experiments/round1/figures/m3_pressure_distribution.png` | Q2 Hotspot Analysis | Hotspot pressure varies by zone and PZ004 is highest. | Proxy pressure ratio distribution across usable parking zones. | exists; needs paper polish |
| `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png` | Appendix | PZ004 remains stable as top hotspot. | Overloaded-zone count and top zone under threshold perturbation. | exists |

### Tables

| Table File | Paper Section | Claim Supported | Draft Caption | Status |
|-----------|---------------|-----------------|---------------|--------|
| `results/Q2/experiments/round1/tables/m1_zone_capacity.csv` | Q2 Results | Capacity and status must be separated by zone. | Zone-level capacity under confirmed, pending, and no-parking status. | exists |
| `robustness/Q2/q2_capacity_footprint_sensitivity.csv` | Robustness | Slot footprint changes capacity ranges. | Capacity sensitivity under per-bike footprint assumptions. | exists |
| `results/Q2/experiments/round1/tables/m3_zone_grade.csv` | Q2 Results | Priority hotspots can be ranked. | Parking-pressure grade and hotspot priority table. | exists |

---

## 5. Supported Claims Inventory

### Claims Ready for Paper (with evidence)

| # | Claim | Evidence | Confidence |
|---|-------|----------|------------|
| 1 | Confirmed baseline capacity is 3009 bikes. | `run_summary.json`; `m1_zone_capacity.csv` | medium |
| 2 | Draft capacity including pending zones is 4325 bikes and must be scenario-labeled. | `run_summary.json`; `m1_zone_capacity.csv` | medium |
| 3 | Confirmed capacity band is 2407-3439 bikes. | `q2_capacity_footprint_sensitivity.csv` | medium |
| 4 | PZ004 is the top proxy hotspot. | `m3_zone_grade.csv`; `q2_pressure_threshold_sensitivity.csv` | medium |

### Claims to Downgrade or Avoid

| # | Claim | Why Not Fully Supported | Suggested Alternative |
|---|-------|------------------------|----------------------|
| 1 | Campus final capacity is 4325 bikes. | Pending zones are not confirmed. | Draft scenario capacity is 4325 bikes. |
| 2 | PZ004 has observed overload. | Demand is proxy-based. | PZ004 is the top modeled pressure hotspot. |

### Claims from Eliminated Methods

| # | Method | Finding | Can Mention in Paper? |
|---|--------|---------|----------------------|
| 1 | Raw area division | Unsafe because fire lanes and no-parking zones are ignored. | yes, briefly |
| 2 | RL dispatch | Not needed for carrying-capacity estimation. | optional |
| 3 | Survey-only model | Cannot compute physical maximum capacity. | yes, briefly |

---

## 6. Paper Writing Sequence Suggestion

1. Start with hard exclusions and capacity formula.
2. Then report confirmed and draft capacity separately.
3. Add capacity sensitivity table/figure.
4. Finish with hotspot pressure as management-priority evidence.

---

## 7. Cross-References

- Final method explanation: `methods/Q2/q2_final_method_explanation.md`
- Final result analysis: `results/Q2/reports/q2_final_result_analysis.md`
- Robustness report: `robustness/Q2/q2_robustness_report.md`
- Candidate methods: `methods/Q2/q2_method_candidates.md`
- Iteration log: `methods/Q2/q2_method_iteration_log.md`
- Experiment outputs: `results/Q2/experiments/round1/`
- Global symbol table: `planning/symbol_table.md`
- Frozen numbers: `results/Q2/reports/frozen_numbers.json`

---

## 8. Package Completeness Checklist

- [x] Method explained
- [x] Results analyzed
- [x] Figures and tables assigned
- [x] Claims inventoried
- [x] Robustness addressed
- [x] Paper section mapping complete
- [x] Writer has all needed information - YES, with parking-zone confirmation warnings.
