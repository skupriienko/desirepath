"""Quickstart example for desirepath."""

from desirepath import build_mycelial_graph, check_gestalt_closure, mine_desire_paths

g = build_mycelial_graph(
    [
        {"source": "start", "target": "mid", "distance": 1.0, "pheromone": 2.0},
        {"source": "mid", "target": "end", "distance": 1.0, "pheromone": 2.0},
    ]
)
paths = g.find_resilient_paths("start", "end", k=2)
assert paths  # noqa: S101

macros = mine_desire_paths(
    [["git", "status", "pytest"], ["git", "status", "pytest"]], min_support=2
)  # noqa: E501
assert macros["macros"]  # noqa: S101

closure = check_gestalt_closure(
    {
        "sections": {
            "problem": True,
            "interface": True,
            "constraints": True,
            "verification": True,
            "rollback": True,
        }  # noqa: E501
    }
)
assert closure["is_closed"] is True  # noqa: S101
print("desirepath quickstart OK:", len(macros["macros"]))
