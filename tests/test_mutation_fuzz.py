"""Mutation, boundary, and fuzz tests for mycelium-desirepath-gestalt-graph."""
from __future__ import annotations

import random

from mycelium_desirepath_gestalt_graph import (
    MycelialGraph,
    check_gestalt_closure,
    mine_desire_paths,
)


def test_mutation_empty_inputs_and_self_route() -> None:
    g = MycelialGraph()
    self_res = g.find_resilient_paths("node", "node", k=3)
    assert self_res["reachable"] is True
    assert self_res["resilience_score"] == 1.0

    unreachable = g.find_resilient_paths("a", "b", k=3)
    assert unreachable["reachable"] is False
    assert unreachable["resilience_score"] == 0.0

    assert mine_desire_paths([])["macro_count"] == 0
    assert check_gestalt_closure({})["is_closed"] is False


def test_mutation_extreme_edge_weights() -> None:
    g = MycelialGraph()
    g.add_edge("a", "b", distance=0.0, pheromone=0.0, decay_rate=-1.0)
    g.evaporate(-5.0)
    res = g.find_resilient_paths("a", "b", k=0)
    assert res["reachable"] is True
    assert res["path_count"] == 1


def test_fuzz_mycelium_random_graphs() -> None:
    rng = random.Random(606)
    for _ in range(20):
        g = MycelialGraph()
        for _ in range(15):
            g.add_edge(
                f"n{rng.randint(0, 5)}",
                f"n{rng.randint(0, 5)}",
                distance=rng.uniform(0.1, 5.0),
                pheromone=rng.uniform(0.1, 5.0),
            )
        res = g.find_resilient_paths("n0", "n5", k=3)
        assert 0.0 <= res["resilience_score"] <= 1.0


def test_fuzz_desire_paths_random_traces() -> None:
    rng = random.Random(707)
    cmds = ["git", "pytest", "ruff", "mypy", "cargo", "build", ""]
    traces = [[rng.choice(cmds) for _ in range(rng.randint(0, 7))] for _ in range(20)]
    res = mine_desire_paths(traces, min_support=2, min_len=2, max_len=4)
    assert res["trace_count"] == 20
