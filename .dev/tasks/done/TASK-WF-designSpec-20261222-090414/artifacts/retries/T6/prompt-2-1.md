f971469eb6bd1dc238443e054b97f253f0e0a013
Review one task for spec compliance.

Task brief: ## Task 6: Add the launch-safety, re-arm, replay and coordinator tests

Depends on: Task 4

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py` add `test_a_trim_launches_nothing_for_protected_entries__w13`, `test_the_first_returning_cycle_makes_the_same_launcher_calls__w13`, `test_the_attempt_count_restart_is_the_documented_difference__w13`, `test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour__w13`, `test_the_rearm_still_works_after_a_trim__w13` (reuse `_claimed_run`, line 6335) and `test_the_unknown_replay_still_runs_after_a_trim__w13` (reuse the `gate_open` fixture, line 8417). In `tests/issue_pipeline/test_discover.py` add `test_claims_are_identical_before_and_after_a_trim__w13`. See `./source.md` sections 5 and 7.

Acceptance criteria:
- T6.AC1: With discovered `claimed`, `launched`, `unknown`, tombstone and `pending_orphan` entries plus many eligible ones, the trimmed cycle makes no launcher call and every reason stays `already_dispatched`.
- T6.AC2: With a fixed clock, a removed issue that returns makes the same launcher calls in its first returning cycle as the untrimmed store; the test claims no more than that first cycle.
- T6.AC3: A `failed` entry with 2 attempts is trimmed, the issue returns and fails once more: the result is attempts 1, not the tombstone, and the test asserts that documented difference.
- T6.AC4: Removal at 10:10 and rediscovery with the clock at 10:09 asserts the documented first launch inside what would have been the backoff, and does not assert equality with the untrimmed store.
- T6.AC5: An Implement move still re-arms and launches once with the day-cap count unchanged; the `unknown` entry is still replayed; coordinator discovery (`discover.py:216-219`, `396-403`) lists the same `claimed` entries before and after a trim.
- T6.AC6: `uv run pytest tests/issue_watch tests/issue_pipeline -v` passes (M-1).
Global constraints: ## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.
- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3) (M-1).
Start sha: f971469eb6bd1dc238443e054b97f253f0e0a013
Diff against the start snapshot: the complete diff (git diff against the start snapshot, plus the full contents of new files, plus the Codegraph context block) is saved in the file .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T6-r2-1.diff; Read that file first. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-821.
Delta diff from the previous reviewed tree (empty on the first review): saved in .dev/tasks/to-do/TASK-WF-designSpec-20261222-090414/artifacts/diffs/T6-r2-1.delta.diff (Read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T6.AC6 at=tests/issue_pipeline/test_approval_record.py:299-315 anchor="`uv run pytest tests/issue_watch tests/issue_pipeline -v` passes" chk=amiss=y,false=n,harm=n,constraint=n family=gate-run fix=save the change in a scratch clone and rerun the command there, record the passing run as evidence covers="uv run pytest tests/issue_watch tests/issue_pipeline -v passes (M-1)" first=start origin=new: The existing test test_the_watcher_record_module_is_not_edited fails while record.py has changes that are not saved in a commit, so the command does not pass in the worktree. Parent Read-back: the AC clause is byte-present in plan line 114; the failure is real.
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
