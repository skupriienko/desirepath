"""Zero-dependency Stdio JSON-RPC 2.0 MCP Server (protocolVersion 2026-07-28)."""
from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from .desire_path import mine_desire_paths
from .engine import build_mycelial_graph, check_license_status, run_graph_audit
from .gestalt import check_gestalt_closure

SERVER_NAME = "mycelium-desirepath-gestalt-graph-mcp"
SERVER_VERSION = "0.1.0"
PROTOCOL_VERSION = "2026-07-28"
MAX_STDIN_LINE_BYTES = 4_194_304

TOOLS: list[dict[str, Any]] = [
    {
        "name": "route_mycelium_paths",
        "description": "Compute top-k resilient paths over a pheromone-decay weighted graph.",
        "inputSchema": {
            "type": "object",
            "required": ["edges", "source", "target"],
            "properties": {
                "edges": {"type": "array"},
                "source": {"type": "string"},
                "target": {"type": "string"},
                "k": {"type": "integer"},
                "evaporate_dt": {"type": "number"},
            },
        },
    },
    {
        "name": "mine_desire_paths",
        "description": "Mine frequent CLI/tool-call n-grams and recommend macro shortcuts.",
        "inputSchema": {
            "type": "object",
            "required": ["traces"],
            "properties": {
                "traces": {"type": "array"},
                "min_support": {"type": "integer"},
                "min_len": {"type": "integer"},
                "max_len": {"type": "integer"},
            },
        },
    },
    {
        "name": "check_gestalt_closure",
        "description": "Evaluate specification lifecycle completeness and component loop closure.",
        "inputSchema": {
            "type": "object",
            "required": ["spec"],
            "properties": {"spec": {"type": "object"}},
        },
    },
    {
        "name": "run_graph_audit",
        "description": "Execute mycelium routing, desire-path mining, and Gestalt audit.",
        "inputSchema": {
            "type": "object",
            "required": ["bundle"],
            "properties": {"bundle": {"type": "object"}},
        },
    },
    {
        "name": "check_license_status",
        "description": "Return OSS Apache-2.0 license metadata.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


def _call_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "route_mycelium_paths":
        graph = build_mycelial_graph(list(args["edges"]))
        dt = float(args.get("evaporate_dt", 0.0))
        if dt > 0.0:
            graph.evaporate(dt)
        return graph.find_resilient_paths(
            str(args["source"]),
            str(args["target"]),
            k=int(args.get("k", 3)),
        )

    if name == "mine_desire_paths":
        traces = [[str(s) for s in tr] for tr in args["traces"]]
        return mine_desire_paths(
            traces,
            min_support=int(args.get("min_support", 2)),
            min_len=int(args.get("min_len", 2)),
            max_len=int(args.get("max_len", 4)),
        )

    if name == "check_gestalt_closure":
        return check_gestalt_closure(dict(args["spec"]))

    if name == "run_graph_audit":
        return run_graph_audit(dict(args["bundle"]))

    if name == "check_license_status":
        return check_license_status()

    raise ValueError(f"Unknown tool: {name}")


def handle_request(request: dict[str, Any]) -> dict[str, Any] | None:
    """Dispatch a single JSON-RPC 2.0 request."""
    req_id = request.get("id")
    method = request.get("method")
    params = request.get("params") or {}

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

    if method == "tools/call":
        tool_name = str(params.get("name", ""))
        tool_args = dict(params.get("arguments") or {})
        try:
            payload = _call_tool(tool_name, tool_args)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload)}],
                    "isError": False,
                },
            }
        except (KeyError, TypeError, ValueError) as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": f"Tool error: {exc}"}],
                    "isError": True,
                },
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def serve_stdio(stdin: TextIO | None = None, stdout: TextIO | None = None) -> int:
    """Run blocking stdio JSON-RPC 2.0 loop with 4 MiB line guard."""
    in_stream = stdin if stdin is not None else sys.stdin
    out_stream = stdout if stdout is not None else sys.stdout

    while True:
        raw_line = in_stream.readline(MAX_STDIN_LINE_BYTES + 1)
        if not raw_line:
            break
        if len(raw_line.encode("utf-8")) > MAX_STDIN_LINE_BYTES:
            while raw_line and not raw_line.endswith("\n"):
                raw_line = in_stream.readline(MAX_STDIN_LINE_BYTES)
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Request exceeds 4 MiB line limit"},
            }
            out_stream.write(json.dumps(err_resp) + "\n")
            out_stream.flush()
            continue

        stripped = raw_line.strip()
        if not stripped:
            continue

        try:
            req = json.loads(stripped)
        except json.JSONDecodeError as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            out_stream.write(json.dumps(err_resp) + "\n")
            out_stream.flush()
            continue

        if not isinstance(req, dict):
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32600, "message": "Invalid Request: expected JSON object"},
            }
            out_stream.write(json.dumps(err_resp) + "\n")
            out_stream.flush()
            continue

        resp = handle_request(req)
        if resp is not None:
            out_stream.write(json.dumps(resp) + "\n")
            out_stream.flush()

    return 0


def main() -> int:
    """Entrypoint for mycelium-desirepath-gestalt-graph-mcp."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
