# Related Paper Analysis

> Generated: 2026-05-24 22:26:32 +08:00  
> Scope: 16 user-supplied PDF papers plus 2 local standard-summary documents under `workspace/papers/`.  
> Supersedes the earlier 10-paper analysis.  
> Next skill: `method-selector`

## Reviewed Materials

| ID | File | Apparent title / source | Main transferable value |
|----|------|--------------------------|-------------------------|
| STD-1 | `STD_GBT51439_步行自行车交通规划标准_参考摘要.md` | GB/T 51439-2021 walking and bicycle traffic planning summary | Q1/Q2 slow-traffic constraints: walkway width, bicycle lane width, crossing spacing, parking service radius, traffic calming. |
| STD-2 | `STD_GB50016_消防车道关键条文摘要.md` | GB 50016-2014, 2018 version, fire-lane summary | Q2 hard constraints: fire lane width, turn radius, turning area, rescue-operation area. |
| Q1-1 | `Q1_PedestrianHopping_MixedFlow_Network.pdf` | A pedestrian hopping model and traffic light scheduling for pedestrian-vehicle mixed-flow networks | Pedestrian hopping model, pedestrian/vehicle delay trade-off, MILP signal scheduling. |
| Q1-2 | `Q1_CellularAutomata_MixedTraffic_Urban.pdf` | A cellular automata approach for modelling pedestrian-vehicle mixed traffic flow in urban city | Multi-grid cellular automata, TTC conflict logic, sidewalk-width and speed-limit conflict effects. |
| Q1-3 | `Q1_CellularAutomata_Pedestrian_Evacuation.pdf` | Pedestrian behavior in emergency evacuation using cellular automata simulation | CA pedestrian dynamics, herd effect, route information, environment-change response. |
| Q1-4 | `Q1_DelhiU_Campus_Traffic_Congestion_Continuous.pdf` | Analysis of Traffic Congestion in North Campus, Delhi University Using Continuous Time Models | Campus network simulation, congestion-point identification, before-after traffic-management evaluation. |
| Q2-1 | `Q2_Bicycle_Parking_Demand_RWTH.pdf` | Planning for bicycle parking: Predicting demand using stated preference and count data | Facility-level bicycle parking demand, facility attributes, walking-distance sensitivity. |
| Q2-2 | `Q2_BikeShare_Dock_Capacity_Allocation.pdf` | Minimizing Multimodular Functions and Allocating Capacity in Bike-Sharing Systems | Strategic capacity allocation, service-performance objective, practical capacity-move constraints. |
| Q2-3 | `Q2_Campus_BikeShare_Site_Evaluation.pdf` | Sustainable development-oriented campus bike-sharing site evaluation model | Campus bike-sharing site evaluation using Delphi, AHP, entropy weight, fuzzy comprehensive evaluation. |
| Q2-4 | `Q2_Dockless_BikeSharing_Xiamen_Geospatial.pdf` | Dockless bike-sharing geospatial congestion analysis in Xiamen | Congestion Density indicator, K-means congestion clustering, parking-management policy by hotspot type. |
| Q2-5 | `Q2_Dynamic_Bicycle_Dispatching_RL.pdf` | Dynamic Bicycle Dispatching of Dockless Public Bicycle-sharing Systems using Multi-objective Reinforcement Learning | Multi-objective dispatching logic: cost, workload balance, supply-demand balance, Pareto frontier. |
| Q3-1 | `Q3_UMich_Campus_Bus_Redesign.pdf` | Optimization-and-simulation framework for redesigning University of Michigan campus bus system | Campus shuttle MIP, hub-and-spoke design, route/stop assignment, scenario simulation. |
| Q3-2 | `Q3_Demand_Responsive_Transit_Predictive.pdf` | Online predictive optimization framework for stochastic demand-responsive transit services | Demand scenario prediction plus linear-programming route/frequency optimization. |
| Q3-3 | `Q3_NTU_Bus_Bunching_Simulation.pdf` | Empirical agent-based Monte Carlo model for NTU shuttle bus bunching | Headway stability, waiting/travel time, holding/no-boarding/centralized-pulsing controls. |
| Q3-4 | `Q3_Benders_Hub_Shuttle_Transit_Design.pdf` | Benders Decomposition for the Design of a Hub and Shuttle Public Transit System | Hub-shuttle network design, MIP, Benders decomposition, cost/travel-time trade-off. |
| Q3-5 | `Q3_BusStop_Location_MeanShift_AntColony.pdf` | Bus stops location and bus route planning using Mean Shift clustering and Ant Colony | Stop location by clustering, route planning by ant colony, maximum access distance cue. |
| Q3-6 | `Q3_Systematic_Review_Transit_Network_Design.pdf` | Systematic review on analytical approaches and mathematical programming in bus transit network design | Taxonomy of transit network design objectives, constraints, decision variables, modeling approaches. |
| Q3-7 | `Q3_Public_Transit_Network_Equity_Optimization.pdf` | Public transit network optimization model for equitable access to social services | Equity/access objective, frequency/capacity reallocation, tabu search and simulated annealing. |

