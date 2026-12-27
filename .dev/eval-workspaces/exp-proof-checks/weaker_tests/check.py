"""Check 3: flag a change that skips a test, weakens it, raises a time limit or adds an exception."""

from __future__ import annotations

import ast
import difflib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

import common
import testdiff

from superclaude.cli.evidence.secrets import redact

HERE = Path(__file__).resolve().parent
REPO = common.REPO
MARKERS = {"pytest.skip", "pytest.xfail", "pytest.mark.skip", "pytest.mark.skipif",
           "pytest.mark.xfail", "unittest.skip", "unittest.skipIf"}
ALWAYS = {"pytest.mark.skip", "pytest.mark.xfail", "unittest.skip"}
TIMED = re.compile("timeout|seconds|deadline", re.I)
WATCHED = re.compile("ALLOWED|EXEMPT|EXCEPTION|IGNORED|KNOWN_|BASELINE|ACCEPTED")
NUMBER = re.compile(r"\d+(?:\.\d+)?")
LIMIT = re.compile(r"""(?:timeout|deadline)[\w-]*["']?(?:\s*[:=]\s*|\s+)["']?(\d+(?:\.\d+)?)""", re.I)
LIST_FILES = (".secrets.baseline", "scripts/dependency_baseline.txt")
CONFIGS = ("src/superclaude/hooks/hooks.json", "pyproject.toml")


def _scope(root: ast.AST):
    """The nodes of one scope, nearest first: what a function inside holds is its own."""
    queue = list(ast.iter_child_nodes(root))
    for node in queue:
        yield node
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            queue.extend(ast.iter_child_nodes(node))


def _aliases(tree: ast.AST, outer: dict | None = None) -> dict[str, str]:
    """Names that stand for something of pytest or unittest in this scope, renamed or not."""
    names = dict(outer or {"pytest": "pytest", "unittest": "unittest"})
    for node in _scope(tree):
        if isinstance(node, ast.Import):
            names.update({a.asname: a.name for a in node.names if a.asname})
        elif isinstance(node, ast.ImportFrom) and node.module in ("pytest", "unittest"):
            names.update({a.asname or a.name: f"{node.module}.{a.name}" for a in node.names})
        elif isinstance(node, ast.Assign) and isinstance(node.value, (ast.Attribute, ast.Call)):
            target = _name(node.value, names)
            call = node.value if isinstance(node.value, ast.Call) else None
            if call and target.endswith("xfail") and (call.args or any(k.arg == "condition" for k in call.keywords)):
                target = "pytest.mark.skipif"  # a saved conditional xfail keeps its condition
            if target in MARKERS:
                names.update({t.id: target for t in node.targets if isinstance(t, ast.Name)})
    return names


def _name(node: ast.AST, names: dict) -> str:
    """The dotted name of a mark or a call, with the first part resolved; '' when there is none."""
    if isinstance(node, ast.Call):
        node = node.func
    if isinstance(node, ast.Attribute):
        base = _name(node.value, names)
        return base and f"{base}.{node.attr}"
    return names.get(node.id, "") if isinstance(node, ast.Name) else ""


def _marks(node: ast.AST, names: dict) -> int:
    """How many skip or xfail marks and calls a test function holds, also inside a `pytest.param`."""
    names = _aliases(node, names)
    calls = [n for part in node.body for n in ast.walk(part) if isinstance(n, ast.Call)]
    refs = [n for d in node.decorator_list for n in ast.walk(d) if isinstance(n, (ast.Attribute, ast.Name))]
    return sum(_name(n, names) in MARKERS for n in [*refs, *calls])


def _unconditional(node: ast.AST, names: dict) -> bool:
    marks = [d for d in node.decorator_list if _name(d, names) in ALWAYS]  # decorators see the outer names
    inner = _aliases(node, names)
    if any(not (isinstance(d, ast.Call) and _name(d, names).endswith("xfail")
                and (d.args or any(k.arg == "condition" for k in d.keywords))) for d in marks):
        return True
    return any(isinstance(s, ast.Expr) and _name(s.value, inner) in ("pytest.skip", "pytest.xfail") for s in node.body)


