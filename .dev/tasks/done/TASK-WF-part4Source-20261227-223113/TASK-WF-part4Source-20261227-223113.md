---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part4Source-20261227-223113
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 4 of issue 1774: low findings in the core modules

Source: ./source.md
Goal: the part 4 findings (C-0759 to C-0761, C-0766 to C-0774, C-0848, C-0872) each have one recorded outcome, and each behavior change has a test that fails without it.

## Constraints

- One pull request against `integration` in `IronbellyOrg/IronClaude`, using `Refs` for issue 1774 and no closing word. The coordinator takes it in.
- File no follow-up issues and no sub-issues. Fix medium and high review findings in the same pull request; leave the rest as known notes.
- Do not weaken any guard or check. Two source items remove or narrow something, and the pull request body says so: C-0848 removes a `raise` that no input can reach; C-0769 stops counting a path under `tests/` as a package, so a change that touches files under `tests/` plus files of only one other group (one package under `src/superclaude/`, or one folder such as `scripts` or `.github`) is no longer cross-cutting, whether or not the test belongs to that file and also when the test file is a shared helper. The five-file rule and the shared-marker rule (which includes `conftest`) stay.
- Do not run the whole test suite locally. Run `uv run pytest tests/pr_submit -q`, `make lint`, `make sync-dev && make verify-sync` and `scripts/ruff.sh format --check src/ tests/`.
- Edit under `src/superclaude/` and `tests/`, never under `.claude/`. Keep the diff of code, tests and skill text under 1,500 changed lines; plan records under `.dev/tasks/` are not counted.
- Tests must not need Linux-only paths.
- The pull request body lists each C-number with its outcome and commit, states the C-0769 change in the words above, and states that log lines can now name any relative `.py` file in the repository, except those under `.claude/` or `.github/`, as a place for auto-fix.

## Phase 1: Part 4, core modules

## Task 1: Parse any repository Python path and fail closed on unknown checks (C-0759, C-0760)

In `src/superclaude/pr_submit/ci.py`, extend `_RUFF_LINE` and `_PYTEST_LINE` beyond `src/` and `tests/` without changing what parses today. (1) Where today's pattern matches, report today's path, except that a relative folder prefix directly before the match (an unbroken run of letters, digits and `_ . - + @ /`) is kept, without a leading `./`, only when the line is not absolute (R1); the line is absolute when that run, or any such run earlier in the same tab-separated field, starts with `/`, so a space inside a folder name does not hide it (R1); so an absolute in-repo path, a folder with spaces or brackets and attached text such as `##[error]` parse as today. (2) A line with no such match also gives a finding for a relative `.py` path made of those characters. In both cases drop the finding when a part of the reported path, or of the non-space token holding the match, equals `..`, `.venv`, `site-packages`, `.claude` or `.github` (R2), or the token holds `://`, and in case (2) when the line is absolute (R1). Make `classify_checks` return clean for a non-empty list only when every entry is an object whose bucket is `pass` or `skipping`; the pending and findings rules keep their order, and every other case stays polling. A payload without `head_sha` stays polling when `wait_sha` is given; this includes an empty list and a non-dict payload, which otherwise keep today's answers. `scripts/poll-ci-checks.sh` of `sc-pr-submit-protocol` prints `head_sha` empty only with no checks and `state: polling`. State the two new rules in the skill's `refs/ci-poll.md` where it describes `classify_checks`.

Acceptance criteria:
- Cases in `tests/pr_submit/test_ci_classify.py` for a root-level package path, an unknown bucket, a non-object entry and a missing head (also an empty list and a non-dict payload, each with `wait_sha`) fail before the change.
- A log line gives no finding for: an absolute path outside `src/` and `tests/`, a `..` part, a `.venv` path, a `site-packages` path, a `.claude/` path, a `.github/` path (also when `src/` or `tests/` follows inside them), and a web address ending in `.py`. It also gives none for `##[error].claude/hooks/x.py:3:1: F401` (R2) or `/home/a b/r/pkg/x.py:3:1: F401` (R1).
- `##[error]src/a.py:3:1: F401`, `./src/a.py:3:1:`, `/home/runner/work/r/r/src/a.py:3:1:`, `/home/a b/r/tests/a.py:3: ` and `src/app/[id]/page.py:3:1:` give the same path as today.
- `tests/pr_submit/test_ci_classify.py` passes with the existing `is_human_gate` and `findings_from_logs` cases unchanged.

## Task 2: Tighten the state machine's argument, gate, repository and package checks (C-0766 to C-0769)

In `src/superclaude/pr_submit/fsm.py`: `parse_args` rejects `--timeout` below `MIN_POLL_INTERVAL`; `run_validation_gates` requires every mandatory gate to be `True` itself and fails on any present gate that is not `True` (`conflicts.py` calls it); `origin_ok` accepts a remainder that is empty or exactly `.git`, after the existing trailing-slash strip; `pr_target_ok` requires a `/` before the target in its ends-with branch; `is_cross_cutting` does not count a path under `tests/` as a package (the exact effect is in Constraints). Correct the docstrings, and state the 30-second `--timeout` minimum in `src/superclaude/commands/pr-submit.md` and in the skill's `SKILL.md` input table. `origin_ok` still does not compare the host name: that part of C-0768 is a known note.

