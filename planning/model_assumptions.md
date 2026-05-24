# Global Model Assumptions

> Last updated: 2026-05-24 22:37:10 +08:00  
> Status: PRELIMINARY - final lock is blocked until method candidate pools exist.

## Basis

This assumption table is built from:

| Input | Path | Status |
|-------|------|--------|
| Problem parse | `workspace/problem/problem-parser/problem_parse.json` | Available |
| Problem classification | `workspace/problem/problem-classifier/problem_classification.json` | Available |
| Related paper analysis | `workspace/papers/related_paper_analysis.md` | Available |
| Global symbol table | `planning/symbol_table.md` | Preliminary |
| Method candidates | `methods/Qx/qx_method_candidates.md` | Missing |

## Current Blocker

The `model-assumptions-builder` workflow requires validated candidate method pools before finalizing method-specific assumptions. The following files are missing:

| Subquestion | Required file | Current status |
|-------------|---------------|----------------|
| Q1 | `methods/Q1/q1_method_candidates.md` | Missing |
| Q2 | `methods/Q2/q2_method_candidates.md` | Missing |
| Q3 | `methods/Q3/q3_method_candidates.md` | Missing |
| Q4 | `methods/Q4/q4_method_candidates.md` | Missing |

Therefore, the assumptions below are a controlled preliminary baseline. They can support method selection and data preparation, but they should not be treated as the final locked assumption set for paper writing.

## Assumption Taxonomy

| Type | Meaning | Allowed use before method selection |
|------|---------|-------------------------------------|
| Necessary assumption | Required for the problem to be mathematically modelable from available map, population, and reference data. | Can be used as baseline constraints. |
| Simplifying assumption | Reduces modeling difficulty while preserving the main decision logic. | Can be used provisionally; must be tested by sensitivity analysis when possible. |
| Method-specific assumption | Depends on the final selected algorithm or model. | Not finalized yet. |

## Global Assumptions

### Necessary Assumptions

| ID | Assumption | Source / rationale | Risk if false |
|----|------------|--------------------|---------------|
| G-N1 | The campus micro-traffic system can be abstracted as a network of nodes, links, zones, OD pairs, and service points. | Q1 and Q3 both require route, congestion, and service design decisions. | Route optimization and capacity calculations lose physical meaning. |
| G-N2 | Morning, noon, afternoon, and evening peak periods are the main stress scenarios for governance design. | The problem emphasizes commuting, class transition, dining, and return flows. | Results may miss the periods that determine actual congestion and parking pressure. |
| G-N3 | Public map, screenshots, population information, and defensible field-style estimates are acceptable data sources when direct survey data are unavailable. | The task asks for comprehensive governance and optimization rather than exact engineering design. | Numerical conclusions may be over-precise; uncertainty must be reported. |
| G-N4 | Fire-lane and emergency-access requirements are hard constraints, not soft penalties. | Standard summaries include fire-lane width, turning radius, and return-area constraints. | Parking and route schemes may be infeasible or unsafe. |
| G-N5 | Q4 recommendations must be traceable to Q1-Q3 model outputs and constraints. | Q4 is a policy synthesis task depending on upstream results. | The final proposal becomes narrative rather than evidence-based. |

### Simplifying Assumptions

| ID | Assumption | Purpose | Validation / mitigation |
|----|------------|---------|-------------------------|
| G-S1 | Demand within each peak period can be represented by an average or scenario value. | Enables static or scenario-based optimization. | Test low, medium, and high demand scenarios. |
| G-S2 | Walking, e-bike, shuttle, and management costs can be represented by typical values or calibrated proxies. | Avoids unavailable individual-level behavioral data. | Run sensitivity analysis on speed, capacity, and cost coefficients. |
| G-S3 | Weather, special events, temporary construction, and rare incidents are excluded from the baseline model. | Keeps the model focused on routine campus governance. | Mention as boundary condition in final report. |
| G-S4 | Building functions, population density, and class/dining schedules are sufficient proxies for OD demand. | Supports demand estimation without survey records. | Compare demand allocation against visible campus layout and common travel logic. |
| G-S5 | Governance measures are implemented consistently after adoption. | Allows before/after comparison of traffic organization and parking management. | Treat compliance as a scenario parameter if needed. |

## Q1 Road Network Diversion And Mixed Traffic

### Necessary Assumptions