## Per-Paper Signals and Reuse Boundaries

### Standards

STD-1 provides direct modeling constraints for Q1 and Q2: minimum walkway and non-motorized-lane widths, 300 m maximum crossing spacing, 100 m bicycle parking service radius, and traffic-calming interventions. Treat this as a parameter source, but replace with official standard text if available before final citation.

STD-2 should be treated as a hard-constraint source for Q2. Fire-lane clear width at least 4.0 m, turning radius regions, turning areas, and rescue-operation spaces define no-parking geometry. These constraints should not be softened into objective penalties.

### Q1 Papers

Q1-1 introduces a pedestrian hopping model and a mixed pedestrian-vehicle signal scheduling framework. Its useful idea is not traffic lights per se, but the trade-off objective between pedestrian delay and vehicle delay. For campus micro-traffic, this can translate into a road organization objective balancing pedestrian detour, electric-bike detour, and mixed-flow conflict reduction.

Q1-2 is the strongest Q1 technical reference. It uses multi-grid cellular automata to unify pedestrian and vehicle movement and introduces conflict analysis through Time-To-Collision. It also reports that lower speeds and wider sidewalks reduce pedestrian-vehicle conflict frequency. For this problem, reuse it as the basis for a mixed-flow conflict score or simulation layer on bottleneck links.

Q1-3 is about evacuation, not routine campus traffic. It is useful only as a pedestrian-behavior cue: herd behavior and incomplete route information can worsen local congestion. It should not be the main Q1 model.

Q1-4 is directly campus-oriented. It supports map-based campus network representation, recurring congestion point identification, and before-after simulation of management measures. Its limitation is reliance on field counts and UXSim calibration; the current contest problem will likely need assumed OD demand instead.

### Q2 Papers

Q2-1 shows that parking demand depends strongly on facility type and walking distance from parking to destination. This is useful for demand allocation and site attractiveness, but the full stated-preference/mixed-logit pipeline is too data-hungry for the current problem.

Q2-2 frames capacity allocation as an optimization problem under service objectives and practical constraints. The docked-bike assumption does not match campus electric-bike parking exactly, but the allocation idea transfers well after replacing docks with legal parking slots or zones.

Q2-3 gives an interpretable site-evaluation framework: improved Delphi for indicators, AHP and entropy weight for weights, fuzzy comprehensive evaluation for site scores. It is useful for ranking candidate parking zones after physical feasibility is checked.

Q2-4 adds spatial hotspot analysis for dockless bike congestion. Its Congestion Density and K-means clustering idea can be adapted to classify campus parking hotspots as over-crowded, semi-crowded, or light-crowded using simulated or estimated demand.

Q2-5 is an advanced dispatching paper using multi-objective reinforcement learning. It is probably too heavy for final contest implementation, but its objective set is valuable: dispatching cost, initial load, workload balance, and dynamic supply-demand balance. For Q2, reuse these as evaluation dimensions rather than implementing RL.

### Q3 Papers

Q3-1 is the best campus-shuttle anchor. It supports a combined optimization-and-simulation route redesign framework, hub-and-spoke route structure, stop assignment, vehicle count constraints, and scenario testing. Replace its social-distancing objective with coverage, waiting time, load factor, stop interference, and operating cost.

Q3-2 supports separating demand estimation from supply optimization. Quantile regression and Gaussian copula are likely too data-heavy, but the structure "generate tide-demand scenarios, then optimize route structure and frequency" is directly useful.

