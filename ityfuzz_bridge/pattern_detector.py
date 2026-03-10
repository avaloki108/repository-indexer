"""
DeFi vulnerability pattern detection from static analysis.
Detects reentrancy, delegatecall injection, flashloan-sensitive logic, etc.
"""

import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger("ityfuzz_bridge.pattern_detector")

# Known restrictive modifiers (access control)
RESTRICTIVE_MODIFIERS = frozenset(
    {"onlyowner", "only_owner", "onlyadmin", "only_admin", "auth", "authorized"}
)

# Oracle / price patterns
ORACLE_PATTERNS = (
    "getreserves",
    "latestanswer",
    "getprice",
    "getrate",
    "consult",
    "observe",
)

# ERC20 balance/transfer patterns
BALANCE_PATTERNS = ("balanceof", "balance_of", "transfer", "transferfrom", "send")


def _confidence_from_indicators(count: int, max_count: int = 4) -> float:
    """Compute confidence 0.0-1.0 from number of supporting indicators."""
    return min(1.0, count / max_count) if max_count else 0.5


def detect_patterns(
    contracts: List[Dict[str, Any]],
    call_graph_edges: List[Dict[str, Any]],
    source_content: Optional[Dict[str, str]] = None,
) -> List[Dict[str, Any]]:
    """
    Detect DeFi vulnerability patterns from contracts and call graph.

    Args:
        contracts: From analysis/contracts.json
        call_graph_edges: From analysis/call_graph.json edges
        source_content: Optional file_path -> content for heuristics

    Returns:
        List of pattern findings with type, contract, function, confidence
    """
    patterns: List[Dict[str, Any]] = []
    func_map: Dict[str, Dict[str, Any]] = {}
    callees_map: Dict[str, List[str]] = {}

    for c in contracts:
        for f in c.get("functions", []):
            key = f"{c['name']}.{f['name']}"
            func_map[key] = {**f, "contract": c["name"], "file": c.get("file", "")}
            func_map[key]["_contract_obj"] = c

    for e in call_graph_edges:
        caller = e.get("caller", "")
        callee = e.get("callee", "")
        if caller not in callees_map:
            callees_map[caller] = []
        callees_map[caller].append(callee)

    def _transitive_uses_delegatecall(caller_key: str, visited: Optional[set] = None) -> bool:
        visited = visited or set()
        if caller_key in visited:
            return False
        visited.add(caller_key)
        info = func_map.get(caller_key, {})
        if info.get("uses_delegatecall"):
            return True
        for callee in callees_map.get(caller_key, []):
            if _transitive_uses_delegatecall(callee, visited):
                return True
        return False

    for c in contracts:
        for f in c.get("functions", []):
            key = f"{c['name']}.{f['name']}"
            if f.get("name") in ("constructor", "fallback", "receive"):
                continue

            # Reentrancy candidate: external call + state change heuristic
            if f.get("has_external_call"):
                indicators = 1
                if callees_map.get(key):
                    indicators += 1
                conf = 0.6 + 0.2 * min(indicators, 2)
                patterns.append({
                    "type": "reentrancy_candidate",
                    "contract": c["name"],
                    "function": f["name"],
                    "description": "external_call after state change",
                    "confidence": round(min(0.95, conf), 2),
                })

            # Delegatecall injection
            if f.get("uses_delegatecall"):
                patterns.append({
                    "type": "delegatecall_injection",
                    "contract": c["name"],
                    "function": f["name"],
                    "description": "uses delegatecall",
                    "confidence": 0.88,
                })
            elif _transitive_uses_delegatecall(key):
                patterns.append({
                    "type": "delegatecall_injection",
                    "contract": c["name"],
                    "function": f["name"],
                    "description": "calls function that uses delegatecall",
                    "confidence": 0.72,
                })

            # Arbitrary external call: low-level call with user input
            if f.get("has_external_call") and f.get("has_low_level_call"):
                # Heuristic: .call( with dynamic target/selector
                patterns.append({
                    "type": "arbitrary_external_call",
                    "contract": c["name"],
                    "function": f["name"],
                    "description": "low-level call with potential user input",
                    "confidence": 0.65,
                })

            # Flashloan-sensitive: balance-dependent logic
            content = ""
            if source_content and c.get("file"):
                content = (source_content.get(c["file"]) or "").lower()
            if content and any(p in content for p in ("balance", "supply", "flash", "borrow")):
                if f.get("has_external_call"):
                    patterns.append({
                        "type": "flashloan_sensitive",
                        "contract": c["name"],
                        "function": f["name"],
                        "description": "balance/supply dependent with external call",
                        "confidence": 0.70,
                    })

            # Price oracle usage
            if content and any(p in content for p in ORACLE_PATTERNS):
                patterns.append({
                    "type": "price_oracle_usage",
                    "contract": c["name"],
                    "function": f["name"],
                    "description": "uses price oracle",
                    "confidence": 0.75,
                })

            # ERC20 balance misuse
            if f.get("has_external_call") and content:
                if any(p in content for p in BALANCE_PATTERNS):
                    patterns.append({
                        "type": "erc20_balance_misuse",
                        "contract": c["name"],
                        "function": f["name"],
                        "description": "balance read with transfer/send",
                        "confidence": 0.68,
                    })

            # Access control misuse: sensitive op with no restrictive modifier
            modifiers_lower = [m.lower() for m in f.get("modifiers", [])]
            has_restrictive = any(m in RESTRICTIVE_MODIFIERS for m in modifiers_lower)
            if not has_restrictive and (f.get("has_external_call") or f.get("uses_delegatecall")):
                if f.get("visibility") in ("public", "external"):
                    patterns.append({
                        "type": "access_control_misuse",
                        "contract": c["name"],
                        "function": f["name"],
                        "description": "no restrictive modifier on sensitive function",
                        "confidence": 0.55,
                    })

    return patterns


def main(repo_path: str) -> int:
    """Run pattern detection and write analysis/patterns.json."""
    repo = Path(repo_path).resolve()
    contracts_path = repo / "analysis" / "contracts.json"
    call_graph_path = repo / "analysis" / "call_graph.json"

    if not contracts_path.exists():
        logger.error("contracts.json not found at %s", contracts_path)
        return 1
    if not call_graph_path.exists():
        logger.error("call_graph.json not found at %s", call_graph_path)
        return 1

    with open(contracts_path, encoding="utf-8") as f:
        data = json.load(f)
    contracts = data.get("contracts", [])

    with open(call_graph_path, encoding="utf-8") as f:
        cg_data = json.load(f)
    edges = cg_data.get("edges", [])

    source_content: Dict[str, str] = {}
    for c in contracts:
        fp = c.get("file")
        if fp:
            p = repo / fp
            if p.exists():
                try:
                    source_content[fp] = p.read_text(encoding="utf-8", errors="ignore")
                except Exception:
                    pass

    patterns = detect_patterns(contracts, edges, source_content)
    out = {"patterns": patterns}
    out_path = repo / "analysis" / "patterns.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    logger.info("Wrote %d patterns to %s", len(patterns), out_path)
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) < 2:
        print("Usage: python -m ityfuzz_bridge.pattern_detector <repo_path>")
        sys.exit(1)
    sys.exit(main(sys.argv[1]))
