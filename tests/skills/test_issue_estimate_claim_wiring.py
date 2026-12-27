"""Wiring of the estimate job into Wave 4 of the claim and into the summary template.

Enforcement type: TEXT (the step 4b paragraph of ``refs/claim.md``, the claim-mode
list of ``SKILL.md`` and ``templates/issue-summary.md`` name what the design says)
and EXECUTABLE (an end-to-end run of the real scripts on fixtures, no network and
no agent: the test writes the fake ``output.md`` the estimate agent would write).

The end-to-end fixtures live in ``tmp_path``; the table, registry and constants are
the fixtures of ``test_issue_estimate_apply.py`` (correct hashes), so nothing here
depends on the untracked ``.dev/estimation/`` folder.
"""

import difflib
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from tests.skills.test_issue_estimate_apply import (
    _SHIPPED_CONSTANTS,
    _SHIPPED_TABLE,
    BEGIN,
    END,
    OWNERS,
    REPO,
    _edit_table,
    _write_env,
)
from tests.skills.test_issue_estimate_preflight import World

ROOT = Path(__file__).resolve().parents[2]
GUARD = ROOT / "src/superclaude/hooks/scripts/estimate-agent-guard.sh"
SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol"
SCRIPTS = SKILL / "scripts"
CLAIM_MD = SKILL / "refs/claim.md"
SKILL_MD = SKILL / "SKILL.md"
TEMPLATE = SKILL / "templates/issue-summary.md"

RUN = "20261201T043000Z-a1b2c3"
AGENT_ID = "agent-0042"
EFFORT_LINE = re.compile(r"^- Effort estimate: [0-9]+(\.[0-9]+)? hours$")


def _wave(text: str, number: int) -> str:
    match = re.search(rf"^## Wave {number}\b.*?(?=^## |\Z)", text, re.M | re.S)
    assert match, f"refs/claim.md has no Wave {number}"
    return match.group(0)


# --- the text of Wave 4 step 4b ----------------------------------------------------


def test_wave4_names_the_estimate_job_and_what_it_runs():
    wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
    for needle in (
        "Step 4b: estimate job.",
        "gh issue view <N> --repo <R> --json title,body,comments",
        '> "<D>/issue.json"',
        "estimate_filter.py",
        '--issue "<D>/issue.json"',
        '--scout "<D>/scout.md"',
        "--claim-folder",
        "subagent_type: issue-estimator",
        "never pass the `model` parameter",
        "the job `estimate`",
        "`<skill base>/refs/estimate.md`",
        "estimate_lookup.py",
        "validate-breakdown",
        "classify",
        "apply",
        '--table "<skill base>/data/estimate-table.json"',
        "--agent-run-id",
        "--modes",
        "--isolation instruction-only",
        "guard.log",
        "Preflight (before a)",
        'estimate_lookup.py" preflight --root "<repository root>" --jq',
        "`guard hook not installed`",
        "~/.claude/agents/issue-estimator.md",
        "<repository root>/.claude/agents/issue-estimator.md",
        "byte-identical to the user-level file",
        "byte-identical to the shipped source copy",
        "must declare the guard",
        "not run, the estimator is not installed as a user-level agent",
        "not run, a project copy of the estimator differs from the user-level file",
        "does not declare the guard hook",
        "--agent-copy <the copy the preflight printed>",
        "agent copy: user-level",
        "agent copy: project, identical to a vetted copy",
        "do not read `output.md` at all",
        "estimate job: guard hook did not run",
        ".dev/estimate-active-run.json",
        "delete the pointer file",
        "estimate job:",
        '{"valid": false, "pieces": [], "total": null, "cause": "<failure cause>"}',
        "never stops the claim",
        "`<D>/estimate/<run-id>/`",
        "Nothing deletes another run's files",
        "a re-claim makes a new run folder",
    ):
        assert needle in wave4, needle
    # every script call is the form of the other waves
    assert (
        'uv run --no-project python "<skill base>/scripts/estimate_filter.py"' in wave4
    )
    assert (
        'uv run --no-project python "<skill base>/scripts/estimate_lookup.py" '
        "validate-breakdown"
    ) in wave4
    # phase 3: apply rewrites two lines and raises spec-route to brainstorm for complex
    assert (
        "In phase 3, adoption (`refs/estimate.md`, Phases), `apply` also rewrites the"
        " `Effort estimate:` line to the class p50 that `estimate_lookup.py apply`"
        " looks up when the class is not thin"
    ) in wave4
    assert (
        "else to the breakdown `Total:` (the phase 3 column of the table of summary"
        " lines in `refs/estimate.md`), and the `Complexity:` line from the estimate;"
        " when `apply` sets `Complexity:` to `complex` it also raises the"
        " `spec-route:` line to `brainstorm`"
    ) in wave4
    assert "`spec-route:` stays as the worker wrote it" not in wave4
    # a failed job leaves all three lines with the worker
    assert "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone" in wave4


