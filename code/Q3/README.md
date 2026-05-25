# Q3 Python Round1

Implements Q3 shuttle stop, route, and timetable planning.

## Run

From project root:

```bash
python code/Q3/run_all.py
```

## Scripts

| Script | Method |
|---|---|
| `q3_m1_stop_loop.py` | Set-cover stop selection and draft loop route |
| `q3_m2_timetable_fleet.py` | Timetable and fleet sizing guard |
| `q3_m3_hub_spoke.py` | Hub-spoke backup screening |

## Inputs

- `workspace/data/data_clean/candidate_stops.csv`
- `workspace/data/data_clean/building_demand.csv`
- `workspace/data/data_clean/network_nodes.csv`
- `workspace/data/data_clean/road_edges.csv`
- `workspace/data/data_clean/shuttle_params.csv`
- `workspace/data/data_clean/od_demand_scenarios.csv`

## Outputs

All outputs are under `results/Q3/experiments/round1/`.

Known warning: Q3 M2 does not compute a final fleet size unless a shuttle capture rate or calibrated boarding demand exists.
