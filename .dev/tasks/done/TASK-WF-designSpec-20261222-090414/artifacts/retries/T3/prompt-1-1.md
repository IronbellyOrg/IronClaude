b92eda782474c42893a7a86bb32010d7f1deb90c
Review one task for spec compliance.

Task brief: ## Task 3: Register the `store_size_limit` warning in audit.py and update its pins

In `src/superclaude/cli/issue_watch/audit.py` add, following the pattern issue 900 used for `approvers_stale` and `approvers_age_s`: the `REASON_TABLE` row `"store_size_limit": ("warning", 0)` directly after `approvers_stale` (`audit.py:121-126`); `store_bytes` and `trimmed_entries` in the warning key set `_KEYS["warning"]` (`audit.py:395-408`); `"store_bytes": (int, False)` and `"trimmed_entries": (int, False)` in `_TYPES` (`audit.py:412-437`); rules `lambda v: v >= 0` for both in `_RULES` (`audit.py:497-516`); and two keyword parameters `store_bytes: int | None = None` and `trimmed_entries: int | None = None` on `warning_line` (`audit.py:641-675`), passed into its `_optional(...)` call. Without the signature change `Cycle._warn` (`cycle.py:1052-1062`) would raise `TypeError`. See `./source.md` section 3.4. In `tests/issue_watch/test_audit.py` add `store_size_limit` to `EXPECTED_NAMES` after `approvers_stale` (around line 121) and to `EXPECTED_TABLE` (around line 204), change the reason count from 79 to 80 at lines 42, 259, 260 and 263, and add `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13`, modelled on `test_warning_line_approvers_stale__issue900` (line 967).

Acceptance criteria:
- T3.AC1: `REASON_TABLE["store_size_limit"] == ("warning", 0)`, `len(REASON_TABLE) == 80`, and the order of `REASON_TABLE` equals `EXPECTED_NAMES`.
- T3.AC2: A warning line built with `store_bytes` and `trimmed_entries` as integers validates; negative values, strings, `True` and `None` for either key are rejected by `audit.line`; a line built without either key carries neither key.
- T3.AC3: The 27 existing callers of `warning_line` (tests under `tests/issue_watch/` and `_write_reset` in `cli.py:432`) need no edit; `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_audit_reader.py -q` passes.
Global constraints: ## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.
- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3) (M-1).
Start sha: b92eda782474c42893a7a86bb32010d7f1deb90c
Diff against the start snapshot: the complete diff (git diff against the start snapshot, plus the full contents of new files, plus the Codegraph context block) is saved in the file .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T3-r1-1.diff; Read that file first. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-821.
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