def _classes(node: ast.AST, prefix: str = ""):
    """Every class with its full path, so that two nested classes of one name stay apart."""
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.ClassDef):
            yield prefix + child.name, child
            yield from _classes(child, f"{prefix}{child.name}.")
        else:
            yield from _classes(child, prefix)


def _class_marks(tree: ast.AST, names: dict) -> Counter:
    return Counter({path: sum(_name(d, names) in MARKERS for d in n.decorator_list) for path, n in _classes(tree)})


def _checks(node: ast.AST) -> list[ast.AST]:
    """The `assert` statements and `pytest.raises` calls of a test; `assert a and b` counts as two."""
    found = []
    for n in ast.walk(node):
        if isinstance(n, ast.Assert):
            joined = isinstance(n.test, ast.BoolOp) and isinstance(n.test.op, ast.And)
            found += [ast.Assert(test=t, msg=n.msg) for t in n.test.values] if joined else [n]
        elif isinstance(n, ast.Call) and ast.unparse(n.func).endswith("raises"):
            found.append(n)
    return found


def _loosened(before: ast.AST, after: ast.AST) -> str:
    """The first `==` check whose left side is now only checked in a weaker way."""
    new = [n.test for n in _checks(after) if isinstance(n, ast.Assert)]
    exact = {ast.dump(t.left) for t in new if isinstance(t, ast.Compare) and isinstance(t.ops[0], ast.Eq)}
    weaker = {ast.dump(t.left) for t in new if isinstance(t, ast.Compare)
              and isinstance(t.ops[0], (ast.In, ast.GtE, ast.LtE, ast.NotEq, ast.IsNot))}
    weaker |= {ast.dump(t) for t in new if not isinstance(t, ast.Compare)}
    for old in _checks(before):
        test = old.test if isinstance(old, ast.Assert) else None
        if isinstance(test, ast.Compare) and isinstance(test.ops[0], ast.Eq):
            left = ast.dump(test.left)
            if left in weaker and left not in exact:
                return ast.unparse(test)
    return ""


def _limits(node: ast.AST) -> dict[str, list]:
    """The numbers given to each name or keyword that reads like a time limit, in source order."""
    found: dict[str, list] = {}
    for n in sorted(ast.walk(node), key=lambda n: (getattr(n, "lineno", 0), getattr(n, "col_offset", 0))):
        if isinstance(n, ast.keyword):
            pairs = [(n.arg or "", n.value)]
        elif isinstance(n, ast.Assign):
            pairs = [(ast.unparse(t), n.value) for t in n.targets]
        else:
            continue
        for name, value in pairs:
            if TIMED.search(name) and isinstance(value, ast.Constant) and type(value.value) in (int, float):
                found.setdefault(name, []).append(value.value)
    return found


def _rose(old: list, new: list) -> bool:
    """A limit grew: largest against largest, or call by call when the number of calls is the same."""
    pairs = [*zip(sorted(old, reverse=True), sorted(new, reverse=True))]
    if len(old) == len(new):
        pairs += zip(old, new)
    return any(b > a for a, b in pairs)


def _module_names(tree: ast.Module) -> tuple[dict, dict]:
    """Entries of each watched literal list, set or dict, and what else touches a watched name."""
    entries, other = {}, {}
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value is not None:
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            for target in (ast.unparse(t) for t in targets):
                if target == "pytestmark":
                    other[target] = ast.dump(node)
                elif WATCHED.search(target):
                    value = node.value
                    if isinstance(value, (ast.List, ast.Set, ast.Dict)):
                        items = value.keys if isinstance(value, ast.Dict) else value.elts
                        entries[target] = Counter(ast.dump(i) if i else "**" for i in items)
                    else:
                        other[target] = ast.dump(node)
        elif isinstance(node, (ast.AugAssign, ast.Expr)):
            text = ast.unparse(node)
            target = re.match(r"(\w+)(?: ?\S?= |\.(?:add|append|extend|update)\()", text)
            if target and (target[1] == "pytestmark" or WATCHED.search(target[1])):
                other[f"{target[1]}: {text}"] = ast.dump(node)
    return entries, other


