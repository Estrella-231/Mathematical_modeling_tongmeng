# Q3 Final Method Explanation

## 1. Method Selection Summary

- **Final selected method**: M1 Set-Covering Stop Selection + Shortest-Loop Route Heuristic for spatial route design, with M2 Scenario-Based Timetable and Fleet Sizing as a guarded service-planning framework.
- **Selection date / round**: 2026-05-25, Round 1 after PoC validation, corrected fleet semantics, experiment report, robustness check, and figure-table planning.
- **Modeler**: modeling workflow team.

### Candidate Methods Considered

| Method | Status | Reason |
|--------|--------|--------|
| M1: Set-Covering Stop Selection + Shortest-Loop Route Heuristic | Selected - Final spatial core | Produces selected stops, route sequence, coverage metrics, and route map; Round 1 selected 5 draft stops with 0.5402 proxy coverage. |
| M2: Scenario-Based Timetable and Fleet Sizing | Selected - Service framework, final fleet blocked | Necessary for vehicle/headway logic, but correctly refuses final fleet output without calibrated shuttle boarding demand. |
| M3: Simplified Hub-and-Spoke / Loop-Plus-Branch Optimization | Retained as backup | Useful route-structure screening, but less directly aligned with current stop-loop output and more complex to justify. |
| Route-only shortest loop | Eliminated before experiments | Cannot answer station selection, fleet size, or timetable. |
| Full Benders decomposition | Eliminated before experiments | Excessive for current campus-scale and data availability. |
| Heavy stochastic demand prediction | Eliminated before experiments | No historical passenger request series exists. |
| Ant colony as main method | Eliminated before experiments | Adds randomness and tuning burden without improving evidential reliability. |

### Selection Justification

- **Why this method was chosen**: Q3 requires stops, route, vehicle deployment, and timetable. M1 supplies the spatial backbone: candidate stops, coverage, and loop order. M2 supplies the correct timetable/fleet equations but blocks final fleet size until demand is calibrated. Keeping M2 as a guard is important because it prevents invalid conversion of total campus OD pressure into shuttle boardings.
- **Trade-offs accepted**: Candidate stops are pending field confirmation. Shuttle boarding demand is not calibrated, so final fleet size, final headway, and operating cost cannot be claimed yet.
- **Key differentiator**: The chosen route separates what is currently supported (draft stop/route design) from what is not yet supported (final fleet and headway), which is safer than reporting a false precise bus count.

## 2. Model Assumptions

### Necessary Assumptions (model breaks without them)

| # | Assumption | Justification | Impact if Violated |
|---|------------|---------------|--------------------|
| 1 | Candidate stop set \(\mathcal{S}\) is finite and each stop has location, coverage, and feasibility attributes. | M1 is a set-covering model. | Stop selection cannot be computed. |
| 2 | Building or demand-node coverage can represent service accessibility. | Current stop data include covered-building sets and demand proxies. | Coverage ratio loses meaning. |
| 3 | Selected stops can be connected through the campus graph. | Q3 route must be physically traversable. | Route sequence and cycle time are infeasible. |
| 4 | Cycle time can be estimated from route length, speed, dwell time, and stop count. | Needed for timetable and fleet equations. | M2 cannot produce service planning outputs. |
| 5 | Final fleet size requires calibrated shuttle boarding demand or an explicit capture-rate scenario. | Raw campus OD pressure is not shuttle ridership. | Fleet result becomes invalid, e.g., a false 204-bus type conclusion. |

### Simplifying Assumptions (model works approximately without them)

| # | Assumption | Justification | Impact if Relaxed |
|---|------------|---------------|-------------------|
| 1 | Greedy set-covering is adequate for a campus-scale first route. | Transparent and easy to explain. | Exact integer programming could improve coverage-cost optimality. |
| 2 | Loop route order can be built by shortest-path / nearest-neighbor heuristic. | Campus route scale is moderate and data are approximate. | A TSP/VRP solver could reduce route length. |
| 3 | Average waiting time is approximately \(h/2\) when headway is known. | Standard deterministic headway approximation. | Stochastic arrivals would need simulation. |
| 4 | Hypothetical capture rates are appendix-only sensitivity scenarios. | They illustrate data dependence without pretending calibration. | With real survey data, they could become final demand scenarios. |