| ID | Assumption | Role in model | Risk if false |
|----|------------|---------------|---------------|
| Q1-N1 | The extracted campus road network contains the main feasible routes between major origin-destination pairs, especially around buildings 25 and 16. | Defines the graph for routing, assignment, and diversion. | Congestion transfer and route recommendations may be wrong. |
| Q1-N2 | Link length, width, direction, and passability can be represented by measurable or estimated edge attributes. | Supports capacity, travel time, and safety scoring. | Link cost and bottleneck identification become unreliable. |
| Q1-N3 | Peak link demand can be approximated by assigning OD demand to one or several reasonable routes. | Enables comparison of current and optimized traffic organization. | Flow distribution may deviate from actual user behavior. |
| Q1-N4 | Mixed pedestrian/e-bike conflicts can be summarized by a link or node conflict index. | Connects literature on mixed-flow and cellular-automata models to a tractable contest model. | Safety effects may be underrepresented. |

### Simplifying Assumptions

| ID | Assumption | Purpose | Validation / mitigation |
|----|------------|---------|-------------------------|
| Q1-S1 | Full microscopic simulation is not required for the baseline; link-level cost and conflict scoring can capture the main governance effect. | Keeps Q1 executable with limited data. | Compare with at least one simple scenario or stress test. |
| Q1-S2 | Users respond to route organization through changed route choice or reduced conflict, not through complex learning dynamics. | Simplifies behavior response. | Report as a limitation and test conservative effect sizes. |
| Q1-S3 | Signal, separation, one-way, and diversion measures are treated as configurable link attributes. | Allows unified before/after calculation. | Final method selection must define exact decision variables. |

## Q2 Electric-Bike Parking Capacity

### Necessary Assumptions

| ID | Assumption | Role in model | Risk if false |
|----|------------|---------------|---------------|
| Q2-N1 | Effective parking area can be identified by excluding fire lanes, emergency spaces, entrances, narrow passages, and clearly unsuitable land. | Defines legal and usable capacity. | Capacity may violate safety constraints. |
| Q2-N2 | A standard electric-bike footprint plus maneuvering space can approximate per-bike parking demand. | Converts area into capacity. | Capacity may be systematically over- or underestimated. |
| Q2-N3 | Parking service radius and building proximity are meaningful demand allocation rules. | Connects parking zones to user demand. | Users may ignore assigned areas, causing spillover. |
| Q2-N4 | Carrying capacity means managed legal capacity under governance, not the maximum physically stackable number of bikes. | Aligns results with governance and safety. | Results may encourage unsafe overcrowding. |

### Simplifying Assumptions

| ID | Assumption | Purpose | Validation / mitigation |
|----|------------|---------|-------------------------|
| Q2-S1 | Bike types are represented by one standard electric-bike footprint unless data later support multiple classes. | Avoids unnecessary geometric detail. | Sensitivity test on footprint and spacing. |
| Q2-S2 | Parking demand can be distributed by nearby building population, function, and peak period. | Enables demand estimation from available data. | Compare hotspot ranking with campus layout intuition. |
| Q2-S3 | Compliance with designated parking is high after signage, barriers, and enforcement. | Allows capacity allocation to affect actual congestion. | Include low-compliance scenario if Q2 becomes central. |
| Q2-S4 | Short-duration illegal stops are excluded from baseline capacity, but may be discussed in management recommendations. | Separates capacity design from enforcement behavior. | Mention in Q4 governance measures. |

## Q3 Shuttle Route, Stop, And Scheduling Design

### Necessary Assumptions

| ID | Assumption | Role in model | Risk if false |
|----|------------|---------------|---------------|
| Q3-N1 | Candidate shuttle stops can be selected from campus network nodes or nearby feasible curb/space points. | Defines stop-location decision set. | Stop placement may be physically impossible. |
| Q3-N2 | Shuttle demand can be represented by peak-period OD or zone-to-zone scenarios. | Supports route and frequency design. | Timetable and capacity may miss directional tidal flows. |
| Q3-N3 | Vehicle capacity, speed, dwell time, and cycle time can approximate shuttle operation. | Links route design to headway, waiting time, and fleet size. | Service level estimates may be inaccurate. |
| Q3-N4 | Shuttle routes must respect road passability, safety, and emergency-access constraints inherited from Q1 and Q2. | Prevents infeasible vehicle circulation. | Proposed route may conflict with campus safety requirements. |

### Simplifying Assumptions