Q3-3 is useful for operational stability after route design. It suggests headway, waiting time, travel time, and bus bunching as validation metrics. Holding or centralized pulsing can become simple dispatch rules if multiple shuttles operate on the same loop.

Q3-4 strengthens the hub-shuttle option. It shows that hub-and-shuttle networks can trade off transit time and cost, and that Benders decomposition can solve large MIP formulations. For this contest, the formulation idea is useful; full Benders implementation is probably unnecessary unless the network becomes large.

Q3-5 gives a lightweight stop-location and route-planning path: cluster demand points by Mean Shift, then route with Ant Colony. The 350 m maximum access distance is a useful precedent but should be adapted to campus scale and the 100 m bicycle-parking radius from STD-1.

Q3-6 is a review, useful for method taxonomy. It confirms that transit network design should explicitly state objectives, constraints, topology decision variables, and modeling approach. This should guide `method-selector` structure.

Q3-7 introduces an equity/access objective with cost and transit-time bounds. For campus shuttle design, this can translate into fairness across dormitory/teaching/dining zones, ensuring no major group is poorly served while costs and travel times remain bounded.

## Transferable Method Cues by Subquestion

### Q1: Road-Network Diversion and Human-Vehicle Mixed Flow

Recommended method cues:
- Build a campus graph with nodes for gates, dorms, restaurants, teaching buildings, and intersections; edges store length, width, direction, allowed modes, and capacity/conflict parameters.
- Use Q1-4 for campus network simulation and bottleneck identification.
- Use Q1-2 for mixed-flow conflict scoring: speed limit, sidewalk/non-motorized width, pedestrian intrusion, and TTC-inspired conflict index.
- Use Q1-1 to define a pedestrian-vehicle delay trade-off objective when evaluating single-direction, time-window restriction, and separation schemes.
- Use Q1-3 only as a minor behavioral warning: route information and crowd following can influence local congestion.
- Use STD-1 to enforce slow-traffic width constraints and to justify traffic-calming measures.

Possible Q1 candidate families for `method-selector`:
- Graph assignment plus before-after scenario simulation.
- Mixed-flow cellular-automata-inspired bottleneck conflict score.
- Multi-objective traffic organization model minimizing weighted travel time, conflict risk, and main-road saturation.

Avoid:
- Pure shortest path without capacity/conflict terms.
- Full microscopic CA for the entire campus if time is limited.
- Using evacuation dynamics as the main routine-traffic model.

### Q2: Electric-Bike / Non-Motorized Parking Capacity

Recommended method cues:
- Start with legal and physical feasibility: remove fire lanes, turning areas, rescue-operation areas, and insufficient-width road segments using STD-2.
- Apply STD-1 parking service radius and slow-traffic width constraints.
- Compute physical slot capacity by effective area, vehicle footprint, spacing, aisle width, and no-parking geometry.
- Use Q2-1 walking distance and facility attributes as demand-attraction factors for assigning parking demand to zones.
- Use Q2-2 for capacity allocation across zones under demand and service objectives.
- Use Q2-3 for site quality scoring after feasibility screening.
- Use Q2-4 to define crowding/hotspot classes for parking pressure.
- Use Q2-5 only as high-level multi-objective dispatch/supply-demand balance inspiration.

Possible Q2 candidate families for `method-selector`:
- Hard-constraint physical capacity model plus zone allocation.
- Capacity plus site-quality evaluation model.
- Hotspot pressure model combining demand scenarios and capacity ratios.

Avoid:
- Raw total area divided by electric-bike footprint as final answer.
- RL dispatching as the main Q2 method unless the team can justify synthetic dynamic demand and implementation burden.
- Treating fire-lane violation as a soft trade-off.

### Q3: Shuttle Route, Station Location, Fleet Size, and Timetable

Recommended method cues:
- Use Q3-1 and Q3-4 to define a hub-and-spoke or loop-plus-branch candidate design.
- Use Q3-5 to cluster demand nodes into candidate stops, then route through selected stops.
- Use Q3-2 to generate tide-demand scenarios by time period before optimizing routes/frequency.
- Use Q3-3 to validate headway stability, average waiting time, and bus bunching risk.
- Use Q3-6 to ensure the model states objectives, constraints, and decision variables explicitly.
- Use Q3-7 to add fairness: dormitories, teaching buildings, and dining areas should all receive acceptable access, not just the largest-flow OD pairs.

