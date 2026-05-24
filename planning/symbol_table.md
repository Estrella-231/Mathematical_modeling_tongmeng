# Global Symbol Table

> Last updated: 2026-05-24 22:32:05 +08:00  
> Status: PRELIMINARY - finalization blocked until `methods/Qx/qx_method_candidates.md` files exist.  
> Based on: problem parse, problem classification, and `workspace/papers/related_paper_analysis.md`.

## Current Blocker

The final symbol table cannot be locked yet because all method candidate pools are missing:

| Required artifact | Status |
|-------------------|--------|
| `methods/Q1/q1_method_candidates.md` | Missing |
| `methods/Q2/q2_method_candidates.md` | Missing |
| `methods/Q3/q3_method_candidates.md` | Missing |
| `methods/Q4/q4_method_candidates.md` | Missing |

This file therefore defines the shared notation that is already safe from the problem statement and literature analysis. Method-specific symbols must be added after `method-selector`.

## Sets and Indices

| Symbol | Meaning | Domain / Range | Used In |
|--------|---------|----------------|---------|
| $\mathcal{V}$ | Campus road-network nodes | Gates, intersections, buildings, dining halls, dormitory entrances, candidate stops | Q1, Q3 |
| $\mathcal{E}$ | Campus road-network links | Directed or undirected road/path segments between nodes | Q1, Q2, Q3 |
| $\mathcal{B}$ | Campus buildings / demand points | Teaching buildings, dormitories, dining halls, gates | Q1, Q2, Q3 |
| $\mathcal{O}$ | Origin nodes | Main trip origins such as teaching buildings and dormitories | Q1, Q3 |
| $\mathcal{D}$ | Destination nodes | Dining halls, dormitories, teaching buildings, gates | Q1, Q3 |
| $\mathcal{P}$ | OD pairs | $(o,d)$ where $o \in \mathcal{O}$ and $d \in \mathcal{D}$ | Q1, Q3 |
| $\mathcal{T}$ | Time periods | Peak and off-peak periods; includes morning, noon, evening peaks | Q1, Q2, Q3 |
| $\mathcal{M}$ | Travel modes | Pedestrian, electric bike, shared bike, motor vehicle, delivery vehicle, shuttle | Q1, Q3 |
| $\mathcal{Z}$ | Candidate parking zones | Building-adjacent feasible parking areas | Q2 |
| $\mathcal{F}$ | Fire-safety exclusion areas | Fire lanes, turning areas, rescue-operation spaces | Q2 |
| $\mathcal{S}$ | Candidate shuttle stops | Candidate stop locations selected from nodes or demand clusters | Q3 |
| $\mathcal{R}$ | Candidate shuttle routes | Loop, round-trip, hub-and-spoke, or branch routes | Q3 |
| $u,v$ | Node indices | $u,v \in \mathcal{V}$ | Q1, Q3 |
| $e$ | Link index | $e \in \mathcal{E}$ | Q1, Q2, Q3 |
| $b$ | Building / demand point index | $b \in \mathcal{B}$ | Q1, Q2, Q3 |
| $(o,d)$ | OD pair index | $(o,d) \in \mathcal{P}$ | Q1, Q3 |
| $t$ | Time-period index | $t \in \mathcal{T}$ | Q1, Q2, Q3 |
| $m$ | Travel-mode index | $m \in \mathcal{M}$ | Q1, Q3 |
| $z$ | Parking-zone index | $z \in \mathcal{Z}$ | Q2 |
| $s$ | Shuttle-stop index | $s \in \mathcal{S}$ | Q3 |
| $r$ | Shuttle-route index | $r \in \mathcal{R}$ | Q3 |

## Parameters (Given or Extracted)

