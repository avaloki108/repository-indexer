# ItyFuzz Bridge

Static analysis → fuzz targets → ItyFuzz execution. Connects repository-indexer with [ItyFuzz](https://docs.ityfuzz.rs/) for automated smart contract fuzzing.

## Overview

- **No harness contracts.** ItyFuzz operates on compiled `.abi` and `.bin` artifacts.
- **Pipeline:** Index repo → detect patterns → generate manifest, sequences, seeds → compile → run ItyFuzz → report.

## Directory Structure

```
<repo>/
  analysis/
    contracts.json      # Contract/function export from indexer
    call_graph.json     # Call graph edges
    patterns.json       # DeFi vulnerability patterns (with confidence)
  targets/
    manifest.json       # Fuzz targets (entrypoints, risk functions)
    sequences.json      # Candidate call sequences (scored)
    priorities.json    # Per-function fuzz priority
    seeds.json         # Boundary values, multi-tx seeds
  results/
    logs/               # Run logs
    crashes/            # Crash artifacts
    traces/             # Parsed traces
    scoring.json        # Per-crash severity scores
    report.md           # Vulnerability report
```

## Usage

### Full pipeline

```bash
python run_autofuzz.py ./target_protocol
python run_autofuzz.py ./target_protocol --timeout 3600 -f
python run_autofuzz.py ./target_protocol --parallel 4 --timeout 1800
```

### Step-by-step

```bash
index ./target_protocol
python -m ityfuzz_bridge.pattern_detector ./target_protocol
python -m ityfuzz_bridge.generate_targets ./target_protocol
python -m ityfuzz_bridge.state_strategy ./target_protocol
python -m ityfuzz_bridge.sequence_generator ./target_protocol
python -m ityfuzz_bridge.seed_generator ./target_protocol
python -m ityfuzz_bridge.run_ityfuzz ./target_protocol --timeout 600
```

## Environment

- `ITYFUZZ_BIN` — Path to ityfuzz binary (default: `ityfuzz` from PATH)
- `ITYFUZZ_TIMEOUT` — Default fuzz timeout in seconds (optional)

## Requirements

- Python 3.10+
- [ItyFuzz](https://docs.ityfuzz.rs/) built and on PATH
- For compilation: Foundry (`forge`) or `solc`
- repository-indexer dependencies (qdrant-client, etc.)

## Example manifest.json

```json
{
  "protocol": "Vault",
  "contracts": [
    {
      "name": "Vault",
      "file": "src/Vault.sol",
      "entrypoints": [
        { "name": "deposit", "params": ["uint256"] },
        { "name": "withdraw", "params": ["uint256"] }
      ],
      "risk_functions": ["withdraw"],
      "dependencies": ["Token.transfer"]
    }
  ]
}
```

## Example seeds.json

```json
{
  "seeds": [
    { "function": "deposit", "args": [0], "contract": "Vault" },
    { "function": "deposit", "args": [1], "contract": "Vault" },
    { "function": "withdraw", "args": [1], "contract": "Vault" }
  ],
  "sequences": [
    [
      { "function": "deposit", "args": [100] },
      { "function": "withdraw", "args": [100] }
    ]
  ]
}
```
