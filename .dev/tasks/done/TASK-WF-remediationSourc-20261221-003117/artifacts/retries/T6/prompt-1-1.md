9ca1821b188c77dc0164390c5c3127be8319eb6c
Review one task for spec compliance.

Task brief: T6 "Add the open check step to the scenario driver and its scenario tests" (Depends on Task 1). Edit tests/pr_submit/test_merge_guard_scenarios.py: give Guarded.__init__ (lines 58-70) a branch_present keyword (default True) and add a method open_check that does not read self.active, reads the state through the fake gh (pr view with the json state field, state None on a nonzero exit), builds the printed branch line from HEAD and BRANCH when branch_present is true, and on pr_open_ok False appends terminal_halted with reason pr_not_open plus pr_state and remote_branch and returns False. Leave pre_push unchanged. Add the scenario tests: a merged pull request with a deleted branch in the DRAFT and OFF guard modes at ordinal 3; the matrix of OPEN with the branch present (passes) and OPEN with the branch absent, CLOSED with the branch present, MERGED with the branch present and CLOSED with the branch absent (all halt) in both modes; a failed state read through the fake gh fail_view flag; and a crash re-drive whose pull request turns MERGED after push_start.
Acceptance criteria:
- T6.AC1: With a MERGED pull request and a deleted branch, in both the DRAFT and OFF modes, pr_head_ok is True, open_check returns False, the only terminal_halted event has reason pr_not_open with pr_state MERGED and remote_branch False, and the run log holds no push_decision, push_initiated or push_completed event; in OFF mode run.script_calls is empty
- T6.AC2: The matrix and failed-read scenarios behave as listed (only OPEN with the branch present passes; a failed state read halts with pr_state None), and the re-drive scenario halts with no push_completed event
- T6.AC3: The existing off-mode tests at lines 884, 892 and 2468-2478 and the whole of tests/pr_submit/test_merge_guard_scenarios.py pass unchanged, and the new tests do not assert an empty fake gh call list
Global constraints: ## Constraints of the plan:
- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.
Start sha: 9ca1821b188c77dc0164390c5c3127be8319eb6c
Diff against the start snapshot:
diff --git a/tests/pr_submit/test_merge_guard_scenarios.py b/tests/pr_submit/test_merge_guard_scenarios.py
index e2c763788..cec979111 100644
--- a/tests/pr_submit/test_merge_guard_scenarios.py
+++ b/tests/pr_submit/test_merge_guard_scenarios.py
@@ -24,5 +24,10 @@ from superclaude.pr_submit import DetectionContract
 from superclaude.pr_submit import merge_guard as mg
 from superclaude.pr_submit.ci import classify_checks
-from superclaude.pr_submit.fsm import push_idempotency_key, transition
+from superclaude.pr_submit.fsm import (
+    pr_head_ok,
+    pr_open_ok,
+    push_idempotency_key,
+    transition,
+)
 from superclaude.pr_submit.models import MonitorState
 from superclaude.pr_submit.recovery import detect_crash_window, resolve_crash_window
@@ -68,6 +73,10 @@ class Guarded:
         reviewers=("augment",),
         timeout=1800,
+        branch_present=True,
     ):
         self.gh = gh
+        self.branch_present = (
+            branch_present  # whether the head branch is still on origin
+        )
         self.mode = mode
         self.ordinal = ordinal
@@ -298,4 +307,24 @@ class Guarded:
         return True
 
+    def open_check(self):
+        """The Wave 6 open check (issue 1153): the PR must be OPEN and its head branch on origin.
+
+        It runs in every guard mode and at every ordinal that reaches the push, so it never
+        reads ``self.active`` and never goes through ``self.script``: the state comes from the
+        fake ``gh`` directly, and the printed branch line is built from HEAD and BRANCH.
+        """
+        view = self.gh.gh("pr", "view", str(PR), "--repo", REPO, "--json", "state")
+        state = json.loads(view.stdout)["state"] if view.returncode == 0 else None
+        refs = f"{HEAD}\trefs/heads/{BRANCH}\n" if self.branch_present else ""
+        if pr_open_ok(state, BRANCH, refs):
+            return True
+        self.append(
+            "terminal_halted",
+            reason="pr_not_open",
+            pr_state=state,
+            remote_branch=bool(refs),
+        )
+        return False
+
     def push_start(self, cycle, target=TARGET):
         self.append("push_decision", cycle_id=cycle)
