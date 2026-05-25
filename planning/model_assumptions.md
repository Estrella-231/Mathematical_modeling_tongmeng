# Global Model Assumptions

> Last updated: 2026-05-25 14:20:46 +08:00  
> Status: LOCKED WITH WARNINGS FOR Q1-Q3 POC-VALIDATED METHOD POOL  
> Based on: problem parse, problem classification, related-paper analysis, clean draft data audit, global symbol table, and Q1-Q4 method candidate pools.

## 0. Current Use Boundary

This document is the unified assumption source for the current modeling route. It may be used by `model-code-analyzer`, code generation, robustness design, and later paper writing.

However, several assumptions are still data warnings rather than confirmed facts:

| Area | Current warning | How to use in modeling |
|---|---|---|
| Road geometry | Road length and width are map-scale estimates, not engineering measurements. | Use in PoC and scenario models; report sensitivity on length, width, and capacity. |
| Parking zones | 4 zones are confirmed, 7 are pending confirmation, 2 are no-parking; 6 records remain low confidence. | Report confirmed capacity and draft/scenario capacity separately. |
| Candidate shuttle stops | All 14 candidate stops have `feasible = pending_confirm` and `interference_level = unknown`. | Treat Q3 stop-selection output as preliminary until spatial feasibility is checked. |
| Shuttle demand scale | Q3 PoC found `raw_peak_od_h=9150` from total campus OD pressure, but this is not shuttle boarding demand. | Fleet size is invalid until a shuttle capture rate or calibrated shuttle-demand scenario is defined. |
| Operating cost | `cost_per_km` is blank. | Use relative vehicle-km or fleet-size cost only; do not invent currency cost. |
| College population | Exact college-level values are not yet exported. | Keep building and college demand as proxy weights unless exact values are supplied. |

## 1. Global Assumptions

### 1.1 Necessary Global Assumptions

| ID | Assumption | Source / rationale | Impact if violated |
|---|---|---|---|
| G-N1 | The campus micro-traffic system can be abstracted as a graph of nodes, links, buildings, parking zones, OD pairs, and service points. | Q1 and Q3 both require route, congestion, and service design; Q2 needs spatial zones. | Route optimization, capacity allocation, and stop design lose physical meaning. |
| G-N2 | The clean draft tables are structurally valid enough for PoC modeling. | Data audit passed duplicate and missing-reference checks for nodes, edges, stops, parking zones, buildings, and OD scenarios. | PoC scripts may run on invalid topology or broken references. |
| G-N3 | Peak periods around class transitions, dining, commuting, and evening return flows are the main stress scenarios. | Problem context and user-provided class schedule support period-based demand. | The model may optimize the wrong time windows. |
| G-N4 | Fire lanes, emergency access, road safety, and basic slow-traffic planning standards are hard constraints. | Standard summaries and governance objective. | Parking or shuttle schemes may be infeasible or unsafe even if numerically efficient. |
| G-N5 | Q4 recommendations must be traceable to frozen Q1-Q3 outputs and cannot introduce new numerical claims. | Q4 is a policy synthesis task. | The final recommendation becomes unsupported narrative. |

### 1.2 Simplifying Global Assumptions

| ID | Assumption | Purpose | Validation / mitigation |
|---|---|---|---|
| G-S1 | Demand within each peak period can be represented by low, middle, and high scenario values. | Enables scenario routing, capacity checking, and timetable sizing without survey traces. | Run demand multiplier sensitivity and avoid single-number overclaiming. |
| G-S2 | Travel time, conflict, parking pressure, and shuttle service quality can be represented by transparent proxy indices. | Keeps the model explainable under limited data. | Compare rankings under alternative weights and parameter ranges. |
| G-S3 | Weather, temporary construction, special events, and rare incidents are excluded from the baseline. | Keeps the model focused on routine campus governance. | State as a boundary condition in the paper. |
| G-S4 | Building function, population proxy, class schedule, and spatial proximity are acceptable demand proxies. | Supports OD and local demand generation without individual-level travel data. | Calibrate if platform/export data or field observations become available. |
| G-S5 | After governance measures are adopted, compliance is high enough for route, parking, and stop policies to affect behavior. | Needed for before-after comparisons. | Add a conservative compliance scenario if time permits. |

