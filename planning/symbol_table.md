# Global Symbol Table

> Last updated: 2026-05-25 14:13:17 +08:00  
> Status: LOCKED FOR POC-VALIDATED METHOD POOL / FINAL METHOD MAY STILL REFINE SUBSCRIPTS  
> Based on: problem parse, classification, related-paper analysis, Q1-Q3 PoC-validated method pools, and clean draft data under `workspace/data/data_clean/`.

## Scope And Data Warnings

This table is now synchronized with the Q1-Q3 candidate pools after PoC validation. It is safe for code analysis, method explanation drafting, and experiment planning.

However, several values remain draft-data assumptions:

| Warning | Affected symbols | Impact |
|---|---|---|
| Road lengths and widths are map/scale estimates | $L_e$, $W_e$, $\mathrm{Cap}_e$ | Q1/Q3 results need geometry sensitivity checks. |
| Parking-zone areas and fire-lane status are partly pending | $A_z$, $A_z^{\mathrm{ex}}$, $A_z^{\mathrm{eff}}$, $f_z$ | Q2 capacity must be reported as confirmed and draft/scenario capacity. |
| Candidate-stop feasibility is not confirmed | $g_s$, $\iota_s$, $\phi_s$ | Q3 selected stops remain preliminary until feasibility review. |
| Shuttle demand aggregation is not calibrated | $\hat{D}_{odt}$, $\hat{D}_{st}^{\mathrm{bus}}$, $n_{rt}$ | Q3 timetable/fleet PoC can run, but final fleet size needs calibration. |
| Shuttle currency cost is missing | $c_{\mathrm{km}}$, $C_{\mathrm{op}}$ | Use vehicle-km or relative cost unless cost data are provided. |

## Sets and Indices

| Symbol | Meaning | Domain / Range | Used In |
|---|---|---|---|
| $\mathcal{V}$ | Campus network nodes | gates, intersections, buildings, dorms, dining halls, external POIs | Q1, Q3 |
| $\mathcal{E}$ | Campus network links | road/path segments between nodes | Q1, Q3 |
| $\mathcal{B}$ | Buildings or demand points | nodes with population/demand proxy | Q1, Q2, Q3 |
| $\mathcal{P}$ | OD pairs | $(o,d)$ where $o,d\in\mathcal{V}$ | Q1, Q3 |
| $\mathcal{T}$ | Time periods | class/peak periods, e.g. morning/noon/evening scenarios | Q1, Q2, Q3 |
| $\mathcal{M}$ | Travel modes | walk, bike/e-bike, car, shuttle | Q1, Q3 |
| $\mathcal{Z}$ | Candidate parking zones | parking-zone records in `parking_zones.csv` | Q2 |
| $\mathcal{S}$ | Candidate shuttle stops | stop records in `candidate_stops.csv` | Q3 |
| $\mathcal{R}$ | Candidate shuttle routes | loop, branch, hub-spoke, or generated route candidates | Q3 |
| $u,v$ | Node indices | $u,v\in\mathcal{V}$ | Q1, Q3 |
| $e$ | Edge/link index | $e\in\mathcal{E}$ | Q1, Q3 |
| $b$ | Building/demand-point index | $b\in\mathcal{B}$ | Q1, Q2, Q3 |
| $(o,d)$ | OD-pair index | $(o,d)\in\mathcal{P}$ | Q1, Q3 |
| $t$ | Time-period index | $t\in\mathcal{T}$ | Q1, Q2, Q3 |
| $m$ | Mode index | $m\in\mathcal{M}$ | Q1, Q3 |
| $z$ | Parking-zone index | $z\in\mathcal{Z}$ | Q2 |
| $s$ | Shuttle-stop index | $s\in\mathcal{S}$ | Q3 |
| $r$ | Shuttle-route index | $r\in\mathcal{R}$ | Q3 |

## Input Variables

