"""Unified graph, desire-path, and Gestalt pipeline engine."""
from __future__ import annotations

from typing import Any

from .desire_path import mine_desire_paths
from .gestalt import check_gestalt_closure
from .mycelium import MycelialGraph


def build_mycelial_graph(raw_edges: list[dict[str, Any]]) -> MycelialGraph:
    """Construct a MycelialGraph from JSON-like edge dicts."""
    graph = MycelialGraph()
    for item in raw_edges:
        graph.add_edge(
            source=str(item["source"]),
            target=str(item["target"]),
            distance=float(item.get("distance", 1.0)),
            pheromone=float(item.get("pheromone", 1.0)),
            decay_rate=float(item.get("decay_rate", 0.05)),
        )
    return graph


def run_graph_audit(bundle: dict[str, Any]) -> dict[str, Any]:
    """Run integrated mycelium routing, desire-path mining, and Gestalt closure audit."""
    graph = build_mycelial_graph(list(bundle.get("edges", [])))
    dt = float(bundle.get("evaporate_dt", 0.0))
    if dt > 0.0:
        graph.evaporate(dt)

    source = str(bundle.get("source", ""))
    target = str(bundle.get("target", ""))
    k = int(bundle.get("k", 3))
    routing = (
        graph.find_resilient_paths(source, target, k=k)
        if source and target
        else {"reachable": False, "path_count": 0, "paths": [], "resilience_score": 0.0}
    )

    traces = [[str(step) for step in trace] for trace in bundle.get("traces", [])]
    desire = mine_desire_paths(
        traces,
        min_support=int(bundle.get("min_support", 2)),
        min_len=int(bundle.get("min_len", 2)),
        max_len=int(bundle.get("max_len", 4)),
    )

    spec = dict(bundle.get("spec", {}))
    gestalt = check_gestalt_closure(spec)

    return {
        "mycelium": routing,
        "desire_paths": desire,
        "gestalt": gestalt,
    }


def check_license_status() -> dict[str, str]:
    """Return OSS Apache-2.0 license metadata."""
    return {
        "package": "mycelium-desirepath-gestalt-graph",
        "license": "Apache-2.0",
        "model": "oss",
    }
