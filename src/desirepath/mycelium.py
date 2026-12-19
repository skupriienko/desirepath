"""Slime-mold pheromone-decay multi-path resilient graph router (#186 / #164)."""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass, field
from typing import Any


@dataclass
class MycelialEdge:
    """Directed knowledge/routing edge with pheromone level and distance."""

    source: str
    target: str
    distance: float = 1.0
    pheromone: float = 1.0
    decay_rate: float = 0.05


@dataclass
class MycelialGraph:
    """Pheromone-decay multi-path resilient graph."""

    edges: list[MycelialEdge] = field(default_factory=list)

    def add_edge(
        self,
        source: str,
        target: str,
        distance: float = 1.0,
        pheromone: float = 1.0,
        decay_rate: float = 0.05,
    ) -> None:
        """Add a directed edge to the mycelial network."""
        self.edges.append(
            MycelialEdge(
                source=source,
                target=target,
                distance=max(float(distance), 1e-4),
                pheromone=max(float(pheromone), 1e-4),
                decay_rate=max(float(decay_rate), 0.0),
            )
        )

    def evaporate(self, dt: float) -> None:
        """Apply exponential pheromone decay over elapsed time dt."""
        elapsed = max(float(dt), 0.0)
        for edge in self.edges:
            edge.pheromone = max(edge.pheromone * math.exp(-edge.decay_rate * elapsed), 1e-4)

    def reinforce_path(self, path: list[str], deposit: float = 1.0) -> int:
        """Strengthen pheromone along all edges matching consecutive nodes in path."""
        amount = max(float(deposit), 0.0)
        reinforced = 0
        pairs = {(path[i], path[i + 1]) for i in range(max(len(path) - 1, 0))}
        for edge in self.edges:
            if (edge.source, edge.target) in pairs:
                edge.pheromone += amount
                reinforced += 1
        return reinforced

    def find_resilient_paths(
        self,
        source: str,
        target: str,
        k: int = 3,
        diversity_penalty: float = 10.0,
    ) -> dict[str, Any]:
        """Find up to k diverse paths ranked by pheromone-weighted conductance."""
        if source == target:
            return {
                "reachable": True,
                "path_count": 1,
                "paths": [{"path": [source], "cost": 0.0, "conductance": 1.0}],
                "resilience_score": 1.0,
            }

        k_limit = max(int(k), 1)
        penalties: dict[tuple[str, str], float] = {}
        found_paths: list[dict[str, Any]] = []
        seen_tuples: set[tuple[str, ...]] = set()

        adj: dict[str, list[MycelialEdge]] = {}
        for edge in self.edges:
            adj.setdefault(edge.source, []).append(edge)

        for _ in range(k_limit):
            dist: dict[str, float] = {source: 0.0}
            prev: dict[str, tuple[str, MycelialEdge]] = {}
            heap: list[tuple[float, str]] = [(0.0, source)]

            while heap:
                cur_cost, u = heapq.heappop(heap)
                if cur_cost > dist.get(u, math.inf):
                    continue
                if u == target:
                    break
                for edge in adj.get(u, []):
                    mult = penalties.get((edge.source, edge.target), 1.0)
                    cond = max(edge.pheromone, 1e-4) / max(edge.distance, 1e-4)
                    step_cost = (1.0 / cond) * mult
                    new_cost = cur_cost + step_cost
                    if new_cost < dist.get(edge.target, math.inf):
                        dist[edge.target] = new_cost
                        prev[edge.target] = (u, edge)
                        heapq.heappush(heap, (new_cost, edge.target))

            if target not in dist:
                break

            nodes: list[str] = []
            raw_conductance = 0.0
            cur = target
            while cur != source:
                u, edge = prev[cur]
                nodes.append(cur)
                raw_conductance += max(edge.pheromone, 1e-4) / max(edge.distance, 1e-4)
                penalties[(u, cur)] = penalties.get((u, cur), 1.0) * max(diversity_penalty, 1.0)
                cur = u
            nodes.append(source)
            nodes.reverse()

            path_key = tuple(nodes)
            if path_key in seen_tuples:
                break
            seen_tuples.add(path_key)

            found_paths.append(
                {
                    "path": nodes,
                    "cost": round(dist[target], 6),
                    "conductance": round(raw_conductance / max(len(nodes) - 1, 1), 6),
                }
            )

        resilience = min(len(found_paths) / float(k_limit), 1.0) if found_paths else 0.0
        return {
            "reachable": len(found_paths) > 0,
            "path_count": len(found_paths),
            "paths": found_paths,
            "resilience_score": round(resilience, 4),
        }