| Symbol | Meaning | Source | Unit | Used In |
|---|---|---|---|---|
| $x_u,y_u$ | Map coordinates of node $u$ | `network_nodes.csv` | pixel or scaled coordinate | Q1, Q3 |
| $L_e$ | Link length | `road_edges.csv` | m | Q1, Q3 |
| $W_e$ | Link usable width | `road_edges.csv` | m | Q1, Q2, Q3 |
| $\mathrm{dir}_e$ | Direction setting of edge $e$ | `road_edges.csv` | category | Q1, Q3 |
| $\mu_e$ | Allowed mode set on edge $e$ | `road_edges.csv` | mode list | Q1, Q3 |
| $I_e$ | Bottleneck indicator for edge $e$ | `road_edges.csv` | 0/1 | Q1, Q3 |
| $N_b$ | Population or demand proxy of building $b$ | `building_demand.csv` | persons/proxy persons | Q1, Q2, Q3 |
| $\lambda_b$ | Peak-period demand weight of building $b$ | `building_demand.csv` | ratio | Q1, Q2, Q3 |
| $D_{odt}^{\ell},D_{odt}^{0},D_{odt}^{h}$ | Low, baseline, and high OD demand scenarios | `od_demand_scenarios.csv` | persons/hour | Q1, Q3 |
| $A_z$ | Gross area of parking zone $z$ | `parking_zones.csv` | m^2 | Q2 |
| $A_z^{\mathrm{ex}}$ | Excluded area in zone $z$ | `parking_zones.csv` | m^2 | Q2 |
| $A_z^{\mathrm{eff}}$ | Effective parking area of zone $z$ | `parking_zones.csv` | m^2 | Q2 |
| $f_z$ | Fire-lane clearance status of parking zone $z$ | confirmed, pending, no-parking | category | Q2 |
| $g_s$ | Feasibility status of stop $s$ | `candidate_stops.csv` | yes/no/pending | Q3 |
| $\iota_s$ | Stop interference level | `candidate_stops.csv` | low/medium/high/unknown | Q3 |
| $\Gamma_s$ | Building set covered by stop $s$ | `candidate_stops.csv` | subset of $\mathcal{B}$ | Q3 |
| $R_s$ | Service radius of stop $s$ | `candidate_stops.csv` | m | Q3 |
| $Q_{\mathrm{bus}}$ | Shuttle vehicle capacity | `shuttle_params.csv` | passengers/vehicle | Q3 |
| $v_{\mathrm{bus}}$ | Shuttle speed | `shuttle_params.csv` | km/h | Q3 |
| $\tau_{\mathrm{dwell}}$ | Dwell time per stop | `shuttle_params.csv` | min/stop | Q3 |
| $H_t^{\max}$ | Maximum acceptable headway/waiting threshold | `shuttle_params.csv` | min | Q3 |
| $c_{\mathrm{km}}$ | Operating cost per vehicle-km | `shuttle_params.csv` | yuan/km | Q3 |
| $\mathcal{C}$ | Class schedule periods | `class_schedule.csv` | time intervals | Q1, Q3 |

## Given Standard Parameters

| Symbol | Meaning | Value / Source | Unit | Used In |
|---|---|---|---|---|
| $a_{\mathrm{bike}}$ | Nominal e-bike footprint | problem statement example $1.8\times0.6$ | m^2/bike | Q2 |
| $\beta_{\mathrm{park}}$ | Maneuvering / spacing multiplier | model assumption, sensitivity-tested | ratio | Q2 |
| $W_{\mathrm{fire}}^{\min}$ | Minimum fire-lane clear width | GB 50016 summary | m | Q2 |
| $R_{\mathrm{turn}}$ | Fire-vehicle turning radius | GB 50016 summary | m | Q2 |
| $R_{\mathrm{park}}^{\max}$ | Non-motorized parking service radius | GB/T 51439 summary | m | Q2 |
| $W_{\mathrm{walk}}^{\min}$ | Minimum walkway width | GB/T 51439 summary | m | Q1, Q2 |
| $W_{\mathrm{bike}}^{\min}$ | Minimum non-motorized lane width | GB/T 51439 summary | m | Q1, Q2 |
| $v_{\lim}$ | Campus speed-limit reference | problem statement example | km/h | Q1, Q3 |

## Estimated Parameters

| Symbol | Meaning | Estimation Method | Used In |
|---|---|---|---|
| $\hat{D}_{odt}$ | Selected OD demand scenario for OD pair $(o,d)$ in period $t$ | choose low/baseline/high from `od_demand_scenarios.csv` | Q1, Q3 |
| $\hat{F}_{et}$ | Flow assigned to link $e$ in period $t$ | route assignment over graph | Q1 |
| $\mathrm{Cap}_e$ | Link capacity proxy | width, allowed modes, and road type | Q1 |
| $\hat{K}_{et}$ | Link saturation / congestion proxy | $\hat{F}_{et}/\mathrm{Cap}_e$ | Q1 |
| $\hat{G}_{et}$ | Mixed-flow conflict score | length, width, mode mix, bottleneck indicator | Q1 |
| $\hat{C}_z$ | Legal/managed parking capacity of zone $z$ | $A_z^{\mathrm{eff}}/(a_{\mathrm{bike}}\beta_{\mathrm{park}})$ | Q2 |
| $\hat{U}_z$ | Parking demand assigned to zone $z$ | nearby building proxy and peak weight | Q2 |
| $\hat{B}_z$ | Parking pressure ratio | $\hat{U}_z/\max(\hat{C}_z,1)$ | Q2 |
| $\hat{D}_{st}^{\mathrm{bus}}$ | Shuttle demand covered by stop $s$ in period $t$ | aggregation of nearby OD/building demand | Q3 |
| $\hat{T}_r$ | Shuttle route cycle time | route length, speed, dwell time, stop count | Q3 |
| $\hat{H}_{rt}$ | Planned headway of route $r$ in period $t$ | $\hat{T}_r/n_{rt}$ | Q3 |