def test_the_estimator_is_never_started_with_a_name():
    # a named start can become a team member, where the agent's own guard hook is off
    wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
    assert (
        "Never pass the `name` parameter either: in an interactive session with agent"
        " teams on, a named spawn from the main conversation starts as a team member,"
        " and the guard hook declared in the agent's own file does not run for it."
    ) in wave4
    (item,) = [
        ln
        for ln in SKILL_MD.read_text(encoding="utf-8").splitlines()
        if ln.startswith("5. **Wave 4, accuracy check and summary.**")
    ]
    assert "and never a `name`" in item


def test_step_4b_sits_between_the_worker_bullets_and_the_missing_file_paragraph():
    claim = CLAIM_MD.read_text(encoding="utf-8")
    wave4 = _wave(claim, 4)
    bullet = wave4.index("- returns both paths.")
    step = wave4.index("**Step 4b: estimate job.**")
    missing = wave4.index("Missing or empty file: retry the worker once")
    assert bullet < step < missing
    assert wave4.count("Step 4b: estimate job") == 1
    # the rubric heading still follows the paragraph, and the rubric is untouched
    assert missing < wave4.index("### Effort and complexity rubric (default D5)")
    assert "| simple | up to 4 hours of work in one area |" in wave4
    assert "| medium | over 4 and up to 16 hours |" in wave4


def test_step_4b_runs_after_both_files_exist_and_fixes_the_run_id_form():
    step = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
    step = step[step.index("**Step 4b") : step.index("Missing or empty file")]
    assert "only after both returned files exist" in step
    assert "the missing-file retry below" in step
    assert "`YYYYMMDDTHHMMSSZ`" in step and "6 hex characters" in step
    assert "only `<D>/estimate/<run-id>/output.md` of the run id" in step


def test_step_4b_never_puts_label_names_on_a_command_line():
    # label names are written by other people: classify reads them from issue.json
    step = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
    step = step[step.index("**Step 4b") : step.index("Missing or empty file")]
    classify = next(ln for ln in step.splitlines() if " classify " in ln)
    assert '--issue "<D>/issue.json"' in classify
    assert "--labels" not in step
    assert "[--labels" not in CLAIM_MD.read_text(encoding="utf-8")


def test_the_claim_defines_the_repository_root_and_the_checkout_text():
    claim = CLAIM_MD.read_text(encoding="utf-8")
    definitions = claim.split("## Wave 0")[0]
    assert "git rev-parse --show-toplevel" in definitions
    assert "computed once" in definitions and "computed once" in _wave(claim, 0)
    wave4 = _wave(claim, 4)
    for needle in (
        "not run, the claim's working folder is not the checkout root given as --root",
        "Run the preflight, steps a to e and the spawn from the claim session's own"
        " working folder, with no cd from session start to the spawn.",
        "estimate job: guard hook did not run` (possible causes: estimator started"
        " outside the root, the agent was started with a name, hook disabled, or"
        " workspace not trusted)",
    ):
        assert needle in wave4, needle


def test_the_five_command_sites_pass_the_root_quoted():
    wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
    sites = [ln for ln in wave4.splitlines() if "--root" in ln and "uv run" in ln]
    assert len(sites) == 5  # allowed-files check, preflight, filter, classify, apply
    assert all('--root "<repository root>"' in ln for ln in sites)


def test_claim_mode_item_5_of_skill_md_names_step_4b():
    items = [
        ln
        for ln in SKILL_MD.read_text(encoding="utf-8").splitlines()
        if ln.startswith("5. **Wave 4, accuracy check and summary.**")
    ]
    assert len(items) == 1
    item = items[0]
    for needle in (
        "step 4b",
        "estimate_filter.py",
        "issue-estimator",
        "never pass the `model` parameter",
        "estimate_lookup.py",
        "validate-breakdown",
        "classify",
        "apply",
        "estimate job: <cause>",
        "never stops the claim",
    ):
        assert needle in item, needle


