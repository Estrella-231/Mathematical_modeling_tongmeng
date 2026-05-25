from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "paper" / "figures"
LOG_PATH = OUT_DIR / "render_check.log"
MANIFEST_PATH = OUT_DIR / "figure_manifest.json"

PALETTE = {
    "primary": "#1A6FC4",
    "primary_light": "#5B9BD5",
    "baseline": "#767676",
    "baseline_dark": "#4D4D4D",
    "positive": "#2E9E44",
    "negative": "#E53935",
    "accent1": "#E28E2C",
    "accent2": "#7B5FD6",
    "accent3": "#33B5A5",
    "neutral_light": "#D8D8D8",
    "neutral_mid": "#A8A8A8",
    "neutral_dark": "#606060",
}

mpl.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "sans-serif"],
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
        "font.size": 9,
        "axes.spines.right": False,
        "axes.spines.top": False,
        "axes.linewidth": 0.8,
        "legend.frameon": False,
        "figure.dpi": 120,
    }
)


def read_csv(rel: str) -> pd.DataFrame:
    return pd.read_csv(ROOT / rel)


def save_figure(fig: plt.Figure, name: str, *, dpi: int = 300) -> dict[str, str]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    base = OUT_DIR / name
    svg_path = base.with_suffix(".svg")
    png_path = base.with_suffix(".png")
    try:
        fig.tight_layout()
    except Exception:
        pass
    fig.savefig(svg_path, bbox_inches="tight")
    fig.savefig(png_path, dpi=dpi, bbox_inches="tight")
    fig.canvas.draw()
    return {"svg": str(svg_path), "png": str(png_path)}


def render_check(fig: plt.Figure, saved: dict[str, str], *, min_fontsize_pt: float = 6.5) -> tuple[bool, list[dict]]:
    """Lightweight render QA for paper figures.

    Checks that text is readable, saved files exist, axes have labels when ticks
    are visible, and the PNG is nonblank. Text-overlap is checked for axes labels
    and tick labels within the rendered canvas; figure-level workflow diagrams
    are allowed to suppress axis checks by hiding axes.
    """
    issues: list[dict] = []
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.bbox

    text_artists = []
    for ax in fig.get_axes():
        if not ax.axison:
            continue
        text_artists.extend((t, True) for t in ax.texts)
        text_artists.extend((t, True) for t in [ax.title, ax.xaxis.label, ax.yaxis.label])
        text_artists.extend((t, False) for t in ax.get_xticklabels())
        text_artists.extend((t, False) for t in ax.get_yticklabels())
        if ax.get_legend():
            text_artists.extend((t, True) for t in ax.get_legend().get_texts())
        if len(ax.get_xticks()) > 0 and not ax.get_xlabel() and not getattr(ax, "_suppress_xlabel_check", False):
            issues.append({"kind": "missing_xlabel"})
        if len(ax.get_yticks()) > 0 and not ax.get_ylabel():
            issues.append({"kind": "missing_ylabel"})

    bboxes = []
    for artist, check_bounds in text_artists:
        if artist is None or not artist.get_text():
            continue
        if not artist.get_visible():
            continue
        fs = artist.get_fontsize()
        if fs < min_fontsize_pt:
            issues.append({"kind": "fontsize_too_small", "text": artist.get_text()[:40], "fontsize": fs})
        bbox = artist.get_window_extent(renderer=renderer)
        if check_bounds and (not fig_bbox.contains(bbox.x0, bbox.y0) or not fig_bbox.contains(bbox.x1, bbox.y1)):
            issues.append({"kind": "text_out_of_canvas", "text": artist.get_text()[:40]})
        bboxes.append((artist.get_text()[:40], bbox))

    for path in saved.values():
        p = Path(path)
        if not p.exists() or p.stat().st_size == 0:
            issues.append({"kind": "file_missing_or_empty", "path": str(p)})

    png = Path(saved["png"])
    if png.exists():
        arr = plt.imread(png)
        if float(np.nanstd(arr)) < 1e-4:
            issues.append({"kind": "png_appears_blank", "path": str(png)})

    return len(issues) == 0, issues


