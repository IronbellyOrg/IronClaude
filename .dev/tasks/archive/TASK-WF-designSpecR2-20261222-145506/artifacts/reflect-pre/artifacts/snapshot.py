"""Step 0.4: input tree snapshot (UC-1: tasklist, spec, every file the tasklist names, depth 1).

Usage: uv run python -I snapshot.py <package-dir> <output-root> [--recheck]
Writes <output-root>/artifacts/input-snapshot.yaml and linked-files.txt (first run), or recomputes
the tree hash and compares it with the snapshot (--recheck). The output root and
VERIFICATION_ARTIFACT_EXCLUDES are excluded.
"""
import hashlib
import json
import pathlib
import re
import sys

EXCLUDE_PARTS = {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", ".hypothesis"}


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def excluded(p, out_root):
    p = pathlib.Path(p).resolve()
    try:
        p.relative_to(out_root)
        return True
    except ValueError:
        pass
    return bool(EXCLUDE_PARTS & set(p.parts)) or p.suffix in {".pyc", ".pyo", ".pyd"}


def main():
    pkg = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[2]).resolve()
    recheck = "--recheck" in sys.argv
    plan = pkg / (pkg.name + ".md")
    spec = pkg / "source.md"
    snap_path = out / "artifacts" / "input-snapshot.yaml"
    linked_path = out / "artifacts" / "linked-files.txt"
    if recheck:
        linked = [l for l in linked_path.read_text().splitlines() if l]
    else:
        text = plan.read_text(encoding="utf-8")
        cands = re.findall(r"[A-Za-z0-9_./~-]+\.(?:md|py|sh|yaml|json)\b", text)
        linked = []
        for c in cands:
            c = c.strip("`.,;:()")
            if c.startswith("~") or c.startswith("./") or c.startswith("/"):
                continue
            pth = pathlib.Path(c)
            if pth.is_file() and not excluded(pth, out) and str(pth) not in linked:
                if pth.resolve() in {plan.resolve(), spec.resolve()}:
                    continue
                linked.append(str(pth))
        linked = sorted(set(linked))
        linked_path.parent.mkdir(parents=True, exist_ok=True)
        linked_path.write_text("\n".join(linked) + "\n", encoding="utf-8")
    files = [str(plan), str(spec)] + linked
    entries = sorted((f, sha(f)) for f in files if not excluded(f, out))
    tree = hashlib.sha256(json.dumps(entries).encode()).hexdigest()
    if recheck:
        old = [l for l in snap_path.read_text().splitlines() if l.startswith("input_tree_sha256:")][0].split(": ")[1]
        print(json.dumps({"recomputed": tree, "snapshot": old, "equal": tree == old}))
        return
    lines = [f"input_tree_sha256: {tree}", "file_list:"]
    for f, h in entries:
        lines += [f"  - path: {f}", f"    sha256: {h}"]
    lines.append(f"file_count: {len(entries)}")
    snap_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"input_tree_sha256": tree, "file_count": len(entries),
                      "tasklist": sha(plan), "spec": sha(spec)}))


main()
