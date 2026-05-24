# Q3 Method Iteration Log

| Time | Decision | Reason |
|------|----------|--------|
| 2026-05-24 22:39:11 +08:00 | Drafted three candidates: set-cover loop, timetable/fleet sizing, hub/branch optimization. | Q3 needs route, stops, fleet, and timetable rather than a route-only model. |
| 2026-05-24 22:39:11 +08:00 | Rejected route-only loop, full Benders, heavy stochastic prediction, and ACO as main method. | They either miss required outputs or add unjustified complexity. |
| 2026-05-24 22:39:11 +08:00 | PoC validation blocked. | Cleaned stop candidates, network graph, route cycle data, and demand scenarios do not exist yet. |

