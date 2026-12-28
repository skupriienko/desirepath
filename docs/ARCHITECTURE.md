# desirepath — Architecture

`desirepath` (`v0.1.2`) is a zero-dependency Python `>=3.11` deterministic graph-routing, macro-mining, and spec-closure engine with a CLI (`desirepath`) and stdio MCP server (`desirepath-mcp`, `2026-07-28`). It detects brittle single-path workflows via **pheromone-weighted resilient k-path routing** (`mycelium.py`), mines repetitive CLI/tool-call sequences via **n-gram desire-path macro mining** (`desire_path.py`), and verifies specification completeness via **Gestalt closure checking** (`gestalt.py`).

## System Topology & Dataflow

```text
+-------------------------------------------------------------------------+
|              Caller: Developer / CI Gate / AI Coding Agent              |
|  `desirepath mycelium-route | desire-paths | gestalt-check | audit`     |
|  `desirepath-mcp` (Stdio JSON-RPC 2.0 MCP, 2026-07-28)                  |
+------------------------------------+------------------------------------+
                                     |
                                     v
+-------------------------------------------------------------------------+
|                src/desirepath/engine.py (`run_graph_audit`)             |
|   Unified pipeline orchestrating all three deterministic analyzers      |
+------------------------------------+------------------------------------+
                                     |
        +----------------------------+----------------------------+
        |                            |                            |
        v                            v                            v
+------------------+      +---------------------+      +------------------+
|  mycelium.py     |      |  desire_path.py     |      |  gestalt.py      |
|  MycelialGraph   |      |  mine_desire_paths  |      |  check_gestalt_  |
|  MycelialEdge    |      |  (frequent n-gram   |      |  closure()       |
|  build_mycelial_ |      |   CLI/tool-call     |      |  (required spec  |
|  graph()         |      |   macro mining,     |      |   sections &     |
|  find_resilient_ |      |   min_support=2)    |      |   dangling links)|
|  paths(s, t, k)  |      |                     |      |                  |
+--------+---------+      +----------+----------+      +--------+---------+
         |                           |                          |
         +-------------+-------------+-------------+------------+
                       |                           |
                       v                           v
             +-----------------------------------------------+
             |  Deterministic JSON Reports & Exit Codes      |
             |  cli.py (4 cmds) & mcp_server.py (stdio MCP)  |
             +-----------------------------------------------+
```

## Module Breakdown

### 1. `src/desirepath/mycelium.py` — Pheromone-Weighted k-Path Router
- **`MycelialEdge`** & **`MycelialGraph`**: Represents weighted workflow graphs with `source`, `target`, `distance`, and `pheromone` attributes.
- **`build_mycelial_graph(edges)`**: Constructs a typed `MycelialGraph` from edge dictionaries.
- **`find_resilient_paths(source, target, k=2)`**: Discovers up to `k` resilient alternative paths balancing distance and pheromone reinforcement so single-point-of-failure workflows are exposed early.

### 2. `src/desirepath/desire_path.py` — N-Gram Desire-Path Macro Miner
- **`mine_desire_paths(traces, min_support=2)`**: Scans discrete CLI/tool-call execution traces (e.g., `[["git", "status", "pytest"], ["git", "status", "pytest"]]`) to surface frequent sequential n-gram macros meeting `min_support`.

### 3. `src/desirepath/gestalt.py` — Gestalt Structural Closure Checker
- **`check_gestalt_closure(spec)`**: Audits whether a specification declares all required structural sections (`problem`, `interface`, `constraints`, `verification`, `rollback`) and detects dangling links, returning `is_closed: bool`.

### 4. `src/desirepath/engine.py`, `cli.py`, and `mcp_server.py`
- **`engine.py`**: Exposes `run_graph_audit()` combining routing, macro mining, and closure checks.
- **`cli.py`**: 4 CLI subcommands (`mycelium-route`, `desire-paths`, `gestalt-check`, `graph-audit`).
- **`mcp_server.py`**: Zero-dependency stdio JSON-RPC 2.0 MCP server (`desirepath-mcp`, `2026-07-28`).