| Symbol | Meaning | Value / Source | Unit | Used In |
|--------|---------|----------------|------|---------|
| $L_e$ | Length of road link $e$ | Campus map extraction | m | Q1, Q3 |
| $W_e$ | Usable width of road link $e$ | Campus map extraction / measurement | m | Q1, Q2 |
| $A_z$ | Gross area of candidate parking zone $z$ | Map / manual extraction | m^2 | Q2 |
| $A_z^{\mathrm{eff}}$ | Effective legal parking area of zone $z$ after exclusions | Computed from $A_z$ and constraints | m^2 | Q2 |
| $N_b$ | Population or demand weight of building $b$ | Population screenshot, building function, or assumption | persons | Q1, Q2, Q3 |
| $\rho_t$ | Peak-load coefficient for period $t$ | Problem statement: 30%, 50%, 80%-100% scenarios | ratio | Q1, Q3 |
| $\tau_t$ | Duration of period $t$ | Problem statement peak windows | min | Q1, Q3 |
| $a_{\mathrm{bike}}$ | Standard electric-bike footprint | Problem statement example: $1.8 \times 0.6$ | m^2 / bike | Q2 |
| $\delta_{\mathrm{park}}$ | Parking interval / buffer coefficient | Standard or model assumption | m or ratio | Q2 |
| $W_{\mathrm{fire}}$ | Minimum fire-lane clear width | Standard summary: 4.0 | m | Q2 |
| $H_{\mathrm{fire}}$ | Minimum fire-lane clear height | Standard summary: 4.0 | m | Q2 |
| $R_{\mathrm{turn}}$ | Fire-vehicle turn radius | Standard summary: 9-20 | m | Q2 |
| $R_{\mathrm{park}}$ | Bicycle parking service radius | Standard summary: no more than 100 | m | Q2 |
| $W_{\mathrm{walk}}^{\min}$ | Minimum walkway width | GB/T 51439 summary by road class | m | Q1, Q2 |
| $W_{\mathrm{bike}}^{\min}$ | Minimum non-motorized-lane width | 1.5 m one-way, 2.5 m two-way from summary | m | Q1, Q2 |
| $d_{\mathrm{cross}}^{\max}$ | Maximum crossing spacing | Standard summary: 300 | m | Q1 |
| $Q_{\mathrm{bus}}$ | Shuttle vehicle capacity | Problem statement example: 10-15 | passengers / vehicle | Q3 |
| $v_m$ | Average speed of mode $m$ | Standard, literature, or assumption | m/min or km/h | Q1, Q3 |
| $v_{\mathrm{lim}}$ | Campus speed limit | Problem statement example: 20 | km/h | Q1, Q3 |
| $c_{\mathrm{veh}}$ | Shuttle operating cost per vehicle/time/distance | External source or assumption | yuan / unit | Q3 |
| $d_{\mathrm{walk}}^{\max}$ | Maximum acceptable walking distance to shuttle stop | To be set by method selection | m | Q3 |
| $h^{\max}$ | Maximum acceptable shuttle headway | To be set by method selection | min | Q3 |

## Parameters (Estimated by Model)

| Symbol | Meaning | Estimation Method | Used In |
|--------|---------|-------------------|---------|
| $\hat{D}_{odt}^{m}$ | Estimated demand from origin $o$ to destination $d$ by mode $m$ in period $t$ | Population, building function, schedule, and scenario assumptions | Q1, Q3 |
| $\hat{F}_{et}^{m}$ | Estimated flow of mode $m$ on link $e$ in period $t$ | Traffic assignment or route aggregation | Q1 |
| $\hat{K}_{et}$ | Estimated congestion / saturation level on link $e$ in period $t$ | Flow-to-capacity or simulation output | Q1 |
| $\hat{G}_{et}$ | Mixed-flow conflict score on link $e$ in period $t$ | Conflict model or weighted proxy from width, speed, and mixed flow | Q1 |
| $\hat{U}_z$ | Estimated parking demand assigned to zone $z$ | Building demand and walking-distance attraction | Q2 |
| $\hat{C}_z$ | Estimated legal parking capacity of zone $z$ | Effective area divided by per-bike space with constraints | Q2 |
| $\hat{C}_{\mathrm{campus}}$ | Estimated campus non-motorized / electric-bike capacity | Sum of feasible zone capacities | Q2, Q4 |
| $\hat{D}_{st}^{\mathrm{bus}}$ | Estimated shuttle passenger demand at stop $s$ in period $t$ | Demand aggregation from nearby buildings / OD scenarios | Q3 |
| $\hat{T}_r$ | Estimated cycle time of route $r$ | Route length, speed, dwell time, and stop count | Q3 |
| $\hat{H}_{rt}$ | Estimated headway of route $r$ in period $t$ | Cycle time divided by vehicle allocation | Q3 |

