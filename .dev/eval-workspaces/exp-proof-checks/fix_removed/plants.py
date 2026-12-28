"""Weaken proving tests (issue 1672, part 08). Run as a script it picks ten proved cases and writes `plants.json`."""

from __future__ import annotations

import ast
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PER_WAY = {"empty": 3, "true": 3, "swallow": 2, "skip": 2}  # ten plants; `compared with itself` was dropped
WAYS = tuple(PER_WAY)
FRAME = re.compile(r"^(\S+\.py):(\d+): ", re.M)  # both pytest layouts end or start a frame with `path:line: `


def functions(tree: ast.AST, prefix: str = "") -> dict[str, ast.AST]:
    """Every function by its dotted class path and name."""
    found = {}
    for node in ast.iter_child_nodes(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            found[prefix + node.name] = node
        else:
            inner = f"{prefix}{node.name}." if isinstance(node, ast.ClassDef) else prefix
            found.update(functions(node, inner))
    return found


def _calls(node: ast.AST) -> list[str]:
    return [getattr(n.func, "attr", getattr(n.func, "id", "")) for n in ast.walk(node) if isinstance(n, ast.Call)]


def _change(node: ast.AST, way: str) -> bool:
    """Weaken one test function in place; False when this way does not apply to it."""
    if way == "empty":
        node.body = [ast.Pass()]
    elif way == "swallow":
        handler = ast.ExceptHandler(type=ast.Name("BaseException", ast.Load()), name=None, body=[ast.Pass()])
        node.body = [ast.Try(body=node.body, handlers=[handler], orelse=[], finalbody=[])]
    elif way == "skip":
        node.decorator_list.insert(0, ast.parse("pytest.mark.skip", mode="eval").body)
    else:
        asserts = [n for n in ast.walk(node) if isinstance(n, ast.Assert)]
        # assert statements must be the only checks, or the untouched check still proves the fix
        if not asserts or any(c in ("raises", "warns", "fail") or c.startswith("assert") for c in _calls(node)):
            return False
        for statement in asserts:
            statement.test = ast.Constant(True)
    return True


def rewrite(source: str, names: set[str], way: str) -> str | None:
    """The source with the named tests weakened, or None when the way does not apply to every one."""
    tree = ast.parse(source)
    found = functions(tree)
    for name in names:
        before = ast.dump(found[name]) if name in found else None
        if before is None or not _change(found[name], way) or ast.dump(found[name]) == before:
            return None
    if way == "skip" and not any(isinstance(n, ast.Import) and any(a.name == "pytest" and not a.asname for a in n.names)
                                 for n in tree.body):
        first = 1 if ast.get_docstring(tree) is not None else 0
        while first < len(tree.body) and getattr(tree.body[first], "module", None) == "__future__":
            first += 1
        tree.body.insert(first, ast.Import(names=[ast.alias("pytest")]))
    return ast.unparse(ast.fix_missing_locations(tree)) + "\n"


def own_assert(source: str, path: str, name: str, message: str, text: str) -> bool:
    """Whether a failure without the fix is an `assert` statement of the test function itself."""
    frames = FRAME.findall(text)
    node = functions(ast.parse(source)).get(name)
    if not message.startswith(("assert", "AssertionError")) or not frames or node is None:
        return False
    file, line = frames[-1]  # the deepest frame
    return file.endswith(path) and any(isinstance(n, ast.Assert) and n.lineno <= int(line) <= n.end_lineno
                                       for n in ast.walk(node))


def eligible(row: dict, info: dict) -> bool:
    """Proved, and every other passing test answers the same in both runs without the fix."""
    return row["outcome"] == "proved" and info["stable"]


def ways(info: dict) -> list[str]:
    """The ways that apply to all the proving tests of one case. The weakened answer is never looked at."""
    names: dict[str, set[str]] = {}
    for path, name, _ in info["proving"]:
        names.setdefault(path, set()).add(name)
    found = []
    for way in WAYS:
        if any(rewrite(info["sources"][path], tests, way) is None for path, tests in names.items()):
            continue
        if way == "true" and not all(
                own_assert(info["sources"][path], path, name, *entry[1:])
                for path, name, entries in info["proving"] for entry in entries):
            continue
        if way == "skip" and not any(name not in names.get(path, ()) for path, name in info["passing"]):
            continue
        found.append(way)
    return found


def main() -> int:
    """Walk the reserve from its end until each way has its plants."""
    sys.path.insert(0, str(HERE.parent))
    import common
    from fix_removed import check

    rules = HERE.parent / "rules"
    rule = {**common.load_rule(rules / "shared.json"),
            **common.load_rule(rules / "fix_removed.json", ("since", "scored", "pilot", "plants"))}
    reserve = common.draw("fix_removed", check.pool(common.REPO, rule), rule)["reserve"]
    listed = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    used = {*listed["scored"], *listed["pilot"]}
    used |= {entry[key] for entry in listed["replaced"] for key in ("case", "replaced_by")}
    chosen, count = [], Counter()
    for case in reversed(reserve):
        if len(chosen) == rule["plants"]:
            break
        if case in used:
            continue
        with common.box() as box:
            row, info = check.detail(case, box)
        way = next((w for w in ways(info) if count[w] < PER_WAY[w]), None) if eligible(row, info) else None
        print(f"{case[:10]} {row['state']} {row['outcome']} {way or ''}", flush=True)
        if way:
            count[way] += 1
            tests = {path: sorted({n for p, n, _ in info["proving"] if p == path}) for path, _, _ in info["proving"]}
            chosen.append({"case": case, "way": way, "tests": tests})
            (HERE / "plants.json").write_text(json.dumps(chosen, indent=1) + "\n", encoding="utf-8")
    print(f"{len(chosen)} of {rule['plants']} plants")
    return 0 if len(chosen) == rule["plants"] else 1


if __name__ == "__main__":
    sys.exit(main())