## CLI Subcommand Surface

| Subcommand | Purpose | Underlying Module |
| :--- | :--- | :--- |
| `mycelium-route` | Find resilient k-paths weighted by distance & pheromone | `mycelium.py` |
| `desire-paths` | Mine frequent n-gram CLI/tool-call macros | `desire_path.py` |
| `gestalt-check` | Verify required spec sections & dangling links | `gestalt.py` |
| `graph-audit` | Run unified routing, macro, and closure audit | `engine.py` |

## Design Invariants

- **Zero Runtime Dependencies:** Built strictly on Python `>=3.11` stdlib (`dependencies = []`)—no Neo4j JVM, Pandas, or PyTorch GNN stack.
- **Deterministic Offline Analysis:** Zero external network telemetry; identical edge lists, traces, and specs always yield identical outputs.
- **Discrete Trace Contract:** `mine_desire_paths()` operates on discrete tokenized command/tool sequences meeting explicit `min_support` thresholds.
- **Strict Type Safety:** Verified via `mypy --strict`, `ruff` (`E`, `F`, `I`, `UP`, `B`, `SIM`), and `py.typed` PEP 561 marker.

## Failure Modes & Effects Analysis (AIAG-VDA FMEA)

| ID | Failure Mode | Potential Effect | Severity (1-10) | Mitigation |
| :--- | :--- | :--- | :---: | :--- |
| **FM-01** | Single-path workflow breaks | Complete pipeline outage | 8 | `find_resilient_paths(..., k=2)` exposes fallback paths |
| **FM-02** | Repetitive manual CLI sequences | Wasted agent turns & tokens | 6 | `mine_desire_paths()` surfaces reusable n-gram macros |
| **FM-03** | Incomplete spec handed off (`no rollback`) | Unrecoverable deploy incident | 9 | `check_gestalt_closure()` fails closed (`is_closed=False`) |
| **FM-04** | Empty or non-discrete traces | No meaningful macro output | 5 | Documented in `When NOT to Use` |
| **FM-05** | Million-node graph passed in-memory | High memory / slow traversal | 7 | Explicit non-goal; use Neo4j for huge distributed graphs |
| **FM-06** | Heavy JVM/server setup blocks CI | Workflow audit skipped | 6 | Zero runtime dependencies (`dependencies = []`) |

## Operational Boundaries

- **Best Fit:** Local workflow resilience checks, discrete CLI/tool-call macro discovery, and specification completeness gating inside CI/CD or AI agent loops.
- **Not a Replacement For:** Distributed graph databases (`Neo4j`), GPU-accelerated GNN training, or automated prose rewriting.

## Verification & Quality Gates

- `pytest -q` (configured in `pyproject.toml`, `pythonpath = ["src", "."]`).
- `ruff check src tests` (line-length 100, Python 3.11 target).
- `mypy --strict src/desirepath`.

## Python Package Entrypoints

- `desirepath = "desirepath.cli:main"` — CLI entrypoint (`pyproject.toml`).
- `desirepath-mcp = "desirepath.mcp_server:main"` — Stdio MCP server entrypoint (`pyproject.toml`).
- `desirepath = ["py.typed"]` — PEP 561 typed package marker.

## Related Documentation

- [README.md](../README.md) — Overview, Quickstart, CLI, SDK, and MCP usage
- [spec.md](spec.md) — Full technical specification
- [COMPETITIVE_RESEARCH.md](COMPETITIVE_RESEARCH.md) — Ecosystem research, competitor profiles, and primary citations
- [examples/quickstart.py](../examples/quickstart.py) — Runnable quickstart script
- [pyproject.toml](../pyproject.toml) — Package metadata and CLI/MCP entrypoints
