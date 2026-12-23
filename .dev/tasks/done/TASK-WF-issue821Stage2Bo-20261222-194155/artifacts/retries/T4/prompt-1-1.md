da4d14b6c59e34c238f8e7496bc29fb04c7604a9
Review one task for spec compliance.

Task brief: ## Task 4: Give the `store_size_limit` warning one more integer key

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/audit.py` add the optional integer key `compacted_entries` to the `store_size_limit` warning, beside `store_bytes` and `trimmed_entries` added by pull request 1611: the warning key list (`audit.py:407-408`), the type table (`audit.py:440-441`, `(int, False)`), the rule table (`audit.py:521-522`, `lambda v: v >= 0`) and the parameters of `warning_line` (`audit.py:663-664`) with their pass-through into the optional fields (`audit.py:683-684`). No new reason is added: `REASON_TABLE` keeps its 80 names, and `store_size_limit` (`audit.py:127`) stays `("warning", 0)`. In `tests/issue_watch/test_audit.py` extend the pull request 1611 test `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13` or add `test_store_size_limit_accepts_the_compaction_count__w13s2`: valid values, a negative value, a string, `True` and `None` for the new key, and a line that omits it.

Acceptance criteria:
- T4.AC1: `warning_line(..., reason="store_size_limit", store_bytes=5, trimmed_entries=0, compacted_entries=2)` passes the audit checks, and the same call with a negative, string or boolean count is rejected.
- T4.AC2: The count of reason names and the exit code of `store_size_limit` are unchanged; `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_audit_reader.py -q` passes.
Global constraints: ## Constraints

- Scope is the watcher store, its cycle and the coordinator reader: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, `src/superclaude/cli/issue_pipeline/discover.py`, their tests, and the two design documents `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`. Production code of `src/superclaude/cli/issue_watch/dispatch.py` and `cli.py` is not changed. Out of scope: the state-folder filesystem check, the runbook rewrite, per-issue audit lines, a throttle for the warning, a `status` key, an in-flight cap, and any rule that removes or compacts a `pending`, `launched`, `unknown` or `failed` entry, or an `abandoned` entry that has `pending_at`.
- Chosen defaults, owner-reviewable (the pull request body says so in these words): `docs/designs/issue-watcher.md:906` says the rule for when a claimed entry or tombstone is finished needs an owner decision, and this plan makes it conservatively so the pull request can be reviewed. First, the completion record lives inside `dispatch.json` as schema 4, not in a separate file. Second, a tombstone is finished at once (it carries no launch history). Third, a `claimed` entry is finished when its issue is absent from a complete discovery read and `now - updated_at` is at least `COMPACT_CLAIMED_AGE` (30 days). Fourth, a row is never dropped, so the file can still pass 1 MiB with rows alone; the `store_size_limit` warning then keeps reporting it. The age is a constant and a test names it. Compaction runs only while the saved file is above `STORE_SIZE_LIMIT`.
- Invariants every task keeps, each pinned by a test: an issue number is a key of at most one of `entries` and `completed`; `day_cap_count(doc, now)` is equal before and after every compaction; the new record functions are pure (no I/O, no clock, no mutation of their input, the same object back when nothing changes); a dry run never saves the store and never compacts, and a row turned back into an entry during a dry run stays in memory; a compact tombstone makes the cycle decide exactly as the full tombstone did; `reset N --forfeit-guarantee` removes a compact tombstone and refuses a compact claimed row, as it refuses a claimed entry today; no row is ever removed except by `reset` of a tombstone row or by a transition that writes the full entry back.
- Known lost evidence, to be documented and tested, not hidden: the entry turned back from a `claimed` row carries no launch folder, launch prompt, operation id or launch times; it keeps the approval event id, the claim time and the re-arm floor. It also loses `approver_id` and `approved_at`; tests assert both are None (R2:R2-3). Seen by the coordinator it is listed as a `report` row (word `level-unknown`), or as `governed` or `unadopted` when a kept prompt line exists for the issue.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`. Test names carry the suffix `__w13s2`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Gates belong to the executor: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done, and a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (M-1). One existing test, `tests/issue_pipeline/test_approval_record.py::test_the_watcher_record_module_is_not_edited` (lines 299-315), runs `git diff --stat HEAD` on `record.py` and so fails in any working tree where that file is edited and not yet saved in a commit. The acceptance runs of Tasks 1 to 11 therefore name that test in a `--deselect`, and the final gate runs it in a scratch copy that holds the change in a commit, with both results recorded by the executor.
Start sha: da4d14b6c59e34c238f8e7496bc29fb04c7604a9
Diff against the start snapshot: the complete diff (git diff against the start snapshot, plus the full contents of new files, plus the Codegraph context block) is saved in the file .dev/tasks/to-do/TASK-WF-issue821Stage2Bo-20261222-194155/artifacts/diffs/T4-r1-1.diff; Read that file first. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-821.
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
