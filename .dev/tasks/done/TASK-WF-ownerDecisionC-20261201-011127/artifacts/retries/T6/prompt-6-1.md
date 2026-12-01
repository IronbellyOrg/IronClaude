1727a69c358b5e4171cee347efe2a5f5063e405c
Review one task for spec compliance.

Task brief: ## Task 6: Test that the file exists before the agent starts, that it stays untracked, and that nothing else broke

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, after the tests of Task 5, add:
- A launch-order test: build the scene with `launch_scene` (line 1345; it makes a real worktree, its `worktree.json` record, the executable guard and the user `settings.json`), let `fake_orca.respond("worktree-list", ...)` list that worktree and run the `worktree` step with `run_wt` (the step then reuses it and writes the settings file), then call `run_launch` (line 1383) after giving the fake `agent-launch` response the extra `"effect"` of running `test -f <worktree>/.claude/settings.local.json` (the same `"effect"` mechanism `tab_scene` uses with its `copied` effect, documented at line 36 of the file), so the launch only succeeds when the file was already there; assert that the launch result is a success and, with `launch_calls` (line 1401) and `orca_calls`, that the `worktree` step itself made no `agent launch` call.
- A warning-order test: in the script text, `W-WORKER-SETTINGS-FAILED` sits after `W-WORKTREE-COPY-FAILED` and before `W-ORIGIN-BASE-STALE` in `WARNING_ORDER`.
- A both-warnings test: a copy that ends with the "not copied as is" note (a tracked file under the issue folder in the worktree whose content differs from the source copy; that note path does not return before the writer) together with a refused settings file (invalid JSON) prints `warning` as `W-WORKTREE-COPY-FAILED` (the earlier code in `WARNING_ORDER`, with status unchanged because that note does not fail the step) and has `also W-WORKER-SETTINGS-FAILED:` followed by the reason in `detail`, the format `Outcome.as_dict` (line 276) uses for a second code.
- A copy-failure test: when the copy fails with errors, no `.claude/settings.local.json` exists in the worktree.
- An untracked-file test: run `git check-ignore -q -- .claude/settings.local.json` with the repository root as the working directory and assert exit status 0; skip the test when the directory is not a git checkout. This guards the rule at `.gitignore` line 127 against a later edit.
- A preflight-compatibility test: after the `worktree` step wrote the file, `enforcement_preflight` reports no problem naming `settings.local.json`, shown through the healthy launch of the first test above.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -v` passes in full.
- The consumer tests that load the changed script or the changed documents are run once and their results recorded in `./artifacts/t6-consumer-test-results.md`: `uv run pytest tests/skills/test_issue_l2_install.py tests/hooks/test_launch_level_pre_push.py tests/hooks/test_launch_level_guard_worker.py tests/commands/test_issue_command.py tests/issue_pipeline/test_brief.py tests/skills/test_issue_worker_agents.py tests/skills/test_issue_t1_fallback.py tests/issue_watch/test_marker_contract.py -v`. A failure that also occurs on `origin/integration` without this change is noted there and not fixed by this plan; a failure that appears only with this change is fixed before the end.
- The launch-order test fails when the call added in Task 2 is moved after the launch or removed.
- No test in the two files of Tasks 5 and 6 is edited except by appending, so the diff of those files shows added lines only.
Global constraints: 
- Plan only until a person approves it: `/sc:implement` runs only after the coordinator relays the owner's approval of this plan's hash; nothing here is committed, pushed or posted, and no pull request is opened by the plan.
- Edit only the files a task names. Never edit `~/.claude/settings.json`, the installed `~/.claude/WORKER-CONTRACT.md` (the contract source is `src/superclaude/core/WORKER-CONTRACT.md`; `superclaude install` carries it to `~/.claude`) or `src/superclaude/skills/ccsession-tag/ccsession-orca`. Task 2 proves this with a checksum taken before and after the change.
- The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; the planner confirmed that rule with `git check-ignore` when the plan was written, and the executor does not re-run it (Task 6 pins it inside pytest). It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
- Decision for the approver (consumer unknown): the "stays untracked" guarantee rests on this repository's `.gitignore` rule above, and the worktree step is written for the origin repository of a claim, which is this repository. In another repository without that rule the file would be untracked but not ignored; this plan does not add an ignore check to the writer, because every existing happy-path test builds a fixture repository without that rule and would then print a warning. Task 6 pins the rule in this repository instead.
- Keep the contract rule "send nothing when unsure" for person sessions and for any worker that still shows text in its input box: no line of `src/superclaude/core/WORKER-CONTRACT.md` is removed or reworded by this plan, and the lines holding the input veto and the idle, empty prompt gates stay byte-identical.
- Overlap with issue 949 (open, plan approved; per the source it also edits `orca_worktree.py` in its Tasks 10 to 12, the `enforce` subcommand and Wave 8): the order is that this change goes after 949's pull request or lands in separate code that touches none of 949's lines. Here the new code is one new function placed next to `write_record`, one added call inside `finish()`, one new entry in `WARNING_ORDER`, and appended tests and docs; `cmd_launch`, `enforcement_preflight`, `read_settings` and `install_l2` are not touched. When the first version of this plan was written, `git log origin/integration..ironbelly/issue-949` was empty and 949's plan was not readable from this worktree, so the line ranges 949 will edit are UNVERIFIED; Task 1's start condition therefore asks for evidence from 949's branch before any edit. Whoever lands second rebases on `origin/integration` and re-runs the test files named in Tasks 5 and 6.
- Workers already running when this change ships (issues 468, 942, 949 and 950) keep Claude Code's prompt suggestions until they are restarted: the file is read when a session starts, and the writer does not touch a running session. A worker started in a worktree that the worktree step did not prepare is not covered either.
- Facts from the official documentation (read by the coordinator on 2026-11-30, quoted in `./source.md`): `promptSuggestionEnabled` is a settings key allowed in user, project, local and managed files; `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false` takes precedence over it, with off values `0`, `false`, `no`, `off` in any casing. NOT verified: whether one switch removes both the startup example and the next-prompt suggestion, the setting's default and complete allowed values, and whether a value in the settings `env` block is read before the suggestion feature starts. The plan writes the boolean `false` for the setting and the string `"false"` for the environment entry (settings `env` values are strings; this type choice is UNVERIFIED), and no document written by this plan states the result as established: the contract bullet says the file is intended to switch suggestions off, until the live check in Task 7 has been run.
- Decisions recorded by the planner, for the approver to accept or change: a failed or refused settings write is a warning (`W-WORKER-SETTINGS-FAILED`) and never changes the worktree `status`, matching the rule that every worktree-step failure is a warning (`src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 7); the contract gets one bullet that states the coverage limit and does not require a coordinator to prepare other worktrees, because no step exists that prepares a worktree without an issue number and claim folder; an existing invalid or unsafe settings file is never rewritten.
- Not in scope: the technical reference and design documents that restate the worktree warning codes (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 547, 1411 and 1621, and `docs/designs/sc-issue-claim-pipeline-flag.md` line 287) are not pinned by tests and are a follow-up; a new subcommand that prepares worktrees made by other paths is not built; the definition of "empty prompt" proposed by the earlier troubleshoot report for issue 942 is a separate change.
- The live check in Task 7 needs a disposable Claude Code session and `orca terminal read`, which the launch-level guard forbids an executor session from running; Task 7 therefore writes the procedure and a person or an authorized coordinator runs it. Whether `orca agent launch` accepts a launch without `--prompt` is UNVERIFIED; Task 7 names the fallback.
Start sha: 1727a69c358b5e4171cee347efe2a5f5063e405c
Diff against the start snapshot: diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index de99bdcc4..cb623cc2b 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -2934,3 +2934,90 @@ def test_ws_the_file_is_written_when_the_record_is_reused_after_a_list_failure(
     data = run_wt(fake_orca, git_repo, issue_dir)
     assert data["match_key"] == "record" and data["warning"] == "W-ORCA-LIST-FAILED"
     assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED
+
+
+def test_ws_the_file_exists_before_the_agent_starts_and_the_launch_accepts_it(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    fake_orca.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "reused" and data["warning"] is None
+    assert launch_calls(fake_orca) == []  # the worktree step starts no agent
+    # The fake agent launch runs `test -f` first, so it succeeds only when the
+    # file was already there; the IR-4 preflight reads the same file.
+    fake_orca.respond(
+        "agent-launch",
+        {"stdout": LAUNCH_OK, "effect": ["test", "-f", str(wt / WS_FILE)]},
+    )
+    launched = run_launch(fake_orca, git_repo, issue_dir)
+    assert launched["status"] == "launched", launched
+    assert "settings.local.json" not in (launched["detail"] or "")
+    assert len(launch_calls(fake_orca)) == 1
+
+
+def test_ws_the_launch_fails_when_the_file_was_not_written_before_it(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = launch_scene(fake_orca, git_repo, issue_dir)
+    fake_orca.respond(
+        "agent-launch",
+        {"stdout": LAUNCH_OK, "effect": ["test", "-f", str(wt / WS_FILE)]},
+    )
+    assert run_launch(fake_orca, git_repo, issue_dir)["status"] != "launched"
+
+
+def test_ws_warning_code_is_ordered_after_copy_failed_and_before_base_stale() -> None:
+    text = SCRIPT.read_text(encoding="utf-8")
+    block = text.split("WARNING_ORDER = [", 1)[1].split("]", 1)[0]
+    codes = re.findall(r'"(W-[A-Z0-9-]+)"', block)
+    assert codes.index("W-WORKER-SETTINGS-FAILED") == (
+        codes.index("W-WORKTREE-COPY-FAILED") + 1
+    )
+    assert codes.index("W-WORKER-SETTINGS-FAILED") + 1 == codes.index(
+        "W-ORIGIN-BASE-STALE"
+    )
+
+
+def test_ws_a_copy_note_and_a_settings_refusal_are_reported_together(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    dest = wt / ".dev/issues/302"
+    dest.mkdir(parents=True)
+    (dest / "next-steps.md").write_text("tracked on the branch\n")
+    git(wt, "add", ".dev/issues/302/next-steps.md")
+    git(wt, "commit", "-m", "track next-steps")
+    ws_write(wt, "{not json")
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "reused"
+    assert data["warning"] == "W-WORKTREE-COPY-FAILED"
+    assert "also W-WORKER-SETTINGS-FAILED:" in data["detail"]
+    assert "next-steps.md" in data["detail"]
+
+
+def test_ws_a_failed_copy_writes_no_settings_file(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    (wt / ".dev/issues/302").mkdir(parents=True)
+    (wt / ".dev/issues/302/analysis").write_text("a file where a directory belongs\n")
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "failed" and data["warning"] == "W-WORKTREE-COPY-FAILED"
+    assert not (wt / ".claude").exists()
+
+
+def test_ws_this_repository_ignores_the_settings_file() -> None:
+    inside = subprocess.run(
+        ["git", "-C", str(REPO_ROOT), "rev-parse", "--is-inside-work-tree"],
+        capture_output=True,
+        text=True,
+        check=False,
+    )
+    if inside.returncode != 0:
+        pytest.skip("not a git checkout")
+    ignored = subprocess.run(
+        ["git", "-C", str(REPO_ROOT), "check-ignore", "-q", "--", WS_FILE],
+        check=False,
+    )
+    assert ignored.returncode == 0, f"{WS_FILE} is no longer gitignored"


Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-942
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-942
call codegraph only when index_state: fresh, never to widen scope
Orchestrator evidence (not part of the diff): the three plan test files pass together (1243 passed); the eight consumer test files pass (614 passed, 3 skipped); the results are in ./artifacts/t6-consumer-test-results.md (package artifacts; that file is an AC target you may Read at /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/tasks/to-do/TASK-WF-ownerDecisionC-20261201-011127/artifacts/t6-consumer-test-results.md). Mutation check (finish() call replaced by a constant, since reverted): test_ws_the_file_exists_before_the_agent_starts_and_the_launch_accepts_it and test_ws_a_copy_note_and_a_settings_refusal_are_reported_together failed as intended. git diff shows no removed line in the test file.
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