def test_the_ownership_texts_name_the_raise():
    estimate = (SKILL / "refs/estimate.md").read_text(encoding="utf-8")
    rows = [ln for ln in estimate.splitlines() if ln.startswith("| `- spec-route:`")]
    assert len(rows) == 1
    assert (
        "the lookup script raises it to `brainstorm` when it sets `Complexity:` to"
        " `complex`"
    ) in rows[0]
    for stale in ("no step derives it", "stays as the accuracy worker wrote it"):
        assert stale not in estimate, stale
    assert "(`spec-route:` stays as the worker wrote it)" not in SKILL_MD.read_text(
        encoding="utf-8"
    )


def test_wave5_step_3_keeps_its_pinned_sentence_starts():
    """Only the pinned sentences are asserted, so a later label does not break it."""
    wave5 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 5)
    start = wave5.index("\n3. ")
    step3 = wave5[start : wave5.index("\n4. ", start)]
    assert "Resolve the level `<L>`" in step3
    assert "When `--pipeline` was given, `<L>` is its value" in step3
    assert "an explicit value always wins" in step3
    assert "Hold one line and print nothing yet" in step3


# --- the summary template ----------------------------------------------------------


def test_summary_template_holds_the_marker_block_and_keeps_the_headline_lines():
    text = TEMPLATE.read_text(encoding="utf-8")
    lines = text.splitlines()
    assert text.count(BEGIN) == 1 and text.count(END) == 1
    assert text.index(BEGIN) < text.index(END)
    assert text.index(END) < text.index("## What the issue asks for")
    assert text.index("- spec-route:") < text.index(BEGIN)
    block = text[text.index(BEGIN) : text.index(END) + len(END)].splitlines()
    assert block[1].startswith("## Effort breakdown (worker estimate, not measured")
    assert block[-2].startswith("- Estimate basis: ")
    assert len([ln for ln in lines if ln.startswith("- Effort estimate:")]) == 1
    assert len([ln for ln in lines if ln.startswith("- spec-route:")]) == 1
    assert len([ln for ln in lines if ln.startswith("- Complexity:")]) == 1
    # the three lines keep their place and form
    assert lines[7].startswith("- Complexity: <simple | medium | complex>")
    assert lines[8] == "- Effort estimate: <hours> hours"
    assert lines[9].startswith("- spec-route: <design | brainstorm>")


# --- fixtures of the end-to-end run ------------------------------------------------

ISSUE = {
    "title": "Sample: add the alpha and beta parsers",
    "body": (
        "Requirements:\n- The parser reads both formats.\n"
        "Effort Estimate (hours): 12\nComplexity: complex\n"
    ),
    "labels": [{"name": "bug"}],
    "comments": [
        {"body": "Please also cover the error cases."},
        {"body": "CLAIM-COMMENT-TEXT\n<!-- sc:issue:claim -->"},
    ],
}
SCOUT = """# Scout report

## Claim

### Merged pull requests since creation

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #3 | Add the alpha loader | 2026-11-20 | src/alpha/loader.py, .dev/note.md |

### Commits on the default branch since creation

| Commit | Changed files |
|---|---|
| abc1234 | src/beta/b.py |

### First guesses

- Complexity: complex: FIRST-GUESS-REASON
- Type: bug: it is broken
"""
NEXT_STEPS = """# Next steps: #7

Use `/model claude-gw-tier1b` for these steps.
Plan boundary: after step 1
Stage: spec
Level: full (default: bug)

| Bug, medium | `/sc:troubleshoot` then `/sc:implement` |
"""
REGISTRY = {
    "repository": REPO,
    "ignore": [".dev/", ".claude/"],
    "entries": [
        {
            "name": "alpha",
            "capability": "reads alpha files",
            "boundary": "the alpha format",
            "prefixes": ["src/alpha/", "tests/alpha/"],
        },
        {
            "name": "beta",
            "capability": "reads beta files",
            "boundary": "the beta format",
            "prefixes": ["src/beta/"],
        },
    ],
}
# The exact sum is 16 (4.4 + 5.7 + 5.3 + 0.6); one piece has no path, one is unmapped.
OUTPUT = """# Effort breakdown

- p1 | code | 4.4 hours | src/alpha/a.py, tests/alpha/test_a.py | The alpha part
- p2 | code | 5.7 hours | src/beta/b.py | The beta part
- p3 | docs | 5.3 hours | docs/x.md | The document
- p4 | tests | 0.6 hours | | A manual check
- Total: 16 hours
"""


