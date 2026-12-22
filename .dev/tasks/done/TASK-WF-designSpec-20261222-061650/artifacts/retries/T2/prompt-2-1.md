b51dc590f6ab2886c5d5f5b79f91107b10d1f894
Review one task for spec compliance.

Task brief: ## Task 2: Test a merge seen at the exit, closed, unreadable and resumed runs

Depends on: Task 1

In `tests/pr_submit/test_merge_guard_scenarios.py` extend the `Guarded` driver (its `read` and `live_read` helpers, about lines 132-149) with an exit-report helper that applies `merged_read` to the one live read every exit makes and keeps the first successful merged read for the report of that one run. Write scenario tests: a pull request merged inside the post-ready window halts once with `terminal_halted` reason `pr_not_open`, writes no push event and no ready call after it, and `merged_read` is true on the exit read; a `CLOSED` pull request, a failed live read and an `OPEN` pull request whose branch is gone (`open_check()` false) all give false (extend `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push`, about line 2829, with the merged assertion); a resume over a log that already holds the merged halt reports again, writes no push event and no draft or ready call; a successful `MERGED` read followed by a failed final read still reports the merge and the last-read failure with zero pushes; an `OPEN` read followed by a `MERGED` read gives false then true. In `tests/pr_submit/test_pr_open_check.py` add a fence test that `pr_open_ok("MERGED", ...)` and `pr_open_ok("OPEN", branch, "")` stay False.

Covers: REQ-1593003, REQ-1593004, REQ-1593006, REQ-1593009

Acceptance criteria:
- (T2.AC1) A merged pull request ends the run with exactly one `terminal_halted` record with reason `pr_not_open` and no push after it, so remediation pushes still stop once the pull request is not open and the local fix commit stays named in the halt report (existing tests `test_guard_closed_merged_or_moved_head_forbids_mutation` and `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push` still pass).
- (T2.AC2) Open, closed-without-merge, unreadable and missing-branch cases give a false merged result and send no merge alert; the first merged read of a run survives a failed last read; a resume repeats only the report line (repeated polls and resume do not duplicate an alert).
- (T2.AC3) The scenario tests use the existing `fake_gh` fixture and make no real merge, close, release or removal (a replay with stubbed external calls).
- (T2.AC4) `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py tests/pr_submit/test_pr_open_check.py -q` passes.
Global constraints: - Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.
Start sha: b51dc590f6ab2886c5d5f5b79f91107b10d1f894
Diff against the start snapshot: diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index cec979111..89e21165e 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -91,6 +91,8 @@ class Guarded:
         self.transitions = 0
         self.auto_merge = False  # whether the fake PR has auto-merge armed
         self.sleeps = []  # backoff delays the driver would have slept, in seconds
+        self.merge_seen = None  # the first merge_seen line of this run (issue 1593)
+        self.last_exit_read = None  # the read of the latest exit report
         self.sync(is_draft=is_draft)  # every run starts from its own fake PR
         self.mark = len(gh.calls())
 
@@ -326,6 +328,20 @@ class Guarded:
         )
         return False
 
+    def exit_report(self):
+        """The exit's one live read feeds ``merged_read`` (issue 1593).
+
+        Returns the ``merge_seen`` line when a successful read of this run showed a merge, else
+        ``None``. The first merged read is kept for the report of this one run, so a later failed
+        read does not erase it; the later read stays in ``last_exit_read``. It is a plain read: no
+        event, no push, no draft or ready call.
+        """
+        read = self.read()
+        self.last_exit_read = read
+        if self.merge_seen is None and mg.merged_read(read):
+            self.merge_seen = f"merge_seen: pr={PR} repo={REPO} state=MERGED"
+        return self.merge_seen
+
     def push_start(self, cycle, target=TARGET):
         self.append("push_decision", cycle_id=cycle)
         key = push_idempotency_key(self.run_id, cycle, HEAD, BRANCH)