## 2. Q1 Assumptions - Road Network Diversion And Mixed Traffic

### 2.1 Necessary Assumptions

| ID | Assumption | Method scope | Justification | Impact if violated |
|---|---|---|---|---|
| Q1-N1 | The extracted road graph contains the main feasible paths between key OD pairs. | M1 graph assignment, M3 organization optimization | Q1 PoC reached all 144 OD scenarios. | Diversion paths and bottleneck transfer estimates may be wrong. |
| Q1-N2 | Link length, width, direction, passability, and mode attributes are adequate proxies for travel cost and capacity. | M1, M2, M3 | These are the available auditable road attributes. | Travel-time and saturation metrics become unreliable. |
| Q1-N3 | OD demand scenarios are sufficient for comparing current and optimized traffic organization. | M1, M3 | No observed trajectory or count data exist. | Before-after improvement may not represent real behavior. |
| Q1-N4 | Mixed pedestrian/e-bike risk can be summarized by a link-level conflict score. | M2 conflict score, M3 safety objective | Literature supports simplified mixed-flow conflict metrics when microscopic data are absent. | Safety benefit may be under- or overestimated. |

### 2.2 Method-Specific Assumptions

| ID | Method | Type | Assumption | Validation / mitigation |
|---|---|---|---|---|
| Q1-M1-A1 | M1 link-cost graph assignment | Necessary | Users choose routes that approximately minimize generalized travel cost under a given management plan. | Test alternative cost weights and compare path changes. |
| Q1-M1-A2 | M1 link-cost graph assignment | Simplifying | Link costs are separable and can be computed from local edge attributes. | Check whether selected diversion paths pass through known bottlenecks. |
| Q1-M2-A1 | M2 conflict score | Necessary | Conflict risk increases with mixed-mode flow and bottleneck severity, and decreases with usable width or separation. | Rank top conflict links and manually inspect the map. |
| Q1-M2-A2 | M2 conflict score | Simplifying | A weighted score is sufficient for safety comparison without full cellular automata simulation. | Use it as validation layer, not the only Q1 objective. |
| Q1-M3-A1 | M3 multi-objective organization | Necessary | One-way, time-window restriction, separation, and calming measures can be represented as edge-level decision changes. | Only activate after intervention candidates are explicitly defined. |
| Q1-M3-A2 | M3 multi-objective organization | Simplifying | A weighted objective can balance efficiency and safety. | Run objective-weight sensitivity before using M3 as final. |

### 2.3 Current Q1 Evidence And Required Checks

| Item | Current evidence | Required check |
|---|---|---|
| Graph connectivity | `reachable=144/144`, `avg_path_m=693.1`, `max_path_m=1820.0` | Confirm major map routes and specified OD pairs visually. |
| Conflict scoring | `total_conflict=4884.4`, top edge `E053`, top score `210.0` | Inspect whether top links match intuitive congestion or mixing locations. |
| Organization PoC | `objective_gain_pct=2.37`, `changed_edges=9` | Do not treat as final until intervention candidates are confirmed. |

## 3. Q2 Assumptions - Electric-Bike / Non-Motorized Parking Capacity

### 3.1 Necessary Assumptions

| ID | Assumption | Method scope | Justification | Impact if violated |
|---|---|---|---|---|
| Q2-N1 | Legal carrying capacity is based on effective usable parking area after excluding fire lanes, entrances, narrow passages, and no-parking zones. | M1 spatial capacity, M2 allocation, M3 pressure | Capacity must satisfy safety and traffic-smoothness constraints. | Capacity may be unsafe or illegal. |
| Q2-N2 | A standard per-bike footprint plus spacing or maneuvering coefficient can convert area to capacity. | M1, M2, M3 | Needed to turn spatial data into quantitative capacity. | Capacity may be systematically biased. |
| Q2-N3 | Nearby building demand and service radius are meaningful for allocating parking demand. | M2 allocation, M3 pressure | Parking use is strongly local in a campus setting. | Zone shortage and overload rankings may shift. |
| Q2-N4 | Pending parking zones must not be merged into confirmed capacity without scenario labeling. | M1 final reporting | Data audit marks many zones pending or low confidence. | The final paper may overstate reliable carrying capacity. |

