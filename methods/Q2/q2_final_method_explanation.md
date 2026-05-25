# Q2 Final Method Explanation

## 1. Method Selection Summary

- **Final selected method**: M1 Hard-Constraint Spatial Capacity Accounting as the core capacity model, with M3 Hotspot Pressure Evaluation as the management-priority support model.
- **Selection date / round**: 2026-05-25, Round 1 after PoC validation, experiment report, robustness check, and figure-table planning.
- **Modeler**: modeling workflow team.

### Candidate Methods Considered

| Method | Status | Reason |
|--------|--------|--------|
| M1: Hard-Constraint Spatial Capacity Accounting | Selected - Final core | Directly answers the maximum managed-capacity question and separates confirmed, pending, and no-parking zones. |
| M2: Capacity Allocation + Service-Radius Optimization | Retained as backup | Useful for local shortage interpretation, but current allocation uses proxy demand rather than a full distance matrix or observed parking demand. |
| M3: Hotspot Pressure Evaluation and Zone Grading | Selected - Supporting analysis | Identifies priority zones such as PZ004 and supports governance communication, but pressure values remain proxy-based. |
| Raw total area divided by vehicle footprint | Eliminated before experiments | Violates fire-lane and traffic-smoothness constraints and may overstate capacity. |
| Reinforcement-learning bike dispatch | Eliminated before experiments | Overkill for capacity estimation and lacks dynamic relocation data. |
| Pure satisfaction survey model | Eliminated before experiments | Cannot answer physical carrying capacity or safety feasibility. |

### Selection Justification

- **Why this method was chosen**: Q2's central requirement is a safe and auditable carrying-capacity estimate. M1 is the only candidate that starts from effective legal parking area and hard exclusions. M3 is retained because a single campus total is not enough for management; hotspot ranking explains where parking control should be prioritized.
- **Trade-offs accepted**: Parking-zone boundaries, area estimates, and fire-lane labels are partly pending. Therefore, the final narrative must distinguish conservative confirmed capacity from draft/scenario capacity.
- **Key differentiator**: M1 keeps fire-safety constraints as hard constraints rather than after-the-fact adjustments.

## 2. Model Assumptions

### Necessary Assumptions (model breaks without them)

| # | Assumption | Justification | Impact if Violated |
|---|------------|---------------|--------------------|
| 1 | Candidate parking zones \(\mathcal{Z}\) can be enumerated and assigned effective usable areas. | Capacity requires a zone-level spatial base. | No auditable capacity can be computed. |
| 2 | Fire lanes, entrances, emergency space, and no-parking zones are hard exclusions. | Safety and standard compliance dominate carrying capacity. | The model may propose unsafe or illegal parking capacity. |
| 3 | A per-bike footprint with maneuvering allowance can convert area into capacity. | Needed to turn area into slot count. | Capacity cannot be quantified. |
| 4 | Confirmed and pending zones must be reported separately. | Data audit flags multiple zones as pending or low confidence. | Final capacity may be overstated. |
| 5 | Local parking pressure can be proxied by demand divided by legal capacity. | Needed to identify priority hotspots under limited demand data. | Hotspot ranking becomes unsupported. |

### Simplifying Assumptions (model works approximately without them)

| # | Assumption | Justification | Impact if Relaxed |
|---|------------|---------------|-------------------|
| 1 | One baseline slot footprint represents non-motorized/e-bike parking. | Keeps the formula transparent. | Different vehicle types would produce a capacity interval by type. |
| 2 | Building demand proxy is sufficient for hotspot screening. | Observed parking counts are unavailable. | Hotspot locations may shift after survey calibration. |
| 3 | Zone suitability can be summarized by status, area, and pressure. | Aligns with available data. | A richer model could add slope, lighting, access, and enforcement factors. |
| 4 | Pending zones can be included only in a draft scenario. | Helps evaluate expansion potential without overstating certainty. | Final paper must not merge pending and confirmed capacity. |

## 3. Symbols and Notation

### Sets and Indices

| Symbol | Meaning | Domain / Range |
|--------|---------|----------------|
| \(\mathcal{Z}\) | candidate parking zones | records in `parking_zones.csv` |
| \(\mathcal{B}\) | buildings / demand points | records in `building_demand.csv` |
| \(z\) | parking-zone index | \(z\in\mathcal{Z}\) |
| \(b\) | building index | \(b\in\mathcal{B}\) |

### Parameters (given or estimated)

