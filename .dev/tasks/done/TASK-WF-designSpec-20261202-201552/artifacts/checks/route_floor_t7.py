"""Task 7 acceptance check: the route floor check inside ``handoff-create``.

Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t7.py
"""

import hashlib
import json
import tempfile
from pathlib import Path

from click.testing import CliRunner

from superclaude.cli.main import main

FEATURE = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
SIMPLE_FEATURE = "- Type: feature\n- Complexity: simple (rubric: `refs/claim.md`)\n"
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
PLAIN_PROMPT = "plain launch prompt\n"
STAGE_PROMPT = "Stage: spec. design only\n"

runner = CliRunner()
root = Path(tempfile.mkdtemp(prefix="route-floor-t7-"))
counter = [100]


def make(summary: str, steps: str, prompt: str):
    counter[0] += 1
    issue = counter[0]
    folder = root / str(issue)
    folder.mkdir()
    files = {}
    for name, text in (
        ("launch-prompt.md", prompt),
        ("next-steps.md", steps),
        ("issue-summary.md", summary),
    ):
        path = root / f"{issue}-{name}"
        path.write_text(text)
        files[name] = path
    return issue, folder, files


def create(issue, folder, files, **over):
    opts = {
        "--repo": "IronbellyOrg/IronClaude",
        "--stage": "implement",
        "--level": "worktree",
        "--outcome": "ready",
        "--path": f"/wt/issue-{issue}",
        "--branch": f"me/issue-{issue}",
        "--match-key": f"path:/wt/issue-{issue}",
        "--claim-started-at": "2026-12-01T00:00:00Z",
        "--launch-prompt": files["launch-prompt.md"],
        "--next-steps": files["next-steps.md"],
        "--issue-summary": files["issue-summary.md"],
    }
    opts.update(over)
    args = ["issue-pipeline", "handoff-create", str(folder), "--issue", str(issue)]
    for key, value in opts.items():
        if value is not None:
            args += [key, str(value)]
    return runner.invoke(main, args)


def records(issue, folder):
    res = runner.invoke(main, ["issue-pipeline", "handoff-show", str(folder), "--issue", str(issue)])
    assert res.exit_code == 0, res.output
    return json.loads(res.output)["handoffs"]


# the issue 963 shape for a feature complex summary is refused and writes nothing
issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
res = create(issue, folder, files)
assert res.exit_code == 1 and res.output.strip() == "refused:route-floor", (res.exit_code, res.output)
assert records(issue, folder) == []
print("violating chain refused, no record OK")

# an unknown level with a violating chain is bad-level, not route-floor
issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
res = create(issue, folder, files, **{"--level": "everything"})
assert res.exit_code == 1 and res.output.strip() == "refused:bad-level", res.output
assert records(issue, folder) == []
print("unknown level is bad-level OK")

# a held chain, a bug and a simple feature are written, with the sha256 of the checked files
for label, summary, steps in (
    ("held", FEATURE, HELD),
    ("bug", BUG, BAD),
    ("simple feature", SIMPLE_FEATURE, BAD),
):
    issue, folder, files = make(summary, steps, PLAIN_PROMPT)
    res = create(issue, folder, files)
    assert res.exit_code == 0, (label, res.output)
    assert json.loads(res.output)["status"] == "written", (label, res.output)
    (rec,) = records(issue, folder)
    for name, path in files.items():
        assert rec["inputs"][name]["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest(), (label, name)
print("held, bug and simple feature written with the checked sha256 OK")

# a --stage option never exempts; a rendered Stage block in the launch prompt does
issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
res = create(issue, folder, files, **{"--stage": "plan"})
assert res.exit_code == 1 and res.output.strip() == "refused:route-floor", res.output
issue, folder, files = make(FEATURE, BAD, STAGE_PROMPT)
res = create(issue, folder, files, **{"--stage": "spec"})
assert res.exit_code == 0, res.output
assert len(records(issue, folder)) == 1
print("stage exemption comes from the rendered prompt only OK")

# failed and blocked outcomes are not checked
issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
res = create(
    issue, folder, files,
    **{"--outcome": "failed", "--reason": "worktree-failed", "--path": None, "--branch": None},
)
assert res.exit_code == 0, res.output
print("failed outcome not checked OK")

# a non-UTF-8 input is route-floor-unchecked and writes nothing
issue, folder, files = make(FEATURE, HELD, PLAIN_PROMPT)
files["next-steps.md"].write_bytes(b"\xff\xfe\x00bad")
res = create(issue, folder, files)
assert res.exit_code == 1 and res.output.strip() == "refused:route-floor-unchecked", res.output
assert records(issue, folder) == []
print("non-UTF-8 input refused OK")
print("ALL TASK 7 CHECKS PASSED")
