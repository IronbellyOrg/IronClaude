"""Task 2 acceptance check: the step parser reads the real default rows and the closed problems.

Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t2.py
"""

import ast
import re
from pathlib import Path

from superclaude.cli.issue_pipeline import route_floor as rf

ROOT = Path(__file__).resolve().parents[6]
CHAINS = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/chains.md"


def cells(row: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def default_rows() -> dict[str, str]:
    rows = {}
    for line in CHAINS.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^\| ((?:Feature|Bug), (?:simple|medium|complex)) \|", line)
        if m:
            rows[m.group(1)] = cells(line)[2].replace("\\|", "|").replace("<br>", "\n")
    return rows


rows = default_rows()
assert len(rows) == 6, sorted(rows)
for name, text in sorted(rows.items()):
    parsed = rf.parse_steps(text)
    print(f"row {name}: {len(parsed.steps)} steps, problems={parsed.problems}")
    assert parsed.problems == (), (name, parsed.problems)
assert len(rf.parse_steps(rows["Feature, complex"]).steps) == 5
assert len(rf.parse_steps(rows["Feature, medium"]).steps) == 5
print("rows OK: Feature complex and Feature medium give five steps and no problems")

# the append (step 3) is recognised by its full form, with the placeholder matched as a unit
steps = rf.parse_steps(rows["Feature, complex"]).steps
assert [s.command for s in steps] == [
    "/sc:brainstorm",
    "/sc:design",
    "append",
    "/sc:workflow",
    "/sc:implement",
], [s.command for s in steps]

# the closed problem words
assert rf.parse_steps("1. `/sc:research x`\n3a. `/sc:analyze`\n").problems == ("unparsed-step",)
assert rf.parse_steps("2. `/sc:research`\n2. `/sc:analyze`\n").problems == (
    "duplicate-step-number",
)
assert rf.parse_steps("1. `git add . ; rm -rf x`\n").problems == ("shell-step",)
assert rf.parse_steps("1. no code span here\n").problems == ("unparsed-step",)
assert rf.parse_steps("Plan boundary: after step 2\n- Input: x\n").problems == ("no-steps",)
assert rf.parse_steps("").problems == ("no-steps",)
# a slash command is judged by its first token, so quoted arguments may hold any character
ok = rf.parse_steps('1. `/sc:brainstorm "a ; b | c" --blind`\n')
assert ok.problems == () and ok.steps[0].command == "/sc:brainstorm"
assert rf.parse_steps("1. `/task do it`\n").steps[0].command == "/task"
# text after the first span is ignored (a parenthetical with a semicolon in it)
assert rf.parse_steps("1. `/sc:analyze x` (then do y; then z)\n").problems == ()
# the three --to shapes and the two script paths
for to in (
    ".dev/issues/12/design-spec.md",
    ".dev/issues/<N>/design-spec.md",
    ".dev/brainstorms/20261202-a.b_c/design-spec.md",
    "<brainstorm dir>/design-spec.md",
    "'.dev/brainstorms/x/design-spec.md'",
):
    for script in rf._APPEND_SCRIPTS:
        text = (
            f"1. `uv run --no-project python {script} append "
            f"--criteria .dev/issues/<N>/criteria.md --to {to}`\n"
        )
        assert rf.parse_steps(text).problems == (), (to, script)
for bad in (
    ".dev/brainstorms/../design-spec.md",
    ".dev/brainstorms/./design-spec.md",
    ".dev/brainstorms/a/b/design-spec.md",
    "other/design-spec.md",
    ".dev/issues/12/design-spec.md; rm -rf x",
):
    text = (
        "1. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/"
        f"issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to {bad}`\n"
    )
    assert rf.parse_steps(text).problems == ("shell-step",), bad
print("problem words and append shapes OK")

# the module is a pure function of text: no file, network or subprocess call and no issue_watch import
tree = ast.parse(Path(rf.__file__).read_text(encoding="utf-8"))
imports = {
    n.module if isinstance(n, ast.ImportFrom) else a.name
    for n in ast.walk(tree)
    if isinstance(n, (ast.Import, ast.ImportFrom))
    for a in (n.names if isinstance(n, ast.Import) else [None])
}
assert imports <= {"__future__", "re", "dataclasses", "hashlib"}, imports
called = {
    n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
    for n in ast.walk(tree)
    if isinstance(n, ast.Call)
}
assert not called & {"open", "read_text", "read_bytes", "run", "Popen", "urlopen", "system"}, called
print(f"pure-module check OK (imports: {sorted(imports)})")
print("ALL TASK 2 CHECKS PASSED")