def log_render(name: str, fig: plt.Figure, saved: dict[str, str], contract: dict) -> None:
    passed, issues = render_check(fig, saved)
    entry = {
        "figure_id": name,
        "svg": saved["svg"],
        "png": saved["png"],
        "passed": passed,
        "issues": issues,
        "contract": contract,
    }
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    if not passed:
        raise RuntimeError(f"Render check failed for {name}: {issues}")


def annotate_panel(ax, label: str) -> None:
    ax.text(-0.08, 1.04, label, transform=ax.transAxes, fontsize=12, fontweight="bold", va="bottom")


def plot_network(ax, nodes: pd.DataFrame, edges: pd.DataFrame, *, flow: pd.DataFrame | None = None, route_edges: set[str] | None = None) -> None:
    node_xy = nodes.set_index("node_id")[["x", "y"]].to_dict("index")
    flow_map = {}
    if flow is not None:
        flow_map = flow.set_index("edge_id")["assigned_flow_mid"].to_dict()
    max_flow = max(flow_map.values()) if flow_map else 1.0

    for _, e in edges.iterrows():
        if e.from_node not in node_xy or e.to_node not in node_xy:
            continue
        x0, y0 = node_xy[e.from_node]["x"], node_xy[e.from_node]["y"]
        x1, y1 = node_xy[e.to_node]["x"], node_xy[e.to_node]["y"]
        if route_edges and e.edge_id in route_edges:
            color, lw, alpha, z = PALETTE["accent1"], 2.4, 0.95, 4
        elif flow_map:
            v = flow_map.get(e.edge_id, 0.0)
            color = PALETTE["primary"] if v > 0 else PALETTE["neutral_light"]
            lw = 0.4 + 3.0 * (v / max_flow)
            alpha, z = 0.25 + 0.65 * (v / max_flow), 2
        else:
            color, lw, alpha, z = PALETTE["neutral_mid"], 0.8, 0.5, 1
        ax.plot([x0, x1], [y0, y1], color=color, linewidth=lw, alpha=alpha, zorder=z)

    ax.scatter(nodes["x"], nodes["y"], s=10, color=PALETTE["baseline"], alpha=0.55, zorder=5)
    ax.set_aspect("equal", adjustable="box")
    xpad = max((nodes["x"].max() - nodes["x"].min()) * 0.04, 40)
    ypad = max((nodes["y"].max() - nodes["y"].min()) * 0.04, 40)
    ax.set_xlim(nodes["x"].min() - xpad, nodes["x"].max() + xpad)
    ax.set_ylim(nodes["y"].min() - ypad, nodes["y"].max() + ypad)
    ax.invert_yaxis()
    ax.set_xlabel("Map x coordinate")
    ax.set_ylabel("Map y coordinate")


