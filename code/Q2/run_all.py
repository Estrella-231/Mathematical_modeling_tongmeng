from __future__ import annotations

import sys
from pathlib import Path

ROOT = next(p for p in [Path.cwd(), *Path.cwd().parents] if (p / "workspace" / "data" / "data_clean").exists())
sys.path.insert(0, str(ROOT / "code"))
sys.path.insert(0, str(Path(__file__).parent))

from common.io_utils import write_run_summary
from q2_m1_spatial_capacity import run as run_m1
from q2_m2_capacity_allocation import run as run_m2
from q2_m3_hotspot_pressure import run as run_m3


def main() -> None:
    methods = [run_m1(), run_m2(), run_m3()]
    comparison = {
        "baseline_method": "M1",
        "allocation_method": "M2",
        "hotspot_method": "M3",
        "confirmed_capacity": methods[0]["metrics_summary"].get("confirmed_capacity"),
        "draft_capacity_including_pending": methods[0]["metrics_summary"].get("draft_capacity_including_pending"),
        "warnings": ["Confirmed capacity and draft capacity must be reported separately."],
    }
    write_run_summary(
        "Q2",
        methods,
        comparison,
        [
            "workspace/data/data_clean/parking_zones.csv",
            "workspace/data/data_clean/building_demand.csv",
        ],
    )


if __name__ == "__main__":
    main()
