from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.io_utils import read_csv, result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar


SCRIPT = "code/Q2/q2_m1_spatial_capacity.py"
SLOT_AREA_SCENARIOS = {"compact": 2.1, "baseline": 2.4, "conservative": 3.0}


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q2")
    warnings = ["Parking areas and fire-lane status are partly pending; confirmed and draft capacities are separated."]
    zones = read_csv("parking_zones.csv", ["zone_id", "name", "effective_area_m2", "fire_lane_clear"])
    zones["effective_area_m2"] = pd.to_numeric(zones["effective_area_m2"], errors="coerce").fillna(0.0)
    zones["usable"] = zones["fire_lane_clear"].isin(["confirmed", "pending_confirm"])
    zones["capacity_baseline"] = np.where(zones["usable"], np.floor(zones["effective_area_m2"] / SLOT_AREA_SCENARIOS["baseline"]), 0).astype(int)
    zones["capacity_status"] = zones["fire_lane_clear"].map({
        "confirmed": "confirmed_capacity",
        "pending_confirm": "draft_pending_capacity",
        "no_parking": "excluded_no_parking",
    }).fillna("unknown")
    sensitivity_rows = []
    for scenario, slot_area in SLOT_AREA_SCENARIOS.items():
        cap = np.where(zones["usable"], np.floor(zones["effective_area_m2"] / slot_area), 0).astype(int)
        sensitivity_rows.append({
            "slot_area_scenario": scenario,
            "slot_area_m2_per_bike": slot_area,
            "confirmed_capacity": int(cap[zones["fire_lane_clear"] == "confirmed"].sum()),
            "draft_capacity_including_pending": int(cap[zones["usable"]].sum()),
            "pending_only_capacity": int(cap[zones["fire_lane_clear"] == "pending_confirm"].sum()),
        })
    sensitivity = pd.DataFrame(sensitivity_rows)
    zone_file = dirs["tables"] / "m1_zone_capacity.csv"
    sensitivity_file = dirs["tables"] / "m1_capacity_sensitivity.csv"
    zones.to_csv(zone_file, index=False, encoding="utf-8-sig")
    sensitivity.to_csv(sensitivity_file, index=False, encoding="utf-8-sig")
    plot_df = zones.sort_values("capacity_baseline", ascending=False)
    fig1 = save_bar(plot_df, "zone_id", "capacity_baseline", dirs["figures"] / "m1_capacity_by_zone.png", "Q2 M1 Baseline Capacity by Zone", "zone", "bikes")
    fig2 = save_bar(sensitivity, "slot_area_scenario", "draft_capacity_including_pending", dirs["figures"] / "m1_capacity_sensitivity.png", "Capacity Sensitivity", "slot area scenario", "draft capacity")
    metrics = {
        "status": "success_with_warning",
        "slot_area_baseline_m2_per_bike": SLOT_AREA_SCENARIOS["baseline"],
        "confirmed_capacity": int(zones.loc[zones["fire_lane_clear"] == "confirmed", "capacity_baseline"].sum()),
        "draft_capacity_including_pending": int(zones.loc[zones["usable"], "capacity_baseline"].sum()),
        "no_parking_zones": int((zones["fire_lane_clear"] == "no_parking").sum()),
        "pending_zones": int((zones["fire_lane_clear"] == "pending_confirm").sum()),
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m1_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m1_run.log", ["Q2 M1 spatial capacity completed.", f"Confirmed capacity: {metrics['confirmed_capacity']}"])
    return method_result(
        "M1",
        "hard_constraint_spatial_capacity",
        "chosen",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["workspace/data/data_clean/parking_zones.csv"],
        [zone_file, sensitivity_file, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
