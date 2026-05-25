import csv, math

edges=list(csv.DictReader(open("workspace/data/data_clean/road_edges.csv",encoding="utf-8")))
ods=list(csv.DictReader(open("workspace/data/data_clean/od_demand_scenarios.csv",encoding="utf-8")))
params={r["param"]:r["value"] for r in csv.DictReader(open("workspace/data/data_clean/shuttle_params.csv",encoding="utf-8")) if r["value"]}
route_km=sum(float(e["length_m"]) for e in edges if e["bottleneck_flag"]=="1")/1000
stops=sum(1 for _ in csv.DictReader(open("workspace/data/data_clean/candidate_stops.csv",encoding="utf-8")))
speed=float(params["speed_kmh"]); cap=float(params["vehicle_capacity_mid"]); dwell=float(params["dwell_time_min"])
cycle=route_km/speed*60 + stops*dwell
raw_peak_od=max(sum(float(r["demand_mid"]) for r in ods if r["period"]==p) for p in set(r["period"] for r in ods))
capture=params.get("shuttle_capture_rate_mid")
if capture is None:
    print(
        f"route_km={route_km:.2f},cycle_min={cycle:.1f},"
        f"raw_peak_od_h={raw_peak_od:.0f},"
        "fleet_estimate=INVALID_UNCALIBRATED_DEMAND,"
        "reason=missing_shuttle_capture_rate"
    )
else:
    shuttle_peak=raw_peak_od*float(capture)
    trips_per_bus=max(60/cycle,0.1)
    buses=math.ceil(shuttle_peak/(cap*trips_per_bus))
    print(
        f"route_km={route_km:.2f},cycle_min={cycle:.1f},"
        f"raw_peak_od_h={raw_peak_od:.0f},shuttle_peak_h={shuttle_peak:.0f},"
        f"buses={buses}"
    )
