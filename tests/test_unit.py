"""Unit tests for MycelialGraph, Desire Paths miner, and Gestalt closure."""
from __future__ import annotations

import math

from mycelium_desirepath_gestalt_graph import (
    MycelialGraph,
    check_gestalt_closure,
    mine_desire_paths,
    run_graph_audit,
)


def test_mycelium_pheromone_evaporation_and_reinforcement() -> None:
    graph = MycelialGraph()
    graph.add_edge("a", "b", distance=1.0, pheromone=2.0, decay_rate=0.1)
    graph.add_edge("b", "c", distance=1.0, pheromone=2.0, decay_rate=0.1)
    graph.evaporate(10.0)
    assert math.isclose(graph.edges[0].pheromone, 2.0 * math.exp(-1.0), rel_tol=1e-6)
    reinforced = graph.reinforce_path(["a", "b", "c"], deposit=1.5)
    assert reinforced == 2
    assert graph.edges[0].pheromone > 2.0


def test_mycelium_resilient_multipath_routing() -> None:
    graph = MycelialGraph()
    graph.add_edge("start", "mid1", distance=1.0, pheromone=3.0)
    graph.add_edge("mid1", "goal", distance=1.0, pheromone=3.0)
    graph.add_edge("start", "mid2", distance=1.5, pheromone=1.5)
    graph.add_edge("mid2", "goal", distance=1.5, pheromone=1.5)
    res = graph.find_resilient_paths("start", "goal", k=2)
    assert res["reachable"] is True
    assert res["path_count"] == 2
    assert res["paths"][0]["path"] == ["start", "mid1", "goal"]
    assert res["paths"][1]["path"] == ["start", "mid2", "goal"]


def test_desire_paths_mines_frequent_macros() -> None:
    traces = [
        ["git status", "git diff", "pytest", "ruff check ."],
        ["git status", "git diff", "pytest"],
        ["git status", "git diff", "mypy src"],
    ]
    res = mine_desire_paths(traces, min_support=2, min_len=2, max_len=3)
    assert res["macro_count"] >= 2
    sigs = {m["macro_signature"] for m in res["macros"]}
    assert "git status -> git diff" in sigs
    assert "git status -> git diff -> pytest" in sigs


def test_gestalt_closure_complete_vs_incomplete() -> None:
    complete_spec = {
        "sections": {
            "problem": "x",
            "interface": "x",
            "constraints": "x",
            "verification": "x",
            "rollback": "x",
        },
        "components": ["ingest", "verify"],
        "links": [
            {"source": "ingest", "target": "verify"},
            {"source": "verify", "target": "ingest"},
        ],
    }
    res_ok = check_gestalt_closure(complete_spec)
    assert res_ok["is_closed"] is True
    assert res_ok["closure_score"] == 100.0

    incomplete_spec = {
        "sections": {"problem": "x"},
        "components": ["orphan", "sink"],
        "links": [{"source": "producer", "target": "sink"}],
    }
    res_bad = check_gestalt_closure(incomplete_spec)
    assert res_bad["is_closed"] is False
    assert "orphan" in res_bad["isolated_components"]
    assert "sink" in res_bad["dangling_consumers"]


def test_engine_run_graph_audit_with_evaporation() -> None:
    bundle = {
        "edges": [
            {"source": "a", "target": "b", "distance": 1.0, "pheromone": 2.0, "decay_rate": 0.1}
        ],
        "evaporate_dt": 5.0,
        "source": "a",
        "target": "b",
        "traces": [["git status", "pytest"], ["git status", "pytest"]],
        "spec": {"sections": {"problem": "ok"}},
    }
    res = run_graph_audit(bundle)
    assert res["mycelium"]["reachable"] is True
    assert res["desire_paths"]["macro_count"] == 1
    assert res["gestalt"]["is_closed"] is False