Acceptance criteria:
- A failing-before case each in `tests/pr_submit/test_timeout.py`, `test_validation_gate.py` (a truthy non-boolean result) and `test_pre_pr_checks.py` (a `.github`-style suffix, and a URL that ends in the target without a `/`).
- A source file with its test, a source file with an unrelated test, a source file with a shared helper under `tests/`, and a `scripts/` or workflow file with a test are not cross-cutting; two source packages, five files and a `conftest.py` change still are.
- `--timeout 60` is still accepted and the round limits are unchanged.
- `tests/pr_submit/test_crash_recovery.py`, `test_silence.py`, `test_skill_parse.py` and `test_conflicts_core.py` pass.
- Start state: none, launch path unchanged: src/superclaude/pr_submit/fsm.py:151

## Task 3: Fix resume from a folder and crash detection order (C-0770, C-0771)

In `src/superclaude/pr_submit/recovery.py`: given an existing folder, `resume` reads the single `monitor-run-<PR>.jsonl` in it and raises when there is none or more than one; a path that does not exist raises `FileNotFoundError`; neither creates anything on disk. `tests/pr_submit/test_monitor_arm.py` calls `resume` with a log path. In `detect_crash_window`, a later `push_initiated` reopens a finalized key only when its `kind` is `fix`, `ci` or absent. For `sync` and `merge` keep today's rule. Only `push_initiated`, `push_completed` and `push_aborted_or_not_landed` change a key's state, as today. In `refs/conflict-mechanical.md` of `sc-pr-submit-protocol`, limit to `sync` and `merge` the two sentences saying `--resume` does not retry a failed re-drive (section 10 bullet, `push_failed` row), and say a failed `fix` or `ci` re-drive is found dangling again and gets the same remote check; state the reopen rule in the `detect_crash_window` docstring (F4).

Acceptance criteria:
- For a `fix` push, initiated, aborted, initiated returns the dangling event; a folder resume returns the real log's state; a missing path creates no folder. All three fail before the change.
- For a `merge` push the same sequence still returns `None`, and a `terminal_halted` record after an unfinished push leaves it dangling.
- `tests/pr_submit/test_crash_recovery.py`, `test_monitor_arm.py` and `test_augment_review_remediation.py` pass.

## Task 4: Close the run log's redaction, field and rebuild gaps (C-0772 to C-0774)

In `src/superclaude/pr_submit/run_log.py`: redact the whole value, whatever its type, under a dictionary key that names a secret. A key names a secret when, lowercased with `-` read as `_`, it contains `password`, `passwd`, `secret`, `api_key`, `apikey`, `token`, `access_key`, `accesskey` or `authorization`. It must not match the shorter `authoriz`: `fsm.py` logs an `authorized` flag that has to stay readable. `idempotency_key`, `fix_key` and a bare `key` never match, and neither does `degraded_tokens` (the warning names the skill copies into the run log). Walk tuples like lists. The log's own `schema_version` and `event_id` win over the caller's and stay first in the written line. Let `check_idempotent` reuse a private cached state while the log file's size and modification time are unchanged (read them before the contents; `rebuild_state` still returns a fresh object each call). Write the snapshot through a temporary file and `os.replace`, removing the temporary file when the write fails. Keep the log format. Two known notes: a re-fold after each write remains, and two processes on one log can still hand out the same event id.

Acceptance criteria:
- Cases in `tests/pr_submit/test_run_log.py` for secrets under `access_key`, `passwd` and, as a list, `token`, inside a tuple, and a caller `event_id` fail before the change. Test values are made-up strings.
- `authorized`, `idempotency_key`, `fix_key` and `degraded_tokens` values are written unchanged.
- A caller `schema_version` does not replace the log's own (fails before the change).
- A second `check_idempotent` on an unchanged log does not read the log file again, and a call after an append does (the first part fails before the change).
- When `os.replace` raises during `materialize_snapshot`, the old snapshot stays and no temporary file is left (fails before the change).
- A write by a second `RunLog` object on the same file is seen by the first.
- `tests/pr_submit/test_idempotency.py`, `test_static_grep.py` and `test_crash_recovery.py` pass.

## Task 5: Remove the unreachable guard, harden the conflict router and share the repeated constants (C-0848, C-0761, C-0872)

Remove the `--depth quick --fix` `raise` in `route` (`src/superclaude/pr_submit/severity_router.py`); `decision` is only ever one of the three module constants. In `_router_domain_ok` (`conflicts.py`), return False for a `plan_reason` that is not a string, before the membership test. Move the three branch result words and the two round defaults into `models.py` (which imports nothing from the package). `conflicts.py`, `recovery.py`, `fsm.py` and `loop_guard.py` import them from `models`, each keeping its existing public names; `merge_guard.py` imports the three words from `.conflicts`, its only allowed internal import. Add the three words' names to `_ALLOWED_INTERNAL` in `tests/pr_submit/test_conflicts_core.py` and correct the import rule in the module docstring of `conflicts.py`. Re-export `HARD_CAP_MAX_ROUNDS` explicitly in `loop_guard.py`, which does not use it itself, and correct the import rule in the `merge_guard.py` docstring and comment. The other repeats the finding lists stay and are a known note.

Depends on: Task 3

Acceptance criteria:
- A list given as `plan_reason` returns the default action; this test in `test_conflicts_core.py` fails before the change.
- `tests/pr_submit/test_severity_router.py` still asserts that no route is `--depth quick --fix`, and it, `test_loop_guard.py`, `test_merge_guard.py` and `test_conflicts_core.py` pass with the values unchanged.
- A test reads the package sources and finds the three branch words and the two round defaults assigned a literal only in `models.py` (fails before the change).
- `uv run pytest tests/pr_submit -q` and the other checks in Constraints pass.