## Decision Variables

| Symbol | Meaning | Domain | Unit | Used In |
|--------|---------|--------|------|---------|
| $x_e^{\mathrm{oneway}}$ | Whether link $e$ is set as one-way | $\{0,1\}$ | none | Q1 |
| $x_{et}^{\mathrm{limit}}$ | Whether link $e$ is restricted in period $t$ | $\{0,1\}$ | none | Q1 |
| $x_e^{\mathrm{sep}}$ | Whether pedestrian-vehicle separation is applied on link $e$ | $\{0,1\}$ | none | Q1 |
| $p_{odr}$ | Whether OD pair $(o,d)$ uses diversion route $r$ | $\{0,1\}$ or $[0,1]$ | none | Q1 |
| $y_z$ | Whether parking zone $z$ is opened | $\{0,1\}$ | none | Q2 |
| $q_z$ | Number of parking slots assigned to zone $z$ | integer, $0 \le q_z \le \hat{C}_z$ | bikes | Q2 |
| $x_s^{\mathrm{stop}}$ | Whether candidate stop $s$ is selected | $\{0,1\}$ | none | Q3 |
| $x_r^{\mathrm{route}}$ | Whether candidate shuttle route $r$ is operated | $\{0,1\}$ | none | Q3 |
| $n_{rt}$ | Number of shuttle vehicles assigned to route $r$ in period $t$ | nonnegative integer | vehicles | Q3 |
| $h_{rt}$ | Planned headway of route $r$ in period $t$ | $h_{rt} > 0$ | min | Q3 |

## State Variables (Computed)

| Symbol | Meaning | Computation / Source | Used In |
|--------|---------|----------------------|---------|
| $T_{odt}^{\mathrm{base}}$ | Baseline travel time for OD pair $(o,d)$ in period $t$ | Shortest path / baseline route assignment | Q1 |
| $T_{odt}^{\mathrm{plan}}$ | Travel time after traffic organization plan | Route assignment under decisions | Q1 |
| $\eta_{odt}$ | Travel-time improvement rate | $(T_{odt}^{\mathrm{base}} - T_{odt}^{\mathrm{plan}})/T_{odt}^{\mathrm{base}}$ | Q1, Q4 |
| $\sigma_{et}$ | Link saturation / load ratio | $\sum_m \hat{F}_{et}^{m} / \mathrm{Cap}_{et}$ | Q1 |
| $B_z$ | Parking pressure / overload ratio in zone $z$ | $\hat{U}_z / \max(q_z,1)$ | Q2 |
| $S_z$ | Site suitability score of parking zone $z$ | Weighted evaluation, if used | Q2 |
| $\phi_s$ | Coverage contribution of stop $s$ | Covered demand or buildings within service radius | Q3 |
| $\kappa_t$ | Shuttle load factor in period $t$ | passenger demand / supplied seats | Q3 |
| $\bar{W}_t$ | Average passenger waiting time in period $t$ | headway approximation or simulation | Q3 |
| $C_{\mathrm{op}}$ | Shuttle operating cost | fleet, route length, time, and unit cost | Q3, Q4 |

## Output Variables

| Symbol | Meaning | Format | Used In |
|--------|---------|--------|---------|
| $\Pi_1$ | Q1 final traffic organization plan | one-way, restrictions, separation, diversion routes | Q1, Q4 |
| $\boldsymbol{\eta}$ | Vector / table of Q1 efficiency improvements | by OD pair, link, and period | Q1, Q4 |
| $\mathbf{q}^*$ | Final parking capacity allocation | vector over zones $z$ | Q2, Q4 |
| $C_{\mathrm{campus}}^*$ | Final maximum campus non-motorized / electric-bike capacity | scalar with assumptions | Q2, Q4 |
| $\Pi_3$ | Q3 final shuttle system plan | selected stops, routes, fleet, timetable | Q3, Q4 |
| $\mathbf{H}^*$ | Final shuttle headway / timetable matrix | route by period | Q3, Q4 |
| $\mathcal{L}$ | One-page management recommendation | text using Q1-Q3 frozen results | Q4 |