def _filled_summary() -> str:
    """A copy of the real template with sample values for the placeholders."""
    fills = {
        "# Summary:": "# Summary: #7 Sample issue",
        "- Issue:": "- Issue: https://example.test/7",
        "- Type:": "- Type: bug",
        "- Complexity:": "- Complexity: medium (rubric: `refs/claim.md`)",
        "- Effort estimate:": "- Effort estimate: 6 hours",
        "- spec-route:": "- spec-route: design — it states an acceptance criterion",
    }
    out = []
    for line in TEMPLATE.read_text(encoding="utf-8").splitlines():
        if line.startswith(("<!-- Optional", "Handled by issue-worker-t2")):
            continue
        for prefix, filled in fills.items():
            if line.startswith(prefix):
                line = filled
                break
        out.append(line)
    return "\n".join(out) + "\n"


def _script(name: str, *args, cwd=None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-I", str(SCRIPTS / name), *map(str, args)],
        capture_output=True,
        text=True,
        check=False,
        cwd=cwd,
    )


def _json_line(done: subprocess.CompletedProcess, label: str) -> dict:
    assert done.returncode == 0, done.stderr
    print(f"[{label}] {done.stdout.strip()}")
    return json.loads(done.stdout)


def _claim(tmp_path: Path, phase: int = 1) -> SimpleNamespace:
    """A claim folder ``D``, a checkout root and the lookup fixtures."""
    env = _write_env(tmp_path / "checkout", owners=dict(OWNERS, phase=phase))
    env.registry.write_text(json.dumps(REGISTRY), encoding="utf-8")
    digest = hashlib.sha256(env.registry.read_bytes()).hexdigest()
    _edit_table(env, lambda data: data["header"].update(registry_sha256=digest))
    d = tmp_path / "claim"
    d.mkdir()
    (d / "issue.json").write_text(json.dumps(ISSUE), encoding="utf-8")
    (d / "scout.md").write_text(SCOUT, encoding="utf-8")
    (d / "next-steps.md").write_text(NEXT_STEPS, encoding="utf-8")
    (d / "issue-summary.md").write_text(_filled_summary(), encoding="utf-8")
    return SimpleNamespace(d=d, env=env, root=env.root, run=d / "estimate" / RUN)


def _step_b(c: SimpleNamespace, cwd=None) -> dict:
    """Step 4b (b): the filter."""
    done = _script(
        "estimate_filter.py",
        "--issue",
        c.d / "issue.json",
        "--scout",
        c.d / "scout.md",
        "--run",
        RUN,
        "--claim-folder",
        c.d,
        "--root",
        c.root,
        cwd=cwd,
    )
    return _json_line(done, "estimate_filter")


def _step_d(c: SimpleNamespace, isolation: str | None = None) -> dict:
    """Step 4b (d): validate-breakdown, classify, apply."""
    out = c.run / "output.md"
    lookup = ["estimate_lookup.py"]
    validated = _script(*lookup, "validate-breakdown", "--in", out)
    (c.run / "validated.json").write_text(validated.stdout, encoding="utf-8")
    print(f"[validate-breakdown] {validated.stdout.strip()}")
    classified = _script(
        *lookup,
        "classify",
        "--in",
        out,
        "--repo",
        REPO,
        "--root",
        c.root,
        "--constants",
        c.env.constants,
        "--issue",
        c.d / "issue.json",
    )
    (c.run / "classified.json").write_text(classified.stdout, encoding="utf-8")
    print(f"[classify] {classified.stdout.strip()}")
    return _apply(c, isolation)


def _apply(c: SimpleNamespace, isolation: str | None = None) -> dict:
    args = [
        "apply",
        "--summary",
        c.d / "issue-summary.md",
        "--run",
        RUN,
        "--validated",
        c.run / "validated.json",
        "--classified",
        c.run / "classified.json",
        "--table",
        c.env.table,
        "--constants",
        c.env.constants,
        "--repo",
        REPO,
        "--root",
        c.root,
        "--out",
        c.run,
        "--agent-run-id",
        AGENT_ID,
        "--modes",
        "pragmatic,ponytail",
    ]
    if isolation:
        args += ["--isolation", isolation]
    return _json_line(_script("estimate_lookup.py", *args), "apply")


def _split(text: str) -> tuple[str, str]:
    """``(the text outside the marker block, the marker block)``."""
    start, end = text.index(BEGIN), text.index(END) + len(END)
    return text[:start] + text[end:], text[start:end]


