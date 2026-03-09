"""
Call graph extraction from analyzed code chunks.
Maps callers to callees for vulnerability and flow analysis.
"""

from typing import Any, Dict, List, Optional

# Edge structure: caller, callee, file_path, line_number
Edge = Dict[str, Any]


class CallGraphBuilder:
    """
    Build a call graph from AST-analyzed chunks.
    Input: list of enriched chunks (with ast_data.calls, symbol_name, file_path, etc.)
    Output: graph dict and list of edges for storage.
    """

    def __init__(self):
        self._graph: Dict[str, List[str]] = {}
        self._edges: List[Edge] = []

    def build(self, analyzed_chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Build call graph from analyzed chunks.

        Args:
            analyzed_chunks: Chunks with ast_data.calls, symbol_name, file_path, start_line, contract (optional)

        Returns:
            {
                "graph": { "Caller.full_name": ["callee1", "callee2"], ... },
                "edges": [ {"caller": str, "callee": str, "file_path": str, "line_number": int }, ... ]
            }
        """
        self._graph = {}
        self._edges = []

        # Map (file_path, symbol) -> full name for disambiguation
        for ch in analyzed_chunks:
            caller_full = self._full_symbol_name(ch)
            calls = (ch.get("ast_data") or {}).get("calls", []) or ch.get("calls", [])
            file_path = ch.get("file_path", "")
            start_line = ch.get("start_line", 0)

            callees: List[str] = []
            for callee in calls:
                # Resolve callee to a possible full name if we have contract context
                callee_name = self._resolve_callee(callee, ch, analyzed_chunks)
                callees.append(callee_name)
                self._edges.append({
                    "caller": caller_full,
                    "callee": callee_name,
                    "file_path": file_path,
                    "line_number": start_line,
                })
            if caller_full:
                self._graph[caller_full] = list(dict.fromkeys(callees))

        return {"graph": self._graph, "edges": self._edges}

    def _full_symbol_name(self, chunk: Dict[str, Any]) -> str:
        """Produce a unique symbol name: Contract.function or file-scoped function."""
        contract = chunk.get("contract")
        symbol = chunk.get("symbol_name") or chunk.get("ast_data", {}).get("symbol_name")
        file_path = chunk.get("file_path", "")
        if not symbol:
            return ""
        if contract:
            return f"{contract}.{symbol}"
        # Python / other: use file path as namespace to avoid collisions
        base = file_path.replace("\\", "/").split("/")[-1] if file_path else "module"
        return f"{base}.{symbol}"

    def _resolve_callee(
        self, callee: str, caller_chunk: Dict[str, Any], all_chunks: List[Dict[str, Any]]
    ) -> str:
        """
        Resolve callee to a full name when possible (e.g. token.transfer -> ERC20.transfer).
        Otherwise return bare name.
        """
        contract = caller_chunk.get("contract")
        # If we have contract context, external calls often look like "token.transfer"
        if "." in callee:
            return callee
        # Try to find a matching symbol in same file or known contracts
        for ch in all_chunks:
            sym = ch.get("symbol_name") or (ch.get("ast_data") or {}).get("symbol_name")
            if sym == callee:
                full = self._full_symbol_name(ch)
                if full:
                    return full
        return callee

    def get_edges_for_storage(self) -> List[Edge]:
        """Return edges in format suitable for Qdrant payload (call_edge)."""
        return list(self._edges)
