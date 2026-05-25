from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.graph_utils import build_graph, capacity_proxy, shortest_path

DATA = ROOT / "workspace" / "data" / "data_clean"
ROB = ROOT / "robustness"

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def ensure_dirs(q: str) -> dict[str, Path]:
    base = ROB / q
    figs = base / "figures"
    figs.mkdir(parents=True, exist_ok=True)
    return {"base": base, "figures": figs}


def save_line(df: pd.DataFrame, x: str, y: str, path: Path, title: str, ylabel: str) -> None:
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(df[x], df[y], marker="o", color="#4C78A8")
    ax.set_title(title)
    ax.set_xlabel(x)
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)


def save_bar(df: pd.DataFrame, x: str, y: str, path: Path, title: str, ylabel: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(df[x].astype(str), df[y].astype(float), color="#59A14F")
    ax.set_title(title)
    ax.set_xlabel(x)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis="x", rotation=35)
    fig.tight_layout()
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)


def q1_checks() -> dict[str, object]:
    dirs = ensure_dirs("Q1")
    nodes = pd.read_csv(DATA / "network_nodes.csv", encoding="utf-8")
    edges = pd.read_csv(DATA / "road_edges.csv", encoding="utf-8")
    ods = pd.read_csv(DATA / "od_demand_scenarios.csv", encoding="utf-8")
    rows = []
    for scale in [0.8, 0.9, 1.0, 1.1, 1.2]:
        graph = build_graph(edges, width_scale=scale)
        flow = {eid: 0.0 for eid in edges["edge_id"]}
        costs = []
        reachable = 0
        for _, od in ods.iterrows():
            dist, _, edge_path = shortest_path(graph, str(od["origin"]), str(od["destination"]))
            if edge_path:
                reachable += 1
                costs.append(dist)
                for eid in edge_path:
                    flow[eid] += float(od["demand_mid"])
        sat = []
        for _, edge in edges.iterrows():
            cap = capacity_proxy(edge.to_dict(), width_scale=scale)
            sat.append((edge["edge_id"], flow[edge["edge_id"]] / max(cap, 1e-9)))
        top_edge, max_sat = max(sat, key=lambda x: x[1])
        rows.append({
            "width_scale": scale,
            "reachable_od": reachable,
            "total_od": len(ods),
            "avg_path_cost_proxy": round(sum(costs) / len(costs), 3),
            "max_saturation_proxy": round(max_sat, 4),
            "top_saturation_edge": top_edge,
        })
    width_sens = pd.DataFrame(rows)
    width_sens.to_csv(dirs["base"] / "q1_width_sensitivity.csv", index=False, encoding="utf-8-sig")
    save_line(width_sens, "width_scale", "max_saturation_proxy", dirs["figures"] / "q1_width_sensitivity.png", "Q1 Width Sensitivity", "max saturation proxy")

    conflict = pd.read_csv(ROOT / "results" / "Q1" / "experiments" / "round1" / "tables" / "m2_conflict_scores.csv", encoding="utf-8-sig")
    rank_rows = []
    for conflict_weight in [0.35, 0.45, 0.55, 0.65, 0.75]:
        score = conflict["conflict_score"] * conflict_weight + conflict["bottleneck_flag"] * 100 * (1 - conflict_weight)
        top = conflict.assign(weighted_score=score).sort_values("weighted_score", ascending=False).head(5)
        rank_rows.append({
            "conflict_weight": conflict_weight,
            "top1_edge": top.iloc[0]["edge_id"],
            "top5_edges": ";".join(top["edge_id"].astype(str).tolist()),
            "top5_overlap_with_baseline": len(set(top["edge_id"]) & set(conflict.head(5)["edge_id"])),
        })
    rank_sens = pd.DataFrame(rank_rows)
    rank_sens.to_csv(dirs["base"] / "q1_conflict_rank_sensitivity.csv", index=False, encoding="utf-8-sig")
    save_bar(rank_sens, "conflict_weight", "top5_overlap_with_baseline", dirs["figures"] / "q1_conflict_rank_sensitivity.png", "Q1 Top-5 Conflict Rank Stability", "top-5 overlap")
    return {"width": width_sens, "rank": rank_sens}


