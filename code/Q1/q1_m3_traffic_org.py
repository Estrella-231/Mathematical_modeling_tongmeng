from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))

from common.io_utils import result_dirs, write_json, write_log, method_result, start_timer, elapsed_seconds
from common.plot_utils import save_bar


SCRIPT = "code/Q1/q1_m3_traffic_org.py"


def run() -> dict:
    start = start_timer()
    dirs = result_dirs("Q1")
    warnings = ["Draft intervention scenario only; final traffic measures need manual confirmation."]
    flow_file = dirs["tables"] / "m1_link_flows.csv"
    conflict_file = dirs["tables"] / "m2_conflict_scores.csv"
    if not flow_file.exists() or not conflict_file.exists():
        raise FileNotFoundError("Q1 M3 requires M1 link flows and M2 conflict scores.")
    flows = pd.read_csv(flow_file, encoding="utf-8-sig")
    conflicts = pd.read_csv(conflict_file, encoding="utf-8-sig")
    df = conflicts.merge(flows[["edge_id", "saturation_proxy"]], on="edge_id", how="left")
    df["saturation_proxy"] = df["saturation_proxy"].fillna(0.0)
    df["base_objective"] = 0.55 * df["conflict_score"] + 45.0 * df["saturation_proxy"]
    threshold = df["base_objective"].quantile(0.85)
    df["selected_for_draft_measure"] = df["base_objective"] >= threshold
    df["measure"] = df["selected_for_draft_measure"].map({True: "separation_or_time_window", False: "none"})
    df["plan_objective"] = df["base_objective"]
    df.loc[df["selected_for_draft_measure"], "plan_objective"] *= 0.88
    df["objective_reduction"] = df["base_objective"] - df["plan_objective"]
    solution = df.sort_values("base_objective", ascending=False)
    weights = []
    for conflict_weight in [0.35, 0.55, 0.75]:
        base = (conflict_weight * df["conflict_score"] + (1 - conflict_weight) * 100 * df["saturation_proxy"]).sum()
        plan_conflict = df["conflict_score"].where(~df["selected_for_draft_measure"], df["conflict_score"] * 0.88)
        plan = (conflict_weight * plan_conflict + (1 - conflict_weight) * 100 * df["saturation_proxy"]).sum()
        weights.append({
            "conflict_weight": conflict_weight,
            "base_objective": round(float(base), 4),
            "plan_objective": round(float(plan), 4),
            "improvement_pct": round(float((base - plan) / max(base, 1e-9) * 100), 4),
        })
    sensitivity = pd.DataFrame(weights)
    solution_file = dirs["tables"] / "m3_traffic_org_solution.csv"
    sensitivity_file = dirs["tables"] / "m3_weight_sensitivity.csv"
    solution.to_csv(solution_file, index=False, encoding="utf-8-sig")
    sensitivity.to_csv(sensitivity_file, index=False, encoding="utf-8-sig")
    fig1 = save_bar(solution.head(15), "edge_id", "base_objective", dirs["figures"] / "m3_selected_measures.png", "Draft Measure Candidate Edges", "edge", "base objective")
    fig2 = save_bar(sensitivity, "conflict_weight", "improvement_pct", dirs["figures"] / "m3_tradeoff_curve.png", "Weight Sensitivity", "conflict weight", "improvement percent")
    base_total = float(df["base_objective"].sum())
    plan_total = float(df["plan_objective"].sum())
    metrics = {
        "status": "success_with_warning",
        "base_objective": round(base_total, 4),
        "plan_objective": round(plan_total, 4),
        "improvement_pct": round((base_total - plan_total) / max(base_total, 1e-9) * 100, 4),
        "changed_edges": int(df["selected_for_draft_measure"].sum()),
        "warnings": warnings,
    }
    metrics_file = dirs["metrics"] / "m3_metrics.json"
    write_json(metrics_file, metrics)
    write_log(dirs["logs"] / "m3_run.log", ["Q1 M3 draft organization scenario completed.", f"Changed edges: {metrics['changed_edges']}"])
    return method_result(
        "M3",
        "multi_objective_traffic_organization",
        "backup_scenario",
        SCRIPT,
        "success_with_warning",
        elapsed_seconds(start),
        ["results/Q1/experiments/round1/tables/m1_link_flows.csv", "results/Q1/experiments/round1/tables/m2_conflict_scores.csv"],
        [solution_file, sensitivity_file, metrics_file],
        [fig1, fig2],
        metrics,
        warnings,
    )


if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
