"""
AST-based structural analysis for code indexing.
Supports Python (stdlib ast) and Solidity (regex fallback).
"""

import ast
import re
from typing import Any, Dict, List, Optional

# Solidity external call patterns (low-level / dangerous)
EXTERNAL_CALL_PATTERNS = [
    r"\.call\s*\(",
    r"\.delegatecall\s*\(",
    r"\.transfer\s*\(",
    r"\.send\s*\(",
]
EXTERNAL_CALL_RE = re.compile("|".join(EXTERNAL_CALL_PATTERNS))
DELEGATECALL_RE = re.compile(r"\.delegatecall\s*\(", re.IGNORECASE)
LOW_LEVEL_RE = re.compile(r"\.(call|delegatecall|staticcall)\s*\(", re.IGNORECASE)
SELFDESTRUCT_RE = re.compile(r"\bselfdestruct\s*\(", re.IGNORECASE)


class ASTAnalyzer:
    """
    Analyze code structure using language-specific parsing.
    Detects functions, classes/contracts, parameters, visibility, external calls.
    """

    def __init__(self):
        self._external_call_re = EXTERNAL_CALL_RE
        self._delegatecall_re = DELEGATECALL_RE
        self._low_level_re = LOW_LEVEL_RE

    def analyze(self, chunks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Analyze each chunk and attach ast_data (and security flags where applicable).

        Args:
            chunks: List of enriched chunks from parser (content, file_path, language, etc.)

        Returns:
            Same list with ast_data, external_calls, and security flags added per chunk.
        """
        result = []
        for chunk in chunks:
            enriched = dict(chunk)
            content = chunk.get("content", "")
            file_path = chunk.get("file_path", "")
            language = (chunk.get("language") or "unknown").lower()
            start_line = chunk.get("start_line", 0)
            end_line = chunk.get("end_line", 0)

            ast_data: Dict[str, Any] = {
                "parameters": [],
                "param_types": [],
                "modifiers": [],
                "calls": [],
                "visibility": None,
                "external_calls": [],
            }
            security = {
                "has_external_call": False,
                "uses_delegatecall": False,
                "has_low_level_call": False,
                "has_selfdestruct": False,
            }
            node_info: Optional[Dict[str, Any]] = None

            if language == "python":
                node_info = self._analyze_python(content, file_path, start_line)
                if node_info:
                    ast_data["parameters"] = node_info.get("parameters", [])
                    ast_data["calls"] = node_info.get("calls", [])
                    ast_data["visibility"] = node_info.get("visibility")
                    ast_data["external_calls"] = []  # Python: no Solidity-style external calls
            elif language == "solidity":
                node_info = self._analyze_solidity(content, file_path, start_line)
                if node_info:
                    ast_data["parameters"] = node_info.get("parameters", [])
                    ast_data["param_types"] = node_info.get("param_types", [])
                    ast_data["modifiers"] = node_info.get("modifiers", [])
                    ast_data["calls"] = node_info.get("calls", [])
                    ast_data["visibility"] = node_info.get("visibility")
                    ast_data["external_calls"] = node_info.get("external_calls", [])
                    security["has_external_call"] = bool(node_info.get("external_calls"))
                    security["uses_delegatecall"] = self._delegatecall_re.search(content) is not None
                    security["has_low_level_call"] = self._low_level_re.search(content) is not None
                    security["has_selfdestruct"] = SELFDESTRUCT_RE.search(content) is not None

            enriched["ast_data"] = ast_data
            enriched["external_calls"] = ast_data.get("external_calls", [])
            enriched["has_external_call"] = security["has_external_call"]
            enriched["uses_delegatecall"] = security["uses_delegatecall"]
            enriched["has_low_level_call"] = security["has_low_level_call"]
            enriched["has_selfdestruct"] = security["has_selfdestruct"]
            if node_info and "symbol_name" in node_info:
                enriched["symbol_name"] = node_info["symbol_name"]
            if node_info and "contract" in node_info and node_info["contract"]:
                enriched["contract"] = node_info["contract"]
            result.append(enriched)

        return result

    def _analyze_python(
        self, content: str, file_path: str, start_line: int
    ) -> Optional[Dict[str, Any]]:
        """Use stdlib ast to extract function/class info and calls."""
        try:
            tree = ast.parse(content)
        except SyntaxError:
            return None

        visitor = _PythonASTVisitor(start_line)
        visitor.visit(tree)

        if not visitor.symbol_name:
            return None

        return {
            "symbol_name": visitor.symbol_name,
            "type": visitor.symbol_type,
            "parameters": visitor.parameters,
            "calls": visitor.calls,
            "visibility": None,
            "decorators": visitor.decorators,
        }

    def _analyze_solidity(
        self, content: str, file_path: str, start_line: int
    ) -> Optional[Dict[str, Any]]:
        """Regex-based extraction for Solidity: contract, function, modifier, visibility, external_calls."""
        lines = content.split("\n")
        contract = None
        # Detect contract name from first lines
        for line in lines[:20]:
            m = re.match(r"\s*contract\s+(\w+)", line)
            if m:
                contract = m.group(1)
                break

        # Function / modifier / constructor
        first_line = lines[0].strip() if lines else ""
        symbol_name = None
        symbol_type = "function"
        visibility = None
        parameters: List[str] = []

        # modifier name
        m = re.match(r"^\s*modifier\s+(\w+)", first_line, re.IGNORECASE)
        if m:
            symbol_name = m.group(1)
            symbol_type = "modifier"
        # function name
        if not symbol_name:
            m = re.match(
                r"^\s*function\s+(\w+)\s*\(",
                first_line,
                re.IGNORECASE,
            )
            if m:
                symbol_name = m.group(1)
            else:
                m = re.match(r"^\s*function\s+(\w+)\s*\([^)]*\)", first_line, re.IGNORECASE)
                if m:
                    symbol_name = m.group(1)
        # constructor
        if "constructor" in first_line.lower():
            symbol_name = "constructor"
            symbol_type = "constructor"
        # fallback / receive
        if first_line.strip().startswith("fallback"):
            symbol_name = "fallback"
            symbol_type = "fallback"
        if first_line.strip().startswith("receive"):
            symbol_name = "receive"
            symbol_type = "receive"

        # Visibility: public, private, internal, external
        vis_match = re.search(
            r"\b(public|private|internal|external)\b",
            first_line,
            re.IGNORECASE,
        )
        if vis_match:
            visibility = vis_match.group(1).lower()

        # Parameter types and names from first line or next few (e.g. "uint256 amount")
        param_line = first_line
        for line in lines[1:5]:
            if ")" in line and "(" in param_line:
                param_line += " " + line
                break
            param_line += " " + line
        param_types: List[str] = []
        for m in re.finditer(
            r"(uint\d*|int\d*|address|bool|bytes\d*|string)\s+(\w+)", param_line
        ):
            param_types.append(m.group(1))
            parameters.append(m.group(2))

        # Modifiers applied to function (between ) and { or ;)
        modifiers: List[str] = []
        decl = first_line
        for line in lines[1:10]:
            decl += " " + line
            if "{" in decl or ";" in decl:
                break
        for m in re.finditer(r"\)\s*((?:\w+\s*)+?)(?:\s*\{|\s*;)", decl):
            mods_str = m.group(1).strip()
            for word in re.finditer(r"\b(\w+)\b", mods_str):
                name = word.group(1).lower()
                if name not in ("public", "private", "internal", "external", "view", "pure", "payable"):
                    modifiers.append(word.group(1))

        # External calls in body
        external_calls: List[str] = []
        for m in self._external_call_re.finditer(content):
            external_calls.append(m.group(0).strip())

        # Any identifier followed by ( as call (simplified)
        calls: List[str] = []
        for m in re.finditer(r"\b(\w+)\s*\(", content):
            name = m.group(1)
            if name not in ("function", "if", "for", "while", "switch", "return"):
                calls.append(name)

        if not symbol_name and not parameters and not calls and not external_calls:
            return None

        return {
            "symbol_name": symbol_name or "unknown",
            "type": symbol_type,
            "parameters": parameters,
            "param_types": param_types,
            "modifiers": modifiers,
            "calls": list(dict.fromkeys(calls)),
            "visibility": visibility,
            "external_calls": list(dict.fromkeys(external_calls)),
            "contract": contract,
        }


class _PythonASTVisitor(ast.NodeVisitor):
    """Collect function/class name, args, decorators, and call names from Python AST."""

    def __init__(self, line_offset: int):
        self.line_offset = line_offset
        self.symbol_name: Optional[str] = None
        self.symbol_type = "function"
        self.parameters: List[str] = []
        self.calls: List[str] = []
        self.decorators: List[str] = []
        self._in_target = False

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        if self.symbol_name is None:
            self.symbol_name = node.name
            self.symbol_type = "function"
            self.parameters = [a.arg for a in node.args.args if a.arg != "self"]
            self.decorators = []
            for d in node.decorator_list:
                if isinstance(d, ast.Name):
                    self.decorators.append(d.id)
                elif isinstance(d, ast.Attribute):
                    self.decorators.append(d.attr)
            self._collect_calls(node)
        self.generic_visit(node)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        if self.symbol_name is None:
            self.symbol_name = node.name
            self.symbol_type = "class"
            self.parameters = []
            self.decorators = []
            for d in node.decorator_list:
                if isinstance(d, ast.Name):
                    self.decorators.append(d.id)
            for stmt in node.body:
                self._collect_calls(stmt)
        self.generic_visit(node)

    def _collect_calls(self, node: ast.AST) -> None:
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                if isinstance(child.func, ast.Name):
                    self.calls.append(child.func.id)
                elif isinstance(child.func, ast.Attribute):
                    self.calls.append(child.func.attr)
