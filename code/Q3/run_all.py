from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(Path(__file__).parent))

from common.io_utils import write_run_summary
from q3_m1_stop_loop import run as run_m1
from q3_m2_timetable_fleet import run as run_m2
from q3_m3_hub_spoke import run as run_m3


def main() -> None:
    methods = [run_m1(), run_m2(), run_m3()]
    comparison = {
        "spatial_baseline": "M1",
        "service_baseline": "M2",
        "backup_structure": "M3",
        "m2_fleet_status": methods[1]["metrics_summary"].get("fleet_estimate_status"),
        "warnings": ["Q3 M2 must remain blocked until shuttle boarding demand is calibrated."],
    }
    write_run_summary(
        "Q3",
        methods,
        comparison,
        [
            "workspace/data/data_clean/candidate_stops.csv",
            "workspace/data/data_clean/building_demand.csv",
            "workspace/data/data_clean/network_nodes.csv",
            "workspace/data/data_clean/road_edges.csv",
            "workspace/data/data_clean/shuttle_params.csv",
            "workspace/data/data_clean/od_demand_scenarios.csv",
        ],
    )


if __name__ == "__main__":
    main()
