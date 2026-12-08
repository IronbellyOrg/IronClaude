8beae82a55c0ff01c6dede56afca9b59fbbcf5ac
Review one task for spec compliance.

Task brief: ## Task 4: Add the `approvers_source` config key to `load_config`

Depends on: Task 2

In `src/superclaude/cli/issue_watch/cycle.py`, add `approvers_source` to `_TOP_KEYS` (cycle.py:59) and to `load_config` (cycle.py:208). The value is an object with exactly the keys `repo`, `branch` and `path`, parsed into a new frozen dataclass `ApproversSource`. `repo` must pass `github.valid_repo`; `branch` must be a plain branch name (non-empty, no `*`, `~`, `..`, whitespace or control character, not starting with `refs/` or a dash); `path` must be relative, contain no `..` and no leading `/`, start with `.github/issue-watch-approvers/` and end with `.txt`. Exactly one of `approvers_file` and `approvers_source` must be present, so the check at cycle.py:293 changes: `Config.approvers_file` (cycle.py:111) becomes `Path | None` and a new `Config.approvers_source: ApproversSource | None` is added. Until Tasks 6 to 8 land, a source-mode config only loads; file-mode behaviour is unchanged. Uses of `config.approvers_file` that must handle None are fixed in Task 6 (`validate_setup`, cycle.py:422), Task 8 (`check_config_command` cli.py:245-252, `_load_stage_inputs` issue_pipeline/cli.py:583-584, `_load_claim_inputs` issue_pipeline/cli.py:836-837) and Task 9 (generate.py:230).

Acceptance criteria:
- T4.AC1: Tests in `tests/issue_watch/test_cycle.py` show: a config with only `approvers_file` loads as today; a config with only a valid `approvers_source` loads with the parsed fields; both keys, or neither key, give `config_invalid`; a bad repo, a branch such as `refs/heads/x`, `a..b` or `-x`, a path outside `.github/issue-watch-approvers/`, a path with `..`, a path not ending in `.txt`, a missing subkey and an unknown subkey each give `config_invalid`.
- T4.AC2: `make_config` in `tests/issue_watch/conftest.py` still builds file-mode configs without change, and the existing config tests pass unchanged.
Global constraints: ## Constraints

- Open owner decisions (not answered on issue 900 as of this plan). The plan uses the recommendation as its default and names the tasks that read the answer: trusted branch is `integration` (recommended; read by Task 9); the limit for using a last-known-good copy is 3600 seconds (recommended; read by Task 6); the ruleset form is the code-owner-review form unless the Task 1 evidence says otherwise (read by Task 11). The plan is not implemented before the owner answers these three.
- Build on issue 753 (PR 1167, merged 2026-12-03): maintainers and admins already approve through the role read each cycle (`approver_roles` set to "on"), and an empty approvers list is already valid when roles are on. That behaviour stays. The "holds no id" refusal of this issue therefore applies only when `approver_roles` is off.
- Fail closed means: when the fresh list is unusable (fetch failed, text invalid, no id with roles off) the watcher uses a cached last-known-good copy only if it is not older than the stale limit, writes an `approvers_stale` audit line, and otherwise accepts no approval by stopping the cycle with a closed reason.
- The config file that names the source stays a local file, and the cached copy is a local file the same user can edit. The stale limit only bounds how old an untampered cached copy may be; it does not stop a same-user edit of the cache, because the fetch time is stored in that file. Hardening this is not part of this plan.
- Out of scope: the shared owner GitHub login (issues 722 and 928) and the Free-plan limit for private repositories (issue 839).
- Exactly one added GitHub read per cycle, counted as a shared call (`CallBudget.spend_shared`), so the budget work of issues 817 and 815 can account for it.
- Python work uses UV only: `uv run pytest tests/issue_watch -v`, `uv run pytest tests/issue_pipeline tests/org_rulesets -v`, and `make lint`. Code stays inside the import rules pinned by `tests/issue_watch/test_module_boundaries.py`.
- Live GitHub writes and host changes (creating a scratch repository, running the ruleset PUT or POST commands (N1), editing the host config files, filing the Coder issue) are not done by the implementing session without the owner's explicit go; the tasks produce the commands and drafts. Nothing in this plan pushes to, or talks to, the upstream SuperClaude repository.
Start sha: 8beae82a55c0ff01c6dede56afca9b59fbbcf5ac
Diff against the start snapshot: the full diff (git diff against the start snapshot, then new files in full, then the Codegraph context block) is in the file /home/coder/workspaces/worktrees/IronClaude/issue-900/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/review-input/T4-diff-1-1.md; read all of it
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
