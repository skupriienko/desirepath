"""CLI entrypoint for mycelium-desirepath-gestalt-graph."""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .desire_path import mine_desire_paths
from .engine import build_mycelial_graph, run_graph_audit
from .gestalt import check_gestalt_closure


def _read_json(path: str) -> Any:
    text = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
    return json.loads(text)


def build_parser() -> argparse.ArgumentParser:
    """Build CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="mycelium-desirepath-gestalt-graph",
        description="Mycelial Pheromone Router, Desire-Path Macro Miner, and Gestalt Detector.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_route = sub.add_parser("mycelium-route", help="Find resilient pheromone-weighted paths.")
    p_route.add_argument("--source", required=True, help="Source node.")
    p_route.add_argument("--target", required=True, help="Target node.")
    p_route.add_argument("--k", type=int, default=3, help="Max diverse paths.")
    p_route.add_argument("--evaporate-dt", type=float, default=0.0)
    p_route.add_argument("--input", required=True, help="JSON graph path or '-' for stdin.")

    p_desire = sub.add_parser("desire-paths", help="Mine frequent CLI/tool-call sequences.")
    p_desire.add_argument("--min-support", type=int, default=2)
    p_desire.add_argument("--min-len", type=int, default=2)
    p_desire.add_argument("--max-len", type=int, default=4)
    p_desire.add_argument("--input", required=True, help="JSON traces path or '-' for stdin.")

    p_gestalt = sub.add_parser("gestalt-check", help="Check spec structural closure.")
    p_gestalt.add_argument("--input", required=True, help="JSON spec path or '-' for stdin.")

    p_audit = sub.add_parser("graph-audit", help="Run integrated mycelium, desire, gestalt audit.")
    p_audit.add_argument("--input", required=True, help="JSON bundle path or '-' for stdin.")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entrypoint returning exit status code."""
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.command == "mycelium-route":
        data = dict(_read_json(args.input))
        graph = build_mycelial_graph(list(data.get("edges", [])))
        if args.evaporate_dt > 0.0:
            graph.evaporate(args.evaporate_dt)
        res = graph.find_resilient_paths(args.source, args.target, k=args.k)
        print(json.dumps(res, indent=2))
        return 0

    if args.command == "desire-paths":
        traces = [[str(s) for s in tr] for tr in _read_json(args.input)]
        res = mine_desire_paths(
            traces,
            min_support=args.min_support,
            min_len=args.min_len,
            max_len=args.max_len,
        )
        print(json.dumps(res, indent=2))
        return 0

    if args.command == "gestalt-check":
        spec = dict(_read_json(args.input))
        print(json.dumps(check_gestalt_closure(spec), indent=2))
        return 0

    if args.command == "graph-audit":
        bundle = dict(_read_json(args.input))
        print(json.dumps(run_graph_audit(bundle), indent=2))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
