681540cf58fb999de0ba6edee04ef1dd19cfdb87
Review one task for spec compliance.

Task brief: Task 5: List the eligibility stop and the pull request read in design section 5.4. Edit `docs/designs/sc-closeout.md`, section 5.4 "The worker's Orca task" (lines 377 to 384). Before the current step "Preflight" (Orca runs and a Run is bound), add the two steps `cmd_task` in settle.sh already performs, in their real order (settle.sh lines 1250 to 1272): first the eligibility stop (a task found by title, that is without `--dispatch`, is chosen only with `--issue-done`; otherwise `TASK escalated why=not_reached` and no pull request or Orca call), then the pull request read (`gh pr view` for `mergedAt`; an unreadable answer is `escalated why=task_lookup_failed`, an empty `mergedAt` is `escalated why=not_merged`), all before any Orca call. The section already uses a bold-numbered list, so insert the new steps at its top and renumber only the four existing steps of section 5.4 (Preflight, Find the task, Read then write, Not touched) so the numbers run on in order. Keep the rest of the section text, including the U3 and U4 notes, unchanged.
Acceptance criteria:
T5.AC1: Section 5.4 lists the eligibility stop and the pull request read before the Orca preflight, with the tokens `not_reached`, `task_lookup_failed` and `not_merged` as in settle.sh.
T5.AC2: Section 5.4 still names the `no_orca` and `no_orca_run` preflight tokens and the `none_found`, `already_final`, `settled` and `write_failed` outcomes unchanged.
T5.AC3: Cross references to "5.4" elsewhere in the design (for example in rows D11, the table of risks and the section 10 test rows) still point to the right step; grep `5\.4` in docs/designs/sc-closeout.md and adjust a reference only if it names a step number that moved.
Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.
Start sha: 681540cf58fb999de0ba6edee04ef1dd19cfdb87
Diff against the start snapshot: Only file changed: docs/designs/sc-closeout.md, section 5.4 (6 insertions, 4 deletions; the four numbered step lines were rewritten with new numbers and two new steps were added at the top). Read the section (the heading "### 5.4" to "### 5.5") for the full text. Changes:
- NEW step 1: "1. **Eligibility.** A task found by its title (no `--dispatch`) is completed only when the issue item ended closed by a done verdict (`--issue-done`). Otherwise the step prints `TASK escalated why=not_reached`, with no pull request read and no Orca call."
- NEW step 2: "2. **Merge check.** The step reads the pull request once (`gh pr view` for `mergedAt`). A read that fails, or an answer that is not an object, is `TASK escalated why=task_lookup_failed`; an empty `mergedAt` is `TASK escalated why=not_merged`. Both come before any Orca call."
- Renumbered, text after the number unchanged: "1. **Preflight.**" is now "3. **Preflight.**"; "2. **Find the task.**" is now "4."; "3. **Read, then write.**" is now "5."; "4. **Not touched, only read.**" is now "6.".
- Unchanged: the paragraph after the list (the U3 and U4 notes) and every other line of the file.
Cross references to "5.4" elsewhere in the design (lines 67, 167, 661, 708, written as "section 5.4" or "5.4" in a section list) name the section, not a step number; none was edited. Test run after the change: tests/skills/test_closeout_protocol.py design and not_merged tests 32 passed (log ./artifacts/t5-test.log in the package).

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the changed file is Markdown, not indexed): dependents of section 5.4 outside the touched set are the "5.4" references listed above and tests/skills/test_closeout_protocol.py (the SPEC_FILE tests).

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