## 3. Symbols and Notation

### Sets and Indices

| Symbol | Meaning | Domain / Range |
|--------|---------|----------------|
| \(\mathcal{V}\) | campus graph nodes | shared network nodes |
| \(\mathcal{E}\) | campus graph edges | shared network links |
| \(\mathcal{B}\) | building / demand points | records in `building_demand.csv` |
| \(\mathcal{S}\) | candidate shuttle stops | records in `candidate_stops.csv` |
| \(\mathcal{R}\) | candidate shuttle routes | loop or generated route candidates |
| \(s\) | stop index | \(s\in\mathcal{S}\) |
| \(r\) | route index | \(r\in\mathcal{R}\) |
| \(t\) | time-period index | \(t\in\mathcal{T}\) |

### Parameters (given or estimated)

| Symbol | Meaning | Value / Source | Unit |
|--------|---------|----------------|------|
| \(\Gamma_s\) | building set covered by stop \(s\) | `candidate_stops.csv` | subset of \(\mathcal{B}\) |
| \(R_s\) | service radius of stop \(s\) | `candidate_stops.csv` | m |
| \(g_s\) | stop feasibility status | `candidate_stops.csv`, currently pending_confirm | category |
| \(\iota_s\) | stop interference level | `candidate_stops.csv`, currently unknown | category |
| \(N_b\) | building demand proxy | `building_demand.csv` | proxy persons |
| \(Q_{\mathrm{bus}}\) | shuttle capacity | `shuttle_params.csv` | passengers/vehicle |
| \(v_{\mathrm{bus}}\) | shuttle speed | `shuttle_params.csv` | km/h |
| \(\tau_{\mathrm{dwell}}\) | dwell time per stop | `shuttle_params.csv` | min/stop |
| \(H_t^{\max}\) | maximum acceptable headway | `shuttle_params.csv` | min |
| \(\hat{D}_{st}^{\mathrm{bus}}\) | calibrated shuttle boarding demand at stop \(s\), period \(t\) | missing until calibrated | passengers/hour |

### Decision Variables (controlled by the model)

| Symbol | Meaning | Domain | Unit |
|--------|---------|--------|------|
| \(x_s^{\mathrm{stop}}\) | whether stop \(s\) is selected | \(\{0,1\}\) | none |
| \(x_r^{\mathrm{route}}\) | whether route \(r\) is operated | \(\{0,1\}\) | none |
| \(n_{rt}\) | vehicles assigned to route \(r\) in period \(t\) | nonnegative integer | vehicles |
| \(h_{rt}\) | planned departure headway | \(h_{rt}>0\) | min |

### State Variables (computed from decisions and parameters)

| Symbol | Meaning | Computation | Unit |
|--------|---------|-------------|------|
| \(\phi_s\) | demand coverage contribution of stop \(s\) | sum of uncovered demand in \(\Gamma_s\) | proxy persons |
| \(\psi_{\mathrm{cov}}\) | total coverage ratio | covered demand / total demand | ratio |
| \(L_r\) | route length | shortest-path route sequence | km |
| \(\hat{T}_r\) | route cycle time | travel time + dwell time + layover | min |
| \(\hat{H}_{rt}\) | planned headway | \(\hat{T}_r/n_{rt}\) | min |
| \(\kappa_{rt}\) | load factor | passenger demand / supplied seats | ratio |
| \(\bar{W}_{rt}\) | average waiting proxy | \(h_{rt}/2\) | min |

### Outputs (delivered to the paper / downstream)

| Symbol | Meaning | Format |
|--------|---------|--------|
| \(\mathbf{x}^{\mathrm{stop}*}\) | selected stop vector | binary vector and stop table |
| \(\Pi_3\) | shuttle route plan | selected stops, loop sequence, route map |
| \(\mathbf{H}^*\) | timetable/headway matrix | blocked until demand calibration |
| \(F_3\) | fleet-size result | blocked unless \(\hat{D}_{st}^{\mathrm{bus}}\) is calibrated |

