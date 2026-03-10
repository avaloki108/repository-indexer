#!/usr/bin/env python3
"""
Full automation pipeline: index → patterns → targets → sequences → seeds → compile → fuzz → report.
"""

import argparse
import logging
import sys
from pathlib import Path

# Add parent for imports
sys.path.insert(0, str(Path(__file__).resolve().parent))

from indexer import RepoIndexer
from ityfuzz_bridge.pattern_detector import main as run_pattern_detector
from ityfuzz_bridge.generate_targets import main as run_generate_targets
from ityfuzz_bridge.state_strategy import main as run_state_strategy
from ityfuzz_bridge.sequence_generator import main as run_sequence_generator
from ityfuzz_bridge.seed_generator import main as run_seed_generator
from ityfuzz_bridge.run_ityfuzz import run_ityfuzz

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("run_autofuzz")


def main() -> int:
    parser = argparse.ArgumentParser(description="ItyFuzz autofuzz pipeline")
    parser.add_argument("repo", type=str, help="Repository path to fuzz")
    parser.add_argument("--timeout", type=int, default=300, help="Fuzz run timeout (seconds)")
    parser.add_argument("-f", "--flash-loan", action="store_true", help="Enable flash loan for ItyFuzz")
    parser.add_argument("--parallel", type=int, default=1, help="Parallel fuzz workers")
    parser.add_argument("--ityfuzz-bin", type=str, default=None, help="Path to ityfuzz binary")
    parser.add_argument("--skip-patterns", action="store_true", help="Skip pattern detection")
    parser.add_argument("--skip-seeds", action="store_true", help="Skip seed generation")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    if not repo.exists() or not repo.is_dir():
        logger.error("Repository not found: %s", repo)
        return 1

    logger.info("Pipeline: %s", repo)

    # 1. Index repository
    logger.info("Step 1: Indexing repository...")
    try:
        indexer = RepoIndexer(str(repo))
        indexer.index_repository()
    except Exception as e:
        logger.error("Indexing failed: %s", e)
        return 1

    # 2. Detect patterns
    if not args.skip_patterns:
        logger.info("Step 2: Detecting patterns...")
        if run_pattern_detector(str(repo)) != 0:
            logger.warning("Pattern detection had issues, continuing")

    # 3. Generate targets
    logger.info("Step 3: Generating targets...")
    if run_generate_targets(str(repo)) != 0:
        logger.error("Target generation failed")
        return 1

    # 4. State strategy
    logger.info("Step 4: Computing priorities...")
    if run_state_strategy(str(repo)) != 0:
        logger.warning("State strategy had issues, continuing")

    # 5. Generate sequences
    logger.info("Step 5: Generating sequences...")
    if run_sequence_generator(str(repo)) != 0:
        logger.warning("Sequence generation had issues, continuing")

    # 6. Generate seeds
    if not args.skip_seeds:
        logger.info("Step 6: Generating seeds...")
        if run_seed_generator(str(repo)) != 0:
            logger.warning("Seed generation had issues, continuing")

    # 7-9. Compile, run ItyFuzz, report
    logger.info("Step 7-9: Compiling and running ItyFuzz...")
    if run_ityfuzz(
        str(repo),
        timeout=args.timeout,
        flash_loan=args.flash_loan,
        parallel=args.parallel,
        ityfuzz_bin=args.ityfuzz_bin,
    ) != 0:
        logger.error("ItyFuzz run failed")
        return 1

    logger.info("Pipeline complete. Report: %s/results/report.md", repo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
