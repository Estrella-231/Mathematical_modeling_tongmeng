from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.graph_utils import build_graph, capacity_proxy, shortest_path
from common.io_utils import read_csv, result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar, save_network_plot


SCRIPT = "code/Q1/q1_m1_graph_assignment.py"


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q1")
    warnings = ["Road lengths and widths are map-scale assumptions; saturation is a planning proxy."]
    nodes = read_csv("network_nodes.csv", ["node_id", "name", "x", "y"])
    edges = read_csv("road_edges.csv", ["edge_id", "from_node", "to_node", "length_m", "width_m", "direction", "passable_modes", "bottleneck_flag"])
    ods = read_csv("od_demand_scenarios.csv", ["scenario_id", "period", "origin", "destination", "demand_low", "demand_mid", "demand_high"])
    graph = build_graph(edges)
    node_ids = set(nodes["node_id"].astype(str))
    edge_lookup = edges.set_index("edge_id").to_dict("index")
    flow = {str(eid): 0.0 for eid in edges["edge_id"]}
    path_rows = []

    for _, od in ods.iterrows():
        origin = str(od["origin"])
        destination = str(od["destination"])
        demand = float(od["demand_mid"])
        if origin not in node_ids or destination not in node_ids:
            status, dist, path_nodes, path_edges = "missing_node", np.nan, [], []
        else:
            dist, path_nodes, path_edges = shortest_path(graph, origin, destination)
            status = "reachable" if path_edges else "unreachable"
        if status == "reachable":
            for edge_id in path_edges:
                flow[edge_id] = flow.get(edge_id, 0.0) + demand
        path_rows.append({
            "scenario_id": od["scenario_id"],
            "period": od["period"],
            "origin": origin,
            "destination": destination,
            "demand_mid": demand,
            "status": status,
            "path_cost_m_proxy": round(float(dist), 3) if np.isfinite(dist) else np.nan,
            "path_nodes": ";".join(path_nodes),
            "path_edges": ";".join(path_edges),
        })

    paths = pd.DataFrame(path_rows)
    link_rows = []
    for _, edge in edges.iterrows():
        rec = edge.to_dict()
        cap = capacity_proxy(rec)
        assigned = flow[str(edge["edge_id"])]
        link_rows.append({
            "edge_id": edge["edge_id"],
            "from_node": edge["from_node"],
            "to_node": edge["to_node"],
            "length_m": float(edge["length_m"]),
            "width_m": float(edge["width_m"]),
            "bottleneck_flag": int(edge["bottleneck_flag"]),
            "assigned_flow_mid": round(assigned, 3),
            "capacity_proxy": round(cap, 3),
            "saturation_proxy": round(assigned / cap, 4),
        })
    link_flows = pd.DataFrame(link_rows).sort_values("saturation_proxy", ascending=False)
    reachable = int((paths["status"] == "reachable").sum())
    total = int(len(paths))
    before_after = pd.DataFrame([{
        "scenario": "baseline_current_network",
        "reachable_od": reachable,
        "total_od": total,
        "avg_path_cost_m_proxy": round(float(paths.loc[paths["status"] == "reachable", "path_cost_m_proxy"].mean()), 3),
        "max_path_cost_m_proxy": round(float(paths.loc[paths["status"] == "reachable", "path_cost_m_proxy"].max()), 3),
        "max_saturation_proxy": round(float(link_flows["saturation_proxy"].max()), 4),
        "status": "baseline_only",
    }])

    path_file = dirs["tables"] / "m1_od_paths.csv"
    flow_file = dirs["tables"] / "m1_link_flows.csv"
    metrics_table = dirs["tables"] / "m1_before_after_metrics.csv"
    paths.to_csv(path_file, index=False, encoding="utf-8-sig")
    link_flows.to_csv(flow_file, index=False, encoding="utf-8-sig")
    before_after.to_csv(metrics_table, index=False, encoding="utf-8-sig")

    fig1 = save_network_plot(nodes, edges, dirs["figures"] / "m1_network_paths.png", dict(zip(link_flows["edge_id"], link_flows["assigned_flow_mid"])), "Q1 M1 Assigned Link Flow")
    fig2 = save_bar(link_flows, "edge_id", "saturation_proxy", dirs["figures"] / "m1_link_saturation.png", "Top Link Saturation Proxies", "edge", "saturation proxy", top_n=15)

    metrics = {
        "status": "success_with_warning",
        "reachable_od": reachable,
        "total_od": total,
        "avg_path_cost_m_proxy": before_after.loc[0, "avg_path_cost_m_proxy"],
        "max_path_cost_m_proxy": before_after.loc[0, "max_path_cost_m_proxy"],
        "max_saturation_proxy": before_after.loc[0, "max_saturation_proxy"],
        "top_saturation_edge": str(link_flows.iloc[0]["edge_id"]),
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m1_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m1_run.log", ["Q1 M1 graph assignment completed.", f"Reachable OD: {reachable}/{total}"])
    return method_result(
        "M1",
        "link_cost_graph_assignment",
        "chosen",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["workspace/data/data_clean/network_nodes.csv", "workspace/data/data_clean/road_edges.csv", "workspace/data/data_clean/od_demand_scenarios.csv"],
        [path_file, flow_file, metrics_table, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