| Symbol | Meaning | Value / Source | Unit |
|--------|---------|----------------|------|
| \(A_z\) | gross area of zone \(z\) | `parking_zones.csv` | m^2 |
| \(A_z^{\mathrm{ex}}\) | excluded area of zone \(z\) | fire lanes, entrances, no-parking buffers | m^2 |
| \(A_z^{\mathrm{eff}}\) | effective usable area | \(A_z-A_z^{\mathrm{ex}}\) | m^2 |
| \(f_z\) | fire-lane / status label | confirmed, pending_confirm, no_parking | category |
| \(a_{\mathrm{bike}}\) | nominal parking footprint | problem statement example / standard assumption | m^2/bike |
| \(\beta_{\mathrm{park}}\) | maneuvering and spacing multiplier | sensitivity-tested assumption | ratio |
| \(N_b\) | building demand proxy | `building_demand.csv` | proxy persons |
| \(R_{\mathrm{park}}^{\max}\) | parking service radius | GB/T 51439 summary | m |

### Decision Variables (controlled by the model)

| Symbol | Meaning | Domain | Unit |
|--------|---------|--------|------|
| \(y_z\) | whether zone \(z\) is opened for managed parking | \(\{0,1\}\) | none |
| \(q_z\) | managed parking slots allocated in zone \(z\) | integer, \(0\le q_z\le\hat{C}_z\) | bikes |

### State Variables (computed from decisions and parameters)

| Symbol | Meaning | Computation | Unit |
|--------|---------|-------------|------|
| \(\hat{C}_z\) | legal/managed capacity of zone \(z\) | \(A_z^{\mathrm{eff}}/(a_{\mathrm{bike}}\beta_{\mathrm{park}})\) | bikes |
| \(C_{\mathrm{conf}}\) | confirmed campus capacity | sum over confirmed zones | bikes |
| \(C_{\mathrm{draft}}\) | draft capacity including pending zones | sum over confirmed and pending zones | bikes |
| \(\hat{U}_z\) | demand proxy assigned to zone \(z\) | nearby-building or service-radius demand | persons/hour proxy |
| \(B_z\) | parking pressure ratio | \(\hat{U}_z/\max(q_z,1)\) | ratio |
| \(S_z\) | hotspot / priority grade | threshold function of \(B_z\) and status | category |

### Outputs (delivered to the paper / downstream)

| Symbol | Meaning | Format |
|--------|---------|--------|
| \(\mathbf{q}^*\) | zone-level managed capacity/allocation | vector over \(\mathcal{Z}\) |
| \(C_{\mathrm{campus}}^*\) | campus carrying capacity | confirmed band plus draft scenario band |
| \(H_2\) | parking hotspot list | ranked zone table |

## 4. Mathematical Model

### 4.1 Objective Function / Evaluation Criterion

M1 is a constrained accounting model. For each zone:

\[
A_z^{\mathrm{eff}}=\max(A_z-A_z^{\mathrm{ex}},0).
\]

The managed capacity is:

\[
\hat{C}_z =
\begin{cases}
\left\lfloor\dfrac{A_z^{\mathrm{eff}}}{a_{\mathrm{bike}}\beta_{\mathrm{park}}}\right\rfloor, & f_z\in\{\mathrm{confirmed},\mathrm{pending\_confirm}\},\\
0, & f_z=\mathrm{no\_parking}.
\end{cases}
\]

The conservative confirmed capacity is:

\[
C_{\mathrm{conf}}=\sum_{z:f_z=\mathrm{confirmed}}\hat{C}_z.
\]

The draft scenario capacity is:

\[
C_{\mathrm{draft}}=\sum_{z:f_z\in\{\mathrm{confirmed},\mathrm{pending\_confirm}\}}\hat{C}_z.
\]

M3 pressure screening uses:

\[
B_z=\frac{\hat{U}_z}{\max(\hat{C}_z,1)}.
\]

### 4.2 Constraints

1. No-parking and fire-lane exclusion:

\[
q_z=0,\quad \forall z:f_z=\mathrm{no\_parking}.
\]

2. Capacity upper bound:

\[
0\le q_z\le \hat{C}_z,\quad q_z\in\mathbb{Z}.
\]

3. Confirmed-reporting rule:

\[
C_{\mathrm{paper}} \in [C_{\mathrm{conf}}^{\mathrm{low}}, C_{\mathrm{conf}}^{\mathrm{high}}],
\]

unless pending zones are explicitly labeled as scenario capacity.

4. Service interpretation rule:

\[
\hat{U}_z=\sum_{b\in \mathcal{B}: d(b,z)\le R_{\mathrm{park}}^{\max}}w_{bz}N_b\lambda_b,
\]

or a documented proxy if distance matrix is incomplete.

### 4.3 Solution Procedure

**Step 1**: Read candidate parking zones, gross areas, excluded areas, and status labels.

**Step 2**: Compute effective area \(A_z^{\mathrm{eff}}\) for every zone.

**Step 3**: Apply the hard no-parking rule and compute \(\hat{C}_z\).

