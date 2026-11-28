---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261128-133222
version: "1"
priority: Medium
created_date: "2026-11-28"
---

# Fix sweep worker classification and collection for large Runs (issue 766)

Source: ./source.md
Goal: A `/sc:sweep` over a large Run no longer reports finished workers as "could not determine" because of a false absolute contract path, an incomplete transcript tail, or the 50-show, one-page collection ceiling; coverage gaps stay reported explicitly.

## Constraints

- Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.

## Phase 1: Stop false absolute contract paths

## Task 1: Skip relative prose contract paths during extraction

In `src/superclaude/cli/sweep/probes.py`, change `_CONTRACT_PATH_RE` and `_QUOTED_CONTRACT_RE` (used by `_contract_candidates`) so a match must start at a path boundary: a relative token such as `.dev/issuecleanup/x/return-contract.yaml` no longer yields the false absolute `/issuecleanup/x/return-contract.yaml`. The relative token is skipped (the smallest correction the source permits); it is not resolved against the worker worktree. Flag-style report folders still resolve through `report_folders` in `src/superclaude/cli/sweep/models.py`, unchanged. Add tests to `tests/sweep/test_probes_allowlist.py` next to `test_relative_report_dir_resolves_against_the_worker_worktree`.

Acceptance criteria:
- A task or body text holding a relative `.dev/.../return-contract.yaml` produces no candidate path, and no source note is forced for it.
- A real absolute path, a quoted absolute path with spaces, and a path followed by punctuation still produce the same candidates as before; a repeated candidate is listed once; an absolute path outside the permitted roots is still rejected by `_read_contracts`.
- `_contract_for` in `src/superclaude/cli/sweep/classify.py` is unaffected: with no worktree and with several workers sharing one worktree, each worker still gets only its own contract or none (shared-worktree fixture added to `tests/sweep/test_classify.py`).
- `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_classify.py` passes.

## Phase 2: Owner decisions

## Task 2: Record the owner's ruling on tail-only evidence (decision A)

Decision A (an incomplete transcript tail, `NOTE_TAIL_ONLY` and `NOTE_WINDOW_NOT_OBSERVABLE` forced in `_join_path_b` and applied by `_force_unknown` in `classify_all`, `src/superclaude/cli/sweep/classify.py`, against a worker that independent evidence already proves finished) was ruled on by the owner on 2026-11-28: Yes, the downgrade option. The ruling is recorded in `./artifacts/decision-tail-evidence.md`; this task is complete when that file exists. Task 4 must also say which cause of `NOTE_WINDOW_NOT_OBSERVABLE` the ruling covers: the owner was asked only about tail completeness, so a complete-tail, unobservable-window join stays unknown.

Acceptance criteria:
- `./artifacts/decision-tail-evidence.md` exists and states the owner's answer and its date.
- No source or test file is changed by this task.

## Task 3: Record the owner's ruling on cursor paging and the fixed templates (decision B)

Decision B (how worker-list paging fits `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py`, which keeps ten exact templates validated by `check_orca_argv`; the current worker-list template has no limit or cursor) was ruled on by the owner on 2026-11-28: option A. Add one narrowly validated read-only worker-list form that takes a cursor (and limit). The ruling and the value rules are recorded in `./artifacts/decision-cursor-paging.md`; the rules copy the cursor checks of `src/superclaude/cli/observe/adapter.py` (non-empty string, no leading `-`, no NUL byte, byte cap, passed as a separate argument) and the page cap and repeated or lost cursor refusal of `src/superclaude/cli/sweep/ledger.py` (`_fetch_workers`). This task is complete when that file exists.

Acceptance criteria:
- `./artifacts/decision-cursor-paging.md` exists, names option A and its date, and lists the exact allowed argument form and value rules.
- No source or test file is changed by this task.

## Phase 3: Transcript-evidence precedence

## Task 4: Apply the ruled tail-evidence policy in classification

Depends on: Task 2

Per `./artifacts/decision-tail-evidence.md`, change `_join_path_b` and `classify_all` in `src/superclaude/cli/sweep/classify.py` and the finished-rule branch that `_force_unknown` currently overrides. If the ruling keeps the override, make no source change and instead add tests pinning that decision. If the ruling downgrades it, a row matched by the finished rule on independent evidence keeps its class and gains an informational note; rows with conflicting, unreadable or ambiguous evidence, an ambiguous join (`NOTE_SEVERAL_ROWS`), or no independent proof stay unknown. Revise `test_path_b_incomplete_tail_has_no_session_start` and the multiple-dispatch tail tests in `tests/sweep/test_classify.py` deliberately rather than adding contradicting tests. Check how `src/superclaude/cli/sweep/report.py` prints the new note.

