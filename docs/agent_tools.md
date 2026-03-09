# Agent Tools for Repository Indexer

Tools for Cursor, OpenCode, Goose, or MCP agents to query the indexed repository.

## search_repo

Search the indexed repository for relevant code using semantic embeddings. Prefer this before reading arbitrary files.

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| query | string | Yes | - | Semantic search query |
| limit | integer | No | 8 | Maximum results |
| code_only | boolean | No | true | Exclude call_edge points (code chunks only) |
| has_external_call | boolean | No | - | Filter to chunks with external calls |
| uses_delegatecall | boolean | No | - | Filter to chunks using delegatecall |

**Returns:** List of `{ file, symbol, lines, content, type, score, has_external_call, ... }`

**Example queries:**
- `search_repo("delegatecall usage")`
- `search_repo("external call before state update")`
- `search_repo("msg.sender authorization")`
- `search_repo("reentrancy risk", has_external_call=True)`

## trace_call_path

Return call graph paths starting from a function name. Uses the indexed call graph.

**Parameters:**

| Name | Type | Required | Default | Description |
|------|------|----------|---------|-------------|
| function_name | string | Yes | - | Function to trace (e.g. "withdraw", "Vault.withdraw") |
| max_depth | integer | No | 5 | Maximum traversal depth |

**Returns:** List of call chains (e.g. `["withdraw -> token.transfer"]`)

**Example:**
- `trace_call_path("withdraw")`
- `trace_call_path("deposit", max_depth=3)`

## Usage from Python

```python
from repo_search_tool import RepoSearchTool

tool = RepoSearchTool()
results = tool.search("delegatecall usage", limit=5)
paths = tool.trace_call_path("withdraw")
```

## Usage from CLI (for agents)

```bash
cd /path/to/indexer
source venv/bin/activate
python -c "
from repo_search_tool import RepoSearchTool
tool = RepoSearchTool()
print(tool.search('delegatecall'))
"
```
