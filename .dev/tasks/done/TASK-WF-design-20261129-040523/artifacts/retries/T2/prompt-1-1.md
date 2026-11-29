e7f93630b7ddba665e172cf52b0223fb66996d07
Review one task for spec compliance.

Task brief: Task 2: Give `release-worker` the approval arguments. Edit `release_worker_command` in `src/superclaude/cli/issue_pipeline/cli.py` (lines 201-215). The new form is `release-worker SESSION_ID APPROVALS_DIR --issue N --plan-hash H [--store S]`: reuse the existing `_DIR` argument and `_ISSUE` option (`cli.py:49-50`) and the `_PLAN_HASH` option (`cli.py:52-54`), as `adopt-create` and `record-*` do. Pass them to `release.release` as keyword arguments. Keep printing `refused:<reason>` and exiting with `_EXIT_REFUSED` for a `ReleaseError`. Missing or malformed options are a click usage error with exit code 2; the plan hash shape is checked once, inside `release()`.
Acceptance criteria:
T2.AC1: `superclaude issue-pipeline release-worker SID APPROVALS_DIR --issue 12 --plan-hash <64 hex> --store S` prints `released` and exits 0 with a live row, and prints exactly `refused:no-approval` and exits 1 with no row.
T2.AC2: The old one-argument form `release-worker SID --store S` exits 2 and creates no `.ok` file.
T2.AC3: No other command in `cli.py` changes behavior; `_load_stage_inputs` is handled by Task 5.
Global constraints: The owner answered "Yes to all" on 2026-11-29 (issue 698, comment 7248244633): release check inside `release()` plus seatbelt docs, approvers file only, subtract `approval_excluded_ids`, and "assigned at the time of approval" recorded as a later option only. Do not build the later option, a lock, a binding of session to issue, or the OS-level split. No edit to `launch-level-guard.sh` (either copy), the session record format, approval row keys, or the approvers file format. Nothing under `.claude/` is edited or staged. Run no commit, push or pull request step in this plan. No new refusal word on the `stage-status` side: the closed vocabulary in `tests/issue_pipeline/test_stage_status.py` stays as it is. Run tests with `uv run pytest <path>`.
Start sha: e7f93630b7ddba665e172cf52b0223fb66996d07
Diff against the start snapshot: The full diff is in the file /tmp/t2.diff (one file: src/superclaude/cli/issue_pipeline/cli.py). Read it. The current source is in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-698. Codegraph context: index_state: fresh; checked_at: 2026-11-29T12:47:50Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: release.release in src/superclaude/cli/issue_pipeline/release.py (changed by an earlier task, keyword-only approvals_dir, issue, plan_hash); tests/issue_pipeline/test_release.py CLI cases (updated by Task 3); context only.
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
