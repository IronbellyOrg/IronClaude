---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-172334
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Fix the audit findings in the pull request submit package, its scripts and its tests (issue 1774)

Source: ./source.md
Goal: all 39 findings of issue 1774 have one recorded outcome (fixed, not a defect, or a known note), and every fixed high or medium finding has a test that fails without the fix.

## Constraints

- Five parts, one per phase. Each part is its own pull request, delivered in order, all inside issue 1774. File no follow-up issues and make no sub-issues (owner, 2026-12-27): where the source allows a follow-up issue, write a known note in the pull request body instead.
- Do not change the review monitor's round limit values, and add no support for non-Python repositories.
- Keep each part's diff under 1,500 changed lines. A file outside the source's allowed list may change only with one line in the pull request body naming the file and the reason.
- Edit under `src/superclaude/` and `tests/`, never under `.claude/`. Do not run the whole test suite locally; run `uv run pytest tests/pr_submit -q` plus any other test file a task names, `make lint`, and `make sync-dev && make verify-sync`.
- Line numbers in the source may have moved; find each place by its text.
- Each part's pull request body lists its findings one per C-number with the outcome and commit, and goes through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. Only the last part may say it fixes issue 1774; earlier parts say Refs.

## Phase 1: Part 1, the three medium code defects

## Task 1: Fail closed in the lock trust gate on every local project reference (C-0705)

In `src/superclaude/pr_submit/conflicts.py`, extend `lock_trust_findings` so that it also reports: a `[tool.uv.workspace]` table; a `[tool.uv.sources]` entry with `workspace = true`; and any requirement string that is a bare local path, or (B2) is `name @ target` with a target that does not start with `https://`, `git+https://` or `git+ssh://`, in `project.dependencies`, `project.optional-dependencies`, `dependency-groups`, `build-system.requires`, `tool.uv.dev-dependencies`, `tool.uv.override-dependencies`, `tool.uv.constraint-dependencies` or (B2) `tool.uv.build-constraint-dependencies`. (B2) A `[tool.uv.sources]` `git` or `url` value that is a `file:` target or a plain path is a local reference too. A wrong value type keeps returning `[LOCK_TRUST_UNREADABLE]`, but an `{include-group = "..."}` table in `dependency-groups` is valid and skipped. New findings come after today's, which keep their order and text: `tool.uv.workspace`, then `tool.uv.sources.<name> (workspace)`, (B2) `tool.uv.sources.<name> (local reference)`, then `<field> (local reference)` in the field order listed above. Update the list of findings in `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md` (the lock trust gate paragraph) to match.

Covers: REQ-1774002

Acceptance criteria:
- New cases in `tests/pr_submit/test_conflicts_core.py` for each new finding fail before the change and pass after it. (B2) They include `demo @ /abs/x` and `demo @ ${PROJECT_ROOT}/x`.
- Git, index and https URL sources (B2) still produce no finding, and the existing test that runs the gate on this repository's `pyproject.toml` still passes.
- `tests/pr_submit/test_conflict_sync_protocol.py` (pins the trust-limit prose) passes.

## Task 2: Allow the local lock file in a repository under a folder named src, and refuse a symlinked lock path (C-0706, B1)

Remove the `"src" in resolved.parts` and `".claude" in resolved.parts` refusals in both `_dest_under_pr_monitor` (`src/superclaude/pr_submit/contract_setup/lockgate.py`) and `_ensure_lock_destination` (`src/superclaude/pr_submit/contract_setup/writer.py`). The exact-path equality check beside each one stays. (B1) In the same change, that check (in `_dest_under_pr_monitor`, and in `_active_root_lock_path` of `writer.py`) must compare the resolved destination with the unresolved `repo_root / _LOCAL_OVERRIDE_REL`, with `repo_root` itself resolved. Today it resolves both sides, so a `.dev/pr-monitor` folder or lock file that a branch makes a symlink into `src/` or `.claude/` matches it.

Acceptance criteria:
- A test in `tests/pr_submit/test_contract_setup_writer.py` with the repository under a parent folder named `src` writes the lock, and fails before the change.
- The existing refusals of `.claude` and `src` destinations inside the repository still pass.
- (B1) Tests in the same file make `.dev/pr-monitor`, and separately the lock file, a symlink into `src/` or `.claude/`: the gate and `write_lock` refuse, and the target is unchanged.
- `LockGate.evaluate` and `write_lock` (the only callers) keep refusing every destination other than `.dev/pr-monitor/detection-contract.locked.md`.

## Task 3: Count conflict markers outside the manifest in the merge finish script (C-0732)

In `src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh`, step 4 counts markers only for manifest paths, so a conflicted file left out of the manifest is never counted. In commit mode, recompute the conflicted paths with `git merge-tree --write-tree --name-only -z --no-messages <HEAD> <base-sha>` (exit 1 means conflicts; any other non-zero exit fails closed) and fail with the existing `markers` reason when one of them is not named in the manifest. Do not count markers in other paths. A path resolved by deletion is already listed in the manifest. Update the finish-gate description in `refs/conflict-mechanical.md` of the same skill.

