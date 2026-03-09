"""
Repository Indexer Configuration
"""

import os
from typing import List

# Load .env so "index" works from anywhere: project .env first, then cwd
try:
    from dotenv import load_dotenv
    _project_dir = os.path.dirname(os.path.abspath(__file__))
    load_dotenv(os.path.join(_project_dir, ".env"))  # indexer project .env first
    load_dotenv()  # then cwd (allows override)
except ImportError:
    pass

# Voyage API key: from environment or .env (no hardcoded default)
VOYAGE_API_KEY = os.environ.get("VOYAGE_API_KEY")
if not VOYAGE_API_KEY:
    raise RuntimeError(
        "VOYAGE_API_KEY environment variable is required. "
        "Example: export VOYAGE_API_KEY=your_key && python indexer.py repo/"
    )


class Config:
    """Configuration for voyage-code-3 and Qdrant indexing"""

    # Voyage AI API (validated above at import)
    VOYAGE_API_KEY = VOYAGE_API_KEY
    VOYAGE_MODEL = "voyage-code-3"
    VOYAGE_BASE_URL = "https://api.voyageai.com/v1"

    # Qdrant
    QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
    QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME", "code_index")
    QDRANT_VECTOR_SIZE = 1024  # voyage-code-3 output dimension (context=32k)

    # File processing
    CODE_EXTENSIONS: List[str] = [
        ".py",
        ".js",
        ".ts",
        ".tsx",
        ".jsx",
        ".java",
        ".go",
        ".rs",
        ".cpp",
        ".c",
        ".sol",
        ".rb",
        ".php",
        ".swift",
        ".kt",
        ".scala",
    ]

    EXCLUDE_DIRS: List[str] = [
        "node_modules",
        "venv",
        ".venv",
        "__pycache__",
        ".git",
        "dist",
        "build",
        "target",
        "bin",
        "obj",
        ".idea",
        ".vscode",
        "coverage",
        ".pytest_cache",
        ".tox",
        ".eggs",
        ".mypy_cache",
        "htmlcov",
    ]

    # Chunking parameters
    CHUNK_SIZE = 500  # approximate tokens per chunk
    BATCH_SIZE = 128  # embeddings per API call
    API_DELAY = 0.1  # seconds between batches (rate limiting)

    # Optional context window: include ±N lines around each chunk (do not exceed model context)
    CONTEXT_LINES = 10

    # Minimum chunk size (in characters) to index
    MIN_CHUNK_SIZE = 50
