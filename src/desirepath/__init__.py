"""desirepath: Mycelial routing, Desire Paths, and Gestalt."""

from __future__ import annotations

from .desire_path import mine_desire_paths
from .engine import build_mycelial_graph, check_license_status, run_graph_audit
from .gestalt import DEFAULT_REQUIRED_SECTIONS, check_gestalt_closure
from .mycelium import MycelialEdge, MycelialGraph

__all__ = [
    "DEFAULT_REQUIRED_SECTIONS",
    "MycelialEdge",
    "MycelialGraph",
    "build_mycelial_graph",
    "check_gestalt_closure",
    "check_license_status",
    "mine_desire_paths",
    "run_graph_audit",
]

__version__ = "0.1.2"
