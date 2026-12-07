---
name: mycelium-desirepath-gestalt-graph
description: OSS Apache-2.0 Slime-Mold Pheromone-Decay Resilient Graph Router, CLI Desire-Path Macro Miner, and Gestalt Spec Closure Detector.
---

# mycelium-desirepath-gestalt-graph

Route resilient multi-path knowledge and dependency graphs with pheromone decay, mine frequent CLI/tool-call sequences into macro shortcuts, and detect missing components or unclosed loops in specifications with zero runtime dependencies.

## CLI Usage

```bash
# Find top-k resilient mycelial paths with pheromone weighting
mycelium-desirepath-gestalt-graph mycelium-route --source api --target db --k 3 --input graph.json

# Mine frequent CLI/tool-call desire paths and recommend macros
mycelium-desirepath-gestalt-graph desire-paths --min-support 2 --max-len 4 --input traces.json

# Audit specification structural closure and missing components
mycelium-desirepath-gestalt-graph gestalt-check --input spec.json

# Run combined graph, desire-path, and gestalt audit
mycelium-desirepath-gestalt-graph graph-audit --input bundle.json

# Start MCP stdio JSON-RPC 2.0 server (protocol 2026-07-28)
mycelium-desirepath-gestalt-graph-mcp
```

## Consolidated Capabilities

1. `MYCELIUM-186-164`: Pheromone-decay resilient multi-path graph router and link strengthener.
2. `DESIRE-PATH-16`: Frequent contiguous n-gram miner recommending CLI/tool-call macros.
3. `GESTALT-137`: Structural closure and missing-component detector for specs and architectures.

## MCP Tools (`2026-07-28`)

- `route_mycelium_paths`: Compute top-k resilient paths and pheromone conductance.
- `mine_desire_paths`: Extract frequent CLI/tool sequences and macro recommendations.
- `check_gestalt_closure`: Score specification completeness and detect dangling components.
- `run_graph_audit`: Execute combined mycelium, desire-path, and gestalt audit.
- `check_license_status`: Report OSS Apache-2.0 license status.
