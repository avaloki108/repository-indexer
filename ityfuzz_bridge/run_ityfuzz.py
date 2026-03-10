"""
Run ItyFuzz on compiled artifacts.
Compiles repo, invokes ityfuzz evm -t, collects traces, scores, generates report.
"""

import json
import logging
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Optional

from .trace_mapper import map_trace, map_traces_from_dir

logger = logging.getLogger("ityfuzz_bridge.run_ityfuzz")

DEFAULT_TIMEOUT = 300
ITYFUZZ_BIN = os.environ.get("ITYFUZZ_BIN", "ityfuzz")


def _find_ityfuzz() -> Optional[str]:
    """Resolve ityfuzz binary path."""
    if ITYFUZZ_BIN and "/" in ITYFUZZ_BIN:
        p = Path(ITYFUZZ_BIN)
        return str(p) if p.exists() else None
    return shutil.which(ITYFUZZ_BIN)


def _compile_forge(repo: Path, out_dir: Path) -> bool:
    """Run forge build and convert artifacts to .abi/.bin in out_dir."""
    foundry = shutil.which("forge")
    if not foundry:
        return False
    try:
        r = subprocess.run(
            [foundry, "build"],
            cwd=repo,
            capture_output=True,
            text=True,
            timeout=120,
        )
        if r.returncode != 0:
            logger.warning("forge build failed: %s", r.stderr[:500])
            return False
    except (subprocess.TimeoutExpired, FileNotFoundError) as e:
        logger.warning("forge build error: %s", e)
        return False

    out_dir.mkdir(parents=True, exist_ok=True)
    forge_out = repo / "out"
    if not forge_out.exists():
        return False

    count = 0
    for artifact in forge_out.rglob("*.json"):
        if artifact.name in ("combined.json", "package.json"):
            continue
        try:
            data = json.loads(artifact.read_text(encoding="utf-8"))
            abi = data.get("abi")
            bc = data.get("bytecode")
            if isinstance(bc, dict):
                bytecode = bc.get("object", "")
            else:
                bytecode = bc or ""
            if not bytecode and data.get("deployedBytecode"):
                db = data["deployedBytecode"]
                bytecode = db.get("object", "") if isinstance(db, dict) else str(db)
            if not abi or not bytecode:
                continue
            name = artifact.stem
            (out_dir / f"{name}.abi").write_text(json.dumps(abi), encoding="utf-8")
            (out_dir / f"{name}.bin").write_text(bytecode, encoding="utf-8")
            count += 1
        except Exception as e:
            logger.debug("Skip artifact %s: %s", artifact, e)
    return count > 0


def _compile_solc(repo: Path, out_dir: Path, manifest_contracts: List[Dict[str, Any]]) -> bool:
    """Run solc on contract files."""
    solc = shutil.which("solc")
    if not solc:
        return False
    files = list(dict.fromkeys(c.get("file", "") for c in manifest_contracts if c.get("file")))
    if not files:
        return False
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        cmd = [solc, "--abi", "--bin", "-o", str(out_dir)] + [str(repo / f) for f in files if (repo / f).exists()]
        if not cmd[6:]:
            return False
        r = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, timeout=60)
        return r.returncode == 0
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return False


