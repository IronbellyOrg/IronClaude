e0e21937532032d3c55ca4f31825328c8ca86e45
Review one task for spec compliance.

Task brief: ## Task 3: Test the module and the verb

Depends on: Task 2

Create `tests/issue_pipeline/test_stage_steps.py` (one accepted fixture per stage and level, 5 by 4; both spec routes; the closed criteria-append form of `launch-prompt.md`; one rejected fixture per reason; headers checked first; terminal-chain boundary; level mapping `full --submit` to `full-submit`; no reason echoes file text) and `tests/issue_pipeline/test_steps_check_cli.py` (ok line equals the hash of the bytes, refusal text and exit 1, no file written). Fixtures are built from `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` and the chain table, not from the code under test. Add to `tests/skills/test_issue_protocol.py` a coupling test that `STAGE_CHAINS` equals the table of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` (reuse the row parse near `test_issue_protocol.py:1365-1386`) and tests that read the `--fix` rule, the two spec routes, the append form and the boundary rule from the text of `refs/claim.md` (lines 103 to 105) and `templates/launch-prompt.md` (line 16).

Acceptance criteria:
T3.AC1: `uv run pytest tests/issue_pipeline/test_stage_steps.py tests/issue_pipeline/test_steps_check_cli.py` passes.
T3.AC2: Rewording the `--fix` rule or the boundary rule in `claim.md` makes the new coupling tests in `tests/skills/test_issue_protocol.py` fail.
T3.AC3: Each of the seven reasons is produced by at least one test.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: e0e21937532032d3c55ca4f31825328c8ca86e45
Diff against the start snapshot: ### tests/issue_pipeline/test_stage_steps.py
diff --git a/tests/issue_pipeline/test_stage_steps.py b/tests/issue_pipeline/test_stage_steps.py
new file mode 100644
index 000000000..e7bc2ef7b
--- /dev/null
+++ b/tests/issue_pipeline/test_stage_steps.py
@@ -0,0 +1,296 @@
+"""Issue 772: the stage-claim check of a ``next-steps.md`` (``stage_steps``).
+
+Fixtures are written in the shape of ``templates/next-steps.md`` and the chain
+table of ``refs/chains.md``, with the expected ``Plan boundary`` value stated in
+each case, not computed by the code under test.
+"""
+
+from __future__ import annotations
+
+import re
+
+import pytest
+
+from superclaude.cli.issue_pipeline import handoff, stage_steps
+from superclaude.cli.issue_pipeline.stage_steps import (
+    BOUNDARY_MISMATCH,
+    CHAIN_MISMATCH,
+    FIX_MISMATCH,
+    LEVEL_MISMATCH,
+    REASONS,
+    STAGE_MISMATCH,
+    UNREADABLE,
+    check_bytes,
+    check_next_steps,
+)
+
+APPEND = (
+    "uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/"
+    "issue_criteria.py append --criteria .dev/issues/9/criteria.md "
+    "--to .dev/brainstorms/20261202-x/design-spec.md"
+)
+IMPL = "/sc:implement .dev/tasks/to-do/TASK-WF-x-20261202-000000/TASK-WF-x-20261202-000000.md"
+HEADER_LEVEL = {
+    "none": "none",
+    "worktree": "worktree",
+    "full": "full",
+    "full-submit": "full --submit",
+}
+
+
+def make(
+    stage: str,
+    level: str,
+    steps: list[str],
+    boundary: str | None,
+    *,
+    level_line: str | None = None,
+) -> str:
+    """A next-steps.md in the template shape: model line, title, headers, steps."""
+    lines = ["/model claude-gw-tier1b", "", "# Next steps for #9", ""]
+    if boundary is not None:
+        lines.append(f"Plan boundary: {boundary}")
+    lines.append(f"Stage: {stage}")
+    lines.append(f"Level: {level_line or HEADER_LEVEL[level]}")
+    lines += ["", "Run these in order, after the `/model` line.", ""]
+    for number, step in enumerate(steps, 1):
+        lines.append(f"{number}. `{step}`")
+        lines.append("   - Input: `@.dev/issues/9/issue-summary.md`")
+    lines += ["", "- Effort estimate: 4 hours"]
+    return "\n".join(lines) + "\n"
+
+
+# (stage, level group, steps, the Plan boundary value that file must carry)
+ACCEPTED = [
+    ("research", "single", ["/sc:research x"], "after step 1"),
+    ("research", "chain", ["/sc:research x"], "after step 1"),
+    ("spec", "single", ["/sc:design x"], "after step 1"),
+    ("spec", "single", ["/sc:brainstorm x", "/sc:design y"], "after step 2"),
+    ("spec", "single", ["/sc:design x", APPEND], "after step 2"),
+    ("spec", "chain", ["/sc:design x", "/sc:workflow y", IMPL], "after step 2"),
+    (
+        "spec",
+        "chain",
+        ["/sc:brainstorm x", "/sc:design y", APPEND, "/sc:workflow z", IMPL],
+        "after step 4",
+    ),
+    ("plan", "single", ["/sc:workflow x"], "after step 1"),
+    ("plan", "chain", ["/sc:workflow x", IMPL], "after step 1"),
+    ("implement", "single", [IMPL], "before step 1"),
+    ("implement", "chain", [IMPL], "before step 1"),
+    ("debug", "single", ["/sc:troubleshoot x"], "after step 1"),
+    ("debug", "chain", ["/sc:troubleshoot x --fix"], "after step 1"),
+]
+LEVELS_OF = {
+    "single": ("none", "worktree"),
+    "chain": ("full", "full-submit"),
+}
+
+
+@pytest.mark.parametrize("stage,group,steps,boundary", ACCEPTED)
+def test_every_stage_is_accepted_at_every_level_of_its_group(
+    stage: str, group: str, steps: list[str], boundary: str
+) -> None:
+    for level in LEVELS_OF[group]:
+        text = make(stage, level, steps, boundary)
+        assert check_next_steps(text, stage, level) is None, (stage, level)
+        assert check_bytes(text.encode(), stage, level) is None
+
+
+def test_all_five_stages_at_all_four_levels_have_an_accepted_fixture() -> None:
+    covered = {(s, lv) for s, g, _, _ in ACCEPTED for lv in LEVELS_OF[g]}
+    assert covered == {(s, lv) for s in stage_steps.STAGES for lv in stage_steps.LEVELS}
+
+
+def test_the_level_line_full_submit_spelling_maps_to_full_submit() -> None:
+    text = make("plan", "full-submit", ["/sc:workflow x", IMPL], "after step 1")
+    assert "Level: full --submit" in text
+    assert check_next_steps(text, "plan", "full-submit") is None
+    assert check_next_steps(text, "plan", "full --submit") is None
+    # plain full is a different level than the header says
+    assert check_next_steps(text, "plan", "full") == LEVEL_MISMATCH
+
+
+def test_the_trailing_task_command_counts_as_the_implement_step() -> None:
+    # /task is not an allowed command of any chain, so it is a chain mismatch
+    text = make("plan", "full", ["/sc:workflow x", "/task y"], "after step 1")
+    assert check_next_steps(text, "plan", "full") == CHAIN_MISMATCH
+
+
+def test_the_check_is_stage_and_level_specific() -> None:
+    text = make("plan", "full", ["/sc:workflow x", IMPL], "after step 1")
+    assert check_next_steps(text, "plan", "worktree") == LEVEL_MISMATCH
+    assert check_next_steps(text, "spec", "full") == STAGE_MISMATCH
+    # a chain at a single-command level, and a single command at a chain level
+    only = make("plan", "worktree", ["/sc:workflow x", IMPL], "after step 1")
+    assert check_next_steps(only, "plan", "worktree") == CHAIN_MISMATCH
+    short = make("plan", "full", ["/sc:workflow x"], "after step 1")
+    assert check_next_steps(short, "plan", "full") == CHAIN_MISMATCH
+
+
+# --- one rejected fixture per reason -------------------------------------------------
+
+
+def test_unreadable_is_a_non_utf8_or_oversize_file() -> None:
+    assert check_bytes(b"\xff\xfe\x00bad", "plan", "worktree") == UNREADABLE
+    big = b"x" * (stage_steps.MAX_BYTES + 1)
+    assert check_bytes(big, "plan", "worktree") == UNREADABLE
+    exact = make("plan", "worktree", ["/sc:workflow x"], "after step 1").encode()
+    assert check_bytes(exact, "plan", "worktree") is None
+
+
+@pytest.mark.parametrize(
+    "mutate",
+    [
+        lambda t: t.replace("Stage: plan\n", ""),
+        lambda t: t.replace("Stage: plan\n", "Stage: plan\nStage: plan\n"),
+        lambda t: t.replace("Stage: plan", "Stage: debug"),
+        lambda t: t.replace("Stage: plan", "Stage:"),
+    ],
+)
+def test_stage_mismatch(mutate) -> None:
+    text = mutate(make("plan", "worktree", ["/sc:workflow x"], "after step 1"))
+    assert check_next_steps(text, "plan", "worktree") == STAGE_MISMATCH
+
+
+@pytest.mark.parametrize(
+    "mutate",
+    [
+        lambda t: t.replace("Level: worktree\n", ""),
+        lambda t: t.replace("Level: worktree\n", "Level: worktree\nLevel: worktree\n"),
+        lambda t: t.replace("Level: worktree", "Level: full"),
+    ],
+)
+def test_level_mismatch(mutate) -> None:
+    text = mutate(make("plan", "worktree", ["/sc:workflow x"], "after step 1"))
+    assert check_next_steps(text, "plan", "worktree") == LEVEL_MISMATCH
+
+
+@pytest.mark.parametrize(
+    "stage,level,steps",
+    [
+        ("research", "worktree", ["/sc:workflow x"]),
+        ("plan", "worktree", ["/sc:design x"]),
+        ("spec", "full", ["/sc:design x", IMPL]),  # the plan step is missing
+        ("spec", "full", ["/sc:workflow x", "/sc:design y", IMPL]),  # wrong order
+        ("plan", "worktree", ["ls -la"]),  # a step that is no slash command
+        ("plan", "worktree", ["/sc:workflow x", "/sc:workflow y"]),
+        ("spec", "worktree", ["/sc:design x", APPEND.replace("append", "delete")]),
+        ("spec", "worktree", ["/sc:design x", APPEND.replace("/9/", "/../")]),
+        (
+            "spec",
+            "worktree",
+            ["/sc:design x", APPEND.replace("brainstorms/2", "brainstorms/../2")],
+        ),
+    ],
+)
+def test_chain_mismatch(stage: str, level: str, steps: list[str]) -> None:
+    text = make(stage, level, steps, "after step 1")
+    assert check_next_steps(text, stage, level) == CHAIN_MISMATCH
+
+
+def test_a_numbered_step_without_a_backticked_command_is_a_chain_mismatch() -> None:
+    text = make("plan", "worktree", ["/sc:workflow x"], "after step 1")
+    text += "2. do the other thing by hand\n"
+    assert check_next_steps(text, "plan", "worktree") == CHAIN_MISMATCH
+
+
+def test_fix_mismatch_only_for_the_debug_stage() -> None:
+    chain_no_fix = make("debug", "full", ["/sc:troubleshoot x"], "after step 1")
+    assert check_next_steps(chain_no_fix, "debug", "full") == FIX_MISMATCH
+    single_fix = make("debug", "worktree", ["/sc:troubleshoot x --fix"], "after step 1")
+    assert check_next_steps(single_fix, "debug", "worktree") == FIX_MISMATCH
+    # flags other than --fix are not compared (the documented shortcut)
+    other = make(
+        "debug", "worktree", ["/sc:troubleshoot x --depth deep"], "after step 1"
+    )
+    assert check_next_steps(other, "debug", "worktree") is None
+
+
+@pytest.mark.parametrize(
+    "stage,level,steps,wrong",
+    [
+        ("plan", "worktree", ["/sc:workflow x"], "after step 2"),
+        ("plan", "worktree", ["/sc:workflow x"], "before step 1"),
+        ("plan", "full", ["/sc:workflow x", IMPL], "after step 2"),
+        ("implement", "worktree", [IMPL], "after step 1"),
+        ("plan", "worktree", ["/sc:workflow x"], "after step one"),
+        ("plan", "worktree", ["/sc:workflow x"], None),  # no Plan boundary line
+    ],
+)
+def test_boundary_mismatch(stage, level, steps, wrong) -> None:
+    text = make(stage, level, steps, wrong)
+    assert check_next_steps(text, stage, level) == BOUNDARY_MISMATCH
+
+
+def test_two_plan_boundary_lines_are_a_boundary_mismatch() -> None:
+    text = make("plan", "worktree", ["/sc:workflow x"], "after step 1")
+    text = text.replace("Stage: plan", "Plan boundary: after step 1\nStage: plan")
+    assert check_next_steps(text, "plan", "worktree") == BOUNDARY_MISMATCH
+
+
+def test_terminal_chain_boundary_counts_an_allowed_append_step() -> None:
+    # no implement step: K is the number of the final numbered step, append included
+    text = make("spec", "worktree", ["/sc:design x", APPEND], "after step 2")
+    assert check_next_steps(text, "spec", "worktree") is None
+    wrong = make("spec", "worktree", ["/sc:design x", APPEND], "after step 1")
+    assert check_next_steps(wrong, "spec", "worktree") == BOUNDARY_MISMATCH
+
+
+# --- ordering and closed reasons -----------------------------------------------------
+
+
+def test_headers_are_checked_before_steps_and_steps_before_the_boundary() -> None:
+    both = make("plan", "worktree", ["ls"], "after step 9").replace(
+        "Stage: plan", "Stage: debug"
+    )
+    assert check_next_steps(both, "plan", "worktree") == STAGE_MISMATCH
+    chain_and_boundary = make("plan", "worktree", ["/sc:design x"], "after step 9")
+    assert check_next_steps(chain_and_boundary, "plan", "worktree") == CHAIN_MISMATCH
+    fix_and_boundary = make("debug", "full", ["/sc:troubleshoot x"], "after step 9")
+    assert check_next_steps(fix_and_boundary, "debug", "full") == FIX_MISMATCH
+
+
+def test_unknown_stage_or_level_arguments_are_a_mismatch_never_an_error() -> None:
+    text = make("plan", "worktree", ["/sc:workflow x"], "after step 1")
+    assert check_next_steps(text, "build", "worktree") == STAGE_MISMATCH
+    assert check_next_steps(text, "plan", "turbo") == LEVEL_MISMATCH
+
+
+def test_the_seven_reasons_are_closed_and_fit_the_handoff_reason_pattern() -> None:
+    assert len(set(REASONS)) == 7
+    for reason in REASONS:
+        assert handoff._CODE.fullmatch(reason), reason
+        assert reason.startswith("next-steps-")
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "",
+        "\x00\x01 binary-ish",
+        "Stage: plan\nLevel: worktree\n1. `SECRET-TOKEN-123`\nPlan boundary: x\n",
+        "Stage: SECRET-TOKEN-123\nLevel: worktree\n",
+        "Stage: plan\nLevel: SECRET-TOKEN-123\n",
+        "Stage: plan\nLevel: worktree\n1. `/sc:workflow SECRET-TOKEN-123`\n"
+        "Plan boundary: after step SECRET-TOKEN-123\n",
+    ],
+)
+def test_no_reason_echoes_file_text_and_nothing_raises(text: str) -> None:
+    result = check_next_steps(text, "plan", "worktree")
+    assert result is None or result in REASONS
+    assert "SECRET" not in (result or "")
+
+
+def test_the_fixture_shape_matches_the_real_template() -> None:
+    from pathlib import Path
+
+    template = (
+        Path(__file__).resolve().parents[2]
+        / "src/superclaude/skills/sc-issue-protocol/templates/next-steps.md"
+    ).read_text()
+    assert re.search(r"^Plan boundary: after step <K>$", template, re.M)
+    assert re.search(r"^1\. `<command", template, re.M)
+    assert re.search(r"^   - Input: ", template, re.M)
+    assert "Stage: <research|spec|plan|implement|debug>" in template
+    assert "Level: <none|worktree|full|full --submit>" in template

