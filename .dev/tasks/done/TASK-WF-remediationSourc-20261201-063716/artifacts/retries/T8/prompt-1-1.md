25aab1b49ae8c9fe861a1cb44489e894a973995c
Review one task for spec compliance.

Task brief: Task 8 (T8) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Write the pull request body material in ./artifacts/t8-pr-body.md and record the gate results

Depends on: Task 7

This task also needs the Task 6 results (./artifacts/t6-build-plugin.log), which exist before Task 7 in plan order. Write ./artifacts/t8-pr-body.md with: a 15-row audit table with the columns site, form, status consumed or not, input size class, decision (rows for lines 140, 285, 286, 288 and 586, which consume their pipeline status, and for lines 130, 139, 304, 559, 572, 583, 595, 616, 783 and 1044, which do not), stating plainly that the ten assignment-form sites are not the cause; the plugin parity decision (Option A recorded and pinned, Option B documented as the alternative, the parity item stays open until the issue owner records A or B); the fact that existing installs get the fix only after superclaude update or superclaude install --force; the unfixed and fixed results of the new tests from ./artifacts/t1-unfixed-run.log and ./artifacts/t3-fixed-run.log; the PR 964 replay result from ./artifacts/t7-replay.md; and the follow-ups (the find | head -5 pipe at src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh line 126 under set -euo pipefail; distinguishing grep status 1 from 2 or a failed here-string write; the HOW-WE-WORK.md line 297 gap). Run the whole gate list and write the results to ./artifacts/t8-gates.log: uv run pytest, make lint, make verify-sync and bash -n on settle.sh, and uv run mypy tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py, run once at the start of Task 1 before any edit (output in ./artifacts/t1-mypy-before.log) and once now."

Acceptance criteria (ids in source order):
T8.AC1: ./artifacts/t8-pr-body.md exists with the 15-row audit table, the plugin decision, the install propagation fact, the test and replay results and the follow-ups.
T8.AC2: ./artifacts/t8-gates.log shows uv run pytest, make lint, make verify-sync and bash -n on settle.sh each passing. A failure not caused by this change is logged together with the same failure on the commit before this change, and stops the task for the owner's decision. A failure caused by this change is fixed before the task is done.
T8.AC3: ./artifacts/t8-gates.log holds the mypy run of the gate list, and it shows no error that ./artifacts/t1-mypy-before.log lacks; if mypy cannot check these files, the log says why and the owner accepts that statement in place of the run.
T8.AC4: The files changed by this plan are limited to src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row), optionally docs/designs/sc-closeout.md, and the files of this package.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: 25aab1b49ae8c9fe861a1cb44489e894a973995c
Diff against the start snapshot: (this task changes no tracked file: git diff of the start snapshot tree against the working tree for src, tests, docs and Makefile is empty. Its output is the new untracked task-owned files t8-pr-body.md and t8-gates.log under /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/ . For T8.AC4 the whole change set of the plan is the diff of the original base commit 2eba2d81fabbfcc8e437470500e4b21cbb446237 (HEAD) against the working tree: run git status --short and git diff --stat HEAD for src, tests, docs and Makefile. Evidence logs of earlier tasks, readable by path: t1-unfixed-run.log, t1-mypy-before.log, t2-unfixed-run.log, t3-fixed-run.log, t5-old-script-scan.log, t6-build-plugin.log, t7-replay.md, t7-replay-run.log, t4-equivalence.log. The whole-suite run output that t8-gates.log summarises is in /tmp/t8-full-pytest.log (3 failed, 27776 passed); the comparison copy of the base tree is /tmp/base970.)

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