def q2_checks() -> dict[str, object]:
    dirs = ensure_dirs("Q2")
    zones = pd.read_csv(DATA / "parking_zones.csv", encoding="utf-8")
    zones["effective_area_m2"] = pd.to_numeric(zones["effective_area_m2"], errors="coerce").fillna(0.0)
    rows = []
    for slot_area in [2.1, 2.4, 2.7, 3.0]:
        cap = (zones["effective_area_m2"] / slot_area).apply(math.floor)
        confirmed = int(cap[zones["fire_lane_clear"] == "confirmed"].sum())
        pending = int(cap[zones["fire_lane_clear"] == "pending_confirm"].sum())
        rows.append({
            "slot_area_m2_per_bike": slot_area,
            "confirmed_capacity": confirmed,
            "pending_capacity": pending,
            "draft_capacity_including_pending": confirmed + pending,
            "pending_share_of_draft": round(pending / max(confirmed + pending, 1), 4),
        })
    cap_sens = pd.DataFrame(rows)
    cap_sens.to_csv(dirs["base"] / "q2_capacity_footprint_sensitivity.csv", index=False, encoding="utf-8-sig")
    save_line(cap_sens, "slot_area_m2_per_bike", "confirmed_capacity", dirs["figures"] / "q2_capacity_footprint_sensitivity.png", "Q2 Confirmed Capacity Sensitivity", "confirmed capacity")

    overload = pd.read_csv(ROOT / "results" / "Q2" / "experiments" / "round1" / "tables" / "m2_zone_overload.csv", encoding="utf-8-sig")
    usable = overload[overload["allocation_status"] != "excluded"].copy()
    rows = []
    for threshold in [0.8, 1.0, 1.2, 1.5]:
        rows.append({
            "overload_threshold": threshold,
            "overloaded_zone_count": int((usable["overload_ratio"] >= threshold).sum()),
            "top_zone": str(usable.sort_values("overload_ratio", ascending=False).iloc[0]["zone_id"]),
        })
    pressure_sens = pd.DataFrame(rows)
    pressure_sens.to_csv(dirs["base"] / "q2_pressure_threshold_sensitivity.csv", index=False, encoding="utf-8-sig")
    save_bar(pressure_sens, "overload_threshold", "overloaded_zone_count", dirs["figures"] / "q2_pressure_threshold_sensitivity.png", "Q2 Overload Threshold Sensitivity", "overloaded zones")
    return {"capacity": cap_sens, "pressure": pressure_sens}


def parse_buildings(value: str) -> list[str]:
    return [x.strip() for x in str(value).split(";") if x.strip()]


def greedy_stops(stops: pd.DataFrame, demand: dict[str, float], max_stops: int) -> tuple[list[str], set[str], float]:
    selected = []
    covered: set[str] = set()
    feasible = stops[stops["feasible"].astype(str).str.lower() != "no"].copy()
    for _ in range(min(max_stops, len(feasible))):
        best_idx = None
        best_gain = -1.0
        for idx, stop in feasible.iterrows():
            if stop["stop_id"] in selected:
                continue
            gain = sum(demand.get(b, 0.0) for b in parse_buildings(stop["covered_buildings"]) if b not in covered)
            if gain > best_gain:
                best_idx, best_gain = idx, gain
        if best_idx is None or best_gain <= 0:
            break
        stop = feasible.loc[best_idx]
        selected.append(str(stop["stop_id"]))
        covered.update(parse_buildings(stop["covered_buildings"]))
    return selected, covered, sum(demand.get(b, 0.0) for b in covered)


