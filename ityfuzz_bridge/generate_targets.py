"""
Generate fuzz target manifest from analysis (contracts, patterns).
Supports protocol-level manifest with multiple contracts.
"""

import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict, List, Set

logger = logging.getLogger("ityfuzz_bridge.generate_targets")


def _get_dependencies(contract: str, func: str, edges: List[Dict[str, Any]]) -> List[str]:
    """Get callees for contract.func from call graph."""
    caller = f"{contract}.{func}"
    deps: List[str] = []
    for e in edges:
        if e.get("caller") == caller:
            callee = e.get("callee", "")
            if callee and callee != caller:
                deps.append(callee)
    return list(dict.fromkeys(deps))


def generate_manifest(
    contracts: List[Dict[str, Any]],
    call_graph_edges: List[Dict[str, Any]],
    patterns: List[Dict[str, Any]],
    protocol_name: str = "",
) -> Dict[str, Any]:
    """
    Build manifest with entrypoints, risk_functions, dependencies.
    Optionally set protocol name for multi-contract fuzzing.
    """
    manifest_contracts: List[Dict[str, Any]] = []
    for c in contracts:
        entrypoints: List[Dict[str, str]] = []
        risk_functions: List[str] = []
        for f in c.get("functions", []):
            name = f.get("name", "")
            if name in ("constructor", "fallback", "receive"):
                continue
            vis = f.get("visibility", "")
            if vis in ("public", "external"):
                entrypoints.append({"name": name, "params": f.get("params", [])})
            if f.get("has_external_call") or f.get("uses_delegatecall") or f.get("has_selfdestruct"):
                risk_functions.append(name)
        pattern_funcs: Set[str] = set()
        for p in patterns:
            if p.get("contract") == c.get("name"):
                pattern_funcs.add(p.get("function", ""))
        for pf in pattern_funcs:
            if pf and pf not in risk_functions:
                risk_functions.append(pf)
        deps: List[str] = []
        for ep in entrypoints:
            deps.extend(_get_dependencies(c["name"], ep["name"], call_graph_edges))
        deps = list(dict.fromkeys(deps))
        manifest_contracts.append({
            "name": c["name"],
            "file": c.get("file", ""),
            "entrypoints": entrypoints,
            "risk_functions": risk_functions,
            "dependencies": deps,
        })

    out: Dict[str, Any] = {"contracts": manifest_contracts}
    if protocol_name:
        out["protocol"] = protocol_name
    return out


def main(repo_path: str, protocol: str = "") -> int:
    """Generate manifest and write targets/manifest.json."""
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

    protocol_name = protocol or repo.name
    manifest = generate_manifest(contracts, edges, patterns, protocol_name)
    out_path = repo / "targets" / "manifest.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    logger.info("Wrote manifest to %s (%d contracts)", out_path, len(manifest["contracts"]))
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) < 2:
        print("Usage: python -m ityfuzz_bridge.generate_targets <repo_path> [--protocol NAME]")
        sys.exit(1)
    repo = sys.argv[1]
    protocol = ""
    if len(sys.argv) >= 4 and sys.argv[2] == "--protocol":
        protocol = sys.argv[3]
    sys.exit(main(repo, protocol))
