"""
Code repository parser for indexing
"""

import fnmatch
import os
import re
import subprocess
from pathlib import Path
from typing import List, Dict, Any, Optional

from config import Config


# Extension -> language label for metadata
EXT_TO_LANGUAGE: Dict[str, str] = {
    ".py": "python", ".js": "javascript", ".ts": "typescript", ".tsx": "tsx",
    ".jsx": "jsx", ".java": "java", ".go": "go", ".rs": "rust", ".cpp": "cpp",
    ".c": "c", ".sol": "solidity", ".rb": "ruby", ".php": "php", ".swift": "swift",
    ".kt": "kotlin", ".scala": "scala",
}


class CodeParser:
    """Parse code repository into chunks for embedding"""

    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path).resolve()
        self.config = Config()
        self._ignore_patterns: List[str] = []
        self._load_ignore_patterns()

        if not self.repo_path.exists():
            raise ValueError(f"Repository path does not exist: {self.repo_path}")

        if not self.repo_path.is_dir():
            raise ValueError(f"Repository path is not a directory: {self.repo_path}")

    def _load_ignore_patterns(self) -> None:
        """Load patterns from .indexerignore (similar to .gitignore)."""
        ignore_file = self.repo_path / ".indexerignore"
        if not ignore_file.is_file():
            return
        try:
            with open(ignore_file, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        self._ignore_patterns.append(line)
        except Exception:
            pass

    def _should_ignore(self, file_path: Path) -> bool:
        """Return True if file_path matches any .indexerignore pattern."""
        try:
            rel = file_path.resolve().relative_to(self.repo_path)
            path_str = str(rel).replace("\\", "/")
            parts = path_str.split("/")
            for pattern in self._ignore_patterns:
                if "/" in pattern:
                    if fnmatch.fnmatch(path_str, pattern) or pattern in path_str:
                        return True
                else:
                    if any(fnmatch.fnmatch(p, pattern) or pattern in p for p in parts):
                        return True
            return False
        except ValueError:
            return True

    def _get_code_file_paths(self) -> List[Path]:
        """Use git ls-files when repo is git, else rglob; return paths to index."""
        paths: List[Path] = []
        try:
            result = subprocess.run(
                ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                timeout=30,
            )
            if result.returncode == 0 and result.stdout:
                for line in result.stdout.strip().split("\n"):
                    line = line.strip()
                    if not line:
                        continue
                    p = self.repo_path / line
                    if p.is_file() and self.is_code_file(p) and not self._should_ignore(p):
                        paths.append(p)
                return paths
        except (FileNotFoundError, subprocess.TimeoutExpired, Exception):
            pass
        for file_path in self.repo_path.rglob("*"):
            if not file_path.is_file():
                continue
            if not self.is_code_file(file_path) or self._should_ignore(file_path):
                continue
            paths.append(file_path)
        return paths

    def is_code_file(self, file_path: Path) -> bool:
        """
        Check if file should be indexed.

        Args:
            file_path: Path to check

        Returns:
            True if file should be indexed
        """
        if file_path.suffix.lower() not in self.config.CODE_EXTENSIONS:
            return False

        for exclude in self.config.EXCLUDE_DIRS:
            if exclude in file_path.parts:
                return False

        return True

    def parse_repository(self, show_progress: bool = False) -> List[Dict[str, Any]]:
        """
        Parse all code files in repository.

        Args:
            show_progress: Print progress updates

        Returns:
            List of code chunks with metadata (content, file_path, start_line, end_line, type, symbol_name, language)
        """
        chunks: List[Dict[str, Any]] = []
        file_paths = self._get_code_file_paths()
        file_count = 0

        for file_path in file_paths:
            file_count += 1
            if show_progress and file_count % 100 == 0:
                print(f"  Parsed {file_count} files...")

            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()

                if not content.strip():
                    continue

                file_path_str = str(file_path)
                language = EXT_TO_LANGUAGE.get(file_path.suffix.lower(), "unknown")
                file_chunks = self._chunk_code(content, file_path_str, language)
                chunks.extend(file_chunks)

            except Exception as e:
                print(f"  Error reading {file_path}: {e}")

        return chunks

    def _chunk_code(self, content: str, file_path: str, language: str = "unknown") -> List[Dict[str, Any]]:
        """
        Split code into logical chunks.

        Args:
            content: File content
            file_path: Path to file
            language: Detected language for metadata

        Returns:
            List of code chunks with optional context window
        """
        functions = self._extract_functions(content, file_path, language)
        if functions:
            return self._apply_context_window(functions, content)
        return self._apply_context_window(
            self._simple_chunk(content, file_path, language), content
        )

    def _apply_context_window(
        self, chunks: List[Dict[str, Any]], full_content: str
    ) -> List[Dict[str, Any]]:
        """Optionally add ±CONTEXT_LINES around each chunk's content."""
        n = getattr(self.config, "CONTEXT_LINES", 0) or 0
        if n <= 0:
            return chunks
        lines = full_content.split("\n")
        result = []
        for ch in chunks:
            start_line = ch["start_line"]
            end_line = ch["end_line"]
            # 1-based to 0-based
            lo = max(0, start_line - 1 - n)
            hi = min(len(lines), end_line + n)
            context_content = "\n".join(lines[lo:hi])
            result.append(
                {
                    **ch,
                    "content": context_content,
                }
            )
        return result

    def _extract_functions(
        self, content: str, file_path: str, language: str = "unknown"
    ) -> List[Dict[str, Any]]:
        """
        Extract function/class and Solidity construct definitions.

        Args:
            content: File content
            file_path: Path to file
            language: Language for metadata

        Returns:
            List of code chunks (without context window applied)
        """
        chunks: List[Dict[str, Any]] = []
        lines = content.split("\n")
        current_chunk: List[str] = []
        chunk_start = 0

        # Patterns for function/class definitions and Solidity constructs
        patterns = [
            r"^\s*def\s+\w+",  # Python
            r"^\s*class\s+\w+",  # Python
            r"^\s*function\s+\w+",  # JavaScript/TypeScript
            r"^\s*const\s+\w+\s*=.*\([^)]*\)\s*=>",  # JS arrow function
            r"^\s*\w+\s+\w+\s*\([^)]*\)\s*{",  # C/C++/Java function
            r"^\s*public\s+\w+\s+\w+\s*\(",  # Java public
            r"^\s*private\s+\w+\s+\w+\s*\(",  # Java private
            r"^\s*func\s+\w+",  # Go
            r"^\s*fn\s+\w+",  # Rust
            r"^\s*contract\s+\w+",  # Solidity
            r"^\s*library\s+\w+",  # Solidity
            r"^\s*interface\s+\w+",  # Solidity, TypeScript
            # Solidity: modifier, constructor, fallback, receive, event, struct, error
            r"^\s*modifier\s+\w+",
            r"^\s*constructor\s*\(",
            r"^\s*fallback\s*\(",
            r"^\s*receive\s*\(",
            r"^\s*event\s+\w+",
            r"^\s*struct\s+\w+",
            r"^\s*error\s+\w+",
        ]

        for i, line in enumerate(lines):
            is_block_start = any(re.match(p, line) for p in patterns)

            if is_block_start and current_chunk:
                chunk_text = "\n".join(current_chunk)
                if len(chunk_text.strip()) >= self.config.MIN_CHUNK_SIZE:
                    chunks.append(
                        self._enrich_chunk(
                            chunk_text,
                            file_path,
                            chunk_start + 1,
                            i,
                            language,
                        )
                    )
                current_chunk = []
                chunk_start = i

            current_chunk.append(line)

        if current_chunk:
            chunk_text = "\n".join(current_chunk)
            if len(chunk_text.strip()) >= self.config.MIN_CHUNK_SIZE:
                chunks.append(
                    self._enrich_chunk(
                        chunk_text,
                        file_path,
                        chunk_start + 1,
                        len(lines),
                        language,
                    )
                )

        return chunks

    def _enrich_chunk(
        self,
        content: str,
        file_path: str,
        start_line: int,
        end_line: int,
        language: str,
    ) -> Dict[str, Any]:
        """Build chunk dict with placeholder ast_data for pipeline enrichment."""
        return {
            "content": content,
            "file_path": file_path,
            "start_line": start_line,
            "end_line": end_line,
            "type": self._detect_chunk_type(content),
            "symbol_name": self._extract_symbol_name(content),
            "language": language,
            "ast_data": None,  # Filled by ASTAnalyzer
        }

    def _extract_symbol_name(self, content: str) -> Optional[str]:
        """Extract symbol name from first line (e.g. function foo -> foo)."""
        line = content.strip().split("\n")[0] if content else ""
        # function name, modifier name, event name, struct name, etc.
        for pat in [
            r"^\s*(?:function|modifier|event|struct|error)\s+(\w+)",
            r"^\s*contract\s+(\w+)",
            r"^\s*interface\s+(\w+)",
            r"^\s*library\s+(\w+)",
            r"^\s*class\s+(\w+)",
            r"^\s*def\s+(\w+)",
            r"^\s*func\s+(\w+)",
            r"^\s*fn\s+(\w+)",
        ]:
            m = re.match(pat, line, re.IGNORECASE)
            if m:
                return m.group(1)
        return None

    def _simple_chunk(
        self, content: str, file_path: str, language: str = "unknown"
    ) -> List[Dict[str, Any]]:
        """
        Simple line-based chunking as fallback.

        Args:
            content: File content
            file_path: Path to file
            language: Language for metadata

        Returns:
            List of code chunks
        """
        chunks: List[Dict[str, Any]] = []
        lines = content.split("\n")
        chunk_size = max(50, self.config.CHUNK_SIZE * 8)

        for i in range(0, len(lines), chunk_size):
            chunk_lines = lines[i : i + chunk_size]
            chunk_text = "\n".join(chunk_lines)

            if len(chunk_text.strip()) >= self.config.MIN_CHUNK_SIZE:
                chunks.append(
                    {
                        "content": chunk_text,
                        "file_path": file_path,
                        "start_line": i + 1,
                        "end_line": min(i + chunk_size, len(lines)),
                        "type": "code",
                        "symbol_name": None,
                        "language": language,
                        "ast_data": None,
                    }
                )

        return chunks

    def _detect_chunk_type(self, content: str) -> str:
        """
        Detect type of code chunk.

        Args:
            content: Chunk content

        Returns:
            Chunk type (function, class, modifier, event, struct, error, code, etc.)
        """
        lower_content = content.lower().strip()
        first_line = lower_content.split("\n")[0] if lower_content else ""

        if first_line.startswith("modifier "):
            return "modifier"
        if first_line.startswith("event "):
            return "event"
        if first_line.startswith("struct "):
            return "struct"
        if first_line.startswith("error "):
            return "error"
        if "constructor" in first_line:
            return "constructor"
        if first_line.startswith("fallback") or first_line.startswith("receive"):
            return "fallback"
        if any(
            kw in lower_content
            for kw in ["class ", "contract ", "interface ", "library "]
        ):
            return "class"
        if any(
            kw in lower_content
            for kw in ["def ", "function ", "func ", "fn "]
        ):
            return "function"
        return "code"
