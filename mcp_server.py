#!/usr/bin/env python3
"""
Repository Indexer MCP Server
Exposes semantic search and call-graph tracing over indexed repositories.
Requires: VOYAGE_API_KEY, Qdrant running, repository pre-indexed via `index`.
"""

import asyncio
import json
from typing import Any, Optional

from mcp.server import Server
from mcp.types import Tool, TextContent
import mcp.server.stdio

app = Server("repository-indexer-mcp")


def _get_tool() -> "RepoSearchTool":
    """Lazy-load RepoSearchTool to defer config/env validation until first use."""
    from repo_search_tool import RepoSearchTool
    return RepoSearchTool()


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="search_repo",
            description="Search the indexed repository for relevant code using semantic embeddings. Prefer this before reading arbitrary files. Use for patterns like delegatecall, external calls, transfer, authorization, reentrancy, access control.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Semantic search query (e.g. 'delegatecall usage', 'external call before state update')",
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of results",
                        "default": 8,
                    },
                    "code_only": {
                        "type": "boolean",
                        "description": "Exclude call_edge points, return only code chunks",
                        "default": True,
                    },
                    "has_external_call": {
                        "type": "boolean",
                        "description": "Filter to chunks with external calls",
                    },
                    "uses_delegatecall": {
                        "type": "boolean",
                        "description": "Filter to chunks using delegatecall",
                    },
                },
                "required": ["query"],
            },
        ),
        Tool(
            name="trace_call_path",
            description="Return call graph paths starting from a function name (e.g. withdraw, deposit). Uses the indexed call graph. Helps trace execution flow and external calls.",
            inputSchema={
                "type": "object",
                "properties": {
                    "function_name": {
                        "type": "string",
                        "description": "Function to trace (e.g. 'withdraw', 'Vault.withdraw')",
                    },
                    "max_depth": {
                        "type": "integer",
                        "description": "Maximum traversal depth",
                        "default": 5,
                    },
                },
                "required": ["function_name"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    def _run_sync() -> str:
        tool = _get_tool()
        if name == "search_repo":
            query = arguments.get("query", "")
            limit = arguments.get("limit", 8)
            code_only = arguments.get("code_only", True)
            has_external_call = arguments.get("has_external_call")
            uses_delegatecall = arguments.get("uses_delegatecall")
            results = tool.search(
                query=query,
                limit=limit,
                code_only=code_only,
                has_external_call=has_external_call,
                uses_delegatecall=uses_delegatecall,
            )
            return json.dumps(results, indent=2)
        elif name == "trace_call_path":
            function_name = arguments.get("function_name", "")
            max_depth = arguments.get("max_depth", 5)
            paths = tool.trace_call_path(
                function_name=function_name,
                max_depth=max_depth,
            )
            return json.dumps(paths, indent=2)
        else:
            raise ValueError(f"Unknown tool: {name}")

    try:
        result = await asyncio.to_thread(_run_sync)
        return [TextContent(type="text", text=result)]
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {e}")]


async def _run_server():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options(),
        )


def main():
    asyncio.run(_run_server())


if __name__ == "__main__":
    main()
