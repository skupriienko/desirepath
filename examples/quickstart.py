"""Quickstart example for desirepath."""
from desirepath import build_mycelial_graph, check_gestalt_closure, mine_desire_paths

g = build_mycelial_graph([
    {"source": "start", "target": "mid", "distance": 1.0, "pheromone": 2.0},
    {"source": "mid", "target": "end", "distance": 1.0, "pheromone": 2.0},
])
paths = g.find_resilient_paths("start", "end", k=2)
assert paths

macros = mine_desire_paths([["git", "status", "pytest"], ["git", "status", "pytest"]], min_support=2)
assert macros["macros"]

closure = check_gestalt_closure({
    "sections": {"problem": True, "interface": True, "constraints": True, "verification": True, "rollback": True}
})
assert closure["is_closed"] is True
print("desirepath quickstart OK:", len(macros["macros"]))
