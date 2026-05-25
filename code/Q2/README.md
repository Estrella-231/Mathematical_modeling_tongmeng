# Q2 Python Round1

Implements Q2 electric-bike and non-motorized parking capacity analysis.

## Run

From project root:

```bash
python code/Q2/run_all.py
```

## Scripts

| Script | Method |
|---|---|
| `q2_m1_spatial_capacity.py` | Hard-constraint spatial capacity |
| `q2_m2_capacity_allocation.py` | Capacity allocation using nearest-building proxy |
| `q2_m3_hotspot_pressure.py` | Parking hotspot pressure and zone grading |

## Inputs

- `workspace/data/data_clean/parking_zones.csv`
- `workspace/data/data_clean/building_demand.csv`

## Outputs

All outputs are under `results/Q2/experiments/round1/`.

Known warning: pending parking zones are draft capacity only; confirmed capacity must be reported separately.