## 4. Mathematical Model

### 4.1 Objective Function / Evaluation Criterion

M1 selects stops by maximizing covered demand under a stop-count or cost budget:

\[
\max \sum_{b\in\mathcal{B}} N_b z_b - \lambda_s\sum_{s\in\mathcal{S}}x_s^{\mathrm{stop}},
\]

where:

\[
z_b \le \sum_{s:b\in\Gamma_s}x_s^{\mathrm{stop}},\quad z_b\in\{0,1\}.
\]

The loop route is constructed through selected stops using shortest-path distances:

\[
\min_{\pi}\sum_{i=1}^{k} d_{\pi_i,\pi_{i+1}},
\]

where \(\pi\) is an ordering of selected stops and \(\pi_{k+1}=\pi_1\).

M2 computes cycle time:

\[
\hat{T}_r = 60\frac{L_r}{v_{\mathrm{bus}}} + \tau_{\mathrm{dwell}}|\mathcal{S}_r|+\tau_{\mathrm{layover}}.
\]

Fleet sizing is valid only if calibrated shuttle demand exists:

\[
n_{rt} \ge \max\left(
\left\lceil \frac{\hat{D}_{rt}^{\mathrm{bus}}}{Q_{\mathrm{bus}}\cdot f_{rt}} \right\rceil,
\left\lceil \frac{\hat{T}_r}{H_t^{\max}} \right\rceil
\right),
\]

where \(f_{rt}=60/h_{rt}\) is departures per hour. If \(\hat{D}_{rt}^{\mathrm{bus}}\) is missing, \(n_{rt}\) is not reportable.

### 4.2 Constraints

1. Stop feasibility:

\[
x_s^{\mathrm{stop}}=0,\quad \text{if }g_s=\mathrm{infeasible}.
\]

Current data have \(g_s=\mathrm{pending\_confirm}\), so selected stops are draft.

2. Stop count budget:

\[
\sum_{s\in\mathcal{S}}x_s^{\mathrm{stop}}\le K.
\]

3. Coverage activation:

\[
z_b \le \sum_{s:b\in\Gamma_s}x_s^{\mathrm{stop}},\quad \forall b\in\mathcal{B}.
\]

4. Route connectivity:

\[
d_{ij}<\infty,\quad \forall i,j \text{ consecutive in route order}.
\]

5. Headway rule when demand is calibrated:

\[
0<h_{rt}\le H_t^{\max}.
\]

6. No false fleet rule:

\[
\hat{D}_{rt}^{\mathrm{bus}}=\mathrm{missing}\Rightarrow F_3=\mathrm{INVALID\_UNCALIBRATED\_DEMAND}.
\]

### 4.3 Solution Procedure

**Step 1**: Read candidate stops, coverage sets, demand proxies, stop status, and network graph.

**Step 2**: Select up to \(K\) stops using greedy set coverage or an equivalent binary coverage model.

**Step 3**: Compute coverage ratio \(\psi_{\mathrm{cov}}\) and marginal stop contributions.

**Step 4**: Build the loop route through selected stops using shortest paths and a transparent route-order heuristic.

**Step 5**: Compute route length \(L_r\) and cycle time \(\hat{T}_r\).

**Step 6**: Check whether calibrated shuttle boarding demand \(\hat{D}_{rt}^{\mathrm{bus}}\) exists.

**Step 7**: If demand exists, compute headway, supplied seats, load factor, and minimum vehicles. If demand is missing, output `INVALID_UNCALIBRATED_DEMAND`.

**Step 8**: Use stop-count sensitivity to justify the coverage-cost tradeoff.

### 4.4 Key Formulas Summary

