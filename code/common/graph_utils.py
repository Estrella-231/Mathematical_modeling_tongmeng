from __future__ import annotations

import heapq
from collections import defaultdict
from typing import Any

import pandas as pd


def to_float(value: Any, default: float = 0.0) -> float:
    try:
        if pd.isna(value):
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def to_int(value: Any, default: int = 0) -> int:
    try:
        if pd.isna(value):
            return default
        return int(float(value))
    except (TypeError, ValueError):
        return default


def edge_generalized_cost(edge: dict[str, Any], width_scale: float = 1.0) -> float:
    length = max(to_float(edge.get("length_m")), 1.0)
    width = max(to_float(edge.get("width_m")) * width_scale, 0.5)
    bottleneck = to_int(edge.get("bottleneck_flag"))
    modes = str(edge.get("passable_modes", ""))
    width_penalty = max(0.0, 5.0 - width) * 0.08
    bottleneck_penalty = 0.25 if bottleneck else 0.0
    mode_penalty = 0.10 if "car" in modes else 0.0
    return length * (1.0 + width_penalty + bottleneck_penalty + mode_penalty)


def capacity_proxy(edge: dict[str, Any], width_scale: float = 1.0) -> float:
    width = max(to_float(edge.get("width_m")) * width_scale, 0.5)
    modes = str(edge.get("passable_modes", ""))
    mode_factor = 0.85 if "car" in modes else 1.0
    bottleneck_factor = 0.75 if to_int(edge.get("bottleneck_flag")) else 1.0
    return max(width * 180.0 * mode_factor * bottleneck_factor, 1.0)


def build_graph(edges: pd.DataFrame, width_scale: float = 1.0) -> dict[str, list[dict[str, Any]]]:
    graph: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for _, row in edges.iterrows():
        rec = row.to_dict()
        frm = str(rec["from_node"])
        to = str(rec["to_node"])
        item = {
            "to": to,
            "edge_id": str(rec["edge_id"]),
            "length_m": to_float(rec.get("length_m")),
            "cost": edge_generalized_cost(rec, width_scale=width_scale),
        }
        graph[frm].append(item)
        if str(rec.get("direction", "")).lower() in {"bidirectional", "two_way", "both"}:
            reverse = dict(item)
            reverse["to"] = frm
            graph[to].append(reverse)
    return graph


def shortest_path(
    graph: dict[str, list[dict[str, Any]]],
    origin: str,
    destination: str,
) -> tuple[float, list[str], list[str]]:
    queue: list[tuple[float, str, list[str], list[str]]] = [(0.0, origin, [origin], [])]
    best: dict[str, float] = {origin: 0.0}
    while queue:
        dist, node, nodes, edges = heapq.heappop(queue)
        if node == destination:
            return dist, nodes, edges
        if dist > best.get(node, float("inf")):
            continue
        for edge in graph.get(node, []):
            nxt = edge["to"]
            ndist = dist + float(edge["cost"])
            if ndist < best.get(nxt, float("inf")):
                best[nxt] = ndist
                heapq.heappush(queue, (ndist, nxt, nodes + [nxt], edges + [edge["edge_id"]]))
    return float("inf"), [], []
