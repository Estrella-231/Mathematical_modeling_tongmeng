from __future__ import annotations

import json
import platform
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

import pandas as pd

SEED = 2026
ROUND = "round1"
DATA_WARNINGS = [
    "Road length and width are map-scale assumptions; keep geometry sensitivity.",
    "Parking zones include confirmed, pending_confirm, and no_parking records.",
    "Candidate shuttle stops are pending confirmation.",
    "Shuttle fleet size is invalid unless shuttle boarding demand is calibrated.",
    "cost_per_km is missing; use relative vehicle-km cost only.",
]


def find_project_root() -> Path:
    for candidate in [Path.cwd(), *Path.cwd().parents]:
        if (candidate / "workspace" / "data" / "data_clean").exists():
            return candidate
    raise FileNotFoundError("Cannot locate project root containing workspace/data/data_clean")


ROOT = find_project_root()
DATA_DIR = ROOT / "workspace" / "data" / "data_clean"


def result_dirs(question: str) -> dict[str, Path]:
    base = ROOT / "results" / question / "experiments" / ROUND
    dirs = {
        "base": base,
        "tables": base / "tables",
        "figures": base / "figures",
        "metrics": base / "metrics",
        "logs": base / "logs",
    }
    for path in dirs.values():
        path.mkdir(parents=True, exist_ok=True)
    return dirs


def read_csv(name: str, required_columns: list[str] | None = None) -> pd.DataFrame:
    path = DATA_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Missing clean data file: {path}")
    df = pd.read_csv(path, encoding="utf-8")
    if required_columns:
        missing = [col for col in required_columns if col not in df.columns]
        if missing:
            raise ValueError(f"{name} missing required columns: {missing}")
    return df


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def write_log(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    timestamp = now_iso()
    content = "\n".join([f"[{timestamp}] {line}" for line in lines]) + "\n"
    path.write_text(content, encoding="utf-8")


def now_iso() -> str:
    tz = timezone(timedelta(hours=8))
    return datetime.now(tz).isoformat(timespec="seconds")


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT)).replace("\\", "/")
    except ValueError:
        return str(path).replace("\\", "/")


def start_timer() -> float:
    return time.perf_counter()


def elapsed_seconds(start: float) -> float:
    return round(time.perf_counter() - start, 4)


def method_result(
    method_id: str,
    method_name: str,
    role: str,
    script: str,
    status: str,
    elapsed: float,
    input_files: list[str],
    output_files: list[Path],
    figure_files: list[Path],
    metrics_summary: dict[str, Any],
    warnings: list[str] | None = None,
    errors: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "method_id": method_id,
        "method_name": method_name,
        "role": role,
        "script": script,
        "status": status,
        "execution_time_seconds": elapsed,
        "input_files": input_files,
        "output_files": [rel(p) for p in output_files],
        "figure_files": [rel(p) for p in figure_files],
        "metrics_summary": metrics_summary,
        "errors": errors or [],
        "warnings": warnings or [],
    }


def environment_summary() -> dict[str, Any]:
    return {
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "executable": sys.executable,
        "key_dependencies": ["pandas", "numpy", "matplotlib"],
    }


def write_run_summary(
    question: str,
    methods: list[dict[str, Any]],
    comparison: dict[str, Any],
    data_inputs: list[str],
) -> Path:
    dirs = result_dirs(question)
    payload = {
        "question": question,
        "round": ROUND,
        "execution_timestamp": now_iso(),
        "implementation_target": "python",
        "random_seed": SEED,
        "methods": methods,
        "comparison": comparison,
        "data_inputs": data_inputs,
        "environment": environment_summary(),
        "data_warnings": DATA_WARNINGS,
        "source_documents": [
            "planning/model_assumptions.md",
            "planning/symbol_table.md",
            "workspace/data/data_clean/data_quality_audit.md",
        ],
    }
    path = dirs["base"] / "run_summary.json"
    write_json(path, payload)
    return path