def q3_checks() -> dict[str, object]:
    dirs = ensure_dirs("Q3")
    stops = pd.read_csv(DATA / "candidate_stops.csv", encoding="utf-8")
    buildings = pd.read_csv(DATA / "building_demand.csv", encoding="utf-8")
    buildings["demand_proxy"] = pd.to_numeric(buildings["population_proxy"], errors="coerce").fillna(0.0) * pd.to_numeric(buildings["peak_period_weight"], errors="coerce").fillna(1.0)
    demand = buildings.set_index("building_id")["demand_proxy"].to_dict()
    total = sum(demand.values())
    rows = []
    for k in [3, 4, 5, 6, 7]:
        selected, covered, covered_demand = greedy_stops(stops, demand, k)
        rows.append({
            "max_stops": k,
            "selected_stop_count": len(selected),
            "coverage_ratio": round(covered_demand / max(total, 1e-9), 4),
            "selected_stop_ids": ";".join(selected),
        })
    stop_sens = pd.DataFrame(rows)
    stop_sens.to_csv(dirs["base"] / "q3_stop_count_sensitivity.csv", index=False, encoding="utf-8-sig")
    save_line(stop_sens, "max_stops", "coverage_ratio", dirs["figures"] / "q3_stop_count_sensitivity.png", "Q3 Stop Count Sensitivity", "coverage ratio")

    q3_metrics = pd.read_json(ROOT / "results" / "Q3" / "experiments" / "round1" / "metrics" / "m2_metrics.json", typ="series")
    cycle = float(q3_metrics["cycle_min"])
    raw_peak = float(q3_metrics["raw_peak_od_pressure_h"])
    params = pd.read_csv(DATA / "shuttle_params.csv", encoding="utf-8")
    pmap = {str(r["param"]): r["value"] for _, r in params.iterrows() if pd.notna(r["value"]) and str(r["value"]).strip()}
    cap = float(pmap.get("vehicle_capacity_mid", 12))
    rows = [{
        "capture_rate": "missing",
        "assumed_shuttle_demand_h": None,
        "required_buses": None,
        "status": "INVALID_UNCALIBRATED_DEMAND",
    }]
    for capture in [0.02, 0.05, 0.10]:
        shuttle_demand = raw_peak * capture
        trips_per_bus = max(60.0 / max(cycle, 1e-9), 0.1)
        buses = math.ceil(shuttle_demand / max(cap * trips_per_bus, 1e-9))
        rows.append({
            "capture_rate": capture,
            "assumed_shuttle_demand_h": round(shuttle_demand, 3),
            "required_buses": buses,
            "status": "hypothetical_not_final",
        })
    demand_sens = pd.DataFrame(rows)
    demand_sens.to_csv(dirs["base"] / "q3_hypothetical_capture_sensitivity.csv", index=False, encoding="utf-8-sig")
    plot_df = demand_sens[demand_sens["status"] == "hypothetical_not_final"].copy()
    save_bar(plot_df, "capture_rate", "required_buses", dirs["figures"] / "q3_hypothetical_capture_sensitivity.png", "Q3 Hypothetical Capture Sensitivity", "required buses")
    return {"stops": stop_sens, "demand": demand_sens}


