"""
Retrieval gateway for audit agents.
Exposes semantic search and call-graph tracing over the indexed repository.
"""

from typing import Any, Dict, List, Optional

from qdrant_client.models import Filter, FieldCondition, MatchValue

from qdrant_manager import QdrantManager
from voyage_client import VoyageClient


class RepoSearchTool:
    """
    Gateway for agents to query the indexed repository.
    Use search() for semantic code lookup and trace_call_path() for execution flow.
    """

    def __init__(self):
        self.voyage = VoyageClient()
        self.qdrant = QdrantManager()

    def search(
        self,
        query: str,
        limit: int = 8,
        code_only: bool = True,
        has_external_call: Optional[bool] = None,
        uses_delegatecall: Optional[bool] = None,
    ) -> List[Dict[str, Any]]:
        """
        Search the indexed repository for relevant code.

        Args:
            query: Semantic search query (e.g. "delegatecall usage", "external call before state update")
            limit: Maximum number of results
            code_only: If True, exclude call_edge points (return only code chunks)
            has_external_call: If True, filter to chunks with external calls
            uses_delegatecall: If True, filter to chunks using delegatecall

        Returns:
            List of { file, symbol, lines, content, type, score, has_external_call, ... }
        """
        embedding = self.voyage.embed([query])[0]

        must = []
        must_not = []
        if code_only:
            must_not.append(
                FieldCondition(key="type", match=MatchValue(value="call_edge")),
            )
        if has_external_call is True:
            must.append(
                FieldCondition(key="has_external_call", match=MatchValue(value=True)),
            )
        if uses_delegatecall is True:
            must.append(
                FieldCondition(key="uses_delegatecall", match=MatchValue(value=True)),
            )

        query_filter = None
        if must or must_not:
            query_filter = Filter(
                must=must if must else None,
                must_not=must_not if must_not else None,
            )

        results = self.qdrant.search(
            query_vector=embedding,
            limit=limit,
            query_filter=query_filter,
        )

        output = []
        for r in results:
            payload = r.payload or {}
            start = payload.get("start_line", 0)
            end = payload.get("end_line", 0)
            item = {
                "file": payload.get("file_path"),
                "symbol": payload.get("symbol_name"),
                "lines": f"{start}-{end}" if start and end else "",
                "content": payload.get("content"),
            }
            if payload.get("type"):
                item["type"] = payload["type"]
            if hasattr(r, "score") and r.score is not None:
                item["score"] = r.score
            if payload.get("has_external_call") is not None:
                item["has_external_call"] = payload["has_external_call"]
            if payload.get("uses_delegatecall") is not None:
                item["uses_delegatecall"] = payload["uses_delegatecall"]
            if payload.get("has_low_level_call") is not None:
                item["has_low_level_call"] = payload["has_low_level_call"]
            if payload.get("contract"):
                item["contract"] = payload["contract"]
            output.append(item)
        return output

    def trace_call_path(self, function_name: str, max_depth: int = 5) -> List[str]:
        """
        Return call graph paths starting from a function name.

        Args:
            function_name: Function to trace (e.g. "withdraw", "Vault.withdraw")
            max_depth: Maximum depth of traversal

        Returns:
            List of call chains as strings, e.g. ["withdraw -> token.transfer"]
        """
        scroll_filter = Filter(
            must=[FieldCondition(key="type", match=MatchValue(value="call_edge"))],
        )
        points = self.qdrant.scroll(scroll_filter=scroll_filter, limit=50000)

        graph: Dict[str, List[str]] = {}
        for p in points:
            payload = p.payload or {}
            caller = payload.get("caller")
            callee = payload.get("callee")
            if caller and callee:
                graph.setdefault(caller, []).append(callee)

        def _matches(name: str) -> bool:
            if not function_name:
                return False
            return (
                name == function_name
                or name.endswith("." + function_name)
                or function_name in name
            )

        start_nodes = [n for n in graph if _matches(n)]
        if not start_nodes:
            return []

        chains: List[str] = []

        def _dfs(node: str, path: List[str], depth: int) -> None:
            if depth > max_depth:
                if path:
                    chains.append(" -> ".join(path))
                return
            new_path = path + [node]
            callees = graph.get(node, [])
            if not callees:
                chains.append(" -> ".join(new_path))
            else:
                for callee in callees:
                    _dfs(callee, new_path, depth + 1)

        for start in start_nodes:
            _dfs(start, [], 0)

        if not chains:
            for start in start_nodes:
                callees = graph.get(start, [])
                if callees:
                    for c in callees[:5]:
                        chains.append(f"{start} -> {c}")
                else:
                    chains.append(start)

        return list(dict.fromkeys(chains))[:20]