| ID | Assumption | Purpose | Validation / mitigation |
|----|------------|---------|-------------------------|
| Q3-S1 | Waiting time can be approximated by deterministic headway or half-headway in the baseline. | Keeps scheduling transparent. | If needed, add a simple simulation for bunching or demand peaks. |
| Q3-S2 | Demand-responsive operation is approximated by scenario-based fixed service plans rather than real-time dynamic routing. | Fits contest implementation time and data limits. | Discuss dynamic dispatch as an extension. |
| Q3-S3 | Operating cost can be represented as linear in route length, service time, fleet size, or vehicle-kilometers. | Enables optimization trade-off. | Sensitivity test cost weights. |
| Q3-S4 | Equity can be represented by coverage, maximum walking distance, or zone service balance if the selected method needs it. | Keeps fairness measurable. | Final method selection must choose the exact equity metric. |

## Q4 Governance Recommendation

### Necessary Assumptions

| ID | Assumption | Role in final answer | Risk if false |
|----|------------|----------------------|---------------|
| Q4-N1 | Q4 does not introduce independent numerical conclusions; it synthesizes Q1-Q3 outputs and constraints. | Maintains traceability. | Recommendations may become unsupported. |
| Q4-N2 | Safety, efficiency, accessibility, and low-carbon governance are accepted evaluation dimensions. | Structures the final policy package. | Recommendations may not match contest evaluation expectations. |
| Q4-N3 | Short-, medium-, and long-term measures can be staged without changing the core campus network. | Enables implementable governance plan. | Implementation advice may be too abstract. |

### Simplifying Assumptions

| ID | Assumption | Purpose | Validation / mitigation |
|----|------------|---------|-------------------------|
| Q4-S1 | Stakeholder acceptance is represented qualitatively unless survey data become available. | Avoids invented survey statistics. | State clearly and avoid unsupported percentages. |
| Q4-S2 | Management costs are compared relatively unless actual budget data are provided. | Keeps recommendations feasible without fake cost data. | Use rank or level descriptions instead of precise amounts. |

## Cross-Subquestion Dependencies

| Dependency | Meaning | Must stay consistent with |
|------------|---------|--------------------------|
| Q1 -> Q2 | Road width, passability, conflict points, and fire-lane constraints define where parking is not allowed. | `planning/symbol_table.md`, Q2 capacity model |
| Q1 -> Q3 | Network links and bottlenecks determine feasible shuttle routes and stop access. | Q3 route/stop candidate set |
| Q2 -> Q3 | Parking capacity and restriction intensity may change residual shuttle demand. | Q3 demand scenarios |
| Q1-Q3 -> Q4 | Final recommendations must cite upstream metrics rather than new claims. | Final method explanations and result reports |

## Assumptions Requiring Validation

| ID | Validation item | Suggested check |
|----|-----------------|-----------------|
| V1 | Network abstraction quality | Compare extracted nodes/links against map image and major buildings. |
| V2 | Link width and passability | Cross-check against visual map, campus road hierarchy, and standard constraints. |
| V3 | Fire-lane exclusion | Ensure every parking candidate respects `STD_GB50016_消防车道关键条文摘要.md`. |
| V4 | Parking footprint and spacing | Sensitivity test with compact, baseline, and conservative footprints. |
| V5 | Peak demand scenarios | Use low, medium, high demand multipliers for Q1-Q3. |
| V6 | Shuttle headway and fleet requirement | Check cycle time, dwell time, and vehicle count under peak demand. |
| V7 | Governance compliance | Test at least one conservative compliance/effectiveness scenario if time permits. |

## Conflict Log

| Potential conflict | Current status | Resolution needed after method selection |
|--------------------|----------------|------------------------------------------|
| Full microscopic mixed-flow simulation vs. link-level scoring | Not resolved | `method-selector` should decide whether Q1 needs simulation or tractable graph scoring. |
| Parking restriction reducing convenience vs. shuttle service demand | Not resolved | Q2 and Q3 demand assumptions must be coupled through scenarios. |
| Shuttle stops improving accessibility but occupying scarce road/curb space | Not resolved | Q3 stop feasibility must respect Q1/Q2 spatial constraints. |
| Quantitative final recommendations without real survey data | Controlled risk | Q4 must report uncertainty and avoid unsupported exact claims. |

## Finalization Checklist

Before marking this artifact as final:

| Check | Status |
|-------|--------|
| Q1 candidate method file exists | Pending |
| Q2 candidate method file exists | Pending |
| Q3 candidate method file exists | Pending |
| Q4 candidate method or synthesis rule exists | Pending |
| Method-specific assumptions added | Pending |
| Contradictory assumptions removed or resolved | Pending |
| Sensitivity/robustness hooks linked to assumptions | Pending |
| Symbol table references synchronized | Pending |

## Recommended Next Action

Run `method-selector` for Q1-Q3 to create candidate method pools. Then rerun `symbol-table-builder` and `model-assumptions-builder` to lock symbols, assumptions, and method-specific validation requirements.

