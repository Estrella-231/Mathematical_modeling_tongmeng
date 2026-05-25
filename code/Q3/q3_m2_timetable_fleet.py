from __future__ import annotations

import math
import sys
from pathlib import Path

import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.io_utils import read_csv, result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar


SCRIPT = "code/Q3/q3_m2_timetable_fleet.py"


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q3")
    warnings = ["Raw OD pressure is not shuttle boarding demand; fleet size is blocked until demand is calibrated."]
    route_file = dirs["tables"] / "m1_route_sequence.csv"
    if not route_file.exists():
        raise FileNotFoundError("Q3 M2 requires Q3 M1 route sequence output.")
    route = pd.read_csv(route_file, encoding="utf-8-sig")
    params_df = read_csv("shuttle_params.csv", ["param", "value"])
    ods = read_csv("od_demand_scenarios.csv", ["period", "demand_mid"])
    params = {str(r["param"]): r["value"] for _, r in params_df.iterrows() if pd.notna(r["value"]) and str(r["value"]).strip() != ""}
    speed = float(params.get("speed_kmh", 20))
    cap = float(params.get("vehicle_capacity_mid", 12))
    dwell = float(params.get("dwell_time_min", 1))
    max_wait = float(params.get("max_wait_peak_min", 10))
    route_km = float(route["path_cost_m_proxy"].sum()) / 1000.0 if not route.empty else 0.0
    stop_count = len(set(route["from_stop"]).union(set(route["to_stop"]))) if not route.empty else 0
    cycle_min = route_km / max(speed, 1e-9) * 60.0 + stop_count * dwell
    raw_pressure = ods.groupby("period", as_index=False)["demand_mid"].sum().rename(columns={"demand_mid": "raw_od_pressure_h"})
    capture = params.get("shuttle_capture_rate_mid")
    calibrated = capture is not None
    timetable_rows = []
    fleet_rows = []
    for _, row in raw_pressure.iterrows():
        period = row["period"]
        raw = float(row["raw_od_pressure_h"])
        if calibrated:
            shuttle_demand = raw * float(capture)
            trips_per_bus = max(60.0 / max(cycle_min, 1e-9), 0.1)
            buses = int(math.ceil(shuttle_demand / max(cap * trips_per_bus, 1e-9)))
            headway = min(max_wait, cycle_min / max(buses, 1))
            status = "calibrated"
        else:
            shuttle_demand = None
            buses = None
            headway = None
            status = "blocked_missing_shuttle_capture_rate"
        timetable_rows.append({
            "period": period,
            "route_km": round(route_km, 4),
            "stop_count": stop_count,
            "cycle_min": round(cycle_min, 3),
            "max_wait_min": max_wait,
            "headway_min": headway,
            "status": status,
        })
        fleet_rows.append({
            "period": period,
            "raw_od_pressure_h": round(raw, 3),
            "shuttle_capture_rate_mid": float(capture) if calibrated else None,
            "shuttle_demand_h": round(shuttle_demand, 3) if calibrated else None,
            "vehicle_capacity_mid": cap,
            "required_buses": buses,
            "fleet_estimate_status": "calibrated" if calibrated else "INVALID_UNCALIBRATED_DEMAND",
        })
    timetable = pd.DataFrame(timetable_rows)
    fleet = pd.DataFrame(fleet_rows)
    load_factor = fleet.copy()
    load_factor["load_factor_proxy"] = None
    blocked = pd.DataFrame([{
        "missing_parameter": "shuttle_capture_rate_mid_or_calibrated_boarding_demand",
        "reason": "raw campus OD pressure cannot be treated as shuttle boardings",
        "required_action": "define shuttle capture rate or calibrated demand-transfer scenario",
    }]) if not calibrated else pd.DataFrame()
    timetable_file = dirs["tables"] / "m2_timetable.csv"
    fleet_file = dirs["tables"] / "m2_fleet_sizing.csv"
    load_file = dirs["tables"] / "m2_load_factor.csv"
    blocked_file = dirs["tables"] / "m2_demand_calibration_required.csv"
    timetable.to_csv(timetable_file, index=False, encoding="utf-8-sig")
    fleet.to_csv(fleet_file, index=False, encoding="utf-8-sig")
    load_factor.to_csv(load_file, index=False, encoding="utf-8-sig")
    output_files = [timetable_file, fleet_file, load_file]
    if not blocked.empty:
        blocked.to_csv(blocked_file, index=False, encoding="utf-8-sig")
        output_files.append(blocked_file)
    components = pd.DataFrame([
        {"component": "running_time_min", "minutes": route_km / max(speed, 1e-9) * 60.0},
        {"component": "dwell_time_min", "minutes": stop_count * dwell},
    ])
    fig1 = save_bar(components, "component", "minutes", dirs["figures"] / "m2_cycle_time_components.png", "Cycle Time Components", "component", "minutes")
    figures = [fig1]
    if calibrated:
        fig2 = save_bar(timetable, "period", "headway_min", dirs["figures"] / "m2_headway_by_period.png", "Headway by Period", "period", "headway min")
        figures.append(fig2)
    metrics = {
        "status": "blocked" if not calibrated else "success_with_warning",
        "route_km": round(route_km, 4),
        "cycle_min": round(cycle_min, 3),
        "raw_peak_od_pressure_h": round(float(raw_pressure["raw_od_pressure_h"].max()), 3),
        "fleet_estimate_status": "INVALID_UNCALIBRATED_DEMAND" if not calibrated else "calibrated",
        "missing": [] if calibrated else ["shuttle_capture_rate_mid_or_calibrated_boarding_demand"],
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m2_metrics.json"
    write_json(metrics_file, metrics)
    output_files.append(metrics_file)
    write_log(dirs["logs"] / "m2_run.log", ["Q3 M2 timetable/fleet status completed.", f"Fleet status: {metrics['fleet_estimate_status']}"])
    return method_result(
        "M2",
        "scenario_timetable_fleet_sizing",
        "chosen_service_baseline",
        SCRIPT,
        "blocked" if not calibrated else "success_with_warning",
        elapsed_seconds(start),
        ["results/Q3/experiments/round1/tables/m1_route_sequence.csv", "workspace/data/data_clean/shuttle_params.csv", "workspace/data/data_clean/od_demand_scenarios.csv"],
        output_files,
        figures,
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