def _line(text: str, label: str) -> str:
    found = [x for x in text.splitlines() if x.startswith(f"- {label}:")]
    assert len(found) == 1, found
    return found[0]


def _others(d: Path) -> dict:
    """Every file of the claim folder except the summary and the run folders."""
    return {
        str(p.relative_to(d)): p.read_bytes()
        for p in sorted(d.rglob("*"))
        if p.is_file()
        and p.name != "issue-summary.md"
        and "estimate" not in p.relative_to(d).parts
    }


def _show_diff(before: str, after: str) -> None:
    diff = difflib.unified_diff(
        before.splitlines(),
        after.splitlines(),
        "issue-summary.md (before)",
        "issue-summary.md (after)",
        lineterm="",
    )
    print("\n".join(diff))


# --- the end-to-end run ------------------------------------------------------------


def test_end_to_end_filter_agent_output_lookup_and_apply(tmp_path):
    c = _claim(tmp_path, phase=3)  # the shipped phase: adoption is live
    _edit_table(c.env, lambda data: data["header"].update(adopted_arm="class-median"))
    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    others = _others(c.d)

    # (b) the filter writes input.md and the pointer
    filtered = _step_b(c)
    assert filtered["status"] == "ok"
    facts = (c.run / "input.md").read_text(encoding="utf-8")
    assert "The parser reads both formats." in facts
    assert "Please also cover the error cases." in facts
    for hidden in (
        "CLAIM-COMMENT-TEXT",
        "FIRST-GUESS-REASON",
        ".dev/note.md",
        "Effort Estimate (hours)",
        "Complexity: complex",
    ):
        assert hidden not in facts, hidden
    assert "[masked line]" in facts and "src/alpha/loader.py" in facts
    pointer = c.root / ".dev/estimate-active-run.json"
    assert json.loads(pointer.read_text(encoding="utf-8"))["run_id"] == RUN

    # (c) a fake estimate agent writes output.md
    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")

    # (d) validate-breakdown, classify, apply
    result = _step_d(c)
    validated = json.loads((c.run / "validated.json").read_text(encoding="utf-8"))
    assert validated["valid"] is True and validated["total"] == "16"
    classified = json.loads((c.run / "classified.json").read_text(encoding="utf-8"))
    assert classified["word"] == "complex" and classified["entries"] == [
        "alpha",
        "beta",
    ]
    # phase 3: the class Bug, complex reaches the floor, so the headline is its p50
    assert result["status"] == "ok" and result["phase"] == 3
    assert result["headline"] == {
        "source": "class_p50",
        "hours": "6",
        "complexity": "complex",
    }

    # (e) the claim deletes the pointer at the end
    pointer.unlink()

    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    print("[summary diff]")
    _show_diff(before, after)
    # the block and the basis line are written
    outside_before, block_before = _split(before)
    outside_after, block_after = _split(after)
    basis = _line(block_after, "Estimate basis")[len("- Estimate basis: ") :]
    assert basis.startswith("reference class Bug, complex (n=5, p50 6")
    assert "- p1 | code | 4.4 hours | src/alpha/a.py, tests/alpha/test_a.py |" in (
        block_after
    )
    assert "- Total: 16 hours" in block_after
    assert block_after.splitlines()[1] == (
        "## Effort breakdown (worker estimate, not measured)"
    )
    # the template block has the skeleton that apply writes
    skeleton = block_before.splitlines()
    written = block_after.splitlines()
    assert skeleton[:2] == written[:2]
    assert skeleton[-2].startswith("- Estimate basis: ") and skeleton[-1] == END
    assert written[-2].startswith("- Estimate basis: ") and written[-1] == END
    # FR-26, FR-46: outside the block only the two headline lines and the raised route changed
    raised = (
        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
        " every Complex issue goes to brainstorm (the worker wrote: design — it states"
        " an acceptance criterion)"
    )
    expected = (
        outside_before.replace(
            _line(before, "Effort estimate"), "- Effort estimate: 6 hours"
        )
        .replace(_line(before, "Complexity"), "- Complexity: complex")
        .replace(_line(before, "spec-route"), raised)
    )
    assert outside_after == expected
    assert _others(c.d) == others
    # FR-15, FR-16: the headline lines, once each; Type untouched, the route raised in place
    assert _line(after, "Type") == _line(before, "Type")
    assert _line(after, "spec-route") == raised
    assert EFFORT_LINE.match(_line(after, "Effort estimate"))
    assert _line(after, "Effort estimate") == "- Effort estimate: 6 hours"
    assert _line(after, "Complexity") == "- Complexity: complex"
    # the shadow record
    record = json.loads((c.run / "result.json").read_text(encoding="utf-8"))
    print(f"[result.json] {json.dumps(record, sort_keys=True)}")
    assert record["run"] == RUN and record["phase"] == 3
    assert record["total"] == "16" and record["basis"] == basis
    assert record["entries"] == ["alpha", "beta"]
    assert record["predicted_paths"] == [
        "docs/x.md",
        "src/alpha/a.py",
        "src/beta/b.py",
        "tests/alpha/test_a.py",
    ]
    assert record["agent_run_id"] == AGENT_ID
    assert record["modes"] == ["pragmatic", "ponytail"]
    assert record["isolation"] == "guarded"
    assert record["headline"]["effort_estimate"] == "- Effort estimate: 6 hours"
    assert record["headline"]["complexity"] == "- Complexity: complex"