@@ -2843,6 +2859,10 @@ def test_a_merged_pr_with_a_deleted_branch_halts_before_the_push(
     assert not PUSH_EVENTS & set(run.types())
     if mode == mg.GuardMode.OFF:
         assert run.script_calls == []  # the check never goes through the guard script
+    # Issue 1593: a verified MERGED read at the exit is reported as a merge; the halt is not.
+    assert run.exit_report() == MERGE_SEEN
+    assert mg.merged_read(run.last_exit_read) is True
+    assert [h["reason"] for h in run.of_type("terminal_halted")] == ["pr_not_open"]
 
 
 @pytest.mark.parametrize("mode", GUARD_MODES)
@@ -2908,3 +2928,88 @@ def test_a_crash_redrive_whose_pr_merged_after_push_start_halts(
         "MERGED",
         False,
     )
+
+
+# --- The exit report names a merge only on a verified read (issue 1593) -----------
+
+MERGE_SEEN = f"merge_seen: pr={PR} repo={REPO} state=MERGED"
+
+
+def _merge(run, state="MERGED"):
+    """The owner merges (or closes) the pull request: the fake PR changes state."""
+    run.state = state
+    run.sync()
+
+
+def test_a_pr_merged_in_the_post_ready_window_halts_once_and_the_exit_reports_it(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    run.final_release()
+    assert run.exit_report() is None  # still open: no alert
+    _merge(run)
+    before = mutations(run)
+    d = run.post_ready("clean")
+    assert (d.action, d.reason) == (A.HALT_PR_NOT_OPEN, "pr_not_open")
+    assert [h["reason"] for h in run.of_type("terminal_halted")] == ["pr_not_open"]
+    assert mutations(run) == before  # no ready call and no re-draft after the halt
+    assert not PUSH_EVENTS & set(run.types())
+    assert run.exit_report() == MERGE_SEEN
+    assert mg.merged_read(run.last_exit_read) is True
+
+
+def test_a_closed_unreadable_or_branchless_open_pr_never_gets_a_merge_report(
+    fake_gh, tmp_path
+):
+    closed = Guarded(tmp_path, fake_gh, name="closed", state="CLOSED")
+    assert closed.exit_report() is None
+    assert closed.last_exit_read.state == "CLOSED"
+    fake_gh.configure()
+    unreadable = Guarded(tmp_path, fake_gh, name="unreadable")
+    fake_gh.flag("fail_view")
+    assert unreadable.exit_report() is None
+    assert unreadable.last_exit_read.ok is False
+    fake_gh.flag("fail_view", False)
+    # An open PR whose head branch is gone halts the open check but is no merge either.
+    branchless = Guarded(tmp_path, fake_gh, name="branchless", branch_present=False)
+    assert branchless.open_check() is False
+    assert branchless.exit_report() is None
+    for run in (closed, unreadable, branchless):
+        assert not PUSH_EVENTS & set(run.types())
+        assert run.ready_calls() == []
+
+
+def test_the_first_merged_read_survives_a_failed_last_read(fake_gh, tmp_path):
+    run = Guarded(tmp_path, fake_gh, state="MERGED")
+    assert run.exit_report() == MERGE_SEEN
+    fake_gh.flag("fail_view")
+    assert run.exit_report() == MERGE_SEEN  # kept for the report of this one run
+    assert run.last_exit_read.ok is False  # the failed last read is reported apart
+    fake_gh.flag("fail_view", False)
+    assert not PUSH_EVENTS & set(run.types())
+
+
+def test_an_open_read_then_a_merged_read_reports_false_then_true(fake_gh, tmp_path):
+    run = Guarded(tmp_path, fake_gh)
+    assert run.exit_report() is None
+    assert mg.merged_read(run.last_exit_read) is False
+    _merge(run)
+    assert run.exit_report() == MERGE_SEEN
+    assert mg.merged_read(run.last_exit_read) is True
+
+
+def test_a_resume_over_a_merged_halt_reports_again_and_changes_nothing(
+    fake_gh, tmp_path
+):
+    run = created(tmp_path, fake_gh)
+    run.final_release()
+    _merge(run)
+    run.post_ready("clean")
+    logged = run.types()
+    resumed = Guarded(tmp_path, fake_gh, name="run", state="MERGED")
+    # Nothing survives a resume: the exit reads again and reports the merge once more.
+    assert resumed.exit_report() == MERGE_SEEN
+    assert resumed.types() == logged  # the report writes no event
+    assert [c for c in resumed.calls() if c.startswith("pr ready")] == []
+    assert not PUSH_EVENTS & set(resumed.types())
+    assert [h["reason"] for h in resumed.of_type("terminal_halted")] == ["pr_not_open"]
diff --git a/tests/pr_submit/test_pr_open_check.py b/tests/pr_submit/test_pr_open_check.py
index 74a70b7a0..dfc64c718 100644
--- a/tests/pr_submit/test_pr_open_check.py
+++ b/tests/pr_submit/test_pr_open_check.py
@@ -121,6 +121,14 @@ def test_step_10a_is_unchanged_and_the_file_adds_no_forbidden_git_use():
     assert not re.search(r"\bgit\s+stash\b", text)
 
 
+def test_the_push_check_still_refuses_a_merged_pr_and_a_missing_branch():
+    # Issue 1593: the exit report names a merge with merged_read; this check is unchanged.
+    refs = f"{'a' * 40}\trefs/heads/pr\n"
+    assert pr_open_ok("MERGED", "pr", refs) is False
+    assert pr_open_ok("OPEN", "pr", "") is False
+    assert pr_open_ok("OPEN", "pr", refs) is True
+
+
 # --- Replay of the written protocol against a real local origin ------------------
 # Only temporary bare repositories: no network, no push to a real remote, no real PR.
 # The state read is a stub value, because it comes from the pull request, not from git.


Codegraph context
index_state: fresh
checked_at: 2026-12-22T06:23:09Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1593
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1593
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol of src/ was changed by this task; the test driver Guarded gained exit_report, merge_seen and last_exit_read, which no other test file imports.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index db0e6ec1b..89e21165e 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -2859,6 +2859,10 @@ def test_a_merged_pr_with_a_deleted_branch_halts_before_the_push(
     assert not PUSH_EVENTS & set(run.types())
     if mode == mg.GuardMode.OFF:
         assert run.script_calls == []  # the check never goes through the guard script
+    # Issue 1593: a verified MERGED read at the exit is reported as a merge; the halt is not.
+    assert run.exit_report() == MERGE_SEEN
+    assert mg.merged_read(run.last_exit_read) is True
+    assert [h["reason"] for h in run.of_type("terminal_halted")] == ["pr_not_open"]
 
 
 @pytest.mark.parametrize("mode", GUARD_MODES)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_merge_guard_scenarios.py:2845 anchor="extend `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push`, about line 2829, with the merged assertion" chk=n,n,n,y family=task-instruction-extend-existing-test fix=add `assert run.exit_report() == MERGE_SEEN` and `assert mg.merged_read(run.last_exit_read) is True` to the existing test after the push-event assertion, for the MERGED state with a deleted branch, in both parametrised modes covers="extend `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push`, about line 2829, with the merged assertion" first=start origin=inherited: the task asked for this existing test to be extended with the merged assertion; the diff adds a separate test that uses an OPEN pull request with the branch gone, so the case that really occurs (MERGED with its branch deleted) never checks that the exit read gives a true merged result.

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
