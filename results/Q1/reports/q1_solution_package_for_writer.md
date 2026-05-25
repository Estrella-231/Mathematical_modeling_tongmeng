# Q1 Solution Package for Paper Writer

> **Status**: Ready for Writer with geometry warnings  
> **Package built**: 2026-05-25 15:55:00 +08:00  
> **Sources**: `methods/Q1/q1_final_method_explanation.md`; `results/Q1/reports/q1_final_result_analysis.md`; `robustness/Q1/q1_robustness_report.md`; `methods/Q1/q1_figure_table_plan.md`

---

## 0. Quick Reference

- **Subquestion**: Q1 analyzes campus road-route pressure and mixed pedestrian/e-bike bottlenecks.
- **Final method**: M1 link-cost graph assignment, supported by M2 mixed-flow conflict scoring.
- **Key result**: all modeled OD scenarios are reachable, and edge E024 is the shared top pressure/conflict priority link.
- **Confidence**: medium; results are map-based proxy conclusions.
- **Estimated paper pages**: about 1 page.

---

## 1. Subquestion Goal and Context

Q1 asks for campus micro-traffic route organization and congestion/bottleneck diagnosis. The model abstracts the campus as a graph, assigns OD flows to generalized-cost paths, and validates route-pressure results with a mixed-flow conflict score. Road widths and lengths are map-estimated, so the paper should describe results as planning-screening evidence rather than measured traffic counts.

## 2. Method Overview

### 2.1 Final Method: Link-Cost Graph Assignment + Conflict Validation

Use a campus graph \(G=(\mathcal{V},\mathcal{E})\). For each OD pair and time period, choose the minimum generalized-cost path, aggregate flow pressure to edges, compute saturation proxy, and then use conflict scoring to identify safety-sensitive bottlenecks.

### 2.2 Method Selection Narrative

M1 was selected because it produces the route/diversion outputs Q1 needs and reached all modeled OD scenarios. M2 is retained because Q1 is not just a shortest-path problem: mixed pedestrian/e-bike safety matters. M3 is kept only as a scenario backup because its draft intervention improvement depends on unconfirmed management measures.

### 2.3 Relationship to Other Subquestions

Q1 provides the shared road graph, bottleneck links, width constraints, and circulation warnings for Q2 parking and Q3 shuttle route design. Q4 may use Q1 only as a relative bottleneck and route-pressure source.

---

## 3. Content for Paper Sections

### 3A. For "Model Construction" Section

**What to write**:
- Ready to write as-is: define graph sets \(\mathcal{V},\mathcal{E},\mathcal{P},\mathcal{T}\), edge attributes \(L_e,W_e,I_e\), OD demand \(\hat{D}_{odt}\), and path \(p_{odt}\).
- Ready to write as-is: explain that route assignment minimizes a generalized edge cost using map-derived length, width, and bottleneck indicators.
- Ready to write as-is: define link flow, saturation proxy, and mixed-flow conflict score.
- Needs adaptation: phrase all congestion terms as "proxy" or "screening index".

**Key formulas to include**:
1. \(p_{odt}=\arg\min_{p\in\mathcal{R}_{od}}\sum_{e\in p}c_e\) - central route assignment formula.
2. \(\hat{F}_{et}=\sum_{(o,d)}\hat{D}_{odt}\mathbf{1}(e\in p_{odt})\) - converts OD demand into edge pressure.
3. \(\sigma_{et}=\hat{F}_{et}/\max(\mathrm{Cap}_e,\epsilon)\) - bottleneck screening index.
4. \(\hat{G}_{et}=\hat{F}_{et}m_e(1+\rho I_e)/\max(W_e,\epsilon)\) - safety validation score.

**Writer notes**:
- Keep M3 in method-selection discussion only.
- Avoid language such as "observed congestion"; use "modeled pressure" or "proxy saturation".

### 3B. For "Results Analysis" Section

**What to write**:
- Ready to write as-is: the graph reaches 144 of 144 modeled OD scenarios.
- Ready to write as-is: average path cost proxy is 779.807 and maximum path cost proxy is 2002.6.
- Ready to write as-is: edge E024 is both the top saturation edge and the top conflict edge.
- For reference only: M3 gives 5.8843% draft objective improvement, but not final intervention benefit.

**Writer notes**:
- The safest main claim is route feasibility plus bottleneck screening.
- Do not use M3 improvement as a headline result.

### 3C. For "Robustness and Sensitivity" Section

**What to write**:
- Ready to write as-is: width sensitivity keeps reachability at 144/144 for all tested width scales.
- Ready to write as-is: maximum saturation changes from 11.3181 to 7.5454 as width scale rises from 0.8 to 1.2.
- Ready to write as-is: top saturation edge remains E024 across width sensitivity.
- Needs adaptation: conflict-rank sensitivity belongs in the appendix because lower-ranked bottlenecks are less stable.

### 3D. For "Conclusion" (per-subquestion portion)

