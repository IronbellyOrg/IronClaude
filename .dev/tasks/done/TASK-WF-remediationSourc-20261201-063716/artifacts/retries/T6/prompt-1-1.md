5a1f9c470456a34568e6f62c359fa5d095bf0bc2
Review one task for spec compliance.

Task brief: Task 6 (T6) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Record the plugin parity decision with a pin test in tests/commands/test_closeout_command.py

Add test_closeout_has_no_plugin_mirror to tests/commands/test_closeout_command.py after test_boundaries_match_the_skill_will_do_and_will_not_do (about line 114), using ROOT (line 9). The test name contains "plugin" so that pytest -k plugin selects it. Use direct assertions, not checks inside an is_dir branch (the model test tests/cli/test_issue_body_templates.py lines 78 to 97 can pass vacuously): assert the canonical src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh exists and is executable (os.access with X_OK); assert plugins/superclaude/skills holds no directory whose name starts with sc-closeout; assert plugins/superclaude/commands holds no closeout.md. The docstring states that plugins/superclaude/ is a hand-maintained partial mirror, that the closeout skill ships through superclaude install and superclaude update, and that if a mirror is ever added this test must be replaced by a byte-parity test over scripts/settle.sh. The design document docs/designs/sc-closeout.md already records this decision at line 530 ("Not changed, and why: ... the plugin mirror holds no command or skill of this kind beyond the routing guide copy"), and tests/commands/test_routing_plugin_parity.py line 38 already pins the routing guide copy. Optionally append one clause to the line 530 sentence saying that test_closeout_has_no_plugin_mirror pins the absence; add nothing else to that document. Then run make build-plugin and compare any plugin copy of settle.sh byte for byte with the canonical script; if no plugin copy exists, write that finding to ./artifacts/t6-build-plugin.log and do not count it as a parity pass. Record in the same log that plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md line 297 advertises /sc:closeout although the plugin ships no closeout command."

Acceptance criteria (ids in source order):
T6.AC1: uv run pytest tests/commands/test_closeout_command.py -k plugin passes, and all other tests in that file still pass.
T6.AC2: ./artifacts/t6-build-plugin.log holds the make build-plugin result, the byte comparison result or the statement that no plugin settle.sh exists, and the HOW-WE-WORK.md line 297 finding.
T6.AC3: make lint reports no new error for tests/commands/test_closeout_command.py.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: 5a1f9c470456a34568e6f62c359fa5d095bf0bc2
Diff against the start snapshot: (git diff of the start snapshot tree against the working tree, limited to src, tests and docs; two tracked files changed. Untracked task-owned evidence file, readable by path: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/t6-build-plugin.log. In the file the test text is as shown below.)

diff --git a/tests/commands/test_closeout_command.py b/tests/commands/test_closeout_command.py
@@ -5,5 +5,6 @@
+import os
 import re
 from pathlib import Path
@@ -122,2 +123,16 @@ def test_boundaries_match_the_skill_will_do_and_will_not_do():
     assert will_not == skill_will_not
+
+
+def test_closeout_has_no_plugin_mirror():
+    """The closeout skill ships through superclaude install and superclaude update.
+
+    plugins/superclaude/ is a hand-maintained partial mirror. If a mirror is ever
+    added, replace this test with a byte-parity test over scripts/settle.sh.
+    """
+    settle = ROOT / "src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh"
+    assert settle.is_file() and os.access(settle, os.X_OK)
+    skills = ROOT / "plugins/superclaude/skills"
+    assert skills.is_dir()
+    assert [p.name for p in skills.iterdir() if p.name.startswith("sc-closeout")] == []
+    commands = ROOT / "plugins/superclaude/commands"
+    assert commands.is_dir()
+    assert not (commands / "closeout.md").exists()
diff --git a/docs/designs/sc-closeout.md b/docs/designs/sc-closeout.md
@@ -530 +530 @@
-... beyond the routing guide copy (rows 8 and 9); ...
+... beyond the routing guide copy (rows 8 and 9; `test_closeout_has_no_plugin_mirror` pins the absence); ...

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
