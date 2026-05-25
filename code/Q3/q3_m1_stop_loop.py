from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.graph_utils import build_graph, shortest_path
from common.io_utils import read_csv, result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar, save_network_plot


SCRIPT = "code/Q3/q3_m1_stop_loop.py"
MAX_STOPS = 5


def parse_buildings(value: str) -> list[str]:
    return [item.strip() for item in str(value).split(";") if item.strip()]


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q3")
    warnings = ["All candidate stops are pending confirmation; selected stops are preliminary."]
    stops = read_csv("candidate_stops.csv", ["stop_id", "node_id", "name", "feasible", "interference_level", "covered_buildings"])
    buildings = read_csv("building_demand.csv", ["building_id", "population_proxy", "peak_period_weight"])
    nodes = read_csv("network_nodes.csv", ["node_id", "x", "y"])
    edges = read_csv("road_edges.csv", ["edge_id", "from_node", "to_node", "length_m", "width_m", "direction"])
    demand = buildings.assign(
        demand_proxy=pd.to_numeric(buildings["population_proxy"], errors="coerce").fillna(0.0)
        * pd.to_numeric(buildings["peak_period_weight"], errors="coerce").fillna(1.0)
    ).set_index("building_id")["demand_proxy"].to_dict()
    feasible = stops[stops["feasible"].astype(str).str.lower() != "no"].copy()
    selected_rows = []
    covered: set[str] = set()
    for _ in range(min(MAX_STOPS, len(feasible))):
        best_idx = None
        best_gain = -1.0
        for idx, stop in feasible.iterrows():
            if stop["stop_id"] in [r["stop_id"] for r in selected_rows]:
                continue
            blds = parse_buildings(stop["covered_buildings"])
            gain = sum(float(demand.get(b, 0.0)) for b in blds if b not in covered)
            if gain > best_gain:
                best_idx, best_gain = idx, gain
        if best_idx is None or best_gain <= 0:
            break
        stop = feasible.loc[best_idx]
        blds = parse_buildings(stop["covered_buildings"])
        covered.update(blds)
        selected_rows.append({
            "stop_id": stop["stop_id"],
            "node_id": stop["node_id"],
            "name": stop["name"],
            "feasible": stop["feasible"],
            "interference_level": stop["interference_level"],
            "covered_buildings": ";".join(blds),
            "marginal_demand_proxy": round(best_gain, 3),
        })
    selected = pd.DataFrame(selected_rows)
    graph = build_graph(edges)
    route_rows = []
    if not selected.empty:
        remaining = selected["stop_id"].tolist()
        stop_node = dict(zip(selected["stop_id"], selected["node_id"]))
        current = remaining.pop(0)
        order = [current]
        while remaining:
            best = None
            best_dist = float("inf")
            for candidate in remaining:
                dist, _, _ = shortest_path(graph, str(stop_node[current]), str(stop_node[candidate]))
                if dist < best_dist:
                    best, best_dist = candidate, dist
            current = best
            remaining.remove(best)
            order.append(best)
        if len(order) > 1:
            order.append(order[0])
        for i in range(len(order) - 1):
            a, b = order[i], order[i + 1]
            dist, nodes_path, edges_path = shortest_path(graph, str(stop_node[a]), str(stop_node[b]))
            route_rows.append({
                "seq": i + 1,
                "from_stop": a,
                "to_stop": b,
                "from_node": stop_node[a],
                "to_node": stop_node[b],
                "path_cost_m_proxy": round(float(dist), 3),
                "path_nodes": ";".join(nodes_path),
                "path_edges": ";".join(edges_path),
            })
    route = pd.DataFrame(route_rows)
    total_demand = sum(float(v) for v in demand.values())
    covered_demand = sum(float(demand.get(b, 0.0)) for b in covered)
    coverage = pd.DataFrame([{
        "selected_stop_count": len(selected),
        "covered_building_count": len(covered),
        "covered_demand_proxy": round(covered_demand, 3),
        "total_building_demand_proxy": round(total_demand, 3),
        "coverage_ratio": round(covered_demand / max(total_demand, 1e-9), 4),
        "route_cost_m_proxy": round(float(route["path_cost_m_proxy"].sum()), 3) if not route.empty else 0.0,
    }])
    selected_file = dirs["tables"] / "m1_selected_stops.csv"
    route_file = dirs["tables"] / "m1_route_sequence.csv"
    coverage_file = dirs["tables"] / "m1_coverage_metrics.csv"
    selected.to_csv(selected_file, index=False, encoding="utf-8-sig")
    route.to_csv(route_file, index=False, encoding="utf-8-sig")
    coverage.to_csv(coverage_file, index=False, encoding="utf-8-sig")
    fig1 = save_bar(selected, "stop_id", "marginal_demand_proxy", dirs["figures"] / "m1_stop_coverage.png", "Selected Stop Marginal Demand", "stop", "demand proxy") if not selected.empty else dirs["figures"] / "m1_stop_coverage.png"
    value_edges = {}
    for _, row in route.iterrows():
        for edge_id in str(row.get("path_edges", "")).split(";"):
            if edge_id:
                value_edges[edge_id] = value_edges.get(edge_id, 0.0) + 1.0
    fig2 = save_network_plot(nodes, edges, dirs["figures"] / "m1_route_map.png", value_edges, "Q3 M1 Draft Shuttle Loop")
    metrics = {
        "status": "success_with_warning",
        "selected_stop_count": int(len(selected)),
        "coverage_ratio": float(coverage.loc[0, "coverage_ratio"]),
        "selected_stop_ids": selected["stop_id"].tolist(),
        "route_cost_m_proxy": float(coverage.loc[0, "route_cost_m_proxy"]),
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m1_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m1_run.log", ["Q3 M1 stop-loop completed.", f"Selected stops: {metrics['selected_stop_ids']}"])
    return method_result(
        "M1",
        "set_covering_stop_selection_loop",
        "chosen_spatial_baseline",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["workspace/data/data_clean/candidate_stops.csv", "workspace/data/data_clean/building_demand.csv", "workspace/data/data_clean/network_nodes.csv", "workspace/data/data_clean/road_edges.csv"],
        [selected_file, route_file, coverage_file, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