Acceptance criteria:
- A test in `tests/pr_submit/test_conflict_scripts.py` that stages a conflicted file unchanged and leaves it out of the manifest is refused with `markers`; it commits the markers before the change.
- A clean auto-merge in which each side adds one `=======` line to the same file still finishes.
- `tests/pr_submit/test_conflict_scripts.py`, `tests/pr_submit/test_worktree_scripts.py`, `tests/pr_submit/test_conflict_sync_protocol.py` and `tests/skills/test_worker_contract.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/scripts/finish-merge.sh:265

## Phase 2: Part 2, test quality and unused test data

## Task 4: Make the five stand-in differential tests exercise product code (C-1037)

In `tests/pr_submit/test_gate_helper_differentials.py`, five tests swap a helper for a fake and then call the fake: the ones for `lockgate._paths_resolve`, `lockgate._emission_shape_observed`, `diagnosis._resolve_optional_path`, `diagnosis._stale_blockers` and `validation._negative_control_checks`. After installing the fake, each must call a real product caller (`LockGate.evaluate`, `validate_candidate` or the diagnosis entry point) and assert that the caller's result flips. Keep the test function names that `HELPER_TEST_MAP` (near the top of that test file) lists.

Acceptance criteria:
- For each of the five, breaking the real helper the way its fake does makes the test fail; record the five observed failures in `./artifacts/t4-differentials.md`.
- `uv run pytest tests/pr_submit -q` passes.

## Task 5: Load the five unused test data files (C-0008, C-1568, C-0313 to C-0316, C-1546 to C-1549)

In `tests/pr_submit/test_detection_contract.py`, replace the inline payloads of T-202, T-203, T-211 and T-212 (and T-201 with an emptied copy) with `load_fixture(...)` of `review-clean.json`, `review-with-findings.json`, `review-non-augment.json` and `review-interleaved.json`, and remove the "Phase 10" comments and matching docstring lines. In `tests/pr_submit/test_auggie_fallback.py`, make `test_t1113_decline_at_s5_retrigger_poll_routes_to_fallback` take its inputs and expected values from `rereview-then-decline.json`, and update the comment in `tests/pr_submit/test_loop_guard.py` that names it. No file is deleted. `review-non-augment.json` has no comments while T-211 has one inline comment from another bot: add that comment to the fixture first.

Acceptance criteria:
- `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` shows a loading test for each of the five files.
- The converted tests assert the same results as before and pass.

## Task 6: Make the two weak tests check what their names say (C-1064, C-1065)

In `tests/pr_submit/test_edge_cases.py`, the edge case 16 test passes on the word "behind". No sentence in the skill describes a missing base branch halt, so rename the test to what it checks and assert the exact Wave 0 sentence about a misrouted pull request URL halting. In `tests/pr_submit/test_monitor_arm.py`, make `test_t230_session_close_midpoll_is_resumable` write a mid-poll run log, drop the object, and rebuild the state with `recovery.resume` from the file.

Acceptance criteria:
- Removing the asserted sentence from a copy of the skill text makes the edge case 16 assertion fail.
- The T-230 test fails if the run log rebuild returns a blank state.

## Phase 3: Part 3, low findings in the detection-contract setup code

## Task 7: Stop reading the word issue as proof of findings (C-0762)

In `_expected_result` (`src/superclaude/pr_submit/contract_setup/candidate.py`), stop matching the words "finding" and "issue". Decide `findings` by the same signals `src/superclaude/pr_submit/classifier.py` uses (a `has_findings` flag, a `findings_count` above zero, or an inline comment with a path, line and body), reusing the classifier's helpers for entries by an observed reviewer; keep the `declined` and `polling` branches. An entry with no author no longer counts as the reviewer. `src/superclaude/cli/reflect/commands.py` passes `expected_classifier_result` to validation and must keep working.

Acceptance criteria:
- New cases in `tests/pr_submit/test_contract_setup_evidence.py`: reviewer bodies "No issues found" and "no findings" give `clean`, and an authorless entry is ignored; they fail before the change.
- A review with `has_findings: true` and no inline comment, or with `findings_count: 1`, gives `findings`; validating it with the derived expectation passes.
- `tests/pr_submit/test_contract_setup_questions.py` passes.

## Task 8: Treat a validation report without identity as stale (C-0763)

In `_stale_blockers` (`src/superclaude/pr_submit/contract_setup/diagnosis.py`), add a blocker when the report has no evidence hash, and when a repository or pull request number is known but the report has none. `write_report` in `writer.py` already writes all three fields. In the same module, `_validation_result` accepts only `passed` as a pass (today `ok`, `pass` and `success` also count). Update the empty-report case in `tests/pr_submit/test_gate_helper_differentials.py`.

Acceptance criteria:
- A test in `tests/pr_submit/test_contract_setup_diagnosis.py`: a report holding only `result: ok` diagnoses as stale, and is ready before the change.
- A report written by `write_report` for the same evidence still diagnoses as ready.

## Task 9: Remove the validation checks that cannot fail and anchor the report folder (C-0764, C-0765)

In `src/superclaude/pr_submit/contract_setup/validation.py`, make `pagination_recorded` fail when `pagination_complete` is False and remove `candidate_loads` and `severity_path_recorded`; update the test in `tests/pr_submit/test_contract_setup_validation.py` that names the latter. A candidate that cannot load must still surface as an error. In `writer.py`, `_ensure_report_destination` must require the resolved folder to be inside `<current repository root>/.dev/pr-monitor/probes` (B1: resolve the root, but do not resolve `.dev/pr-monitor/probes` through symlinks), replacing its `.claude` path-part refusal (the anchor refuses `.claude` inside the repository, and a checkout under a `.claude` parent folder must work). `_atomic_write_text` must remove its temporary file when the write fails and `fsync` before the rename.

Acceptance criteria:
- A partial capture validates as `failed`; this test fails before the change.
- A report folder outside the repository that contains the three folder names is refused; this test fails before the change.
- (B1) A `.dev/pr-monitor/probes` that is a symlink into `src/` or `.claude/` is refused.
- `write_report` callers in `src/superclaude/cli/reflect/commands.py` and the tests still write under the probes folder.
- Start state: none, launch path unchanged: src/superclaude/pr_submit/contract_setup/writer.py:119

## Phase 4: Part 4, low findings in the core modules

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

## Phase 5: Part 5, low findings in the shell scripts and one reference file

## Task 15: Require an explicit or origin repository in the five review scripts (C-0834, C-0831)

In the scripts folder of `src/superclaude/skills/sc-pr-submit-protocol/`, remove the `gh repo view` fallback from `poll-augment-review.sh`, `poll-ci-checks.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh` and `set-draft-state.sh`; reject a resolved value that is not `owner/name` with exit 2 and a request for `--repo`. In `poll-ci-checks.sh`, reject a `--pr` that is not a positive integer, including a missing value, with exit 2 and a message. Update the tests in `tests/pr_submit/test_static_grep.py` that require the fallback, and `refs/ci-poll.md`. In the Wave 0 bullet of `SKILL.md`, replace the `gh repo view --json nameWithOwner` fallback with a halt when origin has no URL, and update any `tests/skills/test_worker_contract.py` entry that quotes that line.

Acceptance criteria:
- With no origin remote and a stub `gh`, each script exits 2 and writes nothing; `--pr None` exits 2 with a message. These tests fail before the change.
- `tests/pr_submit/test_codex_reviews.py`, `test_conflict_sync_protocol.py` and `tests/skills/test_worker_contract.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:36

