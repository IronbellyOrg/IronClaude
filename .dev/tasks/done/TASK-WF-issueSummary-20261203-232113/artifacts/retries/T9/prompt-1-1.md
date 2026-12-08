8803a76714099cada1e1daffdcdc86d185c02373
Review one task for spec compliance.

Task brief: ## Task 9: Stop `ensure_config` writing a local approvers file

Depends on: Task 2, Task 3, Task 4

In `src/superclaude/cli/issue_watch/defaults.py` add the module constants for the trusted branch (`integration` unless the owner answers otherwise) and the list directory `.github/issue-watch-approvers`; the repository is `github.REPO`. In `src/superclaude/cli/issue_watch/generate.py` `ensure_config` (generate.py:174-266): remove the local approvers path and file (generate.py:188, 191-192, 211-219, 239-257 and the `approvers_file` key at 230), write `approvers_source` (repo, branch, path `.github/issue-watch-approvers/<name>.txt`) instead, keep `"approver_roles": "on"`, and read the list once with `github.read_approvers_source` before writing anything. A missing list file skips the project with the closed reason `no_approvers_in_repo`; any other failed read or a text that `cycle.parse_approvers(..., allow_empty=True)` refuses skips it with `approvers_read_failed`. Remove `Outcome.approvers_path` (generate.py:85, 264) and update the module docstring (generate.py:1-23). In `src/superclaude/cli/issue_watch/dispatch.py` replace the `approvers_file_exists` entry of the skip-reason table (dispatch.py:88) with entries for the two new reasons, and drop `approver_read_failed` (dispatch.py:90) because the generator no longer resolves fixed logins. The `approver_logins` key stays accepted by `defaults.py` (existing defaults files and `tests/issue_watch/test_defaults.py` rely on it) with a one-line comment that generation no longer uses it.

Acceptance criteria:
- T9.AC1: `tests/issue_watch/test_generate.py` shows: a generated config holds `approvers_source` and no `approvers_file`; no file is created beside the config in the config directory; a project whose list is absent on the trusted branch is skipped with `no_approvers_in_repo`; a failed read and an invalid list are skipped with `approvers_read_failed`; a leftover local `<name>-approvers.txt` no longer blocks generation; the generated config passes `cycle.load_config`.
- T9.AC2: `tests/issue_watch/test_dispatch.py` and `tests/issue_watch/test_defaults.py` pass with the updated reason table and the unchanged `approver_logins` key.
- T9.AC3: `uv run pytest tests/issue_watch -v` passes.
Global constraints: ## Constraints

- Open owner decisions (not answered on issue 900 as of this plan). The plan uses the recommendation as its default and names the tasks that read the answer: trusted branch is `integration` (recommended; read by Task 9); the limit for using a last-known-good copy is 3600 seconds (recommended; read by Task 6); the ruleset form is the code-owner-review form unless the Task 1 evidence says otherwise (read by Task 11). The plan is not implemented before the owner answers these three.
- Build on issue 753 (PR 1167, merged 2026-12-03): maintainers and admins already approve through the role read each cycle (`approver_roles` set to "on"), and an empty approvers list is already valid when roles are on. That behaviour stays. The "holds no id" refusal of this issue therefore applies only when `approver_roles` is off.
- Fail closed means: when the fresh list is unusable (fetch failed, text invalid, no id with roles off) the watcher uses a cached last-known-good copy only if it is not older than the stale limit, writes an `approvers_stale` audit line, and otherwise accepts no approval by stopping the cycle with a closed reason.
- The config file that names the source stays a local file, and the cached copy is a local file the same user can edit. The stale limit only bounds how old an untampered cached copy may be; it does not stop a same-user edit of the cache, because the fetch time is stored in that file. Hardening this is not part of this plan.
- Out of scope: the shared owner GitHub login (issues 722 and 928) and the Free-plan limit for private repositories (issue 839).
- Exactly one added GitHub read per cycle, counted as a shared call (`CallBudget.spend_shared`), so the budget work of issues 817 and 815 can account for it.
- Python work uses UV only: `uv run pytest tests/issue_watch -v`, `uv run pytest tests/issue_pipeline tests/org_rulesets -v`, and `make lint`. Code stays inside the import rules pinned by `tests/issue_watch/test_module_boundaries.py`.
- Live GitHub writes and host changes (creating a scratch repository, running the ruleset PUT or POST commands (N1), editing the host config files, filing the Coder issue) are not done by the implementing session without the owner's explicit go; the tasks produce the commands and drafts. Nothing in this plan pushes to, or talks to, the upstream SuperClaude repository.
Start sha: 8803a76714099cada1e1daffdcdc86d185c02373
Diff against the start snapshot: the full diff (git diff against the start snapshot, then new files in full, then the Codegraph context block) is in the file /home/coder/workspaces/worktrees/IronClaude/issue-900/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/review-input/T9-diff-1-1.md; read all of it
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