@@ -2789,2 +2818,93 @@ def test_disposition_replies_are_idempotent_and_leave_a_blocking_thread_open(
     d = run.final_release()
     assert (d.action, d.reason) == (A.HOLD, "threads_blocking")
+
+
+# --- The open check before every remediation push (issue 1153) ------------------
+
+GUARD_MODES = (mg.GuardMode.DRAFT, mg.GuardMode.OFF)
+PUSH_EVENTS = {"push_decision", "push_initiated", "push_completed"}
+
+
+@pytest.mark.parametrize("mode", GUARD_MODES)
+def test_a_merged_pr_with_a_deleted_branch_halts_before_the_push(
+    fake_gh, tmp_path, mode
+):
+    """The head guard alone passes (GitHub still returns the head of a merged PR); the open
+    check halts in the draft and the off mode alike, and writes no push record."""
+    run = Guarded(tmp_path, fake_gh, mode=mode, state="MERGED", branch_present=False)
+    run.edit("fix-1")
+    assert pr_head_ok(BRANCH, HEAD, BRANCH, run.head, False) is True
+    assert run.open_check() is False
+    halts = run.of_type("terminal_halted")
+    assert len(halts) == 1
+    assert halts[0]["reason"] == "pr_not_open"
+    assert halts[0]["pr_state"] == "MERGED"
+    assert halts[0]["remote_branch"] is False
+    assert not PUSH_EVENTS & set(run.types())
+    if mode == mg.GuardMode.OFF:
+        assert run.script_calls == []  # the check never goes through the guard script
+
+
+@pytest.mark.parametrize("mode", GUARD_MODES)
+@pytest.mark.parametrize(
+    "state, branch_present, passes",
+    [
+        ("OPEN", True, True),
+        ("OPEN", False, False),
+        ("CLOSED", True, False),
+        ("MERGED", True, False),
+        ("CLOSED", False, False),
+    ],
+)
+def test_only_an_open_pr_with_its_branch_passes_the_open_check(
+    fake_gh, tmp_path, mode, state, branch_present, passes
+):
+    run = Guarded(
+        tmp_path, fake_gh, mode=mode, state=state, branch_present=branch_present
+    )
+    assert run.open_check() is passes
+    halts = run.of_type("terminal_halted")
+    if passes:
+        assert halts == []
+    else:
+        assert [h["reason"] for h in halts] == ["pr_not_open"]
+        assert halts[0]["pr_state"] == state
+        assert halts[0]["remote_branch"] is branch_present
+    assert not PUSH_EVENTS & set(run.types())
+
+
+@pytest.mark.parametrize("mode", GUARD_MODES)
+def test_a_failed_state_read_halts_the_open_check(fake_gh, tmp_path, mode):
+    run = Guarded(tmp_path, fake_gh, mode=mode)
+    fake_gh.flag("fail_view")
+    assert run.open_check() is False
+    halt = run.of_type("terminal_halted")[0]
+    assert halt["reason"] == "pr_not_open"
+    assert halt["pr_state"] is None
+    assert halt["remote_branch"] is True
+    fake_gh.flag("fail_view", False)
+    assert run.open_check() is True  # the same PR passes once it can be read
+    assert len(run.of_type("terminal_halted")) == 1
+
+
+@pytest.mark.parametrize("mode", GUARD_MODES)
+def test_a_crash_redrive_whose_pr_merged_after_push_start_halts(
+    fake_gh, tmp_path, mode
+):
+    """Branch B: the push never landed, the PR was merged and its branch deleted since."""
+    run = Guarded(tmp_path, fake_gh, mode=mode)
+    run.edit("fix-1")
+    run.push_start("fix-1")  # push_initiated is on disk and nothing landed
+    run.state = "MERGED"
+    run.branch_present = False
+    run.sync()
+    branch, _dangling = run.resume_dangling_push(remote_reachable=False)
+    assert branch == "not_landed"  # the push would be re-driven
+    assert run.open_check() is False
+    assert "push_completed" not in run.types()
+    halt = run.of_type("terminal_halted")[0]
+    assert (halt["reason"], halt["pr_state"], halt["remote_branch"]) == (
+        "pr_not_open",
+        "MERGED",
+        False,
+    )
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
