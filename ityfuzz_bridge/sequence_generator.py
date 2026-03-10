"""
Transaction sequence generation from call graph.
Walks from entrypoints up to depth 3, filters to sequences reaching risk functions.
"""

import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

logger = logging.getLogger("ityfuzz_bridge.sequence_generator")

DEFAULT_MAX_DEPTH = 3


def _build_graph(edges: List[Dict[str, Any]]) -> Dict[str, List[str]]:
    """Build caller -> [callees] from edges."""
    g: Dict[str, List[str]] = {}
    for e in edges:
        c = e.get("caller", "")
        callee = e.get("callee", "")
        if c and callee:
            g.setdefault(c, []).append(callee)
    for k in g:
        g[k] = list(dict.fromkeys(g[k]))
    return g


def _walk_paths(
    graph: Dict[str, List[str]],
    start: str,
    max_depth: int,
    path: List[str],
    visited: Set[Tuple[str, ...]],
    results: List[List[str]],
) -> None:
    """DFS to collect paths (full keys) up to max_depth."""
    if len(path) > max_depth:
        return
    key = tuple(path)
    if key in visited:
        return
    visited.add(key)
    if len(path) >= 2:
        results.append(path[:])
    for callee in graph.get(start, []):
        _walk_paths(graph, callee, max_depth, path + [callee], visited, results)


def generate_sequences(
    manifest_contracts: List[Dict[str, Any]],
    call_graph_edges: List[Dict[str, Any]],
    patterns: List[Dict[str, Any]],
    max_depth: int = DEFAULT_MAX_DEPTH,
) -> List[Dict[str, Any]]:
    """
    Generate candidate call sequences that reach risk functions or pattern targets.
    """
    graph = _build_graph(call_graph_edges)
    risk_funcs: Set[str] = set()
    pattern_targets: Set[str] = set()
    entrypoints: Dict[str, List[str]] = {}

    for c in manifest_contracts:
        contract = c.get("name", "")
        for ep in c.get("entrypoints", []):
            name = ep.get("name", "")
            key = f"{contract}.{name}"
            entrypoints.setdefault(contract, []).append(name)
        for r in c.get("risk_functions", []):
            risk_funcs.add(f"{contract}.{r}")

    for p in patterns:
        key = f"{p.get('contract', '')}.{p.get('function', '')}"
        if key:
            pattern_targets.add(key)

    sequences: List[Dict[str, Any]] = []
    seen: Set[Tuple[str, ...]] = set()

    for contract, eps in entrypoints.items():
        for ep in eps:
            start_key = f"{contract}.{ep}"
            paths: List[List[str]] = []
            _walk_paths(graph, start_key, max_depth, [start_key], set(), paths)
            for path in paths:
                last_key = path[-1]
                reaches_risk = last_key in risk_funcs
                reaches_pattern = last_key in pattern_targets
                if not reaches_risk and not reaches_pattern:
                    continue
                path_tuple = tuple(path)
                if path_tuple in seen:
                    continue
                seen.add(path_tuple)
                # Output sequence as function names only (for display)
                seq_names = [p.split(".")[-1] for p in path]
                score = 0.5 + 0.1 * len(path) + (0.2 if reaches_risk else 0) + (0.1 if reaches_pattern else 0)
                score = min(0.99, round(score, 2))
                rationale = "entrypoint_to_risk" if reaches_risk else "call_graph_path"
                sequences.append({
                    "contract": contract,
                    "sequence": seq_names,
                    "score": score,
                    "rationale": rationale,
                })

    return sequences


def main(repo_path: str, max_depth: int = DEFAULT_MAX_DEPTH) -> int:
    """Generate sequences and write targets/sequences.json."""
    repo = Path(repo_path).resolve()
    manifest_path = repo / "targets" / "manifest.json"
    call_graph_path = repo / "analysis" / "call_graph.json"
    patterns_path = repo / "analysis" / "patterns.json"

    if not manifest_path.exists():
        logger.error("manifest.json not found at %s", manifest_path)
        return 1
    if not call_graph_path.exists():
        logger.error("call_graph.json not found at %s", call_graph_path)
        return 1

    with open(manifest_path, encoding="utf-8") as f:
        manifest = json.load(f)
    contracts = manifest.get("contracts", [])

    with open(call_graph_path, encoding="utf-8") as f:
        edges = json.load(f).get("edges", [])

    patterns: List[Dict[str, Any]] = []
    if patterns_path.exists():
        with open(patterns_path, encoding="utf-8") as f:
            patterns = json.load(f).get("patterns", [])

    sequences = generate_sequences(contracts, edges, patterns, max_depth)
    out_path = repo / "targets" / "sequences.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(sequences, f, indent=2)
    logger.info("Wrote %d sequences to %s", len(sequences), out_path)
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) < 2:
        print("Usage: python -m ityfuzz_bridge.sequence_generator <repo_path> [--max-depth N]")
        sys.exit(1)
    repo = sys.argv[1]
    depth = DEFAULT_MAX_DEPTH
    for i, a in enumerate(sys.argv):
        if a == "--max-depth" and i + 1 < len(sys.argv):
            try:
                depth = int(sys.argv[i + 1])
            except ValueError:
                pass
            break
    sys.exit(main(repo, depth))
