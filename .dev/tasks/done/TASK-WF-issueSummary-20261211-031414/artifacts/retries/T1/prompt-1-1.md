fc796166df5363bf8e7c0fd8da64b10869ac8238
Review one task for spec compliance.

Task brief: Task 1: Narrow the merge-check paragraph and the AUDIT field note in refs/settle.md. Edit `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`. In the paragraph at line 36 (the one that starts "`--match differs` is checked first in every step"), keep the `--match differs` sentence as it is. Replace the sentence that says the step refuses an unmerged pull request "before any other read or write of the step" with wording that matches `scripts/settle.sh`: after the `--match differs` check, every step that reads the pull request refuses one that has not merged (empty `mergedAt`, whatever its state) before it writes to an issue, a task or any other outside system. Then list the real order differences in one or two plain sentences: `issue` and `audit` make their private temporary work folder before they read the pull request; `evidence` makes its private evidence folder and reads the issue first, and on a pull request that has not merged it removes the folder and keeps no evidence; `task` without `--dispatch` and without `--issue-done` prints `escalated why=not_reached` before it reads the pull request, and an eligible task reads the pull request before any Orca call. Do not describe or change the entry step beyond saying "the other steps". Keep the sentences after it (an unreadable pull request keeps the step's own lookup token, and the `--issue-open` sentence) unchanged. In the audit paragraph at line 28, extend the sentence "A lookup stop prints only what is known by then" so it also says that for `not_merged` the line has no `links=` (the pull request is refused before any link is read) and has `n=` only when `--issue` was passed. This matches `load_pr` and `issue_out` in settle.sh (lines 253 to 264 and 797 to 808) and the fixture `AUDIT escalated n=12 why=not_merged note=none`.
Acceptance criteria:
T1.AC1: The phrase "before any other read or write of the step" no longer occurs in src/superclaude/skills/sc-closeout-protocol/refs/settle.md.
T1.AC2: The paragraph names the four exceptions in code order: the temporary folder of `issue` and `audit`, `evidence` making its folder and reading the issue first, `task` stopping with `not_reached` before the pull request read when neither `--dispatch` nor `--issue-done` is given, and the eligible-task pull request read coming before the Orca checks.
T1.AC3: The audit paragraph explains the missing `links=` and the conditional `n=` of `AUDIT escalated ... why=not_merged`.
T1.AC4: The tables, the token sets of sections 2 and 3 and every other line of the file are unchanged; `uv run pytest tests/skills/test_closeout_protocol.py -k "check_knows_every_why_token"` still passes (18 tokens).

Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.

Start sha: fc796166df5363bf8e7c0fd8da64b10869ac8238

Diff against the start snapshot: Only file changed: src/superclaude/skills/sc-closeout-protocol/refs/settle.md (two lines changed). Read the file for the full text; the changed lines are:

Line 28 (audit paragraph), the only change is this sentence: BEFORE "...for `issue_lookup_failed` before the issue is found and for `merge_differs` without `--issue`, and `links=` is missing for `merge_differs` and for `issue_lookup_failed` before the link is read." AFTER "...for `issue_lookup_failed` before the issue is found and for `merge_differs` and `not_merged` without `--issue`, and `links=` is missing for `merge_differs`, for `not_merged` (the pull request is refused before any link is read) and for `issue_lookup_failed` before the link is read."

Line 36 (merge paragraph): BEFORE "Right after it, every step reads the pull request once and refuses one that has not merged (its `mergedAt` is empty, whatever its state): the step prints `escalated why=not_merged` and writes nothing, before any other read or write of the step." AFTER "After it, every step that reads the pull request refuses one that has not merged (its `mergedAt` is empty, whatever its state): the step prints `escalated why=not_merged` and writes nothing to an issue, a task or any other outside system. The order inside the steps differs in four places. `issue` and `audit` make their private temporary work folder before they read the pull request. `evidence` makes its private evidence folder and reads the issue first, and on a pull request that has not merged it removes the folder and keeps no evidence. `task` without `--dispatch` and without `--issue-done` prints `escalated why=not_reached` before it reads the pull request. An eligible `task` reads the pull request before any Orca call. The other steps read the pull request next." (the rest of line 36 is unchanged)

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the changed file is Markdown, not indexed): dependents of refs/settle.md outside the touched set are scripts/settle.sh (reads the escalation table through SETTLE_REF, line 45) and tests/skills/test_closeout_protocol.py (parses the table and the token set); the table rows and token lists were not changed.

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
