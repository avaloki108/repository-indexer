# Repository Indexer – Pipeline Architecture

## New pipeline (after extension)

```
repo (path)
   │
   ▼
┌──────────────────┐
│  CodeParser       │  parse_repository()
│  (code_parser)    │  → chunks with content, file_path, start_line, end_line,
└────────┬─────────┘    type, symbol_name, language, ast_data: None
         │
         ▼
┌──────────────────┐
│  ASTAnalyzer      │  analyze(chunks)
│  (ast_analyzer)   │  → Python: ast module (functions, classes, params, calls)
└────────┬─────────┘  → Solidity: regex (contract, function, modifier, visibility,
         │              external_calls: .call, .delegatecall, .transfer, .send)
         │             + security flags: has_external_call, uses_delegatecall, has_low_level_call
         ▼
┌──────────────────┐
│  CallGraphBuilder │  build(ast_results)
│  (call_graph)     │  → graph: { "Caller.full": ["callee1", "callee2"], ... }
└────────┬─────────┘  → edges: [{ caller, callee, file_path, line_number }, ...]
         │
         ▼
┌──────────────────┐
│  VoyageClient    │  embed_chunks(texts)  for code chunks
│  (voyage_client) │  embed_chunks(edge_texts)  for "caller calls callee"
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  QdrantManager   │  create_collection()  then  upsert_points(points)
│  (qdrant_manager)│  Points: code snippets + call_edge points (same collection)
└──────────────────┘
```

## Data flow

| Stage        | Input                    | Output |
|-------------|--------------------------|--------|
| Parser      | repo path                | Chunks with `ast_data: None` |
| ASTAnalyzer | Chunks                   | Chunks + `ast_data`, `external_calls`, security flags |
| CallGraph   | AST-analyzed chunks      | `{ graph, edges }` |
| Voyage      | chunk contents + edge texts | Vectors (1024-dim) |
| Qdrant      | (id, vector, payload)   | Stored code points + call_edge points |

## Vector payloads

**Code chunk payload:**

- `repo_name`, `file_path`, `start_line`, `end_line`, `type`, `symbol_name`, `language`
- `visibility`, `calls`, `external_calls`, `chunk_hash`, `content`
- `has_external_call`, `uses_delegatecall`, `has_low_level_call`, `contract`

**Call edge payload:**

- `type: "call_edge"`, `caller`, `callee`, `file_path`, `line_number`, `repo_name`

## CLI

Unchanged:

```bash
python indexer.py /path/to/repo
# or
index /path/to/repo
```

Requirements: `VOYAGE_API_KEY` set, Qdrant running at `QDRANT_URL`.
