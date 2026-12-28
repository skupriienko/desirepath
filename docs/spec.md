# desirepath Technical Specification

**Version:** `0.1.1`  
**License:** `Apache-2.0`  
**Package:** `desirepath`

## 1. Problem & Scope

Detect brittle single-path workflows, repetitive CLI/tool-call sequences, and incomplete specs before handoff: pheromone-decay k-path graph router, n-gram desire-path macro miner, and Gestalt closure checker.

## 2. Module Architecture

- **`mycelium.py`**: Pheromone-weighted resilient k-path router (`MycelialGraph`, `MycelialEdge`, `build_mycelial_graph`).
- **`desire_path.py`**: Frequent sequential CLI/tool-call n-gram macro miner (`mine_desire_paths`).
- **`gestalt.py`**: Spec structural closure and dangling-link detector (`check_gestalt_closure`).
- **`engine.py`**: Unified graph audit pipeline (`run_graph_audit`).
- **`cli.py` & `mcp_server.py`**: CLI (`mycelium-route`, `desire-paths`, `gestalt-check`, `graph-audit`) and MCP server.

## 3. CLI & MCP Interface

- **CLI binary:** `desirepath` (subcommands: `mycelium-route`, `desire-paths`, `gestalt-check`, `graph-audit`)
- **MCP server:** `desirepath-mcp` (stdio JSON-RPC 2.0, protocol `2026-07-28`)

## 4. Invariants

- Zero third-party runtime dependencies (`dependencies = []`).
- Deterministic outputs for identical inputs.
- Strict type checking (`mypy --strict`) and zero-warning test suite (`pytest -q`).