Possible Q3 candidate families for `method-selector`:
- Set-covering/location-allocation for station selection plus shortest-loop/route optimization.
- Hub-and-spoke MIP simplified to candidate routes and stop assignment.
- Mean Shift demand clustering plus Ant Colony or heuristic route construction.
- Scenario-based timetable model using route cycle time, vehicle capacity, headway, and operating cost.

Avoid:
- Optimizing route shape without station selection, fleet size, and timetable.
- Full Benders decomposition unless the network scale makes a normal MIP or heuristic infeasible.
- Heavy stochastic demand prediction when only assumed demand scenarios exist.

### Q4: Management Recommendation

Q4 should not introduce a new literature-driven model. Use the Q1-Q3 final results and cite only the standards/method families needed for credibility. Every capacity, efficiency, fleet-size, and cost claim must trace to frozen upstream numbers.

## Useful Variables, Constraints, and Validation Ideas

| Subquestion | Variables and parameters | Validation / evaluation ideas |
|-------------|--------------------------|-------------------------------|
| Q1 | link length, link width, direction, mode allowance, OD demand, peak coefficient, speed limit, sidewalk width, non-motorized-lane width, conflict index | average OD travel time, specified OD travel time, max link saturation, conflict-score reduction, main-road load reduction, before-after improvement rate |
| Q2 | effective parking area, fire-lane exclusion, turning radius, vehicle footprint, spacing, aisle width, walking distance, service radius, site score, local demand | legal feasibility, capacity sensitivity, coverage within service radius, zone overload ratio, number of bikes over/under capacity |
| Q3 | candidate stop coordinates, service radius, route length, route cycle time, vehicle capacity, fleet size, headway, period demand, operating cost, equity/access score | coverage rate, maximum walking distance, average waiting time, load factor, required vehicles, operating cost, headway stability, scenario robustness |
| Q4 | Q1 efficiency gain, Q2 capacity, Q3 route/fleet/timetable, policy priority | traceability to final result analysis, no unsupported new numbers, plain-language clarity |

## Methods That Should Not Be Copied Blindly

- Full multi-grid CA over the entire campus road network may be too complex; a link-level conflict score may be more contest-friendly.
- Full mixed-logit bicycle parking demand estimation requires surveys and count data not present in the workspace.
- Multi-objective reinforcement learning for bicycle dispatching is excessive for estimating campus capacity.
- Benders decomposition is useful as theory support, but a simplified MIP or heuristic route set is likely enough for a campus-scale contest model.
- Quantile regression and Gaussian copula demand prediction require historical movement data; use scenario generation unless real data are added.
- Equity optimization should be a constraint or secondary metric unless the user wants Q3 to prioritize fairness as a main objective.

## Missing Evidence and Open Questions

- Official full texts of GB/T 51439 and GB 50016 are still not present, only local summaries.
- Campus road widths, node coordinates, candidate stop coordinates, and fire-lane boundaries are still missing.
- Actual OD flows are missing; demand must be estimated from population, building function, class schedule, and peak-period assumptions.
- The Q1 efficiency metric must be fixed before method candidates can be validated.
- Q3 coverage radius, maximum waiting time, and maximum walking distance thresholds must be chosen.
- Q2 must define whether "maximum non-motorized capacity" includes only electric bikes or also shared bicycles/private bicycles.

## Handoff to Method Selector

Recommended next skill: `method-selector`.

Inputs:
- `workspace/problem/problem-parser/problem_parse.json`
- `workspace/problem/problem-classifier/problem_classification.json`
- `workspace/papers/related_paper_analysis.md`
- All source materials under `workspace/papers/`

Priorities for `method-selector`:
- Q1: compare graph assignment + scenario simulation, mixed-flow conflict scoring, and multi-objective traffic organization.
- Q2: compare hard-constraint physical capacity, capacity allocation plus site scoring, and hotspot pressure evaluation.
- Q3: compare location-allocation plus route heuristic, simplified hub-and-spoke MIP, and scenario-based timetable optimization.
- Q4: keep blocked until Q1-Q3 final result analysis and solution packages exist.
