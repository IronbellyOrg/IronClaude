"""Find every place that starts a process or hands out the Orca runner (issue 1210, Task 16).

A small AST walker for the call-site tests. A *site* is a call to a process starter, a call of a
runner by name, or a reference to ``orca_runner`` passed on or used as a default. For a call it also
resolves the literal argv where it can: a list literal, a name assigned a list literal in the same
function (with ``+=`` extensions, which give a second variant), or the return list of a helper in the
same file. A word that is not a string literal is ``None``: it fits only a template placeholder.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from pathlib import Path

from superclaude.cli.engine.allowlist import Policy

ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / "src" / "superclaude" / "cli"
STARTERS = {
    "subprocess.run",
    "subprocess.Popen",
    "subprocess.call",
    "subprocess.check_call",
    "subprocess.check_output",
    "os.system",
    "os.execv",
    "os.execvp",
    "os.popen",
}
RUNNERS = {
    "orca_runner",  # the unchecked runner
    "read_runner",  # the checked ask runners of ``relay`` and ``commands`` (Task 17)
    "send_runner",
    "control_runner",
    "type_runner",
    "runner",
    "_call",
}  # ``_call(runner, argv)`` takes its argv second
REF_NAMES = {
    "orca_runner",
    "control_runner",
}  # handed to another function or used as a default


@dataclass(frozen=True)
class Site:
    path: str  # relative to the folder that was scanned
    func: str  # the innermost function that holds the site
    kind: str  # the callee, or ``ref:orca_runner`` for a reference that is not a call
    variants: tuple[tuple[str | None, ...], ...]  # resolved argv; empty when unresolved
    line: int


def dotted(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return f"{dotted(node.value)}.{node.attr}"
    return ""


def _consts(tree: ast.Module) -> dict[str, str | int]:
    """The module-level ``NAME = "text"`` and ``NAME = 5`` assignments of a file."""
    found: dict[str, str | int] = {}
    for stmt in tree.body:
        if (
            isinstance(stmt, ast.Assign)
            and len(stmt.targets) == 1
            and isinstance(stmt.targets[0], ast.Name)
            and isinstance(stmt.value, ast.Constant)
            and isinstance(stmt.value.value, (str, int))
        ):
            found[stmt.targets[0].id] = stmt.value.value
    return found


def word(e: ast.AST, consts: dict[str, str | int]) -> str | None:
    """A word of an argv: a string literal, a named constant, an f-string or ``str()`` of those."""
    if isinstance(e, ast.Constant) and isinstance(e.value, str):
        return e.value
    if isinstance(e, ast.Name) and e.id in consts:
        return str(consts[e.id])
    if (
        isinstance(e, ast.Call)
        and dotted(e.func) == "str"
        and len(e.args) == 1
        and isinstance(e.args[0], ast.Name)
        and e.args[0].id in consts
    ):
        return str(consts[e.args[0].id])
    if isinstance(e, ast.JoinedStr):
        parts = []
        for part in e.values:
            if isinstance(part, ast.Constant):
                parts.append(str(part.value))
            elif isinstance(part, ast.FormattedValue) and isinstance(
                part.value, ast.Name
            ):
                if part.value.id not in consts:
                    return None
                parts.append(str(consts[part.value.id]))
            else:
                return None
        return "".join(parts)
    return None


def tokens(node: ast.List, consts: dict[str, str | int]) -> tuple[str | None, ...]:
    return tuple(word(e, consts) for e in node.elts)


def _returned_list(tree: ast.Module, name: str) -> ast.List | None:
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef) and fn.name == name:
            for node in ast.walk(fn):
                if isinstance(node, ast.Return) and isinstance(node.value, ast.List):
                    return node.value
    return None


def resolve(
    node: ast.AST, func: ast.AST | None, tree: ast.Module
) -> tuple[tuple[str | None, ...], ...]:
    consts = _consts(tree)
    if isinstance(node, ast.List):
        return (tokens(node, consts),)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        found = _returned_list(tree, node.func.id)
        return (tokens(found, consts),) if found is not None else ()
    if isinstance(node, ast.Name) and func is not None:
        base: tuple[str | None, ...] | None = None
        extras: list[tuple[str | None, ...]] = []
        for stmt in ast.walk(func):
            if isinstance(stmt, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == node.id for t in stmt.targets
            ):
                got = resolve(stmt.value, func, tree)
                base = got[0] if got else None
            elif (
                isinstance(stmt, ast.AugAssign)
                and isinstance(stmt.target, ast.Name)
                and stmt.target.id == node.id
                and isinstance(stmt.value, ast.List)
            ):
                extras.append(tokens(stmt.value, consts))
        if base is None:
            return ()
        return (base, *(base + e for e in extras))
    return ()


def sites_in(path: Path, rel: str) -> list[Site]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found: list[Site] = []

    def walk(node: ast.AST, func: ast.AST | None) -> None:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for default in (*node.args.defaults, *node.args.kw_defaults):
                if isinstance(default, ast.Name) and default.id in REF_NAMES:
                    found.append(
                        Site(rel, node.name, f"ref:{default.id}", (), default.lineno)
                    )
            func = node
        if isinstance(node, ast.Call):
            name = dotted(node.func)
            fname = getattr(func, "name", "<module>")
            if name in STARTERS or name in RUNNERS:
                index = 1 if name == "_call" else 0
                arg = node.args[index] if len(node.args) > index else None
                variants = resolve(arg, func, tree) if arg is not None else ()
                found.append(Site(rel, fname, name, variants, node.lineno))
            for arg in (*node.args, *(k.value for k in node.keywords)):
                if isinstance(arg, ast.Name) and arg.id in REF_NAMES:
                    found.append(Site(rel, fname, f"ref:{arg.id}", (), arg.lineno))
        for child in ast.iter_child_nodes(node):
            walk(child, func)

    walk(tree, None)
    return found


def shape_ok(policy: Policy, argv: tuple[str | None, ...]) -> bool:
    """True when ``argv`` fits a template: a literal word equals or fully matches, a ``None`` word
    stands in for a placeholder."""
    for template in policy.templates:
        if len(template) != len(argv):
            continue
        ok = True
        for want, got in zip(template, argv):
            pattern = policy.placeholders.get(want)
            if got is None:
                ok = pattern is not None
            elif pattern is None:
                ok = want == got
            else:
                ok = re.fullmatch(pattern, got, re.DOTALL) is not None
            if not ok:
                break
        if ok and not policy.forbidden.intersection(a for a in argv if a):
            return True
    return False
