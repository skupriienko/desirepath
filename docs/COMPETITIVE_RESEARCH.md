# desirepath — Competitive Research (2024–2026)

## Executive Summary

Discovering **how users and agents actually execute workflows**—versus how specs claim they should—sits at the intersection of **process mining** (`PM4Py`), **graph databases & analytics** (`Neo4j`, `NetworkX`), and **manual log scripting**. `PM4Py` excels at enterprise XES/CSV event-log discovery (Petri Nets, BPMN, conformance checking), while `Neo4j` powers massive distributed graphs via Cypher. `desirepath` (`v0.1.2`) occupies the **zero-dependency, offline Python workflow-hygiene niche**, combining pheromone-weighted resilient k-path routing (`mycelium.py`), discrete n-gram macro mining (`desire_path.py`), and Gestalt spec-closure checking (`gestalt.py`) with a `2026-07-28` stdio MCP server.

## Key Research & Ecosystem Findings (Cited)

1. **Process Mining & Variant Discovery (`PM4Py`):** Open-source `process-intelligence-solutions/pm4py` converts event logs (XES, CSV, Pandas DataFrames) into Petri Nets, Process Trees, and Directly-Follows Graphs (DFGs) using Inductive and Heuristics Miners, isolating frequent path deviations ("desire paths") via variant statistics (<https://github.com/process-intelligence-solutions/pm4py>).
2. **Distributed Graph Databases (`Neo4j`):** Enterprise graph storage using Cypher queries supports billions of nodes/edges and ACID transactions, but requires JVM server infrastructure (<https://github.com/neo4j/neo4j>).
3. **General-Purpose Python Graph Algorithms (`NetworkX`):** The standard Python library for in-memory graph analysis, shortest paths, and centrality metrics (<https://github.com/networkx/networkx>).
4. **Desire-Path Macro Mining for Agent Efficiency:** Repeated identical CLI/tool-call sequences (e.g., `["git", "status", "pytest"]`) burn redundant agent turns; frequent n-gram mining surfaces candidate macros deterministically without ML training.
5. **Pheromone-Weighted Resilience (k-Path Routing):** Single-path workflows fail catastrophically when one step breaks; finding `k` alternative paths weighted by both distance and reinforcement highlights brittle choke points before deployment.
6. **Structural Spec Closure (Gestalt Gate):** Checking mandatory structural sections (`problem`, `interface`, `constraints`, `verification`, `rollback`) prior to handoff prevents incomplete specs from reaching execution agents.

## Competitor & Adjacent Ecosystem Profiles

### 1. `PM4Py` (`process-intelligence-solutions/pm4py`)
- **Stack:** Python process-mining library (Pandas, Graphviz, XES/CSV parsers).
- **Strengths:** Comprehensive process discovery (Inductive/Heuristics Miner), conformance checking, performance bottleneck overlays, and variant analysis for enterprise event logs.
- **Weaknesses:** Heavy analytical stack oriented around timestamped XES/CSV business logs; does not ship pheromone-weighted k-path routing, Gestalt spec-closure checks, or a stdio MCP server.

### 2. `Neo4j` (`neo4j/neo4j`)
- **Stack:** JVM-based distributed property graph database with Cypher query language.
- **Strengths:** High-scale persistent graph storage, ACID transactions, graph visualization, and enterprise clustering.
- **Weaknesses:** Heavy JVM server footprint; requires custom Cypher queries for k-path routing and has no built-in n-gram macro miner or Gestalt spec checker.

### 3. `NetworkX` (`networkx/networkx`)
- **Stack:** Pure Python graph algorithms library.
- **Strengths:** Rich catalog of shortest-path, flow, centrality, and connectivity algorithms with broad scientific adoption.
- **Weaknesses:** General-purpose graph toolkit—does not bundle pheromone-decay routing models, CLI n-gram desire-path mining, Gestalt closure checking, or MCP integration.

### 4. Custom Log-Parsing Scripts (`awk` / `grep` / Python one-liners)
- **Stack:** Ad-hoc POSIX shell or script pipelines.
- **Strengths:** Zero licensing cost and quick prototyping for one-off log inspection.
- **Weaknesses:** Unstructured output, fragile regex parsing, no resilient k-path graph router, no spec-closure gate, and no MCP server.

## Competitive Comparison Matrix (8 Dimensions)

| Dimension | `desirepath` | `PM4Py` | `Neo4j` | `NetworkX` | `awk`/Log Scripts |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. Runtime Footprint** | Zero deps (Python 3.11+) | Python + Pandas/Viz | JVM server | Python library | POSIX shell |
| **2. Offline Privacy (Zero Egress)** | 100% local | 100% local | Self-hosted | 100% local | 100% local |
| **3. Pheromone k-Path Routing** | Native (`MycelialGraph`) | None | Custom Cypher | Custom weights | None |
| **4. N-Gram Macro Mining** | Native (`mine_desire_paths`) | Variant stats | None | None | Fragile |
| **5. Gestalt Spec-Closure Gate** | Native (`check_gestalt_closure`) | None | None | None | None |
| **6. BPMN / Petri Net Discovery** | No | Gold standard | No | No | No |
| **7. Billion-Edge Persistent DB** | No | No | Gold standard | No | No |
| **8. Built-In Stdio MCP Server** | Native (`2026-07-28`) | None | Separate | None | None |

## When Competitors Are Strictly Superior

- **Choose `PM4Py`** when performing formal business process mining over timestamped XES/CSV event logs (Petri Nets, BPMN models, conformance replay, bottleneck overlays).
- **Choose `Neo4j`** when persisting and querying massive distributed property graphs with ACID transactions and Cypher.
- **Choose `NetworkX`** when running general-purpose academic graph theory algorithms (spectral clustering, max-flow, isomorphism).
- **Skip `desirepath`** if your traces lack discrete command/tool tokens or if you need automated prose rewriting rather than structural closure checks.

## Architectural Deep-Dive: Three Signals of Workflow Health

`desirepath` connects three complementary diagnostics inside `run_graph_audit()`:
1. **Resilience (`mycelium.py`):** Evaluates whether workflows have viable fallback routes (`find_resilient_paths(..., k=2)`) weighted by distance and pheromone reinforcement.
2. **Efficiency (`desire_path.py`):** Mines repeated n-gram CLI/tool sequences (`min_support=2`) that deserve promotion into reusable scripts or macros.
3. **Completeness (`gestalt.py`):** Confirms every handoff specification closes all five structural loops (`problem`, `interface`, `constraints`, `verification`, `rollback`) with no dangling links.

## Threat Model & Non-Goals

- **In Scope:** Single-path workflow fragility, repetitive discrete CLI/tool-call n-grams, and missing required sections or dangling links in handoff specs.
- **Out of Scope:** Persistent distributed graph storage, GPU GNN training, formal BPMN/Petri-Net discovery, and automated natural-language rewriting.

## Adoption & Integration Checklist

1. Install `desirepath` (`pip install -e .`, zero runtime dependencies, Python `>=3.11`).
2. Run `python examples/quickstart.py` and `desirepath --help` to confirm local execution.
3. Model critical workflow transitions as edges and check fallback paths via `desirepath mycelium-route`.
4. Feed discrete agent/CLI command logs into `desirepath desire-paths` to discover macro candidates.
5. Gate handoff specifications with `desirepath gestalt-check` before assigning execution agents.
6. Register `desirepath-mcp` (`MCP 2026-07-28`) in your MCP client config.

## Frequently Asked Architectural Questions

- **Does `desirepath` require `Neo4j` or `PM4Py`?** No. All three analyzers run strictly on the Python `>=3.11` standard library.
- **What sections does `check_gestalt_closure()` verify?** Standard structural sections such as `problem`, `interface`, `constraints`, `verification`, and `rollback`, plus dangling links.
- **What input does `mine_desire_paths()` expect?** Lists of discrete command or tool tokens (e.g., `[["git", "status", "pytest"], ...]`) with a configurable `min_support` threshold.
- **Does it rewrite prose inside incomplete specs?** No. It reports structural closure (`is_closed`) and missing sections deterministically.
- **What MCP protocol version is supported?** `desirepath-mcp` implements stdio JSON-RPC 2.0 (`2026-07-28`).

## Practical Use-Case Matrix

- **CI/CD Hardening:** Use `mycelium-route` to spot brittle single-step deployment pipelines with zero fallback paths.
- **Agent Prompt Optimization:** Use `desire-paths` to turn repeated 3-step command sequences into single compound scripts or skills.
- **Spec Review Gate:** Use `gestalt-check` as a pre-commit check ensuring `rollback` and `verification` sections exist.
- **Combined Audit:** Run `graph-audit` to capture routing, macro, and closure diagnostics in one JSON output.

## Research Limitations & Future Work

- **Event-Log Timestamp Analytics:** Unlike `PM4Py`, `desirepath` focuses on discrete token sequences rather than inter-event duration distributions and SLA heatmaps.
- **Scale Limits:** Pure in-memory Python graphs target workflow-scale topologies (tens to thousands of nodes), not multi-billion-edge social graphs.
- **Dynamic Pheromone Evaporation Loops:** Production harnesses can persist edge pheromone scores across sessions to adaptively reinforce reliable routes.
- **Configurable Closure Schemas:** Supporting project-specific section lists beyond the default 5-section spec template.

## Evidence Notes & Methodology

- Process-mining and graph comparisons draw directly from public GitHub repositories (`process-intelligence-solutions/pm4py`, `neo4j/neo4j`, `networkx/networkx`).
- Local API symbols and CLI subcommands match `src/desirepath/` and `pyproject.toml` (`v0.1.2`).
- No speculative benchmarks or unverified vendor pricing metrics are claimed.

## Verified Primary Sources (2024–2026)

1. **`process-intelligence-solutions/pm4py`** (Open-source Python process mining) — <https://github.com/process-intelligence-solutions/pm4py>
2. **`neo4j/neo4j`** (Distributed property graph database) — <https://github.com/neo4j/neo4j>
3. **`networkx/networkx`** (Python graph algorithms library) — <https://github.com/networkx/networkx>
4. **Process Intelligence Solutions (`PM4Py` Docs)** — <https://processintelligence.solutions/>
5. **Model Context Protocol (MCP)** — <https://modelcontextprotocol.io/>
6. **XES Standard** (IEEE eXtensible Event Stream for process mining) — <https://xes-standard.org/>

## Ecosystem Selection Summary

- **`PM4Py`**: Best for formal enterprise process mining over timestamped XES/CSV event logs.
- **`Neo4j`**: Best for massive persistent property graphs queried via Cypher with ACID transactions.
- **`NetworkX`**: Best for general-purpose academic graph theory algorithms in Python.
- **`awk` / Shell Logs**: Best only for quick disposable one-off inspection.
- **`desirepath`**: Best zero-dependency Python CLI & MCP engine combining pheromone k-path routing, n-gram macro mining, and Gestalt spec-closure gating.

## Related Documentation

- [README.md](../README.md) — Overview, Quickstart, CLI, SDK, and MCP usage
- [ARCHITECTURE.md](ARCHITECTURE.md) — System topology, module breakdown, and AIAG-VDA FMEA
- [spec.md](spec.md) — Full technical specification
- [examples/quickstart.py](../examples/quickstart.py) — Runnable quickstart script
- [pyproject.toml](../pyproject.toml) — Package metadata and CLI/MCP entrypoints
- [LICENSE](../LICENSE) — Apache-2.0 license terms
