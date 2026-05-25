# Q1 Final Method Explanation

## 1. Method Selection Summary

- **Final selected method**: M1 Link-Cost Graph Assignment as the core model, with M2 Mixed-Flow Conflict Score as the safety validation layer.
- **Selection date / round**: 2026-05-25, Round 1 after PoC validation, experiment report, robustness check, and figure-table planning.
- **Modeler**: modeling workflow team.

### Candidate Methods Considered

| Method | Status | Reason |
|--------|--------|--------|
| M1: Link-Cost Graph Assignment + Before-After Scenario Simulation | Selected - Final core | Round 1 reached all 144 OD scenarios and directly produces route/diversion outputs required by Q1. |
| M2: Mixed-Flow Conflict Score on Bottleneck Links | Selected - Supporting validation | Round 1 identified high-risk mixed-flow links such as E024 and provides safety/bottleneck interpretation that M1 alone cannot supply. |
| M3: Multi-Objective Traffic Organization Optimization | Retained as scenario backup | Round 1 produced a draft objective improvement, but intervention candidates are not field-confirmed, so it is not safe as the final policy model. |
| Full-campus microscopic cellular automata | Eliminated before experiments | Requires detailed microscopic pedestrian/e-bike trajectories unavailable in the current data. |
| Pure shortest-path routing | Eliminated before experiments | Ignores capacity, width, and mixed-flow safety. |
| Black-box traffic prediction | Eliminated before experiments | No historical labeled traffic series and poor interpretability for governance recommendations. |

### Selection Justification

- **Why this method was chosen**: M1 answers the main Q1 requirement: it constructs route-level assignments over the campus graph and produces OD paths, link flows, and congestion/saturation proxies. M2 is kept as a formal validation layer because the problem is not only about shortest travel, but also about pedestrian and e-bike mixing risk.
- **Trade-offs accepted**: Road lengths and widths are map-estimated. Therefore, exact saturation values and travel-time reductions cannot be claimed as measured quantities; they are proxy screening metrics and must be accompanied by width sensitivity.
- **Key differentiator**: M1 is the only candidate that simultaneously provides full OD reachability, path-level outputs, and a transparent basis for diversion planning. M2 adds safety evidence without making the model data-hungry.

## 2. Model Assumptions

### Necessary Assumptions (model breaks without them)

| # | Assumption | Justification | Impact if Violated |
|---|------------|---------------|--------------------|
| 1 | The campus road system can be represented as a graph \(G=(\mathcal{V},\mathcal{E})\). | Q1 requires route choice, bottleneck screening, and diversion analysis. | OD paths, link flows, and bottleneck rankings lose spatial meaning. |
| 2 | Each modeled OD pair has at least one feasible path in the cleaned graph. | Round 1 confirms 144/144 reachable OD scenarios. | The model cannot compare diversion or congestion for disconnected OD pairs. |
| 3 | Link length, width, mode permission, and bottleneck flags are adequate inputs for generalized cost and capacity proxy. | These are the auditable fields in `road_edges.csv`. | Cost and saturation rankings may be misleading. |
| 4 | OD scenario demand is sufficient for relative link-pressure comparison. | No observed trajectory or count data exist. | Link-flow estimates cannot support even relative bottleneck screening. |
| 5 | Mixed-flow conflict risk can be approximated at the link level. | M2 uses width, flow, mode mixing, and bottleneck flags as interpretable safety proxies. | Safety interpretation must be removed or replaced by microscopic simulation. |

### Simplifying Assumptions (model works approximately without them)

| # | Assumption | Justification | Impact if Relaxed |
|---|------------|---------------|-------------------|
| 1 | Travelers choose minimum generalized-cost routes. | A standard and explainable approximation for campus routing. | A stochastic or multi-route assignment could distribute flows more smoothly. |
| 2 | Link costs are separable by edge. | Keeps the model implementable under limited data. | Intersection delay and queue spillback would require richer traffic data. |
| 3 | Capacity is a width-based proxy rather than a measured road capacity. | Width is available; observed traffic counts are not. | Absolute saturation values may change; robustness analysis partly mitigates this. |
| 4 | Conflict score is a weighted proxy rather than a microscopic simulation. | Avoids unsupported CA/SFM assumptions. | The result should be called a bottleneck screen, not a measured conflict count. |

## 3. Symbols and Notation

### Sets and Indices

| Symbol | Meaning | Domain / Range |
|--------|---------|----------------|
| \(\mathcal{V}\) | campus graph nodes | intersections, gates, buildings, dorms, canteens |
| \(\mathcal{E}\) | campus graph links | road/path segments |
| \(\mathcal{P}\) | OD pairs | \((o,d), o,d\in\mathcal{V}\) |
| \(\mathcal{T}\) | time periods | peak/class transition scenarios |
| \(e\) | edge index | \(e\in\mathcal{E}\) |
| \((o,d)\) | OD-pair index | \((o,d)\in\mathcal{P}\) |
| \(t\) | time-period index | \(t\in\mathcal{T}\) |

### Parameters (given or estimated)

