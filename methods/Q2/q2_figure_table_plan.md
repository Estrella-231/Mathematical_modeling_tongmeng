# Q2 Figure and Table Plan

## 1. Figure Inventory

### Type 3 - Paper Figures (MUST appear in paper)

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status | Caption |
|----|-------|------|-----------------|-----------------|---------------|--------|---------|
| Fig.Q2.1 | Parking capacity by zone | bar chart | Confirmed parking zones provide a lower-bound capacity estimate, while pending zones form a draft expansion scenario. | `results/Q2/experiments/round1/figures/m1_capacity_by_zone.png`; `results/Q2/experiments/round1/tables/m1_zone_capacity.csv` | Results Analysis - Q2 parking capacity | exists; needs paper polish | Caption must distinguish confirmed, pending, and no-parking zones and avoid reporting pending capacity as final. |
| Fig.Q2.2 | Capacity sensitivity to slot footprint | sensitivity line chart | Parking capacity changes materially with per-bike footprint assumptions, so Q2 should report a capacity range. | `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png`; `robustness/Q2/q2_capacity_footprint_sensitivity.csv` | Robustness Analysis | exists; needs paper polish | Caption must state the tested footprint range and report confirmed and draft capacity separately. |
| Fig.Q2.3 | Parking pressure distribution | pressure distribution chart | Several zones remain overloaded under the demand proxy, identifying priority areas for parking governance. | `results/Q2/experiments/round1/figures/m3_pressure_distribution.png`; `results/Q2/experiments/round1/tables/m3_hotspot_pressure.csv`; `results/Q2/experiments/round1/tables/m3_zone_grade.csv` | Results Analysis - Q2 hotspots | exists; needs paper polish | Caption must call the demand input a proxy and highlight hotspot ranking rather than exact unmet demand. |

### Type 2 - Comparison Figures (MAY appear in paper)

| ID | Title | Type | Comparison | Source Artifact | Paper Section (if used) | Status | Caption |
|----|-------|------|------------|-----------------|-------------------------|--------|---------|
| Fig.Q2.C1 | Supply-demand comparison by zone | comparison bar chart | Compares modeled local demand proxy against allocated capacity and indicates where allocation is insufficient. | `results/Q2/experiments/round1/figures/m2_supply_demand.png`; `results/Q2/experiments/round1/tables/m2_capacity_allocation.csv` | Method Selection or Q2 Results | exists; optional paper use | Caption must state that allocation is based on proxy demand and pending-zone assumptions. |
| Fig.Q2.C2 | Overload ratio by zone | comparison bar chart | Compares overload intensity across zones and supports hotspot prioritization. | `results/Q2/experiments/round1/figures/m2_overload_ratio.png`; `results/Q2/experiments/round1/tables/m2_zone_overload.csv` | Q2 Results or Appendix | exists; optional | Caption must avoid treating overload ratios as observed parking counts. |

### Type 1 - Diagnostic Figures (Internal use, NOT for paper)

| ID | Title | Type | Diagnostic Purpose | Source Artifact | Status |
|----|-------|------|--------------------|-----------------|--------|
| Fig.Q2.D1 | Round1 capacity sensitivity diagnostic | diagnostic sensitivity | Check that M1 capacity calculation responds monotonically to area-per-bike assumptions. | `results/Q2/experiments/round1/figures/m1_capacity_sensitivity.png`; `results/Q2/experiments/round1/tables/m1_capacity_sensitivity.csv` | exists |
| Fig.Q2.D2 | Hotspot grade diagnostic | diagnostic bar chart | Inspect grade thresholds and zone classification before writing final priority language. | `results/Q2/experiments/round1/figures/m3_hotspot_grade.png`; `results/Q2/experiments/round1/tables/m3_zone_grade.csv` | exists |

### Type 4 - Appendix Figures (Reference from main text)

| ID | Title | Type | Claim Supported | Source Artifact | Status |
|----|-------|------|-----------------|-----------------|--------|
| Fig.Q2.A1 | Pressure-threshold sensitivity | appendix sensitivity | Hotspot counts remain stable across tested overload thresholds in the current proxy model. | `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png`; `robustness/Q2/q2_pressure_threshold_sensitivity.csv` | exists; appendix candidate |

## 2. Table Inventory

| ID | Title | Type | Claim Supported | Source Artifact | Paper Section | Status |
|----|-------|------|-----------------|-----------------|---------------|--------|
| Table Q2.1 | Zone parking capacity and status | model_result_table | Confirmed and pending zones must be separated when reporting capacity. | `results/Q2/experiments/round1/tables/m1_zone_capacity.csv` | Results Analysis - Q2 | exists |
| Table Q2.2 | Capacity range under slot-footprint assumptions | sensitivity_table | The robust Q2 conclusion is a capacity interval rather than one fixed capacity number. | `robustness/Q2/q2_capacity_footprint_sensitivity.csv` | Robustness Analysis | exists |
| Table Q2.3 | Top parking hotspot zones | model_result_table | The priority parking governance zones are identified by pressure ratio and grade. | `results/Q2/experiments/round1/tables/m3_zone_grade.csv`; `results/Q2/experiments/round1/tables/m3_hotspot_pressure.csv` | Results Analysis - Q2 | exists |
| Table Q2.A1 | Threshold sensitivity of hotspot count | sensitivity_table | Hotspot classification should be checked against threshold selection. | `robustness/Q2/q2_pressure_threshold_sensitivity.csv` | Appendix | exists |

## 3. Existing vs Planned Summary

- Existing figures: 7 total (Type 1: 2, Type 2: 2, Type 3: 3, Type 4: 1).
- Planned figures: 3 paper-polished copies under `paper/figures/` (Type 3: 3).
- Existing tables: 4 planned tables listed above.
- Planned tables: paper-ready excerpts from existing CSV outputs; no new numerical data required.

## 4. Missing Artifacts

| Artifact | Type | Reason Needed | Blocking? |
|----------|------|---------------|-----------|
| `paper/figures/q2_capacity_by_zone.png` | Type 3 | Publication-quality capacity figure. | Yes for final paper, not for planning |
| `paper/figures/q2_capacity_footprint_sensitivity.png` | Type 3 | Publication-quality robustness figure. | Yes for final paper, not for planning |
| `paper/figures/q2_parking_pressure_distribution.png` | Type 3 | Publication-quality hotspot figure. | Yes for final paper, not for planning |
| Field-confirmed parking zone boundaries and no-parking labels | source data | Needed before converting draft capacity to final capacity. | Yes for final claims |

## 5. Visual Risks

- Seven parking zones are pending and two are no-parking zones; captions must not merge them into a single final capacity.
- Hotspot demand is proxy-based and should be framed as a prioritization signal, not observed demand.
- The paper should prefer capacity ranges and status-specific tables over a single headline number.

## 6. Handoff

- Next skill: `final-method-explainer` before `paper-section-writer`.
- Ready figures for paper after polish: Fig.Q2.1, Fig.Q2.2, Fig.Q2.3.
- Figures needing generation/improvement: `paper/figures/q2_capacity_by_zone.png`, `paper/figures/q2_capacity_footprint_sensitivity.png`, `paper/figures/q2_parking_pressure_distribution.png`.
- Appendix candidate: Fig.Q2.A1.
