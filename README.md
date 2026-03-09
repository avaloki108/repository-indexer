# Repository Indexer

Semantic code indexing for **security auditing** using **voyage-code-3** (1024 dimensions) and **Qdrant**. Index source code once, then run semantic search over functions, classes, and Solidity constructs (modifiers, events, etc.) without re-walking the repo.

## Features

- **Smart Code Parsing**: Extracts functions, classes, modifiers, events, structs, and other logical blocks (including Solidity)
- **AST Analysis**: Structural analysis (Python via stdlib `ast`, Solidity via regex) – parameters, visibility, calls, external calls
- **Call Graph**: Caller–callee edges indexed for flow analysis (external calls, recursive chains, high-risk flows)
- **Embedding Generation**: voyage-code-3 (1024 dimensions)
- **Vector Storage**: Qdrant with COSINE similarity; collection is created only if missing (no wipe on re-run)
- **Stable Vector IDs**: Deterministic hashes so re-indexing is incremental and does not duplicate vectors
- **Semantic Search**: Find code by meaning (e.g. "access control checks", "reentrancy guard")
- **Audit Metadata**: File path, line range, type, repo name, language, symbol name, visibility, calls, external_calls, security flags (`has_external_call`, `uses_delegatecall`, `has_low_level_call`), chunk hash
- **Fast File Discovery**: Uses `git ls-files` when the directory is a git repo, otherwise falls back to filesystem walk
- **Ignore File**: `.indexerignore` (similar to `.gitignore`) to exclude paths from indexing

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `VOYAGE_API_KEY` | **Yes** | Voyage AI API key. Must be set in the environment; there is no default. |
| `QDRANT_URL` | No | Qdrant server URL (default: `http://localhost:6333`) |
| `QDRANT_COLLECTION_NAME` | No | Collection name (default: `code_index`) |

**Using a `.env` file:** Put `VOYAGE_API_KEY=your_key` in a `.env` file in the indexer project directory. The app loads that first (so the `index` command works from any working directory), then overrides with the current directory’s `.env` if present. Do not commit `.env`.

## Installation

### 1. Install Dependencies

```bash
cd indexer
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Start Qdrant

Using Docker Compose (recommended):

```bash
docker-compose up -d
```

Or with Docker directly:

```bash
docker run -p 6333:6333 \
  -v $(pwd)/qdrant_storage:/qdrant/storage \
  qdrant/qdrant:latest
```

### 3. Verify Qdrant

```bash
curl http://localhost:6333/health
```

## Usage

### The `index` command (run from anywhere)

From the indexer directory, install in editable mode so the `index` command is available:

```bash
cd /path/to/indexer
source venv/bin/activate
pip install -e .
```

Then from any directory (with the same venv activated, or with `venv/bin` on your `PATH`):

```bash
index /path/to/repo
```

`index` uses the `.env` in the indexer project directory first, so you don’t need to export `VOYAGE_API_KEY` in the shell.

### Example workflow

```bash
# Start Qdrant (data persists in ./qdrant_storage)
docker-compose up -d

# Ensure .env in the indexer dir has VOYAGE_API_KEY=your_key

# Index a repository (from anywhere, with venv active)
index /path/to/repo
# or
python indexer.py /path/to/repo
```

After indexing, use the interactive prompt to run semantic search (e.g. "access control", "reentrancy pattern").

### Index a Repository

```bash
export VOYAGE_API_KEY=your_key
python indexer.py /path/to/repository
```

### Incremental Indexing and Qdrant Persistence

- **Collection is never wiped.** If the collection already exists, it is reused; new/updated chunks are upserted by stable ID.
- **Stable IDs** are `sha256(file_path + start_line + content)`, so identical chunks get the same ID and re-indexing does not create duplicates.
- **Qdrant data** is stored in the volume you mount (e.g. `qdrant_storage/` with docker-compose). Restarting the container keeps the index.

### Ignore Patterns (.indexerignore)

In the repository root, add a `.indexerignore` file (one pattern per line, `#` for comments). Patterns are applied before indexing:

```
# Examples
*.min.js
**/generated/
/tests/
```

### Interactive Search

After indexing:

