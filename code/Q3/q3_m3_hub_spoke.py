from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.graph_utils import build_graph, shortest_path
from common.io_utils import read_csv, result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar, save_network_plot


SCRIPT = "code/Q3/q3_m3_hub_spoke.py"


def covered_count(value: str) -> int:
    return len([x for x in str(value).split(";") if x.strip()])


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q3")
    warnings = ["Hub-spoke screening is a backup structure test, not the selected final shuttle plan."]
    stops = read_csv("candidate_stops.csv", ["stop_id", "node_id", "covered_buildings"])
    nodes = read_csv("network_nodes.csv", ["node_id", "x", "y"])
    edges = read_csv("road_edges.csv", ["edge_id", "from_node", "to_node", "length_m", "direction"])
    stops["covered_count"] = stops["covered_buildings"].apply(covered_count)
    hub = stops.sort_values("covered_count", ascending=False).iloc[0]
    graph = build_graph(edges)
    rows = []
    value_edges = {}
    for _, stop in stops.iterrows():
        dist, path_nodes, path_edges = shortest_path(graph, str(hub["node_id"]), str(stop["node_id"]))
        for edge_id in path_edges:
            value_edges[edge_id] = value_edges.get(edge_id, 0.0) + 1.0
        rows.append({
            "hub_stop_id": hub["stop_id"],
            "hub_node_id": hub["node_id"],
            "stop_id": stop["stop_id"],
            "node_id": stop["node_id"],
            "distance_m_proxy": round(float(dist), 3) if dist != float("inf") else None,
            "reachable": dist != float("inf"),
            "path_nodes": ";".join(path_nodes),
            "path_edges": ";".join(path_edges),
        })
    assignment = pd.DataFrame(rows)
    costs = assignment.groupby("hub_stop_id", as_index=False).agg(
        reachable_stops=("reachable", "sum"),
        avg_hub_distance_m=("distance_m_proxy", "mean"),
        max_hub_distance_m=("distance_m_proxy", "max"),
    )
    assignment_file = dirs["tables"] / "m3_hub_route_assignment.csv"
    costs_file = dirs["tables"] / "m3_route_costs.csv"
    assignment.to_csv(assignment_file, index=False, encoding="utf-8-sig")
    costs.to_csv(costs_file, index=False, encoding="utf-8-sig")
    fig1 = save_network_plot(nodes, edges, dirs["figures"] / "m3_hub_spoke_scheme.png", value_edges, "Q3 M3 Hub-Spoke Screening")
    fig2 = save_bar(assignment.sort_values("distance_m_proxy", ascending=False), "stop_id", "distance_m_proxy", dirs["figures"] / "m3_coverage_vs_cost.png", "Hub Distance by Stop", "stop", "distance proxy m")
    metrics = {
        "status": "success_with_warning",
        "hub_stop_id": str(hub["stop_id"]),
        "reachable_stops": int(costs.loc[0, "reachable_stops"]),
        "total_stops": int(len(stops)),
        "avg_hub_distance_m": round(float(costs.loc[0, "avg_hub_distance_m"]), 3),
        "max_hub_distance_m": round(float(costs.loc[0, "max_hub_distance_m"]), 3),
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m3_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m3_run.log", ["Q3 M3 hub-spoke screening completed.", f"Hub: {metrics['hub_stop_id']}"])
    return method_result(
        "M3",
        "hub_spoke_screening",
        "backup",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["workspace/data/data_clean/candidate_stops.csv", "workspace/data/data_clean/network_nodes.csv", "workspace/data/data_clean/road_edges.csv"],
        [assignment_file, costs_file, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
