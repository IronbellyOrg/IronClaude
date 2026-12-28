"""Arch-lint walker — Contract #5 + #8 anti-duplication enforcement.

Per BUILD-REQUEST §R0 item 3 + §Contract items #5 and #8, no module
outside :mod:`superclaude.contracts` may redefine a constant whose name or
literal value is owned by the contracts registry.

This walker:

1. Imports :mod:`superclaude.contracts` to learn the canonical constant
   names (``__all__`` membership: ``ID_PATTERNS``, ``CONVERGENCE_THRESHOLDS``,
   ``GATE_FIELD_NAMES``, ``THRESHOLDS``, ``UnaddressedInvariant``,
   ``AdversarialReturn``, ``RETURN_CONTRACTS``,
   ``ROADMAP_ENTITY_ID_FAMILIES``, ``TOOL_WRITE_ROADMAP_ID_FAMILIES``,
   ``roadmap_ids_pattern``) and the ID-pattern bodies they own.
2. Walks the AST of every ``.py`` file under the scan paths it is given, and
   nothing else: ``make lint-architecture`` gives it
   ``src/superclaude/cli/`` only.
3. Flags every ``ast.Assign`` / ``ast.AnnAssign`` that binds a canonical name,
   also inside a tuple, list or starred target.
4. Flags every string literal equal to an ID-pattern body of
   :data:`ID_PATTERNS` or :data:`ROADMAP_ENTITY_ID_FAMILIES`, except a
   docstring.
5. Flags every class, ``def`` or ``async def`` named like a canonical name.
6. Reports a file it cannot read, decode or parse as a violation.

The contracts module itself is skipped. Rules 3 to 5 are silenced by the
opt-out marker ``# arch-lint: allow-duplicate <reason>`` on the reported line.

Usage::

    uv run python -m superclaude.tools.arch_lint \\
        --check-contracts src/superclaude/contracts/__init__.py \\
        --scan-paths src/superclaude/cli/

Exit codes:
* ``0`` — clean.
* ``1`` — at least one violation.
* ``2`` — invocation error (missing path, etc).

The walker emits single-line errors of the form::

    <file>:<line>: arch-lint: <kind> '<name>' redefined here \\
      (canonical in src/superclaude/contracts/__init__.py)
    <file>:<line>: arch-lint: file could not be checked: <reason>

so editors and CI surfaces (GitHub Actions annotations) can render them
inline.
"""

from __future__ import annotations

import argparse
import ast
import importlib
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

_CANONICAL_MODULE = "superclaude.contracts"
_CANONICAL_RELPATH = Path("src/superclaude/contracts/__init__.py")
_ALLOW_MARKER = "arch-lint: allow-duplicate"


@dataclass(frozen=True)
class Violation:
    """A single arch-lint violation site."""

    path: Path
    lineno: int
    # "name-rebind" | "literal-duplicate" | "class-redef" | "function-redef"
    # | "unchecked"
    kind: str
    name: str
    detail: str

    def format(self) -> str:
        """Render a single-line message for CI / editor annotation."""
        if self.kind == "unchecked":
            return (
                f"{self.path}:{self.lineno}: arch-lint: "
                f"file could not be checked: {self.detail}"
            )
        return (
            f"{self.path}:{self.lineno}: arch-lint: "
            f"{self.kind} '{self.name}' redefined here "
            f"(canonical in {_CANONICAL_RELPATH}) — {self.detail}"
        )


def _load_canonical_constants() -> tuple[set[str], set[str]]:
    """Return ``(canonical_names, canonical_pattern_bodies)``.

    Imports :mod:`superclaude.contracts`. If the import fails the lint
    cannot meaningfully run — surface the failure as a violation-class
    error in the caller.
    """
    module = importlib.import_module(_CANONICAL_MODULE)
    canonical_names: set[str] = set(getattr(module, "__all__", []))
    id_patterns: dict[str, str] = getattr(module, "ID_PATTERNS", {})
    entity_patterns: dict[str, str] = getattr(module, "ROADMAP_ENTITY_ID_FAMILIES", {})
    canonical_pattern_bodies = {*id_patterns.values(), *entity_patterns.values()}
    return canonical_names, canonical_pattern_bodies


