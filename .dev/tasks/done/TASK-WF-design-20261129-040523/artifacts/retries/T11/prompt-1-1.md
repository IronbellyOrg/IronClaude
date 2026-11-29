9982cb2da31b4db2ea90961c119887e72798e2b4
Review one task for spec compliance.

Task brief: Task 11: Check the two other docs that name the verb. Read `docs/designs/sc-issue-launch-level-hook.md` (line 174) and `docs/designs/issue-pipeline-guard-g2-no-to.md` (line 57). Edit a file only where it shows the old one-argument `release-worker` form, and use the full new command form there; the second file only says the guard design changes nothing in `release-worker` and likely needs no edit. `docs/designs/issue-watcher.md` needs no edit because line 962 already says only a person in the approvers file counts.
Acceptance criteria:
T11.AC1: A search of `docs/` for `release-worker` shows no remaining one-argument form `release-worker <session id>` without the approvals directory, `--issue` and `--plan-hash`.
T11.AC2: A file with no old form is left unchanged.
Global constraints: The owner answered "Yes to all" on 2026-11-29 (issue 698, comment 7248244633): release check inside `release()` plus seatbelt docs, approvers file only, subtract `approval_excluded_ids`, and "assigned at the time of approval" recorded as a later option only. Do not build the later option, a lock, a binding of session to issue, or the OS-level split. No edit to `launch-level-guard.sh` (either copy), the session record format, approval row keys, or the approvers file format. Nothing under `.claude/` is edited or staged. Run no commit, push or pull request step in this plan. No new refusal word on the `stage-status` side: the closed vocabulary in `tests/issue_pipeline/test_stage_status.py` stays as it is. Run tests with `uv run pytest <path>`.
Start sha: 9982cb2da31b4db2ea90961c119887e72798e2b4
Diff against the start snapshot: The diff is empty: the task changed no file. The orchestrator read both files at the cited lines and found no one-argument form: `docs/designs/sc-issue-launch-level-hook.md` line 174 names `release-worker` only in a list of the coordinator-only `issue-pipeline` verbs, and `docs/designs/issue-pipeline-guard-g2-no-to.md` line 57 says that task makes no change to `release-worker`. Verify this against the live files in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-698 (search the whole of docs/ for `release-worker` and `release_worker`), citing path:line. Codegraph context: index_state: fresh; checked_at: 2026-11-29T12:47:50Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: docs/designs/issue-pipeline-fu1.md, docs/designs/issue-pipeline-guard-g2.md and docs/user-guide/cli-groups.md (written by Tasks 9 and 10); context only.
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
