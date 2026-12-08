"""Gestalt missing-component and structural-closure detector (#137)."""
from __future__ import annotations

from typing import Any

DEFAULT_REQUIRED_SECTIONS: tuple[str, ...] = (
    "problem",
    "interface",
    "constraints",
    "verification",
    "rollback",
)


def check_gestalt_closure(
    spec: dict[str, Any],
    required_sections: tuple[str, ...] = DEFAULT_REQUIRED_SECTIONS,
) -> dict[str, Any]:
    """Evaluate structural completeness and producer-consumer loop closure in a spec."""
    sections = {str(k).strip().lower() for k, v in spec.get("sections", {}).items() if v}
    missing_sections = [sec for sec in required_sections if sec not in sections]

    components = [str(c) for c in spec.get("components", [])]
    links = [
        (str(link["source"]), str(link["target"]))
        for link in spec.get("links", [])
        if "source" in link and "target" in link
    ]

    out_deg: dict[str, int] = dict.fromkeys(components, 0)
    in_deg: dict[str, int] = dict.fromkeys(components, 0)
    for src, dst in links:
        out_deg[src] = out_deg.get(src, 0) + 1
        in_deg[dst] = in_deg.get(dst, 0) + 1

    isolated = sorted(c for c in components if out_deg.get(c, 0) == 0 and in_deg.get(c, 0) == 0)
    dangling_producers = sorted(
        c for c in components if out_deg.get(c, 0) > 0 and in_deg.get(c, 0) == 0
    )
    dangling_consumers = sorted(
        c for c in components if in_deg.get(c, 0) > 0 and out_deg.get(c, 0) == 0
    )

    present = len(required_sections) - len(missing_sections)
    sec_ratio = float(present) / float(max(len(required_sections), 1))
    if components:
        closed_count = sum(
            1 for c in components if out_deg.get(c, 0) > 0 and in_deg.get(c, 0) > 0
        )
        comp_ratio = float(closed_count) / float(len(components))
    else:
        comp_ratio = 1.0

    closure_score = round((0.6 * sec_ratio + 0.4 * comp_ratio) * 100.0, 2)

    recommendations: list[str] = []
    if missing_sections:
        recommendations.append("Add missing lifecycle sections: " + ", ".join(missing_sections))
    if isolated:
        recommendations.append("Connect or prune isolated components: " + ", ".join(isolated))
    if dangling_consumers:
        recommendations.append(
            "Add feedback/verification edges from terminal sinks: " + ", ".join(dangling_consumers)
        )

    return {
        "closure_score": closure_score,
        "is_closed": len(missing_sections) == 0 and len(isolated) == 0,
        "missing_sections": missing_sections,
        "isolated_components": isolated,
        "dangling_producers": dangling_producers,
        "dangling_consumers": dangling_consumers,
        "recommendations": recommendations,
    }