**Step 4**: Sum confirmed capacity \(C_{\mathrm{conf}}\) and draft scenario capacity \(C_{\mathrm{draft}}\) separately.

**Step 5**: Run footprint sensitivity by varying \(a_{\mathrm{bike}}\beta_{\mathrm{park}}\), producing a capacity band.

**Step 6**: Assign proxy local demand to zones and compute \(B_z\).

**Step 7**: Grade zones into overloaded, tight, balanced, or spare categories.

**Step 8**: Report capacity as a conservative band and hotspot ranking as a proxy planning signal.

### 4.4 Key Formulas Summary

- Effective area: \(A_z^{\mathrm{eff}}=\max(A_z-A_z^{\mathrm{ex}},0)\).
- Zone capacity: \(\hat{C}_z=\lfloor A_z^{\mathrm{eff}}/(a_{\mathrm{bike}}\beta_{\mathrm{park}})\rfloor\) for feasible zones.
- Confirmed capacity: \(C_{\mathrm{conf}}=\sum_{f_z=\mathrm{confirmed}}\hat{C}_z\).
- Draft capacity: \(C_{\mathrm{draft}}=\sum_{f_z\in\{\mathrm{confirmed},\mathrm{pending\_confirm}\}}\hat{C}_z\).
- Pressure ratio: \(B_z=\hat{U}_z/\max(\hat{C}_z,1)\).

## 5. Evaluation Metrics

| Metric | Formula | Expected Range | Interpretation |
|--------|---------|----------------|----------------|
| Confirmed capacity | \(C_{\mathrm{conf}}\) | nonnegative integer | Conservative capacity supported by confirmed zones. |
| Draft capacity | \(C_{\mathrm{draft}}\) | \(\ge C_{\mathrm{conf}}\) | Scenario capacity if pending zones are later confirmed. |
| Capacity sensitivity band | capacity under footprint range | interval | Shows uncertainty from vehicle footprint and spacing. |
| Zone pressure ratio | \(B_z=\hat{U}_z/\max(\hat{C}_z,1)\) | \(\ge 0\) | Larger values indicate stronger local parking stress. |
| Hotspot stability | top zone/count under threshold perturbation | categorical / integer | Stable hotspots are better candidates for priority governance. |

## 6. Relationship to Other Subquestions

- **Inputs from other subquestions**: Q1 road width, passability, and emergency/circulation space constraints inform parking exclusions.
- **Outputs to other subquestions**: Q2 provides capacity-control context and parking-pressure hotspots that may motivate Q3 shuttle demand scenarios.
- **Shared symbols**: \(\mathcal{Z}, \mathcal{B}, W_e, C_{\mathrm{campus}}^*, \hat{D}_{odt}\).
- **Consistency notes**: Parking cannot occupy road or fire-lane space needed by Q1. Q3 stop placement must avoid Q2 no-parking/fire-lane areas.

## 7. Paper Writing Guidance

### Suggested Section Flow

1. Explain why raw-area capacity is unsafe and why hard constraints are necessary.
2. Define effective area and capacity formula.
3. Report confirmed capacity and draft scenario capacity separately.
4. Present footprint sensitivity as the main robustness evidence.
5. Use hotspot grading only as management prioritization, not as observed parking demand.

### Formulas to Show in Paper

- \(A_z^{\mathrm{eff}}\): links safety exclusions to usable area.
- \(\hat{C}_z\): central capacity formula.
- \(C_{\mathrm{conf}}\) and \(C_{\mathrm{draft}}\): prevents overclaiming pending zones.
- \(B_z\): explains hotspot pressure ranking.

### Assumptions to Highlight

- Pending zones are not part of the conservative confirmed capacity.
- Per-bike area and spacing are sensitivity parameters.
- Hotspot demand is proxy-based, not observed parking count.

### Eliminated Methods to Mention

- Raw area division: rejected because it ignores fire lanes and emergency clearance.
- RL dispatch: rejected because no relocation time series exist and Q2 asks for carrying capacity.
- Pure satisfaction survey: rejected because it cannot compute physical maximum capacity.

### Internal-Use Only (do NOT put in paper)

- Treating draft capacity as final.
- Exact hotspot overload count without threshold and demand-proxy qualification.
- M2 allocation outputs as precise service-radius optimization before a real distance matrix is available.

## 8. References to Supporting Documents

- Candidate methods: `methods/Q2/q2_method_candidates.md`
- Iteration log: `methods/Q2/q2_method_iteration_log.md`
- Experiment reports: `results/Q2/experiments/round1/`
- Robustness report: `robustness/Q2/q2_robustness_report.md`
- Figure/table plan: `methods/Q2/q2_figure_table_plan.md`
- Final result analysis: `results/Q2/reports/q2_final_result_analysis.md` (when available)
