b49d87922369fd8d6dcfaae2d2bc3f2d046b42a0
Review one task for spec compliance.

Task brief: Task 2 (T2) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Add the many-references links tests to tests/skills/test_closeout_protocol.py

Depends on: Task 1

Add test_links_stay_closing_when_the_pr_body_holds_many_references to tests/skills/test_closeout_protocol.py, next to the tests of Task 1. It builds the world with make_world(scratch, state="CLOSED", closing=False, body="Fixes #12\n" + "#7 " * 21000), runs run_issue(scratch, "--issue", "12") and expects links=closing and how=already_closed through _expect_line. The explicit --issue 12 is required: without it find_issue takes candidates from the body references and escalates (several_issues at settle.sh lines 279 to 281, or a lookup failure at line 266) before the line 285 to 288 checks run. Add a second case in the same test with body="#12 " + "#7 " * 21000 expecting links=refs, so the refs check at line 288 is covered. Before the script fix the predicted result of both cases is links=none because the early-exit grep at lines 286 and 288 returns status 141; run the tests on the UNFIXED script and write the output to ./artifacts/t2-unfixed-run.log, noting the actual result."

Acceptance criteria (ids in source order):
T2.AC1: tests/skills/test_closeout_protocol.py holds the links test with both body variants and an explicit run_issue(scratch, "--issue", "12") call.
T2.AC2: ./artifacts/t2-unfixed-run.log records the unfixed-script result of both cases; if the prediction links=none does not hold, the log says what happened and the test is adjusted until it fails for the right reason on the unfixed script.
T2.AC3: make lint reports no new error for tests/skills/test_closeout_protocol.py.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: b49d87922369fd8d6dcfaae2d2bc3f2d046b42a0
Diff against the start snapshot: (git diff of the start snapshot tree against the working tree; one tracked file changed, 17 insertions, no deletions. The start snapshot already holds Task 1's tests. Untracked task-owned evidence file, readable by path: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/t2-unfixed-run.log. The script settle.sh is unchanged and unfixed on purpose: this task is a red-first step.)

diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -2359,2 +2359,19 @@ def test_verdict_still_refuses_an_unlisted_file_when_the_evidence_table_is_large
 
+@pytest.mark.parametrize(
+    ("body", "links"),
+    [
+        ("Fixes #12\n" + "#7 " * 21000, "closing"),
+        ("#12 " + "#7 " * 21000, "refs"),
+    ],
+    ids=["closing", "refs"],
+)
+def test_links_stay_closing_when_the_pr_body_holds_many_references(
+    scratch: Scratch, body: str, links: str
+) -> None:
+    """The explicit --issue 12 keeps find_issue from escalating on the many #7 refs."""
+    make_world(scratch, state="CLOSED", closing=False, body=body)
+    res = run_issue(scratch, "--issue", "12")
+    _expect_line(res, "ISSUE", 0, links=links, how="already_closed")
+
+
 # ---------------------------------------------------------------------------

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
