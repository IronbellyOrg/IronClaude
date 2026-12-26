"""Step 0.4 input tree snapshot: the plan, its source, and every existing file the plan names (depth 1).

Run from the checkout root: uv run python snapshot.py <package dir> [--check <snapshot.yaml>]
Prints the snapshot as YAML; with --check compares the tree hash with the saved one.
The review's own output folder (artifacts/reflect-N) is left out.
"""
import hashlib
import json
import os
import re
import sys

P = sys.argv[1].rstrip("/")
PLAN = f"{P}/{os.path.basename(P)}.md"
SPEC = f"{P}/source.md"
PREFIXES = ["", P + "/"]


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


found = {PLAN, SPEC}
for token in re.findall(r"`([\w./-]+\.(?:py|md|json|sh|toml))(?::[\d,:-]+)?`", open(PLAN, encoding="utf-8").read()):
    for prefix in PREFIXES:
        cand = os.path.normpath(prefix + token)
        if os.path.isfile(cand) and "/reflect-" not in cand:
            found.add(cand)
            break
file_list = sorted((p, sha(p)) for p in found)
tree = hashlib.sha256(json.dumps(file_list).encode()).hexdigest()
if len(sys.argv) > 3 and sys.argv[2] == "--check":
    saved = re.search(r"input_tree_sha256: (\w+)", open(sys.argv[3]).read()).group(1)
    print("no drift" if saved == tree else f"DRIFT saved={saved} now={tree}")
    sys.exit(0 if saved == tree else 1)
print(f"input_tree_sha256: {tree}\nfile_list:")
for p, h in file_list:
    print(f"  - path: {p}\n    sha256: {h}")
print(f"file_count: {len(file_list)}")