Acceptance criteria:
- Test with two workers sharing one transcript pane: the independently proven finished worker follows the ruling, and the unproven worker stays unknown.
- Test with contradictory evidence (settled Orca status but an open contract, or the reverse) stays unknown under either ruling.
- `report.py` output and the JSON classification agree for the changed rows (`tests/sweep/test_report.py` passes).
- `uv run pytest tests/sweep/test_classify.py tests/sweep/test_report.py` passes.

## Phase 4: Bounded full collection

## Task 5: Follow worker-list pages under a bounded, validated rule

Depends on: Task 3

Per `./artifacts/decision-cursor-paging.md`, change `_orca_reads` in `src/superclaude/cli/sweep/probes.py` (the `worker-list` call, `WORKER_LIST_PAGE`, `_OrcaState.truncated`). If a new form is approved, add it to `ALLOWED_ORCA` and `check_orca_args` with strict value validation (cursor shape and length, limit range); follow pages until `hasMore` is false, with a page limit, refusal of a missing or repeated cursor, duplicate worker ids merged, and the 90-second Budget still enforced. If paging is not approved, keep one page and make any worker beyond it an explicit coverage gap in the source rows. Update `tests/sweep/test_probes_allowlist.py` (`test_collect_worker_list_source_rows_and_truncated` and the exact-template pinning tests) deliberately.

Acceptance criteria:
- Fixtures with 101 and 250 workers, and with several Runs, collect all workers when paging is approved, or report the exact unread count when it is not.
- Malformed, repeated and missing cursors, duplicate worker ids, a timeout mid-paging and an exhausted Budget each end in a reported partial coverage row, never a silent drop.
- `check_orca_args` refuses any cursor or limit value outside the validated form and every form not approved; the other templates are unchanged.
- `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_readonly.py tests/sweep/test_git_config_hole.py` passes.

## Task 6: Size worker detail reads by worker count and read them in a small parallel pool

Depends on: Task 5

In `src/superclaude/cli/sweep/probes.py`, replace the fixed 50-show default of `Budget` and its split in `Budget.share_shows` / `_show_demand` with a demand based on the deduplicated workers collected in Task 5, still bounded by the Budget time limit. Read `worker-show` details for `_run_rows` in a small thread pool (a requested option, not a verified speed-up), with the Budget accounting synchronized and results merged in worker-list order. Revise `test_60_rows_give_50_worker_show_and_bound_reached_10` and `test_two_runs_of_40_rows_get_25_shows_each` in `tests/sweep/test_probes_allowlist.py`.

Acceptance criteria:
- A 101-worker and a 250-worker fixture get one detail read per worker with unique dispatch id (duplicate rows that disagree keep today's no-show handling) when time allows; shows left unread at the time limit are reported as unscanned with the existing reason text.
- Sequential and parallel reads produce identical `OrcaObservation` rows for the same fixture, in the same order.
- The Budget call and show counts are exact under concurrent reads (test with a fake runner and a barrier).
- `uv run pytest tests/sweep/test_probes_allowlist.py` passes.

## Phase 5: Whole-package regression and live acceptance

## Task 7: Run the entry-point, report, ledger and read-only regression checks

Depends on: Task 1, Task 4, Task 6

Confirm the combined change keeps explicit-Run and bound-Run precedence, saved-ledger fallback and missing-ledger errors (`tests/sweep/test_cli_contract.py`, `tests/sweep/test_ledger_input.py`), report headers and coverage output (`tests/sweep/test_report.py`), and read-only behaviour (`tests/sweep/test_readonly.py`, `tests/sweep/test_git_config_hole.py`), plus the adjacent `tests/run_ledger/`. Fix any fallout in `src/superclaude/cli/sweep/` or `tests/sweep/`. Then run `make test`, `make lint` and `make verify-sync` (B1). Write the commands and results to `./artifacts/regression-results.md`.

Acceptance criteria:
- `uv run pytest tests/sweep tests/run_ledger` passes.
- `make test`, `make lint` and `make verify-sync` pass (B1).
- `./artifacts/regression-results.md` lists each command run and its outcome.
- A search of `src/superclaude/cli/sweep/` shows no write call added to the collector path (`probes.py`, `classify.py`, `commands.py` `run`).

## Task 8: Write the live acceptance check for the coordinator

Depends on: Task 7

Write `./artifacts/live-acceptance.md` for the coordinator or person session (WC-16 in `src/superclaude/core/WORKER-CONTRACT.md` keeps the sweep read there): the exact `/sc:sweep` invocation against a large live Run, the fields to record (worker count collected, coverage rows, unknown count, which rows changed class, wall time), and the statement that the old 99 of 100 figures are not an expected baseline. This worker does not run the live sweep.

Acceptance criteria:
- `./artifacts/live-acceptance.md` names the invocation and every field to record, and marks the live run as not yet done.
- Current live counts and timings are written as "Not known yet".
