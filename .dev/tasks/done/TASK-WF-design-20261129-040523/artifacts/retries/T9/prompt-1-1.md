adc069fc10832efe0a4cd4dbf6a4a572f6c4197a
Review one task for spec compliance.

Task brief: Task 9: Write the release and approver sections in the fu1 design. Edit `docs/designs/issue-pipeline-fu1.md` section 4 (`:30-32`; source sections 6, 8 and 9). Add "Release protection" and "Approver rule" subsections that state: the guard is a seatbelt, with the line `RELEASE-SEATBELT: the launch-level guard is a text match, not a control`; the approver rule, with the line `APPROVER-RULE: approvers file only`; the narrow claim that the change closes the assignee shortcut and makes the `release-worker` command require a live approval row, while direct creation of the `.ok` file by a same-user worker stays a seatbelt-level limit; the sampling contract; the does-not-stop list (same-user worker building the `.ok` path or forging rows, the one shared login, an editable approvers file, issue and hash not bound to the session, a row being the coordinator's record, the store-owner check identifying an OS user only, option (c) as owner-run work); and the migration steps (run `stage-status` on each open plan-only issue, confirm the owner's numeric id is in the approvers file and not in `approval_excluded_ids`, inspect and revoke rows written under the old rule for unreleased workers, update every `release-worker` call). The words "same login" appear in the text.
Acceptance criteria:
T9.AC1: The file contains both marker lines exactly as written above and the words "same login".
T9.AC2: The text does not claim that a worker can no longer release itself.
Global constraints: The owner answered "Yes to all" on 2026-11-29 (issue 698, comment 7248244633): release check inside `release()` plus seatbelt docs, approvers file only, subtract `approval_excluded_ids`, and "assigned at the time of approval" recorded as a later option only. Do not build the later option, a lock, a binding of session to issue, or the OS-level split. No edit to `launch-level-guard.sh` (either copy), the session record format, approval row keys, or the approvers file format. Nothing under `.claude/` is edited or staged. Run no commit, push or pull request step in this plan. No new refusal word on the `stage-status` side: the closed vocabulary in `tests/issue_pipeline/test_stage_status.py` stays as it is. Run tests with `uv run pytest <path>`.
Start sha: adc069fc10832efe0a4cd4dbf6a4a572f6c4197a
Diff against the start snapshot: The full diff is in the file /tmp/t9.diff (54 lines, one file: docs/designs/issue-pipeline-fu1.md). Read it. The current files are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-698. The statements in the added text about the code (the command form, the four refusal words, the revoked-row and `.ok` behaviour, the approvers set minus `approval_excluded_ids`, `EVENTS_JQ` dropping the assignee) are claims to check against the live source: src/superclaude/cli/issue_pipeline/release.py, src/superclaude/cli/issue_pipeline/cli.py, src/superclaude/cli/issue_pipeline/stage_predicates.py, src/superclaude/cli/issue_watch/github.py. Codegraph context: index_state: fresh; checked_at: 2026-11-29T12:47:50Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: tests/issue_pipeline/test_release_docs.py is created by Task 13 and reads this file; context only.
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