### tests/issue_pipeline/test_steps_check_cli.py
diff --git a/tests/issue_pipeline/test_steps_check_cli.py b/tests/issue_pipeline/test_steps_check_cli.py
new file mode 100644
index 000000000..1768106df
--- /dev/null
+++ b/tests/issue_pipeline/test_steps_check_cli.py
@@ -0,0 +1,86 @@
+"""Issue 772: the ``steps-check`` verb of ``superclaude issue-pipeline``."""
+
+from __future__ import annotations
+
+import hashlib
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+
+VALID = (
+    "/model claude-gw-tier2\n\n# Next steps for #9\n\n"
+    "Plan boundary: after step 1\nStage: plan\nLevel: worktree\n\n"
+    "1. `/sc:workflow @.dev/issues/9/issue-summary.md`\n"
+)
+
+
+def _run(*args: str):
+    return CliRunner().invoke(issue_pipeline_group, ["steps-check", *args])
+
+
+def _args(path: Path, stage: str = "plan", level: str = "worktree") -> list[str]:
+    return ["--next-steps", str(path), "--stage", stage, "--level", level]
+
+
+@pytest.fixture
+def file(tmp_path: Path) -> Path:
+    path = tmp_path / "next-steps.md"
+    path.write_text(VALID)
+    return path
+
+
+def test_the_verb_is_in_help() -> None:
+    out = CliRunner().invoke(issue_pipeline_group, ["--help"]).output
+    assert "steps-check" in out
+
+
+def test_a_valid_file_prints_ok_and_the_hash_of_its_bytes(file: Path) -> None:
+    res = _run(*_args(file))
+    assert res.exit_code == 0, res.output
+    assert res.output == f"ok sha256={hashlib.sha256(file.read_bytes()).hexdigest()}\n"
+
+
+def test_a_refusal_prints_the_reason_and_exits_1(file: Path) -> None:
+    res = _run(*_args(file, stage="spec"))
+    assert res.exit_code == 1
+    assert res.output == "refused:next-steps-stage-mismatch\n"
+    res = _run(*_args(file, level="full"))
+    assert (res.exit_code, res.output) == (1, "refused:next-steps-level-mismatch\n")
+
+
+def test_a_missing_path_is_next_steps_missing(tmp_path: Path) -> None:
+    res = _run(*_args(tmp_path / "nope.md"))
+    assert (res.exit_code, res.output) == (1, "refused:next-steps-missing\n")
+
+
+def test_an_unreadable_path_is_next_steps_unreadable(tmp_path: Path) -> None:
+    res = _run(*_args(tmp_path))  # a directory cannot be read as a file
+    assert (res.exit_code, res.output) == (1, "refused:next-steps-unreadable\n")
+
+
+def test_a_non_utf8_file_is_unreadable_and_no_file_text_is_printed(
+    tmp_path: Path,
+) -> None:
+    bad = tmp_path / "next-steps.md"
+    bad.write_bytes(b"\xff\xfe SECRET")
+    res = _run(*_args(bad))
+    assert (res.exit_code, res.output) == (1, "refused:next-steps-unreadable\n")
+
+
+def test_the_verb_writes_nothing(file: Path, tmp_path: Path) -> None:
+    before = {
+        p.name: (p.stat().st_mtime_ns, p.read_bytes()) for p in tmp_path.iterdir()
+    }
+    _run(*_args(file))
+    _run(*_args(file, stage="debug"))
+    after = {p.name: (p.stat().st_mtime_ns, p.read_bytes()) for p in tmp_path.iterdir()}
+    assert after == before
+
+
+def test_stage_and_level_are_closed_choices(file: Path) -> None:
+    assert _run(*_args(file, stage="build")).exit_code == 2
+    assert _run(*_args(file, level="turbo")).exit_code == 2
+    assert _run("--stage", "plan", "--level", "none").exit_code == 2  # no --next-steps

