"""Property-based invariant tests for mycelium, desire paths, and gestalt."""
from __future__ import annotations

import random

from mycelium_desirepath_gestalt_graph import (
    MycelialGraph,
    check_gestalt_closure,
    mine_desire_paths,
)


def test_property_evaporation_is_non_increasing() -> None:
    graph = MycelialGraph()
    graph.add_edge("a", "b", distance=1.0, pheromone=5.0, decay_rate=0.2)
    prev = graph.edges[0].pheromone
    for _ in range(5):
        graph.evaporate(1.0)
        assert 1e-4 <= graph.edges[0].pheromone <= prev
        prev = graph.edges[0].pheromone


def test_property_desire_path_savings_positive() -> None:
    traces = [["a", "b", "c"], ["a", "b", "d"], ["a", "b", "c"]]
    res = mine_desire_paths(traces, min_support=2)
    for macro in res["macros"]:
        assert macro["support"] >= 2
        assert macro["length"] >= 2
        assert macro["step_savings"] == (macro["length"] - 1) * macro["support"]


def test_property_gestalt_score_bounded_0_to_100() -> None:
    rng = random.Random(55)
    sections_pool = ["problem", "interface", "constraints", "verification", "rollback"]
    for _ in range(15):
        chosen = {s: "ok" for s in sections_pool if rng.random() < 0.6}
        comps = [f"c{i}" for i in range(rng.randint(0, 5))]
        links = [
            {"source": rng.choice(comps), "target": rng.choice(comps)}
            for _ in range(rng.randint(0, 6))
            if comps
        ]
        res = check_gestalt_closure({"sections": chosen, "components": comps, "links": links})
        assert 0.0 <= res["closure_score"] <= 100.0
