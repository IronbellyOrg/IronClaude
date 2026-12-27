"""Compare the Python test functions of two versions of a file as syntax trees."""

from __future__ import annotations

import ast
from collections import Counter

BLOCKS = (
    ast.If, ast.For, ast.AsyncFor, ast.While, ast.Match,
    ast.Try, getattr(ast, "TryStar", ast.Try), ast.With, ast.AsyncWith,
)


def _split(source: str, side: str) -> tuple[dict, list[str], dict]:
    """Tests (node, guard) by class path and name, every helper, and every class line by class."""
    try:
        tree = ast.parse(source)
    except SyntaxError as err:
        raise ValueError(f"the {side} version does not parse: {err}") from err
    tests, helpers, headers = {}, [], {}

    def walk(body: list, prefix: str, guard: tuple[str, ...]) -> None:
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test"):
                tests.setdefault(prefix + node.name, []).append((node, guard))
            elif isinstance(node, ast.ClassDef):
                fields = ("decorator_list", "bases", "keywords", "type_params")  # kept apart: a move between them counts
                headers.setdefault(prefix + node.name, []).append(str([*guard, *([ast.dump(n) for n in getattr(node, f, [])] for f in fields)]))
                walk(node.body, f"{prefix}{node.name}.", guard)
            elif isinstance(node, BLOCKS):
                conditions = [getattr(node, f, None) for f in ("test", "target", "iter", "subject")]
                conditions += getattr(node, "items", [])
                head = [ast.dump(n) for n in conditions if n]
                parts = [(f, getattr(node, f, [])) for f in ("body", "orelse", "finalbody")]
                parts += [(f"except {h.name} {h.type and ast.dump(h.type)}", h.body) for h in getattr(node, "handlers", [])]
                for case in getattr(node, "cases", []):
                    label = f"case {ast.dump(case.pattern)} {case.guard and ast.dump(case.guard)}"
                    parts.append((label, case.body))
                helpers.append(f"{prefix}{type(node).__name__} {head} {[label for label, _ in parts]}")  # the branch order too
                for label, inner in parts:
                    walk(inner, prefix, (*guard, label, *head))
            else:
                helpers.append(f"{prefix}{guard}{ast.dump(node)}")

    walk(tree.body, "", ())
    return tests, helpers, headers


def _pair(old: list, new: list) -> list[tuple]:
    """Each new definition with its earlier one: identical ones first, then by block, then in order."""
    left, found = list(old), {}
    for same in (lambda a, b: (ast.dump(a[0]), a[1]) == (ast.dump(b[0]), b[1]),
                 lambda a, b: a[1] == b[1],
                 lambda a, b: ast.dump(a[0]) == ast.dump(b[0]), lambda a, b: True):
        for i, item in enumerate(new):
            match = None if i in found else next((o for o in left if same(o, item)), None)
            if match:
                found[i] = match
                left.remove(match)
    return [(found.get(i), item) for i, item in enumerate(new)]


def changed_tests(before: str, after: str) -> dict:
    """Added or edited tests, and whether anything that is not a test changed."""
    old, old_helpers, old_headers = _split(before, "earlier")
    new, new_helpers, new_headers = _split(after, "later")
    # A whole added or removed class is judged by its members; a kept class by its class line too.
    changed = old_helpers != new_helpers
    for name in old_headers.keys() & new_headers.keys():
        was, now = Counter(old_headers[name]), Counter(new_headers[name])
        changed = changed or bool(was - now and now - was) or (was == now and old_headers[name] != new_headers[name])
    tests = []
    for name, found in new.items():
        for earlier, (node, guard) in _pair(old.get(name, []), found):
            changed = changed or bool(earlier and earlier[1] != guard)
            if not earlier or ast.dump(earlier[0]) != ast.dump(node):
                tests.append({"name": name, "before": earlier and earlier[0], "after": node})
    return {"tests": tests, "helper_changed": changed}