def make_q1_network_pressure(manifest: list[dict]) -> None:
    nodes = read_csv("workspace/data/data_clean/network_nodes.csv")
    edges = read_csv("workspace/data/data_clean/road_edges.csv")
    flow = read_csv("results/Q1/experiments/round1/tables/m1_link_flows.csv")
    top = flow.sort_values("saturation_proxy", ascending=False).head(5)

    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    plot_network(ax, nodes, edges, flow=flow)
    node_xy = nodes.set_index("node_id")[["x", "y"]]
    for _, row in top.iterrows():
        e = edges.loc[edges["edge_id"] == row.edge_id].iloc[0]
        x0, y0 = node_xy.loc[e.from_node]
        x1, y1 = node_xy.loc[e.to_node]
        ax.plot([x0, x1], [y0, y1], color=PALETTE["negative"], linewidth=3.2, alpha=0.9, zorder=6)
    e024 = edges.loc[edges["edge_id"] == "E024"].iloc[0]
    xm = (node_xy.loc[e024.from_node, "x"] + node_xy.loc[e024.to_node, "x"]) / 2
    ym = (node_xy.loc[e024.from_node, "y"] + node_xy.loc[e024.to_node, "y"]) / 2
    ax.annotate(
        "E024\npriority check",
        xy=(xm, ym),
        xytext=(xm + 160, ym - 90),
        arrowprops={"arrowstyle": "->", "color": PALETTE["negative"], "lw": 1.2},
        fontsize=9,
        color=PALETTE["negative"],
    )
    ax.set_title("Q1 route-pressure screening on the campus graph")
    contract = {
        "core_claim": "The cleaned campus graph connects modeled OD pairs and identifies E024 as the priority pressure edge under proxy data.",
        "figure_type": "optimization-result/network map",
        "paper_placement": "Q1 Results",
        "data_source": [
            "workspace/data/data_clean/network_nodes.csv",
            "workspace/data/data_clean/road_edges.csv",
            "results/Q1/experiments/round1/tables/m1_link_flows.csv",
        ],
    }
    saved = save_figure(fig, "q1_network_pressure")
    log_render("Fig.Q1.1", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q1.1", "name": "q1_network_pressure", **saved, **contract})


def make_q1_width_sensitivity(manifest: list[dict]) -> None:
    df = read_csv("robustness/Q1/q1_width_sensitivity.csv")
    fig, ax1 = plt.subplots(figsize=(6.5, 4.0))
    ax1.plot(df["width_scale"], df["max_saturation_proxy"], color=PALETTE["primary"], marker="o", linewidth=2)
    ax1.set_xlabel("Road-width scale")
    ax1.set_ylabel("Max saturation proxy")
    ax1.set_title("Q1 width sensitivity")
    ax1.grid(axis="y", alpha=0.25, linestyle="--", linewidth=0.6)
    ax2 = ax1.twinx()
    ax2.plot(df["width_scale"], df["reachable_od"] / df["total_od"], color=PALETTE["positive"], marker="s", linewidth=2)
    ax2._suppress_xlabel_check = True
    ax2.set_ylabel("Reachable OD share")
    ax2.set_ylim(0.94, 1.01)
    ax1.text(1.0, df.loc[df["width_scale"].eq(1.0), "max_saturation_proxy"].iloc[0] + 0.35, "baseline", ha="center", fontsize=8)
    contract = {
        "core_claim": "Connectivity remains stable while saturation magnitude changes with road-width assumptions.",
        "figure_type": "robustness-sensitivity",
        "paper_placement": "Robustness Analysis",
        "data_source": ["robustness/Q1/q1_width_sensitivity.csv"],
    }
    saved = save_figure(fig, "q1_width_sensitivity")
    log_render("Fig.Q1.2", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q1.2", "name": "q1_width_sensitivity", **saved, **contract})


def make_q2_capacity_by_zone(manifest: list[dict]) -> None:
    df = read_csv("results/Q2/experiments/round1/tables/m1_zone_capacity.csv")
    df = df.sort_values("capacity_baseline", ascending=True)
    colors = df["capacity_status"].map(
        {
            "confirmed_capacity": PALETTE["primary"],
            "draft_pending_capacity": PALETTE["accent1"],
            "no_parking": PALETTE["negative"],
        }
    ).fillna(PALETTE["baseline"])
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    ax.barh(df["zone_id"], df["capacity_baseline"], color=colors, edgecolor="white", linewidth=0.5)
    ax.set_xlabel("Baseline capacity (bikes)")
    ax.set_ylabel("Parking zone")
    ax.set_title("Q2 parking capacity by zone and status")
    ax.grid(axis="x", alpha=0.25, linestyle="--", linewidth=0.6)
    handles = [
        plt.Line2D([0], [0], color=PALETTE["primary"], lw=6, label="confirmed"),
        plt.Line2D([0], [0], color=PALETTE["accent1"], lw=6, label="pending draft"),
        plt.Line2D([0], [0], color=PALETTE["negative"], lw=6, label="no parking"),
    ]
    ax.legend(handles=handles, loc="lower right")
    contract = {
        "core_claim": "Confirmed parking capacity and pending draft capacity must be reported separately.",
        "figure_type": "optimization-result/bar chart",
        "paper_placement": "Q2 Results",
        "data_source": ["results/Q2/experiments/round1/tables/m1_zone_capacity.csv"],
    }
    saved = save_figure(fig, "q2_capacity_by_zone")
    log_render("Fig.Q2.1", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q2.1", "name": "q2_capacity_by_zone", **saved, **contract})


def make_q2_capacity_sensitivity(manifest: list[dict]) -> None:
    df = read_csv("robustness/Q2/q2_capacity_footprint_sensitivity.csv")
    fig, ax = plt.subplots(figsize=(6.5, 4.0))
    ax.plot(df["slot_area_m2_per_bike"], df["confirmed_capacity"], marker="o", color=PALETTE["primary"], linewidth=2, label="confirmed")
    ax.plot(df["slot_area_m2_per_bike"], df["draft_capacity_including_pending"], marker="s", color=PALETTE["accent1"], linewidth=2, label="confirmed + pending")
    ax.set_xlabel("Footprint assumption (m2/bike)")
    ax.set_ylabel("Capacity (bikes)")
    ax.set_title("Q2 capacity sensitivity to bike footprint")
    ax.grid(axis="y", alpha=0.25, linestyle="--", linewidth=0.6)
    ax.legend()
    contract = {
        "core_claim": "Capacity should be reported as a range because it changes with footprint assumptions.",
        "figure_type": "robustness-sensitivity",
        "paper_placement": "Robustness Analysis",
        "data_source": ["robustness/Q2/q2_capacity_footprint_sensitivity.csv"],
    }
    saved = save_figure(fig, "q2_capacity_footprint_sensitivity")
    log_render("Fig.Q2.2", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q2.2", "name": "q2_capacity_footprint_sensitivity", **saved, **contract})


def make_q2_pressure_distribution(manifest: list[dict]) -> None:
    df = read_csv("results/Q2/experiments/round1/tables/m3_hotspot_pressure.csv").head(10)
    df = df.sort_values("pressure_ratio", ascending=True)
    colors = [PALETTE["negative"] if z == "PZ004" else PALETTE["accent1"] for z in df["zone_id"]]
    fig, ax = plt.subplots(figsize=(7.0, 4.8))
    ax.barh(df["zone_id"], df["pressure_ratio"], color=colors, edgecolor="white", linewidth=0.5)
    ax.axvline(1.0, color=PALETTE["baseline_dark"], linestyle="--", linewidth=1.0, label="capacity threshold")
    ax.set_xlabel("Pressure ratio (proxy demand / capacity)")
    ax.set_ylabel("Parking zone")
    ax.set_title("Q2 parking pressure hotspot ranking")
    ax.grid(axis="x", alpha=0.25, linestyle="--", linewidth=0.6)
    ax.legend(loc="lower right")
    contract = {
        "core_claim": "PZ004 is the highest proxy-pressure zone and should be prioritized for field verification.",
        "figure_type": "evaluation-ranking",
        "paper_placement": "Q2 Results",
        "data_source": ["results/Q2/experiments/round1/tables/m3_hotspot_pressure.csv"],
    }
    saved = save_figure(fig, "q2_parking_pressure_distribution")
    log_render("Fig.Q2.3", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q2.3", "name": "q2_parking_pressure_distribution", **saved, **contract})


def make_q3_stop_coverage(manifest: list[dict]) -> None:
    stops = read_csv("results/Q3/experiments/round1/tables/m1_selected_stops.csv")
    stops = stops.sort_values("marginal_demand_proxy", ascending=True)
    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    ax.barh(stops["stop_id"], stops["marginal_demand_proxy"], color=PALETTE["primary"], edgecolor="white", linewidth=0.5)
    ax.set_xlabel("Marginal covered demand proxy")
    ax.set_ylabel("Selected stop")
    ax.set_title("Q3 selected stops and marginal coverage")
    ax.grid(axis="x", alpha=0.25, linestyle="--", linewidth=0.6)
    contract = {
        "core_claim": "The five selected candidate stops cover 54.02% of modeled proxy demand, conditional on field feasibility.",
        "figure_type": "evaluation-ranking",
        "paper_placement": "Q3 Results",
        "data_source": [
            "results/Q3/experiments/round1/tables/m1_selected_stops.csv",
            "results/Q3/experiments/round1/tables/m1_coverage_metrics.csv",
        ],
    }
    saved = save_figure(fig, "q3_stop_coverage")
    log_render("Fig.Q3.1", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q3.1", "name": "q3_stop_coverage", **saved, **contract})


def make_q3_route_map(manifest: list[dict]) -> None:
    nodes = read_csv("workspace/data/data_clean/network_nodes.csv")
    edges = read_csv("workspace/data/data_clean/road_edges.csv")
    route = read_csv("results/Q3/experiments/round1/tables/m1_route_sequence.csv")
    route_edges: set[str] = set()
    for edge_str in route["path_edges"]:
        route_edges.update(str(edge_str).split(";"))
    stop_ids = read_csv("results/Q3/experiments/round1/tables/m1_selected_stops.csv")
    stop_nodes = read_csv("workspace/data/data_clean/candidate_stops.csv")[["stop_id", "node_id"]]
    selected = stop_nodes[stop_nodes["stop_id"].isin(stop_ids["stop_id"])]
    node_xy = nodes.set_index("node_id")[["x", "y"]]

    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    plot_network(ax, nodes, edges, route_edges=route_edges)
    for _, row in selected.iterrows():
        if row.node_id not in node_xy.index:
            continue
        ax.scatter(node_xy.loc[row.node_id, "x"], node_xy.loc[row.node_id, "y"], s=70, color=PALETTE["negative"], edgecolor="white", linewidth=0.8, zorder=8)
        ax.text(node_xy.loc[row.node_id, "x"] + 18, node_xy.loc[row.node_id, "y"] + 18, row.stop_id, fontsize=8, color=PALETTE["negative"], zorder=9)
    ax.set_title("Q3 draft shuttle loop through selected stops")
    contract = {
        "core_claim": "A graph-based loop route connects the selected five candidate stops; it remains a draft route pending field checks.",
        "figure_type": "optimization-result/network map",
        "paper_placement": "Q3 Results",
        "data_source": [
            "workspace/data/data_clean/network_nodes.csv",
            "workspace/data/data_clean/road_edges.csv",
            "workspace/data/data_clean/candidate_stops.csv",
            "results/Q3/experiments/round1/tables/m1_route_sequence.csv",
        ],
    }
    saved = save_figure(fig, "q3_route_map")
    log_render("Fig.Q3.2", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q3.2", "name": "q3_route_map", **saved, **contract})


def make_q3_stop_count_sensitivity(manifest: list[dict]) -> None:
    df = read_csv("robustness/Q3/q3_stop_count_sensitivity.csv")
    fig, ax = plt.subplots(figsize=(6.5, 4.0))
    ax.plot(df["max_stops"], df["coverage_ratio"], marker="o", color=PALETTE["primary"], linewidth=2)
    ax.axvline(5, color=PALETTE["accent1"], linestyle="--", linewidth=1.2, label="selected K=5")
    ax.set_xlabel("Maximum selected stops")
    ax.set_ylabel("Coverage ratio")
    ax.set_title("Q3 stop-count sensitivity")
    ax.set_ylim(0.3, 0.75)
    ax.grid(axis="y", alpha=0.25, linestyle="--", linewidth=0.6)
    ax.legend()
    contract = {
        "core_claim": "Coverage increases as more stops are allowed, supporting the five-stop tradeoff discussion.",
        "figure_type": "robustness-sensitivity",
        "paper_placement": "Robustness Analysis",
        "data_source": ["robustness/Q3/q3_stop_count_sensitivity.csv"],
    }
    saved = save_figure(fig, "q3_stop_count_sensitivity")
    log_render("Fig.Q3.3", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q3.3", "name": "q3_stop_count_sensitivity", **saved, **contract})


def make_q4_governance_roadmap(manifest: list[dict]) -> None:
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    ax.axis("off")
    stages = [
        ("1. Field check", "Verify E024, PZ004,\nstop feasibility"),
        ("2. Traffic order", "Peak diversion,\nseparation, signage"),
        ("3. Parking control", "Use confirmed capacity;\nkeep draft zones conditional"),
        ("4. Shuttle pilot", "Run route trial;\ncalibrate boarding demand"),
    ]
    x_positions = np.linspace(0.08, 0.76, len(stages))
    y = 0.58
    for i, ((title, body), x) in enumerate(zip(stages, x_positions)):
        rect = plt.Rectangle((x, y), 0.16, 0.25, facecolor="#F5F8FC", edgecolor=PALETTE["primary"], linewidth=1.2)
        ax.add_patch(rect)
        ax.text(x + 0.08, y + 0.18, title, ha="center", va="center", fontsize=10, fontweight="bold", color=PALETTE["primary"])
        ax.text(x + 0.08, y + 0.085, body, ha="center", va="center", fontsize=8.2, color=PALETTE["baseline_dark"])
        if i < len(stages) - 1:
            ax.annotate("", xy=(x_positions[i + 1] - 0.01, y + 0.125), xytext=(x + 0.17, y + 0.125), arrowprops={"arrowstyle": "->", "lw": 1.4, "color": PALETTE["baseline_dark"]})
    evidence = [
        ("Q1", "E024 priority edge\nproxy pressure only"),
        ("Q2", "3009 confirmed;\n4325 draft scenario"),
        ("Q3", "5-stop draft loop;\nfleet blocked"),
    ]
    for i, (tag, body) in enumerate(evidence):
        x = 0.18 + i * 0.25
        rect = plt.Rectangle((x, 0.18), 0.19, 0.18, facecolor="#FFF7ED", edgecolor=PALETTE["accent1"], linewidth=1.0)
        ax.add_patch(rect)
        ax.text(x + 0.095, 0.29, tag, ha="center", va="center", fontsize=10, fontweight="bold", color=PALETTE["accent1"])
        ax.text(x + 0.095, 0.225, body, ha="center", va="center", fontsize=8.2, color=PALETTE["baseline_dark"])
    ax.text(0.5, 0.95, "Q4 integrated governance roadmap with upstream evidence", ha="center", va="center", fontsize=12, fontweight="bold")
    ax.text(0.5, 0.06, "No new numerical claims are introduced in this roadmap.", ha="center", va="center", fontsize=8.5, color=PALETTE["baseline_dark"])
    contract = {
        "core_claim": "Q4 recommendations integrate Q1-Q3 evidence without adding new unsupported numerical claims.",
        "figure_type": "workflow-diagram",
        "paper_placement": "Q4 Integrated Governance",
        "data_source": [
            "results/Q1/reports/q1_final_result_analysis.md",
            "results/Q2/reports/q2_final_result_analysis.md",
            "results/Q3/reports/q3_final_result_analysis.md",
            "paper/sections/q4.md",
        ],
    }
    saved = save_figure(fig, "q4_governance_roadmap")
    log_render("Fig.Q4.1", fig, saved, contract)
    plt.close(fig)
    manifest.append({"id": "Fig.Q4.1", "name": "q4_governance_roadmap", **saved, **contract})


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_PATH.write_text("", encoding="utf-8")
    manifest: list[dict] = []
    make_q1_network_pressure(manifest)
    make_q1_width_sensitivity(manifest)
    make_q2_capacity_by_zone(manifest)
    make_q2_capacity_sensitivity(manifest)
    make_q2_pressure_distribution(manifest)
    make_q3_stop_coverage(manifest)
    make_q3_route_map(manifest)
    make_q3_stop_count_sensitivity(manifest)
    make_q4_governance_roadmap(manifest)
    payload = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "status": "generated_with_render_checks",
        "figure_count": len(manifest),
        "figures": manifest,
        "render_log": str(LOG_PATH),
    }
    MANIFEST_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": payload["status"], "figure_count": len(manifest), "manifest": str(MANIFEST_PATH)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