### 3.2 Method-Specific Assumptions

| ID | Method | Type | Assumption | Validation / mitigation |
|---|---|---|---|---|
| Q2-M1-A1 | M1 hard-constraint spatial capacity | Necessary | `effective_area_m2` is the correct capacity base after exclusions. | Confirm areas and fire-lane clearance on the map or by field annotation. |
| Q2-M1-A2 | M1 hard-constraint spatial capacity | Simplifying | One representative parking footprint can describe e-bikes and bicycles. | Test compact, baseline, and conservative footprint values. |
| Q2-M2-A1 | M2 capacity allocation | Necessary | Zone capacity is an upper bound and demand can be assigned to nearby feasible zones. | Replace nearest-building proxy with a distance matrix when available. |
| Q2-M2-A2 | M2 capacity allocation | Simplifying | Unmet demand and walking/access cost are enough to evaluate allocation quality. | Add compliance or overflow scenario if Q2 becomes central. |
| Q2-M3-A1 | M3 hotspot pressure | Necessary | Pressure ratio `demand / legal capacity` ranks local parking stress. | Check ranking stability across demand and footprint sensitivity. |
| Q2-M3-A2 | M3 hotspot pressure | Simplifying | Threshold-based grades such as overloaded, tight, balanced, and spare are acceptable for governance explanation. | Justify thresholds and avoid pretending they are observed categories. |

### 3.3 Current Q2 Evidence And Required Checks

| Item | Current evidence | Required check |
|---|---|---|
| Capacity accounting | `confirmed_capacity=3010`, `draft_capacity=4329`, `no_parking_zones=2` | Report confirmed and draft/scenario capacities separately. |
| Allocation proxy | `served_demand=2545.3`, `local_demand=3673.2`, `coverage=0.693` | Replace nearest-building proxy with distance/service-radius logic if possible. |
| Pressure ranking | `overloaded=6`, `max_pressure=3.36`, top zone `PZ004` | Inspect PZ004 and other high-pressure zones before final claims. |

## 4. Q3 Assumptions - Shuttle Route, Stops, Fleet, And Timetable

### 4.1 Necessary Assumptions

| ID | Assumption | Method scope | Justification | Impact if violated |
|---|---|---|---|---|
| Q3-N1 | Candidate stops can be selected from campus network nodes or nearby accessible curb/space points. | M1 stop selection, M3 hub/branch | Q3 requires physical stop locations. | Selected stops may be impossible or unsafe. |
| Q3-N2 | Stop coverage can be approximated by covered buildings or walking-radius demand. | M1 stop selection | Current candidate-stop data include covered building lists. | Coverage may not reflect actual walking burden. |
| Q3-N3 | Shuttle demand can be represented by peak-period scenario demand after calibration. | M2 timetable, M3 assignment | No passenger request series exists. | Fleet and headway estimates may be unrealistic. |
| Q3-N4 | Cycle time can be estimated from route length, shuttle speed, dwell time, and stop count. | M2 timetable | Required to convert routes into fleet and schedule. | Vehicle count and headway may be wrong. |
| Q3-N5 | Shuttle routes and stops must respect Q1 bottlenecks and Q2 no-parking/fire-lane constraints. | M1, M2, M3 | Spatial conflicts can invalidate a route even if it covers demand. | Service plan may worsen congestion or block emergency access. |

### 4.2 Method-Specific Assumptions

