"""Task 4 acceptance check: ``design_carry`` and its wiring into ``decide``.

Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t4.py
"""

import re
from pathlib import Path

from superclaude.cli.issue_pipeline import route_floor as rf

ROOT = Path(__file__).resolve().parents[6]
CHAINS = ROOT / "src/superclaude/skills/sc-issue-protocol/refs/chains.md"
FEATURE_COMPLEX = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
FEATURE_MEDIUM = "- Type: feature\n- Complexity: medium (rubric: `refs/claim.md`)\n"
BUG = "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n"
PLACEHOLDER = "<brainstorm dir>/design-spec.md"


def cells(row):
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


rows = {}
for line in CHAINS.read_text(encoding="utf-8").split("\n"):
    m = re.match(r"^\| (Feature, (?:medium|complex)) \|", line)
    if m:
        rows[m.group(1)] = cells(line)[2].replace("\\|", "|").replace("<br>", "\n")
assert set(rows) == {"Feature, medium", "Feature, complex"}


def carry(text):
    return rf.design_carry(rf.parse_steps(text))


def lines(text):
    return text.split("\n")


# the default rows carry no problem and are held
for name, summary in (("Feature, medium", FEATURE_MEDIUM), ("Feature, complex", FEATURE_COMPLEX)):
    text = rows[name]
    assert carry(text) == (), (name, carry(text))
    res = rf.decide(summary, text)
    assert (res.floor, res.reason) == ("held", None), (name, res)

for name, summary in (("Feature, medium", FEATURE_MEDIUM), ("Feature, complex", FEATURE_COMPLEX)):
    text = rows[name]
    # --output removed
    no_output = text.replace(f" --output {PLACEHOLDER}", "")
    assert no_output != text and carry(no_output) == ("design-output-missing",), carry(no_output)
    res = rf.decide(summary, no_output)
    assert (res.floor, res.reason) == ("violated", "design-output-missing"), res
    # the append step removed (step 3)
    no_append = "\n".join(ln for ln in lines(text) if not ln.startswith("3. "))
    assert no_append != text and carry(no_append) == ("design-append-missing",), carry(no_append)
    res = rf.decide(summary, no_append)
    assert (res.floor, res.reason) == ("violated", "design-append-missing"), res
    # a different file in --to
    other = text.replace(f"--to {PLACEHOLDER}", "--to .dev/issues/12/design-spec.md")
    assert other != text and carry(other) == ("design-file-mismatch",), carry(other)
    res = rf.decide(summary, other)
    assert (res.floor, res.reason) == ("violated", "design-file-mismatch"), res
    # both the output and the append missing: the first word is the reason, both are listed
    both = "\n".join(ln for ln in lines(no_output) if not ln.startswith("3. "))
    res = rf.decide(summary, both)
    assert res.reason == "design-output-missing", res
    assert res.problems == ("design-output-missing", "design-append-missing"), res.problems
print("default rows and the three carry words OK")

# the ninth row of the table of source.md section 4.1: the append left out
ninth = "\n".join(
    [
        '1. `/sc:brainstorm "x" --blind`',
        f"2. `/sc:design merged-requirements.md --format spec --output {PLACEHOLDER}`",
        f"3. `/sc:workflow {PLACEHOLDER}`",
        "4. `/sc:implement <plan path>`",
    ]
)
res = rf.decide(FEATURE_COMPLEX, ninth)
assert (res.floor, res.reason) == ("violated", "design-append-missing"), res

# every allowed --output shape, quoted or not; a wrong shape is output-missing
for out in (
    ".dev/issues/12/design-spec.md",
    ".dev/issues/<N>/design-spec.md",
    ".dev/brainstorms/20261202-x.y_z/design-spec.md",
    PLACEHOLDER,
    "'.dev/brainstorms/q/design-spec.md'",
):
    plain = out.strip("'")
    text = "\n".join(
        [
            f"1. `/sc:design a.md --output {out}`",
            "2. `uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/"
            f"issue_criteria.py append --criteria .dev/issues/<N>/criteria.md --to {out}`",
        ]
    )
    assert carry(text) == (), (out, carry(text))
    mismatch = text.replace("--to " + out, "--to " + PLACEHOLDER if plain != PLACEHOLDER else "--to .dev/issues/1/design-spec.md")
    assert carry(mismatch) == ("design-file-mismatch",), (out, carry(mismatch))
for bad in ("../design-spec.md", ".dev/brainstorms/../design-spec.md", "design-spec.md", "<other>/design-spec.md"):
    assert carry(f"1. `/sc:design a.md --output {bad}`\n") == ("design-output-missing", "design-append-missing"), bad
print("--output shapes OK")

# a chain with no /sc:design step has no carry problem; a stage claim is never judged
assert carry("1. `/sc:workflow x`\n2. `/sc:implement y`\n") == ()
bad_design = "1. `/sc:brainstorm x`\n2. `/sc:design a.md`\n3. `/sc:workflow x`\n"
res = rf.decide(FEATURE_COMPLEX, bad_design)
assert res.reason == "design-output-missing", res
stage_prompt = "Stage: spec. design only\n"
res = rf.decide(FEATURE_COMPLEX, bad_design, launch_prompt_text=stage_prompt)
assert (res.floor, res.reason) == ("not-applicable", "stage"), res
res = rf.decide(FEATURE_COMPLEX, "1. `/sc:design a.md`\n", launch_prompt_text=stage_prompt)
assert (res.floor, res.reason) == ("not-applicable", "stage"), res
# the carry applies to any claim type, a bug included
res = rf.decide(BUG, "1. `/sc:design a.md`\n2. `/sc:workflow a`\n")
assert (res.floor, res.reason) == ("violated", "design-output-missing"), res
res = rf.decide(BUG, "1. `/sc:troubleshoot x`\n2. `/sc:implement y`\n")
assert (res.floor, res.reason) == ("not-applicable", "bug"), res
# the floor reason comes first, the carry words follow in problems
res = rf.decide(FEATURE_COMPLEX, "1. `/sc:design a.md`\n2. `/sc:workflow a`\n")
assert res.reason == "missing-brainstorm" and res.problems[0] == "missing-brainstorm", res
assert "design-output-missing" in res.problems
print("no design step, stage claim, any claim type OK")
print("ALL TASK 4 CHECKS PASSED")
