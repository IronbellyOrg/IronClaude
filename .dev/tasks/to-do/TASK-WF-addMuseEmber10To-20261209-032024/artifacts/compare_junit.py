"""Compare two pytest JUnit runs and report regressions.

Usage (run with uv run python):
    compare_junit.py BEFORE.xml AFTER.xml --collect-before FILE --collect-after FILE [--root DIR]

Prints four lists: regressions, allowed renames, new ids (new tests, renamed or
added parametrizations) and ids that failed before and pass now. Exit status is
1 only when the regression list is not empty. No count is hard coded.

JUnit record to collected id: the dotted classname is split into parts. The module
path is the longest leading run of parts that, with dots turned into slashes and
".py" added, is an existing file under --root (default: current directory). The
remaining parts are class names. The id is path::Class::name (path::name when
there is no class). A parametrization suffix stays as written in brackets.
"""
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

RENAME_FILE = "tests/skills/test_model_alias_policy.py"
RENAME_TOKEN = "claude-gw-muse-ember-1.0"


def to_id(classname, name, root, cache):
    if classname not in cache:
        parts = classname.split(".") if classname else []
        module_len = 0
        for i in range(len(parts), 0, -1):
            if (root / ("/".join(parts[:i]) + ".py")).is_file():
                module_len = i
                break
        if module_len:
            cache[classname] = ("/".join(parts[:module_len]) + ".py", parts[module_len:])
        else:
            cache[classname] = ("/".join(parts) + ".py", [])
    path, classes = cache[classname]
    return "::".join([path, *classes, name])


def read_junit(xml_path, root):
    """Return {id: status} with status passed, failed, skipped."""
    cache = {}
    result = {}
    for _event, el in ET.iterparse(xml_path, events=("end",)):
        if el.tag != "testcase":
            continue
        tid = to_id(el.get("classname", ""), el.get("name", ""), root, cache)
        kinds = {c.tag for c in el}
        if kinds & {"failure", "error"}:
            status = "failed"
        elif "skipped" in kinds:
            status = "skipped"
        else:
            status = "passed"
        prev = result.get(tid)
        if prev == "failed" or status == "failed":
            result[tid] = "failed"
        elif prev == "skipped" and status == "skipped":
            result[tid] = "skipped"
        elif prev is None:
            result[tid] = status
        else:
            result[tid] = "passed" if "passed" in (prev, status) else prev
        el.clear()
    return result


def read_collect(path):
    ids = set()
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if "::" in line:
            ids.add(line)
    return ids


def allowed_rename(tid):
    return tid.startswith(RENAME_FILE + "::") and RENAME_TOKEN in tid


def base(tid):
    return tid.split("[", 1)[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--collect-before", required=True)
    ap.add_argument("--collect-after", required=True)
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = Path(args.root)

    before = read_junit(args.before, root)
    after = read_junit(args.after, root)
    cb = read_collect(args.collect_before)
    ca = read_collect(args.collect_after)

    vanished = cb - ca
    renames = sorted(t for t in vanished if allowed_rename(t))
    regressions = set()
    for tid, st in before.items():
        if st == "passed" and after.get(tid) != "passed" and tid not in renames:
            regressions.add(tid)
    for tid in vanished:
        if not allowed_rename(tid):
            regressions.add(tid)
    new_ids = ca - cb
    before_bases = {base(t) for t in cb}
    new_tests = sorted(t for t in new_ids if base(t) not in before_bases)
    new_params = sorted(t for t in new_ids if base(t) in before_bases)
    fixed = sorted(t for t, st in before.items() if st == "failed" and after.get(t) == "passed")

    def show(title, items):
        print(f"== {title} ({len(items)})")
        for t in items:
            print(t)

    show("regressions", sorted(regressions))
    show("allowed renames (vanished from collection)", renames)
    show("new tests", new_tests)
    show("renamed or added parametrizations", new_params)
    show("failed or errored before, passed now (reported only)", fixed)
    sys.exit(1 if regressions else 0)


if __name__ == "__main__":
    main()
