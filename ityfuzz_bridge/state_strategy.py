"""
State exploration strategy: compute fuzz priority scores per contract.function.
"""

import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict, List, Set

logger = logging.getLogger("ityfuzz_bridge.state_strategy")


def _bfs_depth(graph: Dict[str, List[str]], start: str, max_depth: int) -> Dict[str, int]:
    """BFS from start, return node -> depth (0 = start)."""
    depth_map: Dict[str, int] = {start: 0}
    queue: List[str] = [start]
    while queue:
        node = queue.pop(0)
        d = depth_map[node]
        if d >= max_depth:
            continue
        for n in graph.get(node, []):
            if n not in depth_map:
                depth_map[n] = d + 1
                queue.append(n)
    return depth_map


def compute_priorities(
    contracts: List[Dict[str, Any]],
    call_graph_edges: List[Dict[str, Any]],
    patterns: List[Dict[str, Any]],
) -> Dict[str, float]:
    """
    Compute fuzz priority score (0.0-1.0) per contract.function.

    Factors: risk functions, pattern detection, call graph depth, external call count.
    """
    # Build reverse graph (callee -> callers) and forward graph
    graph: Dict[str, List[str]] = {}
    for e in call_graph_edges:
        c = e.get("caller", "")
        callee = e.get("callee", "")
        if c not in graph:
            graph[c] = []
        graph[c].append(callee)

    entrypoints: Set[str] = set()
    risk_funcs: Set[str] = set()
    pattern_funcs: Dict[str, float] = {}
    external_call_count: Dict[str, int] = {}

    for c in contracts:
        for f in c.get("functions", []):
            key = f"{c['name']}.{f['name']}"
            if f.get("visibility") in ("public", "external") and f.get("name") not in (
                "constructor",
                "fallback",
                "receive",
            ):
                entrypoints.add(key)
            if f.get("has_external_call") or f.get("uses_delegatecall") or f.get("has_selfdestruct"):
                risk_funcs.add(key)
            ext = sum(
                1
                for _ in [
                    f.get("has_external_call"),
                    f.get("uses_delegatecall"),
                ]
                if _
            )
            external_call_count[key] = ext + (2 if f.get("has_selfdestruct") else 0)

    for p in patterns:
        key = f"{p.get('contract', '')}.{p.get('function', '')}"
        pattern_funcs[key] = max(pattern_funcs.get(key, 0), p.get("confidence", 0.5))

    # Depth from entrypoints to each node
    all_depths: Dict[str, int] = {}
    for ep in entrypoints:
        depths = _bfs_depth(graph, ep, 5)
        for k, d in depths.items():
            all_depths[k] = min(all_depths.get(k, 999), d)

    scores: Dict[str, float] = {}
    for c in contracts:
        for f in c.get("functions", []):
            key = f"{c['name']}.{f['name']}"
            if f.get("name") in ("constructor", "fallback", "receive"):
                continue
            score = 0.0
            # Risk: +0.3
            if key in risk_funcs:
                score += 0.3
            # Pattern: +0.3 * confidence
            score += 0.3 * pattern_funcs.get(key, 0)
            # Depth: on path from entrypoint, deeper = slightly higher (0.1)
            d = all_depths.get(key, 999)
            if d < 999:
                score += 0.1 * (1.0 - d / 5.0)
            # External calls: +0.1 per indicator, cap 0.2
            score += min(0.2, 0.05 * external_call_count.get(key, 0))
            # Entrypoint bonus
            if key in entrypoints:
                score += 0.1
            scores[key] = round(min(1.0, score), 2)

    return scores


def main(repo_path: str) -> int:
    """Run state strategy and write targets/priorities.json."""
    repo = Path(repo_path).resolve()
    contracts_path = repo / "analysis" / "contracts.json"
    call_graph_path = repo / "analysis" / "call_graph.json"
    patterns_path = repo / "analysis" / "patterns.json"

    if not contracts_path.exists():
        logger.error("contracts.json not found at %s", contracts_path)
        return 1
    if not call_graph_path.exists():
        logger.error("call_graph.json not found at %s", call_graph_path)
        return 1

    with open(contracts_path, encoding="utf-8") as f:
        contracts = json.load(f).get("contracts", [])

    with open(call_graph_path, encoding="utf-8") as f:
        edges = json.load(f).get("edges", [])

    patterns: List[Dict[str, Any]] = []
    if patterns_path.exists():
        with open(patterns_path, encoding="utf-8") as f:
            patterns = json.load(f).get("patterns", [])

    priorities = compute_priorities(contracts, edges, patterns)
    out = {"priorities": priorities}
    out_path = repo / "targets" / "priorities.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    logger.info("Wrote %d priorities to %s", len(priorities), out_path)
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) < 2:
        print("Usage: python -m ityfuzz_bridge.state_strategy <repo_path>")
        sys.exit(1)
    sys.exit(main(sys.argv[1]))
