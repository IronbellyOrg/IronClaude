# Summary: #1774 part 4 of 5: low findings in the core modules

Plan ONLY part 4 of the approved five-part split of issue 1774 (pull request submit audit clean-up). Parts 1 to 3 are merged (pull requests 2039, 2047 and 2053), and this branch starts from the integration branch that holds them.

## Rules

- One pull request for this part, against `integration`, in repository `IronbellyOrg/IronClaude`, with `Refs` for issue 1774 and no closing word. The coordinator takes it in.
- File no follow-up issues and no sub-issues. Fix medium and high review findings in the same pull request; leave the rest as known notes.
- Do not weaken any guard or check, including those parts 1 to 3 added. Where a change could make a check accept something it refuses today, keep the refusal and say so.
- Do not run the whole test suite locally. Run `uv run pytest tests/pr_submit -q` plus any other test file a task names, `make lint`, `make sync-dev && make verify-sync` and `scripts/ruff.sh format --check src/ tests/`.
- Edit under `src/superclaude/` and `tests/`, never under `.claude/`. Keep the diff of code, tests and skill text under 1,500 changed lines; plan records under `.dev/tasks/` are not counted.
- Tests must not need Linux-only paths such as `/proc`.
- The pull request body lists each C-number below with its outcome and commit; a file outside `tests/` and `src/superclaude/` needs one body line with its reason.
- Line numbers may have moved; find each place by its text. Check every statement below against the current code.