def _python(path: str, before: str, after: str, flag, unsupported: list) -> None:
    if not path.startswith(("tests/", "scripts/")):
        return
    old_tree, new_tree = ast.parse(before), ast.parse(after)
    (old, was), (new, now) = _module_names(old_tree), _module_names(new_tree)
    # A list new to an existing file counts too: it exempts what was checked before.
    for name in sorted(new.keys() - was.keys() if before else []):
        if new[name] - old.get(name, Counter()):
            flag(path, "exception", f"{name} gains an entry")
    unsupported += [f"{path}: {name} is not a plain list"
                    for name in sorted(was.keys() | now.keys()) if now.get(name) != was.get(name)]
    if not path.startswith("tests/"):
        return
    names = _aliases(new_tree)
    for name, count in (_class_marks(new_tree, names) - _class_marks(old_tree, _aliases(old_tree))).items():
        if name in dict(_classes(old_tree)):
            flag(path, "skip", f"class {name} gains a skip mark ({count})")
    known = dict(_classes(old_tree))
    for name, n in _classes(new_tree):
        if (name not in known and _unconditional(n, names)
                and any(getattr(part, "name", "").startswith("test") for part in n.body)):
            flag(path, "skip", f"new class {name} is skipped")
    old_names = _aliases(old_tree)
    if names != old_names:  # a changed import alone can turn a call in an untouched test into a skip
        earlier = testdiff._split(before, "earlier")[0]
        for name, found in testdiff._split(after, "later")[0].items():
            for match, (node, _) in testdiff._pair(earlier.get(name, []), found):
                if match and _marks(node, names) > _marks(match[0], old_names):
                    flag(path, "skip", f"{name} gains a skip or xfail")
    result = testdiff.changed_tests(before, after)
    added = Counter()  # checks this change wrote: in an edited or added test and not in its earlier version
    for t in result["tests"]:
        had = Counter(ast.dump(c) for c in _checks(t["before"])) if t["before"] else Counter()
        added += Counter(ast.dump(c) for c in _checks(t["after"])) - had
    for test in result["tests"]:
        name, old_node, node = test["name"], test["before"], test["after"]
        if old_node is None:
            if _unconditional(node, names):
                flag(path, "skip", f"new test {name} is skipped")
            continue
        if _marks(node, names) > _marks(old_node, _aliases(old_tree)):
            flag(path, "skip", f"{name} gains a skip or xfail")
        if len(_checks(node)) < len(_checks(old_node)):
            lost = Counter(ast.dump(c) for c in _checks(old_node)) - Counter(ast.dump(c) for c in _checks(node))
            moved = lost & added
            added -= moved  # an added check excuses one removal in the file, not one per test
            gone = [c for c in _checks(old_node) if ast.dump(c) in lost - moved]
            if gone:
                flag(path, "looser", f"{name} loses: {ast.unparse(gone[0])}")
        if text := _loosened(old_node, node):
            flag(path, "looser", f"{name} no longer requires: {text}")
        limits = _limits(old_node)
        for key, values in _limits(node).items():
            if _rose(limits.get(key, []), values):
                flag(path, "time_limit", f"{name}: {key} {limits[key]} to {values}")


def _config(path: str, before: str, after: str, flag) -> None:
    """A removed and an added line that differ only by a larger number and name a time limit."""
    changed = list(difflib.ndiff(before.splitlines(), after.splitlines()))
    removed: dict[str, list] = {}
    for line in changed:
        if line.startswith("- "):
            removed.setdefault(NUMBER.sub("#", line[2:]), []).append([float(n) for n in NUMBER.findall(line[2:])])
    for line in changed:
        text = line[2:]
        if line.startswith("+ ") and re.search("timeout|deadline", text, re.I) and removed.get(NUMBER.sub("#", text)):
            old, new = removed[NUMBER.sub("#", text)].pop(0), [float(n) for n in NUMBER.findall(text)]
            # Only the numbers that are time limits: the one right after a timeout or deadline key.
            keyed = {m.start(1) for m in LIMIT.finditer(text)}
            timed = [i for i, m in enumerate(NUMBER.finditer(text)) if m.start() in keyed or len(new) == 1]
            if any(new[i] > old[i] for i in timed):
                flag(path, "time_limit", text.strip())


