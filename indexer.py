"""
Main repository indexer orchestration
"""

import hashlib
import json
import sys
import uuid
from pathlib import Path
from typing import Any, Dict, List

from qdrant_client.models import PointStruct

from ast_analyzer import ASTAnalyzer
from call_graph import CallGraphBuilder
from code_parser import CodeParser
from config import Config
from qdrant_manager import QdrantManager
from voyage_client import VoyageClient


def _chunk_hash_hex(file_path: str, start_line: int, content: str) -> str:
    """Deterministic hash for payload and ID derivation."""
    data = f"{file_path}\n{start_line}\n{content}"
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def _chunk_id_uuid(file_path: str, start_line: int, content: str) -> str:
    """Stable Qdrant point ID (UUID format); same chunk => same ID."""
    digest = hashlib.sha256(
        f"{file_path}\n{start_line}\n{content}".encode("utf-8")
    ).digest()
    return str(uuid.UUID(bytes=digest[:16]))


class RepoIndexer:
    """Orchestrates repository indexing with voyage-code-3 and Qdrant"""

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path).resolve()
        self.voyage = VoyageClient()
        self.qdrant = QdrantManager()
        self.parser = CodeParser(str(self.repo_path))
        self.ast_analyzer = ASTAnalyzer()
        self.call_graph_builder = CallGraphBuilder()
        self.config = Config()
        self.repo_name = self.repo_path.name or "repo"

    def index_repository(self):
        """Main indexing pipeline: parse → AST → call graph → embeddings → Qdrant."""
        print("=" * 60)
        print("📂 Parsing repository...")
        print("=" * 60)
        chunks = self.parser.parse_repository(show_progress=True)
        print(f"\n✓ Found {len(chunks)} code chunks")

        if not chunks:
            print("\n⚠️  No code chunks found to index")
            return

        print("\n" + "=" * 60)
        print("🌳 AST analysis...")
        print("=" * 60)
        ast_results = self.ast_analyzer.analyze(chunks)
        print(f"✓ Analyzed {len(ast_results)} chunks")

        print("\n" + "=" * 60)
        print("🔗 Call graph...")
        print("=" * 60)
        call_graph = self.call_graph_builder.build(ast_results)
        print(f"✓ Built graph with {len(call_graph['graph'])} nodes, {len(call_graph['edges'])} edges")

        # Extract texts for embedding (code chunks)
        texts = [chunk["content"] for chunk in ast_results]

        print("\n" + "=" * 60)
        print("🧠 Generating embeddings...")
        print("=" * 60)
        embeddings = self.voyage.embed_chunks(texts, show_progress=True)
        print(f"\n✓ Generated {len(embeddings)} embeddings")

        if len(embeddings) != len(ast_results):
            print(f"\n⚠️  Warning: Embedding count mismatch")
            print(f"  Chunks: {len(ast_results)}, Embeddings: {len(embeddings)}")

        print("\n" + "=" * 60)
        print("🗄️  Setting up Qdrant...")
        print("=" * 60)
        self.qdrant.create_collection()

        print("\n" + "=" * 60)
        print("💾 Storing in Qdrant...")
        print("=" * 60)
        points = []
        for i, chunk in enumerate(ast_results):
            content = chunk["content"]
            file_path = chunk["file_path"]
            start_line = chunk["start_line"]
            end_line = chunk["end_line"]
            chunk_hash = _chunk_hash_hex(file_path, start_line, content)
            point_id = _chunk_id_uuid(file_path, start_line, content)
            ast_data = chunk.get("ast_data") or {}
            payload = {
                "repo_name": self.repo_name,
                "file_path": file_path,
                "start_line": start_line,
                "end_line": end_line,
                "type": chunk["type"],
                "symbol_name": chunk.get("symbol_name"),
                "language": chunk.get("language"),
                "visibility": ast_data.get("visibility"),
                "calls": ast_data.get("calls", []),
                "external_calls": chunk.get("external_calls", []),
                "chunk_hash": chunk_hash,
                "content": content,
                "has_external_call": chunk.get("has_external_call", False),
                "uses_delegatecall": chunk.get("uses_delegatecall", False),
                "has_low_level_call": chunk.get("has_low_level_call", False),
                "has_selfdestruct": chunk.get("has_selfdestruct", False),
                "contract": chunk.get("contract"),
            }
            points.append(
                PointStruct(
                    id=point_id,
                    vector=embeddings[i],
                    payload=payload,
                )
            )

        # Embed and store call graph edges
        edges = call_graph.get("edges", [])
        if edges:
            edge_texts = [
                f"{e['caller']} calls {e['callee']}"
                for e in edges
            ]
            edge_embeddings = self.voyage.embed_chunks(edge_texts, show_progress=False)
            for j, e in enumerate(edges):
                if j < len(edge_embeddings):
                    edge_id = _chunk_id_uuid(
                        e["file_path"], e.get("line_number", 0), f"{e['caller']} -> {e['callee']}"
                    )
                    edge_payload = {
                        "type": "call_edge",
                        "caller": e["caller"],
                        "callee": e["callee"],
                        "file_path": e["file_path"],
                        "line_number": e.get("line_number"),
                        "repo_name": self.repo_name,
                    }
                    points.append(
                        PointStruct(
                            id=edge_id,
                            vector=edge_embeddings[j],
                            payload=edge_payload,
                        )
                    )
            print(f"✓ Indexed {len(edges)} call-graph edges")

        self.qdrant.upsert_points(points)
        print(f"✓ Indexed {len(points)} total points\n")

        self._export_analysis(ast_results, call_graph)
        self._print_summary()

    def _export_analysis(
        self, ast_results: List[Dict[str, Any]], call_graph: Dict[str, Any]
    ) -> None:
        """Export contracts.json and call_graph.json for ityfuzz_bridge."""
        analysis_dir = self.repo_path / "analysis"
        analysis_dir.mkdir(parents=True, exist_ok=True)

        # Build contracts.json from Solidity function chunks
        # Track current contract per file (Solidity function chunks may not include contract)
        current_contract: Dict[str, str] = {}
        contracts_map: Dict[str, Dict[str, Any]] = {}
        for chunk in ast_results:
            if chunk.get("language") != "solidity":
                continue
            file_path = chunk.get("file_path", "")
            chunk_type = chunk.get("type", "")
            # Update current contract when we see a contract/class chunk
            if chunk_type == "class" and "contract" in (chunk.get("content") or "").lower():
                name = chunk.get("symbol_name")
                if name:
                    current_contract[file_path] = name
            contract = chunk.get("contract") or current_contract.get(file_path)
            if not contract:
                continue
            if chunk_type not in ("function",):
                continue
            ast_data = chunk.get("ast_data") or {}
            func = {
                "name": chunk.get("symbol_name"),
                "visibility": ast_data.get("visibility"),
                "params": ast_data.get("param_types", []),
                "modifiers": ast_data.get("modifiers", []),
                "has_external_call": chunk.get("has_external_call", False),
                "uses_delegatecall": chunk.get("uses_delegatecall", False),
                "has_low_level_call": chunk.get("has_low_level_call", False),
                "has_selfdestruct": chunk.get("has_selfdestruct", False),
            }
            if contract not in contracts_map:
                fp = chunk.get("file_path", "")
                try:
                    fp_resolved = Path(fp).resolve()
                    repo_resolved = self.repo_path.resolve()
                    if str(fp_resolved).startswith(str(repo_resolved)):
                        fp = str(fp_resolved.relative_to(repo_resolved))
                except (ValueError, TypeError):
                    pass
                contracts_map[contract] = {
                    "name": contract,
                    "file": fp.replace("\\", "/"),
                    "functions": [],
                }
            contracts_map[contract]["functions"].append(func)

        contracts_json = {"contracts": list(contracts_map.values())}
        contracts_path = analysis_dir / "contracts.json"
        with open(contracts_path, "w", encoding="utf-8") as f:
            json.dump(contracts_json, f, indent=2)
        print(f"✓ Exported {contracts_path}")

        # Export call_graph.json
        edges = call_graph.get("edges", [])
        call_graph_json = {"edges": edges}
        call_graph_path = analysis_dir / "call_graph.json"
        with open(call_graph_path, "w", encoding="utf-8") as f:
            json.dump(call_graph_json, f, indent=2)
        print(f"✓ Exported {call_graph_path}")

    def search(self, query: str, limit: int = 5):
        """
        Search indexed code.

        Args:
            query: Search query
            limit: Number of results
        """
        try:
            query_embedding = self.voyage.embed([query])[0]
            results = self.qdrant.search(query_embedding, limit=limit)

            print(f"\n{'=' * 60}")
            print(f"🔍 Search results for: '{query}'")
            print(f"{'=' * 60}\n")

            if not results:
                print("No results found\n")
                return

            for i, result in enumerate(results, 1):
                payload = result.payload
                print(f"{i}. 📄 {payload['file_path']}:{payload['start_line']}")
                print(f"   Type: {payload['type']}")
                print(f"   Score: {result.score:.4f}")
                print(
                    f"   {payload['content'][:200]}{'...' if len(payload['content']) > 200 else ''}"
                )
                print()
        except Exception as e:
            print(f"❌ Search error: {e}")

    def _print_summary(self):
        """Print indexing summary."""
        try:
            info = self.qdrant.get_collection_info()
            print("=" * 60)
            print("✅ INDEXING COMPLETE")
            print("=" * 60)
            print(f"Collection: {self.config.QDRANT_COLLECTION_NAME}")
            print(f"Vector count: {info.points_count}")
            print(f"Vector size: {self.config.QDRANT_VECTOR_SIZE}")
            print(f"Distance: COSINE")
            print("=" * 60)
        except Exception as e:
            print(f"Note: Could not retrieve collection info: {e}")


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python indexer.py <repository_path>")
        print("\nExample:")
        print("  python indexer.py /path/to/repository")
        sys.exit(1)

    repo_path = sys.argv[1]

    try:
        indexer = RepoIndexer(repo_path)
        indexer.index_repository()

        print("\n" + "=" * 60)
        print("📝 SEMANTIC SEARCH")
        print("=" * 60)
        print("Type your queries (empty line to exit)")
        print("=" * 60 + "\n")

        while True:
            try:
                query = input("Query: ").strip()
                if not query:
                    break
                indexer.search(query)
            except KeyboardInterrupt:
                print("\n\n👋 Exiting...")
                break

    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
