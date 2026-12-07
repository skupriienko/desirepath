# Mycelium Desire-Path & Gestalt Graph

Slime-mold pheromone-decay resilient graph router, CLI/tool-call desire-path macro miner, and Gestalt spec closure detector.

[![CI](https://github.com/skupriienko/mycelium-desirepath-gestalt-graph/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/mycelium-desirepath-gestalt-graph/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

Static dependency graphs ignore how workflows actually evolve under load, while informal specs frequently ship with dangling references and missing acceptance sections. `mycelium-desirepath-gestalt-graph` combines biologically inspired pheromone-decay k-shortest resilient routing, sequential desire-path macro mining from execution logs, and Gestalt structural closure checks.

| Module | Responsibility |
| :--- | :--- |
| `mycelium.py` | Pheromone-weighted resilient k-path router (`MycelialGraph`, `MycelialEdge`, `build_mycelial_graph`) |
| `desire_path.py` | Frequent sequential CLI/tool-call n-gram macro miner (`mine_desire_paths`) |
| `gestalt.py` | Specification structural closure and dangling-link detector (`check_gestalt_closure`) |
| `engine.py` | Unified graph audit pipeline (`run_graph_audit`) |
| `cli.py` | CLI with `mycelium-route`, `desire-paths`, `gestalt-check`, and `graph-audit` |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) |

## Installation

```bash
pip install "git+https://github.com/skupriienko/mycelium-desirepath-gestalt-graph.git"
```

## CLI Quickstart

```bash
python -m mycelium_desirepath_gestalt_graph.cli mycelium-route --source api --target db --k 3 --input graph.json
python -m mycelium_desirepath_gestalt_graph.cli desire-paths --min-support 2 --input traces.json
python -m mycelium_desirepath_gestalt_graph.cli gestalt-check --input spec.md
python -m mycelium_desirepath_gestalt_graph.cli graph-audit --input bundle.json
```

## Python API Quickstart

```python
from mycelium_desirepath_gestalt_graph import (
    build_mycelial_graph,
    mine_desire_paths,
    check_gestalt_closure,
)

traces = [["lint", "test", "build"], ["lint", "test", "build", "tag"]]
macros = mine_desire_paths(traces, min_support=2)
```

## MCP Server Configuration

`mycelium-desirepath-gestalt-graph` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `route_mycelium_paths`, `mine_desire_paths`, `check_gestalt_closure`, `run_graph_audit`, `check_license_status`.

```json
{
  "mcpServers": {
    "mycelium-desirepath-gestalt-graph": {
      "command": "mycelium-desirepath-gestalt-graph-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **Apache-2.0**. See [LICENSE](LICENSE) for full terms.