def test_a_second_apply_run_is_idempotent(tmp_path):
    c = _claim(tmp_path)
    _step_b(c)
    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")
    _step_d(c)
    summary = (c.d / "issue-summary.md").read_bytes()
    record = (c.run / "result.json").read_bytes()
    _apply(c)
    assert (c.d / "issue-summary.md").read_bytes() == summary
    assert (c.run / "result.json").read_bytes() == record


def test_isolation_instruction_only_is_recorded_when_there_is_no_guard_log(tmp_path):
    c = _claim(tmp_path)
    _step_b(c)
    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")
    assert not (c.run / "guard.log").exists()
    _step_d(c, isolation="instruction-only")
    record = json.loads((c.run / "result.json").read_text(encoding="utf-8"))
    assert record["isolation"] == "instruction-only"


def test_failure_rule_a_not_valid_validated_file_gives_the_estimate_job_basis(
    tmp_path,
):
    c = _claim(tmp_path)
    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    others = _others(c.d)
    c.run.mkdir(parents=True)
    cause = "the estimate agent returned no path"
    failure = {"valid": False, "pieces": [], "total": None, "cause": cause}
    (c.run / "validated.json").write_text(json.dumps(failure), encoding="utf-8")
    result = _apply(c)  # classified.json is absent, as the claim text allows
    assert result["status"] == "ok" and result["headline"]["source"] == "unchanged"
    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    print("[summary diff]")
    _show_diff(before, after)
    outside_before, _block = _split(before)
    outside_after, block_after = _split(after)
    basis = _line(block_after, "Estimate basis")[len("- Estimate basis: ") :]
    assert basis.startswith("estimate job: ") and cause in basis
    assert "## Effort breakdown" not in block_after
    assert outside_after == outside_before
    assert _others(c.d) == others
    for label in ("Effort estimate", "Complexity", "spec-route"):
        assert _line(after, label) == _line(before, label)
    record = json.loads((c.run / "result.json").read_text(encoding="utf-8"))
    assert record["basis"] == basis and record["total"] is None


def test_failure_rule_a_failed_filter_leaves_no_input_and_no_pointer(tmp_path):
    c = _claim(tmp_path)
    (c.d / "issue.json").unlink()
    result = _step_b(c)
    assert result["status"] == "failed" and "issue JSON" in result["cause"]
    assert not (c.run / "input.md").exists()
    assert not (c.root / ".dev/estimate-active-run.json").exists()
    # the orchestrator records the cause through apply and the claim goes on
    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    c.run.mkdir(parents=True)
    failure = {"valid": False, "pieces": [], "total": None, "cause": result["cause"]}
    (c.run / "validated.json").write_text(json.dumps(failure), encoding="utf-8")
    _apply(c)
    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    assert "- Estimate basis: estimate job: " in after
    assert _split(after)[0] == _split(before)[0]


def _preflight(c, root, fake):
    """Step 4b preflight run from the working folder of claim ``c`` (root ``root``)."""
    jq = fake.bin / "jq"
    done = _script(
        "estimate_lookup.py",
        *("preflight", "--root", root, "--home", fake.home, "--jq", jq),
        cwd=c.root,
    )
    return _json_line(done, "preflight")


def _fake_home(tmp_path):
    fake = World(tmp_path / "fake")
    fake.hook(), fake.jq(), fake.user()
    return fake