## Task 16: Fetch the real base tip and never post a reply twice (C-0832, C-0833)

In `probe-merge.sh`, fetch `+refs/heads/$BASE:refs/remotes/origin/$BASE`. In `reply-resolve-thread.sh`, extend the existing thread query with an aliased field for the last 20 comments (`body`, `viewerDidAuthor`); when a comment by the caller equals the body file's text with trailing whitespace removed from both, skip the post. Then resolve, unless `--no-resolve` was given (then exit 0 without posting). A response without that field fails closed like the other missing fields, so update the query stubs in `tests/pr_submit/test_codex_reviews.py` and `test_cosmos_poll.py`. The latter is outside the allowed list; the pull request body line says it fakes the thread query this script reads (A3). Update `refs/thread-reply.md`.

Acceptance criteria:
- In a clone with a narrowed fetch rule the probe reports against the new base tip; this test in `test_conflict_scripts.py` fails before the change.
- A retry after a failed resolve posts no second reply; this test in `test_cosmos_poll.py` (A3) fails before the change.
- `test_codex_reviews.py`, `test_cosmos_poll.py` (A3), `test_worktree_scripts.py` under `tests/pr_submit/` and `tests/skills/test_worker_contract.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh:131

## Task 17: Replace the stale line-number citations (C-0943)

In `src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md`, cite the troubleshoot skill's sections by name with the installed path `~/.claude/skills/sc-troubleshoot-protocol/`, and remove both line ranges.

Covers: REQ-1774001, REQ-1774003, REQ-1774004, REQ-1774005

Acceptance criteria:
- Every cited section name exists in the troubleshoot skill files.
- `tests/commands/test_impact_command.py` and `tests/unit/test_cli_install.py` pass.
- Across the five pull request bodies each of the 39 C-numbers has one outcome (fixed with its commit, not a defect with the line, or a known note), written in this part's body as one complete list.
- No file was removed, moved or merged; if one was, its body shows the reference search run before the change.
- `uv run pytest tests/pr_submit -q`, `make lint` and `make sync-dev && make verify-sync` pass, the staged files are within the allowed list or explained, and the pull request URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.
