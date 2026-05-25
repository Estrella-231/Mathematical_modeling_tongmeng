# Q3 Method Iteration Log

| Time | Decision | Reason |
|------|----------|--------|
| 2026-05-24 22:39:11 +08:00 | Drafted three candidates: set-cover loop, timetable/fleet sizing, hub/branch optimization. | Q3 needs route, stops, fleet, and timetable rather than a route-only model. |
| 2026-05-24 22:39:11 +08:00 | Rejected route-only loop, full Benders, heavy stochastic prediction, and ACO as main method. | They either miss required outputs or add unjustified complexity. |
| 2026-05-24 22:39:11 +08:00 | PoC validation blocked. | Cleaned stop candidates, network graph, route cycle data, and demand scenarios do not exist yet. |
| 2026-05-25 14:06:39 +08:00 | Ran Q3 PoCs for M1-M3. | M1 selected 5 stops with 0.522 demand coverage; M2 originally produced an invalid fleet-size artifact from uncalibrated demand aggregation; M3 reached 14/14 stops from hub. |
| 2026-05-25 14:25:00 +08:00 | Corrected Q3 M2 PoC output semantics. | Fleet sizing is now blocked unless an explicit shuttle capture rate or calibrated shuttle-demand scenario exists; raw peak OD pressure is no longer treated as shuttle boardings. |
