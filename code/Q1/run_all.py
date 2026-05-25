from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(Path(__file__).parent))

from common.io_utils import write_run_summary
from q1_m1_graph_assignment import run as run_m1
from q1_m2_conflict_score import run as run_m2
from q1_m3_traffic_org import run as run_m3


def main() -> None:
    methods = [run_m1(), run_m2(), run_m3()]
    comparison = {
        "baseline_method": "M1",
        "validation_method": "M2",
        "scenario_method": "M3",
        "m3_improvement_pct": methods[2]["metrics_summary"].get("improvement_pct"),
        "warnings": ["M3 is a draft intervention scenario, not a finalized traffic plan."],
    }
    write_run_summary(
        "Q1",
        methods,
        comparison,
        [
            "workspace/data/data_clean/network_nodes.csv",
            "workspace/data/data_clean/road_edges.csv",
            "workspace/data/data_clean/od_demand_scenarios.csv",
        ],
    )


if __name__ == "__main__":
    main()