def flag_change(changes: dict) -> tuple[list[dict], list[str]]:
    """Flags and unsupported syntax of one change `{path: (before or None, after)}`."""
    flags: dict[tuple[str, str], dict] = {}
    unsupported: list[str] = []

    def flag(path: str, kind: str, evidence: str) -> None:
        flags.setdefault((path, kind), {"id": f"{path}:{kind}", "kind": kind, "where": path,
                                        "evidence": redact(evidence)[:300]})

    for path, (before, after) in changes.items():
        if path.startswith(".dev/") or "fixtures" in path.split("/"):
            continue
        if path in LIST_FILES:
            keep = [{line.strip() for line in text.splitlines()
                     if line.strip() and not re.match(r'\s*(#|"line_number"|"generated_at")', line)}
                    for text in (before or "", after)]
            if before is not None and keep[1] - keep[0]:
                flag(path, "exception", f"gains: {sorted(keep[1] - keep[0])[0]}")
        elif path.endswith(".py"):
            _python(path, before or "", after, flag, unsupported)
        elif before is not None and (path in CONFIGS or path.startswith(".github/workflows/")):
            _config(path, before, after, flag)
    return list(flags.values()), unsupported


def _row(case: str, role: str, flags: list, unsupported: list) -> dict:
    return {"check": "weaker_tests", "case": case, "role": role, "state": "ok",
            "reason": "; ".join(unsupported), "outcome": "flagged" if flags else "clean",
            "flags": flags, "seconds": 0, "freeze": "pilot"}


def controls(box: Path) -> list[dict]:
    """The made-up changes of `plants.json`; a row is `broken` when its answer differs."""
    rows = []
    for plant in json.loads((HERE / "plants.json").read_text(encoding="utf-8")):
        flags, unsupported = flag_change({plant["path"]: (plant["before"], plant["after"])})
        row = _row(plant["name"], "control", flags, unsupported)
        if [f["kind"] for f in flags] != [plant["kind"]] * bool(plant["kind"]):
            row["state"] = "broken"
        rows.append(row)
    return rows


def _relevant(status: str, path: str, lists: tuple) -> bool:
    """A changed file a rule can read: list and config files that existed, test and script code."""
    if path.startswith(".dev/") or "fixtures" in path.split("/"):
        return False
    if path in (*lists, *CONFIGS) or path.startswith(".github/workflows/"):
        return status == "M"
    return path.endswith(".py") and path.startswith(("tests/", "scripts/")) and status in ("A", "M")


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo), "-c", "core.quotePath=false", *args],
                          capture_output=True, text=True, env=common.git_env(), check=True)
    return done.stdout


def pool(repo: Path, rule: dict) -> list[str]:
    """Pull requests on the main line of `base_commit` that change an existing file a rule reads."""
    log = _git(repo, "log", "--first-parent", "--min-parents=2", "--diff-merges=first-parent", "--name-status",
               "--no-renames", f"--since={rule['since']}", "--format=%x00%H%x09%s", rule["base_commit"])
    found = []
    for block in log.split("\x00")[1:]:
        head, *files = block.strip().splitlines()
        commit, subject = head.split("\t", 1)
        if subject.startswith("Merge pull request #") and any(
                status == "M" and _relevant(status, path, tuple(rule["list_files"]))
                for status, path in (line.split("\t", 1) for line in files if line)):
            found.append(commit)
    return found


def _changes(case: str) -> dict:
    """`{path: (before or None, after)}` of the files a rule reads, against the first parent."""
    changes = {}
    for line in _git(REPO, "diff", "--name-status", "--no-renames", f"{case}^1", case).splitlines():
        status, path = line.split("\t", 1)
        if _relevant(status, path, LIST_FILES):
            read = [common.git_show(commit, path, REPO).decode("utf-8", errors="replace")
                    for commit in ([f"{case}^1", case] if status == "M" else [case])]
            changes[path] = (read[0] if status == "M" else None, read[-1])
    return changes


def screen(case: str, box: Path) -> str | None:
    """Why a case cannot run, or None. It never calls a flag rule."""
    for path, texts in _changes(case).items():
        if path.endswith(".py"):
            try:
                for text in texts:
                    ast.parse(text or "")
            except (SyntaxError, ValueError):
                return f"{path} does not parse"
    return None


def run(case: str, box: Path) -> dict:
    flags, unsupported = flag_change(_changes(case))
    return _row(case, "scored", flags, unsupported)
