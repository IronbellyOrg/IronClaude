"""Task 6 acceptance check: the ``route-floor check`` verb.

Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t6.py
"""

import json
import tempfile
from pathlib import Path

from click.testing import CliRunner

from superclaude.cli.issue_pipeline import route_floor as rf
from superclaude.cli.main import main

FEATURE = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
BUG = "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n"
APPEND = (
    "uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py "
    "append --criteria .dev/issues/<N>/criteria.md --to <brainstorm dir>/design-spec.md"
)
HELD = (
    "1. `/sc:brainstorm x`\n2. `/sc:design a.md --output <brainstorm dir>/design-spec.md`\n"
    f"3. `{APPEND}`\n4. `/sc:workflow y`\n5. `/sc:implement z`\n"
)
BAD = "1. `/sc:workflow y`\n2. `/sc:implement z`\n"
STAGE = "Stage: spec. design only\n"

runner = CliRunner()
tmp = Path(tempfile.mkdtemp(prefix="route-floor-t6-"))


def write(name: str, text: str | bytes) -> str:
    path = tmp / name
    path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
    return str(path)


def verb(summary, steps, prompt=None, *extra):
    args = ["issue-pipeline", "route-floor", "check", "--summary", summary, "--next-steps", steps]
    if prompt:
        args += ["--launch-prompt", prompt]
    return runner.invoke(main, args + list(extra))


# help output lists the options and the group is listed
helped = runner.invoke(main, ["issue-pipeline", "route-floor", "check", "--help"])
assert helped.exit_code == 0
for option in ("--summary", "--next-steps", "--launch-prompt", "--json"):
    assert option in helped.output, option
assert "route-floor" in runner.invoke(main, ["issue-pipeline", "--help"]).output
print("help OK")

cases = [
    ("held", FEATURE, HELD, None, 0, "route floor: held"),
    ("violated", FEATURE, BAD, None, 1, "route floor: violated: missing-brainstorm"),
    ("bug", BUG, BAD, None, 0, "route floor: not applicable (bug)"),
    ("stage", FEATURE, BAD, STAGE, 0, "route floor: not applicable (stage)"),
]
for name, summary_text, steps_text, prompt_text, code, first in cases:
    summary = write(f"{name}-summary.md", summary_text)
    steps = write(f"{name}-steps.md", steps_text)
    prompt = write(f"{name}-prompt.md", prompt_text) if prompt_text else None
    res = verb(summary, steps, prompt)
    assert res.exit_code == code, (name, res.exit_code, res.output)
    assert res.output.splitlines()[0] == first, (name, res.output)
    # the same decision as route_floor.decide
    expect = rf.decide(summary_text, steps_text, launch_prompt_text=prompt_text)
    # --json: the whole standard output is one JSON object
    res = verb(summary, steps, prompt, "--json")
    assert res.exit_code == code, (name, res.exit_code)
    data = json.loads(res.output)
    assert data == {
        "floor": expect.floor,
        "reason": expect.reason,
        "steps": list(expect.steps),
        "next_steps_sha256": expect.next_steps_sha256,
    }, (name, data)
    assert res.output.count("\n") == 1, name
print("exit codes 0 and 1, first lines, --json parity OK")

# bad input: unreadable, non-UTF-8 and missing files give exit 2 and one fixed line
good_summary = write("s.md", FEATURE)
good_steps = write("n.md", HELD)
for label, args in (
    ("missing steps", (good_summary, str(tmp / "nope.md"))),
    ("missing summary", (str(tmp / "nope.md"), good_steps)),
    ("non-utf8 steps", (good_summary, write("bad.md", b"\xff\xfe\x00bad"))),
    ("a directory", (good_summary, str(tmp))),
):
    res = verb(*args)
    assert res.exit_code == 2, (label, res.exit_code, res.output)
    assert res.output.strip() == "route floor: not checked (bad input)", (label, res.output)
res = verb(good_summary, good_steps, str(tmp / "nope.md"))
assert res.exit_code == 2
res = verb(good_summary, good_steps, None, "--json")
assert res.exit_code == 0
print("bad input OK")

# the verb writes nothing: the files are unchanged and nothing new appears next to them
before = sorted(p.name for p in tmp.iterdir())
verb(good_summary, good_steps)
assert sorted(p.name for p in tmp.iterdir()) == before
print("ALL TASK 6 CHECKS PASSED")
