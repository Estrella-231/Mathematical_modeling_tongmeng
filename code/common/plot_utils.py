from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["svg.fonttype"] = "none"


def save_bar(
    df: pd.DataFrame,
    x: str,
    y: str,
    path: Path,
    title: str,
    xlabel: str,
    ylabel: str,
    top_n: int | None = None,
) -> Path:
    plot_df = df.copy()
    if top_n is not None:
        plot_df = plot_df.head(top_n)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(plot_df[x].astype(str), plot_df[y].astype(float), color="#4C78A8")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return path


def save_network_plot(
    nodes: pd.DataFrame,
    edges: pd.DataFrame,
    path: Path,
    value_by_edge: dict[str, float] | None = None,
    title: str = "Network",
) -> Path:
    node_map = nodes.set_index("node_id")[["x", "y"]].to_dict("index")
    values = value_by_edge or {}
    vmax = max(values.values()) if values else 1.0
    fig, ax = plt.subplots(figsize=(10, 7))
    for _, edge in edges.iterrows():
        a = node_map.get(edge["from_node"])
        b = node_map.get(edge["to_node"])
        if not a or not b:
            continue
        val = values.get(edge["edge_id"], 0.0)
        width = 0.8 + 3.0 * (val / vmax if vmax else 0.0)
        color = "#D95F02" if val > 0 else "#BBBBBB"
        ax.plot([a["x"], b["x"]], [a["y"], b["y"]], color=color, linewidth=width, alpha=0.75)
    ax.scatter(nodes["x"], nodes["y"], s=15, color="#1B9E77", zorder=3)
    ax.set_title(title)
    ax.set_aspect("equal", adjustable="box")
    ax.invert_yaxis()
    ax.set_xlabel("map x")
    ax.set_ylabel("map y")
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=220, bbox_inches="tight")
    plt.close(fig)
    return path
