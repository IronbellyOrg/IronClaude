f2c38bfe7e741c41ea4f172940f65abaa414a9b2
Review one task for spec compliance.

Task brief: Task 6: Replace the task_lookup_failed fixed sentence in both copies. Edit the `task_lookup_failed` row in `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (line 59) and in `docs/designs/sc-closeout.md` (line 411, section 5.6). Replace the sentence in both rows with exactly this text, so the two copies stay identical: "The task could not be looked up, and the pull request may not have merged. Check that the pull request merged first; only if it did, run `orca orchestration task-list` in the coordinator's session and set the task by hand." Keep the row shape `| task | `task_lookup_failed` | <sentence> |`, the token and the other rows unchanged. The sentence must hold no em dash, no en dash and no pipe character. Do not change any other sentence, in particular not the `entry_command_failed` sentence.
Acceptance criteria:
T6.AC1: Both rows hold the new sentence word for word, and the old ending "and set it by hand." no longer occurs in either file.
T6.AC2: `bash src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh check` still accepts a `TASK escalated why=task_lookup_failed` line (feed it three item lines on standard input; it prints `CHECK ok`).
T6.AC3: `uv run pytest tests/skills/test_closeout_protocol.py -k "check_knows_every_why_token or check_fails or not_merged"` passes, so the closed-token tests still pass with the new row.
Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.
Start sha: f2c38bfe7e741c41ea4f172940f65abaa414a9b2
Diff against the start snapshot: Two files changed, one line each (1 insertion, 1 deletion per file): src/superclaude/skills/sc-closeout-protocol/refs/settle.md (the task_lookup_failed row, line 59) and docs/designs/sc-closeout.md (the task_lookup_failed row, now line 413 because Task 5 added two lines above it). Only the sentence cell of the row changed:
BEFORE: "| task | `task_lookup_failed` | The task could not be looked up. Run `orca orchestration task-list` in the coordinator's session and set it by hand. |"
AFTER:  "| task | `task_lookup_failed` | The task could not be looked up, and the pull request may not have merged. Check that the pull request merged first; only if it did, run `orca orchestration task-list` in the coordinator's session and set the task by hand. |"
Checks run after the change (log ./artifacts/t6-test.log in the package): feeding `settle.sh check` the three lines `ISSUE none_found`, `ENTRY none_found key=k1` and `TASK escalated why=task_lookup_failed` printed `CHECK ok`; the two rows are byte-identical (a diff of the two grep results printed nothing); the phrase "set it by hand" occurs 0 times in each file; refs/settle.md still has 18 token rows; tests/skills/test_closeout_protocol.py with -k "check_knows_every_why_token or check_fails or not_merged": 39 passed.

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (Markdown is not indexed): dependents of the row outside the touched set are scripts/settle.sh (the check step reads the table through SETTLE_REF) and tests/skills/test_closeout_protocol.py (parses the table; expects 18 tokens and no dash in any sentence row). The row's sentence appears in no other file; the plugin copy of refs/settle.md is copied by Task 8.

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