def _iter_python_files(scan_paths: Iterable[Path]) -> Iterable[Path]:
    """Yield every ``.py`` file under each scan path (recursive)."""
    for root in scan_paths:
        if root.is_file() and root.suffix == ".py":
            yield root
        elif root.is_dir():
            yield from sorted(root.rglob("*.py"))


def _line_has_allow_marker(source_lines: list[str], lineno: int) -> bool:
    """Check whether the line at ``lineno`` (1-based) carries the opt-out."""
    if not 1 <= lineno <= len(source_lines):
        return False
    return _ALLOW_MARKER in source_lines[lineno - 1]


def _is_canonical_file(path: Path) -> bool:
    """Return True iff ``path`` is the canonical contracts module."""
    # Resolve to handle absolute / relative invocations uniformly.
    return path.resolve().match(str(_CANONICAL_RELPATH))


def _pattern_owner(body: str) -> str:
    """Name the contracts constant that owns a pattern body."""
    module = importlib.import_module(_CANONICAL_MODULE)
    if body in getattr(module, "ROADMAP_ENTITY_ID_FAMILIES", {}).values():
        return "ROADMAP_ENTITY_ID_FAMILIES"
    return "ID_PATTERNS"


def _bound_names(target: ast.expr) -> Iterable[str]:
    """Yield every plain name an assignment target binds."""
    if isinstance(target, ast.Name):
        yield target.id
    elif isinstance(target, (ast.Tuple, ast.List)):
        for element in target.elts:
            yield from _bound_names(element)
    elif isinstance(target, ast.Starred):
        yield from _bound_names(target.value)


def _unchecked(path: Path, error: Exception) -> list[Violation]:
    return [
        Violation(
            path=path,
            lineno=getattr(error, "lineno", None) or 1,
            kind="unchecked",
            name="",
            detail=f"{type(error).__name__}: {getattr(error, 'msg', None) or error}",
        )
    ]