## Decision Variables

| Symbol | Meaning | Domain | Unit | Used In |
|---|---|---|---|---|
| $x_e^{\mathrm{one}}$ | Whether edge $e$ is changed to one-way operation | $\{0,1\}$ | none | Q1 |
| $x_{et}^{\mathrm{lim}}$ | Whether edge $e$ is time-restricted in period $t$ | $\{0,1\}$ | none | Q1 |
| $x_e^{\mathrm{sep}}$ | Whether human-vehicle separation is applied on edge $e$ | $\{0,1\}$ | none | Q1 |
| $\alpha_{odr}$ | Share of OD demand $(o,d)$ assigned to route $r$ | $[0,1]$ | ratio | Q1 |
| $y_z$ | Whether parking zone $z$ is opened | $\{0,1\}$ | none | Q2 |
| $q_z$ | Managed parking slots allocated in zone $z$ | integer, $0\le q_z\le\hat{C}_z$ | bikes | Q2 |
| $x_s^{\mathrm{stop}}$ | Whether candidate stop $s$ is selected | $\{0,1\}$ | none | Q3 |
| $x_r^{\mathrm{route}}$ | Whether route $r$ is operated | $\{0,1\}$ | none | Q3 |
| $n_{rt}$ | Shuttle vehicles assigned to route $r$ in period $t$ | nonnegative integer | vehicles | Q3 |
| $h_{rt}$ | Planned departure headway on route $r$ in period $t$ | $h_{rt}>0$ | min | Q3 |

## State Variables

| Symbol | Meaning | Computation / Source | Used In |
|---|---|---|---|
| $d_{uv}$ | Shortest-path distance from node $u$ to node $v$ | Dijkstra on $(\mathcal{V},\mathcal{E})$ | Q1, Q3 |
| $T_{odt}^{\mathrm{base}}$ | Baseline OD travel time | graph route cost before intervention | Q1 |
| $T_{odt}^{\mathrm{plan}}$ | Planned OD travel time | graph route cost after intervention | Q1 |
| $\eta_{odt}$ | Travel-time improvement rate | $(T_{odt}^{\mathrm{base}}-T_{odt}^{\mathrm{plan}})/T_{odt}^{\mathrm{base}}$ | Q1, Q4 |
| $\sigma_{et}$ | Link saturation ratio | assigned flow over capacity proxy | Q1 |
| $J_1$ | Q1 traffic-organization objective | weighted travel time, conflict, saturation | Q1 |
| $B_z$ | Parking pressure / overload ratio | $\hat{U}_z/\max(q_z,1)$ | Q2 |
| $S_z$ | Parking-zone suitability or priority score | pressure, service radius, safety, demand | Q2 |
| $\phi_s$ | Demand coverage contribution of stop $s$ | covered demand proxy in $\Gamma_s$ | Q3 |
| $\kappa_{rt}$ | Shuttle load factor | passenger demand / supplied seats | Q3 |
| $\bar{W}_{rt}$ | Average waiting-time proxy | usually $h_{rt}/2$ | Q3 |
| $C_{\mathrm{op}}$ | Shuttle operating cost proxy | vehicle-km, time, or cost coefficient | Q3, Q4 |

## PoC Metrics

| Symbol | Meaning | Observed PoC Value | Used In |
|---|---|---:|---|
| $P_{\mathrm{reach}}$ | OD reachability count in Q1 graph PoC | 144/144 | Q1 |
| $\bar{d}_{od}$ | Average shortest OD path length | 693.1 m | Q1 |
| $G_{\mathrm{tot}}$ | Total link conflict proxy | 4884.4 | Q1 |
| $\Delta J_1$ | Objective improvement in Q1 simple intervention PoC | 2.37% | Q1 |
| $C_{\mathrm{conf}}$ | Confirmed parking capacity | 3010 bikes | Q2 |
| $C_{\mathrm{draft}}$ | Draft parking capacity including pending zones | 4329 bikes | Q2 |
| $\psi_{\mathrm{alloc}}$ | Local demand coverage in allocation PoC | 0.693 | Q2 |
| $B_{\max}$ | Maximum parking pressure ratio | 3.36 | Q2 |
| $\psi_{\mathrm{stop}}$ | Greedy stop demand coverage | 0.522 | Q3 |
| $n_{\mathrm{poc}}$ | Shuttle fleet-size PoC output | INVALID until total OD pressure is converted to shuttle boarding demand | Q3 |
| $\bar{d}_{\mathrm{hub}}$ | Average hub-to-stop distance | 479.3 m | Q3 |

## Output Variables

