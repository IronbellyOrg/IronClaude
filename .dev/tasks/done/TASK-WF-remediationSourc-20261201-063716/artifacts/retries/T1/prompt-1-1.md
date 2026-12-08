92fe1a8f93d63af726608a9731bf4c41425d0e70
Review one task for spec compliance.

Task brief: Task 1 (T1) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Add the large-table accept and refuse tests to tests/skills/test_closeout_protocol.py

Add the new tests to tests/skills/test_closeout_protocol.py after test_verdict_with_cited_facts_that_are_in_the_evidence_passes (about line 2280), reusing make_world, add_extra_pr, cites, issue_with_verdict, verdict_text and _no_write_and_refused. Add a helper that calls make_world and then add_extra_pr for 9 extra merged PRs numbered 35 to 43, each with exactly 100 unique paths of about 200 characters (for example f"pkg{n}/" + "d" * 180 + f"/f{i:03d}.py"), so the parsed evidence table is about 185 KB; a tenth extra PR must not be added because it makes the evidence step set truncated=yes. Paths must not contain a comma or a semicolon. If building that table is slow or the harness limits it, use at least 70 KB (5 or 6 extra PRs); the 4-extra-PR table of about 35 KB that the probe already showed refused is the minimum red-first case.

Add test_verdict_accepts_a_listed_file_when_the_evidence_table_is_large, parametrized with four cases: target_first (cites PR #34: a.py), middle_pr (cites the first path of PR #39), target_and_linked (cites PR #34: a.py, b.py and the first path of PR #36 with PR #36 given as a linked_pr in the checked list), and last_file_of_last_pr (cites the last path of PR #43; this case is the over-fix guard and passes before and after the fix). Each case expects exit code 0, how=closed_now, the two writes issue comment then issue close, and no "verdict refused" on stderr.

Add test_verdict_still_refuses_an_unlisted_file_when_the_evidence_table_is_large, parametrized with three cases: an absent file zzz.py, a listed path with its last character cut off, and a file that is listed only under another PR; each uses _no_write_and_refused (exit code 1, why=no_verdict, zero writes) and asserts stderr is not empty. Before adding a case with a path that holds a space or another unusual character, read VERDICT_AWK (settle.sh lines 389 to 522) and EVIDENCE_TABLE_AWK (lines 524 to 535) and add that case only if both accept such a path; otherwise leave it out and say so in the test docstring. Do not add a truncated-list case: the existing case at lines 2265 to 2271 covers it.

Run the new tests on the UNFIXED settle.sh before any script edit and write the output to ./artifacts/t1-unfixed-run.log with a one-line note of which cases failed. Before any edit to the two test files, run uv run mypy tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py and write the output to ./artifacts/t1-mypy-before.log."

Acceptance criteria (ids in source order):
T1.AC1: tests/skills/test_closeout_protocol.py holds test_verdict_accepts_a_listed_file_when_the_evidence_table_is_large with the four named cases and test_verdict_still_refuses_an_unlisted_file_when_the_evidence_table_is_large with the three named cases, and no existing test is edited.
T1.AC2: ./artifacts/t1-unfixed-run.log records the run on the unfixed script: target_first, middle_pr and target_and_linked fail with exit code 1, why=no_verdict and "verdict refused" on stderr (predicted; the log records what actually happened), last_file_of_last_pr passes, and all three refusal cases pass.
T1.AC3: The table size of the helper is recorded in the log in bytes, with the fallback size used if the 185 KB build was not used.
T1.AC4: make lint reports no new error for tests/skills/test_closeout_protocol.py.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: 92fe1a8f93d63af726608a9731bf4c41425d0e70
Diff against the start snapshot: (git diff of the start snapshot tree against the working tree; one tracked file changed, 77 insertions, no deletions. Untracked task-owned evidence files, readable by path: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/t1-unfixed-run.log and /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/t1-mypy-before.log. The script settle.sh is unchanged and unfixed on purpose: this task is the red-first step. Existing line numbers in the test file are those of the file as it stands.)

diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -2281,4 +2281,81 @@ def test_verdict_with_cited_facts_that_are_in_the_evidence_passes(
 
 
+# -- a large evidence table must not turn a listed file into a refusal --------
+
+BIG_PRS = range(35, 44)  # nine extra pull requests: the evidence step reads ten at most
+PIPE_CAPACITY = 65536  # bytes a pipe holds before its writer waits for the reader
+
+
+def big_path(pr: int, i: int) -> str:
+    return f"pkg{pr}/" + "d" * 180 + f"/f{i:03d}.py"
+
+
+def make_big_world(s: Scratch) -> int:
+    """The shared world plus nine merged pull requests of 100 long paths each.
+
+    Returns the size in bytes of the file rows of the parsed evidence table, which
+    is larger than the pipe capacity; a tenth extra pull request would make the
+    evidence step set truncated=yes, so there are exactly nine.
+    """
+    make_world(s)
+    size = 0
+    for pr in BIG_PRS:
+        paths = tuple(big_path(pr, i) for i in range(100))
+        add_extra_pr(s, pr, state="MERGED", files=paths)
+        size += sum(len(f"F\t{pr}\t{p}\n") for p in paths)
+    assert size > PIPE_CAPACITY
+    return size
+
+
+@pytest.mark.parametrize(
+    "case",
+    ["target_first", "middle_pr", "target_and_linked", "last_file_of_last_pr"],
+)
+def test_verdict_accepts_a_listed_file_when_the_evidence_table_is_large(
+    scratch: Scratch, case: str
+) -> None:
+    """The last case is the over-fix guard: it passes with and without the fix."""
+    make_big_world(scratch)
+    checked = list(DEFAULT_CHECKED)
+    if case == "target_first":
+        criteria = cites("PR #34: a.py")
+    elif case == "middle_pr":
+        criteria = cites(f"PR #39: {big_path(39, 0)}")
+    elif case == "target_and_linked":
+        checked = [*DEFAULT_CHECKED, "- [linked_pr] PR #36 | Delivers the second part."]
+        criteria = cites("PR #34: a.py, b.py", f"PR #36: {big_path(36, 0)}")
+    else:
+        criteria = cites(f"PR #43: {big_path(43, 99)}")
+    res = issue_with_verdict(scratch, verdict_text(checked=checked, criteria=criteria))
+    _expect_line(res, "ISSUE", 0, how="closed_now")
+    assert [tuple(c[:2]) for c in writes(scratch)] == [
+        ("issue", "comment"),
+        ("issue", "close"),
+    ]
+    assert "verdict refused" not in res.stderr
+
+
+@pytest.mark.parametrize(
+    "case", ["absent_file", "last_character_cut_off", "listed_under_another_pr"]
+)
+def test_verdict_still_refuses_an_unlisted_file_when_the_evidence_table_is_large(
+    scratch: Scratch, case: str
+) -> None:
+    """No case uses a path with a space or another unusual character."""
+    make_big_world(scratch)
+    if case == "absent_file":
+        bad = "zzz.py"
+        criteria = cites(f"PR #39: {bad}")
+    elif case == "last_character_cut_off":
+        bad = big_path(39, 0)[:-1]
+        criteria = cites(f"PR #39: {bad}")
+    else:
+        bad = big_path(39, 0)
+        criteria = cites(f"PR #40: {bad}")
+    res = issue_with_verdict(scratch, verdict_text(criteria=criteria))
+    _no_write_and_refused(res, scratch)
+    assert bad in res.stderr
+
+
 # ---------------------------------------------------------------------------
 # The evidence step (row 25), the check step (row 5) and the hand run (row 7)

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
