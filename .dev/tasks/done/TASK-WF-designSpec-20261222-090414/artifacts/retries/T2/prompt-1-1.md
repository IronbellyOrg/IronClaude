28313e457e53408ee3b37bab7bbebd38a09177c2
Review one task for spec compliance.

Task brief: ## Task 2: Add `trim_eligible` and `trim_store` with their store-level tests

Depends on: Task 1

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` add `trim_eligible(entry, discovered, now)` and `trim_store(doc, discovered, now, limit=STORE_SIZE_LIMIT)` exactly as `./source.md` section 3.2 specifies. `trim_eligible` evaluates in order: state is `failed`; `launches` is 0 and `consumed_at`, `pending_at`, `operation_id` are all `None`; `backoff_elapsed(entry, now)` (`record.py:628-635`); `discovered is not None` and the issue is not in it. `trim_store` measures `len(serialize_store(doc))`; at or below `limit`, or with `discovered is None`, it returns `(doc, (), size)` with the same object; otherwise it removes every eligible entry in one step and returns the new document, the removed issue numbers ascending, and the re-measured size. It is pure, reads no clock, changes only `entries`, and uses `dataclasses.replace` like the other transitions. In `tests/issue_watch/test_record.py` add a helper that builds a store of an exact byte size by lengthening the absolute `launch_cwd` of a protected entry with ASCII characters (a `failed` entry has `launch_cwd` null and cannot carry the padding; `failed_entry_raw` is at line 114), and these tests: `test_trim_threshold_is_strict_at_byte_exact_stores__w13`, `test_trim_eligible_by_state_and_fields__w13`, `test_trim_backoff_boundary__w13`, `test_trim_discovery_guard__w13`, `test_trim_over_a_mixed_store_keeps_every_protected_entry__w13`, `test_trim_is_pure_idempotent_and_deterministic__w13`, `test_trim_changes_only_entries__w13`, `test_trim_over_a_store_with_nothing_eligible_returns_it_whole__w13`, `test_trim_keeps_the_day_cap_count_at_the_24_h_boundary__w13` and `test_a_trimmed_store_validates_and_loads__w13`.

Acceptance criteria:
- T2.AC1: A store above 1,048,576 bytes seeded with launch-free past-backoff `failed` entries and protected entries is trimmed: the saved size drops, and every `pending`, `launched`, `unknown`, `claimed` and `abandoned` entry, the tombstone included, survives field for field (the mixed-store test seeds about 1,200 `claimed`, 50 of each other protected kind and 600 eligible entries and asserts the result is under the limit).
- T2.AC2: Stores of exactly 1,048,575, 1,048,576 and 1,048,577 bytes, each holding at least one otherwise-eligible entry and loaded through `FileStore.load` first, show that only the last is trimmed.
- T2.AC3: The eligibility test covers every state, every `abandoned` reason, the tombstone, an in-backoff `failed` entry, a `failed` entry with 3 attempts, each protecting field set in turn, and a discovered issue; no case raises `TransitionError`.
- T2.AC4: The backoff test keeps an entry one second before `updated_at` plus 10 minutes and removes it exactly at that time.
- T2.AC5: `discovered=None` removes nothing; an empty `frozenset` counts as a complete read and removes only the eligible entries.
- T2.AC6: `day_cap_count(doc, now)` is equal before and after, at `now` exactly 24 hours after a `consumed_at`, one second before, and with repeated `consumed_log` times; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalar fields are equal; a second call removes nothing; the input document is not mutated; the same object is returned when nothing is removed.
- T2.AC7: The trimmed document passes `validate(_to_raw(doc))` and round-trips through `FileStore.load`.
- T2.AC8: `uv run pytest tests/issue_watch/test_record.py -q` passes (M-1).
Global constraints: ## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.
- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3) (M-1).
Start sha: 28313e457e53408ee3b37bab7bbebd38a09177c2
Diff against the start snapshot: the complete diff (git diff against the start snapshot, plus the full contents of new files, plus the Codegraph context block) is saved in the file .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T2-r1-1.diff; Read that file first. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-821.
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
