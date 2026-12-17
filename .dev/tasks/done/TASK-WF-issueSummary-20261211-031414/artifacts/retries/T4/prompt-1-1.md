8f40e898cf348d326a97fdf3b973bafbf753e039
Review one task for spec compliance.

Task brief: Task 4: Correct the general merge-check wording in the design document. Edit `docs/designs/sc-closeout.md`. In the paragraph at line 187, keep the `--match` sentence. Replace "Right after that check each step reads the pull request once and, when its `mergedAt` is empty, prints `escalated why=not_merged` and writes nothing, so a hand-run on an open or closed-unmerged pull request is refused too (issue 1030)." with the narrowed wording of Task 1: each step that reads the pull request refuses an unmerged one before it changes an issue or a task, with the `issue` and `audit` temporary folder, the `evidence` folder and issue read, and the `task` early `not_reached` stop named as the order differences. Keep the reference to issue 1030. Do not edit section 5.3 (entry).
Acceptance criteria:
T4.AC1: The paragraph at line 187 states the real order and keeps the clause that a hand-run on an open or closed-unmerged pull request is refused.
T4.AC2: The design table row at line 236 (a hand-run step on a pull request whose `mergedAt` is empty) is checked against the new wording and left as it is when it still holds.
T4.AC3: No line of section 5.3 changes.
Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.
Start sha: 8f40e898cf348d326a97fdf3b973bafbf753e039
Diff against the start snapshot: Only file changed: docs/designs/sc-closeout.md (one line, line 187; 1 insertion, 1 deletion; the hunk header is @@ -187 +187 @@). Read the file for the full text. The changed sentence is:
BEFORE: "Right after that check each step reads the pull request once and, when its `mergedAt` is empty, prints `escalated why=not_merged` and writes nothing, so a hand-run on an open or closed-unmerged pull request is refused too (issue 1030)."
AFTER: "After that check, each step that reads the pull request refuses one whose `mergedAt` is empty: it prints `escalated why=not_merged` and changes nothing on GitHub or in Orca, so a hand-run on an open or closed-unmerged pull request is refused too (issue 1030). The order inside a step has exceptions. `issue` and `audit` make their private temporary work folder before they read the pull request. `evidence` makes its evidence folder and reads the issue first, and removes the folder when the pull request has not merged. `task` without `--dispatch` and without `--issue-done` prints `not_reached` before it reads the pull request, and an eligible `task` reads it before any Orca call."
The `--match` sentence at the start of line 187 and the rest of the file, including the table row at line 236 and section 5.3, are unchanged. Test run after the change: tests/skills/test_closeout_protocol.py design and not_merged tests 32 passed (log ./artifacts/t4-test.log in the package).

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the changed file is Markdown, not indexed): dependents of the design paragraph outside the touched set are tests/skills/test_closeout_protocol.py (the SPEC_FILE tests, which read this file).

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
