"""Input tree snapshot and drift check for the issue 753 plan review (sc-reflect step 0.4).

Usage: uv run python -I pre-approverRoles-snapshot.py write|check OUT_DIR PACKAGE_DIR PLAN
The tree is: every file under the package directory, the owner decisions file, and every
repo path the plan names in backticks that exists (link depth 1). OUT_DIR is excluded.
"""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
EXTRA = [".dev/issues/753/owner-decisions.md"]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def tree(out: Path, pkg: Path, plan: Path) -> list[tuple[str, str]]:
    files: set[Path] = {p for p in pkg.rglob("*") if p.is_file()}
    files |= {ROOT / e for e in EXTRA if (ROOT / e).is_file()}
    for m in re.finditer(r"`((?:src|tests|docs)/[A-Za-z0-9_./-]+)`", plan.read_text("utf-8")):
        p = ROOT / m.group(1).rstrip(".")
        if p.is_file():
            files.add(p)
    out_r = out.resolve()
    keep = []
    for p in files:
        r = p.resolve()
        if out_r in r.parents or "__pycache__" in r.parts or r.suffix == ".pyc":
            continue
        keep.append((str(p.relative_to(ROOT)), sha(p)))
    return sorted(keep)


def main() -> None:
    mode, out, pkg, plan = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    cur = tree(out, pkg, plan)
    digest = hashlib.sha256(json.dumps(cur).encode()).hexdigest()
    snap = out / "artifacts" / "input-snapshot.yaml"
    if mode == "write":
        lines = [f"input_tree_sha256: {digest}", "file_list:"]
        for rel, h in cur:
            lines += [f"  - path: {rel}", f"    sha256: {h}"]
        lines.append(f"file_count: {len(cur)}")
        snap.write_text("\n".join(lines) + "\n", "utf-8")
        print(digest, len(cur))
        return
    old: dict[str, str] = {}
    path = None
    for line in snap.read_text("utf-8").splitlines():
        if line.startswith("  - path: "):
            path = line[len("  - path: "):]
        elif line.startswith("    sha256: ") and path:
            old[path] = line[len("    sha256: "):]
    now = dict(cur)
    diff = [(p, "removed") for p in old if p not in now]
    diff += [(p, "added") for p in now if p not in old]
    diff += [(p, "modified") for p in now if p in old and now[p] != old[p]]
    print("DRIFT" if diff else "NO_DRIFT", digest, len(cur), diff)


main()
