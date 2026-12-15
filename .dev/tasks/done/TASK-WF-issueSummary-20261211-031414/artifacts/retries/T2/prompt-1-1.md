17796612c4369f105fb51b180d25f8f30aa80f88
Review one task for spec compliance.

Task brief: Task 2: Narrow the Wave 2 sentence in SKILL.md. Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md`. In Wave 2 (line 63, the item that starts "**Wave 2, settle.**") replace "Right after that check every step also refuses a pull request that has not merged: it prints `escalated why=not_merged` and writes nothing, also when the step is run by hand." with wording that says the same thing as Task 1 in one sentence: after the `--match differs` check, each step that reads the pull request prints `escalated why=not_merged` and changes nothing on GitHub or in Orca when the pull request has not merged, also when run by hand, with `evidence` and `task` as the named exceptions of order (`evidence` first makes its temporary folder and reads the issue; `task` without `--dispatch` and without `--issue-done` prints `not_reached` before it reads the pull request), and point to `refs/settle.md` section 2 for the full order. Keep the row of the error table for `why=not_merged` (line 90) as it is unless its words "nothing is written or changed" contradict the new Wave 2 sentence; if they do, change only those words. Leave step (c) and the entry text alone.
Acceptance criteria:
T2.AC1: SKILL.md Wave 2 no longer promises that the unmerged refusal comes before every other read or write of a step, and names the `evidence` and `task` exceptions.
T2.AC2: No other line of SKILL.md changes; the `E-NOT-MERGED` text of Wave 1 and the `not_reached` row of the error table are unchanged.
T2.AC3: `uv run pytest tests/skills/test_closeout_protocol.py` still passes for the tests that read SKILL.md (the `SKILL_MD` tests).
Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.
Start sha: 17796612c4369f105fb51b180d25f8f30aa80f88
Diff against the start snapshot: Only file changed: src/superclaude/skills/sc-closeout-protocol/SKILL.md (one line, line 63, the Wave 2 item; 1 insertion, 1 deletion). Read the file for the full text. The changed sentence is:
BEFORE: "Right after that check every step also refuses a pull request that has not merged: it prints `escalated why=not_merged` and writes nothing, also when the step is run by hand."
AFTER: "After that check, each step that reads the pull request prints `escalated why=not_merged` and changes nothing on GitHub or in Orca when the pull request has not merged, also when the step is run by hand; the order inside a step has two named exceptions: `evidence` first makes its temporary folder and reads the issue, and `task` without `--dispatch` and without `--issue-done` prints `not_reached` before it reads the pull request (the full order is in `refs/settle.md` section 2)."
The rest of line 63 (the sentences before the changed one about `<M>`, `--match <M>` and `merge_differs`, and the sentence "A step that escalates does not stop the next one.") is unchanged. The error-table row for `why=not_merged` (line 90) is unchanged. Test run after the change: tests/skills/test_closeout_protocol.py 343 passed (log ./artifacts/t2-test.log in the package).

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the changed file is Markdown, not indexed): dependents of SKILL.md outside the touched set are tests/skills/test_closeout_protocol.py (the SKILL_MD tests), tests/skills/test_worker_contract.py (scans skill prose for command words) and the plugin copy plugins/superclaude/skills/sc-closeout-protocol/SKILL.md (copied by Task 8).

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