def _guard(cwd, tool, path):
    """The real guard script, called the way the host calls it (a copy of run_hook)."""
    payload = {
        "tool_name": tool,
        "tool_input": {"file_path": str(path)},
        "cwd": str(cwd),
    }
    return subprocess.run(
        ["bash", str(GUARD)], input=json.dumps(payload).encode(), capture_output=True
    )


def test_a_claim_started_in_another_checkout_is_judged_by_its_own_pointer(tmp_path):
    """passes before and after: checkout A keeps a stale run pointer, B is the session."""
    for tool in ("jq", "find", "timeout", "realpath"):
        if shutil.which(tool) is None:
            pytest.skip(f"the estimate guard needs {tool}")
    if subprocess.run(["realpath", "-m", "/"], capture_output=True).returncode:
        pytest.skip("the estimate guard needs GNU realpath -m")
    a, b = _claim(tmp_path / "a"), _claim(tmp_path / "b")
    _step_b(a)
    assert _preflight(b, b.root, _fake_home(tmp_path))["run"] is True
    _step_b(b, cwd=b.root)
    assert _guard(b.root, "Read", b.run / "input.md").returncode == 0
    assert _guard(b.root, "Write", b.run / "output.md").returncode == 0
    assert _guard(b.root, "Write", a.run / "output.md").returncode == 2


def test_a_session_given_the_root_of_another_checkout_takes_the_basis_path(tmp_path):
    """fails before: the preflight must refuse a working folder that is not the root."""
    a, b = _claim(tmp_path / "a"), _claim(tmp_path / "b")
    before = (b.d / "issue-summary.md").read_text(encoding="utf-8")
    pre = _preflight(b, a.root, _fake_home(tmp_path))
    assert pre["run"] is False and "not the checkout root" in pre["cause"]
    b.run.mkdir(parents=True)
    failure = {"valid": False, "pieces": [], "total": None, "cause": pre["cause"]}
    (b.run / "validated.json").write_text(json.dumps(failure), encoding="utf-8")
    _apply(b)
    after = (b.d / "issue-summary.md").read_text(encoding="utf-8")
    basis = _line(_split(after)[1], "Estimate basis")
    assert basis.startswith("- Estimate basis: estimate job: ")
    assert basis.endswith(pre["cause"])
    for label in ("Effort estimate", "Complexity", "spec-route"):
        assert _line(after, label) == _line(before, label)


def test_an_invalid_agent_output_takes_the_same_path_through_validate_breakdown(
    tmp_path,
):
    c = _claim(tmp_path)
    _step_b(c)
    (c.run / "output.md").write_text("- p1 | code | 3 hours | a.py | x\n")  # no Total
    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    result = _step_d(c)
    assert result["status"] == "ok" and result["thin"] is None
    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    basis = _line(_split(after)[1], "Estimate basis")
    assert basis.startswith("- Estimate basis: estimate job: ")
    assert "missing Total line" in basis
    assert _split(after)[0] == _split(before)[0]


def test_the_shipped_table_and_constants_write_the_block_and_set_the_headline_to_the_total(
    tmp_path,
):
    c = _claim(tmp_path)
    _step_b(c)
    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")
    shipped = tmp_path / "shipped-estimate.md"
    shipped.write_bytes(_SHIPPED_CONSTANTS.read_bytes())
    table = tmp_path / "shipped-table.json"
    table.write_bytes(_SHIPPED_TABLE.read_bytes())
    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    out = c.run / "output.md"
    validated = _script("estimate_lookup.py", "validate-breakdown", "--in", out)
    (c.run / "validated.json").write_text(validated.stdout, encoding="utf-8")
    classified = _script(
        "estimate_lookup.py",
        "classify",
        "--in",
        out,
        "--repo",
        REPO,
        "--root",
        c.root,
        "--constants",
        shipped,
    )
    (c.run / "classified.json").write_text(classified.stdout, encoding="utf-8")
    # the registry path of the shipped block is not under this root
    assert json.loads(classified.stdout)["basis_hint"] == (
        f"no subsystem registry for {REPO}"
    )
    done = _script(
        "estimate_lookup.py",
        "apply",
        "--summary",
        c.d / "issue-summary.md",
        "--run",
        RUN,
        "--validated",
        c.run / "validated.json",
        "--classified",
        c.run / "classified.json",
        "--table",
        table,
        "--constants",
        shipped,
        "--repo",
        REPO,
        "--root",
        c.root,
        "--out",
        c.run,
    )
    result = _json_line(done, "apply (shipped files)")
    assert result["status"] == "ok" and result["phase"] == 3
    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
    # the shipped table does not cover this fixture repository and there is no
    # structural word (no registry under this root), so no class is looked up:
    # phase 3 sets the headline to the Total and the Complexity line keeps the
    # worker's value
    assert result["headline"]["source"] == "total"
    assert result["basis"] == "no table: repository not covered"
    assert _split(after)[0] == _split(before)[0].replace(
        _line(before, "Effort estimate"), "- Effort estimate: 16 hours"
    )
    assert "- Total: 16 hours" in _split(after)[1]
    assert _line(after, "Effort estimate") == "- Effort estimate: 16 hours"
    assert _line(after, "Complexity") == _line(before, "Complexity")
    assert (c.run / "result.json").is_file()