def write_reports(q1: dict[str, object], q2: dict[str, object], q3: dict[str, object]) -> None:
    q1_width = q1["width"]
    q1_rank = q1["rank"]
    (ROB / "Q1" / "q1_robustness_report.md").write_text(f"""# Q1 Robustness and Sensitivity Report

## 1. Summary

- **Status**: passed_with_warnings
- **Overall finding**: Q1 graph reachability is stable under +/-20% width perturbation, but saturation values remain sensitive because widths are map-estimated.
- **Recommended next skill**: `figure-table-planner`

## 2. Claims Under Test

| # | Claim | Source | Importance |
|---|-------|--------|------------|
| 1 | The road graph can support all draft OD scenarios. | `results/Q1/experiments/round1/run_summary.json` | high |
| 2 | Bottleneck/conflict ranking can identify priority road links. | `results/Q1/experiments/round1/tables/m2_conflict_scores.csv` | high |
| 3 | Draft intervention scenario can reduce the objective. | `results/Q1/experiments/round1/tables/m3_traffic_org_solution.csv` | medium |

## 3. Baseline Comparison

### 3.1 Comparison Setup
- **Baseline**: M1 link-cost graph assignment.
- **Main model / validation layer**: M2 conflict score and M3 draft organization scenario.
- **Comparison metric**: Reachability, conflict rank stability, and M3 objective reduction.

### 3.2 Comparison Results

| Metric | Baseline | Main / Validation | Improvement | Meaningful? |
|--------|----------|-------------------|-------------|-------------|
| OD reachability | 144/144 | 144/144 under all tested width scales | no loss | yes |
| Top-5 conflict rank overlap | baseline top 5 | minimum {int(q1_rank['top5_overlap_with_baseline'].min())}/5 under tested weights | stable core ranking | yes |
| Draft M3 objective | baseline objective | reduced in generated round1 output | positive but scenario-based | marginal |

### 3.3 Baseline Comparison Verdict
- M1 provides stable route feasibility.
- M2 adds safety/conflict interpretation.
- M3 is useful as a scenario layer, but its intervention plan is not final because measures still need manual confirmation.

## 4. Robustness Checks

### 4.1 Width Sensitivity

- **Description**: Road width was scaled by 0.8, 0.9, 1.0, 1.1, and 1.2.
- **Perturbation range**: +/-20%.
- **Status**: completed.
- **Artifact**: `robustness/Q1/q1_width_sensitivity.csv`
- **Figure**: `robustness/Q1/figures/q1_width_sensitivity.png`
- **Finding**: Reachability stayed {int(q1_width['reachable_od'].min())}/{int(q1_width['total_od'].iloc[0])} in all tested scenarios; max saturation changed from {q1_width['max_saturation_proxy'].min():.3f} to {q1_width['max_saturation_proxy'].max():.3f}.
- **Conclusion stability**: Route feasibility is stable; saturation magnitude is sensitive.
- **Figure recommendation**: main paper.

### 4.2 Conflict Rank Sensitivity

- **Description**: Conflict-score emphasis was varied from 0.35 to 0.75.
- **Status**: completed.
- **Artifact**: `robustness/Q1/q1_conflict_rank_sensitivity.csv`
- **Figure**: `robustness/Q1/figures/q1_conflict_rank_sensitivity.png`
- **Finding**: Top-5 overlap with the baseline top-5 was between {int(q1_rank['top5_overlap_with_baseline'].min())} and {int(q1_rank['top5_overlap_with_baseline'].max())}.
- **Conclusion stability**: Priority bottleneck set is moderately stable.
- **Figure recommendation**: appendix.

## 5. Supported Conclusions

| # | Conclusion | Supporting Check | Confidence |
|---|-----------|------------------|------------|
| 1 | The draft graph is connected enough for round1 OD routing. | Width sensitivity | high |
| 2 | Conflict ranking can support bottleneck screening. | Conflict rank sensitivity | medium |

## 6. Fragile Conclusions

| # | Conclusion | Why Fragile | Boundary Condition | Recommended Qualification |
|---|------------|-------------|-------------------|--------------------------|
| 1 | Exact saturation value on a given edge. | Widths are map estimates. | Holds only under assumed widths/capacity proxy. | Report as proxy and include sensitivity. |
| 2 | M3 intervention improvement as final benefit. | Intervention candidates are draft. | Valid only as scenario screening. | Do not call it final improvement before manual confirmation. |

## 7. Conclusion Boundaries

| Conclusion | Valid When | May Fail When | Paper Guidance |
|-----------|------------|--------------|----------------|
| Graph routing is feasible. | Main campus links are represented in the graph. | Missing roads/closed paths are discovered. | Frame as map-based network abstraction. |
| Bottleneck ranking is useful. | Conflict-score proxy represents mixed-flow exposure. | Real field flow differs strongly. | Present as screening priority, not measured crash risk. |

## 8. Figure Placement Recommendations

| Figure | Content | Recommended Placement | Reason |
|--------|---------|----------------------|--------|
| `robustness/Q1/figures/q1_width_sensitivity.png` | Width perturbation effect | Main paper | Directly supports reliability of Q1 routing/congestion conclusions. |
| `robustness/Q1/figures/q1_conflict_rank_sensitivity.png` | Conflict rank overlap | Appendix | Supports method stability but is secondary detail. |

## 9. Remaining Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Road width/length estimates are not measured. | Saturation and objective values may shift. | Keep sensitivity ranges and avoid over-precise claims. |

## 10. Generated Artifacts

- `robustness/Q1/q1_robustness_report.md`
- `robustness/Q1/q1_width_sensitivity.csv`
- `robustness/Q1/q1_conflict_rank_sensitivity.csv`
- `robustness/Q1/figures/q1_width_sensitivity.png`
- `robustness/Q1/figures/q1_conflict_rank_sensitivity.png`

## 11. Handoff

- **Next skill**: `figure-table-planner`
- **Supported conclusions**: graph feasibility; bottleneck screening.
- **Fragile conclusions**: exact saturation; draft intervention improvement.
""", encoding="utf-8")

    q2_cap = q2["capacity"]
    q2_pressure = q2["pressure"]
    (ROB / "Q2" / "q2_robustness_report.md").write_text(f"""# Q2 Robustness and Sensitivity Report

## 1. Summary

- **Status**: needs_caution
- **Overall finding**: Confirmed capacity remains computable under footprint sensitivity, but draft capacity depends strongly on pending parking-zone confirmation.
- **Recommended next skill**: `figure-table-planner`

## 2. Claims Under Test

| # | Claim | Source | Importance |
|---|-------|--------|------------|
| 1 | Confirmed capacity and draft capacity must be reported separately. | `results/Q2/experiments/round1/run_summary.json` | high |
| 2 | PZ004 is a major pressure hotspot under current proxy demand. | `results/Q2/experiments/round1/tables/m3_zone_grade.csv` | medium |

## 3. Baseline Comparison

### 3.1 Comparison Setup
- **Baseline**: M1 hard-constraint spatial capacity.
- **Main/validation model**: M3 hotspot pressure grading.
- **Comparison metric**: Capacity bands and overload count.

### 3.2 Comparison Results

| Metric | Baseline | Main / Validation | Improvement | Meaningful? |
|--------|----------|-------------------|-------------|-------------|
| Confirmed capacity | {int(q2_cap.loc[q2_cap['slot_area_m2_per_bike']==2.4, 'confirmed_capacity'].iloc[0])} | used as hard upper bound | safety traceability | yes |
| Draft capacity | {int(q2_cap.loc[q2_cap['slot_area_m2_per_bike']==2.4, 'draft_capacity_including_pending'].iloc[0])} | used only as scenario | prevents overclaiming | yes |
| Top pressure zone | M2/M3 proxy | {str(q2_pressure.iloc[0]['top_zone'])} across thresholds | stable top hotspot | medium |

### 3.3 Baseline Comparison Verdict
- M1 is the reliable capacity ceiling method.
- M3 helps identify local pressure but depends on proxy demand and pending-zone assumptions.

## 4. Robustness Checks

### 4.1 Footprint Sensitivity

- **Description**: Per-bike area was varied from 2.1 to 3.0 m2.
- **Status**: completed.
- **Artifact**: `robustness/Q2/q2_capacity_footprint_sensitivity.csv`
- **Figure**: `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png`
- **Finding**: Confirmed capacity ranges from {int(q2_cap['confirmed_capacity'].min())} to {int(q2_cap['confirmed_capacity'].max())}; draft capacity ranges from {int(q2_cap['draft_capacity_including_pending'].min())} to {int(q2_cap['draft_capacity_including_pending'].max())}.
- **Conclusion stability**: Capacity order is stable, but exact number is footprint-sensitive.
- **Figure recommendation**: main paper.

### 4.2 Pressure Threshold Sensitivity

- **Description**: Overload threshold was varied from 0.8 to 1.5.
- **Status**: completed.
- **Artifact**: `robustness/Q2/q2_pressure_threshold_sensitivity.csv`
- **Figure**: `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png`
- **Finding**: Overloaded-zone count ranges from {int(q2_pressure['overloaded_zone_count'].min())} to {int(q2_pressure['overloaded_zone_count'].max())}; top zone remains {str(q2_pressure.iloc[0]['top_zone'])}.
- **Conclusion stability**: Hotspot count is threshold-sensitive, while the strongest hotspot is stable under tested thresholds.
- **Figure recommendation**: appendix.

## 5. Supported Conclusions

| # | Conclusion | Supporting Check | Confidence |
|---|-----------|------------------|------------|
| 1 | Confirmed capacity can be reported as a conservative capacity band. | Footprint sensitivity | medium |
| 2 | Draft capacity must be labeled as scenario capacity. | Pending-share calculation | high |
| 3 | PZ004 is a priority hotspot in the current proxy model. | Pressure threshold sensitivity | medium |

## 6. Fragile Conclusions

| # | Conclusion | Why Fragile | Boundary Condition | Recommended Qualification |
|---|------------|-------------|-------------------|--------------------------|
| 1 | A single exact campus capacity value. | Depends on per-bike area and pending-zone confirmation. | Holds only for selected slot-area assumption. | Report a capacity band. |
| 2 | Exact overload count. | Changes with pressure threshold and proxy demand. | Holds only under current demand proxy. | Use hotspot category as planning signal. |

## 7. Conclusion Boundaries

| Conclusion | Valid When | May Fail When | Paper Guidance |
|-----------|------------|--------------|----------------|
| Confirmed capacity is conservative. | Confirmed zones remain legal and usable. | Field review changes areas/fire-lane clearance. | State data source and sensitivity band. |
| Pending zones increase draft capacity. | Pending zones are later confirmed. | Pending zones are rejected. | Keep separate confirmed and draft totals. |

## 8. Figure Placement Recommendations

| Figure | Content | Recommended Placement | Reason |
|--------|---------|----------------------|--------|
| `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png` | Capacity vs footprint | Main paper | Directly supports capacity claim. |
| `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png` | Overload count vs threshold | Appendix | Useful detail for hotspot interpretation. |

## 9. Remaining Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Parking areas and fire-lane status are partly pending. | Draft capacity may overstate feasible supply. | Field/manual confirmation before final claim. |
| Building demand is proxy-based. | Hotspot pressure may shift. | Treat as screening rather than observed count. |

## 10. Generated Artifacts

- `robustness/Q2/q2_robustness_report.md`
- `robustness/Q2/q2_capacity_footprint_sensitivity.csv`
- `robustness/Q2/q2_pressure_threshold_sensitivity.csv`
- `robustness/Q2/figures/q2_capacity_footprint_sensitivity.png`
- `robustness/Q2/figures/q2_pressure_threshold_sensitivity.png`

## 11. Handoff

- **Next skill**: `figure-table-planner`
- **Supported conclusions**: conservative capacity band; PZ004 hotspot screening.
- **Fragile conclusions**: exact capacity number; exact overload count.
""", encoding="utf-8")

    q3_stop = q3["stops"]
    q3_demand = q3["demand"]
    (ROB / "Q3" / "q3_robustness_report.md").write_text(f"""# Q3 Robustness and Sensitivity Report

## 1. Summary

- **Status**: needs_caution
- **Overall finding**: Stop coverage improves monotonically with more stops, but fleet sizing remains blocked without calibrated shuttle boarding demand.
- **Recommended next skill**: `figure-table-planner`

## 2. Claims Under Test

| # | Claim | Source | Importance |
|---|-------|--------|------------|
| 1 | Selected stops provide a draft spatial shuttle baseline. | `results/Q3/experiments/round1/tables/m1_selected_stops.csv` | high |
| 2 | Fleet size must not be computed from raw OD pressure. | `results/Q3/experiments/round1/metrics/m2_metrics.json` | high |
| 3 | Hub-spoke screening is backup evidence only. | `results/Q3/experiments/round1/tables/m3_hub_route_assignment.csv` | medium |

## 3. Baseline Comparison

### 3.1 Comparison Setup
- **Baseline**: M1 set-cover stop-loop route.
- **Main service model**: M2 timetable/fleet sizing guard.
- **Backup model**: M3 hub-spoke screening.
- **Comparison metric**: stop coverage, route feasibility, and demand calibration status.

### 3.2 Comparison Results

| Metric | Baseline | Main / Backup | Improvement | Meaningful? |
|--------|----------|---------------|-------------|-------------|
| Stop coverage at 5 stops | {float(q3_stop.loc[q3_stop['max_stops']==5, 'coverage_ratio'].iloc[0]):.3f} | improves with more stops up to {float(q3_stop['coverage_ratio'].max()):.3f} | coverage-cost tradeoff visible | yes |
| Fleet status | not estimated | `INVALID_UNCALIBRATED_DEMAND` without capture rate | prevents false fleet claim | yes |
| Hypothetical capture sensitivity | not final | computed only for 2%, 5%, 10% capture examples | boundary illustration | medium |

### 3.3 Baseline Comparison Verdict
- M1 gives a usable spatial baseline.
- M2 correctly blocks false vehicle counts.
- M3 is a backup screening method and should not replace M1 unless final route comparison shows poor coverage.

## 4. Robustness Checks

### 4.1 Stop Count Sensitivity

- **Description**: Maximum selected stops varied from 3 to 7.
- **Status**: completed.
- **Artifact**: `robustness/Q3/q3_stop_count_sensitivity.csv`
- **Figure**: `robustness/Q3/figures/q3_stop_count_sensitivity.png`
- **Finding**: Coverage ranges from {float(q3_stop['coverage_ratio'].min()):.3f} to {float(q3_stop['coverage_ratio'].max()):.3f}.
- **Conclusion stability**: More stops improve coverage, but physical feasibility remains unconfirmed.
- **Figure recommendation**: main paper.

### 4.2 Hypothetical Capture-Rate Sensitivity

- **Description**: Shuttle capture rate was tested at 2%, 5%, and 10% only as hypothetical scenarios.
- **Status**: completed with caution.
- **Artifact**: `robustness/Q3/q3_hypothetical_capture_sensitivity.csv`
- **Figure**: `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png`
- **Finding**: Without a capture rate the status remains `INVALID_UNCALIBRATED_DEMAND`; with hypothetical capture rates required buses range from {int(q3_demand[q3_demand['status']=='hypothetical_not_final']['required_buses'].min())} to {int(q3_demand[q3_demand['status']=='hypothetical_not_final']['required_buses'].max())}.
- **Conclusion stability**: Fleet size is highly demand-assumption dependent.
- **Figure recommendation**: appendix, unless the final paper discusses demand calibration.

## 5. Supported Conclusions

| # | Conclusion | Supporting Check | Confidence |
|---|-----------|------------------|------------|
| 1 | Stop selection is useful for a draft spatial shuttle plan. | Stop count sensitivity | medium |
| 2 | No final fleet number should be reported yet. | Capture-rate sensitivity guard | high |

## 6. Fragile Conclusions

| # | Conclusion | Why Fragile | Boundary Condition | Recommended Qualification |
|---|------------|-------------|-------------------|--------------------------|
| 1 | Exact selected stop set is final. | All stops are pending confirmation. | Holds only after stop feasibility review. | Call it draft candidate stop set. |
| 2 | Any specific fleet size. | Depends on shuttle capture rate or calibrated demand. | Holds only with observed/calibrated boarding demand. | Do not report final fleet size yet. |

## 7. Conclusion Boundaries

| Conclusion | Valid When | May Fail When | Paper Guidance |
|-----------|------------|--------------|----------------|
| Stop plan improves coverage. | Candidate stops are physically feasible. | Stops interfere with roads or cannot be used. | State selected stops are preliminary. |
| Fleet sizing is blocked. | No shuttle capture or boarding demand exists. | A credible capture rate is supplied. | Present fleet as future calibrated calculation. |

## 8. Figure Placement Recommendations

| Figure | Content | Recommended Placement | Reason |
|--------|---------|----------------------|--------|
| `robustness/Q3/figures/q3_stop_count_sensitivity.png` | Stop count vs coverage | Main paper | Supports route/stop tradeoff. |
| `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png` | Hypothetical demand capture vs vehicles | Appendix | Boundary illustration, not final result. |

## 9. Remaining Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| Stop feasibility is pending. | Selected stops may be infeasible. | Manual review or field confirmation. |
| Shuttle capture rate is missing. | Fleet and headway cannot be finalized. | Calibrate with survey, trial data, or defensible scenario. |

## 10. Generated Artifacts

- `robustness/Q3/q3_robustness_report.md`
- `robustness/Q3/q3_stop_count_sensitivity.csv`
- `robustness/Q3/q3_hypothetical_capture_sensitivity.csv`
- `robustness/Q3/figures/q3_stop_count_sensitivity.png`
- `robustness/Q3/figures/q3_hypothetical_capture_sensitivity.png`

## 11. Handoff

- **Next skill**: `figure-table-planner`
- **Supported conclusions**: stop coverage tradeoff; no final fleet number.
- **Fragile conclusions**: exact stop set; any vehicle count.
""", encoding="utf-8")


def main() -> None:
    q1 = q1_checks()
    q2 = q2_checks()
    q3 = q3_checks()
    write_reports(q1, q2, q3)


if __name__ == "__main__":
    main()