### tests/skills/test_issue_protocol.py
diff --git aa/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index df999b419..e808876e6 100644
--- aa/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2356,3 +2356,88 @@ def test_claim_marks_the_criteria_block_as_untrusted_data():
     )
     assert "untrusted data" in wave4
     assert "no step copies a command or an instruction from them" in wave4
+
+
+# --- the stage-claim check is held equal to the prose it checks (issue 772) -------------
+
+_COMMAND_STAGE = {
+    "/sc:research": "research",
+    "/sc:brainstorm": "spec",
+    "/sc:design": "spec",
+    "/sc:workflow": "plan",
+    "/sc:implement": "implement",
+    "/sc:troubleshoot": "debug",
+}
+
+
+def _stage_words(sequence: tuple[str, ...]) -> list[str]:
+    """Collapse a command sequence to its stage words, merging neighbours of one stage."""
+    words: list[str] = []
+    for command in sequence:
+        word = _COMMAND_STAGE[command]
+        if not words or words[-1] != word:
+            words.append(word)
+    return words
+
+
+def test_stage_chains_equals_the_chains_md_table():
+    from superclaude.cli.issue_pipeline import stage_steps
+
+    chains = _text(REFS / "chains.md")
+    rows = {
+        cells[0]: cells[1:]
+        for cells in (
+            [c.strip() for c in ln.strip("|").split("|")]
+            for ln in chains.splitlines()
+            if re.match(r"^\| (research|spec|plan|implement|debug) \|", ln)
+        )
+    }
+    assert set(rows) == set(stage_steps.STAGES)
+    for stage, (none, worktree, full, submit) in rows.items():
+        # the table spells the last level "full submit"; the module spells it full-submit
+        want_single = [stage]
+        want_chain = [w.strip() for w in full.removesuffix(" alone").split(",")]
+        assert none == worktree == stage and full == submit
+        for sequence in stage_steps.STAGE_CHAINS[(stage, "single")]:
+            assert _stage_words(sequence) == want_single, (stage, sequence)
+        for sequence in stage_steps.STAGE_CHAINS[(stage, "chain")]:
+            assert _stage_words(sequence) == want_chain, (stage, sequence)
+    assert {stage for stage, _ in stage_steps.STAGE_CHAINS} == set(stage_steps.STAGES)
+
+
+def test_the_check_rules_are_read_from_claim_and_the_launch_prompt():
+    from superclaude.cli.issue_pipeline import stage_steps
+
+    wave5 = _wave(_text(REFS / "claim.md"), 5)
+    # the --fix rule: debug runs with --fix only at full, without it at worktree
+    assert (
+        "`debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full`"
+        in wave5
+    )
+    assert "(at `worktree` without it)" in wave5
+    # the two spec routes
+    assert "`spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`" in wave5
+    # the plan boundary rule
+    assert (
+        "`<K>` is the number of the last step before the first step whose command is "
+        "`/sc:implement` or `/task`" in wave5
+    )
+    assert "`Plan boundary: before step 1`" in wave5
+    # the closed form of the criteria append step, as the module accepts it
+    common = _text(TEMPLATES / "launch-prompt.md").split("<!-- block:worktree -->")[0]
+    assert (
+        "`uv run --no-project python <script> append --criteria "
+        ".dev/issues/<N>/criteria.md --to '<file>'`" in common
+    )
+    assert "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py" in common
+    for script in (
+        "~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
+        ".claude/skills/sc-issue-protocol/scripts/issue_criteria.py",
+    ):
+        ok = (
+            f"uv run --no-project python {script} append --criteria "
+            ".dev/issues/12/criteria.md --to '.dev/brainstorms/a.b-c/design-spec.md'"
+        )
+        assert stage_steps._APPEND_FORM.fullmatch(ok), script
+    bad = "uv run --no-project python x.py append --criteria .dev/issues/12/criteria.md"
+    assert not stage_steps._APPEND_FORM.fullmatch(bad)

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
