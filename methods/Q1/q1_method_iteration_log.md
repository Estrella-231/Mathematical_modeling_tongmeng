# Q1 Method Iteration Log

| Time | Decision | Reason |
|------|----------|--------|
| 2026-05-24 22:39:11 +08:00 | Drafted three candidates: graph assignment, conflict score, multi-objective organization. | Literature and classification point to graph-routing plus optimization, with mixed-flow conflict as validation. |
| 2026-05-24 22:39:11 +08:00 | Rejected full-campus CA, pure shortest path, and black-box prediction. | Either too data-heavy, too weak for mixed traffic, or insufficiently interpretable. |
| 2026-05-24 22:39:11 +08:00 | PoC validation blocked. | Cleaned road graph, OD demand, and intervention matrix do not exist yet. |
| 2026-05-25 14:06:39 +08:00 | Ran Q1 PoCs for M1-M3. | M1 reachable 144/144 OD paths; M2 total conflict 4884.4; M3 objective gain 2.37%. |