```
Query: access control vulnerability
Query: reentrancy pattern
Query: flash loan attack vector
```

### Python API

```python
from indexer import RepoIndexer

indexer = RepoIndexer("/path/to/repository")
indexer.index_repository()
indexer.search("delegatecall usage", limit=5)
```

### Agent Retrieval Tool (RepoSearchTool)

For audit agents (Cursor, OpenCode, Goose, MCP), use `RepoSearchTool` to query the index before reading files:

```python
from repo_search_tool import RepoSearchTool

tool = RepoSearchTool()
results = tool.search("delegatecall usage", limit=8)
paths = tool.trace_call_path("withdraw")
```

See [docs/agent_tools.md](docs/agent_tools.md) and [docs/tools_schema.json](docs/tools_schema.json) for tool definitions.

## Configuration

In `config.py` you can tune (do **not** put `VOYAGE_API_KEY` there):

- `QDRANT_URL`, `QDRANT_COLLECTION_NAME`, `QDRANT_VECTOR_SIZE` (1024 for voyage-code-3)
- `CHUNK_SIZE`, `BATCH_SIZE`, `API_DELAY`
- `CONTEXT_LINES` (optional ±lines around each chunk, default 10)
- `CODE_EXTENSIONS`, `EXCLUDE_DIRS`

## Security Auditing Use Case

1. **Index** the target repo (contracts, backend, or full monorepo):
   ```bash
   export VOYAGE_API_KEY=xxxx
   python indexer.py target_repo
   ```

2. **Search** for patterns relevant to your audit. Example queries:
   - **External call before state update** – find code that may be reentrancy-prone
   - **delegatecall to user controlled address** – unsafe delegatecall usage
   - **msg.sender used in authorization** – access control and privilege checks
   - **reentrancy risk** – external calls and state changes
   - **upgradeable proxy pattern** – proxy/delegatecall patterns
   - "where is user input validated"
   - "admin or owner only functions"
   - "external calls or delegatecall"
   - "event emission after state change"

3. **Re-index** after code changes; only changed chunks get new embeddings, and stable IDs avoid duplication.

## Audit Agent Workflow

When auditing a repository with an AI agent:

1. **Always search the index first** before reading files: `search_repo("delegatecall")`, `search_repo("external call before state update")`, `search_repo("msg.sender authorization")`.
2. **Use security filters** when available: `search_repo("external calls", has_external_call=True)` or `search_repo("delegatecall", uses_delegatecall=True)`.
3. **Trace high-risk functions:** `trace_call_path("withdraw")` to follow execution flow and spot external calls in the path.
4. **Then inspect:** Use returned `file` and `lines` to open only the relevant code.

This workflow turns the index into a reasoning engine—agents ask the map instead of wandering the forest. See `.cursor/rules/audit-agent-workflow.mdc` for Cursor-specific instructions.

## Supported Languages

- Python, JavaScript, TypeScript, Solidity (including modifier, constructor, fallback, receive, event, struct, error, interface, library)
- Go, Rust, C, C++, Java, Ruby, PHP, Swift, Kotlin, Scala

## Model and Vector Size

- **Model:** voyage-code-3  
- **Vector size:** 1024 (used for Qdrant collection creation and embeddings)

## Performance

| Repository | Files | Chunks | Index Time |
|------------|--------|--------|------------|
| Small      | ~50    | 200-500 | 1-2 min    |
| Medium     | ~500   | 2k-10k  | 5-10 min   |
| Large      | ~5k    | 20k-50k | 15-30 min  |

Using `git ls-files` in a git repo reduces filesystem work and improves indexing speed on large trees.

## Troubleshooting

**`VOYAGE_API_KEY environment variable is required`**  
Put `VOYAGE_API_KEY=your_key` in a `.env` file in the indexer project directory, or run `export VOYAGE_API_KEY=your_key` before `index` or `python indexer.py`.

**Qdrant connection error**  
Ensure Qdrant is running: `docker-compose up -d` or `curl http://localhost:6333/health`

**API rate limit**  
Reduce `BATCH_SIZE` in `config.py`

**Memory issues**  
Reduce `CHUNK_SIZE` or `CONTEXT_LINES` in `config.py`