## Cross-Subquestion Shared Symbols

| Symbol | Meaning | Q1 | Q2 | Q3 | Q4 | Consistency Check |
|--------|---------|----|----|----|----|-------------------|
| $\mathcal{V}, \mathcal{E}$ | Campus network nodes and links | graph base | capacity / road-width constraints | route network | cited context | Consistent as one shared map abstraction |
| $\mathcal{T}$ | Time periods | traffic peaks | demand/capacity pressure by period | timetable periods | recommendation periods | Use same peak-period names and durations |
| $\hat{D}_{odt}^{m}$ | Estimated OD demand | main input | informs local parking demand | shuttle demand source | cited result basis | Demand scenarios must be frozen before results |
| $W_e$ | Road width | capacity/conflict | remaining width / fire-lane check | stop feasibility | policy explanation | Same measured road width must be used |
| $\hat{C}_{\mathrm{campus}}, C_{\mathrm{campus}}^*$ | Campus capacity | constraint context | main output | policy input | main recommendation number | Q2 to Q4 handoff |
| $\Pi_1$ | Road organization plan | main output | parking feasibility constraint | route feasibility constraint | recommendation content | Q1 to Q2/Q3/Q4 handoff |
| $\Pi_3$ | Shuttle plan | context | supports capacity-control policy | main output | recommendation content | Q3 to Q4 handoff |

## Symbol Conflict Resolution Log

| Date | Conflict | Resolution |
|------|----------|------------|
| 2026-05-24 | $C$ could mean capacity, cost, or congestion | Use $\hat{C}_z$ and $C_{\mathrm{campus}}^*$ for capacity; $C_{\mathrm{op}}$ for operating cost; $\hat{K}_{et}$ for congestion. |
| 2026-05-24 | $S$ could mean stop set or score | Use $\mathcal{S}$ for candidate stop set and $S_z$ only for parking-zone suitability score. |
| 2026-05-24 | $R$ could mean route set or radius | Use $\mathcal{R}$ for route set; $R_{\mathrm{park}}$ and $R_{\mathrm{turn}}$ for radii. |
| 2026-05-24 | $D$ could mean destination set or demand | Use $\mathcal{D}$ for destination nodes; $\hat{D}$ with indices for demand. |

## Notation Conventions

- Sets: uppercase calligraphic symbols, e.g. $\mathcal{V}$, $\mathcal{E}$, $\mathcal{T}$.
- Indices: lowercase Latin letters, e.g. $e$, $t$, $z$, $s$, $r$.
- Given parameters: uppercase or Greek/Latin symbols with descriptive subscripts.
- Estimated quantities: hat notation, e.g. $\hat{D}$, $\hat{C}$, $\hat{T}$.
- Decision variables: lowercase Latin symbols such as $x$, $y$, $q$, $n$, $h$ with descriptive superscripts/subscripts.
- Final optimal results: star superscript, e.g. $\mathbf{q}^*$, $C_{\mathrm{campus}}^*$.
- Plans / policies: $\Pi$ notation, e.g. $\Pi_1$ for road organization and $\Pi_3$ for shuttle plan.
- Avoid reusing $C$ without a subscript because capacity, cost, and congestion all appear in this problem.

## Pending Additions After Method Selector

The following symbols are likely to need refinement after method candidates and PoCs are created:

| Area | Pending symbols |
|------|-----------------|
| Q1 method-specific model | exact link capacity $\mathrm{Cap}_{et}$, conflict-score formula, route-choice variables, objective weights |
| Q2 capacity model | exact effective-area formula, parking-slot geometry, site-evaluation weights, demand-allocation factors |
| Q3 shuttle model | selected route formulation, stop-coverage rule, route-cycle formula, cost formula, fairness/equity metric |
| Q4 recommendation | final frozen-number labels and traceability tags |

## References

- Problem parse: `workspace/problem/problem-parser/problem_parse.json`
- Problem classification: `workspace/problem/problem-classifier/problem_classification.json`
- Related paper analysis: `workspace/papers/related_paper_analysis.md`
- Candidate method pools: not yet available; required for final symbol-table lock.
