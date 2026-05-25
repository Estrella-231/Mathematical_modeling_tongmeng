from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.io_utils import result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar


SCRIPT = "code/Q2/q2_m3_hotspot_pressure.py"


def grade_pressure(value: float) -> str:
    if value >= 1.0:
        return "overloaded"
    if value >= 0.8:
        return "tight"
    if value >= 0.4:
        return "balanced"
    return "spare"


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q2")
    warnings = ["Pressure values are scenario proxies, not observed parking counts."]
    overload_file = dirs["tables"] / "m2_zone_overload.csv"
    if not overload_file.exists():
        raise FileNotFoundError("Q2 M3 requires Q2 M2 overload output.")
    pressure = pd.read_csv(overload_file, encoding="utf-8-sig")
    pressure = pressure[pressure["allocation_status"] != "excluded"].copy()
    pressure["pressure_ratio"] = pressure["overload_ratio"]
    pressure["zone_grade"] = pressure["pressure_ratio"].apply(grade_pressure)
    pressure = pressure.sort_values("pressure_ratio", ascending=False)
    grade = pressure[["zone_id", "nearest_building", "capacity_baseline", "local_demand_proxy", "pressure_ratio", "zone_grade", "fire_lane_clear"]].copy()
    pressure_file = dirs["tables"] / "m3_hotspot_pressure.csv"
    grade_file = dirs["tables"] / "m3_zone_grade.csv"
    pressure.to_csv(pressure_file, index=False, encoding="utf-8-sig")
    grade.to_csv(grade_file, index=False, encoding="utf-8-sig")
    fig1 = save_bar(grade, "zone_id", "pressure_ratio", dirs["figures"] / "m3_pressure_distribution.png", "Parking Pressure Ratio", "zone", "pressure ratio")
    counts = grade["zone_grade"].value_counts().reset_index()
    counts.columns = ["zone_grade", "count"]
    fig2 = save_bar(counts, "zone_grade", "count", dirs["figures"] / "m3_hotspot_grade.png", "Zone Grade Counts", "grade", "count")
    metrics = {
        "status": "success_with_warning",
        "overloaded_count": int((grade["zone_grade"] == "overloaded").sum()),
        "max_pressure_ratio": round(float(grade["pressure_ratio"].max()), 4),
        "top_zone": str(grade.iloc[0]["zone_id"]),
        "thresholds": {"overloaded": ">=1.0", "tight": "0.8-1.0", "balanced": "0.4-0.8", "spare": "<0.4"},
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m3_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m3_run.log", ["Q2 M3 hotspot pressure completed.", f"Top zone: {metrics['top_zone']}"])
    return method_result(
        "M3",
        "hotspot_pressure_zone_grading",
        "backup_reporting",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["results/Q2/experiments/round1/tables/m2_zone_overload.csv"],
        [pressure_file, grade_file, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
