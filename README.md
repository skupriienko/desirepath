# desirepath

[![CI](https://github.com/skupriienko/desirepath/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/desirepath/actions/workflows/ci.yml) ![Version v0.1.1](https://img.shields.io/badge/version-v0.1.1-blue.svg) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

`desirepath` is a zero-dependency deterministic CLI, Python SDK, and Stdio MCP tool designed for reproducible local verification with zero external telemetry.

## The Problem
Detect brittle single-path workflows, repetitive CLI/tool-call sequences, and incomplete specs before handoff: pheromone-decay k-path graph router, n-gram desire-path macro miner, and Gestalt closure checker.

## Installation

```bash
pip install -e .
```

## Quickstart

Run the verified quickstart script:

```bash
python examples/quickstart.py
desirepath --help
```

```python
"""Quickstart example for desirepath."""

from desirepath import build_mycelial_graph, check_gestalt_closure, mine_desire_paths

g = build_mycelial_graph(
    [
        {"source": "start", "target": "mid", "distance": 1.0, "pheromone": 2.0},
        {"source": "mid", "target": "end", "distance": 1.0, "pheromone": 2.0},
    ]
)
paths = g.find_resilient_paths("start", "end", k=2)
assert paths

macros = mine_desire_paths(
    [["git", "status", "pytest"], ["git", "status", "pytest"]], min_support=2
)
assert macros["macros"]

closure = check_gestalt_closure(
    {
        "sections": {
            "problem": True,
            "interface": True,
            "constraints": True,
            "verification": True,
            "rollback": True,
        }
    }
)
assert closure["is_closed"] is True
print("desirepath quickstart OK:", len(macros["macros"]))
```

## Technical Architecture & Specialist Reference

See [docs/spec.md](docs/spec.md) for the full specification.

| Component | Responsibility |
| :--- | :--- |
| `mycelium.py` | Pheromone-weighted resilient k-path router (`MycelialGraph`, `MycelialEdge`, `build_mycelial_graph`). |
| `desire_path.py` | Frequent sequential CLI/tool-call n-gram macro miner (`mine_desire_paths`). |
| `gestalt.py` | Spec structural closure and dangling-link detector (`check_gestalt_closure`). |
| `engine.py` | Unified graph audit pipeline (`run_graph_audit`). |
| `cli.py` & `mcp_server.py` | CLI (`mycelium-route`, `desire-paths`, `gestalt-check`, `graph-audit`) and MCP server. |

- **CLI subcommands:** `mycelium-route`, `desire-paths`, `gestalt-check`, `graph-audit`
- **MCP server:** `desirepath-mcp` (stdio JSON-RPC 2.0)

## Competitive Comparison Matrix

| Dimension | Distributed Graph DBs (Neo4j) | Ad-Hoc Log Scripts | `desirepath` |
| :--- | :--- | :--- | :--- |
| Pheromone-Weighted k-Path Routing | Custom Cypher | No | Yes (`MycelialGraph`) |
| N-Gram Desire-Path Macro Mining | No | Custom | Built-in (`mine_desire_paths`) |
| Runtime Dependencies | JVM / Server | Varies | Zero (Python stdlib + MCP) |

## When NOT to Use

- You need a distributed graph database (Neo4j) or GPU-accelerated GNN training.
- Your execution traces lack discrete tool/command tokens.
- You want automated prose rewriting rather than structural section-closure checks.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/
