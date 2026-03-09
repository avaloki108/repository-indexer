# Audit Agent Workflow

When auditing a repository indexed by this tool:

## 1. Always search the index first

Before reading arbitrary files, run:

- `search_repo("delegatecall")`
- `search_repo("external call before state update")`
- `search_repo("transferFrom")`
- `search_repo("msg.sender authorization")`
- `search_repo("reentrancy risk")`

## 2. Use security filters

Narrow results with payload filters:

- `search_repo("external calls", has_external_call=True)`
- `search_repo("delegatecall usage", uses_delegatecall=True)`

## 3. Trace high-risk functions

Use the call graph to follow execution:

- `trace_call_path("withdraw")`
- `trace_call_path("deposit")`

Identify functions where:
- External calls occur before state updates
- User input reaches low-level calls

## 4. Then inspect

Use returned `file` and `lines` to open only the relevant code.

## Look for

- delegatecall
- external calls
- transfer / transferFrom
- authorization checks
- Follow call graph edges to trace execution paths
