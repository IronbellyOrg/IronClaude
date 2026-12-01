d5cd0f06b0becc16f99ff8127c1be0a6d3fb4ab5
Review one task for spec compliance.

Task brief: Task 3 (T3) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Replace the five status-consuming pipelines in src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh

Depends on: Task 2

Edit these five lines of src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh so the input reaches grep through a here-string and no printf writer process exists. Line 586: if ! grep -Fxq -- "F$TAB$num$TAB$f" <<<"$table"; then (the reported failure). Line 140: replace "! printf '%s\n' "$known" | grep -Fxq -- "$why"" with "! grep -Fxq -- "$why" <<<"$known"". Lines 285 and 286: if grep -Fxq -- "$ISSUE_N" <<<"$cl_nums" || grep -Fxq -- "closing $ISSUE_N" <<<"$body_lines"; then. Line 288: elif grep -Fxq -- "refs $ISSUE_N" <<<"$body_lines"; then. Keep every other character of those lines, the surrounding braces and the exit status logic unchanged. Here-strings already exist at lines 611 and 782 as precedent. Do not touch line 34. Add no comment text, or only comment text that obeys the Constraints."

Acceptance criteria (ids in source order):
T3.AC1: Lines 140, 285, 286, 288 and 586 of settle.sh no longer contain "printf" feeding grep, line 34 still reads set -u -o pipefail, and bash -n on settle.sh reports no error.
T3.AC2: Re-running the Task 1 and Task 2 tests on the fixed script: every accept case and both links cases pass, every refusal case still passes; the output is written to ./artifacts/t3-fixed-run.log.
T3.AC3: test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands pass.
T3.AC4: Callers still work: verdict_load is called at line 812, find_issue at line 787 and cmd_check at line 1193 (the only call sites, per ./artifacts/codegraph-grounding.md), and the existing tests in tests/skills/test_closeout_protocol.py for the issue, check and verdict steps pass.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: d5cd0f06b0becc16f99ff8127c1be0a6d3fb4ab5
Diff against the start snapshot: (git diff of the start snapshot tree against the working tree, limited to src, tests, Makefile and docs; one tracked file changed. The start snapshot already holds the tests of Tasks 1 and 2. Untracked task-owned evidence file, readable by path: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/t3-fixed-run.log, which holds two pytest runs and a bash -n result. The sync copies under the .claude folder are not yet made; Task 4 runs make sync-dev.)

diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -139,3 +139,3 @@ cmd_check() {
                 why=$(printf '%s\n' "$line" | tr ' ' '\n' | sed -n 's/^why=//p' | head -n 1)
-                if [ -z "$why" ] || ! printf '%s\n' "$known" | grep -Fxq -- "$why"; then
+                if [ -z "$why" ] || ! grep -Fxq -- "$why" <<<"$known"; then
                     printf 'CHECK_FAIL %s\n' "$item"
@@ -284,6 +284,6 @@ find_issue() {
     # The link is data and decides nothing (step 2).
-    if printf '%s\n' "$cl_nums" | grep -Fxq -- "$ISSUE_N" ||
-        printf '%s\n' "$body_lines" | grep -Fxq -- "closing $ISSUE_N"; then
+    if grep -Fxq -- "$ISSUE_N" <<<"$cl_nums" ||
+        grep -Fxq -- "closing $ISSUE_N" <<<"$body_lines"; then
         LINKS=closing
-    elif printf '%s\n' "$body_lines" | grep -Fxq -- "refs $ISSUE_N"; then
+    elif grep -Fxq -- "refs $ISSUE_N" <<<"$body_lines"; then
         LINKS=refs
@@ -585,3 +585,3 @@ verdict_load() {
         [ "$st" = yes ] && continue
-        if ! printf '%s\n' "$table" | grep -Fxq -- "F$TAB$num$TAB$f"; then
+        if ! grep -Fxq -- "F$TAB$num$TAB$f" <<<"$table"; then
             verdict_refuse "PR #$num is cited with a file the evidence does not list: $f" || return 1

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
