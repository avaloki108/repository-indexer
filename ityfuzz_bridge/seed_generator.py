"""
Fuzz seed generation: boundary values, pattern-triggering sequences, multi-tx.
"""

import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict, List

logger = logging.getLogger("ityfuzz_bridge.seed_generator")

# Boundary values per type
UINT256_MAX = 2**256 - 1
BOUNDARIES = {
    "uint256": [0, 1, UINT256_MAX, 2**128],
    "uint128": [0, 1, 2**128 - 1],
    "uint64": [0, 1, 2**64 - 1],
    "uint32": [0, 1, 2**32 - 1],
    "uint8": [0, 1, 255],
    "int256": [0, 1, -1, 2**255 - 1, -(2**255)],
    "address": [0],
    "bool": [0, 1],
}


def _boundary_args_for_params(params: List[str]) -> List[List[Any]]:
    """Return list of arg lists (boundary values)."""
    if not params:
        return [[100]]
    result: List[List[Any]] = []
    first = params[0].lower()
    vals = BOUNDARIES.get(first, [0, 1])
    for v in vals[:4]:
        rest = [0] * (len(params) - 1)
        result.append([v] + rest)
    result.append([0] * len(params))
    result.append([1] * len(params))
    return result[:6]


def generate_seeds(
    manifest_contracts: List[Dict[str, Any]],
    sequences: List[Dict[str, Any]],
    patterns: List[Dict[str, Any]],
    priorities: Dict[str, float],
) -> Dict[str, Any]:
    """
    Generate seeds: boundary values, pattern-triggering, multi-tx sequences.
    """
    seeds: List[Dict[str, Any]] = []
    seq_txs: List[List[Dict[str, Any]]] = []

    entrypoint_map: Dict[str, Dict[str, Any]] = {}
    for c in manifest_contracts:
        for ep in c.get("entrypoints", []):
            key = f"{c['name']}.{ep['name']}"
            entrypoint_map[key] = {"contract": c["name"], **ep}

    for c in manifest_contracts:
        contract = c.get("name", "")
        for ep in c.get("entrypoints", []):
            name = ep.get("name", "")
            params = ep.get("params", [])
            arg_sets = _boundary_args_for_params(params)
            for args in arg_sets:
                seeds.append({"function": name, "args": args, "contract": contract})

        for rf in c.get("risk_functions", []):
            ep = next((e for e in c.get("entrypoints", []) if e.get("name") == rf), None)
            if ep:
                params = ep.get("params", [])
                for args in _boundary_args_for_params(params):
                    seeds.append({"function": rf, "args": args, "contract": contract})

    for p in patterns:
        contract = p.get("contract", "")
        func = p.get("function", "")
        ep = entrypoint_map.get(f"{contract}.{func}")
        if ep:
            params = ep.get("params", [])
            for args in _boundary_args_for_params(params):
                seeds.append({"function": func, "args": args, "contract": contract})

    for seq in sequences:
        contract = seq.get("contract", "")
        steps = seq.get("sequence", [])
        if len(steps) < 2:
            continue
        eps = {e["name"]: e for c in manifest_contracts if c["name"] == contract for e in c.get("entrypoints", [])}
        txs: List[Dict[str, Any]] = []
        for step in steps:
            ep = eps.get(step)
            if not ep:
                break
            params = ep.get("params", [])
            args = _boundary_args_for_params(params)[0]
            txs.append({"function": step, "args": args})
        if len(txs) >= 2:
            seq_txs.append(txs)

    return {"seeds": seeds[:100], "sequences": seq_txs[:50]}


def main(repo_path: str) -> int:
    """Generate seeds and write targets/seeds.json."""
    repo = Path(repo_path).resolve()
    manifest_path = repo / "targets" / "manifest.json"
    sequences_path = repo / "targets" / "sequences.json"
    patterns_path = repo / "analysis" / "patterns.json"
    priorities_path = repo / "targets" / "priorities.json"

    if not manifest_path.exists():
        logger.error("manifest.json not found at %s", manifest_path)
        return 1

    with open(manifest_path, encoding="utf-8") as f:
        manifest = json.load(f)
    contracts = manifest.get("contracts", [])

    sequences: List[Dict[str, Any]] = []
    if sequences_path.exists():
        with open(sequences_path, encoding="utf-8") as f:
            sequences = json.load(f)

    patterns: List[Dict[str, Any]] = []
    if patterns_path.exists():
        with open(patterns_path, encoding="utf-8") as f:
            patterns = json.load(f).get("patterns", [])

    priorities: Dict[str, float] = {}
    if priorities_path.exists():
        with open(priorities_path, encoding="utf-8") as f:
            priorities = json.load(f).get("priorities", {})

    out = generate_seeds(contracts, sequences, patterns, priorities)
    out_path = repo / "targets" / "seeds.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    logger.info("Wrote %d seeds, %d sequences to %s", len(out["seeds"]), len(out["sequences"]), out_path)
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) < 2:
        print("Usage: python -m ityfuzz_bridge.seed_generator <repo_path>")
        sys.exit(1)
    sys.exit(main(sys.argv[1]))
