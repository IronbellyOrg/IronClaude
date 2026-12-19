"""List the stretches of changed words that no pin of the doc tests covers (I-2e, Task 10, second fix pass).

For each changed text (SKILL.md, data/error-codes.json, the command, the user guide, every ref) it takes the word-level
difference against the same file at the base commit, marks every character that lies inside a phrase of a pin list of the
three doc test files (a top-level name that holds PHRASES, SENTENCES or CONDITIONS; a phrase under 25 characters does not
count), and prints each added stretch of at least MIN_RUN words that no phrase covers, with its line.

usage: uv run python unpinned-scan.py [MIN_RUN]   (default 3; prints nothing when every added stretch is pinned)
"""

from __future__ import annotations

import ast
import difflib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = "5459518ef"
SK = "src/superclaude/skills/sc-iteration-plan-protocol"
TEXTS = [
    f"{SK}/SKILL.md",
    f"{SK}/data/error-codes.json",
    "src/superclaude/commands/iteration-plan.md",
    "docs/user-guide/commands.md",
    *sorted(str(p.relative_to(ROOT)) for p in (ROOT / SK / "refs").glob("*.md")),
]
TESTS = [
    "tests/skills/test_iteration_plan_protocol.py",
    "tests/commands/test_iteration_plan_command.py",
    "tests/skills/test_iteration_plan_return_contract.py",
]
LISTS = re.compile(r"PHRASES|SENTENCES|CONDITIONS")
WORD = re.compile(r"\S+")


def pinned_phrases() -> set[str]:
    out: set[str] = set()
    for test in TESTS:
        for top in ast.parse((ROOT / test).read_text(encoding="utf-8")).body:
            if not isinstance(top, (ast.Assign, ast.AnnAssign)) or top.value is None:
                continue
            tg = top.targets[0] if isinstance(top, ast.Assign) else top.target
            if not LISTS.search(getattr(tg, "id", "")):
                continue
            out |= {
                n.value
                for n in ast.walk(top.value)
                if isinstance(n, ast.Constant)
                and isinstance(n.value, str)
                and len(n.value) >= 25
            }
    return out


def words(text: str) -> list[tuple[str, int, int]]:
    return [(m.group(), m.start(), m.end()) for m in WORD.finditer(text)]


def main(min_run: int) -> None:
    phrases = pinned_phrases()
    for rel in TEXTS:
        new = (ROOT / rel).read_text(encoding="utf-8")
        old = subprocess.run(
            ["git", "show", f"{BASE}:{rel}"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        if old == new:
            continue
        covered = [False] * (len(new) + 1)
        for ph in phrases:
            i = new.find(ph)
            while i != -1:
                covered[i : i + len(ph)] = [True] * len(ph)
                i = new.find(ph, i + 1)
        ow, nw = words(old), words(new)
        sm = difflib.SequenceMatcher(
            None, [w[0] for w in ow], [w[0] for w in nw], autojunk=False
        )
        for tag, _i1, _i2, j1, j2 in sm.get_opcodes():
            if tag not in ("replace", "insert"):
                continue
            run: list[int] = []
            for j in [*range(j1, j2), -1]:
                if j != -1 and not covered[nw[j][1]]:
                    run.append(j)
                    continue
                if len(run) >= min_run:
                    s, e = nw[run[0]][1], nw[run[-1]][2]
                    line = new.count("\n", 0, s) + 1
                    text = new[s:e].replace("\n", " / ")
                    print(f"{rel} L{line} ({len(run)} words): {text[:200]}")
                run = []


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
