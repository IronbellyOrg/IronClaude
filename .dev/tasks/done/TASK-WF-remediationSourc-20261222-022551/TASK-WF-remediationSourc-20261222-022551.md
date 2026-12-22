---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-022551
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Let the sweep accept a succeeded worker contract that omits reason and blocked_question

Source: ./source.md
Goal: A worker contract with `worker_status: succeeded` that leaves out `reason`, `blocked_question`, or both is no longer reported by the sweep as "invalid contract: missing keys ...". Every other missing key on a succeeded contract, any missing key on a `partial`, `failed` or `blocked` contract, and a `blocked` contract with no usable `blocked_question` are still flagged. Rule WC-4 of the worker contract says the two keys may be omitted on success, and the table tests cover both the allowed omissions and the still-flagged cases.

## Constraints

- Work on the current branch, on top of origin/integration at 58fbb4201; the line numbers in the tasks are from that checkout.
- The reader `_contract_from_text` in `src/superclaude/cli/sweep/probes.py` and the `WC4_KEYS` tuple in `src/superclaude/cli/sweep/models.py` stay unchanged: the reader already records a missing key as absent and an empty key as present.
- The sweep note only adds a note to a row; it never changes the row's class, rule or evidence (`classify` in `src/superclaude/cli/sweep/classify.py`, the block that appends the invalid-contract note), and this change must not alter that.
- Edit only the three files named in the tasks. Never stage anything under `.claude/`.
- Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).

## Phase 1: Status-conditional key check

## Task 1: Allow reason and blocked_question to be absent on a succeeded contract

Covers: REQ-1155001, R-001, R-005

In `src/superclaude/cli/sweep/classify.py`, function `contract_problems` (def at :139, key check at :154-156, status read at :157), make the missing-key check depend on the status. Add one module constant next to `_STATUS_OUTCOME` (:128) that names the two keys, `blocked_question` and `reason`. Move the line `status = contract.worker_status` above the key check. Build the `missing` list from `WC4_KEYS` so that a key is left out of it when the status equals `succeeded` and the key is one of the two constant keys; for every other status, including an unknown or absent status word, all seven keys stay required. Keep the early return for an unknown status word, the `blocked` empty-question note and the Orca outcome comparison exactly as they are. Update the docstring (:142-150) with one sentence saying `blocked_question` and `reason` may be absent on a `succeeded` contract only (WC-4). Do not change `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/models.py`.

Acceptance criteria:
- `contract_problems` returns `()` for a record with `worker_status` `succeeded` and `keys_present` holding the five other keys (`artifacts`, `command`, `report_path`, `worker_contract_version`, `worker_status`) and neither `blocked_question` nor `reason`; it also returns `()` when only one of the two is absent.
- `contract_problems` still returns a problem containing `missing keys` for a `succeeded` record that lacks any one of the five other keys, and for a `partial`, `failed` or `blocked` record that lacks `reason` or `blocked_question`.
- A `blocked` record with an empty, blank or absent `blocked_question` still gets the note `worker_status blocked with an empty blocked_question`; an unknown status word still gets `worker_status is not one of ...`; the disagreement with a settled Orca outcome is still reported.
- `classify` at :507 (the only production caller, call site at :521) is unchanged, and `contract_problems` still returns `()` when `keys_present` is None.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:139

## Phase 2: Table tests

## Task 2: Rewrite the missing-key table and add the allowed-omission cases

Depends on: Task 1
Covers: REQ-1155001, REQ-1155003, R-002, R-004, R-007

In `tests/sweep/test_classify.py`, the table `test_contract_problems_table` (:978-1097) takes its missing-key rows from the generator `_missing_key_cases` (:967-975), which today builds, for each of the seven `WC4_KEYS`, a `checked("succeeded", keys_present=<all keys but that one>)` row that expects `missing keys <key>`. Rewrite that generator so that: a `succeeded` row is flagged only for the five keys other than `blocked_question` and `reason`; and for each of the status words `partial`, `failed` and `blocked`, each of `blocked_question` and `reason` missing is still flagged with `missing keys <key>` (a `blocked` row without `blocked_question` also carries the empty-question note, so check with the same substring match the table already uses). Add explicit rows with ids such as `ok-succeeded-without-reason`, `ok-succeeded-without-blocked-question` and `ok-succeeded-without-either`, each a `succeeded` record whose `keys_present` lacks the named key or keys and that expects no problem. Add two rows (R1:M2), ids `none-status-without-reason` and `running-status-without-reason`, with `worker_status` `None` and `running`, whose `keys_present` lacks only `reason`, each expecting `missing keys reason`. Keep the existing rows for empty conditional values, the three `blocked` empty-question rows (:1039-1056), the bad-status rows and the Orca outcome disagreement rows unchanged.

Acceptance criteria:
- `uv run pytest tests/sweep/test_classify.py -q` passes, and the table contains the three allowed-omission rows named above plus a still-flagged row for each of the five always-required keys on `succeeded` and for `reason` and `blocked_question` on `partial`, `failed` and `blocked`, plus the two rows for status None and `running` that lack `reason` (R1:M2).
- The test `test_an_invalid_contract_keeps_its_class_and_gains_the_note` (:1099) and the rows `blocked-empty`, `blocked-blank` and `blocked-absent` still pass unchanged.
- `uv run pytest tests/skills/test_implement_unattended_report.py -q` passes: the check at :1648-1652 (a `partial` contract with its reason line removed must still report `missing keys reason`) keeps passing because `partial` stays strict.
- `uv run ruff check` and `uv run ruff format --check` on `tests/sweep/test_classify.py` and `src/superclaude/cli/sweep/classify.py` report no new error (R-007).
- Type check (R-007, R1:M1): before Task 1 starts, record the `uv run mypy` error count for each of those two files (the review saw 3 in classify.py and 65 in test_classify.py); after Task 2 neither count is higher and no error message is new.

## Phase 3: Worker rule WC-4

## Task 3: State in WC-4 that the two keys may be omitted on success

Covers: REQ-1155002, R-003, R-006, R-007

In `src/superclaude/core/WORKER-CONTRACT.md`, rule WC-4 ("One report file, known before dispatch, written on every outcome"), the bullet at :34 lists the worker fields and says `blocked_question` "when blocked" and `reason` "when failed". Do not edit that bullet: `tests/skills/test_worker_contract.py` (:186) pins a fragment of it. Add one new sibling bullet right after it, at the same indent, that per R1:M3, says: a `partial`, `failed` or `blocked` contract writes all seven keys, with `blocked_question` and `reason` null or empty when they do not apply (a `blocked` contract must carry a non-empty `blocked_question`); only a `succeeded` contract may leave `blocked_question` and `reason` out. The new text names no `src/superclaude/` path (this file is installed outside a checkout) and does not mention staging.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` holds the new bullet directly after the bullet at :34, and the bullet at :34 is byte-for-byte unchanged.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_confirmation_channels.py -q` passes.
- `make verify-sync` is clean, and `git status --short` shows no path under `.claude/`.
- The only three files changed by this plan are `src/superclaude/cli/sweep/classify.py`, `tests/sweep/test_classify.py` and `src/superclaude/core/WORKER-CONTRACT.md`.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:34