| Symbol | Meaning | Format | Used In |
|---|---|---|---|
| $\Pi_1$ | Final Q1 traffic organization plan | edge operations, diversion routes, separation measures | Q1, Q4 |
| $\boldsymbol{\eta}$ | Q1 improvement metrics | table by OD/link/period | Q1, Q4 |
| $\mathbf{q}^*$ | Final zone-level parking slot allocation | vector over $\mathcal{Z}$ | Q2, Q4 |
| $C_{\mathrm{campus}}^*$ | Final campus non-motorized/e-bike carrying capacity | scalar or scenario band | Q2, Q4 |
| $\mathbf{x}^{\mathrm{stop}*}$ | Final selected-stop vector | binary vector over $\mathcal{S}$ | Q3, Q4 |
| $\Pi_3$ | Final shuttle plan | stops, route(s), fleet, timetable | Q3, Q4 |
| $\mathbf{H}^*$ | Final timetable/headway matrix | route by period table | Q3, Q4 |
| $\mathcal{L}$ | One-page management recommendation | policy text with traceable numbers | Q4 |

## Cross-Subquestion Shared Symbols

| Symbol | Meaning | Q1 | Q2 | Q3 | Q4 | Consistency Check |
|---|---|---|---|---|---|
| $\mathcal{V},\mathcal{E}$ | Shared campus graph | route assignment | width constraints | route/stops | background | Single shared map abstraction. |
| $W_e$ | Road width | capacity/conflict | no-parking/fire-lane context | stop interference | explanation | Must use same edge geometry source. |
| $\hat{D}_{odt}$ | OD demand scenario | traffic assignment | parking pressure proxy | shuttle demand | result caveat | Scenario definitions must remain consistent. |
| $\mathcal{T}$ | Time periods | peak flow | pressure period | timetable period | phased policy | Use class schedule and peak definitions consistently. |
| $C_{\mathrm{campus}}^*$ | Campus capacity | context | main output | demand substitution context | headline number | Q2-to-Q4 handoff. |
| $\Pi_1$ | Road organization plan | main output | parking feasibility constraint | shuttle route constraint | recommendation | Q1-to-Q2/Q3/Q4 handoff. |
| $\Pi_3$ | Shuttle plan | context | supports capacity control | main output | recommendation | Q3-to-Q4 handoff. |

## Symbol Conflict Resolution Log

| Date | Conflict | Resolution |
|---|---|---|
| 2026-05-25 | $C$ could mean capacity, cost, or congestion | Use $\hat{C}_z$, $C_{\mathrm{campus}}^*$ for capacity; $C_{\mathrm{op}}$ for cost; $\hat{K}_{et}$ for congestion. |
| 2026-05-25 | $S$ could mean stop set or score | Use $\mathcal{S}$ for stop set; $S_z$ for parking-zone suitability. |
| 2026-05-25 | $R$ could mean route set or radius | Use $\mathcal{R}$ for route set; $R_s$, $R_{\mathrm{park}}^{\max}$, $R_{\mathrm{turn}}$ for radii. |
| 2026-05-25 | $D$ could mean destination set or demand | Avoid destination set symbol in final equations; use $\hat{D}$ for demand and $\mathcal{P}$ for OD pairs. |
| 2026-05-25 | $x$ appears as both coordinate and decision variable | Coordinates are $x_u,y_u$; binary decisions carry descriptive superscripts such as $x_s^{\mathrm{stop}}$. |

## Notation Conventions

- Sets use calligraphic uppercase: $\mathcal{V}$, $\mathcal{E}$, $\mathcal{Z}$.
- Indices use lowercase Latin: $e,z,s,r,t$.
- Raw data values keep descriptive subscripts: $L_e$, $W_e$, $A_z$, $N_b$.
- Estimated values use hats: $\hat{D}$, $\hat{C}$, $\hat{G}$.
- Final optimized outputs use star superscripts: $\mathbf{q}^*$, $\mathbf{H}^*$.
- Policy plans use $\Pi$: $\Pi_1$ for traffic organization and $\Pi_3$ for shuttle design.
- PoC-only metrics are allowed in reports but should not be presented as final contest results.

## References

- Problem parse: `workspace/problem/problem-parser/problem_parse.json`
- Problem classification: `workspace/problem/problem-classifier/problem_classification.json`
- Related paper analysis: `workspace/papers/related_paper_analysis.md`
- Q1 candidate pool: `methods/Q1/q1_method_candidates.md`
- Q2 candidate pool: `methods/Q2/q2_method_candidates.md`
- Q3 candidate pool: `methods/Q3/q3_method_candidates.md`
- Q4 candidate pool: `methods/Q4/q4_method_candidates.md`
- Clean draft data: `workspace/data/data_clean/`
- Data quality audit: `workspace/data/data_clean/data_quality_audit.md`
