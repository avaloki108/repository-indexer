"""
Map EVM traces to contract, function, source line.
Uses contracts.json, call_graph.json, and solc source maps when available.
"""

import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger("ityfuzz_bridge.trace_mapper")


def map_trace(
    raw_trace: str | Dict[str, Any],
    repo_path: Path,
    contracts: Optional[List[Dict[str, Any]]] = None,
    call_graph_edges: Optional[List[Dict[str, Any]]] = None,
) -> List[Dict[str, Any]]:
    """
    Map raw trace to contract, function, source line.

    Args:
        raw_trace: Raw trace string or dict (format TBD from ItyFuzz)
        repo_path: Repo root path
        contracts: Optional pre-loaded contracts.json
        call_graph_edges: Optional pre-loaded call graph edges

    Returns:
        List of {contract, function, source_file?, line?}
    """
    repo = Path(repo_path).resolve()
    result: List[Dict[str, Any]] = []

    if contracts is None:
        cp = repo / "analysis" / "contracts.json"
        if cp.exists():
            with open(cp, encoding="utf-8") as f:
                contracts = json.load(f).get("contracts", [])
        else:
            contracts = []

    if call_graph_edges is None:
        cg = repo / "analysis" / "call_graph.json"
        if cg.exists():
            with open(cg, encoding="utf-8") as f:
                call_graph_edges = json.load(f).get("edges", [])
        else:
            call_graph_edges = []

    if isinstance(raw_trace, dict):
        if "calls" in raw_trace:
            for c in raw_trace.get("calls", []):
                result.append({
                    "contract": c.get("contract", ""),
                    "function": c.get("function", ""),
                    "source_file": c.get("source_file"),
                    "line": c.get("line"),
                })
            return result
        if "steps" in raw_trace:
            for s in raw_trace.get("steps", []):
                result.append({
                    "contract": s.get("contract", ""),
                    "function": s.get("function", ""),
                    "source_file": s.get("source_file"),
                    "line": s.get("line"),
                })
            return result

    if isinstance(raw_trace, str):
        lines = raw_trace.strip().split("\n")
        for line in lines:
            line = line.strip()
            if not line:
                continue
            for c in contracts:
                for f in c.get("functions", []):
                    if f.get("name") in line or f"{c['name']}.{f['name']}" in line:
                        result.append({
                            "contract": c.get("name", ""),
                            "function": f.get("name", ""),
                            "source_file": c.get("file"),
                            "line": None,
                        })
                        break
            if not result and "->" in line:
                parts = line.split("->")
                for p in parts:
                    p = p.strip()
                    for e in call_graph_edges:
                        if e.get("caller") == p or e.get("callee") == p:
                            cf = p.split(".")
                            result.append({
                                "contract": cf[0] if len(cf) > 1 else "",
                                "function": cf[-1],
                                "source_file": e.get("file_path"),
                                "line": e.get("line_number"),
                            })
                            break

    if not result:
        result.append({
            "contract": "",
            "function": "",
            "source_file": None,
            "line": None,
            "raw": str(raw_trace)[:500],
        })
        logger.debug("Trace format unknown, returning raw fallback")

    return result


def map_traces_from_dir(traces_dir: Path, repo_path: Path) -> Dict[str, List[Dict[str, Any]]]:
    """
    Map all trace files in directory.
    Returns {filename: [mapped_steps]}.
    """
    repo = Path(repo_path).resolve()
    if not traces_dir.exists():
        return {}
    contracts_path = repo / "analysis" / "contracts.json"
    call_graph_path = repo / "analysis" / "call_graph.json"
    contracts = None
    edges = None
    if contracts_path.exists():
        with open(contracts_path, encoding="utf-8") as f:
            contracts = json.load(f).get("contracts", [])
    if call_graph_path.exists():
        with open(call_graph_path, encoding="utf-8") as f:
            edges = json.load(f).get("edges", [])

    out: Dict[str, List[Dict[str, Any]]] = {}
    for f in traces_dir.iterdir():
        if not f.is_file():
            continue
        try:
            content = f.read_text(encoding="utf-8", errors="ignore")
            raw = content
            try:
                raw = json.loads(content)
            except json.JSONDecodeError:
                pass
            mapped = map_trace(raw, repo, contracts, edges)
            out[f.name] = mapped
        except Exception as e:
            logger.warning("Failed to map trace %s: %s", f, e)
    return out
