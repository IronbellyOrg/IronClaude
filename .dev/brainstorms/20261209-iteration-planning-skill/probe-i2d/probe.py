"""Mutation probe of the I-2d run (Task 16).

For every key phrase that this run added to a phrase list of tests/skills/test_iteration_plan_protocol.py (compared with the
file at HEAD), and for the two sentences the verifier found unpinned (M10: the default run root sentence of refs/intake.md;
M15: the "wait codes print no block" sentence of refs/return-contract.md), take the phrase out of a SCRATCH COPY of its file
(every occurrence), run the protocol test file against the scratch copy and record the first failing test, or "not caught".
Nothing in the working tree is touched: the scratch copy lives in a private temporary folder outside the repository, and
the last lines compare every file the probe changed in the scratch copy with the working tree, byte for byte.

usage: uv run python probe.py <log file>
"""

from __future__ import annotations

import ast
import filecmp
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SK_REL = "src/superclaude/skills/sc-iteration-plan-protocol"
TEST_REL = "tests/skills/test_iteration_plan_protocol.py"
# phrase list name -> the file (relative to the skill) its phrases are taken out of; REF_PHRASES is keyed by ref name
LISTS = {
    "MAP_CONDITIONS": "refs/map.md",
    "SELECT_CONDITIONS": "refs/select.md",
    "SELECT_RULING_PHRASES": "refs/select.md",
    "SELECT_TEXT_PHRASES": "refs/select.md",
    "ASSIGN_PHRASES": "refs/assign.md",
    "SKILL_PHRASES": "SKILL.md",
}
NAMED = [
    (
        "M10 default run root sentence",
        "refs/intake.md",
        "`~/.local/state/superclaude/iteration-plan/runs` when the file names none",
    ),
    (
        "M15 wait codes print no block",
        "refs/return-contract.md",
        "prints one `DECISION NEEDED:` line and no block",
    ),
]


def phrases(source: str) -> list[tuple[str, str]]:
    """(file relative to the skill, phrase) for every phrase of every list in the test file."""
    out: list[tuple[str, str]] = []
    for node in ast.parse(source).body:
        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
            continue
        target = node.targets[0] if isinstance(node, ast.Assign) else node.target
        name = getattr(target, "id", "")
        value = node.value
        if name == "REF_PHRASES":
            for key, items in zip(value.keys, value.values):
                out += [(f"refs/{key.value}", e.value) for e in items.elts]
        elif name in LISTS:
            if isinstance(value, ast.Dict):
                for items in value.values:
                    out += [(LISTS[name], e.value) for e in items.elts]
            else:
                out += [(LISTS[name], e.value) for e in value.elts]
    return out


def main(log: Path) -> int:
    head = subprocess.run(
        ["git", "show", f"HEAD:{TEST_REL}"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout
    old = set(phrases(head))
    now = phrases((ROOT / TEST_REL).read_text(encoding="utf-8"))
    added = [p for p in dict.fromkeys(now) if p not in old]
    bk = Path(tempfile.mkdtemp(prefix="ironclaude-probe."))
    try:
        scr = bk / "tree"
        for rel in (SK_REL, "src/superclaude/agents/iterplan-worker.md", "src/superclaude/hooks/scripts/iterplan-worker-guard.sh"):
            src = ROOT / rel
            dst = scr / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__")) if src.is_dir() else shutil.copy2(src, dst)
        for rel in ("tests/__init__.py", "tests/skills/__init__.py", TEST_REL, "tests/skills/test_coordinator_protocol.py"):
            dst = scr / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / rel, dst)
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}

        def run() -> str | None:
            r = subprocess.run(
                ["uv", "run", "--project", str(ROOT), "pytest", TEST_REL, "-q", "-x", "--tb=no", "-p", "no:cacheprovider"],
                cwd=scr, env=env, capture_output=True, text=True,
            )
            m = re.search(r"^FAILED (\S+)", r.stdout, re.M)
            if m:
                return m.group(1).split("::", 1)[1]
            return None if r.returncode == 0 else f"(run error, rc={r.returncode}) {r.stdout[-200:]!r}"

        lines = []
        base = run()
        lines.append(f"baseline on the scratch copy: {'passes' if base is None else 'FAILS: ' + base}")
        if base is not None:
            log.write_text("\n".join(lines) + "\n", encoding="utf-8")
            return 2
        touched: set[str] = set()
        caught = missed = 0
        rows = [(f"added phrase", rel, ph) for rel, ph in added] + NAMED
        for label, rel, ph in rows:
            target = scr / SK_REL / rel
            original = target.read_text(encoding="utf-8")
            if ph not in original:
                lines.append(f"PHRASE NOT IN THE FILE  {rel} :: {ph[:100]}")
                missed += 1
                continue
            touched.add(rel)
            target.write_text(original.replace(ph, ""), encoding="utf-8")
            try:
                failed = run()
            finally:
                target.write_text(original, encoding="utf-8")
            if failed is None:
                missed += 1
                lines.append(f"NOT CAUGHT  [{label}] {rel} :: {ph[:100]}")
            else:
                caught += 1
                lines.append(f"caught by {failed}  [{label}] {rel} :: {ph[:60]}")
        lines.append(f"total={len(rows)} caught={caught} not_caught={missed}")
        same = all(filecmp.cmp(scr / SK_REL / rel, ROOT / SK_REL / rel, shallow=False) for rel in touched)
        lines.append(
            f"the {len(touched)} files the probe changed in the scratch copy equal the working tree byte for byte"
            if same
            else "SCRATCH FILES DIFFER FROM THE WORKING TREE"
        )
        log.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return 0 if missed == 0 and same else 1
    finally:
        shutil.rmtree(bk, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
