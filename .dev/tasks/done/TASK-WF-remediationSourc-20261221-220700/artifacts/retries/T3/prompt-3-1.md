bf91fb76bee23b3a926589041838747c5a1bfc04
Review one task for spec compliance.

Task brief: Task 3 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/TASK-WF-remediationSourc-20261221-220700.md ("Task 3: Add one parametrized failing-case test covering the nine rules"), with its acceptance criteria numbered T3.AC1 to T3.AC4 in source order. The exact code to insert is under "Files to change", item 2(b), of ./source.md in the same folder (/home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/source.md, the fenced python block); the plan then orders `uv run ruff format` on this one file and "keep the cases' meaning unchanged".

Task text: Depends on: Task 2. Edit `tests/docs/test_private_repo_protection_decision.py`: insert the code block given under "Files to change", item 2(b), of `./source.md` after `test_rules_on_strings` (which ends at line 258) and before `_FIGURE` (line 261). It defines the helpers `_on_block`, `_without` and `_headings`, the constants `_DEP`, `_BODY`, `_NO_SENTENCE`, `_KEYS`, the table `_BROKEN` with 26 cases and the test `test_each_rule_fails_when_its_input_is_broken`. It uses the existing `_record`, `_latest_block`, `_SENTENCE`, `_STALENESS`, `_SECTIONS`, `_CONFIRMED_LINES` and the nine rule functions `check_paired`, `check_sentence`, `check_staleness`, `check_status`, `check_decision`, `check_confirmed_lines`, `check_open_route`, `check_dependencies`, `check_section_order`. The case ids start with the rule name: paired (5 cases), sentence (2), staleness (2), status (3), decision (2), confirmed-lines (5), open-route (1), dependencies (4), section-order (2). After inserting, run `uv run ruff format tests/docs/test_private_repo_protection_decision.py` (this one file only) and keep the cases' meaning unchanged. This addresses note 4. (The line numbers 258 and 261 are those before Task 2; Task 2 added two lines, so the anchors by name are what counts.)

Acceptance criteria:
- T3.AC1: `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` passes, with 50 tests (the 24 existing plus 26 new ids); a listing with `-k test_each_rule_fails_when_its_input_is_broken --collect-only -q` shows 26 ids covering the nine rules, with the per-rule counts 5, 2, 2, 3, 2, 5, 1, 4, 2 (paired, sentence, staleness, status, decision, confirmed-lines, open-route, dependencies, section-order).
- T3.AC2: Each new case passes because its rule raises `AssertionError` with the case's `match=` text on the broken input: `check_paired` is called on the raw text and the other eight rules on `_latest_block(text)`.
- T3.AC3: `uv run ruff check tests/docs/test_private_repo_protection_decision.py` passes and `uv run ruff format --check tests/docs/test_private_repo_protection_decision.py` reports the file already formatted.
- T3.AC4: A `git diff` of the test file shows the Task 2 message and the inserted block only; the existing tests and constants are unchanged, and the inserted block names no repository (the pinned sentence already in the test file is left as it is).

Global constraints: The accepted decision (option C: no branch protection, nothing bought, moved or applied) stays unchanged. The record keeps its not-authorized sentence (record line 136) and its staleness line (record line 138) byte for byte, because the test pins them. Name no private or sibling repository in any file. Keep every `ASSUMPTION` and `UNVERIFIED` marker. Do not edit `.markdownlint.json`. Change only the two files named in Tasks 1 to 3 and the one evidence file named in Task 4. Do not touch `.claude/`. The new test cases are predictions from hand-tracing. If one fails on its first run, correct the case (its input or its `match=` text), never weaken the rule it tests.

Start sha: bf91fb76bee23b3a926589041838747c5a1bfc04

Diff against the start snapshot: `git diff -U2 bf91fb76bee23b3a926589041838747c5a1bfc04 -- tests/docs/test_private_repo_protection_decision.py` (the Task 2 message was already in the start snapshot; this is the whole Task 3 diff: one hunk of 184 added lines, nothing removed, no other file touched or created by this task), saved as a file because of its length: /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/artifacts/t3.diff (read it all; the live file is /home/coder/workspaces/worktrees/IronClaude/issue-1367/tests/docs/test_private_repo_protection_decision.py).
Evidence log for the evidence-type criteria T3.AC1 to T3.AC4, produced by the executor with the commands the criteria name (pytest, the collect-only listing and the per-rule counts, ruff check, ruff format --check, and a search of the added lines for repository names): /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/artifacts/t3-checks.log (cite it as ./artifacts/t3-checks.log:<line>); you may re-check the live file yourself. Its "files changed vs task start" section is noise from the snapshot's untracked files and is not part of this task's diff.
Codegraph context: index_state: fresh; checked_at: 2026-12-21T22:10:07Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1367; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1367. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the task only adds new names (`_on_block`, `_without`, `_headings`, `_DEP`, `_BODY`, `_NO_SENTENCE`, `_KEYS`, `_BROKEN`, `test_each_rule_fails_when_its_input_is_broken`) to one test module and changes no existing symbol, so no existing dependent can be affected.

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
