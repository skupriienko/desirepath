"""CLI and tool-call Desire Paths sequence miner (#16 Path / Stezhka)."""
from __future__ import annotations

from collections import Counter
from typing import Any


def mine_desire_paths(
    traces: list[list[str]],
    min_support: int = 2,
    min_len: int = 2,
    max_len: int = 4,
    top_k: int = 10,
) -> dict[str, Any]:
    """Mine frequent contiguous CLI/tool-call n-grams and recommend macro shortcuts."""
    lo = max(int(min_len), 2)
    hi = max(int(max_len), lo)
    support_thr = max(int(min_support), 1)

    ngram_counts: Counter[tuple[str, ...]] = Counter()
    for trace in traces:
        cleaned = [str(step).strip() for step in trace if str(step).strip()]
        seen_in_trace: set[tuple[str, ...]] = set()
        for n in range(lo, min(hi, len(cleaned)) + 1):
            for i in range(len(cleaned) - n + 1):
                gram = tuple(cleaned[i : i + n])
                if gram not in seen_in_trace:
                    ngram_counts[gram] += 1
                    seen_in_trace.add(gram)

    candidates: list[dict[str, Any]] = []
    for gram, count in ngram_counts.items():
        if count >= support_thr:
            step_savings = (len(gram) - 1) * count
            candidates.append(
                {
                    "sequence": list(gram),
                    "length": len(gram),
                    "support": count,
                    "step_savings": step_savings,
                    "macro_signature": " -> ".join(gram),
                }
            )

    candidates.sort(
        key=lambda item: (
            -int(item["step_savings"]),
            -int(item["support"]),
            str(item["macro_signature"]),
        )
    )
    top = candidates[: max(int(top_k), 1)]
    macros = [
        {"macro_name": f"desire_macro_{idx + 1}", **item}
        for idx, item in enumerate(top)
    ]

    return {
        "trace_count": len(traces),
        "macro_count": len(macros),
        "total_step_savings": sum(int(m["step_savings"]) for m in macros),
        "macros": macros,
    }