def _score_crash(
    crash_id: str,
    crash_data: Dict[str, Any],
    patterns: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """Score a crash by exploitability, value extraction, state corruption."""
    ptype = crash_data.get("type", "crash")
    exploitability = 0.5
    value_extraction = 0.3
    state_corruption = 0.4
    if ptype in ("reentrancy", "delegatecall_injection"):
        exploitability = 0.9
        value_extraction = 0.85
        state_corruption = 0.8
    elif ptype in ("arbitrary_external_call", "flashloan_sensitive"):
        exploitability = 0.75
        value_extraction = 0.7
    score = (exploitability + value_extraction + state_corruption) / 3
    if score >= 0.8:
        severity = "high"
    elif score >= 0.5:
        severity = "medium"
    elif score >= 0.3:
        severity = "low"
    else:
        severity = "info"
    return {
        "type": ptype,
        "severity": severity,
        "score": round(score, 2),
        "exploitability": round(exploitability, 2),
        "value_extraction": round(value_extraction, 2),
        "state_corruption": round(state_corruption, 2),
    }


def run_ityfuzz(
    repo_path: str,
    timeout: int = DEFAULT_TIMEOUT,
    flash_loan: bool = False,
    parallel: int = 1,
    ityfuzz_bin: Optional[str] = None,
) -> int:
    """
    Compile, run ItyFuzz, collect results, score, generate report.
    """
    repo = Path(repo_path).resolve()
    manifest_path = repo / "targets" / "manifest.json"
    if not manifest_path.exists():
        logger.error("manifest.json not found")
        return 1

    with open(manifest_path, encoding="utf-8") as f:
        manifest = json.load(f)
    contracts = manifest.get("contracts", [])

    bin_path = ityfuzz_bin or _find_ityfuzz()
    if not bin_path:
        logger.error("ityfuzz binary not found. Set ITYFUZZ_BIN or ensure ityfuzz is in PATH")
        return 1

    results_dir = repo / "results"
    (results_dir / "logs").mkdir(parents=True, exist_ok=True)
    (results_dir / "crashes").mkdir(parents=True, exist_ok=True)
    (results_dir / "traces").mkdir(parents=True, exist_ok=True)

    artifact_dir = results_dir / "build"
    if (repo / "foundry.toml").exists() or (repo / "forge.toml").exists():
        ok = _compile_forge(repo, artifact_dir)
    else:
        ok = _compile_solc(repo, artifact_dir, contracts)
    if not ok:
        logger.error("Compilation failed")
        return 1

    glob_pattern = str(artifact_dir / "*")
    cmd = [bin_path, "evm", "-t", glob_pattern]
    if flash_loan:
        cmd.append("-f")

    log_path = results_dir / "logs" / "ityfuzz.log"
    try:
        with open(log_path, "w", encoding="utf-8") as logf:
            proc = subprocess.Popen(
                cmd,
                cwd=repo,
                stdout=logf,
                stderr=subprocess.STDOUT,
                text=True,
            )
            try:
                proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
                logger.info("ItyFuzz timed out after %ds", timeout)
    except Exception as e:
        logger.error("ItyFuzz run failed: %s", e)
        return 1

    crashes: List[Dict[str, Any]] = []
    patterns_path = repo / "analysis" / "patterns.json"
    patterns: List[Dict[str, Any]] = []
    if patterns_path.exists():
        with open(patterns_path, encoding="utf-8") as f:
            patterns = json.load(f).get("patterns", [])

    traces_dir = results_dir / "traces"
    mapped = map_traces_from_dir(traces_dir, repo)
    if not mapped and (results_dir / "crashes").exists():
        for f in (results_dir / "crashes").iterdir():
            if f.is_file():
                try:
                    raw = f.read_text(encoding="utf-8", errors="ignore")
                    crashes.append({"id": f.stem, "type": "crash", "raw": raw[:1000]})
                except Exception:
                    pass

    scoring: Dict[str, Any] = {}
    for i, c in enumerate(crashes):
        cid = c.get("id", f"crash_{i}")
        scoring[cid] = _score_crash(cid, c, patterns)

    scoring_path = results_dir / "scoring.json"
    with open(scoring_path, "w", encoding="utf-8") as f:
        json.dump(scoring, f, indent=2)

    report_lines = [
        "# Vulnerability Report",
        "",
        f"Repository: {repo}",
        f"Contracts: {len(contracts)}",
        "",
        "## Findings",
        "",
    ]
    for cid, s in scoring.items():
        report_lines.append(f"### {cid}")
        report_lines.append(f"- **Type:** {s.get('type', 'unknown')}")
        report_lines.append(f"- **Severity:** {s.get('severity', 'unknown')}")
        report_lines.append(f"- **Score:** {s.get('score', 0)}")
        report_lines.append("")

    report_path = results_dir / "report.md"
    report_path.write_text("\n".join(report_lines), encoding="utf-8")
    logger.info("Report written to %s", report_path)
    return 0


def main(repo_path: str, **kwargs: Any) -> int:
    """CLI entrypoint."""
    return run_ityfuzz(repo_path, **kwargs)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("repo_path", help="Repository path")
    p.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    p.add_argument("-f", "--flash-loan", action="store_true")
    p.add_argument("--parallel", type=int, default=1)
    p.add_argument("--ityfuzz-bin", default=None)
    args = p.parse_args()
    sys.exit(run_ityfuzz(
        args.repo_path,
        timeout=args.timeout,
        flash_loan=args.flash_loan,
        parallel=args.parallel,
        ityfuzz_bin=args.ityfuzz_bin,
    ))