**What to write**:
- Direct answer: Q1 produces a connected OD routing model and identifies E024 as the main modeled pressure/safety priority.
- Key numbers to cite: 144/144 reachable OD scenarios; 779.807 average path cost proxy; 9.0545 baseline maximum saturation proxy; E024 top priority edge.
- Limitation: all geometry-dependent results are map-based proxy outputs.

---

## 4. Figure and Table Assignments

### Figures

| Figure File | Paper Section | Claim Supported | Draft Caption | Status |
|------------|---------------|-----------------|---------------|--------|
| `results/Q1/experiments/round1/figures/m1_network_paths.png` | Q1 Results Analysis | OD pressure can be mapped over the campus network. | Modeled route pressure over the campus graph; darker links indicate higher assigned OD pressure under map-based assumptions. | exists; needs paper polish |
| `robustness/Q1/figures/q1_width_sensitivity.png` | Robustness | Reachability is stable but saturation magnitude depends on width. | Sensitivity of Q1 reachability and maximum saturation to road-width scaling. | exists; needs paper polish |
| `results/Q1/experiments/round1/figures/m2_conflict_map.png` | Q1 Results or Appendix | Conflict scoring validates high-risk bottleneck locations. | Mixed-flow conflict-score map used as safety validation for route-pressure results. | exists |
| `robustness/Q1/figures/q1_conflict_rank_sensitivity.png` | Appendix | Bottleneck ranking is moderately stable under conflict-weight changes. | Top-link overlap under conflict-score weight perturbation. | exists |

### Tables

| Table File | Paper Section | Claim Supported | Draft Caption | Status |
|-----------|---------------|-----------------|---------------|--------|
| `results/Q1/experiments/round1/tables/m1_before_after_metrics.csv` | Q1 Results | Route assignment summary and proxy metrics. | Summary of Q1 graph-assignment route metrics. | exists |
| `results/Q1/experiments/round1/tables/m2_bottleneck_rank.csv` | Q1 Results | Priority bottleneck links can be ranked. | Ranked mixed-flow bottleneck links under the conflict-score model. | exists |
| `robustness/Q1/q1_width_sensitivity.csv` | Robustness | Width uncertainty affects saturation magnitude. | Width-sensitivity results for Q1 route feasibility and saturation proxy. | exists |

---

## 5. Supported Claims Inventory

### Claims Ready for Paper (with evidence)

| # | Claim | Evidence | Confidence |
|---|-------|----------|------------|
| 1 | The modeled Q1 graph connects all OD scenarios. | `m1_od_paths.csv`; `q1_width_sensitivity.csv` | high |
| 2 | E024 is the main priority link in current proxy results. | `run_summary.json`; `m2_bottleneck_rank.csv` | medium |
| 3 | Q1 saturation magnitude is sensitive to width assumptions. | `q1_width_sensitivity.csv` | high |

### Claims to Downgrade or Avoid

| # | Claim | Why Not Fully Supported | Suggested Alternative |
|---|-------|------------------------|----------------------|
| 1 | Exact measured congestion ratio on E024. | No observed traffic counts; widths are map-estimated. | E024 has the highest modeled saturation proxy. |
| 2 | M3 improves traffic by 5.8843% as final policy. | M3 interventions are draft and unconfirmed. | M3 shows a possible scenario improvement for reference. |

### Claims from Eliminated Methods

| # | Method | Finding | Can Mention in Paper? |
|---|--------|---------|----------------------|
| 1 | Full-campus microscopic CA | Too data-hungry for available evidence. | yes, briefly |
| 2 | Pure shortest path | Does not model capacity or safety. | yes, briefly |
| 3 | Black-box prediction | No historical series and poor interpretability. | yes, briefly |

---

## 6. Paper Writing Sequence Suggestion

1. Start with graph abstraction and route assignment formulas.
2. Then write Q1 result analysis using the OD reachability and E024 bottleneck evidence.
3. Add robustness width sensitivity after the main result.
4. Save M3 scenario discussion for a short method-comparison paragraph or appendix.

---

## 7. Cross-References

- Final method explanation: `methods/Q1/q1_final_method_explanation.md`
- Final result analysis: `results/Q1/reports/q1_final_result_analysis.md`
- Robustness report: `robustness/Q1/q1_robustness_report.md`
- Candidate methods: `methods/Q1/q1_method_candidates.md`
- Iteration log: `methods/Q1/q1_method_iteration_log.md`
- Experiment outputs: `results/Q1/experiments/round1/`
- Global symbol table: `planning/symbol_table.md`
- Frozen numbers: `results/Q1/reports/frozen_numbers.json`

---

## 8. Package Completeness Checklist

- [x] Method explained
- [x] Results analyzed
- [x] Figures and tables assigned
- [x] Claims inventoried
- [x] Robustness addressed
- [x] Paper section mapping complete
- [x] Writer has all needed information - YES, with geometry/proxy warnings.