# --- the label "Launch level rule" on Wave 5 step 3 (Task 16) -------------------------

LAUNCH_LEVEL_LABEL = "Launch level rule:"
# Every sentence of Wave 5 step 3 after the label, written out as literals (not read
# from an earlier commit), in the order the file holds them.
STEP3_SENTENCES = (
    "Resolve the level `<L>`.",
    "When `--pipeline` was given, `<L>` is its value (an explicit value always wins)"
    " and no rule runs.",
    # issue 773: the one sentence `--prepare` adds to this step
    "With `--prepare` and no `--pipeline`, `<L>` is `none` and the held line is"
    " `Level: none (default: --prepare)`; the picking rule below does not run,"
    " because a manual launch at `worktree` or `full` would write a handoff the"
    " coordinator never adopts, and that open handoff would block the watcher's"
    " later claim of the issue (`handoff-open`, Wave 8).",
    "When it was omitted, read `Type`, `Complexity` and `Effort estimate` from"
    " `<D>/issue-summary.md`.",
    "If any of the three cannot be read (a missing line, a value that is not one of"
    " the allowed words, or hours that are not a number), `<L>` is `worktree` and no"
    " other check runs; this check comes first, so a bug whose hours cannot be read"
    " also gets `worktree`.",
    "Otherwise `<L>` is `full` for a bug (every bug, including a complex one),"
    " `full` for a feature whose complexity is `simple` or `medium` and whose effort"
    " is 16 hours or less, and `worktree` for a feature whose complexity is"
    " `complex` or whose effort is over 16 hours.",
    "Hold one line and print nothing yet; the Final output prints it once, with the"
    " launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L>"
    " (default: <reason>)` with the reason one of `bug`, `simple or medium feature"
    " of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not"
    " read type, complexity or hours`.",
    "`--pipeline none` prints no level line.",
    "The `--submit` check of the command has already run: `--submit` needs an"
    " explicit `--pipeline full`.",
    "What the levels mean: `full` also implements without a commit or a push: it"
    " runs every step of `next-steps.md` through the last one, including"
    " `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line,"
    " makes no pull request and does not waive command-owned safety stops; the"
    " commands it runs may stage `.dev/tasks/` and nothing else is staged; `full`"
    " with `--submit` adds the regression gate, one commit, a push of the feature"
    " branch and a pull request through `/sc:pr-submit --monitor 3`, and never"
    " merges.",
    "Manual versus watcher: the steps of a manual claim come from the recommended"
    " chain and its level may be picked from the issue; the steps of a watcher claim"
    " come from the stage table and its level is the Pipeline value.",
)


def _step3() -> str:
    wave5 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 5)
    match = re.search(r"^3\. .*$", wave5, re.M)
    assert match, "Wave 5 of refs/claim.md has no step 3"
    return match.group(0)


def test_the_launch_level_label_occurs_once_at_the_start_of_step_3():
    text = CLAIM_MD.read_text(encoding="utf-8")
    assert text.count(LAUNCH_LEVEL_LABEL) == 1
    assert _step3().startswith(f"3. {LAUNCH_LEVEL_LABEL} Resolve the level `<L>`.")


def test_step_3_after_the_label_is_the_pinned_text_in_order():
    step3 = _step3()
    after_label = step3.split(f"{LAUNCH_LEVEL_LABEL} ", 1)[1]
    assert after_label == " ".join(STEP3_SENTENCES)
    positions = [step3.index(sentence) for sentence in STEP3_SENTENCES]
    assert positions == sorted(positions)


def test_the_label_does_not_appear_in_the_rubric_or_elsewhere_in_wave_4():
    wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
    assert LAUNCH_LEVEL_LABEL not in wave4
