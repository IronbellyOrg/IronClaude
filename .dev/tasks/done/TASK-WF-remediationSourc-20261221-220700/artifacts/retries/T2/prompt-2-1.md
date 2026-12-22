6ce275f5def54fc7a4d35d1e1175a7fed5e2a022
Review one task for spec compliance.

Task brief: Task 2 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/TASK-WF-remediationSourc-20261221-220700.md ("Task 2: Add a message to the staleness assertion in the test"), with its acceptance criteria numbered T2.AC1 and T2.AC2 in source order. The exact edit is under "Files to change", item 2(a), of ./source.md in the same folder.

Task text: Edit `tests/docs/test_private_repo_protection_decision.py`, function `check_staleness` (line 108, assertion at line 110). Add the message `"the staleness line does not follow the sentence"` to the second assertion, exactly as given under "Files to change", item 2(a), of `./source.md`. Callers of `check_staleness` are `_run_rules` (line 231), `test_staleness_line_follows_the_sentence` (line 181) and, through `_run_rules`, `test_rules_on_strings` (line 253); none of them changes behaviour, because only the failure text is added.

Acceptance criteria:
- T2.AC1: `check_staleness` has two assertions, the second carrying the message "the staleness line does not follow the sentence", and no other line of the function changes.
- T2.AC2: `test_staleness_line_follows_the_sentence`, `test_rules_on_strings` and the other existing tests still pass: `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` reports 24 passed at this point.

Global constraints: The accepted decision (option C: no branch protection, nothing bought, moved or applied) stays unchanged. The record keeps its not-authorized sentence (record line 136) and its staleness line (record line 138) byte for byte, because the test pins them. Name no private or sibling repository in any file. Keep every `ASSUMPTION` and `UNVERIFIED` marker. Do not edit `.markdownlint.json`. Change only the two files named in Tasks 1 to 3 and the one evidence file named in Task 4. Do not touch `.claude/`. The new test cases are predictions from hand-tracing. If one fails on its first run, correct the case (its input or its `match=` text), never weaken the rule it tests.

Start sha: 6ce275f5def54fc7a4d35d1e1175a7fed5e2a022

Diff against the start snapshot: `git diff 6ce275f5def54fc7a4d35d1e1175a7fed5e2a022 -- tests/docs/test_private_repo_protection_decision.py`, the whole task diff (1 hunk; no other file is touched or created by this task):
```diff
@@ -109,3 +109,5 @@ def check_staleness(block):
     assert _SENTENCE in block, "the not-authorized sentence is missing"
-    assert _next_nonblank(block, block.index(_SENTENCE)) == _STALENESS
+    assert _next_nonblank(block, block.index(_SENTENCE)) == _STALENESS, (
+        "the staleness line does not follow the sentence"
+    )
 
```
Evidence log for the evidence-type criterion T2.AC2 (and the ruff checks), produced by the executor with the commands the criteria name: /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/artifacts/t2-checks.log (cite it as ./artifacts/t2-checks.log:<line>); you may re-check the live file yourself.
Codegraph context: index_state: fresh; checked_at: 2026-12-21T22:10:07Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1367; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1367. Call codegraph only when index_state: fresh, never to widen scope. Q2b: callers of the changed function `check_staleness`, from codegraph_callers (index fresh, 2 found, both confirmed by Read of the file; rows are leads): `_run_rules` (tests/docs/test_private_repo_protection_decision.py:231) and `test_staleness_line_follows_the_sentence` (tests/docs/test_private_repo_protection_decision.py:181); both are in the task's touched file, and the change adds only a failure message, so neither needs an edit.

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
