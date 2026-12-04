5045c24676c18ead97d3e615f225fe0f703bac73
Review one task for spec compliance.

Task brief: ## Task 10: Test the launch check further

Depends on: Task 8, Task 9

In `tests/skills/test_issue_orca_worktree.py` (requirements TR-07 launch part, TR-08, TR-09, TR-29 launch part, TR-30 launch part; `./source.md` section 8; the launch tests live in this file, not in `tests/skills/test_launch_prompt_handoff.py`, a Necessary deviation recorded in `./artifacts/requirements-coverage.md`) add tests with the stub of Task 9 in real mode:

- The source passes but the worktree copy adds `/sc:workflow` before brainstorm, and `launch` fails (TR-09, a stale or edited copy).
- A missing `superclaude` command (use `FakeOrca.path_without("superclaude")`) fails with `route floor: not checked`.
- A worktree with a rendered stage block in its launch prompt passes whatever the chain is (TR-30).
- The stub's logged argv holds the three worktree paths and `--json`.
- `--submit` and the level do not change the decision.
- A worktree `next-steps.md` with a `/sc:design` step without `--output`, and one without the append, for a feature medium summary, each make `launch` fail with `W-LAUNCH-FAILED` and a detail naming `design-output-missing` and `design-append-missing` (TR-29 launch part).
- Parity (TR-07): the same three held files give `held` at the verb, at `handoff-create` and at `launch`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py` passes, including every pre-existing launch test.
- Each new refusal test asserts that no launch call and no pending record exist afterwards (reuse the file's `no_launch_happened` helper).

AC ids (source order):
T10.AC1: `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_l2_install.py` passes, including every pre-existing launch test.
T10.AC2: Each new refusal test asserts that no launch call and no pending record exist afterwards (reuse the file's `no_launch_happened` helper).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 5045c24676c18ead97d3e615f225fe0f703bac73
Diff against the start snapshot: diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index b1505d6ab..10e8bdf09 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -3254,3 +3254,134 @@ def test_route_floor_pass_leaves_the_launch_as_before(
     assert len(argv) == 11 and PROMPT_RE.match(argv[9])
     assert "launch" in read_record(issue_dir)
     assert len(fake_orca.superclaude_calls()) == 1
+
+
+def refused_by_the_floor(fake: FakeOrca, source: Path, data: dict, word: str) -> None:
+    assert data["status"] == "failed" and data["warning"] == "W-LAUNCH-FAILED"
+    assert f"route floor: {word}" in data["detail"]
+    assert data["hand_command"] is None
+    assert no_launch_happened(fake, source)
+
+
+def test_route_floor_a_stale_worktree_copy_is_judged_not_the_source(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    held = ROWS["Feature, complex"]
+    # the source holds a held chain, the worktree copy adds /sc:workflow before the brainstorm
+    (issue_dir / "next-steps.md").write_text(held)
+    (issue_dir / "issue-summary.md").write_text(FLOOR_SUMMARY)
+    shifted = re.sub(r"^(\d+)\.", lambda m: f"{int(m[1]) + 1}.", held, flags=re.M)
+    floor_files(wt, "1. `/sc:workflow x --depth standard`\n" + shifted)
+    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    refused_by_the_floor(fake_orca, issue_dir, data, "order")
+
+
+def test_route_floor_a_missing_superclaude_command_is_not_checked(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    floor_files(wt, ROWS["Feature, complex"])
+    path = fake_orca.path_without("superclaude")
+    data = run_launch(fake_orca, git_repo, issue_dir, PATH=path, **REAL_FLOOR)
+    refused_by_the_floor(fake_orca, issue_dir, data, "not checked")
+    assert fake_orca.superclaude_calls() == []
+
+
+def test_route_floor_a_rendered_stage_block_passes_whatever_the_chain_is(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    prompt = "Launch prompt\nStage: spec. Write the design only.\nLevel: worktree\n"
+    (issue_dir / "launch-prompt.md").write_text(prompt)
+    (wt / ".dev/issues/302/launch-prompt.md").write_text(prompt)
+    floor_files(wt, FLOOR_BAD_STEPS)
+    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    assert data["status"] == "launched"
+    assert len(launch_calls(fake_orca)) == 1
+
+
+def test_route_floor_the_stub_is_called_with_the_three_worktree_copies(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    run_launch(fake_orca, git_repo, issue_dir)  # the default stub: exit 0
+    folder = wt / ".dev/issues/302"
+    assert fake_orca.superclaude_calls() == [
+        [
+            "issue-pipeline", "route-floor", "check", "--json",
+            "--summary", str(folder / "issue-summary.md"),
+            "--next-steps", str(folder / "next-steps.md"),
+            "--launch-prompt", str(folder / "launch-prompt.md"),
+        ]
+    ]  # fmt: skip
+
+
+@pytest.mark.parametrize(
+    ("level", "submit"), [("worktree", False), ("full", False), ("full", True)]
+)
+def test_route_floor_the_level_and_submit_do_not_change_the_decision(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, level: str, submit: bool
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    floor_files(wt, FLOOR_BAD_STEPS)
+    data = run_launch(
+        fake_orca, git_repo, issue_dir, level, submit=submit, **REAL_FLOOR
+    )
+    refused_by_the_floor(fake_orca, issue_dir, data, "missing-brainstorm")
+
+
+@pytest.mark.parametrize(
+    ("change", "word"),
+    [
+        (lambda t: t.replace(" --output <brainstorm dir>/design-spec.md", ""),
+         "design-output-missing"),
+        (lambda t: "\n".join(x for x in t.split("\n") if not x.startswith("3. ")),
+         "design-append-missing"),
+    ],
+)  # fmt: skip
+def test_route_floor_a_design_step_without_output_or_append_is_refused(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, change, word: str
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    medium = ROWS["Feature, medium"]
+    assert change(medium) != medium
+    summary = "- Type: feature\n- Complexity: medium (rubric: `refs/claim.md`)\n"
+    floor_files(wt, change(medium), summary)
+    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    refused_by_the_floor(fake_orca, issue_dir, data, word)
+
+
+def test_route_floor_the_verb_handoff_create_and_launch_agree_on_a_held_chain(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
+) -> None:
+    from click.testing import CliRunner
+
+    from superclaude.cli.main import main
+
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    floor_files(wt, ROWS["Feature, complex"])
+    folder = wt / ".dev/issues/302"
+    files = [
+        folder / n for n in ("issue-summary.md", "next-steps.md", "launch-prompt.md")
+    ]
+    verb = CliRunner().invoke(
+        main,
+        ["issue-pipeline", "route-floor", "check", "--summary", str(files[0]),
+         "--next-steps", str(files[1]), "--launch-prompt", str(files[2])],
+    )  # fmt: skip
+    assert verb.exit_code == 0 and verb.output.splitlines()[0] == "route floor: held"
+    handoff_dir = tmp_path / "302"
+    handoff_dir.mkdir()
+    created = CliRunner().invoke(
+        main,
+        ["issue-pipeline", "handoff-create", str(handoff_dir), "--issue", "302",
+         "--repo", "IronbellyOrg/IronClaude", "--level", "worktree", "--outcome", "ready",
+         "--path", str(wt), "--branch", "ironbelly/issue-302",
+         "--claim-started-at", "2026-12-01T00:00:00Z",
+         "--launch-prompt", str(files[2]), "--next-steps", str(files[1]),
+         "--issue-summary", str(files[0])],
+    )  # fmt: skip
+    assert created.exit_code == 0, created.output
+    data = run_launch(fake_orca, git_repo, issue_dir, **REAL_FLOOR)
+    assert data["status"] == "launched"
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
