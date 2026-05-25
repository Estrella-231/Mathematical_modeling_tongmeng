# Q2 Python Code Review

> **Status**: passed_with_warnings  
> **Reviewer**: python-code-reviewer  
> **Date**: 2026-05-25 14:50:00 +08:00  
> **Scripts reviewed**: `code/Q2/q2_m1_spatial_capacity.py`, `code/Q2/q2_m2_capacity_allocation.py`, `code/Q2/q2_m3_hotspot_pressure.py`, `code/Q2/run_all.py`, shared helpers under `code/common/`

## Pass Items (>=5 REQUIRED - concrete, file:line cited)

1. PASS `code/Q2/q2_m1_spatial_capacity.py:24` reads `parking_zones.csv` from cleaned data with the required zone, effective-area, and fire-lane fields.
2. PASS `code/Q2/q2_m1_spatial_capacity.py:26-31` excludes `no_parking` zones from usable capacity and labels confirmed/pending/excluded capacity status.
3. PASS `code/Q2/q2_m1_spatial_capacity.py:34-42` computes compact, baseline, and conservative capacity sensitivity, preserving the method plan's footprint sensitivity requirement.
4. PASS `code/Q2/q2_m1_spatial_capacity.py:46-48` saves zone capacity, capacity sensitivity, and capacity figures under the required round1 structure.
5. PASS `code/Q2/q2_m2_capacity_allocation.py:31-48` sets local demand to zero for `no_parking` records and marks them as excluded, preventing false pressure from forbidden parking zones.
6. PASS `code/Q2/q2_m2_capacity_allocation.py:52-55` saves allocation and overload tables/figures, so Q2 M2 outputs are traceable.
7. PASS `code/Q2/q2_m3_hotspot_pressure.py:35-36` filters excluded no-parking records before hotspot ranking; the previous false extreme pressure issue is not present in reviewed code.
8. PASS `code/Q2/q2_m3_hotspot_pressure.py:43-47` saves hotspot pressure and zone-grade outputs under `results/Q2/experiments/round1/`.
9. PASS `code/Q2/run_all.py:26-33` writes Q2 `run_summary.json` with clean-data inputs and confirmed/draft capacity comparison.
10. PASS Fresh verification ran `python code/Q2/run_all.py`; `results/Q2/experiments/round1/run_summary.json` reports M1-M3 as `success_with_warning`.

## Failed / Repaired Items

| # | File:line | Issue | Action taken | Status |
|---|---|---|---|---|
| 1 | none | No Q2 runtime, path, or artifact-generation failures found during this review. | No code change made by reviewer. | passed |

## Remaining Risks

- `code/Q2/q2_m1_spatial_capacity.py:16` uses baseline slot area `2.4 m2/bike`; final capacity should still report sensitivity bands.
- `code/Q2/q2_m2_capacity_allocation.py:26-29` uses nearest-building demand proxy because no full zone-building distance matrix exists.
- `code/Q2/q2_m3_hotspot_pressure.py:19-26` uses threshold grades that are suitable for screening, not observed parking categories.
- Parking zones marked `pending_confirm` remain draft capacity and should not be presented as confirmed management capacity.

## Run Instructions

```bash
python code/Q2/run_all.py
```

## Expected Outputs

- `results/Q2/experiments/round1/tables/m1_zone_capacity.csv`
- `results/Q2/experiments/round1/tables/m1_capacity_sensitivity.csv`
- `results/Q2/experiments/round1/tables/m2_capacity_allocation.csv`
- `results/Q2/experiments/round1/tables/m3_zone_grade.csv`
- `results/Q2/experiments/round1/figures/*.png`
- `results/Q2/experiments/round1/run_summary.json`

## Recommended Next Skill

- `robustness-checker`
