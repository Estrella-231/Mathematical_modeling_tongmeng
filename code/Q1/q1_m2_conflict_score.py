from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.io_utils import read_csv, result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar, save_network_plot


SCRIPT = "code/Q1/q1_m2_conflict_score.py"


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q1")
    warnings = ["Conflict score is a link-level proxy, not a microscopic mixed-flow simulation."]
    nodes = read_csv("network_nodes.csv", ["node_id", "x", "y"])
    edges = read_csv("road_edges.csv", ["edge_id", "from_node", "to_node", "length_m", "width_m", "passable_modes", "bottleneck_flag"])
    flow_path = dirs["tables"] / "m1_link_flows.csv"
    flow_df = pd.read_csv(flow_path, encoding="utf-8-sig") if flow_path.exists() else pd.DataFrame(columns=["edge_id", "assigned_flow_mid"])
    flow_map = dict(zip(flow_df.get("edge_id", []), flow_df.get("assigned_flow_mid", [])))
    rows = []
    for _, edge in edges.iterrows():
        length = float(edge["length_m"])
        width = max(float(edge["width_m"]), 0.5)
        bottleneck = int(edge["bottleneck_flag"])
        modes = str(edge["passable_modes"])
        mode_factor = 1.5 if "car" in modes else 1.2
        flow_factor = 1.0 + float(flow_map.get(edge["edge_id"], 0.0)) / 3000.0
        conflict = length * mode_factor * (1.0 + 0.8 * bottleneck) * flow_factor / width
        rows.append({
            "edge_id": edge["edge_id"],
            "from_node": edge["from_node"],
            "to_node": edge["to_node"],
            "length_m": length,
            "width_m": width,
            "bottleneck_flag": bottleneck,
            "assigned_flow_mid": round(float(flow_map.get(edge["edge_id"], 0.0)), 3),
            "conflict_score": round(conflict, 4),
        })
    scores = pd.DataFrame(rows).sort_values("conflict_score", ascending=False)
    rank = scores.head(10).copy()
    score_file = dirs["tables"] / "m2_conflict_scores.csv"
    rank_file = dirs["tables"] / "m2_bottleneck_rank.csv"
    scores.to_csv(score_file, index=False, encoding="utf-8-sig")
    rank.to_csv(rank_file, index=False, encoding="utf-8-sig")
    fig1 = save_bar(rank, "edge_id", "conflict_score", dirs["figures"] / "m2_conflict_bar.png", "Top Conflict Score Links", "edge", "conflict score")
    fig2 = save_network_plot(nodes, edges, dirs["figures"] / "m2_conflict_map.png", dict(zip(scores["edge_id"], scores["conflict_score"])), "Q1 M2 Conflict Score Map")
    total_conflict = round(float(scores["conflict_score"].sum()), 4)
    top5_share = round(float(scores.head(5)["conflict_score"].sum() / max(total_conflict, 1e-9)), 4)
    metrics = {
        "status": "success_with_warning",
        "total_conflict_score": total_conflict,
        "top_edge": str(scores.iloc[0]["edge_id"]),
        "top_score": round(float(scores.iloc[0]["conflict_score"]), 4),
        "top5_share": top5_share,
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m2_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m2_run.log", ["Q1 M2 conflict score completed.", f"Top edge: {metrics['top_edge']}"])
    return method_result(
        "M2",
        "mixed_flow_conflict_score",
        "backup_validation",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["workspace/data/data_clean/road_edges.csv", "results/Q1/experiments/round1/tables/m1_link_flows.csv"],
        [score_file, rank_file, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