The five tasks below are copied from Phase 4 of the approved plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-172334/TASK-WF-issueSummary-20261227-172334.md`.

## Task 10: Parse any repository Python path and fail closed on unknown checks (C-0759, C-0760)

In `src/superclaude/pr_submit/ci.py`, let the two log patterns match any relative `.py` path, excluding absolute paths, `..`, `.venv` and `site-packages`. Make `classify_checks` return clean only when every entry is an object whose bucket is `pass` or `skipping`; anything else not already a finding stays polling, and a payload without `head_sha` stays polling when `wait_sha` is given. Read `scripts/poll-ci-checks.sh` of the skill first and confirm each payload it prints still classifies as before; update `refs/ci-poll.md` if it describes this.

Acceptance criteria:
- Cases in `tests/pr_submit/test_ci_classify.py` for a root-level package path, an unknown bucket and a missing head fail before the change.
- `is_human_gate` and `findings_from_logs` behavior for existing fixtures is unchanged.

## Task 11: Tighten the state machine's argument, gate, repository and package checks (C-0766 to C-0769)

In `src/superclaude/pr_submit/fsm.py`: `parse_args` rejects `--timeout` below `MIN_POLL_INTERVAL`; `run_validation_gates` requires `is True` for every mandatory gate and fails on any present gate that is not `True` (`conflicts.py` calls it and must keep working); `origin_ok` accepts only an empty remainder or `.git`, and `pr_target_ok` requires a `/` before the target in its ends-with branch; `is_cross_cutting` does not count `tests/` paths as a package. Correct the docstrings, and state the 30-second `--timeout` minimum in `src/superclaude/commands/pr-submit.md` and in the skill's `SKILL.md` argument list. `origin_ok` still does not compare the host name: record that part of C-0768 as a known note.

Acceptance criteria:
- One failing-before case each in `test_timeout.py`, `test_validation_gate.py` and `test_pre_pr_checks.py` under `tests/pr_submit/`.
- `--timeout 60` is still accepted and the round limits are unchanged.
- `tests/pr_submit/test_crash_recovery.py`, `test_silence.py` and `test_skill_parse.py` pass.
- Start state: none, launch path unchanged: src/superclaude/pr_submit/fsm.py:151

## Task 12: Fix resume from a folder and crash detection order (C-0770, C-0771)

In `src/superclaude/pr_submit/recovery.py`: given a folder, `resume` uses the single `monitor-run-*.jsonl` in it and raises when there is none or more than one; neither a folder path nor a missing `.jsonl` path creates anything on disk. In `detect_crash_window`, a later `push_initiated` reopens a finalized key only when its `kind` is `fix`, `ci` or absent. For `sync` and `merge` keep today's rule, because `--resume` never retries a re-driven conflict push (`refs/conflict-mechanical.md` of the skill, and the test near the comment "the reused key is already finalized"). Only `push_initiated`, `push_completed` and `push_aborted_or_not_landed` events change a key's state: `terminal_halted` and `push_decision` carry the same key and are ignored.

Acceptance criteria:
- For a `fix` push, initiated, aborted, initiated returns the dangling event; a folder resume returns the real log's state; a missing path creates no folder. All three fail before the change.
- For a `merge` push the same sequence still returns `None`, and a `terminal_halted` record after an unfinished push leaves it dangling.
- `uv run pytest tests/pr_submit -q` passes.

## Task 13: Close the run log's redaction, field and rebuild gaps (C-0772 to C-0774)

In `src/superclaude/pr_submit/run_log.py`: redact the whole value, whatever its type, under a dictionary key that names a secret (password, passwd, secret, api key, token, access key, authorization; A1), never matching `idempotency_key`, `fix_key` or a bare `key`; walk tuples like lists; make the log's own `schema_version` and `event_id` win over the caller's, keeping them first in the written line (a crash recovery test pins that); let `check_idempotent` reuse a private cached state while the log file's size and modification time are unchanged (read them before the contents; `rebuild_state` still returns a fresh object each call), and write the snapshot through a temporary file and `os.replace`. Keep the log format. Two known notes: a re-fold after each write remains, and two processes on one log can still hand out the same event id.

Acceptance criteria:
- Cases in `tests/pr_submit/test_run_log.py` for secrets under `access_key`, `passwd` and, as a list, `token` (A1), a tuple and a caller `event_id` fail before the change. Test values are made-up strings.
- `tests/pr_submit/test_idempotency.py` and `test_static_grep.py` pass, and a write by a second `RunLog` object on the same file is seen by the first.

## Task 14: Remove the unreachable guard, harden the conflict router and share the repeated constants (C-0848, C-0761, C-0872)

Remove the `--depth quick --fix` guard in `src/superclaude/pr_submit/severity_router.py`. In `_router_domain_ok` (`conflicts.py`), reject a non-string `plan_reason` before the membership test. Move the three branch result words and the two round defaults into `models.py` (which imports nothing from the package), keeping the existing names. `conflicts.py`, `recovery.py`, `fsm.py` and `loop_guard.py` import them from `models`; `merge_guard.py` imports the three words from `.conflicts`, its only allowed internal import. Add the three names to `_ALLOWED_INTERNAL` in `tests/pr_submit/test_conflicts_core.py` and correct the import rule in the module docstring of `conflicts.py`. The other repeats the finding lists stay and are a known note.

Acceptance criteria:
- A list given as `plan_reason` returns the default action; this test in `test_conflicts_core.py` fails before the change.
- `tests/pr_submit/test_severity_router.py`, `test_loop_guard.py` and `test_merge_guard.py` pass, and the values are unchanged.

## Revision 1

- Replaces package: TASK-WF-part4Source-20261227-221038 (archived under .dev/tasks/archive/TASK-WF-part4Source-20261227-221038/)
- Review report: .dev/reflect/pre-part4Source-20261227-221512/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part4Source-20261227-221903 (archived under .dev/tasks/archive/TASK-WF-part4Source-20261227-221903/)
- Review report: .dev/reflect/pre-part4Source-20261227-221512/review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-part4Source-20261227-222119 (archived under .dev/tasks/archive/TASK-WF-part4Source-20261227-222119/)
- Review report: .dev/reflect/pre-part4Source-20261227-221512/coordinator-review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-part4Source-20261227-222808 (archived under .dev/tasks/archive/TASK-WF-part4Source-20261227-222808/)
- Review report: .dev/reflect/pre-part4Source-20261227-221512/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