| ID | Method | Type | Assumption | Validation / mitigation |
|---|---|---|---|---|
| Q3-M1-A1 | M1 set-covering stop selection + loop heuristic | Necessary | A finite candidate-stop set can cover key demand points within an acceptable walking distance. | Confirm stop feasibility and compute distance-based coverage. |
| Q3-M1-A2 | M1 set-covering stop selection + loop heuristic | Simplifying | Greedy coverage and a shortest-loop heuristic are adequate for campus scale. | Compare with one alternative stop count or route order. |
| Q3-M2-A1 | M2 timetable and fleet sizing | Necessary | Route length, speed, dwell time, vehicle capacity, and maximum waiting time are valid service parameters. | Calibrate demand scale and test fleet under multiple scenarios. |
| Q3-M2-A2 | M2 timetable and fleet sizing | Simplifying | Passenger arrivals can be approximated by deterministic headway logic. | If time permits, add peak-load or burst-arrival stress test. |
| Q3-M3-A1 | M3 hub-and-spoke / loop-plus-branch | Necessary | Hub distance and demand assignment can screen whether a branch structure is better than a single loop. | Use only if M1 loop gives poor coverage or cycle time. |
| Q3-M3-A2 | M3 hub-and-spoke / loop-plus-branch | Simplifying | Access distance, route cost, and uncovered demand are enough to compare route structures. | Add equity metric only if final route comparison needs it. |

### 4.3 Current Q3 Evidence And Required Checks

| Item | Current evidence | Required check |
|---|---|---|
| Stop coverage PoC | `selected=5`, `demand_coverage=0.522`, chosen `ST05/ST03/ST10/ST07/ST08` | Confirm each selected stop is physically feasible and non-obstructive. |
| Timetable PoC | `route_km=0.66`, `cycle_min=16.0`, `raw_peak_od_h=9150`, `fleet_estimate=INVALID_UNCALIBRATED_DEMAND` | Define shuttle capture rate or calibrated shuttle-demand scenario before final fleet sizing. |
| Hub screening | `reachable_stops=14/14`, `avg_hub_dist_m=479.3`, `max_hub_dist_m=1210.0` | Use as backup evidence if loop plan is weak. |

## 5. Q4 Assumptions - Governance Recommendation

### 5.1 Necessary Assumptions

| ID | Assumption | Source / rationale | Impact if violated |
|---|---|---|---|
| Q4-N1 | Q4 is a synthesis layer, not an independent numerical model. | Q4 candidate pool marks final use blocked until Q1-Q3 outputs are frozen. | Recommendation may include unsupported numbers. |
| Q4-N2 | Every capacity, improvement, fleet, headway, and cost statement must trace to Q1-Q3 results or sensitivity ranges. | Evidence-traceability template. | The one-page recommendation loses auditability. |
| Q4-N3 | Management language should prioritize safety, efficiency, accessibility, low-carbon travel, and staged implementation. | Problem goal and policy audience. | Final note may be technically correct but not decision-useful. |

### 5.2 Simplifying Assumptions

| ID | Assumption | Purpose | Validation / mitigation |
|---|---|---|---|
| Q4-S1 | Stakeholder acceptance is discussed qualitatively unless survey data are supplied. | Avoids fabricated percentages. | Use phrases such as "requires signage and enforcement" rather than fake adoption rates. |
| Q4-S2 | Cost is compared by relative level or vehicle-kilometers until actual budget/cost data exist. | Avoids invented currency estimates. | Use cost bands or ranking, not exact RMB values. |

## 6. Cross-Subquestion Dependencies

| From | To | Dependency | Consistency rule |
|---|---|---|---|
| Q1 | Q2 | Road width, passability, conflict points, and fire-lane constraints define where parking is not allowed. | Q2 parking capacity cannot use road space that Q1 treats as necessary circulation or safety space. |
| Q1 | Q3 | Network graph and bottleneck links define feasible shuttle routes and stop access. | Q3 routes/stops must not intensify Q1 bottlenecks without mitigation. |
| Q2 | Q3 | Parking restriction and capacity shortage may create shuttle demand. | Q3 demand scenarios should state whether they include parking-control substitution. |
| Q3 | Q1/Q2 | Shuttle stops and vehicles occupy road/curb space. | Stop feasibility must be checked against Q1 conflict and Q2 no-parking/fire-lane rules. |
| Q1-Q3 | Q4 | Final recommendation uses upstream numbers. | Q4 cannot freeze before Q1-Q3 result tables and sensitivity ranges exist. |