def scan_file(
    path: Path,
    canonical_names: set[str],
    canonical_pattern_bodies: set[str],
) -> list[Violation]:
    """Scan a single Python file for contract-constant violations.

    Returns a list of :class:`Violation` instances; empty if the file is
    clean. A file that cannot be read, decoded or parsed gives one
    ``unchecked`` violation. The canonical contracts file is skipped (it owns
    the constants).
    """
    if _is_canonical_file(path):
        return []

    try:
        # utf-8-sig: a byte order mark is valid Python, not an unparsable file
        source = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeDecodeError) as error:
        return _unchecked(path, error)

    source_lines = source.splitlines()

    try:
        tree = ast.parse(source, filename=str(path))
    except (SyntaxError, ValueError) as error:
        return _unchecked(path, error)

    # R3: precompute the id()-set of docstring Constant nodes so Rule 2 does not
    # flag a docstring whose entire value happens to equal a canonical ID-pattern
    # body. The walker below is a flat ``ast.walk`` (parent-blind), so docstrings
    # are identified structurally here: the first statement of a Module /
    # ClassDef / FunctionDef / AsyncFunctionDef body, when it is an ``Expr``
    # wrapping a ``str`` ``Constant``. Defensive hardening — the walker returns 0
    # violations on the current tree and must continue to; a real top-level /
    # assignment literal of the same body is unaffected and still flags.
    docstring_node_ids: set[int] = set()
    for _parent in ast.walk(tree):
        if isinstance(
            _parent,
            (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef),
        ):
            _body = getattr(_parent, "body", None)
            if _body and isinstance(_body[0], ast.Expr):
                _doc = _body[0].value
                if isinstance(_doc, ast.Constant) and isinstance(_doc.value, str):
                    docstring_node_ids.add(id(_doc))

    violations: list[Violation] = []

    for node in ast.walk(tree):
        # Rule 1: name rebinding via Assign / AnnAssign on a contract constant.
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets: list[ast.expr]
            if isinstance(node, ast.Assign):
                targets = list(node.targets)
            else:
                targets = [node.target]
            for name in (n for tgt in targets for n in _bound_names(tgt)):
                if name in canonical_names:
                    if _line_has_allow_marker(source_lines, node.lineno):
                        continue
                    violations.append(
                        Violation(
                            path=path,
                            lineno=node.lineno,
                            kind="name-rebind",
                            name=name,
                            detail=(
                                "constant owned by superclaude.contracts; "
                                "import instead of redefine"
                            ),
                        )
                    )

        # Rule 2: string literal that exactly matches a canonical ID pattern body.
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            # R3: a docstring whose entire value equals a pattern body is not a
            # re-inlined constant — skip it (the literal still flags elsewhere).
            if id(node) in docstring_node_ids:
                continue
            if node.value in canonical_pattern_bodies:
                if _line_has_allow_marker(source_lines, node.lineno):
                    continue
                violations.append(
                    Violation(
                        path=path,
                        lineno=node.lineno,
                        kind="literal-duplicate",
                        name=node.value,
                        detail=(
                            "ID-pattern body owned by "
                            f"superclaude.contracts.{_pattern_owner(node.value)}; "
                            "import the body instead of inlining the literal"
                        ),
                    )
                )

        # Rule 3 (R1.1 Step 6.3): a class or function shadowing a canonical name.
        # Neither is an Assign/AnnAssign, so the name-rebind rule misses both.
        if (
            isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name in canonical_names
        ):
            if _line_has_allow_marker(source_lines, node.lineno):
                continue
            is_class = isinstance(node, ast.ClassDef)
            violations.append(
                Violation(
                    path=path,
                    lineno=node.lineno,
                    kind="class-redef" if is_class else "function-redef",
                    name=node.name,
                    detail=(
                        "name owned by superclaude.contracts; "
                        "import instead of redefine"
                    ),
                )
            )

    return violations


def check_paths(
    canonical_file: Path,
    scan_paths: list[Path],
) -> list[Violation]:
    """Run the walker across ``scan_paths`` and return all violations.

    ``canonical_file`` is currently informational (the canonical names are
    loaded via import) but is accepted so future versions can read the AST
    of the contracts module directly without importing (relevant if the
    module gains import-time side effects).
    """
    _ = canonical_file  # reserved for future AST-based loader
    canonical_names, canonical_pattern_bodies = _load_canonical_constants()
    violations: list[Violation] = []
    for py_file in _iter_python_files(scan_paths):
        violations.extend(scan_file(py_file, canonical_names, canonical_pattern_bodies))
    return violations


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint. See module docstring for usage / exit codes."""
    parser = argparse.ArgumentParser(
        prog="superclaude.tools.arch_lint",
        description=(
            "Contract #5 + #8 anti-duplication walker. "
            "Fails on a scanned file that redefines a constant the "
            "superclaude.contracts registry owns, or that cannot be checked."
        ),
    )
    parser.add_argument(
        "--check-contracts",
        type=Path,
        default=_CANONICAL_RELPATH,
        help=(
            "Path to the canonical contracts file (informational; "
            "constants are loaded via import)."
        ),
    )
    parser.add_argument(
        "--scan-paths",
        nargs="+",
        type=Path,
        required=True,
        help="One or more directories or files to scan recursively.",
    )
    args = parser.parse_args(argv)

    for scan_path in args.scan_paths:
        if not scan_path.exists():
            print(
                f"arch-lint: scan path does not exist: {scan_path}",
                file=sys.stderr,
            )
            return 2

    violations = check_paths(args.check_contracts, args.scan_paths)

    if not violations:
        print("arch-lint: PASS — no contract-constant duplications detected.")
        return 0

    for v in violations:
        print(v.format())
    print(
        f"arch-lint: FAIL — {len(violations)} violation(s). "
        f"Canonical constants live in {_CANONICAL_RELPATH}."
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
