# mycelium-desirepath-gestalt-graph

Zero-dependency OSS Apache-2.0 graph intelligence toolkit consolidating four BWI concepts:

1. **Mycelial Database & Project Mycelium (#186 / #164)** — Slime-mold pheromone-decay multi-path resilient graph router and knowledge link strengthener (`p(t) = p0 * exp(-decay * dt)`).
2. **Desire Paths Miner (#16 Path / Stezhka)** — Frequent contiguous n-gram miner over CLI and tool-call traces that recommends reusable macro shortcuts.
3. **Gestalt Closure Detector (#137)** — Structural completeness and loop-closure analyzer for technical specifications and component graphs.

## Quick Start

```bash
PYTHONPATH=src python -m mycelium_desirepath_gestalt_graph.cli mycelium-route --source start --target goal --input graph.json
PYTHONPATH=src python -m mycelium_desirepath_gestalt_graph.cli desire-paths --min-support 2 --input traces.json
PYTHONPATH=src python -m mycelium_desirepath_gestalt_graph.cli gestalt-check --input spec.json
PYTHONPATH=src python -m mycelium_desirepath_gestalt_graph.cli graph-audit --input bundle.json

# Start Stdio MCP Server (protocolVersion 2026-07-28)
PYTHONPATH=src python -m mycelium_desirepath_gestalt_graph.mcp_server
```

## Verification

```bash
PYTHONPATH=src pytest -W error
ruff check .
mypy --strict src
```
