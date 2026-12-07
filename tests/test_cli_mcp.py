"""Integration tests for CLI subcommands and MCP 2026-07-28 stdio server."""
from __future__ import annotations

import io
import json
from pathlib import Path

from mycelium_desirepath_gestalt_graph.cli import main as cli_main
from mycelium_desirepath_gestalt_graph.mcp_server import (
    MAX_STDIN_LINE_BYTES,
    PROTOCOL_VERSION,
    serve_stdio,
)


def test_cli_all_subcommands(tmp_path: Path) -> None:
    graph_file = tmp_path / "graph.json"
    graph_file.write_text(
        json.dumps({"edges": [{"source": "a", "target": "b", "distance": 1.0, "pheromone": 2.0}]}),
        encoding="utf-8",
    )
    rc = cli_main(
        ["mycelium-route", "--source", "a", "--target", "b", "--input", str(graph_file)]
    )
    assert rc == 0

    traces_file = tmp_path / "traces.json"
    traces_file.write_text(json.dumps([["a", "b", "c"], ["a", "b", "d"]]), encoding="utf-8")
    assert cli_main(["desire-paths", "--min-support", "2", "--input", str(traces_file)]) == 0

    spec_file = tmp_path / "spec.json"
    spec_file.write_text(json.dumps({"sections": {"problem": "ok"}}), encoding="utf-8")
    assert cli_main(["gestalt-check", "--input", str(spec_file)]) == 0

    bundle_file = tmp_path / "bundle.json"
    bundle_file.write_text(
        json.dumps(
            {
                "edges": [{"source": "a", "target": "b"}],
                "source": "a",
                "target": "b",
                "traces": [["x", "y"], ["x", "y"]],
                "spec": {"sections": {"problem": "ok"}},
            }
        ),
        encoding="utf-8",
    )
    assert cli_main(["graph-audit", "--input", str(bundle_file)]) == 0


def test_mcp_protocol_and_all_tools() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": "route_mycelium_paths",
                "arguments": {
                    "edges": [{"source": "a", "target": "b"}],
                    "source": "a",
                    "target": "b",
                },
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {
                "name": "mine_desire_paths",
                "arguments": {"traces": [["x", "y"], ["x", "y"]]},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {
                "name": "check_gestalt_closure",
                "arguments": {"spec": {"sections": {"problem": "ok"}}},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 6,
            "method": "tools/call",
            "params": {
                "name": "run_graph_audit",
                "arguments": {"bundle": {"traces": [["a", "b"], ["a", "b"]]}},
            },
        },
        {
            "jsonrpc": "2.0",
            "id": 7,
            "method": "tools/call",
            "params": {"name": "check_license_status", "arguments": {}},
        },
    ]
    stdin_buf = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout_buf = io.StringIO()
    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0
    responses = [json.loads(line) for line in stdout_buf.getvalue().splitlines() if line.strip()]
    assert len(responses) == 7
    assert responses[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert len(responses[1]["result"]["tools"]) == 5
    for idx in range(2, 7):
        assert responses[idx]["result"]["isError"] is False


def test_mcp_4mib_line_guard() -> None:
    oversized = "x" * (MAX_STDIN_LINE_BYTES + 10) + "\n"
    stdin_buf = io.StringIO(oversized)
    stdout_buf = io.StringIO()
    assert serve_stdio(stdin=stdin_buf, stdout=stdout_buf) == 0
    resp = json.loads(stdout_buf.getvalue().strip())
    assert resp["error"]["code"] == -32600