## 7. Conflict Log

| Potential conflict | Current status | Resolution |
|---|---|---|
| Q2 wants parking near high-demand buildings, while Q1 may need the same space for circulation and safety. | Controlled risk | Fire-lane and road-clearance constraints dominate parking capacity. |
| Q3 stops improve accessibility but may create curb-side interference. | Unresolved until manual stop review | Keep all stop choices preliminary while `feasible = pending_confirm`. |
| Q3 PoC previously produced an invalid fleet-size artifact. | Corrected modeling error | Do not use the old number; total campus OD pressure must be converted to shuttle boardings before fleet sizing. |
| Q2 confirmed capacity and draft capacity differ (`3010` vs `4329`). | Controlled reporting issue | Use confirmed capacity as conservative value and draft capacity as scenario value. |
| Q1 link-level proxy model and Q1 mixed-flow literature are different levels of detail. | Accepted simplification | Use link-level model as main route method and conflict score as safety validation; do not claim microscopic simulation accuracy. |

## 8. Assumptions Requiring Validation

| ID | Assumption / parameter | Validation method | Required before final paper? | Current status |
|---|---|---|---|---|
| V1 | Road graph completeness and key route representation | Visual map review of nodes, edges, and specified OD routes | Yes | Planned |
| V2 | Road length, width, and capacity proxies | Sensitivity on length/width/capacity coefficients | Yes | Planned |
| V3 | Fire-lane and no-parking exclusions | Manual review of parking zones against fire-lane rules | Yes for Q2 final capacity | Planned |
| V4 | Parking zone status and area | Confirm pending zones; separate confirmed and draft capacity | Yes | Planned |
| V5 | Per-bike footprint and spacing coefficient | Compact, baseline, conservative sensitivity | Yes | Planned |
| V6 | OD and building demand proxy | Low/mid/high demand scenarios; update if exact counts are provided | Yes | Planned |
| V7 | Candidate stop feasibility | Manual stop review for obstruction, access, and interference | Yes for Q3 final stops | Planned |
| V8 | Shuttle demand scale | Define shuttle capture rate, calibrated passenger demand, or demand-transfer scenario before using fleet numbers | Yes | Required |
| V9 | Shuttle operating cost | Fill `cost_per_km` or use relative cost only | Only if currency cost is reported | Pending |
| V10 | Governance compliance | Conservative compliance/effectiveness scenario | Recommended | Planned |

## 9. Handoff

The next recommended skill is `model-code-analyzer`.

Use these inputs:

| Input | Path |
|---|---|
| Clean draft data | `workspace/data/data_clean/` |
| Data quality audit | `workspace/data/data_clean/data_quality_audit.md` |
| Symbol table | `planning/symbol_table.md` |
| Assumptions document | `planning/model_assumptions.md` |
| Q1 method candidates | `methods/Q1/q1_method_candidates.md` |
| Q2 method candidates | `methods/Q2/q2_method_candidates.md` |
| Q3 method candidates | `methods/Q3/q3_method_candidates.md` |
| Q4 method candidates | `methods/Q4/q4_method_candidates.md` |

Handoff warnings:

| Warning | Downstream handling |
|---|---|
| Q1 geometry is map-estimated. | Code should expose length/width/capacity sensitivity parameters. |
| Q2 parking data are partly pending. | Code should output confirmed-capacity and draft-capacity scenarios separately. |
| Q3 stop feasibility is pending. | Code should allow excluding infeasible stops quickly. |
| Q3 fleet PoC is not calibrated. | Code should separate demand construction from timetable sizing and report calibration diagnostics. |
| Q4 is blocked. | Do not generate final recommendation until Q1-Q3 final result tables exist. |

## 10. Revision Log

| Date | Change | Reason |
|---|---|---|
| 2026-05-24 | Preliminary assumptions created | Built before method candidates and clean data existed. |
| 2026-05-25 | Rewritten and locked with warnings | Q1-Q3 method pools, PoC outputs, data audit, and symbol table are now available. |
