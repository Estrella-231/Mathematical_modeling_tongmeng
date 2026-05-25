# Q2 Experiment Report - Round 1

## 1. Execution Summary

- **Methods run**: M1 hard-constraint spatial capacity; M2 capacity allocation/service-radius proxy; M3 hotspot pressure grading.
- **Execution record**: `results/Q2/experiments/round1/run_summary.json`
- **Input data used**: `parking_zones.csv`, `building_demand.csv`.
- **Overall status**: usable for capacity-band and hotspot-screening analysis with parking-zone confirmation warnings.

The round produced 6 result tables, 6 figures, 3 metrics files, 3 logs, and a run summary.

## 2. Per-Method Results

### Method M1: Hard-Constraint Spatial Capacity  [CHOSEN]

- **Key outputs**: baseline slot area is `2.4 m2/bike`; confirmed capacity is `3009`; draft capacity including pending zones is `4325`; 2 zones are excluded as no-parking; 7 zones remain pending.
- **Metrics**: M1 is the main Q2 capacity method because every capacity number traces to effective area and fire-lane status.
- **Figures generated**:
  - `figures/m1_capacity_by_zone.png`: shows zone-level baseline capacity; useful for identifying capacity-dominant areas.
  - `figures/m1_capacity_sensitivity.png`: shows how draft capacity changes under different per-bike area assumptions.
- **Tables generated**:
  - `tables/m1_zone_capacity.csv`: capacity by zone with `confirmed`, `pending_confirm`, and `no_parking` labels.
  - `tables/m1_capacity_sensitivity.csv`: compact/baseline/conservative capacity scenarios.
- **Verdict**: `[CHOSEN]`
- **Reason**: It directly answers the carrying-capacity question while respecting safety exclusions.

### Method M2: Capacity Allocation + Service-Radius Proxy  [BACKUP]

- **Key outputs**: served demand proxy `3740.0`; local demand proxy `10495.0`; coverage ratio `0.3564`; allocation is explicitly proxy-based.
- **Metrics**: M2 reveals the gap between local proxy demand and legal/managed supply, but it relies on nearest-building allocation rather than a full distance matrix.
- **Figures generated**:
  - `figures/m2_supply_demand.png`: shows served demand proxy by zone.
  - `figures/m2_overload_ratio.png`: shows where proxy demand exceeds zone capacity.
- **Tables generated**:
  - `tables/m2_capacity_allocation.csv`: zone-level capacity, local demand proxy, served demand, and unmet demand.
  - `tables/m2_zone_overload.csv`: overload ratio by usable zone; no-parking zones are excluded from false hotspot ranking.
- **Verdict**: `[BACKUP]`
- **Reason**: Useful for interpreting local shortage, but not strong enough to be the sole Q2 method without a distance matrix or observed parking demand.

### Method M3: Hotspot Pressure Evaluation  [BACKUP]

- **Key outputs**: overloaded zone count `8`; maximum pressure ratio `9.6154`; top hotspot `PZ004`.
- **Metrics**: M3 is useful for management prioritization, especially because no-parking zones are excluded before ranking.
- **Figures generated**:
  - `figures/m3_pressure_distribution.png`: displays zone pressure ratios.
  - `figures/m3_hotspot_grade.png`: summarizes overloaded/tight/balanced/spare zone counts.
- **Tables generated**:
  - `tables/m3_hotspot_pressure.csv`: full pressure table after excluding no-parking zones.
  - `tables/m3_zone_grade.csv`: management-grade table; top pressure zones include `PZ004`, `PZ006`, `PZ003`, `PZ008`, and `PZ009`.
- **Verdict**: `[BACKUP]`
- **Reason**: Strong for hotspot communication, but pressure values depend on proxy demand and should not be interpreted as observed parking counts.

## 3. Cross-Method Comparison

| Criterion | M1 Spatial Capacity | M2 Allocation Proxy | M3 Hotspot Grading | Best |
|-----------|---------------------|---------------------|--------------------|------|
| Answers "maximum managed capacity" | yes | no | no | M1 |
| Separates confirmed and draft capacity | yes | inherits M1 | inherits M1 | M1 |
| Shows local shortage | limited | yes | yes | M2/M3 |
| Suitable for management map/table | medium | medium | high | M3 |
| Main limitation | pending zone confirmation | proxy allocation | proxy pressure thresholds | M1 safest |

## 4. Overall Assessment

- **Round verdict**: proceed with caution.
- **Recommended retained route**: M1 as final capacity calculation; M3 as hotspot-priority explanation; M2 as a backup allocation proxy.
- **Reason**: M1 gives the safest capacity answer; M2/M3 explain where the capacity problem is spatially concentrated.
- **No methods rejected**: no outputs are archived in this round.

## 5. Paper-Ready Materials

- **Can use now**:
  - Claim: "Confirmed capacity is `3009`, draft capacity including pending zones is `4325` under the baseline footprint assumption" with a clear warning that draft capacity is not confirmed.
  - Figure: `figures/m1_capacity_by_zone.png` for zone capacity distribution.
  - Table: `tables/m1_capacity_sensitivity.csv` for capacity-band reporting.
  - Claim: "`PZ004` is the highest-pressure proxy hotspot" supported by `m3_zone_grade.csv` and robustness threshold sensitivity.
- **Needs improvement**:
  - Parking-zone map overlay still needs visual polish and field/manual confirmation.
  - M2 allocation needs a real distance matrix before precise service-radius claims.
- **Not yet supported**:
  - Any single exact campus capacity without a sensitivity band.
  - Any claim that pending zones are legally confirmed.
  - Any observed parking-demand claim.

## 6. Recommended Next Step

- **Next action**: use `figure-table-planner` to choose capacity-band, zone capacity, and hotspot figures/tables.
- **Then**: use `final-method-explainer` to lock M1 as Q2's main method and M3 as supporting hotspot analysis.