| Symbol | Meaning | Value / Source | Unit |
|--------|---------|----------------|------|
| \(L_e\) | length of edge \(e\) | `road_edges.csv`, map-estimated | m |
| \(W_e\) | usable width of edge \(e\) | `road_edges.csv`, map-estimated | m |
| \(\mu_e\) | allowed travel modes on edge \(e\) | `road_edges.csv` | category |
| \(I_e\) | bottleneck indicator | `road_edges.csv` | 0/1 |
| \(\hat{D}_{odt}\) | scenario demand for OD pair \((o,d)\) in period \(t\) | `od_demand_scenarios.csv` | persons/hour proxy |
| \(v_{\lim}\) | campus speed-limit reference | problem statement / assumption | km/h |
| \(\gamma_k\) | generalized-cost weights | model parameter, sensitivity-tested conceptually | dimensionless |

### Decision Variables (controlled by the model)

| Symbol | Meaning | Domain | Unit |
|--------|---------|--------|------|
| \(\alpha_{odr}\) | share of OD demand assigned to route \(r\) | \([0,1]\) | ratio |
| \(x_e^{\mathrm{one}}\) | whether one-way operation is proposed on edge \(e\) | \(\{0,1\}\) | none |
| \(x_{et}^{\mathrm{lim}}\) | whether time-window restriction is proposed | \(\{0,1\}\) | none |
| \(x_e^{\mathrm{sep}}\) | whether separation treatment is proposed | \(\{0,1\}\) | none |

### State Variables (computed from decisions and parameters)

| Symbol | Meaning | Computation | Unit |
|--------|---------|-------------|------|
| \(c_e\) | generalized edge cost | function of \(L_e,W_e,\mu_e,I_e\) | cost proxy |
| \(p_{odt}\) | selected path for OD pair and period | shortest path over \(c_e\) | edge list |
| \(\hat{F}_{et}\) | assigned flow on edge \(e\) | sum of OD demand whose path uses \(e\) | persons/hour proxy |
| \(\mathrm{Cap}_e\) | link capacity proxy | width/mode-based formula | persons/hour proxy |
| \(\sigma_{et}\) | saturation proxy | \(\hat{F}_{et}/\max(\mathrm{Cap}_e,\epsilon)\) | ratio |
| \(\hat{G}_{et}\) | mixed-flow conflict score | flow, width, mode-mix, and bottleneck proxy | score |

### Outputs (delivered to the paper / downstream)

| Symbol | Meaning | Format |
|--------|---------|--------|
| \(\Pi_1\) | Q1 traffic organization plan | route pressure map, bottleneck list, management suggestions |
| \(\boldsymbol{\eta}\) | improvement / pressure metrics | table by OD/link/period |
| \(B_1\) | bottleneck priority list | ranked edge table |

## 4. Mathematical Model

### 4.1 Objective Function / Evaluation Criterion

For each edge, define a generalized travel cost:

\[
c_e = \gamma_L L_e + \gamma_W \frac{L_e}{\max(W_e,\epsilon)} + \gamma_I I_e + \gamma_M \mathbf{1}_{\mathrm{mixed}}(e).
\]

For each OD pair and time period, the assigned path is:

\[
p_{odt} = \arg\min_{p\in\mathcal{R}_{od}} \sum_{e\in p} c_e.
\]

The Q1 core evaluation criterion is route feasibility plus pressure screening:

\[
\min \left(\sum_{(o,d),t}\hat{D}_{odt}\sum_{e\in p_{odt}} c_e,\quad
\max_{e,t}\sigma_{et}\right),
\]

with M2 used to screen safety:

\[
\hat{G}_{et}=\frac{\hat{F}_{et}\cdot m_e\cdot(1+\rho I_e)}{\max(W_e,\epsilon)},
\]

where \(m_e\) is a mixed-mode exposure coefficient.

### 4.2 Constraints

1. Flow assignment:

\[
\hat{F}_{et}=\sum_{(o,d)\in\mathcal{P}}\hat{D}_{odt}\mathbf{1}(e\in p_{odt}).
\]

2. OD reachability:

\[
p_{odt}\neq\emptyset,\quad \forall (o,d)\in\mathcal{P},t\in\mathcal{T}.
\]

3. Capacity proxy:

\[
\mathrm{Cap}_e = k_{\mathrm{cap}} W_e \cdot a_e,\quad a_e>0,
\]

where \(a_e\) adjusts for road/path type and allowed modes.

4. Safety and planning consistency:

\[
x_e^{\mathrm{sep}},x_e^{\mathrm{one}},x_{et}^{\mathrm{lim}}\in\{0,1\},
\]

and any final management measure must preserve emergency access, avoid no-entry contradictions, and not violate Q2/Q3 spatial constraints.

### 4.3 Solution Procedure

**Step 1**: Build graph \(G=(\mathcal{V},\mathcal{E})\) from `network_nodes.csv` and `road_edges.csv`.

**Step 2**: Compute edge cost \(c_e\) from length, width, bottleneck flag, and mixed-mode exposure.

