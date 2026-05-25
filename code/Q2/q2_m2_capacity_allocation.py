from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.io_utils import read_csv, result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar


SCRIPT = "code/Q2/q2_m2_capacity_allocation.py"


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q2")
    warnings = ["Allocation uses nearest_building proxy; no full zone-building distance matrix is available."]
    cap_file = dirs["tables"] / "m1_zone_capacity.csv"
    if not cap_file.exists():
        raise FileNotFoundError("Q2 M2 requires Q2 M1 capacity output.")
    zones = pd.read_csv(cap_file, encoding="utf-8-sig")
    buildings = read_csv("building_demand.csv", ["building_id", "population_proxy", "peak_period_weight"])
    buildings["demand_proxy"] = pd.to_numeric(buildings["population_proxy"], errors="coerce").fillna(0.0) * pd.to_numeric(buildings["peak_period_weight"], errors="coerce").fillna(1.0)
    demand = buildings.set_index("building_id")["demand_proxy"].to_dict()
    rows = []
    for _, zone in zones.iterrows():
        is_excluded = zone["fire_lane_clear"] == "no_parking"
        local_demand = 0.0 if is_excluded else float(demand.get(zone["nearest_building"], 0.0))
        capacity = int(zone["capacity_baseline"])
        served = min(local_demand, capacity)
        rows.append({
            "zone_id": zone["zone_id"],
            "nearest_building": zone["nearest_building"],
            "fire_lane_clear": zone["fire_lane_clear"],
            "capacity_baseline": capacity,
            "local_demand_proxy": round(local_demand, 3),
            "served_demand_proxy": round(served, 3),
            "unmet_demand_proxy": round(max(local_demand - served, 0.0), 3),
            "utilization_proxy": round(served / max(capacity, 1), 4),
            "allocation_status": "excluded" if is_excluded else "proxy_allocated",
        })
    allocation = pd.DataFrame(rows)
    overload = allocation.copy()
    overload["overload_ratio"] = overload["local_demand_proxy"] / overload["capacity_baseline"].clip(lower=1)
    overload.loc[overload["allocation_status"] == "excluded", "overload_ratio"] = None
    allocation_file = dirs["tables"] / "m2_capacity_allocation.csv"
    overload_file = dirs["tables"] / "m2_zone_overload.csv"
    allocation.to_csv(allocation_file, index=False, encoding="utf-8-sig")
    overload.to_csv(overload_file, index=False, encoding="utf-8-sig")
    fig1 = save_bar(allocation.sort_values("served_demand_proxy", ascending=False), "zone_id", "served_demand_proxy", dirs["figures"] / "m2_supply_demand.png", "Served Demand Proxy", "zone", "served demand proxy")
    fig2 = save_bar(overload.sort_values("overload_ratio", ascending=False), "zone_id", "overload_ratio", dirs["figures"] / "m2_overload_ratio.png", "Zone Overload Ratio", "zone", "overload ratio")
    total_demand = float(allocation.loc[allocation["allocation_status"] != "excluded", "local_demand_proxy"].sum())
    served = float(allocation.loc[allocation["allocation_status"] != "excluded", "served_demand_proxy"].sum())
    metrics = {
        "status": "success_with_warning",
        "served_demand_proxy": round(served, 3),
        "local_demand_proxy": round(total_demand, 3),
        "coverage_ratio": round(served / max(total_demand, 1e-9), 4),
        "proxy_based": True,
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m2_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m2_run.log", ["Q2 M2 capacity allocation completed.", f"Coverage ratio: {metrics['coverage_ratio']}"])
    return method_result(
        "M2",
        "capacity_allocation_service_radius_proxy",
        "backup",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["results/Q2/experiments/round1/tables/m1_zone_capacity.csv", "workspace/data/data_clean/building_demand.csv"],
        [allocation_file, overload_file, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
