# Q1 Python Round1

Implements Q1 road network diversion and mixed-traffic analysis.

## Run

From project root:

```bash
python code/Q1/run_all.py
```

## Scripts

| Script | Method |
|---|---|
| `q1_m1_graph_assignment.py` | Link-cost graph assignment baseline |
| `q1_m2_conflict_score.py` | Mixed-flow conflict scoring validation |
| `q1_m3_traffic_org.py` | Draft multi-objective traffic organization scenario |

## Inputs

- `workspace/data/data_clean/network_nodes.csv`
- `workspace/data/data_clean/road_edges.csv`
- `workspace/data/data_clean/od_demand_scenarios.csv`

## Outputs

All outputs are under `results/Q1/experiments/round1/`.

Known warning: road lengths and widths are map-scale assumptions, so final interpretation requires geometry sensitivity.