- Coverage objective: \(\max \sum_b N_b z_b-\lambda_s\sum_s x_s^{\mathrm{stop}}\).
- Coverage activation: \(z_b\le\sum_{s:b\in\Gamma_s}x_s^{\mathrm{stop}}\).
- Route length: \(L_r=\sum d_{\pi_i,\pi_{i+1}}\).
- Cycle time: \(\hat{T}_r=60L_r/v_{\mathrm{bus}}+\tau_{\mathrm{dwell}}|\mathcal{S}_r|+\tau_{\mathrm{layover}}\).
- No false fleet rule: missing calibrated boarding demand implies `INVALID_UNCALIBRATED_DEMAND`.

## 5. Evaluation Metrics

| Metric | Formula | Expected Range | Interpretation |
|--------|---------|----------------|----------------|
| Stop coverage ratio | \(\psi_{\mathrm{cov}}=\sum_bN_bz_b/\sum_bN_b\) | 0 to 1 | Higher means more demand proxy is covered. |
| Number of selected stops | \(\sum_s x_s^{\mathrm{stop}}\) | integer | More stops increase coverage but may raise route cost and interference. |
| Route cost / length | \(L_r\) or route cost proxy | positive | Lower is better for travel time and operating effort. |
| Cycle time | \(\hat{T}_r\) | positive minutes | Converts route design into service-planning basis. |
| Fleet estimate status | valid / `INVALID_UNCALIBRATED_DEMAND` | categorical | Must be invalid until boarding demand is calibrated. |
| Hypothetical capture sensitivity | \(n\) under assumed capture rates | integer, appendix only | Shows demand dependence; not final fleet result. |

## 6. Relationship to Other Subquestions

- **Inputs from other subquestions**: Q1 provides the graph, bottleneck links, and route feasibility constraints; Q2 provides no-parking/fire-lane and parking-control context.
- **Outputs to other subquestions**: Q3 supplies shuttle stop/route plan \(\Pi_3\) to Q4, plus a warning that fleet/headway are not final without demand calibration.
- **Shared symbols**: \(\mathcal{V}, \mathcal{E}, \mathcal{B}, \mathcal{S}, \hat{D}_{odt}, \Pi_3\).
- **Consistency notes**: Shuttle stops must not occupy Q2 no-parking/fire-lane zones and must not worsen Q1 bottleneck links.

## 7. Paper Writing Guidance

### Suggested Section Flow

1. Define the stop coverage problem and candidate stop set.
2. Present set-covering logic and selected-stop interpretation.
3. Explain route construction over the campus graph.
4. Present cycle-time formula as the timetable framework.
5. State clearly that fleet size is blocked without calibrated shuttle demand.
6. Use stop-count sensitivity to justify the route/coverage tradeoff.

### Formulas to Show in Paper

- Coverage objective and activation constraint: central to stop selection.
- Route length / cycle-time formula: connects spatial design to service planning.
- No false fleet rule: important to explain why no final vehicle count is reported.

### Assumptions to Highlight

- All selected stops are pending field/feasibility confirmation.
- Raw OD pressure is not shuttle boarding demand.
- Any capture-rate bus count is hypothetical and belongs in appendix only.

### Eliminated Methods to Mention

- Route-only loop: rejected because it cannot answer stops, fleet, or timetable.
- Full Benders decomposition: rejected because current data do not justify high complexity.
- Stochastic demand prediction: rejected because no passenger request history exists.
- Ant colony main method: rejected because randomness and tuning are unnecessary for the current evidence level.

### Internal-Use Only (do NOT put in paper)

- Any final fleet number computed from raw campus OD pressure.
- Hypothetical 2%, 5%, or 10% capture-rate vehicle counts as final results.
- Stop feasibility claims before manual confirmation.

## 8. References to Supporting Documents

- Candidate methods: `methods/Q3/q3_method_candidates.md`
- Iteration log: `methods/Q3/q3_method_iteration_log.md`
- Experiment reports: `results/Q3/experiments/round1/`
- Robustness report: `robustness/Q3/q3_robustness_report.md`
- Figure/table plan: `methods/Q3/q3_figure_table_plan.md`
- Final result analysis: `results/Q3/reports/q3_final_result_analysis.md` (when available)
