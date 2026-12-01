"""Input-tree snapshot and drift check for one reflect run (stdlib only).

snap:  hash the tasklist, the spec and every existing file the tasklist body
       names in backticks (link depth 1), then write input-snapshot.yaml.
check: recompute the same tree and compare it with the stored snapshot.

Run with: uv run python snapshot.py snap|check --tasklist T --spec S --snapshot Y
"""
import argparse
import hashlib
import json
import os
import re
import sys

EXCLUDE_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache",
                "htmlcov", ".hypothesis", "target"}
EXCLUDE_SUFFIX = (".pyc", ".pyo", ".pyd", ".tsbuildinfo")
EXCLUDE_NAMES = {".coverage"}
TOKEN = re.compile(r"`([^`\s]+)`")
PATHLIKE = re.compile(r"^[A-Za-z0-9_./~@+-]+$")


def excluded(path):
    parts = path.replace("\\", "/").split("/")
    name = parts[-1]
    if any(p in EXCLUDE_DIRS or p.endswith(".egg-info") for p in parts[:-1]):
        return True
    return (name in EXCLUDE_NAMES or name.startswith(".coverage.")
            or name.endswith(EXCLUDE_SUFFIX))


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def under(path, root):
    path, root = os.path.realpath(path), os.path.realpath(root)
    return path == root or path.startswith(root + os.sep)


def collect(tasklist, spec, output_root):
    files = {os.path.relpath(os.path.realpath(p)) for p in (tasklist, spec)}
    base = os.path.dirname(os.path.realpath(tasklist))
    with open(tasklist, encoding="utf-8") as fh:
        body = fh.read()
    for tok in TOKEN.findall(body):
        if not PATHLIKE.match(tok) or tok.startswith("~") or "*" in tok:
            continue
        if "/" not in tok:
            continue  # bare names such as README.md are ambiguous: not a path
        cand = os.path.join(base, tok) if tok.startswith("./") else tok
        if os.path.isfile(cand) and not excluded(cand):
            if output_root and under(cand, output_root):
                continue
            files.add(os.path.relpath(os.path.realpath(cand)))
    return sorted(files)


def tree(files):
    pairs = [[f, sha256_file(f)] for f in files]
    digest = hashlib.sha256(
        json.dumps(pairs, separators=(",", ":"), sort_keys=True).encode()).hexdigest()
    return pairs, digest


def write_yaml(path, pairs, digest):
    lines = ["input_tree_sha256: " + digest, "file_list:"]
    for rel, sha in pairs:
        lines += ["  - path: " + rel, "    sha256: " + sha]
    lines.append("file_count: %d" % len(pairs))
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def read_yaml(path):
    pairs, cur = [], None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("  - path: "):
                cur = [line[len("  - path: "):], None]
                pairs.append(cur)
            elif line.startswith("    sha256: ") and cur:
                cur[1] = line[len("    sha256: "):]
    return {p: s for p, s in pairs}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["snap", "check"])
    ap.add_argument("--tasklist", required=True)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--output-root", default=None)
    a = ap.parse_args()
    if a.mode == "snap":
        pairs, digest = tree(collect(a.tasklist, a.spec, a.output_root))
        write_yaml(a.snapshot, pairs, digest)
        print("input_tree_sha256=%s file_count=%d" % (digest, len(pairs)))
        return 0
    old = read_yaml(a.snapshot)
    # recompute over the stored file list plus any newly visible linked file
    now_files = set(collect(a.tasklist, a.spec, a.output_root)) | set(old)
    diffs = []
    for f in sorted(now_files):
        if f in old and not os.path.isfile(f):
            diffs.append({"path": f, "old_sha": old[f], "new_sha": None,
                          "change_kind": "removed"})
        elif f not in old:
            diffs.append({"path": f, "old_sha": None, "new_sha": sha256_file(f),
                          "change_kind": "added"})
        else:
            new = sha256_file(f)
            if new != old[f]:
                diffs.append({"path": f, "old_sha": old[f], "new_sha": new,
                              "change_kind": "modified"})
    if diffs:
        print("DRIFT " + json.dumps(diffs))
        return 3
    print("NO_DRIFT files=%d" % len(old))
    return 0


if __name__ == "__main__":
    sys.exit(main())
