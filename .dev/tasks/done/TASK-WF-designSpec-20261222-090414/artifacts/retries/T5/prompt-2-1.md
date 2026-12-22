6d359a57e3c449a49848047c3b81089072ab4420
Review one task for spec compliance.

Task brief: ## Task 5: Add the commit-point tests for the trim and the warning

Depends on: Task 4

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py` add, with the helpers `_run` (line 1882), `_seed_doc` (line 3108), `_warnings_of` (line 9585) and the byte-exact store builder of Task 2: `test_a_cycle_over_the_limit_trims_and_warns_once__w13`, `test_a_discovered_past_backoff_failed_entry_survives_a_trim__w13`, `test_an_empty_discovery_read_trims_eligible_entries__w13`, `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`, `test_a_dry_run_over_the_limit_writes_no_store__w13` and `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13`; and add `exit_for("store_size_limit") == 0` to the exit-code checks beside line 1219. The existing lock test `test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020` (line 2170) already covers the lock; add no new lock test.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/issue_watch/test_cycle.py -q` passes with the six new tests (M-1).
- T5.AC2: A cycle over the limit saves a smaller store and `audit.jsonl` holds exactly one valid `store_size_limit` line with `store_bytes` and `trimmed_entries`, followed by the cycle line. A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6).
- T5.AC3: A discovered, past-backoff `failed` entry that was not examined survives the trim; a successful read with zero results trims eligible entries and keeps every protected entry.
- T5.AC4: A store above the limit with nothing eligible is saved intact, writes one line with `trimmed_entries` 0 and returns the same exit code as the untrimmed store.
- T5.AC5: A dry run over the limit leaves the real `dispatch.json` byte-identical and writes no `store_size_limit` line.
- T5.AC6: A write that fails before the atomic replace (patch `write_prepared_bytes` to raise) keeps the old bytes, ends with `state_dir_unwritable` and logs no warning, checked as `_warnings_of(res.lines, "store_size_limit") == []` because `audit.jsonl` is empty on this path (M-2); the test does not claim rollback for a later `chmod` or directory-sync failure.
Global constraints: ## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.
- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3) (M-1).
Start sha: 6d359a57e3c449a49848047c3b81089072ab4420
Diff against the start snapshot: the complete diff (git diff against the start snapshot, plus the full contents of new files, plus the Codegraph context block) is saved in the file .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T5-r2-1.diff; Read that file first. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-821.
Delta diff from the previous reviewed tree (empty on the first review): saved in .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T5-r2-1.delta.diff (Read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC2 at=tests/issue_watch/test_cycle.py:10552-10698 anchor="A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6)." chk=amiss=y,false=n,harm=n,constraint=n family=ac2-failed-discovery-no-warning fix=add a test in the W13 section that seeds a clean store, runs a cycle whose discovery fails, and asserts dispatch.json is byte-identical and no store_size_limit warning covers="A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6)" first=start origin=new: None of the six new tests runs a failed-discovery cycle, so this AC clause has no test behind it. Parent Read-back: the clause is byte-present at plan line 94.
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