**Step 3**: For every OD scenario \((o,d,t)\), solve shortest path and record path edges, path cost, and reachability.

**Step 4**: Aggregate OD demand onto edges to obtain \(\hat{F}_{et}\).

**Step 5**: Compute capacity and saturation proxies \(\mathrm{Cap}_e\) and \(\sigma_{et}\).

**Step 6**: Compute M2 conflict scores \(\hat{G}_{et}\), rank bottlenecks, and compare with high-saturation edges.

**Step 7**: Use Q1 robustness outputs to report sensitivity of reachability and saturation under width perturbation.

**Step 8**: Translate high-pressure and high-conflict links into traffic organization recommendations. M3 draft interventions may be cited only as scenario screening, not final effectiveness.

### 4.4 Key Formulas Summary

- Edge cost: \(c_e = \gamma_L L_e+\gamma_W L_e/\max(W_e,\epsilon)+\gamma_I I_e+\gamma_M\mathbf{1}_{\mathrm{mixed}}(e)\).
- Path assignment: \(p_{odt}=\arg\min_p\sum_{e\in p}c_e\).
- Link flow: \(\hat{F}_{et}=\sum_{(o,d)}\hat{D}_{odt}\mathbf{1}(e\in p_{odt})\).
- Saturation proxy: \(\sigma_{et}=\hat{F}_{et}/\max(\mathrm{Cap}_e,\epsilon)\).
- Conflict score: \(\hat{G}_{et}=\hat{F}_{et}m_e(1+\rho I_e)/\max(W_e,\epsilon)\).

## 5. Evaluation Metrics

| Metric | Formula | Expected Range | Interpretation |
|--------|---------|----------------|----------------|
| OD reachability | \(\sum_{(o,d),t}\mathbf{1}(p_{odt}\neq\emptyset)\) | 0 to total OD scenarios | Higher is better; Round 1 has 144/144. |
| Average path cost | mean\((\sum_{e\in p_{odt}}c_e)\) | positive | Lower indicates more efficient routing under the cost proxy. |
| Maximum saturation proxy | \(\max_{e,t}\sigma_{et}\) | \(\ge 0\) | High values flag bottlenecks; not a measured congestion ratio. |
| Total conflict score | \(\sum_{e,t}\hat{G}_{et}\) | \(\ge 0\) | Lower is safer under the proxy. |
| Top-k bottleneck stability | overlap of top-k ranked links under perturbation | 0 to k | Higher means bottleneck ranking is more robust. |

## 6. Relationship to Other Subquestions

- **Inputs from other subquestions**: none required upstream, but Q1 uses global data definitions and standard constraints.
- **Outputs to other subquestions**: road graph, bottleneck links, passability/width constraints, and route-pressure patterns for Q2 parking and Q3 shuttle design.
- **Shared symbols**: \(\mathcal{V}, \mathcal{E}, W_e, \hat{D}_{odt}, \mathcal{T}, \Pi_1\).
- **Consistency notes**: Q2 must not allocate parking to circulation or emergency space needed by Q1; Q3 stops/routes must not intensify Q1 bottlenecks.

## 7. Paper Writing Guidance

### Suggested Section Flow

1. Graph abstraction and OD scenario construction - introduce \(\mathcal{V},\mathcal{E},\mathcal{P},\mathcal{T}\).
2. Generalized link-cost routing - show edge-cost and shortest-path formulas.
3. Link-flow and saturation proxy - explain how route pressure is aggregated.
4. Mixed-flow conflict validation - introduce M2 as safety screen.
5. Robustness and limitations - report width sensitivity and proxy nature.

### Formulas to Show in Paper

- Edge cost \(c_e\): explains how map geometry becomes route cost.
- Path assignment \(p_{odt}\): central Q1 routing formula.
- Saturation proxy \(\sigma_{et}\): supports bottleneck identification.
- Conflict score \(\hat{G}_{et}\): supports safety-priority interpretation.

### Assumptions to Highlight

- Road geometry is map-estimated; exact saturation must be reported as a proxy.
- M2 is not a microscopic simulation; it is a transparent safety-screening layer.
- M3's objective improvement is scenario evidence, not final policy effect.

### Eliminated Methods to Mention

- Full-campus CA: rejected because required microscopic trajectory data are unavailable.
- Pure shortest path: rejected because it ignores capacity and mixed-flow safety.
- Black-box prediction: rejected because there is no historical series and interpretability is weak.

### Internal-Use Only (do NOT put in paper)

- Raw script/log details and implementation file paths except as reproducibility notes.
- M3 draft selected-measure percentages as final improvement claims.
- Exact saturation values without "proxy" qualification.

## 8. References to Supporting Documents

- Candidate methods: `methods/Q1/q1_method_candidates.md`
- Iteration log: `methods/Q1/q1_method_iteration_log.md`
- Experiment reports: `results/Q1/experiments/round1/`
- Robustness report: `robustness/Q1/q1_robustness_report.md`
- Figure/table plan: `methods/Q1/q1_figure_table_plan.md`
- Final result analysis: `results/Q1/reports/q1_final_result_analysis.md` (when available)
